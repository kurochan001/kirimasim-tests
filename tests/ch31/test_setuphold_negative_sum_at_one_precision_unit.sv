/*
:name: test_setuphold_negative_sum_at_one_precision_unit
:description: A setuphold check with negative hold and a sum of one precision unit can elaborate and complete
:tags: ch31
:type: simulation
:lrm: 1800-2023 31.3.3 31.9 31.9.1
:oracle: spec iverilog@13.0 verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_setuphold_negative_sum_at_one_precision_unit.expected
*/
// The one-tick sum tests the boundary from the other direction.
// The two-tick fixture separately observes a violation inside the window.
`timescale 1ns/1ns
module timing_target(input wire clk, data);
  specify
    $setuphold(posedge clk, posedge data, 4, -3);
  endspecify
endmodule

module test_setuphold_negative_sum_at_one_precision_unit;
  reg clk_in = 0, data_in = 0;
  timing_target dut(clk_in, data_in);
  initial begin
    #10 data_in = 1;
    #4 clk_in = 1;
    #1 $display("completed");
  end
endmodule
