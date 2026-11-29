# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Resolve an unpacked inout array by matching its positions at both ends."""

from itertools import product

from common import Case
from wide_literals import wrap_generated_unsigned_literals

NAME = 'inout_array_resolution'
VERSION = 1
CHAPTER = 23
WIDTHS = (1, 7, 33, 65)
LAYOUTS = ('equal', 'shifted', 'reversed', 'negative')
NET_TYPES = ('wire', 'wand', 'wor')
PHASES = (('outer', True, False), ('both', True, True),
          ('inner', False, True), ('open', False, False))


def spread(pattern, width):
    return (pattern * ((width + len(pattern) - 1) // len(pattern)))[:width]


def resolve(lhs, rhs, kind):
    if lhs == 'z' or lhs == rhs:
        return rhs
    if rhs == 'z':
        return lhs
    if kind == 'wand' and '0' in (lhs, rhs):
        return '0'
    if kind == 'wor' and '1' in (lhs, rhs):
        return '1'
    return 'x'


def make_case(width, count, layout, kind):
    name = f'test_gen_inout_array_w{width}_n{count}_{layout}_{kind}'
    inner = list(range(count - 1, -1, -1))
    outer = {
        'equal': inner,
        'shifted': list(range(count + 3, 3, -1)),
        'reversed': list(range(7, 7 + count)),
        'negative': list(range(-1, -1 - count, -1)),
    }[layout]
    outside_words = [spread(pattern, width) for pattern in ('01xz0110', '11z100xz', 'z')]
    inside_words = [
        spread(pattern, width)
        for pattern in ('10z001x1', 'z' if count == 3 else '10x001z1', '1xz10010')
    ]
    body = [
        f'module array_peer(input bit drive, inout {kind} [{width - 1}:0] bus '
        f'[{inner[0]}:{inner[-1]}]);',
        *(f"  assign bus[{index}] = drive ? {width}'b{bits} : 'z;"
          for index, bits in zip(inner, inside_words) if set(bits) != {'z'}),
        'endmodule',
        '',
        f'module {name};',
        '  bit outer_enable = 1, inner_enable = 0;',
        f'  {kind} [{width - 1}:0] bus [{outer[0]}:{outer[-1]}];',
        '  array_peer dut(inner_enable, bus);',
        *(f"  assign bus[{index}] = outer_enable ? {width}'b{bits} : 'z;"
          for index, bits in zip(outer, outside_words) if set(bits) != {'z'}),
        '  task automatic show(input string phase);',
        *(f'    $display("%s lane {i} outer=%b inner=%b", phase, '
          f'bus[{outside}], dut.bus[{inside}]);'
          for i, (outside, inside) in enumerate(zip(outer, inner))),
        '  endtask',
        '  initial begin',
        '    #1 show("outer");',
        '    inner_enable = 1;',
        '    #1 show("both");',
        '    outer_enable = 0;',
        '    #1 show("inner");',
        '    inner_enable = 0;',
        '    #1 show("open");',
        '    $finish(0);',
        '  end',
        'endmodule',
    ]
    expected = []
    for phase, outer_enable, inner_enable in PHASES:
        for lane in range(count):
            outside = outside_words[lane] if outer_enable else 'z' * width
            inside = inside_words[lane] if inner_enable else 'z' * width
            value = ''.join(resolve(a, b, kind) for a, b in zip(outside, inside))
            expected.append(f'{phase} lane {lane} outer={value} inner={value}')
    return Case(
        name, 'Unpacked inout nets resolve drivers by declaration position',
        '23.3.3.3 23.3.3.5 23.3.3.7 6.6.1 6.6.3',
        'Equal-length inout arrays connect by declaration position. Each phase checks all '
        'packed bits from both scopes with outer, combined, inner, or no active drivers. '
        'Equal, offset, reversed and negative ranges use wire, wired-AND or wired-OR '
        'resolution. A third lane distinguishes omitted drivers from positional changes.',
        wrap_generated_unsigned_literals('\n'.join(body)), '\n'.join(expected) + '\n',
        fourstate=True,
    )


def cases():
    return [make_case(*row) for row in product(WIDTHS, (2, 3), LAYOUTS, NET_TYPES)]
