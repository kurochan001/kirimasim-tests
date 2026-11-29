# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Ambiguous array conditionals select defaults at element granularity."""

from itertools import chain, product

from common import Case
from packed_lanes import pattern
from wide_literals import wrap_generated_unsigned_literals

NAME = "array_cond_defaults"
VERSION = 1
CHAPTER = 11
LAYOUTS = {
    "fixed_up": ("[-2:0]", (-2, -1, 0)),
    "fixed_down": ("[5:3]", (5, 4, 3)),
    "dynamic": ("[]", (0, 1, 2)),
    "queue": ("[$]", (0, 1, 2)),
}


def make_case(width, layout, kind, relation):
    name = f"test_gen_array_conditional_w{width}_{layout}_{kind}_{relation}"
    bounds, indices = LAYOUTS[layout]
    left = [(pattern(width, 3 + i), f"{i + 2:04b}") for i in range(3)]
    if relation == "all_equal":
        right = left.copy()
    elif relation == "mixed":
        right = left.copy()
        right[1] = (pattern(width, 9), left[1][1])
        if kind == "record":
            right[2] = (left[2][0], "1110")
        else:
            right[2] = (pattern(width, 12), left[2][1])
    elif relation == "all_different":
        right = [(pattern(width, 7 + i), f"{9 + i:04b}") for i in range(3)]
    else:
        right = left[:2]

    if kind == "record":
        word_type = (
            "  typedef struct {\n"
            f"    logic [{width - 1}:0] payload;\n"
            "    bit [3:0] guard;\n"
            "  } word_t;"
        )
        observe = '$write("%b/%b", value.payload, value.guard);'
    else:
        word_type = f"  typedef {kind} [{width - 1}:0] word_t;"
        observe = '$write("%b", value);'

    assignments = []
    for variable, values in (("lhs", left), ("rhs", right)):
        if layout == "dynamic":
            assignments.append(f"    {variable} = new[{len(values)}];")
        for index, (payload, guard) in zip(indices, values):
            packed = f"{width}'b{payload}"
            if kind == "record":
                assignments.append(f"    value = '{{{packed}, 4'b{guard}}};")
            else:
                assignments.append(f"    value = {packed};")
            if layout == "queue":
                assignments.append(f"    {variable}.push_back(value);")
            else:
                assignments.append(f"    {variable}[{index}] = value;")

    if len(left) != len(right):
        ambiguous = []
    else:
        default = (("0" if kind == "bit" else "x") * width, "0000")
        ambiguous = [a if a == b else default for a, b in zip(left, right)]
    count = "$size(result)" if layout.startswith("fixed") else "result.size()"
    ix = f"{indices[0]} + pos" if indices[0] < indices[1] else f"{indices[0]} - pos"
    expected = []
    for choice, values in (("1", left), ("0", right), ("x", ambiguous), ("z", ambiguous)):
        assignments += [
            f"    choice = 1'b{choice};",
            "    result = choice ? lhs : rhs;",
            "    show();",
        ]
        fields = [f"{payload}/{guard}" if kind == "record" else payload for payload, guard in values]
        expected.append(f"select={choice} count={len(values)}" + "".join(f" {f}" for f in fields))
    steps = "\n".join(assignments)
    body = f"""module {name};
{word_type}
  word_t lhs{bounds}, rhs{bounds}, result{bounds};
  logic choice;

  task automatic show;
    word_t value;
    $write("select=%b count=%0d", choice, {count});
    for (int pos = 0; pos < {count}; pos++) begin
      value = result[{ix}];
      $write(" ");
      {observe}
    end
    $display("");
  endtask

  initial begin
    word_t value;
{steps}
    $finish(0);
  end
endmodule"""
    return Case(
        name, "Ambiguous array conditionals preserve matching elements and default mismatches",
        "11.4.11 7.4.6 7.6",
        "Exercise both known selectors and both ambiguous selectors on equivalent array "
        "types. Matching elements are retained; differing elements take the default "
        "of their whole type. Unequal dynamic lengths use the empty array default.",
        wrap_generated_unsigned_literals(body), "\n".join(expected) + "\n", fourstate=True,
    )


def cases():
    widths = (7, 31, 33, 65, 129)
    kinds = ("logic", "bit", "record")
    equal_lengths = product(widths, LAYOUTS, kinds, ("all_equal", "mixed", "all_different"))
    different_lengths = product(widths, ("dynamic", "queue"), kinds, ("resize",))
    return [make_case(*row) for row in chain(equal_lengths, different_lengths)]
