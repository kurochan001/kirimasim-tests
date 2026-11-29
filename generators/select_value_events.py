# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Explicit value-change events distinguish selected data from neighbors."""

from itertools import product

from common import Case
from packed_lanes import pattern
from wide_literals import wrap_generated_unsigned_literals

NAME = 'select_value_events'
VERSION = 1
CHAPTER = 9
WIDTHS = (7, 33, 65, 129)


def make_case(width, layout, mode, state):
    name = f'test_gen_select_event_w{width}_{layout}_{mode}_{state}'
    if layout in ('unpacked', 'unpacked_zero'):
        origin = -2 if layout == 'unpacked' else 0
        declaration = [f'  logic [{width - 1}:0] bank[{origin}:{origin + 2}];']
        selected, neighbor, guard = (f'bank[{index}]' for index in range(origin, origin + 3))
        guard_value = pattern(width, 13)
    elif layout == 'packed_rows':
        declaration = [f'  logic [2:0][{width - 1}:0] bank;']
        selected, neighbor, guard = 'bank[2]', 'bank[1]', 'bank[0]'
        guard_value = pattern(width, 13)
    elif layout == 'slice':
        declaration = [f'  logic [{2 * width + 3}:0] bank;']
        selected = f'bank[{width - 1}:0]'
        neighbor = f'bank[{2 * width - 1}:{width}]'
        guard = f'bank[{2 * width + 3}:{2 * width}]'
        guard_value = '1011'
    else:
        declaration = [
            '  struct packed {',
            f'    logic [{width - 1}:0] watched, adjacent;',
            '    logic [3:0] guard;',
            '  } bank;',
        ]
        selected, neighbor, guard = 'bank.watched', 'bank.adjacent', 'bank.guard'
        guard_value = '1011'
    initial = '0' * width
    first = '1' + pattern(width - 1, 5)
    middle = width // 2
    if state == 'xz':
        # A lone X-to-Z transition is a change even though both bits are unknown.
        first = first[:middle] + 'x' + first[middle + 1:]
        second = first[:middle] + 'z' + first[middle + 1:]
    else:
        second = first[:middle] + ('0' if first[middle] == '1' else '1') + first[middle + 1:]
    other = '1' + pattern(width - 1, 11)
    operator = {'blocking': '=', 'nba': '<=', 'delayed': '<= #1'}[mode]
    body = [
        '`timescale 1ns/1ns', f'module {name};', *declaration,
        '  bit armed = 0;',
        '  int watched_count = 0, adjacent_count = 0;',
        f"  logic [{width - 1}:0] watched_value = '0, adjacent_value = '0;",
        f'  always @({selected}) begin',
        '    if (armed) begin',
        '      watched_count++;',
        f'      watched_value = {selected};',
        '    end',
        '  end',
        f'  always @({neighbor}) begin',
        '    if (armed) begin',
        '      adjacent_count++;',
        f'      adjacent_value = {neighbor};',
        '    end',
        '  end',
        '  task automatic show(input string phase);',
        f'    $display("%s data=%b/%b guard=%b", phase, {selected}, {neighbor}, {guard});',
        '    $display("hits=%0d/%0d captured=%b/%b",',
        '             watched_count, adjacent_count, watched_value, adjacent_value);',
        '  endtask',
        '  initial begin',
        f"    {selected} = '0;",
        f"    {neighbor} = '0;",
        f"    {guard} = {len(guard_value)}'b{guard_value};",
        '    #1 armed = 1;',
        '    #1;',
    ]
    targets = {'watched': selected, 'adjacent': neighbor}
    values = dict.fromkeys(targets, initial)
    hits = dict.fromkeys(targets, 0)
    expected = []
    changes = [
        ('change', 'watched', first), ('neighbor', 'adjacent', other),
        ('same', 'watched', first), ('one_bit', 'watched', second),
        ('restore', 'watched', initial),
    ]
    for label, target, value in changes:
        body += [
            f"    {targets[target]} {operator} {width}'b{value};",
            f'    #2 show("{label}");',
        ]
        hits[target] += values[target] != value
        values[target] = value
        a, b = values['watched'], values['adjacent']
        expected += [
            f'{label} data={a}/{b} guard={guard_value}',
            f'hits={hits["watched"]}/{hits["adjacent"]} captured={a}/{b}',
        ]
    body += ['    $finish(0);', '  end', 'endmodule']
    return Case(
        name, 'Selected value change events fire for the changed value and ignore unchanged writes',
        '9.4.2 4.4.2.4 10.4.2',
        'Explicit event controls observe two disjoint selections. A neighbor write '
        'and a repeated write of the same value leave the watched count unchanged. '
        'The second update to the watched value changes one bit and can change only '
        'its X/Z state. Each observation checks the storage and the observer payload '
        'after a separate time step.',
        wrap_generated_unsigned_literals('\n'.join(body)), '\n'.join(expected) + '\n',
        fourstate=state == 'xz',
    )


def cases():
    return [make_case(*row) for row in product(
        WIDTHS, ('unpacked', 'unpacked_zero', 'packed_rows', 'slice', 'record'),
        ('blocking', 'nba', 'delayed'), ('known', 'xz'),
    )]
