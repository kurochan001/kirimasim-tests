# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Check unsigned $clog2 against exact powers of two at constant and run time."""

from itertools import product

from common import Case
from wide_literals import wrap_generated_unsigned_literals

NAME = "clog2_width_limits"
VERSION = 1
CHAPTER = 20


def make_case(width, signedness, route, window, exponent):
    name = f"test_gen_clog2_limits_w{width}_{signedness}_{route}_{window}"
    pivot = 1 << exponent
    inputs = (0, 1, pivot - 1, pivot, pivot + 1, (1 << width) - 1)
    source = operand = "data"
    declaration = "  word_t data;"
    if route == "field":
        declaration = "  struct packed { logic mark; word_t data; } storage;"
        source = operand = "storage.data"
    elif route == "function":
        declaration += "\n  function automatic word_t read_value();\n    return data;\n  endfunction"
        operand = "read_value()"
    qualifier = " signed" if signedness == "signed" else ""
    body = [
        f"module {name};", f"  typedef logic{qualifier} [{width - 1}:0] word_t;",
        declaration,
    ]
    lines, expected = [], []
    for position, value in enumerate(inputs):
        value_name = f"VALUE_{position}"
        coefficient = f"LOG_{position}"
        shape = f"shape_{position}"
        result = (value - 1).bit_length() if value else 0
        body.extend((
            f"  localparam word_t {value_name} = {width}'h{value:x};",
            f"  localparam int {coefficient} = $clog2({value_name});",
            f"  logic [{coefficient}:0] {shape};",
        ))
        lines.extend((
            f"    {source} = {value_name};",
            '    $display("input=%h constant=%0d runtime=%0d extent=%0d",',
            f"             {source}, {coefficient}, $clog2({operand}), $bits({shape}));",
        ))
        expected.append(f"input={value:0{(width + 3)//4}x} "
                        f"constant={result} runtime={result} extent={result + 1}")
    body += ["  initial begin", *lines, "    $finish(0);", "  end", "endmodule"]
    return Case(
        name, "Clog2 uses every operand bit and treats signed inputs as unsigned",
        "20.8.1 11.2.1 20.6.2",
        "Compare constant and runtime results on zero, one, the values adjacent to "
        "a power of two, and all ones. Use the constant result in a declaration "
        "and observe its width. The runtime value can be read from a packed member "
        "or a function result.",
        wrap_generated_unsigned_literals("\n".join(body)), "\n".join(expected) + "\n",
    )


def cases():
    tests = []
    for width in (7, 31, 32, 33, 63, 64, 65, 129, 257):
        windows = [("low", 2), ("before_top", width - 2), ("top", width - 1)]
        windows.extend((f"word{index}", index) for index in (32, 64, 128)
                       if index < width - 2)
        for signedness, route, (window, exponent) in product(
            ("signed", "unsigned"), ("variable", "field", "function"), windows,
        ):
            tests.append(make_case(width, signedness, route, window, exponent))
    return tests
