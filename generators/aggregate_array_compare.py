# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Unpacked array equality compares element positions and four-state values."""

from itertools import product

from common import Case
from packed_lanes import pattern
from wide_literals import wrap_generated_unsigned_literals

NAME = 'aggregate_array_compare'
VERSION = 1
CHAPTER = 7
WIDTHS = (7, 32, 33, 65, 129)


def compare(left, right):
    pairs = tuple(zip(left, right))
    mismatch = any(a != b and a in '01' and b in '01' for a, b in pairs)
    unknown = any(a in 'xz' or b in 'xz' for a, b in pairs)
    equal = '0' if mismatch else 'x' if unknown else '1'
    return equal + {'0': '1', '1': '0', 'x': 'x'}[equal] + ('10' if left == right else '01')


def make_case(width, container, layout, element, state):
    name = f'test_gen_aggregate_cmp_w{width}_{container}_{layout}_{element}_{state}'
    payload_width = width + (3 if element == 'record' else 0)
    left_indices = [-2, -1, 0, 1] if container == 'fixed' else list(range(4))
    right_indices = [7, 6, 5, 4] if container == 'fixed' else list(range(4))
    a_positions = range(4) if layout == 'whole' else range(1, 3)
    b_positions = range(4) if layout == 'whole' else range(2)
    a_selected = [left_indices[i] for i in a_positions]
    b_selected = [right_indices[i] for i in b_positions]
    seed = [pattern(payload_width, i + 3) for i in range(4)]
    left = dict(zip(left_indices, seed))
    right = dict(zip(right_indices, reversed(seed)))
    for a, b in zip(a_selected, b_selected):
        right[b] = left[a]
    if element == 'record':
        declaration = [
            '  typedef struct packed {',
            f'    logic [{width - 1}:0] payload;',
            '    logic [2:0] tag;',
            '  } cell_t;',
        ]
    else:
        declaration = [f'  typedef logic [{width - 1}:0] cell_t;']
    if container == 'fixed':
        arrays = ['  cell_t a[-2:1], b[7:4];']
        setup = []
    elif container == 'dynamic':
        arrays = ['  cell_t a[], b[];']
        setup = ['    a = new[4];', '    b = new[4];']
    else:
        arrays = ['  cell_t a[$], b[$];']
        setup = ["    a = '{'0, '0, '0, '0};", "    b = '{'0, '0, '0, '0};"]

    def operand(name, positions):
        return name if layout == 'whole' else f'{name}[{positions[0]}:{positions[-1]}]'

    def packed(name, positions):
        return '{' + ', '.join(f'{name}[{i}]' for i in positions) + '}'

    left_operand, right_operand = operand('a', a_selected), operand('b', b_selected)
    packed_width = payload_width * len(a_selected)
    body = [
        f'module {name};', *declaration, *arrays,
        '  task automatic show(input string phase);',
        f'    logic [{packed_width - 1}:0] pa, pb;',
        f'    pa = {packed("a", a_selected)};',
        f'    pb = {packed("b", b_selected)};',
        '    $display("%s array=%b%b%b%b packed=%b%b%b%b", phase,',
        f'             {left_operand} == {right_operand}, {left_operand} != {right_operand},',
        f'             {left_operand} === {right_operand}, {left_operand} !== {right_operand},',
        '             pa == pb, pa != pb, pa === pb, pa !== pb);',
        '  endtask',
        '  initial begin', *setup,
    ]
    for name_, bank in (('a', left), ('b', right)):
        body.extend(f"    {name_}[{index}] = {payload_width}'b{data};"
                    for index, data in bank.items())
    expected = []

    def observe(label):
        args = (''.join(bank[i] for i in positions) for bank, positions in
                ((left, a_selected), (right, b_selected)))
        value = compare(*args)
        body.append(f'    show("{label}");')
        expected.append(f'{label} array={value} packed={value}')

    def mutate(bank, name_, index, data):
        bank[index] = data
        body.append(f"    {name_}[{index}] = {payload_width}'b{data};")

    observe('equal')
    a0, b0 = a_selected[0], b_selected[0]
    if state == 'xz':
        mutate(left, 'a', a0, 'x' + left[a0][1:])
        mutate(right, 'b', b0, 'x' + right[b0][1:])
        observe('same_unknown')
        mutate(right, 'b', b0, 'z' + right[b0][1:])
        observe('different_unknown')
    b1 = b_selected[-1]
    changed = right[b1][:-1] + ('0' if right[b1][-1] == '1' else '1')
    mutate(right, 'b', b1, changed)
    observe('different')
    for a, b in zip(a_selected, b_selected):
        mutate(left, 'a', a, seed[left_indices.index(a)])
        mutate(right, 'b', b, left[a])
    observe('restored')
    body += ['    $finish(0);', '  end', 'endmodule']
    return Case(
        name, 'Unpacked array equality compares positions and preserves unknown results',
        '7.4.6 7.4.5 11.2.2 11.4.5',
        'Compare whole arrays or equal-length sections and print all four equality '
        'results beside a packed reference built from the same positions. The cases '
        'exercise equal values, identical or different unknowns and definite '
        'mismatches. The expected comparison is calculated from the observed order '
        'of the elements and both four-state bit values.',
        wrap_generated_unsigned_literals('\n'.join(body)), '\n'.join(expected) + '\n',
        fourstate=state == 'xz',
    )


def cases():
    return [make_case(*row) for row in product(
        WIDTHS, ('fixed', 'dynamic', 'queue'), ('whole', 'slice'),
        ('vector', 'record'), ('known', 'xz'),
    )]
