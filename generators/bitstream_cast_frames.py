# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Bit-stream casts resize arrays and unpack framed payloads in order."""

from itertools import product

from common import Case
from packed_lanes import pattern
from wide_literals import wrap_generated_unsigned_literals

NAME = 'bitstream_cast_frames'
VERSION = 1
CHAPTER = 6
WIDTHS = (31, 33, 65, 129)
LAYOUTS = ('dynamic', 'queue', 'frame_dynamic', 'frame_queue', 'frame_fixed', 'greedy')
TO_BIT = str.maketrans('xz', '00')


def make_case(width, layout, count, state):
    name = f'test_gen_bitstream_frame_w{width}_{layout}_n{count}_{state}'
    framed = layout.startswith('frame_') or layout == 'greedy'
    fixed = layout == 'frame_fixed'
    words = 'value.words' if framed else 'value'
    dimension = ('[$]' if layout in ('queue', 'frame_queue') else
                 f'[{count + 4}:5]' if fixed else '[]')
    element = 'bit' if state == 'to_bit' else 'logic'
    second_count = (count if fixed else
                    count - 1 if framed else {1: 4, 2: 1, 4: 2}[count])
    body = [f'module {name};', f'  typedef {element} [{width - 1}:0] word_t;']
    if framed:
        body += ['  typedef struct {', '    logic [2:0] head;',
                 f'    word_t words{dimension};']
        if layout == 'greedy':
            body.append('    word_t spare[$];')
        body += ['    logic [1:0] tail;', '  } frame_t;']
    else:
        body.append(f'  typedef word_t frame_t{dimension};')
    body.append('  frame_t value;')
    observations = []
    expected = []
    for phase, size in enumerate((count, second_count)):
        head = ('101', '011')[phase] if state == 'known' else ('1xz', 'zx0')[phase]
        tail = ('10', '01')[phase] if state == 'known' else ('z1', '0x')[phase]
        if not framed:
            head = tail = ''
        payload = [pattern(width, i + 3 + phase * 5) for i in range(size)]
        if state != 'known':
            payload = ['x' + word[1:-1] + 'z' for word in payload]
        packed = head + ''.join(payload) + tail
        converted = [word.translate(TO_BIT) if state == 'to_bit' else word for word in payload]
        bit_count = len(packed)
        body.extend((f'  typedef logic [{bit_count - 1}:0] stream_{phase}_t;',
                     f'  stream_{phase}_t source_{phase}, packed_{phase};'))
        if layout == 'greedy':
            observations.append("    value.spare = '{'1};")
        observations.extend((f"    source_{phase} = {bit_count}'b{packed};",
                             f"    value = frame_t'(source_{phase});"))
        query = f'$size({words})' if fixed else f'{words}.size()'
        observations.append(f'    $display("p{phase} count=%0d", {query});')
        expected.append(f'p{phase} count={size}')
        if framed:
            observations.append('    $display("head=%b tail=%b", value.head, value.tail);')
            expected.append(f'head={head} tail={tail}')
        if layout == 'greedy':
            observations.append('    $display("spare=%0d", value.spare.size());')
            expected.append('spare=0')
        order = range(count + 4, 4, -1) if fixed else range(size)
        for index, word in zip(order, converted):
            observations.append(f'    $display("element[{index}]=%b", {words}[{index}]);')
            expected.append(f'element[{index}]={word}')
        observations.extend((f"    packed_{phase} = stream_{phase}_t'(value);",
                             f'    $display("p{phase} packed=%b", packed_{phase});'))
        expected.append(f'p{phase} packed={head}{"".join(converted)}{tail}')
    body += ['  initial begin', *observations, '    $finish(0);', '  end', 'endmodule']
    return Case(
        name, 'Bit-stream casts preserve field order and resize dynamic payloads',
        '6.24.3 6.11.2',
        'Two casts decode packed data and encode the destination again. Payload words '
        'occupy declaration order between any fixed header and footer. The first '
        'unbounded member receives the remaining bits and the later queue is empty. '
        'Mixed-state cases preserve X/Z in logic fields and convert bit elements.',
        wrap_generated_unsigned_literals('\n'.join(body)), '\n'.join(expected) + '\n',
        fourstate=state != 'known',
    )


def cases():
    return [make_case(*row) for row in product(
        WIDTHS, LAYOUTS, (1, 2, 4), ('known', 'xz', 'to_bit'),
    )]
