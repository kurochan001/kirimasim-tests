/*
:name: test_recrem_negative_recovery_sum_at_one_precision_unit
:description: A negative recovery limit with a recrem sum of one precision unit permits simulation to start
:tags: ch31
:type: simulation
:lrm: 1800-2023 31.3.6 31.9 31.9.1
:oracle: spec iverilog@13.0 verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_recrem_negative_recovery_sum_at_one_precision_unit.expected
*/
`timescale 1ns/1ns
// The sum is one tick. Probe acceptance with net terminals and allow
// warnings. The separate two-tick test checks the notifier.
module timing_target(input wire rst_n, clk);
  specify
    $recrem(posedge rst_n, posedge clk, -3, 4);
  endspecify
endmodule

module test_recrem_negative_recovery_sum_at_one_precision_unit;
  logic reset_in = 0, clock_in = 0;
  timing_target dut(reset_in, clock_in);
  initial #1 $display("simulation started");
endmodule
