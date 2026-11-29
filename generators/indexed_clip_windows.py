# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Indexed packed part-selects fill invalid reads and clip writes."""

from itertools import product

from common import Case
from packed_lanes import pattern
from wide_literals import wrap_generated_unsigned_literals

NAME = 'indexed_clip_windows'
VERSION = 1
CHAPTER = 11
SPANS = {7: 5, 32: 17, 33: 17, 65: 33, 129: 65}
LOCATIONS = ('low', 'high', 'outside', 'unknown', 'floating')


def evaluate(indices, word, patch, lower, upper, descending):
    bits = dict(zip(indices, word))
    window = list(range(lower, upper + 1))
    if descending:
        window.reverse()
    read = ''.join(bits.get(i, 'x') for i in window)
    for index, bit in zip(window, patch):
        if index in bits:
            bits[index] = bit
    return read, ''.join(bits[i] for i in indices)


def make_case(width, origin, direction, operator, location):
    span = SPANS[width]
    upper = origin + width - 1
    descending = direction == 'down'
    indices = list(range(origin, upper + 1))
    if descending:
        indices.reverse()
    sign = '+:' if operator == 'plus' else '-:'
    def base_for(low):
        return low if operator == 'plus' else low + span - 1

    name = (f'test_gen_clip_window_w{width}_{"neg" if origin < 0 else "pos"}_'
            f'{direction}_{operator}_{location}')
    seed = pattern(width, 4)
    raw_patch = pattern(span, 9)
    patch = 'z' + raw_patch[1:-1] + 'x'
    valid_low = origin + 1
    seeds = [('inside', str(base_for(valid_low)), valid_low)]
    if location == 'unknown':
        seeds.append((location, "16'sb000000000000x011", None))
    elif location == 'floating':
        seeds.append((location, "16'sb000000000000z011", None))
    else:
        low = {'low': origin - span // 2, 'high': upper - span // 2,
               'outside': upper + 2 if descending else origin - span - 1}[location]
        seeds.append((location, str(base_for(low)), low))
    body = [
        f'module {name};',
        f'  logic [{indices[0]}:{indices[-1]}] immediate, deferred;',
        '  logic signed [15:0] base;',
        '  initial begin',
    ]
    expected = []
    for label, base, low in seeds:
        if low is None:
            read, updated = 'x' * span, seed
        else:
            read, updated = evaluate(indices, seed, patch, low, low + span - 1, descending)
        body += [
            f"    immediate = {width}'b{seed};",
            '    deferred = immediate;',
            f'    base = {base};',
            f'    $display("{label} read=%b/%b", immediate[base {sign} {span}],',
            f'             deferred[base {sign} {span}]);',
            f"    immediate[base {sign} {span}] = {span}'b{patch};",
            f"    deferred[base {sign} {span}] <= {span}'b{patch};",
            "    base = 16'sd0;",
            f'    #1 $display("{label} stored=%b/%b", immediate, deferred);',
        ]
        expected += [f'{label} read={read}/{read}', f'{label} stored={updated}/{updated}']
    body += ['    $finish(0);', '  end', 'endmodule']
    return Case(
        name, 'Clipped indexed packed windows fill reads and update only valid bits',
        '11.5.1 10.4.2',
        'The same vector is tested in bounds and at a clipped or invalid base. Each '
        'declared coordinate contributes its original bit or X to the read. Both '
        'writes preserve bits outside the window or without a valid destination. '
        'Changing the base before the NBA completes checks its captured index.',
        wrap_generated_unsigned_literals('\n'.join(body)), '\n'.join(expected) + '\n',
        fourstate=True,
    )


def cases():
    return [make_case(*row) for row in product(
        SPANS, (-13, 11), ('up', 'down'), ('plus', 'minus'), LOCATIONS,
    )]
