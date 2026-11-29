# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Soft packed union overlays preserve bits outside the selected member."""

from itertools import product

from common import Case
from packed_lanes import pattern
from wide_literals import wrap_generated_unsigned_literals

NAME = 'soft_union_overlay'
VERSION = 1
CHAPTER = 7
WIDTHS = (7, 31, 32, 33, 65, 129)


def make_case(width, layout, direction, mode, state):
    name = f'test_gen_soft_overlay_w{width}_{layout}_{direction}_{mode}_{state}'
    total = width + 9
    indices = f'[-3:{width - 4}]' if direction == 'up' else f'[{width + 4}:5]'
    operator = '=' if mode == 'blocking' else '<='
    prefix, suffix = '10110', '011'
    current = pattern(total, 3)
    replacement = pattern(width, 9)
    bit_write = pattern(width, 11)
    tag_write = '1001'
    if state == 'xz':
        current = 'z' + current[1:-2] + 'zx'
        replacement = 'x' + replacement[1:-1] + 'z'
        bit_write = 'z' + bit_write[1:-1] + 'x'
        tag_write = 'x01z'
    u = 'wrapper.item' if layout == 'wrapped' else 'item'
    body = [
        f'module {name};',
        '  typedef struct packed {',
        '    logic [3:0] tag;',
        f'    logic [{width - 1}:0] payload;',
        '  } record_t;',
        '  typedef union soft {',
        f'    logic [{total - 1}:0] wide;',
        f'    logic {indices} word_view;',
        f'    bit {indices} bit_view;',
        '    record_t record_view;',
        '  } overlay_t;',
    ]
    if layout == 'wrapped':
        body += [
            '  struct packed {',
            '    logic [4:0] head;',
            '    overlay_t item;',
            '    logic [2:0] tail;',
            '  } wrapper;',
        ]
    else:
        body.append('  overlay_t item;')
    body += [
        f'  logic [{width - 1}:0] bit_input;',
        '  task automatic show(input string phase);',
        f'    $display("%s all=%b", phase, {u}.wide);',
        '    $display("word=%b bit=%b tag=%b",',
        f'             {u}.word_view, {u}.bit_view, {u}.record_view.tag);',
    ]
    if layout == 'wrapped':
        body.append('    $display("wrapper=%b/%b", wrapper.head, wrapper.tail);')
    body += ['  endtask', '  initial begin', f"    {u}.wide = {total}'b{current};"]
    if layout == 'wrapped':
        body += [f"    wrapper.head = 5'b{prefix};", f"    wrapper.tail = 3'b{suffix};"]
    expected = []

    def observe(label, delay=True):
        body.append(f'    {"#1 " if delay else ""}show("{label}");')
        word = current[-width:]
        tag = current[-width-4:-width]
        expected.extend((f'{label} all={current}', f'word={word} bit={word.translate(MAP)} tag={tag}'))
        if layout == 'wrapped':
            expected.append(f'wrapper={prefix}/{suffix}')

    observe('seed', delay=False)
    body.append(f"    {u}.word_view {operator} {width}'b{replacement};")
    current = current[:-width] + replacement
    observe('logic_write')
    body.append(f"    {u}.record_view.tag {operator} 4'b{tag_write};")
    current = current[:-width-4] + tag_write + current[-width:]
    observe('tag_write')
    body.extend((f"    bit_input = {width}'b{bit_write};", f'    {u}.bit_view {operator} bit_input;'))
    current = current[:-width] + bit_write.translate(MAP)
    observe('bit_write')
    body += ['    $finish(0);', '  end', 'endmodule']
    return Case(
        name, 'Soft packed union member writes preserve the surrounding bits',
        '7.3.1 7.2.1 6.11.2 10.4.2',
        'A narrow member occupies the least significant bits. Assignments through '
        'a logic member, a packed record field and a bit member preserve all other '
        'bits. The bit member converts X and Z on reads and writes. Wrapped '
        'variants also check both enclosing struct fields after each update.',
        wrap_generated_unsigned_literals('\n'.join(body)), '\n'.join(expected) + '\n',
        fourstate=state == 'xz',
    )


MAP = str.maketrans('xz', '00')


def cases():
    return [make_case(*row) for row in product(
        WIDTHS, ('local', 'wrapped'), ('up', 'down'), ('blocking', 'nba'), ('known', 'xz'),
    )]
