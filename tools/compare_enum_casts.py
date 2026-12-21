#!/usr/bin/env python3
"""Compare the 144 enum_runtime_casts tests with an ordinary case statement.

This control only applies to equal widths and signedness. A case selects a named
constant, so it never uses a cast to compute or assign the expected value.
Run from the suite root with --kirimasim PATH [--json FILE].
"""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

import suite_results

ROOT = Path(__file__).resolve().parents[1]
PREFIX = 'test_gen_enum_runtime_'
ASSIGN = re.compile(r'^    result = \$cast\((bank\[index\]|record_value\.value|value), '
                    r'(observed\(source\)|source)\);$', re.M)
MODES = ('vm', 'native', 'sir')


def matrix():
    axes = ((7, 31, 32, 33, 65, 129), ('signed', 'unsigned'), ('scalar', 'array', 'record'),
            ('known', 'xz'), ('variable', 'function'))
    folder = ROOT / 'tests/gen/ch6'
    paths = [folder / f'{PREFIX}w{w}_{s}_{place}_{kind}_{route}.sv'
             for w, s, place, kind, route in product(*axes)]
    if set(paths) != set(folder.glob(PREFIX + '*.sv')):
        raise ValueError('enum_runtime_casts matrix changed')
    return paths


def case_control(source):
    def substitute(match):
        target, expression = match.groups()
        items = [f'    case ({expression})']
        for name in ('CLEAR', 'HIGH', 'OTHER'):
            items.append(f'      {name}: begin result = 1; {target} = {name}; end')
        return '\n'.join([*items, '      default: result = 0;', '    endcase'])

    control, count = ASSIGN.subn(substitute, source)
    if count != 6 or '$cast(' in control:
        raise ValueError('expected exactly six dynamic casts')
    return control


def classify(expected, actual, xz):
    """Recognize only the exact pattern of #163, including the following miss."""
    if expected == actual:
        return 'match'
    if xz and len(expected) == 6:
        reject = expected.copy()
        high = expected[1].split()[2]
        for i in (3, 4):
            fields = expected[i].split()
            fields[1:3] = ['ok=0', high]
            reject[i] = ' '.join(fields)
        if actual == reject:
            return 'rejected_declared_xz'
    return 'other_difference'


def exercise(path, binary):
    source = path.read_text()
    expected = path.with_suffix('.expected').read_text().splitlines()
    xz = '_xz_' in path.name
    results = {}
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        for name, content in [('cast', source), ('case', case_control(source))]:
            sv = name + '.sv'
            (work / sv).write_text(content)
            def run(option, *args):
                proc = subprocess.run([binary, option, *args], cwd=work,
                                      capture_output=True, timeout=30)
                if proc.returncode:
                    raise RuntimeError(f'{path.name} {sv} {option}: exit {proc.returncode}')
                return proc.stdout
            (work / 'saved.sir').write_bytes(run('--dump-sir=1', sv))
            for mode in MODES:
                output = run('--load-sir=saved.sir') if mode == 'sir' else run('--tier='+mode, sv)
                results[f'{name}_{mode}'] = classify(expected, output.decode().splitlines(), xz)
    return {'test': path.relative_to(ROOT).as_posix(), 'inputs_sha256': suite_results.input_digest(path),
            'group': 'xz' if xz else 'known', 'results': results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--kirimasim', required=True)
    parser.add_argument('--json', type=Path)
    parser.add_argument('-j', '--jobs', type=int, default=3)
    args = parser.parse_args()
    binary = Path(shutil.which(args.kirimasim) or args.kirimasim).resolve(strict=True)
    digest = sha256(binary.read_bytes()).hexdigest()
    with ThreadPoolExecutor(args.jobs) as pool:
        rows = list(pool.map(lambda p: exercise(p, binary), matrix()))
    counts = {group: {key: dict(Counter(r['results'][key] for r in rows if r['group'] == group))
                      for key in rows[0]['results']} for group in ('known', 'xz')}
    if sha256(binary.read_bytes()).hexdigest() != digest:
        raise RuntimeError('kirimasim changed during the comparison')
    print(json.dumps(counts, indent=2))
    if args.json:
        data = {'version': suite_results.tool_version([str(binary), '--version']),
                'binary_sha256': digest, 'checker_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
                'counts': counts, 'tests': rows}
        args.json.write_text(json.dumps(data, indent=2) + '\n')
    return int(any(value != 'match' for row in rows for value in row['results'].values()))


if __name__ == '__main__':
    raise SystemExit(main())
