# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Conditional bindings through a structure and two levels of tagged unions."""

from itertools import product

from common import Case

NAME = "nested_tag_patterns"
VERSION = 1
CHAPTER = 12


def make_case(width, layout, spelling, state):
    raw = 0x19EAE52C098E35F26 & ((1 << width) - 1)
    packed = " packed" if layout == "packed" else ""
    name = f"test_gen_tag_pattern_{width}_{layout}_{spelling}_{state}"
    setup = f"frame.marker = 2'b{'01' if state == 'filtered' else '10'};\n"
    setup += ("    frame.payload = tagged Pause;\n" if state == "inner"
              else f"    frame.payload = tagged Data {width}'h{raw:x};\n")
    setup += ("    packet = tagged Idle;" if state == "outer"
              else "    packet = tagged Frame frame;")

    def pattern(binding):
        if spelling == "named":
            return f"tagged Frame '{{payload: tagged Data .{binding}, marker: 2'b10}}"
        return f"tagged Frame '{{2'b10, tagged Data .{binding}}}"

    body = f"""module {name};
  typedef bit [{width - 1}:0] word_t;
  typedef union tagged{packed} {{ void Pause; word_t Data; }} payload_t;
  typedef struct{packed} {{ bit [1:0] marker; payload_t payload; }} frame_t;
  typedef union tagged{packed} {{ void Idle; frame_t Frame; }} packet_t;
  frame_t frame;
  packet_t packet;
  int calls = 0;
  word_t conditional_value;

  function automatic packet_t pick();
    calls++;
    return packet;
  endfunction

  initial begin
    {setup}
    case (pick()) matches
      {pattern("value")} &&& value == '0:
        $display("case=zero");
      {pattern("value")} &&& value != '0:
        $display("case=%h", value);
      default: $display("case=miss");
    endcase
    if (pick() matches {pattern("value")})
      $display("if=%h", value);
    else
      $display("if=miss");
    conditional_value =
      pick() matches {pattern("value")} ? value : '1;
    $display("conditional=%h calls=%0d", conditional_value, calls);
  end
endmodule"""
    digits = (width + 3) // 4
    payload = f"{raw:0{digits}x}"
    fallback = f"{(1 << width) - 1:0{digits}x}"
    expected = (f"case={payload}\nif={payload}\nconditional={payload} calls=3\n" if state == "match"
                else f"case=miss\nif=miss\nconditional={fallback} calls=3\n")
    return Case(name, "Nested tagged patterns bind payloads only on a successful match",
                "12.6.1 12.6.2 12.6.3 7.3.2",
                "Exercise an outer tag, a structure marker and an inner tag. "
                "Check named or positional bindings in case, if and conditional expressions, "
                "and count evaluations of each match operand.",
                body, expected)


def cases():
    return [make_case(*row) for row in product((4, 9, 33, 65), ("packed", "unpacked"),
                                              ("named", "ordered"), ("match", "filtered", "inner", "outer"))]
