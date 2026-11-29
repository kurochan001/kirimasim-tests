# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Open inside ranges use the signed or unsigned limits of the operand."""

from itertools import product

from common import Case
from wide_literals import wrap_generated_unsigned_literals

NAME = "inside_open_bounds"
VERSION = 1
CHAPTER = 11


def make_case(width, signedness, route, zone):
    name = f"test_gen_inside_open_w{width}_{signedness}_{route}_{zone}"
    signed = signedness == "signed"
    modulus = 1 << width
    lowest = -(modulus // 2) if signed else 0
    highest = modulus // 2 - 1 if signed else modulus - 1
    cutoff = {
        "middle": -1 if signed else 3,
        "near_min": lowest + 1,
        "near_max": highest - 2,
        "high_word": (1 << (width - 2)) + 1,
    }[zone]
    next_bound = cutoff + 2
    probes = sorted({lowest, lowest + 1, cutoff - 1, cutoff, cutoff + 1,
                     next_bound, highest - 1, highest})

    def literal(value):
        return f"{width}'b{value % modulus:0{width}b}"

    declaration = "  input_t data;"
    source, operand = "data", "data"
    if route == "member":
        declaration = "  struct packed { logic tag; input_t data; } record_value;"
        source = operand = "record_value.data"
    elif route == "function":
        declaration += ("\n  function automatic input_t read_value();\n"
                        "    return data;\n  endfunction")
        operand = "read_value()"

    lines, expected = [], []
    digits = (width + 3) // 4
    for probe in probes:
        lines.extend((f"    {source} = {literal(probe)};", "    show();"))
        below = int(probe <= cutoff)
        above = int(probe >= next_bound)
        expected.append(f"value={probe % modulus:0{digits}x} "
                        f"matches={below}{above}{below | above}0 closed={below}{above}")
    stimuli = "\n".join(lines)
    qualifier = " signed" if signed else ""
    body = f"""module {name};
  typedef logic{qualifier} [{width - 1}:0] input_t;
{declaration}
  input_t head, tail, minimum, maximum;

  task automatic show;
    $display("value=%h matches=%b%b%b%b closed=%b%b", {source},
             {operand} inside {{[$:head]}}, {operand} inside {{[tail:$]}},
             {operand} inside {{[$:head], [tail:$]}}, {operand} inside {{[tail:head]}},
             {operand} inside {{[minimum:head]}}, {operand} inside {{[tail:maximum]}});
  endtask

  initial begin
    minimum = {literal(lowest)};
    maximum = {literal(highest)};
    head = {literal(cutoff)};
    tail = {literal(next_bound)};
{stimuli}
    $finish(0);
  end
endmodule"""
    return Case(
        name, "Open inside ranges use full signed or unsigned operand limits",
        "11.4.13 11.4.4",
        "Compare each open range with the equivalent explicit bounds. Probe endpoints, "
        "the one-value gap in their union and an inverted range. Use a variable, "
        "a packed member or a function result as the operand.",
        wrap_generated_unsigned_literals(body), "\n".join(expected) + "\n",
    )


def cases():
    return [make_case(*row) for row in product(
        (7, 31, 32, 33, 65, 129), ("signed", "unsigned"),
        ("variable", "member", "function"), ("middle", "near_min", "near_max", "high_word"),
    )]
