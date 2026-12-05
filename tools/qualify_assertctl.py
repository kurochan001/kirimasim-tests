#!/usr/bin/env python3
"""Interpret actual assertion control programs independently.

The controls follow IEEE 1800-2023 20.11. A task form is replaced by the
$assertcontrol call it equals: $asserton, $assertoff and $assertkill use the
assertion types 15, the action tasks 31, and every form the directive types 7.
A control selects an assertion when its type bit and the assert directive bit
are in the masks and the list names it or a scope above it within the levels
(0 for every level, n for the scope and n - 1 levels below it); with no list
it selects every assertion. A locked assertion ignores every control except
Unlock. Off and Kill stop new checks, On restores them, and Kill also flushes
the deferred reports still queued. PassOff and FailOff stop the pass and the
fail actions until PassOn and FailOn.

The scheduler has active, inactive, observed, reactive and postponed regions.
A port connection copies the variable into the child in the active region.
An immediate assertion reports at once, an observed deferred one when the
observed region comes, a final one in the postponed region, and a concurrent
one in the reactive region with the value sampled when its time slot began.
Every order of the processes ready together must give the same output.
"""

import re
import sys

from qualify_support import ROOT, apply_faults, qualify

sys.path.insert(0, str(ROOT / 'generators'))
import interaction_assertctl as generator

TASKS = {'$asserton': (3, 15), '$assertoff': (4, 15), '$assertkill': (5, 15), '$assertpasson': (6, 31),
         '$assertpassoff': (7, 31), '$assertfailon': (8, 31), '$assertfailoff': (9, 31)}
TYPE_BITS = {'assert property': 1, 'assert': 2, 'assert #0': 4, 'assert final': 8}
ASSERTION = (r'(?:always @\(posedge (\w+)\) )?(\w+): (assert property|assert final|assert #0|assert) '
             r'\((?:@\(posedge (\w+)\) )?(\w+)\) \$display\("%0d (\w+)", \$time\); else '
             r'\$display\("%0d (\w+)", \$time\);')


def flat(text): return re.sub(r'\s+', ' ', re.sub(r'//[^\n]*|/\*.*?\*/', '', text, flags=re.S)).strip()


class Assertion:
    def __init__(self, found, scope):
        clock, label, kind, sampled_clock, operand, passed, failed = found.groups()
        assert (kind == 'assert property') == bool(sampled_clock) != bool(clock), 'unsupported assertion form'
        self.path = scope + [label]
        self.scope, self.kind, self.clock = scope, kind, clock or sampled_clock
        self.operand, self.passed, self.failed = operand, passed, failed
        self.on, self.pass_on, self.fail_on, self.locked = True, True, True, False


class Program:
    def __init__(self, source):
        text = flat(source)
        self.child = None
        child = re.match(r'module (\w+)\(input bit (\w+), input logic (\w+)\); (.*?) endmodule ', text)
        if child:
            assert child[2] == 'trig' and child[3] == 'ok', 'ports'
            self.child = child[1], child[4]
            text = text[child.end():]
        top = re.fullmatch(r"module (\w+); bit trig = 1'b0; logic ok = 1'b([01]); (.*) initial begin (.*) end "
                           r'endmodule', text)
        assert top, 'unsupported program'
        self.top, self.ok, body, steps = top[1], top[2], top[3], top[4]
        if self.child:
            instance = re.fullmatch(r'(\w+) (\w+)\(trig, ok\);', body)
            assert instance and instance[1] == self.child[0], 'unsupported instance'
            found = re.fullmatch(ASSERTION, self.child[1])
            self.instance = instance[2]
            scope = [self.top, instance[2]]
        else:
            found = re.fullmatch(ASSERTION, body)
            scope = [self.top]
        assert found, ('unsupported assertion', body[:80])
        self.found, self.scope = found, scope
        self.steps = [step.strip() for step in steps.split(';') if step.strip()]

    def control(self, statement):
        """(control_type, assertion_type, directive_type, levels, list) of a control call."""
        call = re.fullmatch(r'(\$\w+)(?:\((.*)\))?', statement)
        assert call, ('unsupported statement', statement)
        args = [item.strip() for item in call[2].split(',')] if call[2] else []
        if call[1] == '$assertcontrol':
            assert args, 'arguments'
            control = int(args[0])
            types = int(args[1]) if len(args) > 1 and args[1] else 255
            directives = int(args[2]) if len(args) > 2 and args[2] else 7
            levels = int(args[3]) if len(args) > 3 and args[3] else 0
            names = args[4:]
        else:
            assert call[1] in TASKS, ('unsupported task', call[1])
            control, types = TASKS[call[1]]
            directives = 7
            levels = int(args[0]) if args else 0
            names = args[1:]
        return control, types, directives, levels, names

    @staticmethod
    def selects(assertion, types, directives, levels, names):
        if not types & TYPE_BITS[assertion.kind] or not directives & 1: return False
        if not names: return True
        for name in names:
            path = name.split('.')
            if path == assertion.path: return True
            if path == assertion.path[:len(path)]:
                depth = len(assertion.scope) - len(path)
                if levels == 0 or depth < levels: return True
        return False

    def apply(self, statement, assertion, queued):
        control, types, directives, levels, names = self.control(statement)
        if not self.selects(assertion, types, directives, levels, names): return
        if assertion.locked and control != 2: return
        if control in (1, 2): assertion.locked = control == 1
        elif control == 3: assertion.on = True
        elif control in (4, 5):
            assertion.on = False
            if control == 5: queued.clear()
        elif control in (6, 7): assertion.pass_on = control == 6
        elif control in (8, 9): assertion.fail_on = control == 8
        else: raise AssertionError(('unsupported control', control))

    def run(self, last_first):
        assertion = Assertion(self.found, self.scope)
        store = {'trig': '0', 'ok': self.ok, 'child.trig': '0'}
        clock = 'child.trig' if self.child else 'trig'
        output, waiting, finished = [], {0: ['controller']}, False
        steps = iter(self.steps)
        while waiting and not finished:
            now = min(waiting)
            active, inactive = list(waiting.pop(now)), []
            preponed = dict(store)
            observed, reactive, postponed = [], [], []

            def act(result, region):
                line = f'{now} {assertion.passed if result else assertion.failed}'
                if (assertion.pass_on if result else assertion.fail_on): region.append(line)

            def write(name, value):
                old, store[name] = store[name], value
                if self.child and name == 'trig' and old != value: active.append('port')
                if name == clock and old == '0' and value == '1': active.append('edge')

            while active or inactive:
                if not active:
                    active, inactive = inactive, []
                    continue
                entry = active.pop(-1 if last_first else 0)
                if entry == 'port':
                    write('child.trig', store['trig'])
                    continue
                if entry == 'edge':
                    if not assertion.on: continue
                    if assertion.kind == 'assert property':
                        reactive.append(('attempt', preponed[assertion.operand] == '1'))
                    elif assertion.kind == 'assert':
                        act(store[assertion.operand] == '1', output)
                    else:
                        (observed if assertion.kind == 'assert #0' else postponed).append(
                            ('report', store[assertion.operand] == '1'))
                    continue
                while True:
                    step = next(steps, None)
                    assert step is not None, 'the controller ended without $finish'
                    delay = re.fullmatch(r'#(\d+)', step)
                    write_step = re.fullmatch(r"trig = 1'b([01])", step)
                    if delay:
                        if int(delay[1]) == 0: inactive.append('controller')
                        else: waiting.setdefault(now + int(delay[1]), []).append('controller')
                        break
                    if write_step: write('trig', write_step[1])
                    elif step == '$finish':
                        finished = True
                        break
                    else:
                        queue = observed if assertion.kind == 'assert #0' else postponed
                        self.apply(step, assertion, queue)
                if finished: break
            if finished: break
            for _, result in observed: act(result, output)
            for _, result in reactive: act(result, output)
            for _, result in postponed: act(result, output)
        return ''.join(line + '\n' for line in output)


def interpret(source):
    program = Program(source)
    # Events ready together are taken first in, first out, and last in, first out.
    results = {program.run(last_first) for last_first in (False, True)}
    assert len(results) == 1, ('depends on the order of processes', results)
    return results.pop()


def independent(row): return interpret(generator.source(row))


def anchor(row):
    assert row in generator.MODEL.anchors, row
    return generator.make_case(row)


def variants():
    controls = {'off_queued': anchor(('off', 'task', 'observed', 'top', 'name', 'queued', 'fail')),
                'kill_queued': anchor(('kill', 'task', 'observed', 'top', 'name', 'queued', 'fail')),
                'kill_final': anchor(('kill', 'all_types', 'final', 'child', 'scope0', 'queued', 'pass')),
                'simple_done': anchor(('off', 'task', 'simple', 'top', 'all', 'queued', 'fail')),
                'failoff_concurrent': anchor(('failoff', 'own_type', 'concurrent', 'child', 'name', 'before',
                                              'fail')),
                'level_one': anchor(('passoff', 'task', 'simple', 'child', 'scope1', 'before', 'pass')),
                'locked': anchor(('locked', 'all_types', 'observed', 'top', 'scope0', 'before', 'fail')),
                'other_type': anchor(('off', 'other_type', 'concurrent', 'top', 'scope1', 'before', 'pass'))}
    faults = (
        ('off_as_kill', 'off_queued', [('$assertoff(', '$assertkill(')]),
        ('kill_as_off', 'kill_queued', [('$assertkill(', '$assertoff(')]),
        ('final_as_simple', 'kill_final', [('a: assert final (ok)', 'a: assert (ok)')]),
        ('control_first', 'simple_done', [("trig = 1'b1;\n    #0;\n    $assertoff;", "$assertoff;\n    trig = 1'b1;")]),
        ('failoff_as_passoff', 'failoff_concurrent', [('$assertcontrol(9, 1,', '$assertcontrol(7, 1,')]),
        ('level_two', 'level_one', [('$assertpassoff(1,', '$assertpassoff(2,')]),
        ('unlocked', 'locked', [('$assertcontrol(1, 255, 7, 0,', '$assertcontrol(2, 255, 7, 0,')]),
        ('own_type', 'other_type', [('$assertcontrol(4, 2, 7, 1,', '$assertcontrol(4, 1, 7, 1,')]),
    )
    return controls, apply_faults(controls, faults, interpret)


FILES = ('generators/interaction_assertctl.py', 'generators/interaction_cover.py', 'generators/common.py',
         'tools/qualify_assertctl.py', 'tools/qualify_support.py')


def main():
    qualify(generator, interpret, variants, FILES,
            'Independent selection by scope, level, name and type, Lock, Off, Kill and action controls of actual '
            'assertion programs. Auxiliary controls and faults are not fixed-suite or coverage passes.', __doc__)


if __name__ == '__main__': main()
