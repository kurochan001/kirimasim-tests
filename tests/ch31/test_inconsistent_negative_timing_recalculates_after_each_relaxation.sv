/*
:name: test_inconsistent_negative_timing_recalculates_after_each_relaxation
:description: Two incompatible negative timing cycles require two limit relaxations before the reference delays are consistent
:tags: ch31
:type: simulation
:lrm: 1800-2023 31.9.1 31.9.4 31.3.3
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:negative_timing: enabled
:expected_stdout: @test_inconsistent_negative_timing_recalculates_after_each_relaxation.expected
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
// 31.9.1 sets "the smallest negative limit value" to 0 and recalculates. At
// each step the smallest negative limit of all the checks is also the smallest
// of the checks that still conflict: -7 first, then -5. Either reading leaves
// y delayed by 3.
`timescale 1ns/100ps
module timing_target(input var bit x, y, z);
  wire delayed_x, delayed_y, delayed_z;
  time y_rise;
  always @(posedge delayed_y) y_rise = $time;
  specify
    $setuphold(posedge x, posedge y, -7, 12, , , , delayed_x, delayed_y);
    $setuphold(posedge y, posedge x, -2, 8, , , , delayed_y, delayed_x);
    $setuphold(posedge z, posedge y, -5, 9, , , , delayed_z, delayed_y);
    $setuphold(posedge y, posedge z, -3, 7, , , , delayed_y, delayed_z);
  endspecify
endmodule

module test_inconsistent_negative_timing_recalculates_after_each_relaxation;
  bit x, y, z;
  timing_target dut(x, y, z);
  initial begin
    #20 x = 1;
    y = 1;
    z = 1;
    #1 $display("early x/y/z=%b%b%b", dut.delayed_x, dut.delayed_y, dut.delayed_z);
    #6 $display("late x/y/z=%b%b%b y_rise=%0d",
                dut.delayed_x, dut.delayed_y, dut.delayed_z, dut.y_rise);
  end
endmodule
