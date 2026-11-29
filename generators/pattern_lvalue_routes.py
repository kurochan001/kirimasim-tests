# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Positional LHS patterns scatter array elements into disjoint targets."""

from itertools import product

from common import Case
from packed_lanes import pattern
from wide_literals import wrap_generated_unsigned_literals

NAME = "pattern_lvalue_routes"
VERSION = 1
CHAPTER = 10


def make_case(width, layout, form, state):
    name = f"test_gen_pattern_lvalue_w{width}_{layout}_{form}_{state}"
    if layout == "scalar":
        declarations = ["  word_t first, second, third, hold;"]
        targets, guard = ("first", "second", "third"), "hold"
    elif layout == "array":
        declarations = ["  word_t slots[-2:1];"]
        targets, guard = ("slots[-1]", "slots[0]", "slots[1]"), "slots[-2]"
    elif layout == "packed":
        declarations = [f"  logic [0:{4 * width - 1}] slots;"]
        targets = tuple(f"slots[{i * width} +: {width}]" for i in (1, 2, 3))
        guard = f"slots[0 +: {width}]"
    else:
        low = width // 2
        high = width - low
        declarations = [
            f"  logic [{high - 1}:0] upper;",
            f"  logic [{low - 1}:0] lower;",
            "  word_t second, third, hold;",
        ]
        targets, guard = ("{upper, lower}", "second", "third"), "hold"
    prefix = "" if form == "untyped" else "source_t"
    lhs = prefix + "'{" + ", ".join(targets[i] for i in (2, 0, 1)) + "}"
    if form != "typed_literal":
        declarations.append("  source_t source;")
    guard_value = pattern(width, 7)
    steps = [f"    {guard} = {width}'b{guard_value};"]
    expected = []
    for phase in range(2):
        values = [pattern(width, 4 + 4 * phase + i) for i in range(3)]
        if state == "xz":
            values = ["xz"[i % 2] + bits[1:-1] + "zx"[i % 2]
                      for i, bits in enumerate(values)]
        literals = [f"{width}'b{value}" for value in values]
        if form == "typed_literal":
            rhs = "'{\n      " + ",\n      ".join(literals) + "\n    }"
        else:
            steps.extend(f"    source[{6 - i}] = {literal};"
                         for i, literal in enumerate(literals))
            rhs = "source"
        steps += [
            f"    {lhs} = {rhs};",
            f'    $display("p{phase} first=%b second=%b third=%b guard=%b",',
            "             " + ", ".join((*targets, guard)) + ");",
        ]
        expected.append(f"p{phase} first={values[1]} second={values[2]} third={values[0]} "
                        f"guard={guard_value}")
        if rhs == "source":
            steps.append('    $display("source=%b/%b/%b", source[6], source[5], source[4]);')
            expected.append("source=" + "/".join(values))
    body = [
        f"module {name};", f"  typedef logic [{width - 1}:0] word_t;",
        "  typedef word_t source_t[6:4];",
        *declarations, "  initial begin", *steps, "    $finish(0);", "  end", "endmodule",
    ]
    return Case(
        name, "Positional assignment pattern targets preserve element order and neighboring values",
        "10.9 10.9.1 7.6 11.5.1",
        "Deconstruct a descending fixed array into reordered disjoint destinations. "
        "Use typed and untyped positional patterns, an array or contextual pattern "
        "as the source, and a concatenation or selected values as members. Repeat "
        "with changed values and observe untouched storage.",
        wrap_generated_unsigned_literals("\n".join(body)), "\n".join(expected) + "\n",
        fourstate=state == "xz",
    )


def cases():
    return [make_case(*row) for row in product(
        (7, 31, 32, 33, 65, 129), ("scalar", "array", "packed", "split"),
        ("untyped", "typed_var", "typed_literal"), ("known", "xz"),
    )]
