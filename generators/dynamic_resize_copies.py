# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Dynamic-array constructor copies, default filling, and independent storage."""

from itertools import product

from common import Case
from wide_literals import wrap_generated_unsigned_literals

NAME = 'dynamic_resize_copies'
VERSION = 1
CHAPTER = 7
WIDTHS = (31, 33, 65, 129)
FLAVORS = ('bit_known', 'logic_known', 'logic_xz')
SIZES = {
    'from_empty': (0, 3),
    'to_empty': (3, 0),
    'grow': (2, 4),
    'shrink': (4, 2),
    'same': (3, 3),
}


def source_word(width, index, unknown):
    word = ((0xD214B587E0CD35AF << 64) | 0xA13BD936E47282FD) ^ (
        (index + 1) * 0x357A9F0E72B5C4A1)
    bits = list(f'{word % (1 << width):0{width}b}')
    if unknown:
        bits[-1 - index] = 'x'
        bits[0] = 'z'
    return ''.join(bits)


def snapshot(label, source, result):
    return [
        f'{label} source={len(source)} resized={len(result)}',
        *(f'source[{index}]={value}' for index, value in enumerate(source)),
        *(f'resized[{index}]={value}' for index, value in enumerate(result)),
    ]


def make_case(width, flavor, scenario, route):
    name = f'test_gen_dynamic_resize_w{width}_{flavor}_{scenario}_{route}'
    element_type = flavor.split('_')[0]
    old_size, new_size = SIZES[scenario]
    source = [source_word(width, i, flavor == 'logic_xz') for i in range(old_size)]
    resized = (source + [('0' if element_type == 'bit' else 'x') * width] * new_size)[:new_size]
    expected = snapshot('before', source, resized)
    body = [
        f'module {name};',
        f'  {element_type} [{width - 1}:0] source[], resized[];',
        '  int count;',
        '  task automatic show(input string phase);',
        '    $display("%s source=%0d resized=%0d", phase, source.size(), resized.size());',
        '    foreach (source[i]) $display("source[%0d]=%b", i, source[i]);',
        '    foreach (resized[i]) $display("resized[%0d]=%b", i, resized[i]);',
        '  endtask',
        '  initial begin',
        f'    source = new[{old_size}];',
        *(f"    source[{i}] = {width}'b{value};" for i, value in enumerate(source)),
        f'    count = {new_size};',
        '    #1;',
    ]
    if route == 'self':
        body += ['    resized = source;', '    resized = new[count](resized);']
    else:
        body.append('    resized = new[count](source);')
    body += ['    show("before");']
    if old_size:
        body.append("    source[0] = '1;")
        source[0] = '1' * width
    if new_size:
        body.append("    resized[resized.size() - 1] = '0;")
        resized[-1] = '0' * width
    body += ['    show("after");', '    $finish(0);', '  end', 'endmodule']
    expected += snapshot('after', source, resized)
    return Case(
        name, 'Dynamic array construction preserves copied elements and defaults the tail',
        '7.5.1 7.6 6.8',
        'Resize from another array or from the destination itself. The reference keeps '
        'the common prefix, drops excess elements, and fills new bit or logic elements '
        'with their type defaults. Writes to each array are checked independently.',
        wrap_generated_unsigned_literals('\n'.join(body)), '\n'.join(expected) + '\n',
        fourstate=flavor == 'logic_xz' or element_type == 'logic' and new_size > old_size,
    )


def cases():
    return [
        make_case(width, flavor, scenario, route)
        for width, flavor, scenario, route in product(WIDTHS, FLAVORS, SIZES, ('copy', 'self'))
        if (flavor, scenario) != ('logic_xz', 'from_empty')
    ]
