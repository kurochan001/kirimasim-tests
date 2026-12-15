/*
:name: test_recrem_negative_recovery_two_tick_window
:description: With negative recovery only the interior tick of a two-tick recrem window toggles the notifier
:tags: ch31
:type: simulation
:lrm: 1800-2023 31.3.6 31.9 31.9.1
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:negative_timing: enabled
:expected_stdout: @test_recrem_negative_recovery_two_tick_window.expected
*/
`timescale 1ns/1ns
// The clk edge at 10 precedes the rst_n edges at 13, 14 and 15.
// Only the gap of four ticks lies strictly between three and five.
module rr_cell(input wire reference, at_time, output reg notifier);
  wire clk = reference, rst_n = at_time;
  initial notifier = 0;
  specify
    $recrem(posedge rst_n, posedge clk, -3, 5, notifier);
  endspecify
endmodule

module test_recrem_negative_recovery_two_tick_window;
  logic first = 0, early = 0, middle = 0, late = 0;
  wire at_start, inside_window, at_end;
  rr_cell a(first, early, at_start);
  rr_cell b(first, middle, inside_window);
  rr_cell c(first, late, at_end);
  initial begin
    #10 first = 1;
    #3 early = 1;
    #1 middle = 1;
    #1 late = 1;
    #15 $display("start=%b interior=%b end=%b", at_start, inside_window, at_end);
  end
endmodule
