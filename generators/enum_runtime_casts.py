# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Dynamic enum membership checks preserve the destination on failure."""

from itertools import product

from common import Case
from packed_lanes import pattern
from wide_literals import wrap_generated_unsigned_literals

NAME = 'enum_runtime_casts'
VERSION = 1
CHAPTER = 6
WIDTHS = (7, 31, 32, 33, 65, 129)


def make_case(width, signedness, target, state, route):
    name = f'test_gen_enum_runtime_w{width}_{signedness}_{target}_{state}_{route}'
    zero = '0' * width
    high = '10' + pattern(width - 2, 9)
    other = ('01' + pattern(width - 2, 6) if state == 'known'
             else '0x' + pattern(width - 3, 6) + 'z')
    high_miss = '11' + high[2:]
    other_miss = other[:-1] + ('0' if other[-1] == '1' else '1') if state == 'known' else (
        '0z' + other[2:])
    enum_values = {zero, high, other}

    if target == 'scalar':
        declaration = ['  enum_t value, guard;']
        destination, control = 'value', 'guard'
    elif target == 'array':
        declaration = ['  enum_t bank[-1:1];', '  int index;']
        destination, control = 'bank[index]', 'bank[0]'
    else:
        declaration = ['  struct { enum_t value, guard; } record_value;']
        destination, control = 'record_value.value', 'record_value.guard'
    body = [
        f'module {name};',
        f'  typedef logic {signedness} [{width - 1}:0] base_t;',
        '  typedef enum base_t {',
        f"    CLEAR = {width}'b{zero},",
        f"    HIGH = {width}'b{high},",
        f"    OTHER = {width}'b{other}",
        '  } enum_t;',
        *declaration,
        '  base_t source;',
        '  int result, evaluations = 0;',
    ]
    if route == 'function':
        body += [
            '  function automatic base_t observed(input base_t value_in);',
            '    evaluations++;',
            '    return value_in;',
            '  endfunction',
        ]
    body.append('  initial begin')
    if target == 'array':
        body.append('    index = -1;')
    body += [f'    {destination} = CLEAR;', f'    {control} = HIGH;']
    expected = []
    expression = 'observed(source)' if route == 'function' else 'source'
    current = zero
    for ordinal, (label, value) in enumerate((
        ('unknown_encoding', high_miss), ('high', high), ('high_miss', high_miss),
        ('other', other), ('other_miss', other_miss), ('clear', zero),
    ), 1):
        status = value in enum_values
        if status:
            current = value
        body += [
            f"    source = {width}'b{value};",
            f'    result = $cast({destination}, {expression});',
            f'    $display("{label} ok=%0d value=%b guard=%b evaluations=%0d",',
            f'             result, {destination}, {control}, evaluations);',
        ]
        evaluations = ordinal if route == 'function' else 0
        expected.append(f'{label} ok={int(status)} value={current} guard={high} evaluations={evaluations}')
    body += ['    $finish(0);', '  end', 'endmodule']
    return Case(
        name, 'Dynamic enum casts check complete encodings and preserve failed targets',
        '6.24.2 6.19 6.19.3',
        'Check runtime membership for same-width encodings. Bad values share much '
        'of their encoding with a member, including common low bits or different '
        'X/Z states. The destination and a neighboring guard are checked after '
        'every attempt. Calling the value-producing function records each evaluation.',
        wrap_generated_unsigned_literals('\n'.join(body)), '\n'.join(expected) + '\n',
        fourstate=state == 'xz',
    )


def cases():
    return [make_case(*row) for row in product(
        WIDTHS, ('signed', 'unsigned'), ('scalar', 'array', 'record'),
        ('known', 'xz'), ('variable', 'function'),
    )]
