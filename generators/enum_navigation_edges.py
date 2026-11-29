# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Sparse enumeration navigation with invalid encodings and unsigned steps."""

from itertools import product

from common import Case

NAME = "enum_navigation_edges"
VERSION = 1
CHAPTER = 6

STEPS = {"zero": 0, "many": 13, "wide": 0x80000001}
MEMBERS = ("ALPHA", "BRAVO", "CHARLIE", "DELTA", "ECHO")


def make_case(width, category, start, step):
    high = 1 << (width - 1)
    values = (high + 2, 9, high - 1, 1, high + 5)
    codes = dict(zip(MEMBERS, values))
    inputs = {"first": values[0], "last": values[-1], "invalid": 3}
    raw = inputs[start]
    offset = STEPS[step]
    name = f"test_gen_enum_nav_{width}_{category}_{start}_{step}"
    declarations = ",\n    ".join(f"{member} = {width}'sh{bits:x}" for member, bits in codes.items())
    body = f"""module {name};
  typedef enum {category} signed [{width - 1}:0] {{
    {declarations}
  }} code_t;
  code_t current, ahead, behind, first_value, last_value;
  int unsigned steps;
  initial begin
    current = code_t'({width}'sh{raw:x});
    steps = 32'h{offset:08x};
    ahead = current.next(steps);
    behind = current.prev(steps);
    first_value = current.first();
    last_value = current.last();
    $display("count=%0d first=<%s> last=<%s>", current.num(),
             first_value.name(), last_value.name());
    $display("current=%b <%s>", current, current.name());
    $display("ahead=%b <%s>", ahead, ahead.name());
    $display("behind=%b <%s>", behind, behind.name());
  end
endmodule"""
    if start == "invalid":
        current_name = ""
        default = ("0" if category == "bit" else "x") * width
        forward = backward = f"{default} <>"
    else:
        slot = values.index(raw)
        current_name = MEMBERS[slot]
        next_index = (slot + offset) % len(values)
        prev_index = (slot - offset) % len(values)
        forward = f"{values[next_index]:0{width}b} <{MEMBERS[next_index]}>"
        backward = f"{values[prev_index]:0{width}b} <{MEMBERS[prev_index]}>"
    expected = (f"count=5 first=<ALPHA> last=<ECHO>\n"
                f"current={raw:0{width}b} <{current_name}>\n"
                f"ahead={forward}\nbehind={backward}\n")
    comment = ("Navigate a nonmonotonic enum from its first or last member or a nonmember. "
               "Check the base type default for a nonmember and wrap with an unsigned count.")
    if width == 33 and category == "bit":
        comment += " The endpoint names are empty on Icarus Verilog 13.0."
    elif start == "invalid" and step == "zero" and (width != 65 or category == "logic"):
        comment += " The zero-step result on Icarus Verilog 13.0 keeps the nonmember."
    return Case(name, "Enum navigation wraps in declaration order and handles invalid values",
                "6.19.5.3 6.19.5.4 6.19.5.6 6.8", comment,
                body, expected, fourstate=category == "logic" and start == "invalid")


def cases():
    return [make_case(*row) for row in product((5, 17, 33, 65), ("bit", "logic"),
                                              ("first", "last", "invalid"), STEPS)]
