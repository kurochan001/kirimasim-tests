# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Queue element references survive index changes while their task sleeps."""

from itertools import product

from common import Case

NAME = "queue_survivor_refs"
VERSION = 1
CHAPTER = 7


def make_case(width, capacity, operation, held, state):
    name = f"test_gen_queue_hold_{width}_{capacity}_{operation}_{held}_{state}"
    mask = (1 << width) - 1
    values = [f"{(0x1AC784A013222F389 * i) & mask:0{width}b}" for i in range(1, 8)]
    initial = values[:4]
    inserted, parent, child = values[4:]
    if state == "xz":
        parent = "x" + parent[1:]
        child = child[:-1] + "z"
    after = list(initial)
    if operation == "insert":
        statement = f"    words.insert(0, {width}'b{inserted});"
        after.insert(0, inserted)
        if capacity == "bounded":
            after.pop()
        moved = held + 1
    elif operation == "delete":
        statement = "    words.delete(0);"
        after.pop(0)
        moved = held - 1
    else:
        statement = "    popped = words.pop_front();\n    $display(\"popped=%b\", popped);"
        after.pop(0)
        moved = held - 1
    written = list(after)
    written[moved] = child
    # Keep initial assignments narrow for the 65-bit case.
    assignments = "\n".join(f"    words.push_back({width}'b{word});" for word in initial)
    queue_range = "[$:3]" if capacity == "bounded" else "[$]"
    base_type = "logic" if state == "xz" else "bit"
    popped_decl = "  word_t popped;\n" if operation == "pop" else ""
    body = f"""`timescale 1ns/1ns
module {name};
  typedef {base_type} [{width - 1}:0] word_t;
  word_t words{queue_range};
{popped_decl}
  task automatic observe(input string label);
    $write("%s=%0d", label, words.size());
    for (int i = 0; i < words.size(); i++)
      $write("/%b", words[i]);
    $display("");
  endtask

  task automatic hold(ref word_t value);
    #3;
    $display("seen=%b", value);
    value = {width}'b{child};
  endtask

  initial begin
{assignments}
    observe("initial");
    fork
      hold(words[{held}]);
    join_none
    #1;
{statement}
    observe("moved");
    words[{moved}] = {width}'b{parent};
    #3;
    observe("final");
  end
endmodule"""

    def observe(label, items):
        return f"{label}={len(items)}/" + "/".join(items)

    expected = [observe("initial", initial)]
    if operation == "pop":
        expected.append(f"popped={initial[0]}")
    expected.extend([observe("moved", after), f"seen={parent}", observe("final", written)])
    comment = ("Hold a reference across insert, delete, or pop_front while a task waits. "
               "Check both directions of aliasing and the untouched elements after shifting.")
    if state == "known" and width == 65:
        comment += " In the 5.054 Verilator release, the waiting task can read a stale value."
    if state == "known" and capacity == "bounded" and operation == "insert":
        comment += " The 5.054 Verilator release also prints a bounded-queue overflow warning."
    return Case(name, "References follow surviving queue elements across index changes",
                "7.10.3 7.10.5 13.5.2", comment,
                body, "\n".join(expected) + "\n", fourstate=state == "xz")


def cases():
    return [make_case(*row) for row in product((8, 33, 65), ("bounded", "unbounded"),
                                              ("insert", "delete", "pop"), (1, 2), ("known", "xz"))]
