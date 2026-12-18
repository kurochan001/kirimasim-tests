/*
:name: test_vpi_readonly_callback_rejects_immediate_write
:description: A read only synchronization callback cannot write a variable
:tags: ch38
:type: simulation
:lrm: 1800-2023 38.36.2 38.34
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_vpi_readonly_callback_rejects_immediate_write.expected
:vpi_c: @test_vpi_readonly_callback_rejects_immediate_write.c
*/
// Icarus 13.0 preserves the value but returns no VPI error for this write.
// Check both results independently of any diagnostic printed by the host.
`timescale 1ns/1ns
module test_vpi_readonly_callback_rejects_immediate_write;
  logic [7:0] sample = 37;

  initial #3 $display("after=%0d", sample);
endmodule
