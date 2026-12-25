/*
:name: test_delay_control_followed_by_delay_control
:description: A delay control with a parameter, a variable or a parenthesized expression can be followed by another timing control in the same statement (IEEE 1800-2023 Section 9.4)
:tags: ch9
:type: simulation
:lrm: 1800-2023 9.4 9.4.1
:oracle: spec iverilog@13.0 verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_delay_control_followed_by_delay_control.expected
*/
// IEEE 1800-2023 §9.4, §9.4.1: a timing control is followed by a statement,
// which can itself begin with a timing control. The delay value can be a
// number, an identifier or an expression in parentheses. So #D #3 waits for 2
// and then for 3, as #2 #3 does. A parser that looks for a parameter
// assignment after the identifier reports a syntax error.

`timescale 1ns/1ns

module test_delay_control_followed_by_delay_control;
  parameter int D = 2;
  int v = 4;
  event go;

  initial begin
    #2 #3 $display("%0d: number, number", $time);
    #D #3 $display("%0d: parameter, number", $time);
    #v #D $display("%0d: variable, parameter", $time);
    #(D + 1) #v $display("%0d: expression, variable", $time);
    #D @go $display("%0d: parameter, event", $time);
  end

  initial #40 -> go;
endmodule
