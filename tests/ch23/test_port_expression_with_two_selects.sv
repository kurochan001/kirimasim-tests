/*
:name: test_port_expression_with_two_selects
:description: A port expression can be an element and a bit of a packed array, a part of an element, and a concatenation of these (IEEE 1800-2023 Section 23.2.2.1)
:tags: ch23
:type: simulation
:lrm: 1800-2023 23.2.2.1 23.3.3
:oracle: spec
:spec_check: ai
:fourstate: yes
:nondeterministic: no
:expected_stdout: @test_port_expression_with_two_selects.expected
*/
// IEEE 1800-2023 §23.2.2.1: in a non-ANSI header a port can have an explicit
// name and a port expression, which is a reference to a port identifier with a
// constant select, or a concatenation of such references. The select of a
// packed array can have more than one index. The three input ports drive five
// of the eight bits of m; the other three have no driver and are z. The port
// out takes three bits of r[1].
//
// Neither Icarus Verilog 13.0 nor Verilator 5.054 supports such ports, so the
// expected output follows the cited clauses.

`timescale 1ns/1ns

module two_select_ports (.one(m[1][3]), .part(m[0][2:1]),
                         .mixed({m[1][0], m[0][3]}), .out(r[1][2:0]));
  input [1:0][3:0] m;
  output [1:0][3:0] r;
  assign r[1] = 4'b0110;
  assign r[0] = 4'b1001;
  initial #1 $display("m %b_%b", m[1], m[0]);
endmodule

module test_port_expression_with_two_selects;
  logic one = 1;
  logic [1:0] part = 2'b10, mixed = 2'b01;
  wire [2:0] out;

  two_select_ports u (.one(one), .part(part), .mixed(mixed), .out(out));

  initial #2 $display("out %b", out);
endmodule
