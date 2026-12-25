/*
:name: test_nonblocking_assignment_to_assignment_pattern
:description: The target of a nonblocking assignment can be an assignment pattern of variables, with and without a type, which takes the old values and swaps two variables (IEEE 1800-2023 Section 10.4.2)
:tags: ch10
:type: simulation
:lrm: 1800-2023 10.4.2 10.9 10.9.1
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_nonblocking_assignment_to_assignment_pattern.expected
*/
// IEEE 1800-2023 §10.4.2: the target of a nonblocking assignment is a variable
// lvalue, and that can be an assignment pattern whose items are variables,
// with or without a type in front (§10.9). The right-hand side is evaluated
// when the statement is executed and the variables are updated in the NBA
// region. So the later write of source does not count, the first $display
// shows the old values, and the last assignment swaps p and q.
//
// Icarus Verilog 13.0 and Verilator 5.054 do not support an assignment pattern
// as this target, so the expected output follows the cited clauses.

`timescale 1ns/1ns

module test_nonblocking_assignment_to_assignment_pattern;
  typedef int pair_t[2];
  int p = 1, q = 2;
  pair_t source = '{3, 4};

  initial begin
    '{p, q} <= source;
    source = '{30, 40};
    $display("before %0d %0d", p, q);
    #1 $display("after %0d %0d", p, q);
    pair_t'{p, q} <= pair_t'{5, 6};
    #1 $display("typed %0d %0d", p, q);
    pair_t'{p, q} <= pair_t'{q, p};
    #1 $display("swapped %0d %0d", p, q);
  end
endmodule
