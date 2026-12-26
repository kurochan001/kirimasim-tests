/*
:name: test_supply_net_arrays_resolve_each_element
:description: Every element of an array of supply0 or supply1 nets has its own supply driver, which wins over strong drivers and gives x against an opposite supply driver (IEEE 1800-2023 Section 28.15.3)
:tags: ch28
:type: simulation
:lrm: 1800-2023 28.15.3 6.6.6 28.12.1 7.4.2 28.3.2
:oracle: spec
:spec_check: ai
:fourstate: yes
:nondeterministic: no
:expected_stdout: @test_supply_net_arrays_resolve_each_element.expected
*/
// IEEE 1800-2023 §6.6.6, §28.15.3: a supply0 net has a driver of supply
// strength with the value 0, and a supply1 net one with the value 1. A net
// array is a collection of such nets (§7.4.2). So an element without another
// driver has the supply value, a continuous assignment of the default strong
// strength loses, and a second driver of supply strength with the opposite
// value gives x (§28.12.1). The second driver is a buffer with a strength
// specification (§28.3.2), because a continuous assignment to a supply net
// cannot have one (§10.3.4).
//
// Icarus Verilog 13.0 lets the continuous assignments win over the supply
// value of an element and prints 0 1 1 for low. Verilator 5.054 does not
// support a drive strength on an element. So the expected output follows the
// cited clauses.

`timescale 1ns/1ns

module test_supply_net_arrays_resolve_each_element;
  supply0 low[0:2];
  supply1 [3:0] high[1:0];
  supply1 grid[0:1][2:1];

  assign low[1] = 1'b1;
  buf (supply0, supply1) high_driver(low[2], 1'b1);
  assign high[0] = 4'b0000;
  buf (supply0, supply1) low_driver(high[1][2], 1'b0);

  initial #1 begin
    $display("low %b %b %b", low[0], low[1], low[2]);
    $display("high %b %b", high[1], high[0]);
    $display("grid %b%b%b%b", grid[0][1], grid[0][2], grid[1][1], grid[1][2]);
  end
endmodule
