/*
:name: test_constraint_inside_mixed_signedness
:description: inside in a constraint compares a signed member with an unsigned value as the operator does outside a constraint, so a negative value is a solution (IEEE 1800-2023 Section 18.3)
:tags: ch18
:type: simulation
:lrm: 1800-2023 18.3 11.4.13 11.8.1 11.8.2
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_constraint_inside_mixed_signedness.expected
*/
// IEEE 1800-2023 §18.3: the expressions of a constraint have the meaning that
// they have elsewhere. inside compares s with 6'd6 (§11.4.13). One operand of
// the comparison is unsigned, so the comparison is unsigned and s is extended
// with zeros to 6 bits (§11.8.1, §11.8.2): -2 is 3'b110 and becomes 6, and it
// is the only value of s that equals 6. The range for t is signed on both
// sides, so t is extended with its sign and has to be -4.
//
// Icarus Verilog 13.0 does not support inside. Verilator 5.054 gives 0 for v
// inside {6'd6}, although it gives 1 for v == 6'd6, and prints the expected
// lines when both places use that comparison with an explicit extension of s.

module test_constraint_inside_mixed_signedness;
  class item;
    rand bit signed [2:0] s;
    rand bit signed [2:0] t;
    constraint c_unsigned { s inside {6'd6}; }
    constraint c_signed { t inside {[-6'sd4 : -6'sd4]}; }
  endclass

  item p = new;
  bit signed [2:0] v = -3'sd2;
  int ok;

  initial begin
    $display("outside: %b", v inside {6'd6});
    ok = p.randomize();
    $display("randomize %0d, s %0d, t %0d", ok, p.s, p.t);
  end
endmodule
