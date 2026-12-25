/*
:name: test_enum_base_type_range_selects
:description: Selects of an enumeration variable use the range that its base type declares, for a range that does not end at 0 and for an ascending range (IEEE 1800-2023 Section 6.19)
:tags: ch6
:type: simulation
:lrm: 1800-2023 6.19 11.5.1 20.7
:oracle: spec iverilog@13.0 verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_enum_base_type_range_selects.expected
*/
// IEEE 1800-2023 §6.19: the base type of an enumeration can be a vector with a
// range, and a variable of the enumeration has that type. §11.5.1: a
// bit-select or part-select addresses the bits by the declared range. So
// level[7] is the leftmost bit of a level_t, and order[0] that of an order_t.
// HIGH is 1100, FIRST is 1000 and LOW is 0011. A tool that numbers the bits of
// an enumeration from 0 finds level[7] outside the vector.

module test_enum_base_type_range_selects;
  typedef enum logic [7:4] {LOW = 4'b0011, HIGH = 4'b1100} level_t;
  typedef enum logic [0:3] {FIRST = 4'b1000, LAST = 4'b0001} order_t;

  level_t level = HIGH;
  order_t order = FIRST;
  int i;

  initial begin
    $display("bounds %0d:%0d and %0d:%0d", $left(level), $right(level),
             $left(order), $right(order));
    $display("level %b%b%b%b, parts %b %b", level[7], level[6], level[5],
             level[4], level[7:6], level[5:4]);
    $display("order %b%b%b%b, parts %b %b", order[0], order[1], order[2],
             order[3], order[0:1], order[2:3]);
    level = LOW;
    i = 5;
    $display("level[%0d] %b, level[%0d] %b", i, level[i], i + 1, level[i + 1]);
  end
endmodule
