# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Array locators return declared coordinates and complete element values."""

from itertools import chain, product

from common import Case
from packed_lanes import pattern

NAME = "array_locator_coordinates"
VERSION = 1
CHAPTER = 7

LAYOUTS = {
    "fixed_up": ("[-3:2]", tuple(range(-3, 3))),
    "fixed_down": ("[3:-2]", tuple(range(3, -3, -1))),
    "dynamic": ("[]", tuple(range(6))),
    "queue": ("[$]", tuple(range(6))),
}
MASKS = {"all": 0x3F, "mixed": 0x2A, "one": 0x04, "none": 0}


def make_case(width, layout, mask, iterator):
    name = f"test_gen_locator_coord_w{width}_{layout}_{mask}_{iterator}"
    bounds, indices = LAYOUTS[layout]
    word = [int(pattern(width, i + 5), 2) for i in range(6)]
    digits = (width + 3) // 4
    bits = MASKS[mask]
    selected = [i for i in range(6) if bits & (1 << i)]
    if iterator == "renamed":
        field = "index"
        arguments, item = "(entry, coord)", "entry"
    else:
        field = "coordinate"
        arguments, item = "()", "item"
    if iterator == "values":
        predicate = f"(selected[{item}.id])"
    else:
        index = "item.index()" if iterator == "default" else "entry.coord()"
        predicate = f"({index} == {item}.{field} && selected[{item}.id])"
    rows = [
        f"{{{width}'h{value:x}, 32'd{i}, 32'h{ix % (1 << 32):08x}}}"
        for i, (ix, value) in enumerate(zip(indices, word))
    ]
    if layout == "queue":
        assignments = [f"    rows.push_back({value});" for value in rows]
    else:
        assignments = [
            f"    rows[{ix}] = {value};" for ix, value in zip(indices, rows)
        ]
        if layout == "dynamic":
            assignments.insert(0, "    rows = new[6];")
    initialize = "\n".join(assignments)
    low, high = min(indices), max(indices)

    def endpoint(label, indexes):
        if not indexes:
            return f"{label}=0/0"
        i = indexes[0]
        return f"{label}=1/1 index={indices[i]} id={i} word={word[i]:0{digits}x}"

    expected = [
        f"all={len(selected)}/{len(selected)} masks={bits:02x}/{bits:02x} bad=0",
        endpoint("first", selected), endpoint("last", selected[::-1]),
    ]
    filter_note = (
        "Filter by element values alone as a control for the index-based cases."
        if iterator == "values"
        else "Use the index iterator in each filter. The renamed form also has an index field."
    )
    body = f"""module {name};
  typedef struct packed {{
    bit [{width - 1}:0] payload;
    int id;
    int {field};
  }} row_t;
  row_t rows{bounds}, values[$], first_value[$], last_value[$];
  int coordinates[$], first_index[$], last_index[$];
  bit [5:0] selected = 6'h{bits:02x};
  bit [5:0] seen_value = '0, seen_index = '0;
  int bad = 0;
  row_t value, original;
  int ix;

  initial begin
{initialize}
    values = rows.find{arguments}
      with {predicate};
    coordinates = rows.find_index{arguments}
      with {predicate};
    first_value = rows.find_first{arguments}
      with {predicate};
    first_index = rows.find_first_index{arguments}
      with {predicate};
    last_value = rows.find_last{arguments}
      with {predicate};
    last_index = rows.find_last_index{arguments}
      with {predicate};
    foreach (values[i]) begin
      value = values[i];
      ix = value.{field};
      if (ix < ({low}) || ix > {high} || value.id < 0 || value.id > 5)
        bad++;
      else if (value !== rows[ix] || seen_value[value.id])
        bad++;
      else
        seen_value[value.id] = 1'b1;
    end
    foreach (coordinates[i]) begin
      ix = coordinates[i];
      if (ix < ({low}) || ix > {high})
        bad++;
      else begin
        original = rows[ix];
        if (seen_index[original.id]) bad++;
        seen_index[original.id] = 1'b1;
      end
    end
    $display("all=%0d/%0d masks=%02h/%02h bad=%0d",
             values.size(), coordinates.size(), seen_value, seen_index, bad);
    $write("first=%0d/%0d", first_value.size(), first_index.size());
    if (first_value.size() == 1 && first_index.size() == 1) begin
      value = first_value[0];
      $write(" index=%0d id=%0d word=%h", first_index[0], value.id, value.payload);
    end
    $display("");
    $write("last=%0d/%0d", last_value.size(), last_index.size());
    if (last_value.size() == 1 && last_index.size() == 1) begin
      value = last_value[0];
      $write(" index=%0d id=%0d word=%h", last_index[0], value.id, value.payload);
    end
    $display("");
    $finish(0);
  end
endmodule"""
    return Case(
        name, "Array locators preserve declared coordinates and complete element values",
        "7.12.1 7.12.4",
        "Check all-match membership without depending on traversal order. First and "
        "last matches follow the declared bounds. " + filter_note,
        body, "\n".join(expected) + "\n",
    )


def cases():
    widths = (7, 31, 33, 65, 129)
    indexed = product(widths, LAYOUTS, MASKS, ("default", "renamed"))
    values = product(widths, LAYOUTS, ("mixed", "none"), ("values",))
    return [make_case(*row) for row in chain(indexed, values)]
