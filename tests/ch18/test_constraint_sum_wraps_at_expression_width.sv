/*
:name: test_constraint_sum_wraps_at_expression_width
:description: A sum in a constraint has the width that its comparison gives it, so it wraps around for a 4-bit constant and does not for a wider one (IEEE 1800-2023 Section 18.3)
:tags: ch18
:type: simulation
:lrm: 1800-2023 18.3 11.6.1 11.6.2
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_constraint_sum_wraps_at_expression_width.expected
*/
// IEEE 1800-2023 §18.3: the expressions of a constraint are SystemVerilog
// expressions with their usual widths. The operands of == are extended to the
// wider of the two (§11.6.1), and a sum keeps no carry beyond that width
// (§11.6.2). a and b are at least 9. With 4'd2 the sum has 4 bits, and only 9
// + 9 = 18 gives 2. With 5'd30 the sum 15 + 15 fits. The literal 2 has 32
// bits, so no pair is a solution, and randomize() returns 0 and changes
// nothing. In 4 bits 9 - 10 is 15.
//
// Icarus Verilog 13.0 does not support constraints.

module test_constraint_sum_wraps_at_expression_width;
  class item;
    rand bit [3:0] a, b;
    constraint c_high { a > 8; b > 8; }
  endclass

  item p = new;
  int ok;

  initial begin
    ok = p.randomize() with { a + b == 4'd2; };
    $display("sum, 4 bits: %0d, %0d %0d", ok, p.a, p.b);
    ok = p.randomize() with { a + b == 5'd30; };
    $display("sum, 5 bits: %0d, %0d %0d", ok, p.a, p.b);
    ok = p.randomize() with { a + b == 2; };
    $display("sum, 32 bits: %0d, %0d %0d", ok, p.a, p.b);
    ok = p.randomize() with { a - b == 4'd15; a < 10; };
    $display("difference, 4 bits: %0d, %0d %0d", ok, p.a, p.b);
  end
endmodule
