# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Map unpacked arrays through width-changing projections and iterator indices."""

from itertools import product

from common import Case
from packed_lanes import pattern
from wide_literals import wrap_generated_unsigned_literals

NAME = "array_map_projections"
VERSION = 1
CHAPTER = 7
LAYOUTS = {
    "fixed_up": ("[-2:0]", (-2, -1, 0)),
    "fixed_down": ("[5:3]", (5, 4, 3)),
    "dynamic": ("[]", (0, 1, 2)),
    "queue": ("[$]", (0, 1, 2)),
}


def make_case(width, layout, projection, state):
    name = f"test_gen_map_projection_w{width}_{layout}_{projection}_{state}"
    bounds, indices = LAYOUTS[layout]
    if projection == "fields":
        element_type = (
            f"  typedef struct packed {{ logic [{width - 1}:0] payload; "
            "bit [2:0] tag; } source_t;"
        )
    else:
        sign = " signed" if projection == "widen" else ""
        element_type = f"  typedef logic{sign} [{width - 1}:0] source_t;"
    result_width, expression = {
        "slice": (width - 2, f"item[{width - 3}:0]"),
        "fields": (width + 1, f"{{item.tag, item.payload[{width - 3}:0]}}"),
        "widen": (width + 5, "result_t'(item)"),
        "coordinate": (width, "item ^ source_t'(item.index())"),
    }[projection]
    result_sign = " signed" if projection == "widen" else ""

    def project(payload, tag, index):
        if projection == "slice":
            return payload[2:]
        if projection == "fields":
            return tag + payload[2:]
        if projection == "widen":
            return payload[0] * 5 + payload
        encoded_index = f"{index % (1 << width):0{width}b}"
        return "".join(str(int(bit != mask)) if bit in "01" else "x"
                       for bit, mask in zip(payload, encoded_index))

    size = "$size(result)" if layout.startswith("fixed") else "result.size()"
    input_size = "$size(source)" if layout.startswith("fixed") else "source.size()"
    read_index = f"{indices[0]} + pos" if indices[0] < indices[-1] else f"{indices[0]} - pos"
    steps, expected = [], []
    sizes = (3, 3) if layout.startswith("fixed") else (3, 1, 0)
    for phase, length in enumerate(sizes):
        if layout == "dynamic":
            steps.append(f"    source = new[{length}];")
        if layout == "queue":
            steps.append("    source.delete();")
        inputs, outputs = [], []
        for position, index in enumerate(indices[:length]):
            payload = pattern(width, 3 + position + 6 * phase)
            if state == "xz":
                payload = ("x" if position % 2 else "z") + payload[1:-2] + "xz"
            tag = f"{(position + phase + 3) % 8:03b}"
            literal = f"{width}'b{payload}"
            if projection == "fields":
                literal = f"{{{literal}, 3'b{tag}}}"
                inputs.append(payload + tag)
            else:
                inputs.append(payload)
            outputs.append(project(payload, tag, index))
            if layout == "queue":
                steps.append(f"    source.push_back(\n      {literal});")
            else:
                steps.append(f"    source[{index}] = {literal};")
        steps.extend((f"    result = source.map() with ({expression});", f"    show({phase});"))
        expected.extend((
            f"p{phase} size={length}/{length}",
            "value" + "".join(f" {value}" for value in outputs),
            "source" + "".join(f" {value}" for value in inputs),
        ))
    statements = "\n".join(steps)
    body = f"""module {name};
{element_type}
  typedef logic{result_sign} [{result_width - 1}:0] result_t;
  source_t source{bounds};
  result_t result{bounds};

  task automatic show(input int phase);
    $display("p%0d size=%0d/%0d", phase, {size}, {input_size});
    $write("value");
    for (int pos = 0; pos < {size}; pos++) $write(" %b", result[{read_index}]);
    $display("");
    $write("source");
    for (int pos = 0; pos < {input_size}; pos++) $write(" %b", source[{read_index}]);
    $display("");
  endtask

  initial begin
{statements}
    $finish(0);
  end
endmodule"""
    return Case(
        name, "Array mapping preserves positions and uses the projection type",
        "7.12.5 7.12.4 7.6 6.24.1",
        "Project each element through a slice, a packed record expression, a widening "
        "cast or its declared iterator coordinate. Observe every result and original "
        "element. Repeat after changing the inputs and include an empty dynamic source.",
        wrap_generated_unsigned_literals(body), "\n".join(expected) + "\n", fourstate=state == "xz",
    )


def cases():
    return [make_case(*row) for row in product(
        (7, 31, 33, 64, 65, 129), LAYOUTS,
        ("slice", "fields", "widen", "coordinate"), ("known", "xz"),
    )]
