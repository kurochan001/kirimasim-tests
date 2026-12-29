/*
:name: test_inconsistent_negative_limits_clear_numerically_smallest_limit
:description: An inconsistent pair of negative timing limits clears the numerically smaller limit and delays the other reference
:tags: ch31
:type: simulation
:lrm: 1800-2023 31.9.1 31.9.4 31.3.3
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:negative_timing: enabled
:expected_stdout: @test_inconsistent_negative_limits_clear_numerically_smallest_limit.expected
:expected_stderr_regex: (?im)^(?=[^\n]*warning)(?=[^\n]*(?:negative|timing|limit))(?=[^\n]*(?:\binconsisten|\bno\b[^\n]*(?:solution|delays[^\n]*meet)|\bunsatisfiable|\bcontradic))[^\n]+
*/
// The expected results require negative timing checks to be enabled.
// 31.9.1 asks for a warning but not for its words. The words of the regex are
// matched whole, so that the name of this module in other messages does not
// count as the warning.
// 31.9.1 says that a setup limit of -7 creates a delay of 7 for the reference,
// while the delays of Figure 31-6 in 31.9.2 keep the delayed reference a unit
// of precision inside the windows (10.01 for a setup limit of -10). The
// precision is finer than the time unit, so $time gives the same times under
// either reading.
`timescale 1ns/100ps
module timing_target(input var bit left_signal, right_signal);
  wire delayed_left, delayed_right;
  time right_rise;
  always @(posedge delayed_right) right_rise = $time;
  specify
    $setuphold(posedge left_signal, posedge right_signal, -4, 8, , , ,
               delayed_left, delayed_right);
    $setuphold(posedge right_signal, posedge left_signal, -2, 6, , , ,
               delayed_right, delayed_left);
  endspecify
endmodule

module test_inconsistent_negative_limits_clear_numerically_smallest_limit;
  bit left_signal, right_signal;
  timing_target dut(left_signal, right_signal);
  initial begin
    #20 left_signal = 1;
    right_signal = 1;
    #1 $display("early=%b%b", dut.delayed_left, dut.delayed_right);
    #4 $display("late=%b%b right_rise=%0d", dut.delayed_left, dut.delayed_right, dut.right_rise);
  end
endmodule
