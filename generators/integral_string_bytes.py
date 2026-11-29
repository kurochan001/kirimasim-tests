# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Integral casts to string use left zero padding and discard zero bytes."""

from itertools import product

from common import Case
from wide_literals import wrap_generated_unsigned_literals

NAME = "integral_string_bytes"
VERSION = 1
CHAPTER = 6


def stimulus(width, profile, phase):
    length = (width + 7) // 8
    data = [0x41 + (i * 7 + phase * 3) % 26 for i in range(length)]
    if profile == "interior_zero":
        data[length // 2] = 0
    elif profile == "edge_zero":
        data[0] = 0
        if length > 2:
            data[-1] = 0
    elif profile == "high_bytes":
        data = [0x80 | (v ^ 9) for v in data]
        data[0] |= 1 << ((width - 1) % 8)
    elif profile == "all_zero":
        data = [0] * length
    high_bits = width - (length - 1) * 8
    data[0] &= (1 << high_bits) - 1
    return bytes(data)


def make_case(width, signedness, route, profile):
    name = f"test_gen_string_bytes_w{width}_{signedness}_{route}_{profile}"
    qualifier = " signed" if signedness == "signed" else ""
    declaration = "  word_t data;"
    source, expression = "data", "data"
    if route == "member":
        declaration = "  struct packed { logic tag; word_t data; } storage;"
        source = expression = "storage.data"
    elif route == "function":
        declaration += "\n  function automatic word_t read_value();\n    return data;\n  endfunction"
        expression = "read_value()"
    lines = ['    result = "replace this string completely";']
    expected = []
    for phase in range(2):
        data = stimulus(width, profile, phase)
        value = int.from_bytes(data, byteorder="big")
        shown = [b for b in data if b != 0]
        lines.extend((
            f"    {source} = {width}'b{value:0{width}b};",
            f"    result = string'({expression});",
            f"    show({phase});",
        ))
        expected.append(f"p{phase} len={len(shown)}" + "".join(f" {b:02x}" for b in shown)
                        + " edge=00/00")
    steps = "\n".join(lines)
    body = f"""module {name};
  typedef logic{qualifier} [{width - 1}:0] word_t;
{declaration}
  string result;

  task automatic show(input int phase);
    int length;
    length = result.len();
    $write("p%0d len=%0d", phase, length);
    for (int i = 0; i < length; i++) $write(" %02h", result.getc(i));
    $display(" edge=%02h/%02h", result.getc(-1), result.getc(length));
  endtask

  initial begin
{steps}
    $finish(0);
  end
endmodule"""
    return Case(
        name, "Integral casts to string pad partial bytes and remove zero bytes",
        "6.16 6.16.2 6.24.1",
        "Read every resulting character as a byte. Partial leading bytes are zero "
        "extended even for signed inputs. Zero bytes at the edges and within the "
        "value are omitted. Two successive casts replace the prior contents.",
        wrap_generated_unsigned_literals(body), "\n".join(expected) + "\n",
    )


def cases():
    return [make_case(*row) for row in product(
        (16, 31, 33, 64, 65, 129), ("signed", "unsigned"),
        ("variable", "member", "function"),
        ("ascii", "interior_zero", "edge_zero", "high_bytes", "all_zero"),
    )]
