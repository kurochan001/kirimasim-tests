# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Indexed part-select results stay unsigned until explicitly signed."""

from itertools import product

from common import Case
from packed_lanes import pattern
from wide_literals import wrap_generated_unsigned_literals

NAME = 'select_signed_context'
VERSION = 1
CHAPTER = 11
WIDTHS = (7, 31, 32, 33, 63, 65, 129)
TO_BIT = str.maketrans('xz', '00')


def make_case(width, layout, order, operator, state):
    name = f'test_gen_select_signed_w{width}_{layout}_{order}_{operator}_{state}'
    extent = 2 * width + 5
    low, high = -7, extent - 8
    ascending = order == 'up'
    bound = f'[{low}:{high}]' if ascending else f'[{high}:{low}]'
    indices = list(range(low, high + 1))
    if not ascending:
        indices.reverse()
    source = 'source' if layout == 'flat' else 'source.payload'
    symbol = '+:' if operator == 'plus' else '-:'
    part = f'{source}[position {symbol} {width}]'
    extension = 11
    if layout == 'flat':
        declaration = [f'  logic signed {bound} source;']
    else:
        declaration = [
            '  struct packed {',
            '    logic [2:0] tag;',
            f'    logic signed {bound} payload;',
            '  } source;',
        ]
    body = [
        f'module {name};', *declaration,
        '  int position;',
        f'  logic signed [{width + extension - 1}:0] unsigned_read, signed_read;',
        f"  logic signed [{width + extension - 1}:0] threshold = '0;",
        f'  bit signed [{width + extension - 1}:0] two_state;',
        '  initial begin',
    ]
    expected = []
    for phase, lower in enumerate((low + 2, low + width + 3)):
        positions = list(range(lower, lower + width))
        if not ascending:
            positions.reverse()
        read = ('10'[phase] if state == 'known' else 'xz'[phase]) + pattern(width - 1, phase + 6)
        bits = dict(zip(indices, pattern(extent, phase + 9)))
        bits.update(zip(positions, read))
        stimulus = ''.join(bits[i] for i in indices)
        position = lower if operator == 'plus' else lower + width - 1
        body += [
            f"    {source} = {extent}'b{stimulus};",
            f'    position = {position};',
            f'    unsigned_read = {part};',
            f'    signed_read = $signed({part});',
            f'    two_state = $signed({part});',
            f'    $display("p{phase} part=%b", {part});',
            '    $display("unsigned=%b signed=%b bit=%b", unsigned_read, signed_read, two_state);',
            f'    $display("less=%b/%b", {part} < threshold,',
            f'             $signed({part}) < threshold);',
        ]
        unsigned = '0' * extension + read
        signed = read[0] * extension + read
        less = f'0/{read[0]}' if state == 'known' else 'x/x'
        expected += [
            f'p{phase} part={read}',
            f'unsigned={unsigned} signed={signed} bit={signed.translate(TO_BIT)}',
            f'less={less}',
        ]
    body += ['    $finish(0);', '  end', 'endmodule']
    return Case(
        name, 'Indexed part-selects stay unsigned until an explicit signing cast',
        '11.8.1 11.8.2 11.5.1 11.4.4 6.24.1 6.11.2',
        'Select two in-bounds windows of a signed vector or a signed packed member. '
        'The direct result extends with zeros. An explicit signing cast extends '
        'the selected high bit before any bit-storage conversion. The comparison '
        'with signed zero also observes the sign independently of the assignment.',
        wrap_generated_unsigned_literals('\n'.join(body)), '\n'.join(expected) + '\n',
        fourstate=state == 'xz',
    )


def cases():
    return [make_case(*row) for row in product(
        WIDTHS, ('flat', 'record'), ('up', 'down'), ('plus', 'minus'), ('known', 'xz'),
    )]
