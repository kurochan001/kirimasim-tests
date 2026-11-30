/*
:name: test_wave_alias_nets_share_values
:description: two nets joined by alias are one net under two names; a viewer reading the VCD and the FST dump with wellen finds both names, each with the values of the one net at every time (IEEE 1800-2023 Sections 21.7.2.3 and 10.11)
:tags: ch21
:type: simulation
:lrm: 1800-2023 21.7.2.3 10.11
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_wave_alias_nets_share_values.expected
:wave_expected: @test_wave_alias_nets_share_values.wave.expected
*/
// IEEE 1800-2023 §10.11: alias makes the nets it names one net, which every
// name of it reads. §21.7.2.3: more than one name can have the same
// identifier code in a $var, as nets joined in the model can. Whether a tool
// gives the two names one code or two is its choice, and is not compared:
// tools/run_wave.py reads the VCD and the FST dump with wellen, the reader of
// the Surfer viewer, and both names have to be there as wires of one bit with
// the values driven on the net at 0, 10 and 20. The design prints the value
// of both names at the end. Icarus Verilog 13.0 does not support alias, and
// the pinned Verilator 5.054 writes every variable as wire.

`timescale 1ns/1ns

module test_wave_alias_nets_share_values;
  logic d = 1'b0;
  wire left, right;
  alias left = right;
  assign right = d;

  initial begin
    $dumpfile("wave.vcd");
    $dumpvars;
    #10 d = 1'b1;
    #10 d = 1'b0;
    #10 $display("left=%b right=%b", left, right);
    $finish;
  end
endmodule
