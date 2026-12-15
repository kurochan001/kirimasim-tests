/*
:name: test_setuphold_negative_sum_two_precision_units
:description: With a negative hold limit a two-tick setuphold window triggers only for the interior tick
:tags: ch31
:type: simulation
:lrm: 1800-2023 31.3.3 31.9 31.9.1
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:negative_timing: enabled
:expected_stdout: @test_setuphold_negative_sum_two_precision_units.expected
*/
// At clock time 20, setup 5 and hold -3 make the open window (15, 17).
// Use independent checks so two erroneous transitions cannot cancel out.
`timescale 1ns/1ns
module sum_window(input wire clk, data, output reg notifier);
  initial notifier = 0;
  specify
    $setuphold(posedge clk, posedge data, 5, -3, notifier);
  endspecify
endmodule

module test_setuphold_negative_sum_two_precision_units;
  logic clk = 0, early = 0, middle = 0, late = 0;
  wire at_start, inside_window, at_end;
  sum_window a(clk, early, at_start);
  sum_window b(clk, middle, inside_window);
  sum_window c(clk, late, at_end);
  initial begin
    #15 early = 1;
    #1 middle = 1;
    #1 late = 1;
    #3 clk = 1;
    #12 $display("start=%b interior=%b end=%b", at_start, inside_window, at_end);
  end
endmodule
