# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Packed DPI open-array elements across input, inout and output calls."""

from itertools import product

from common import Case
from packed_lanes import pattern
from wide_literals import wrap_generated_unsigned_literals

NAME = 'dpi_packed_array_modes'
VERSION = 1
CHAPTER = 35
WIDTHS = (31, 32, 33, 65, 129)
MODES = ('input', 'inout', 'output')


def transfer(word, ordinal, mode, kind):
    states = '01zx'
    result = []
    for pos, bit in enumerate(reversed(word)):
        if mode == 'output':
            value = ((pos + ordinal) % 2 if kind == 'bit' else (pos + 2 * ordinal) % 4)
        else:
            value = states.index(bit)
            if mode == 'inout' and (pos + ordinal) % 3 == 0:
                value ^= 1
        result.append(states[value])
    return ''.join(reversed(result))


def make_case(width, rank, layout, kind, mode):
    name = f'test_gen_dpi_packed_modes_w{width}_r{rank}_{layout}_{kind}_{mode}'
    dimensions = ((0, 1), (0, 1)) if layout == 'normal' else ((4, 3), (-2, -1))
    dimensions = dimensions[:rank]
    indices = list(product(*dimensions))
    ranges = ''.join(f'[{left}:{right}]' for left, right in dimensions)
    inputs = []
    for row in range(len(indices)):
        bits = pattern(width, row + 4)
        if kind == 'logic':
            bits = 'z' + bits[1:width // 2] + 'x' + bits[width // 2 + 1:]
        inputs.append(bits)
    body = [
        f'module {name};',
        f'  import "DPI-C" function void packed_transfer_{kind}(',
        f'    {mode} {kind} [{width - 1}:0] data{"[]" * rank},',
        '    input int rank, input int width, input int mode);',
        f'  {kind} [{width - 1}:0] data{ranges};',
        '  initial begin',
    ]

    def subscript(row):
        return ''.join(f'[{i}]' for i in row)

    for key, word in zip(indices, inputs):
        body.append(f"    data{subscript(key)} = {width}'b{word};")
    body.append(f'    packed_transfer_{kind}(data, {rank}, {width}, {MODES.index(mode)});')
    for key in indices:
        index = subscript(key)
        body.append(f'    $display("sv{index}=%b", data{index});')
    body += ['    $finish(0);', '  end', 'endmodule']
    expected = [f'rank={rank}', *(f'bounds={left}:{right}' for left, right in dimensions)]
    if mode != 'output':
        expected += [f'c{ordinal}={word}' for ordinal, word in enumerate(inputs)]
    expected += [f'sv{subscript(key)}={transfer(word, n, mode, kind)}'
                 for n, (key, word) in enumerate(zip(indices, inputs))]
    return Case(
        name, 'DPI packed open array calls preserve element position and canonical value words',
        '35.5.6.1 H.12.5 H.12.1 H.7.7',
        'Read and write packed elements through the one- or two-index APIs using '
        'the actual array bounds. Input observes every element, inout modifies '
        'selected value-plane bits, and output writes without reading initial values. '
        'Complete SV values check word-boundary bits and both logic planes.',
        wrap_generated_unsigned_literals('\n'.join(body)), '\n'.join(expected) + '\n',
        fourstate=kind == 'logic', extra={'dpi_c': '@../../ch35/dpi_packed_array_modes.c'},
    )


def cases():
    return [make_case(*row) for row in product(
        WIDTHS, (1, 2), ('normal', 'offset'), ('bit', 'logic'), MODES,
    )]
