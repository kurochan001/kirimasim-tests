"""Cycle delays and synchronous drives inside procedural statements.

IEEE 1800-2023 14.11: ##N waits for N events of the default clocking; ##0
waits only when that event has not yet occurred in the current time step.
14.16: a synchronous drive executed between clocking events acts as if it
were executed at the next event, a ## on its right side postpones the update
by that many cycles (##0 has no effect), and the signal changes after the
maturing event by the output skew. 14.16.2: of the drives that mature in the
same Re-NBA region, only the last value is driven.
"""

from common import Case
from interaction_cover import Model, Row

NAME = 'interaction_cycledrive'
VERSION = 1
CHAPTER = 14

DELAYS = {'zero': '##0', 'one': '##1', 'expr': '##(k)'}
DRIVES = {'now': '', 'rhs0': '##0 ', 'rhs1': '##1 ', 'rhsk': '##(k) '}
SKEWS = {'noskew': 0, 'skew2': 2}
PERIOD, FIRST_EDGE = 10, 5

MODEL = Model(
    'cycle_delay_drive',
    (('delay', tuple(DELAYS)), ('context', ('block', 'for', 'repeat', 'fork', 'task')),
     ('start', ('edge', 'between')), ('drive', tuple(DRIVES)), ('skew', tuple(SKEWS))),
    lambda row: True,
    groups=(('delay', 'start', 'drive'), ('context', 'delay', 'start'), ('drive', 'start', 'skew')),
    anchors=(('zero', 'block', 'between', 'now', 'noskew'),
             ('one', 'block', 'between', 'now', 'noskew'),
             ('zero', 'fork', 'edge', 'now', 'noskew'),
             ('zero', 'repeat', 'between', 'rhs0', 'skew2'),
             ('expr', 'for', 'between', 'rhsk', 'skew2'),
             ('one', 'task', 'edge', 'rhs1', 'skew2')),
    constraints=('全240行は合法。クロックの立上りは5から10ごとで、開始はクロッキングブロックのイベントの後(5)か、'
                 'エッジの間(3)にする。各段は同期ドライブを1回実行してからサイクル遅延で待ち、時刻を表示する。'
                 'サイクル遅延##0は、その時刻にイベントが既に起きていれば待たない。エッジの間のドライブは次のイベントで実行したものとして扱う。'
                 '同じRe-NBAで成熟するドライブは最後の値だけを駆動する。エッジの間で右辺に##1以上を持つドライブは、'
                 '次のイベントから数える読み(14.16)と実行時刻の後のイベントから数える読みがあるので、その60行は両方が'
                 '成熟した後の時刻でoを一度表示し、どちらの読みも受け入れる。',),
)


def case_name(row: Row) -> str: return 'test_gen_cross_cycledrive_' + '_'.join(row)


def next_edge(time: int) -> int:
    """The first clocking event strictly after a time between events."""
    return FIRST_EDGE + PERIOD * ((time - FIRST_EDGE) // PERIOD + 1)


def contested(row: Row) -> bool:
    """The first drive runs between events with a ## on its right side."""
    return row[2] == 'between' and row[3] in ('rhs1', 'rhsk')


def settled(row: Row) -> int:
    """The time by which both readings of a contested first drive have matured."""
    return next_edge(3) + PERIOD + SKEWS[row[4]]


def events(row: Row, from_execution: bool = False) -> list[tuple[int, int, str]]:
    """(time, order, line): step lines run before the Re-NBA updates of the same time.

    A drive executed between events acts as if executed at the next event, and
    its ## counts from there (14.16). With from_execution, the ## counts the
    events after the execution instead, as kirimasim, Verilator and Ghost do; a
    contested row prints o only from settled(row) on, so both give one output.
    """
    delay, _, start, drive, skew = row
    now, happened = (FIRST_EDGE, True) if start == 'edge' else (3, False)
    lines = [(now, 0, f'start at {now}')]
    updates = {}
    for k in (1, 2):
        cycles = {'now': 0, 'rhs0': 0, 'rhs1': 1, 'rhsk': k}[drive]
        if happened: matures = now + PERIOD * cycles
        elif from_execution and cycles: matures = next_edge(now) + PERIOD * (cycles - 1)
        else: matures = next_edge(now) + PERIOD * cycles
        updates[matures + SKEWS[skew]] = k   # a later drive replaces an earlier one
        wait = {'zero': 0, 'one': 1, 'expr': k}[delay]
        if wait == 0:
            if not happened: now, happened = next_edge(now), True
        else:
            now = (now if happened else next_edge(now) - PERIOD) + PERIOD * wait
            happened = True
        lines.append((now, 0, f'step {k} at {now}'))
    value, shown = 0, 0   # o starts at 0
    for time in sorted(updates):
        if updates[time] != value:
            value = updates[time]
            if not contested(row) or time > settled(row): lines.append((time, 1, f'o={value} at {time}'))
            else: shown = value
    if contested(row):
        lines.append((settled(row), 2, f'o={shown} at {settled(row)}'))
    return sorted(lines, key=lambda item: item[:2])


def reference(row: Row) -> str:
    text = ''.join(line + '\n' for _, _, line in events(row)) + 'final o=2\n'
    assert text == ''.join(line + '\n' for _, _, line in events(row, True)) + 'final o=2\n', row
    return text


def body(row: Row, k: str) -> list[str]:
    delay, _, _, drive, _ = row
    rhs = DRIVES[drive].replace('k', k)
    return [f"cb.o <= {rhs}4'({k});", f'{DELAYS[delay].replace("k", k)};',
            f'$display("step %0d at %0d", {k}, $time);']


def context(row: Row) -> list[str]:
    kind = row[1]
    if kind == 'block': return ['k = 1;', *body(row, 'k'), 'k = 2;', *body(row, 'k')]
    if kind == 'for':
        return ['for (int i = 1; i <= 2; i++) begin', *['  ' + line for line in body(row, 'i')], 'end']
    if kind == 'repeat':
        return ['k = 0;', 'repeat (2) begin', '  k++;', *['  ' + line for line in body(row, 'k')], 'end']
    if kind == 'fork':
        inner = ['k = 1;', *body(row, 'k'), 'k = 2;', *body(row, 'k')]
        return ['fork', '  begin', *['    ' + line for line in inner], '  end', 'join']
    return ['step(1);', 'step(2);']


def source(row: Row) -> str:
    _, kind, start, _, skew = row
    output = 'output #2 o;' if skew == 'skew2' else 'output o;'
    lines = [f'module {case_name(row)};', "  bit clk = 1'b0;", "  logic [3:0] o = 4'd0;"]
    if kind in ('block', 'repeat', 'fork'): lines.append('  int k;')
    lines += ['  always #5 clk = ~clk;', '  default clocking cb @(posedge clk);', f'    {output}',
              '  endclocking']
    if contested(row):
        lines += [f'  always @(o) if ($time > {settled(row)}) $display("o=%0d at %0d", o, $time);',
                  f'  initial #{settled(row)} $strobe("o=%0d at %0d", o, $time);']
    else: lines.append('  always @(o) $display("o=%0d at %0d", o, $time);')
    if kind == 'task':
        lines += ['  task automatic step(int k);', *['    ' + line for line in body(row, 'k')], '  endtask']
    lines += ['  initial begin', '    ' + ('@(cb);' if start == 'edge' else '#3;'),
              '    $display("start at %0d", $time);', *['    ' + line for line in context(row)], '  end',
              '  initial #98 begin', '    $display("final o=%0d", o);', '    $finish;', '  end', 'endmodule']
    return '\n'.join(lines)


CONTEXT_CLAUSE = {'block': '9.3.1', 'for': '12.7.1', 'repeat': '12.7.2', 'fork': '9.3.2', 'task': '13.3'}


def make_case(row: Row) -> Case:
    delay, kind, start, drive, skew = row
    clauses = ['14.11', '14.16', '14.16.2', '14.12', CONTEXT_CLAUSE[kind]]
    if start == 'edge': clauses.append('14.10')
    if skew == 'skew2': clauses.append('14.3')
    return Case(case_name(row), 'Cycle delays and synchronous drives inside procedural statements, started at and '
                'between clocking events',
                ' '.join(clauses),
                'A ##N cycle delay waits for N events of the default clocking, and ##0 waits only when the event '
                'has not occurred yet in the current time step. A synchronous drive executed between clocking '
                'events acts as if executed at the next event; a ## on its right side postpones the update by '
                'that many cycles (##0 has no effect), and the signal changes after the maturing event by the '
                'output skew. Of the drives that mature in the same Re-NBA region, only the last value is '
                'driven, so a value can be skipped. Each step prints its time after the delay, and every change '
                'of o is printed. When the first drive runs between events with a ## on its right side, the '
                'standard can be read as counting from the next event or from the execution time; such a case '
                'prints o once at the time by which both readings have matured, and its changes after that, so '
                'either reading passes.',
                source(row), reference(row), fourstate=False,
                extra={'interaction_model': f'{MODEL.name}@{MODEL.version}',
                       'interaction_values': ' '.join(f'{k}={v}' for k, v in MODEL.values(row).items())})


def cases() -> list[Case]: return [make_case(row) for row in MODEL.select()]
