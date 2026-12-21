#!/usr/bin/env python3
"""Exercise expression sizing in named assertions and one-bit updates.

Generate independent SystemVerilog probes in temporary directories. A case
contains several single-edge observations. Print or save the source of any
case by its ID. A refusal, a missing observation or a wrong value fails the
run. No installed simulator is required to list or print cases.
"""

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
import hashlib
import itertools
import json
from pathlib import Path
import subprocess
import tempfile


WIDTHS = (1, 7, 31, 32, 63, 64, 128)
ROUTES = ('named', 'default', 'forward')
MODES = ('vm', 'vm2', 'native', 'sir')


@dataclass(frozen=True)
class Probe:
    name: str
    source: str
    expected: dict[str, int]


def assertions(kind, domain, width, route):
    """16.8, 16.8.1 and 16.12.18. The cast precedes substitution of the actual."""
    higher = width + 1
    mask = (1 << width) - 1
    lines = [
        'module top;',
        '  bit clk;',
        f'  typedef {domain} [{width - 1}:0] word_t;',
        f'  typedef {domain} [{width}:0] wide_t;',
        "  word_t a = '1, b = 1, z = 0;",
    ]
    expected = {}
    # The operands always produce a carry or borrow across the input width.
    # Expected values use Python integers and both possible moduli.
    operations = [('sum', 'a + b', mask + 1),
                  ('shift', 'a << 1', mask << 1),
                  ('borrow', 'z - b', -1)]
    for op, expression, value in operations:
        low = value & mask
        high = value & ((1 << higher) - 1)
        # An untyped formal also blocks outward context (16.8, F.4.1.1).
        # Its expression is first cast to its self-determined type. Forward
        # through the same formal type so the outer call sets the width.
        for tag, formal, cast, concat, want in [
            ('wide', 'wide_t', '', True, high),
            ('narrow', 'word_t', '', False, low),
            ('self', 'untyped', '', True, low),
            ('context', 'untyped', '', False, low),
            ('castwide', 'wide_t', 'wide_t', True, high),
            ('castnarrow', 'word_t', 'word_t', False, low),
        ]:
            name = f'{op}_{tag}'
            expected[name] = 1
            actual = f"{cast}'({expression})" if cast else expression
            default = f' = {actual}' if route == 'default' else ''
            lhs = "{1'b0, x}" if concat else 'x'
            size = higher + int(concat)
            lines += [f'  bit ok_{name};',
                      f'  {kind} check_{name}({formal} x{default});',
                      f"    {lhs} == {size}'h{want:x};", f'  end{kind}']
            if route == 'forward':
                lines += [f'  {kind} send_{name}({formal} arg);',
                          f'    check_{name}(arg);', f'  end{kind}']
                call = f'send_{name}({actual})'
            elif route == 'default':
                call = f'check_{name}()'
            else:
                call = f'check_{name}(.x({actual}))'
            lines += [f'  assert property (@(posedge clk) {call})',
                      f'    ok_{name} = 1; else ok_{name} = 0;']
    lines += ['  initial begin', '    #1 clk = 1;', '    #1;']
    for name in expected:
        lines.append(f'    $display("{name} %b", ok_{name});')
    lines += ['  end', 'endmodule', '']
    return Probe(f'{kind}_{domain}_{width}_{route}', '\n'.join(lines), expected)


def updates(domain, selected):
    """11.4.2 and 13.4.3. Widen only in the statement after the update."""
    target = 'x[1]' if selected else 'x'
    declaration = f'{domain} [2:0]' if selected else domain
    lines = ['module top;', '  bit zero, one;']
    expected = {}
    for prefix, start, op in itertools.product((False, True), (0, 1), ('++', '--')):
        name = '_'.join(('pre' if prefix else 'post', 'inc' if op == '++' else 'dec', str(start)))
        expr = op + target if prefix else target + op
        lines += [f'  function automatic int f_{name}(input bit v);',
                  f'    {declaration} x;',
                  "    x = {1'b1, v, 1'b1};" if selected else '    x = v;',
                  f'    {expr};']
        if selected:
            lines.append("    if ({x[2], x[0]} !== 2'b11) return -1;")
        lines += [f"    return int'({target});", '  endfunction',
                  f'  localparam int c_{name} = f_{name}({start});']
        expected[f'const_{name}'] = expected[f'run_{name}'] = 1 - start
    lines += ['  initial begin', '    zero = 0;', '    one = 1;', '    #1;']
    for label in expected:
        phase, name = label.split('_', 1)
        arg = 'one' if name.endswith('1') else 'zero'
        expr = f'c_{name}' if phase == 'const' else f'f_{name}({arg})'
        lines.append(f'    $display("{label} %0d", {expr});')
    lines += ['  end', 'endmodule', '']
    place = 'selected' if selected else 'scalar'
    return Probe(f'update_{domain}_{place}', '\n'.join(lines), expected)


def probes():
    for args in itertools.product(('sequence', 'property'), ('bit', 'logic'), WIDTHS, ROUTES):
        yield assertions(*args)
    for args in itertools.product(('bit', 'logic'), (False, True)):
        yield updates(*args)


def differences(probe, output):
    """Require one decimal observation per label in the generated order."""
    lines = output.splitlines()
    if len(lines) != len(probe.expected):
        raise ValueError('wrong observation count')
    wrong = {}
    for line, (key, value) in zip(lines, probe.expected.items()):
        fields = line.split()
        if len(fields) != 2 or fields[0] != key:
            raise ValueError('wrong observation label')
        if fields[1] != str(value):
            wrong[key] = fields[1]
    return wrong


def check(binary, probe, modes):
    results = {}
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        (work / 'top.sv').write_text(probe.source)

        def run(*args):
            return subprocess.run([binary, *args], cwd=work, capture_output=True,
                                  check=True, timeout=30).stdout

        for mode in modes:
            try:
                if mode == 'sir':
                    (work / 'saved.sir').write_bytes(run('--dump-sir=1', 'top.sv'))
                    data = run('--load-sir=saved.sir')
                elif mode == 'vm2':
                    data = run('--state=2', '--tier=vm', 'top.sv')
                else:
                    data = run('--tier=' + mode, 'top.sv')
                wrong = differences(probe, data.decode())
                results[mode] = {'mismatches': wrong}
            except subprocess.CalledProcessError as exc:
                results[mode] = {'error': f'exit {exc.returncode}'}
            except subprocess.TimeoutExpired:
                results[mode] = {'error': 'timeout'}
            except ValueError as exc:
                results[mode] = {'error': str(exc)}
    return {'name': probe.name, 'observations': len(probe.expected),
            'source_sha256': hashlib.sha256(probe.source.encode()).hexdigest(), 'results': results}


def summarize(rows, modes):
    counts = {}
    for mode in modes:
        total = Counter(pass_count=0, mismatch_count=0, unobserved_count=0)
        for row in rows:
            entry = row['results'][mode]
            size = row['observations']
            if 'error' in entry:
                total['unobserved_count'] += size
            else:
                differences_count = len(entry['mismatches'])
                total['pass_count'] += size - differences_count
                total['mismatch_count'] += differences_count
        counts[mode] = dict(total)
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--kirimasim', type=Path)
    parser.add_argument('-j', '--jobs', type=int, default=2)
    parser.add_argument('--mode', choices=MODES, action='append')
    parser.add_argument('--json', type=Path)
    parser.add_argument('--list', action='store_true')
    parser.add_argument('--case', help='select a single case')
    parser.add_argument('--print', action='store_true', help='show the selected source')
    args = parser.parse_args()
    cases = {p.name: p for p in probes()}
    if args.list:
        print('\n'.join(cases))
        return 0
    if args.case:
        if args.case not in cases:
            parser.error('unknown case, see --list')
        cases = {args.case: cases[args.case]}
    if args.print:
        if not args.case:
            parser.error('use --print with --case')
        print(cases[args.case].source, end='')
        return 0
    if not args.kirimasim or args.jobs < 1:
        parser.error('supply --kirimasim and a positive job count')
    binary = args.kirimasim.resolve()
    modes = tuple(dict.fromkeys(args.mode or MODES))
    version = subprocess.check_output([binary, '--version'], text=True, stderr=subprocess.STDOUT)
    with ThreadPoolExecutor(args.jobs) as pool:
        rows = list(pool.map(lambda p: check(binary, p, modes), cases.values()))
    totals = summarize(rows, modes)
    for mode, counts in totals.items():
        print(mode, *(f'{key}={value}' for key, value in counts.items()))
    if args.json:
        report = {'version': version.strip(), 'totals': totals, 'cases': rows}
        args.json.write_text(json.dumps(report, indent=2) + '\n')
    return int(any(t['mismatch_count'] or t['unobserved_count'] for t in totals.values()))


if __name__ == '__main__':
    raise SystemExit(main())
