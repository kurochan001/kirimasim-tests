# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Normalized selects and writes on the optional SV3.1a packed DPI interface."""

from itertools import product

from common import Case
from wide_literals import wrap_generated_unsigned_literals

NAME = 'legacy_dpi_select_windows'
VERSION = 1
CHAPTER = 35
WIDTHS = (33, 64, 65, 97, 129)
LAYOUTS = ('normal', 'offset_up', 'offset_down')
WINDOWS = ('low', 'byte_cross', 'word_cross', 'top')
WRITE_A = 0xD2963ACB
WRITE_B = 0x6D92E7B6


def bounds(width, layout):
    return {
        'normal': (width - 1, 0),
        'offset_up': (11, width + 10),
        'offset_down': (width + 4, 5),
    }[layout]


def window(width, location):
    return {
        'low': (0, 8),
        'byte_cross': (7, 17),
        'word_cross': (31, 32 if width >= 63 else 2),
        'top': (width - 23, 23),
    }[location]


def reference(width, kind, start, length, source):
    scalar = width - 1 if start == 0 else 0
    low_to_high = list(reversed(source))
    selected = low_to_high[start:start + length]
    a = sum(1 << i for i, bit in enumerate(selected) if bit in '1x')
    b = sum(1 << i for i, bit in enumerate(selected) if bit in 'zx')
    rows = []
    if kind == 'bit':
        rows.append(f'select={low_to_high[scalar]} part={a:08x} bits={a:08x}')
        if width >= 64:
            offset = min(start, width - 64)
            slice64 = int(''.join(reversed(low_to_high[offset:offset + 64])), 2)
            rows.append(f'wide offset={offset} value={slice64:016x}')
    else:
        rows.append(f'select={low_to_high[scalar]} part={a:08x}/{b:08x}')
    previous = low_to_high[scalar]
    low_to_high[scalar] = ('0' if previous == '1' else '1') if kind == 'bit' else (
        'x' if previous == 'z' else 'z')
    states = '01zx'
    for i in range(length):
        aval = (WRITE_A >> i) & 1
        bval = (WRITE_B >> i) & 1 if kind == 'logic' else 0
        low_to_high[start + i] = states[aval + 2 * bval]
    rows += [f'source={source}', 'result=' + ''.join(reversed(low_to_high))]
    return '\n'.join(rows) + '\n'


def make_case(width, layout, location, kind):
    start, length = window(width, location)
    left, right = bounds(width, layout)
    name = f'test_gen_legacy_dpi_w{width}_{layout}_{location}_{kind}'
    pattern = '1100010101110001100001001111011' if kind == 'bit' else '10zx11z001xz0100zx110x1z01x101z'
    source = (pattern * ((width + len(pattern) - 1) // len(pattern)))[:width]
    body = f"""module {name};
  import "DPI" function void legacy_windows_{kind}(
    input {kind} [{left}:{right}] source, output {kind} [{left}:{right}] result,
    input int width, input int start, input int length);
  {kind} [{left}:{right}] source, result;
  initial begin
    source = {width}'b{source};
    legacy_windows_{kind}(source, result, {width}, {start}, {length});
    $display("source=%b", source);
    $display("result=%b", result);
    $finish(0);
  end
endmodule"""
    return Case(
        name, 'Legacy DPI packed selects use normalized coordinates across byte and word boundaries',
        '35.5.4 H.14.2 I.3',
        'The optional legacy API reads a scalar and an in-bounds part select from a packed '
        'input. C writes an independently seeded output with a scalar and a disjoint slice. '
        'The HDL observes the whole output, including untouched guards. Tests at least 64 '
        'bits wide also read 64 bits from a valid normalized offset through svGet64Bits.',
        wrap_generated_unsigned_literals(body), reference(width, kind, start, length, source),
        fourstate=kind == 'logic', extra={'dpi_c': '@../../ch35/legacy_dpi_select_windows.c'},
    )


def cases():
    return [make_case(*row) for row in product(WIDTHS, LAYOUTS, WINDOWS, ('bit', 'logic'))]
