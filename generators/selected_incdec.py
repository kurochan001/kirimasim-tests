# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Prefix and postfix updates of selected values with exact-width arithmetic."""

from itertools import product

from common import Case
from packed_lanes import pattern
from wide_literals import wrap_generated_unsigned_literals

NAME = "selected_incdec"
VERSION = 1
CHAPTER = 11
OPERATORS = {
    "pre_inc": ("++", 1, True),
    "post_inc": ("++", 1, False),
    "pre_dec": ("--", -1, True),
    "post_dec": ("--", -1, False),
}


def make_case(width, layout, operation, signedness):
    name = f"test_gen_incdec_w{width}_{layout}_{operation}_{signedness}"
    qualifier = " signed" if signedness == "signed" else ""
    sign = 1 << (width - 1)
    modulus = sign << 1
    stimuli = [0, modulus - 1, sign - 1, sign]
    if width > 64:
        stimuli.append((1 << 64) - 1)
    guard_value = int(pattern(width, 6), 2)
    symbol, delta, prefix = OPERATORS[operation]
    declaration, setup, position = [], [], 0
    if layout == "scalar":
        declaration.append("  word_t target, neighbor;")
        stored, guard, target = "target", "neighbor", "target"
    elif layout == "fixed":
        declaration.append("  word_t bank[-2:0];")
        stored, guard, target = "bank[-1]", "bank[0]", "bank[locate()]"
        position = -1
    elif layout == "dynamic":
        declaration.append("  word_t bank[];")
        setup.append("    bank = new[3];")
        stored, guard, target = "bank[1]", "bank[2]", "bank[locate()]"
        position = 1
    else:
        declaration.append(f"  logic{qualifier} [0:{2 * width - 1}] bank;")
        stored, guard = f"bank[{width} +: {width}]", f"bank[0 +: {width}]"
        position = width
        target = f"bank[locate() +: {width}]"
    if layout != "scalar":
        declaration += [
            "  function automatic int locate();",
            "    calls++;",
            f"    return {position};",
            "  endfunction",
        ]
    expression = symbol + target if prefix else target + symbol
    bit_count = (width + 3) // 4
    expected = []
    setup.append(f"    {guard} = {width}'h{guard_value:x};")
    for phase, value in enumerate(stimuli):
        updated = (value + delta) % modulus
        returned = updated if prefix else value
        setup += [
            f"    {stored} = {width}'h{value:x};",
            "    calls = 0;",
            f"    observed = {expression};",
            f'    $display("p{phase} result=%h stored=%h guard=%h calls=%0d",',
            f"             observed, {stored}, {guard}, calls);",
        ]
        evaluations = int(layout != "scalar")
        expected.append(f"p{phase} result={returned:0{bit_count}x} stored={updated:0{bit_count}x} "
                        f"guard={guard_value:0{bit_count}x} calls={evaluations}")
    body = [
        f"module {name};",
        f"  typedef logic{qualifier} [{width - 1}:0] word_t;",
        "  word_t observed;",
        "  int calls = 0;",
        *declaration, "  initial begin", *setup, "    $finish(0);", "  end", "endmodule",
    ]
    return Case(
        name, "Increment and decrement preserve selected targets and prefix or postfix values",
        "11.4.2 11.5.1 7.4.6",
        "Observe the expression result and immediate stored value at zero, all ones, "
        "the sign boundary, and a carry across bit 64. Check a neighboring value "
        "and count evaluation of a function used to select the target.",
        wrap_generated_unsigned_literals("\n".join(body)), "\n".join(expected) + "\n",
    )


def cases():
    return [make_case(*row) for row in product(
        (7, 31, 32, 33, 64, 65, 129), ("scalar", "fixed", "dynamic", "packed"),
        OPERATORS, ("signed", "unsigned"),
    )]
