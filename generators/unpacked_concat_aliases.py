# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Unpacked concatenations read their operands before replacing the target."""

from itertools import chain, product

from common import Case
from packed_lanes import pattern
from wide_literals import wrap_generated_unsigned_literals

NAME = "unpacked_concat_aliases"
VERSION = 1
CHAPTER = 10

LAYOUTS = {
    "fixed_up": ("[-3:1]", (-3, -2, -1, 0, 1)),
    "fixed_down": ("[5:1]", (5, 4, 3, 2, 1)),
    "dynamic": ("[]", tuple(range(5))),
    "queue": ("[$]", tuple(range(5))),
}
ORDERS = {
    "before": ("held", "new_words", "empty", "marker"),
    "after": ("marker", "empty", "new_words", "held"),
    "middle": ("new_words", "held", "marker", "empty"),
}
TO_BIT = str.maketrans("xz", "00")


def make_case(width, layout, order, state, ascending_bank=False):
    name = f"test_gen_unpacked_concat_w{width}_{layout}_{order}_{state}"
    if ascending_bank:
        name += "_ascending_bank"
    bounds, indices = LAYOUTS[layout]
    first, last = (0, 1) if ascending_bank else (3, 2)
    bank_reads = f"bank[{first}], bank[{last}]"
    element = "bit" if state == "to_bit" else "logic"
    length = "target.size()" if layout in ("dynamic", "queue") else "$size(target)"

    def stimulus(salt):
        value = pattern(width, salt)
        if state != "known":
            return ("xz" if salt % 2 else "zx") + value[2:-1] + "z"
        return value

    def convert(value):
        return value.translate(TO_BIT) if state == "to_bit" else value

    def literal(value):
        return f"{width}'b{value}"

    initial = [stimulus(i + 2) for i in range(5)]
    original = [convert(value) for value in initial]
    target = original.copy()
    expected = []
    if layout == "queue":
        steps = [f"    target.push_back({literal(value)});" for value in initial]
    else:
        steps = [
            f"    target[{ix}] = {literal(value)};" for ix, value in zip(indices, initial)
        ]
        if layout == "dynamic":
            steps.insert(0, "    target = new[5];")
    steps.append("    saved = target;")
    for phase, start in enumerate((2, 0)):
        bank = [stimulus(11 + 5 * phase), stimulus(12 + 5 * phase)]
        marker = stimulus(13 + 5 * phase)
        held = f"target[{indices[start]}:{indices[start + 1]}]"
        operands = {"held": held, "new_words": "bank", "empty": "empty", "marker": "marker"}
        elements = {
            "held": target[start:start + 2],
            "new_words": [convert(v) for v in bank],
            "empty": [],
            "marker": [convert(marker)],
        }
        target = [v for operand in ORDERS[order] for v in elements[operand]]
        concat = ", ".join(operands[operand] for operand in ORDERS[order])
        steps += [
            f"    bank[{first}] = {literal(bank[0])};",
            f"    bank[{last}] = {literal(bank[1])};",
            f"    marker = {literal(marker)};",
            f"    target = {{{concat}}};",
            f'    $display("p{phase} count=%0d empty=%0d", {length}, empty.size());',
            "    show(0);",
            f'    $display("source=%b/%b marker=%b", {bank_reads}, marker);',
        ]
        expected += [
            f"p{phase} count=5 empty=0", " ".join(target),
            f"source={bank[0]}/{bank[1]} marker={marker}",
        ]
    steps += ['    $display("saved");', "    show(1);"]
    expected += ["saved", " ".join(original)]
    updates = "\n".join(steps)
    ix = f"{indices[0]} + pos" if indices[0] < indices[1] else f"{indices[0]} - pos"
    body = f"""module {name};
  typedef {element} [{width - 1}:0] word_t;
  word_t target{bounds}, saved{bounds};
  logic [{width - 1}:0] bank[{first}:{last}], marker;
  word_t empty[];

  task automatic show(input bit from_saved);
    word_t value;
    int ix;
    for (int pos = 0; pos < 5; pos++) begin
      ix = {ix};
      value = from_saved ? saved[ix] : target[ix];
      if (pos != 0) $write(" ");
      $write("%b", value);
    end
    $display("");
  endtask

  initial begin
{updates}
    $finish(0);
  end
endmodule"""
    return Case(
        name, "Unpacked array concatenation preserves order and takes values before assignment",
        "10.10 7.4.6 7.6 6.11.2",
        "Compose a target from a slice of its old contents, a fixed unpacked array, "
        "an empty dynamic array and a scalar. Two successive assignments move the slice "
        "and change the source data. Check all elements, the sources and an earlier copy.",
        wrap_generated_unsigned_literals(body), "\n".join(expected) + "\n",
        fourstate=state != "known",
    )


def cases():
    widths = (7, 31, 32, 33, 65, 129)
    states = ("known", "xz", "to_bit")
    descending = product(widths, LAYOUTS, ORDERS, states)
    ascending = product(widths, ("dynamic", "queue"), ("after",), states, (True,))
    return [make_case(*row) for row in chain(descending, ascending)]
