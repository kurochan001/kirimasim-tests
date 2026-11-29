# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Ordered traversal from real and missing keys across map updates."""

from itertools import product

from common import Case

NAME = "assoc_traversal_updates"
VERSION = 1
CHAPTER = 7

KEY_TYPES = ("s33", "s65", "u33", "u65", "text")
PROBES = ("below", "present", "gap", "above")
UPDATES = ("delete", "add", "trim", "clear")


def index_profile(kind):
    if kind == "text":
        return "string", ("aZ", "A", "z", "a"), ("", "a", "aa", "zz"), "aa"

    width = int(kind[1:])
    signed = kind.startswith("s")
    sign = " signed" if signed else ""
    edge = 1 << (width - 1)
    extremes = (-edge + 2, edge - 3) if signed else (2, 2 * edge - 3)
    middle = (1, 0) if signed else (edge + 1, edge)
    low, high = extremes
    right, left = middle
    return (f"bit{sign} [{width - 1}:0]", (high, left, low, right),
            (low - 1, right, right + 1, high + 1), right + 1)


def make_case(kind, probe_label, update):
    key_type, keys, seeds, inserted = index_profile(kind)
    probe = seeds[PROBES.index(probe_label)]
    entries = dict(zip(keys, (41, 52, 63, 74)))

    def literal(key):
        if kind == "text":
            return f'"{key}"'
        width = int(kind[1:])
        return f"{width}'h{key & ((1 << width) - 1):x}"

    def show(key):
        if kind == "text":
            return key
        width = int(kind[1:])
        return f"{key & ((1 << width) - 1):0{(width + 3) // 4}x}"

    initial_values = "\n".join(
        f"    items[{literal(key)}] = {value};" for key, value in entries.items())

    def report(label, contents):
        ordered = sorted(contents)
        yield f"{label} size={len(ordered)}"
        matches = {
            "first": ordered[:1],
            "last": ordered[-1:],
            "next": [key for key in ordered if key > probe][:1],
            "prev": [key for key in ordered if key < probe][-1:],
        }
        for method, found in matches.items():
            if found:
                key = found[0]
                yield f"{method}=1 key=<{show(key)}> value={contents[key]}"
            elif method in ("next", "prev"):
                yield f"{method}=0 key=<{show(probe)}>"
            else:
                yield f"{method}=0"

    expected = list(report("before", entries))
    if update == "add":
        mutation = f"items[{literal(inserted)}] = 95;"
        entries[inserted] = 95
    elif update == "clear":
        mutation = "items.delete();"
        entries.clear()
    else:
        dropped = seeds[1] if update == "delete" else min(keys)
        mutation = f"items.delete({literal(dropped)});"
        del entries[dropped]
    expected.extend(report("after", entries))

    name = f"test_gen_assoc_walk_{kind}_{probe_label}_{update}"
    fmt = "%s" if kind == "text" else "%h"
    calls = []
    for method in ("first", "last", "next", "prev"):
        calls.extend([
            "    cursor = seed;",
            f"    status = items.{method}(cursor);",
            f'    emit("{method}", status, cursor, {int(method in ("next", "prev"))});',
        ])
    traversal = "\n".join(calls)
    body = f"""module {name};
  typedef {key_type} index_t;
  int items[index_t];
  index_t seed;

  task automatic emit(input string label, input int status,
                      input index_t cursor, input bit report_miss);
    if (status == 1)
      $display("%s=%0d key=<{fmt}> value=%0d", label, status, cursor, items[cursor]);
    else if (report_miss)
      $display("%s=%0d key=<{fmt}>", label, status, cursor);
    else
      $display("%s=%0d", label, status);
  endtask

  task automatic walk(input string label);
    index_t cursor;
    int status;
    $display("%s size=%0d", label, items.num());
{traversal}
  endtask

  initial begin
{initial_values}
    seed = {literal(probe)};
    walk("before");
    {mutation}
    walk("after");
  end
endmodule"""
    order = "7.8.2" if kind == "text" else "7.8.4"
    comment = ("Check the nearest key in each direction from present and absent cursors. "
               "Print both boundary keys before and after updating the map, and check that "
               "an unsuccessful next or prev call preserves its cursor.")
    if kind.startswith("s"):
        comment += " In the 5.054 Verilator release, the negative key sorts after the nonnegative keys."
    elif probe_label != "present" or update == "delete":
        comment += " In the 5.054 Verilator release, a missing cursor can prevent finding a neighbor."
    return Case(name, "Associative traversal preserves key order and failed cursors after updates",
                f"7.9.6 7.9.7 7.9.4 7.9.5 {order}", comment,
                body, "\n".join(expected) + "\n")


def cases():
    return [make_case(*row) for row in product(KEY_TYPES, PROBES, UPDATES)]
