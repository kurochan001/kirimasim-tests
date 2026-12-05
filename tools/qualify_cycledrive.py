#!/usr/bin/env python3
"""Interpret actual cycle delay and synchronous drive programs independently.

The rules follow IEEE 1800-2023 14.11 and 14.16. The clock comes from its
initial value and the `always #H clk = ~clk` toggle, and every rising edge is
an event of the default clocking. A process that runs at the time of an event
after that event has occurred is "at the event". ##N with N > 0 resumes at the
Nth event after the current time; ##0 continues at the event and otherwise
waits for the next one. A synchronous drive evaluates its value at once. At
the event, its ##N counts N events from that event; between events it acts as
if executed at the next event, and ##0 on its right side has no effect. The
update happens in the Re-NBA region of the maturing event, delayed by the
output skew, and of the updates in one Re-NBA region the last one is driven.

The reading of a drive with ##N, N > 0, executed between events is contested:
it can also count the N events after the execution. Every program is run
under both readings and must give the same output.

In a time slot, processes run in the active region, then the Re-NBA updates,
then `always @(o)` if o changed, then $strobe in the postponed region.
"""

import re
import sys

from qualify_support import ROOT, apply_faults, qualify

sys.path.insert(0, str(ROOT / 'generators'))
import interaction_cycledrive as generator


def flat(text): return re.sub(r'\s+', ' ', re.sub(r'//[^\n]*|/\*.*?\*/', '', text, flags=re.S)).strip()


def blocks(text):
    """Split 'a; begin ... end b;' into statements, keeping begin/end and fork/join groups whole."""
    items, depth, parens, start = [], 0, 0, 0
    for found in re.finditer(r'\b(begin|end|fork|join)\b|[;()]', text):
        token = found.group(0)
        if token == '(': parens += 1
        elif token == ')': parens -= 1
        elif token in ('begin', 'fork'): depth += 1
        elif token in ('end', 'join'):
            depth -= 1
            if depth == 0:
                items.append(text[start:found.end()].strip())
                start = found.end()
        elif depth == 0 and parens == 0:
            items.append(text[start:found.end()].strip())
            start = found.end()
    assert depth == 0 and parens == 0 and not text[start:].strip(), ('unbalanced', text[start:])
    return [item for item in items if item]


class Program:
    def __init__(self, source):
        text = flat(source)
        top = re.fullmatch(r'module (\w+); bit clk = 1\'b([01]); logic \[3:0\] o = 4\'d(\d+); (?:int k; )?'
                           r'always #(\d+) clk = ~clk; default clocking cb @\(posedge clk\); '
                           r'output (?:#(\d+) )?o; endclocking (.*) endmodule', text)
        assert top, ('unsupported program', text[:120])
        self.initial, self.half, self.skew = int(top[3]), int(top[4]), int(top[5] or 0)
        first_rise = self.half if top[2] == '0' else 2 * self.half
        self.events = [first_rise + 2 * self.half * n for n in range(20)]
        rest = top[6]
        self.after = None
        monitor = re.match(r'always @\(o\) (?:if \(\$time > (\d+)\) )?\$display\("o=%0d at %0d", o, \$time\); ', rest)
        assert monitor, ('monitor', rest[:80])
        if monitor[1]: self.after = int(monitor[1])
        rest = rest[monitor.end():]
        self.strobe = None
        strobe = re.match(r'initial #(\d+) \$strobe\("o=%0d at %0d", o, \$time\); ', rest)
        if strobe:
            self.strobe = int(strobe[1])
            rest = rest[strobe.end():]
        assert (self.after is None) == (self.strobe is None) and self.after == self.strobe, 'filter and strobe'
        self.task = None
        task = re.match(r'task automatic (\w+)\(int (\w+)\); (.*?) endtask ', rest)
        if task:
            self.task = task[1], task[2], blocks(task[3])
            rest = rest[task.end():]
        main = re.fullmatch(r'initial begin (#\d+|@\(cb\)); \$display\("start at %0d", \$time\); (.*) end '
                            r'initial #(\d+) begin \$display\("final o=%0d", o\); \$finish; end', rest)
        assert main, ('main', rest[:120])
        self.start, self.body, self.final = main[1], blocks(main[2]), int(main[3])

    # A process is a Python generator that yields ('cycles', n) to wait and
    # ('drive', cycles, value) to drive; the scheduler sends the resume state.
    def run_block(self, statements, env):
        for statement in statements:
            yield from self.run_statement(statement, env)

    def value(self, text, env):
        text = text.strip()
        return int(text) if text.isdigit() else env[text]

    def run_statement(self, statement, env):
        s = statement.strip()
        if m := re.fullmatch(r'(\w+) = (\d+);', s): env[m[1]] = int(m[2])
        elif m := re.fullmatch(r'(\w+)\+\+;', s): env[m[1]] += 1
        elif m := re.fullmatch(r"cb\.o <= (?:##(\d+|\(\w+\)) )?4'\((\w+)\);", s):
            cycles = self.value(m[1].strip('()'), env) if m[1] else None
            yield ('drive', cycles, self.value(m[2], env))
        elif m := re.fullmatch(r'##(\d+|\(\w+\));', s):
            yield ('cycles', self.value(m[1].strip('()'), env))
        elif m := re.fullmatch(r'\$display\("step %0d at %0d", (\w+), \$time\);', s):
            yield ('print', f'step {env[m[1]]} at {{now}}')
        elif m := re.fullmatch(r'for \(int (\w+) = (\d+); \1 <= (\d+); \1\+\+\) begin (.*) end', s):
            inner = dict(env)
            inner[m[1]] = int(m[2])
            while inner[m[1]] <= int(m[3]):
                yield from self.run_block(blocks(m[4]), inner)
                inner[m[1]] += 1
        elif m := re.fullmatch(r'repeat \((\d+)\) begin (.*) end', s):
            for _ in range(int(m[1])): yield from self.run_block(blocks(m[2]), env)
        elif m := re.fullmatch(r'fork begin (.*) end join', s):
            # One branch and join: the parent resumes when the branch ends, with nothing in between.
            yield from self.run_block(blocks(m[1]), env)
        elif self.task and (m := re.fullmatch(rf'{self.task[0]}\((\d+)\);', s)):
            yield from self.run_block(self.task[2], {self.task[1]: int(m[1])})
        else: raise AssertionError(('unsupported statement', s))

    def next_event(self, time, at_event):
        """The first event after time; at an event that has occurred, the one after it."""
        return next(e for e in self.events if e > time or (e == time and not at_event))

    def nth_event(self, time, at_event, n):
        assert n >= 1
        event = self.next_event(time, at_event)
        for _ in range(n - 1): event = self.next_event(event, True)
        return event

    def run(self, from_execution):
        output, updates, value = [], {}, self.initial
        if self.start == '@(cb)': now, at_event = self.events[0], True
        else: now, at_event = int(self.start[1:]), False
        assert now < self.events[0] or self.start == '@(cb)'
        printed = [(now, 0, f'start at {now}')]
        process = self.run_block(self.body, {})
        order = 0
        for request in process:
            kind = request[0]
            if kind == 'print': printed.append((now, 0, request[1].format(now=now)))
            elif kind == 'cycles':
                n = request[1]
                if n == 0:
                    if not at_event: now, at_event = self.next_event(now, False), True
                else: now, at_event = self.nth_event(now, at_event, n), True
                assert now < self.final
            else:
                cycles = request[1] or 0
                if at_event: matures = now if cycles == 0 else self.nth_event(now, True, cycles)
                elif cycles == 0 or not from_execution:
                    base = self.next_event(now, False)
                    matures = base if cycles == 0 else self.nth_event(base, True, cycles)
                else: matures = self.nth_event(now, False, cycles)
                order += 1
                updates.setdefault(matures + self.skew, []).append((order, request[2]))
        # Re-NBA: the updates of one time slot in execution order; the last one is driven.
        for time in sorted(updates):
            assert time < self.final
            last = sorted(updates[time])[-1][1]
            if last != value:
                value = last
                if self.after is None or time > self.after: printed.append((time, 1, f'o={value} at {time}'))
        if self.strobe is not None:
            held = self.initial
            for time in sorted(updates):
                if time <= self.strobe: held = sorted(updates[time])[-1][1]
            printed.append((self.strobe, 2, f'o={held} at {self.strobe}'))
        printed.sort(key=lambda item: item[:2])
        output = [line for _, _, line in printed]
        output.append(f'final o={value}')
        return ''.join(line + '\n' for line in output)


def interpret(source):
    program = Program(source)
    results = {program.run(from_execution) for from_execution in (False, True)}
    assert len(results) == 1, ('depends on the reading of a drive between events', results)
    return results.pop()


def independent(row): return interpret(generator.source(row))


def anchor(row):
    assert row in generator.MODEL.anchors, row
    return generator.make_case(row)


def variants():
    controls = {'zero_between': anchor(('zero', 'block', 'between', 'now', 'noskew')),
                'one_between': anchor(('one', 'block', 'between', 'now', 'noskew')),
                'zero_at_edge': anchor(('zero', 'fork', 'edge', 'now', 'noskew')),
                'rhs0_skew': anchor(('zero', 'repeat', 'between', 'rhs0', 'skew2')),
                'expr_contested': anchor(('expr', 'for', 'between', 'rhsk', 'skew2')),
                'task_rhs1': anchor(('one', 'task', 'edge', 'rhs1', 'skew2'))}
    faults = (
        ('zero_as_one', 'zero_between', [("k = 2;\n    cb.o <= 4'(k);\n    ##0;", "k = 2;\n    cb.o <= 4'(k);\n    ##1;")]),
        ('second_one_as_zero', 'one_between', [("k = 2;\n    cb.o <= 4'(k);\n    ##1;",
                                                "k = 2;\n    cb.o <= 4'(k);\n    ##0;")]),
        ('first_drive_later', 'zero_at_edge', [("k = 1;\n        cb.o <= 4'(k);", "k = 1;\n        cb.o <= ##1 4'(k);")]),
        ('skew_dropped', 'rhs0_skew', [('output #2 o;', 'output o;')]),
        ('expr_as_one', 'expr_contested', [('##(i);', '##1;')]),
        ('rhs1_as_rhs2', 'task_rhs1', [("cb.o <= ##1 4'(k);", "cb.o <= ##2 4'(k);")]),
    )
    return controls, apply_faults(controls, faults, interpret)


FILES = ('generators/interaction_cycledrive.py', 'generators/interaction_cover.py', 'generators/common.py',
         'tools/qualify_cycledrive.py', 'tools/qualify_support.py')


def main():
    qualify(generator, interpret, variants, FILES,
            'Independent event scheduling of cycle delays and synchronous drives of actual programs under both '
            'readings of a drive with ## executed between events. Auxiliary controls and faults are not '
            'fixed-suite or coverage passes.', __doc__)


if __name__ == '__main__': main()
