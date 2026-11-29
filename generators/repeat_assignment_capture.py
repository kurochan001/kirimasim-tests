# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Blocking and nonblocking target capture for intra-assignment repeats."""

from itertools import product

from common import Case
from nba_boundaries import put
from packed_lanes import pattern
from wide_literals import wrap_generated_unsigned_literals

NAME = 'repeat_assignment_capture'
VERSION = 1
CHAPTER = 9
WIDTHS = (4, 31, 33, 65, 129)
COUNTS = {
    'zero': ("4'sd0", 0),
    'negative': ("-4'sd2", 0),
    'unknown': ("4'sb0x01", 0),
    'highz': ("4'sb0z01", 0),
    'one': ("4'sd1", 1),
    'three': ("4'sd3", 3),
}
EVENT_ROWS = tuple(('edge', count) for count in COUNTS) + (('named', 'one'), ('named', 'three'))


def make_case(width, layout, flavor, event_row):
    event_kind, count_name = event_row
    count, wait_count = COUNTS[count_name]
    name = f'test_gen_repeat_capture_w{width}_{layout}_{flavor}_{event_kind}_{count_name}'
    captured = pattern(width, 9)
    if flavor == 'xz':
        captured = 'x' + captured[1:-1] + 'z'
    # Keep both observed destinations distinguishable from the captured value.
    initial_word = (('0' if captured[0] != '0' else '1') * width)
    if layout == 'array':
        storage = f'  logic [{width - 1}:0] blocking_target[-2:0], nba_target[-2:0];'
        first, second = -2, 0
        selection = '[position]'
        output_args = '{0}[-2], {0}[-1], {0}[0]'
        initial = initial_word * 3
        initialize = [
            "    foreach (blocking_target[i]) begin",
            f"      blocking_target[i] = {width}'b{initial_word};",
            f"      nba_target[i] = {width}'b{initial_word};",
            "    end",
        ]
    else:
        bits = 2 * width + 9
        storage = f'  logic [{bits - 1}:0] blocking_target, nba_target;'
        first, second = 2, width + 4
        selection = f'[position +: {width}]'
        output_args = '{0}'
        initial = ('01001' + initial_word + '11' + initial_word + '01')
        initialize = [
            f"    blocking_target = {bits}'b{initial};",
            f"    nba_target = {bits}'b{initial};",
        ]
    values_format = '%b%b%b' if layout == 'array' else '%b'
    event = 'posedge clock_bit' if event_kind == 'edge' else 'pulse'
    body = [
        '`timescale 1ns/1ns',
        f'module {name};',
        ('  bit clock_bit = 0;' if event_kind == 'edge' else '  event pulse;'),
        f'  int position = {first};',
        f'  logic signed [3:0] repeat_count = {count};',
        f'  logic [{width - 1}:0] payload;',
        storage,
        '  time blocking_done = 0, caller_returned = 0;',
        '',
        '  initial begin',
        '    #1;',
        f'    blocking_target{selection} = repeat (repeat_count) @({event}) payload;',
        '    blocking_done = $time;',
        '  end',
        '  initial begin',
        '    #1;',
        f'    nba_target{selection} <= repeat (repeat_count) @({event}) payload;',
        '    caller_returned = $time;',
        '  end',
        '',
        '  task automatic show(input string phase);',
        '    $display("%s times=%0d/%0d", phase, blocking_done, caller_returned);',
        f'    $display("blocking={values_format}", {output_args.format("blocking_target")});',
        f'    $display("nba={values_format}", {output_args.format("nba_target")});',
        '  endtask',
        '  initial begin',
        *initialize,
        f"    payload = {width}'b{captured};",
        '    #2 show("armed");',
        f'    position = {second};',
        '    payload = ~payload;',
        "    repeat_count = 4'sd5;",
    ]
    for ordinal, label in enumerate(('first', 'second', 'third')):
        if event_kind == 'edge':
            body.append('    #1 clock_bit = 1;')
        else:
            body.append('    #1 -> pulse;')
        body.append(f'    #1 show("{label}");')
        if event_kind == 'edge' and ordinal < 2:
            body.append('    clock_bit = 0;')
    body += ['    $finish(0);', '  end', 'endmodule']

    expected = []
    for observed_count, phase in enumerate(('armed', 'first', 'second', 'third')):
        done = observed_count >= wait_count
        time = (1 if wait_count == 0 else 2 * wait_count + 1) if done else 0
        blocking, nba = initial, initial
        if done:
            from_end = wait_count > 0
            if layout == 'array':
                blocking = initial_word * 2 + captured if from_end else captured + initial_word * 2
                nba = captured + initial_word * 2
            else:
                blocking = put(initial, second if from_end else first, captured)
                nba = put(initial, first, captured)
        expected += [f'{phase} times={time}/1', f'blocking={blocking}', f'nba={nba}']
    return Case(
        name, 'Repeated intra-assignment event controls preserve values and select the correct target',
        '9.4.5 10.4.1 10.4.2',
        'Separate time slots order registration, mutation, counted events and observations. '
        'Both assignments capture the original payload and repeat count. The blocking '
        'assignment selects its destination at the last event while the NBA uses the '
        'original destination. Zero, negative, X and Z counts act without waiting. '
        'The fixed array or packed output includes unchanged guards.',
        wrap_generated_unsigned_literals('\n'.join(body)), '\n'.join(expected) + '\n',
        fourstate=flavor == 'xz' or count_name in ('unknown', 'highz'),
    )


def cases():
    return [
        make_case(*row) for row in product(WIDTHS, ('array', 'slice'), ('known', 'xz'), EVENT_ROWS)
    ]
