/*
:name: test_wired_net_arrays_through_inout_ports
:description: Each element of a wand or wor array is resolved with the drivers on both sides of an inout array port, and both sides read the same value (IEEE 1800-2023 Section 6.6.3)
:tags: ch6
:type: simulation
:lrm: 1800-2023 6.6.3 7.4.2 23.3.3.7
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_wired_net_arrays_through_inout_ports.expected
*/
// IEEE 1800-2023 §6.6.3: a wand net is 0 if any driver is 0, and a wor net is
// 1 if any driver is 1. The nets are declared as unpacked arrays (§7.4.2), so
// every element is a net of that type. An inout port joins the nets on its two
// sides (§23.3.3.7), so each element has one driver inside and one outside.
// The drivers of the elements with the index 1 differ. A tool that resolves an
// array like a wire gives x there.
//
// Icarus Verilog 13.0 does not support inout ports with unpacked dimensions,
// and Verilator 5.054 does not build the array port, so the expected output
// follows the cited clauses.

`timescale 1ns/1ns

module wired_array_peer (inout wand low[1:0], inout wor high[1:0]);
  assign low[1] = 1'b0;
  assign low[0] = 1'b1;
  assign high[1] = 1'b1;
  assign high[0] = 1'b0;
endmodule

module test_wired_net_arrays_through_inout_ports;
  wand low[1:0];
  wor high[1:0];

  assign low[1] = 1'b1;
  assign low[0] = 1'b1;
  assign high[1] = 1'b0;
  assign high[0] = 1'b0;

  wired_array_peer peer (low, high);

  initial #1 begin
    $display("wand %b%b, peer %b%b", low[1], low[0], peer.low[1], peer.low[0]);
    $display("wor  %b%b, peer %b%b", high[1], high[0], peer.high[1],
             peer.high[0]);
  end
endmodule
