"""Assertion control tasks select assertions by scope, level, name and type, and Off, Kill and Lock differ."""

from common import Case
from interaction_cover import Model, Row

NAME = 'interaction_assertctl'
VERSION = 1
CHAPTER = 20

# control: (task, control_type, restoring task, restoring control_type); Lock is applied first.
CONTROLS = {'off': ('$assertoff', 4, '$asserton', 3), 'kill': ('$assertkill', 5, '$asserton', 3),
            'failoff': ('$assertfailoff', 9, '$assertfailon', 8),
            'passoff': ('$assertpassoff', 7, '$assertpasson', 6),
            'locked': ('$assertoff', 4, None, 2)}
KINDS = {'simple': 'assert', 'observed': 'assert #0', 'final': 'assert final', 'concurrent': 'assert property'}
# Table 20-6 bit of each kind, and a bit of another kind that the control then does not select.
TYPE_BIT = {'concurrent': 1, 'simple': 2, 'observed': 4, 'final': 8}
OTHER_BIT = {'concurrent': 2, 'simple': 1, 'observed': 8, 'final': 4}
# The task forms are $assertcontrol(c, 15, 7, ...) for On, Off and Kill and (c, 31, 7, ...) for the action tasks.
TASK_TYPES = {'off': 15, 'kill': 15, 'failoff': 31, 'passoff': 31, 'locked': 15}


def legal(row: Row) -> bool:
    control, _, kind, _, _, timing, _ = row
    # When a control in the same slot reaches a concurrent attempt that its clock has started, and whether a
    # queued deferred report is an action already executing, are not settled by 20.11.
    if timing == 'queued' and kind == 'concurrent': return False
    if timing == 'queued' and control in ('failoff', 'passoff') and kind in ('observed', 'final'): return False
    return True


MODEL = Model(
    'assertion_control',
    (('control', tuple(CONTROLS)), ('form', ('task', 'all_types', 'own_type', 'other_type')),
     ('kind', tuple(KINDS)), ('site', ('top', 'child')), ('target', ('all', 'scope0', 'scope1', 'name')),
     ('timing', ('before', 'queued')), ('result', ('pass', 'fail'))),
    legal,
    groups=(('control', 'kind', 'timing'),),
    anchors=(('off', 'task', 'observed', 'top', 'name', 'queued', 'fail'),
             ('kill', 'task', 'observed', 'top', 'name', 'queued', 'fail'),
             ('kill', 'all_types', 'final', 'child', 'scope0', 'queued', 'pass'),
             ('off', 'task', 'simple', 'top', 'all', 'queued', 'fail'),
             ('failoff', 'own_type', 'concurrent', 'child', 'name', 'before', 'fail'),
             ('passoff', 'task', 'simple', 'child', 'scope1', 'before', 'pass'),
             ('locked', 'all_types', 'observed', 'top', 'scope0', 'before', 'fail'),
             ('off', 'other_type', 'concurrent', 'top', 'scope1', 'before', 'pass')),
    constraints=('制御は時刻1の評価の前か、同じタイムスロットで評価が遅延アサーションの報告を待ち行列に入れた後に呼ぶ。'
                 '時刻3の評価は制御が効いたまま、時刻5の評価は同じ形の対の制御で戻した後に行う。'
                 'Offは待ち行列の報告を残し、Killは消す。Lockの後のOffは効かない。'
                 'levels=1は指定したスコープだけを、0はその下の全体を選び、名前は1つのアサーションを選ぶ。'
                 'assertion_typeに別の種類のビットだけを指定した制御は効かない。'
                 '同じタイムスロットで既に始まった並行アサーションの試行と、待ち行列にある遅延アサーションの報告に対する'
                 '動作の制御は、20.11が定めていないので除外する。',),
)


def case_name(row: Row) -> str: return 'test_gen_cross_assertctl_' + '_'.join(row)


def covered(row: Row) -> bool:
    """Whether the control selects the assertion: by scope, level, name and assertion type."""
    control, form, kind, site, target, _, _ = row
    if form == 'other_type': return False
    return target != 'scope1' or site == 'top'


def reports(row: Row) -> list[int]:
    """The times at which the assertion runs its action."""
    control, _, kind, _, _, timing, result = row
    effective = covered(row) and control != 'locked'

    def blocked() -> bool:
        if control in ('off', 'kill'): return True
        return result == ('fail' if control == 'failoff' else 'pass')

    times = []
    if not effective: times.append(1)
    elif timing == 'before':
        if not blocked(): times.append(1)
    elif kind == 'simple' or control == 'off':
        # The simple assertion has already reported; Off leaves a queued report to mature.
        times.append(1)
    if not (effective and blocked()): times.append(3)
    return times + [5]


def reference(row: Row) -> str:
    return ''.join(f'{time} {row[6]}\n' for time in reports(row))


def call(row: Row, restore: bool, lock: bool = False) -> str:
    control, form, kind, site, target, _, _ = row
    task, code, back_task, back_code = CONTROLS[control]
    if lock: task, code = None, (2 if restore else 1)
    elif restore: task, code = back_task, back_code
    top = case_name(row)
    scope = {'all': None, 'scope0': ('0', top), 'scope1': ('1', top),
             'name': ('0', f'{top}.c.a' if site == 'child' else f'{top}.a')}[target]
    if form == 'task' and task:
        head = f'{task}('
        if not scope: return f'{task};'
    else:
        types = {'task': TASK_TYPES[control], 'all_types': 255, 'own_type': TYPE_BIT[kind],
                 'other_type': OTHER_BIT[kind]}[form]
        if not scope:
            return f'$assertcontrol({code});' if form == 'all_types' else f'$assertcontrol({code}, {types});'
        head = f'$assertcontrol({code}, {types}, 7, '
    text = f'{head}{", ".join(scope)});'
    # A call that does not fit in a line of the test puts the scope on the next line.
    return text if len(text) <= 92 else f'{head}{scope[0]},\n  {scope[1]});'


def assertion(row: Row) -> list[str]:
    kind = row[2]
    actions = ['  $display("%0d pass", $time);', 'else', '  $display("%0d fail", $time);']
    if kind == 'concurrent': return ['a: assert property (@(posedge trig) ok)', *actions]
    return ['always @(posedge trig)', f'  a: {KINDS[kind]} (ok)', *['  ' + line for line in actions]]


def source(row: Row) -> str:
    control, _, _, site, _, timing, result = row
    check = ['  ' + line for line in assertion(row)]
    first = [call(row, False, lock=True), call(row, False)] if control == 'locked' else [call(row, False)]
    again = [call(row, True, lock=True)] if control == 'locked' else [call(row, True)]
    lines = []
    if site == 'child': lines += ['module child(input bit trig, input logic ok);', *check, 'endmodule', '']
    lines += [f'module {case_name(row)};', "  bit trig = 1'b0;", f"  logic ok = 1'b{int(result == 'pass')};"]
    lines += ['  child c(trig, ok);'] if site == 'child' else check
    steps = ['#1;', *(first if timing == 'before' else []), "trig = 1'b1;",
             *(['#0;', *first] if timing == 'queued' else []),
             '#1;', "trig = 1'b0;", '#1;', "trig = 1'b1;", '#1;', "trig = 1'b0;", *again,
             '#1;', "trig = 1'b1;", '#1;', '$finish;']
    lines += ['  initial begin', *['    ' + line for step in steps for line in step.split('\n')], '  end',
              'endmodule']
    return '\n'.join(lines)


KIND_CLAUSE = {'simple': '16.3', 'observed': '16.4', 'final': '16.4', 'concurrent': '16.5 16.14.1'}


def make_case(row: Row) -> Case:
    control, form, kind, site, target, timing, result = row
    level = ' 21.7.1.2' if target in ('scope0', 'scope1') else ''
    queued = ' 16.4.2' if timing == 'queued' and kind in ('observed', 'final') else ''
    return Case(case_name(row), 'Assertion control tasks select assertions by scope, level, name and type, and '
                'Off, Kill and Lock differ',
                f'20.11 {KIND_CLAUSE[kind]}{queued}{level}',
                'An assertion control task applies to the assertions its levels, scopes, names and assertion type '
                'select. Off stops new checks but lets a deferred report already queued mature; Kill also flushes '
                'it. A locked assertion ignores later controls until it is unlocked. PassOff and FailOff stop the '
                'pass or the fail action of later evaluations. The task forms equal $assertcontrol with assertion '
                'types 15 or 31, and On, PassOn or FailOn of the same form restores the assertion.',
                source(row), reference(row), fourstate=False,
                extra={'interaction_model': f'{MODEL.name}@{MODEL.version}',
                       'interaction_values': ' '.join(f'{k}={v}' for k, v in MODEL.values(row).items())})


def cases() -> list[Case]: return [make_case(row) for row in MODEL.select()]
