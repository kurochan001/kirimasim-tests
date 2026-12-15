/*
:name: test_setuphold_negative_sum_below_precision
:description: A setuphold check with a negative setup limit and a sum below one precision unit can reach the initial process
:tags: ch31
:type: simulation
:lrm: 1800-2023 31.3.3 31.9 31.9.1
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_setuphold_negative_sum_below_precision.expected
*/
// This probes elaboration only. The sum is -3 ns at 1 ns precision.
// There is no stimulus for a timing violation. A warning is permitted.
`timescale 1ns/1ns
module tcell(input wire clk, input wire d);
  specify
    $setuphold(posedge clk, d, -5, 2);
  endspecify
endmodule

module test_setuphold_negative_sum_below_precision;
  logic clk = 0, d = 0;
  tcell u(.clk(clk), .d(d));
  initial #1 $display("built");
endmodule
