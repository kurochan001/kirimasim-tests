# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Vector value-change callback payloads survive ordinary VPI reads."""

from itertools import product

from common import Case
from wide_literals import wrap_generated_unsigned_literals

NAME = 'vpi_callback_vectors'
VERSION = 1
CHAPTER = 38
WIDTHS = (31, 32, 33, 63, 64, 65, 129)
MODES = ('same', 'wider', 'mixed')
LARGE_WIDTH = 161


def repeated(pattern, width):
    return (pattern * ((width + len(pattern) - 1) // len(pattern)))[:width]


def make_case(width, target, flavor, mode):
    name = f'test_gen_vpi_vector_w{width}_{target}_{flavor}_{mode}'
    watched = (
        repeated('1101011100001101', width),
        repeated('0111001011100001', width),
    ) if flavor == 'known' else (
        repeated('11zx0x01z0101011', width),
        repeated('01xz00z1x1011110', width),
    )
    same = repeated('1010001101010101101', width)
    large = repeated('001110100111010001011', LARGE_WIDTH)
    expected = [f'width={width}']
    for value in watched:
        expected.append(f'before={value}')
        if mode == 'same':
            expected += [f'aux_same={same}', f'after={value}']
        elif mode == 'wider':
            expected += [f'aux_large={large}', f'after={value}']
        else:
            expected += ['aux_int=47', f'after={value}', f'aux_large={large}',
                         f'after={value}', 'aux_bit=1', f'after={value}']
    signal = (f'  logic [{width - 1}:0] watched = \'0;' if target == 'var' else
              f'  wire [{width - 1}:0] watched = drive;')
    destination = 'watched' if target == 'var' else 'drive'
    body = f"""module {name};
  logic [{width - 1}:0] aux_same = {width}'b{same};
  logic [{LARGE_WIDTH - 1}:0] aux_large = {LARGE_WIDTH}'b{large};
  int aux_int = 47;
  logic aux_bit = 1'b1;
  logic [{width - 1}:0] drive = '0;
{signal}
  initial begin
    #1 $watch_callback_vector({MODES.index(mode)});
    #1 {destination} = {width}'b{watched[0]};
    #1 {destination} = {width}'b{watched[1]};
    #1 $finish(0);
  end
endmodule"""
    return Case(
        name, 'A VPI vector callback retains its payload during nested value reads',
        '38.15 38.36.1',
        'Two value changes deliver separate callback vectors. Inside each callback, '
        'ordinary VPI reads use the same width, a wider width, or mixed integer and '
        'wide and narrow vector formats. The expected payload includes every declared '
        'bit and both four-state planes before and after each read.',
        wrap_generated_unsigned_literals(body), '\n'.join(expected) + '\n',
        fourstate=flavor == 'xz', extra={'vpi_c': '@../../ch38/vpi_callback_vectors.c'},
    )


def cases():
    return [make_case(*row) for row in product(WIDTHS, ('var', 'net'), ('known', 'xz'), MODES)]
