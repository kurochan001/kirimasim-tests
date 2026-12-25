/*
:name: test_force_release_through_virtual_interface
:description: force and release reach a variable of an interface instance through a virtual interface variable and leave another instance alone (IEEE 1800-2023 Section 10.6.2)
:tags: ch10
:type: simulation
:lrm: 1800-2023 10.6.2 25.9
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_force_release_through_virtual_interface.expected
*/
// IEEE 1800-2023 §25.9: after a virtual interface has been initialized, the
// components of its interface instance are available through it in procedural
// statements. §10.6.2: force and release are procedural statements, and their
// target can be a variable. v refers to a, so the force holds a.data at be
// against the write at 1, and the variable keeps be after the release until
// the next write. The variable v is static, so §6.21 does not restrict its use
// here.
//
// No fixed release confirms the output: Icarus Verilog 13.0 does not support
// virtual interfaces, and Verilator 5.054 does not support this target. With
// a.data in place of v.data, Verilator prints the expected lines.

`timescale 1ns/1ns

interface force_vif_bus;
  logic [7:0] data = 8'h11;
endinterface

module test_force_release_through_virtual_interface;
  force_vif_bus a (), b ();
  virtual force_vif_bus v;

  initial begin
    v = a;
    force v.data = 8'hbe;
    #1 a.data = 8'h22;
    b.data = 8'h33;
    #1 $display("forced:   %h %h", a.data, b.data);
    release v.data;
    #1 $display("released: %h %h", a.data, b.data);
    v.data = 8'h44;
    #1 $display("written:  %h %h", a.data, b.data);
  end
endmodule
