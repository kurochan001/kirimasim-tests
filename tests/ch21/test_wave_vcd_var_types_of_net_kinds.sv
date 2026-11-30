/*
:name: test_wave_vcd_var_types_of_net_kinds
:description: each kind of net is dumped with the var type of its kind (wire, tri, wand, wor, triand, trior, tri0, tri1, supply0, supply1) and a uwire net as wire, with the resolved value of the net at each time, as a viewer reading the VCD and the FST dump with wellen sees them (IEEE 1800-2023 Sections 21.7.2.1, 21.7.2.3 and 6.6)
:tags: ch21
:type: simulation
:lrm: 1800-2023 21.7.2.1 21.7.2.3 6.6.3 6.6.4 6.6.6
:oracle: spec
:spec_check: ai
:fourstate: yes
:nondeterministic: no
:expected_stdout: @test_wave_vcd_var_types_of_net_kinds.expected
:wave_expected: @test_wave_vcd_var_types_of_net_kinds.wave.expected
*/
// IEEE 1800-2023 §21.7.2.1 lists a var type for each kind of net (wire, tri,
// wand, wor, triand, trior, tri0, tri1, supply0, supply1 and trireg), and
// §21.7.2.3 says that a uwire net has the var type wire: the other kinds keep
// their own. The values are those of the resolved nets (§6.6): a wand or
// triand of 1 and d follows d, a wor or trior of 0 and d follows d, an
// undriven tri0 is 0 and an undriven tri1 is 1 (§6.6.4), and the supply nets
// are 0 and 1 (§6.6.6). At 10 the variables d and en change. trireg is left
// out: its charge decay is a separate subject. tools/run_wave.py reads the
// VCD and the FST dump with wellen, the reader of the Surfer viewer; both have
// to give the var types and values of the .wave.expected file. The design
// prints the values of the nets at the end. Icarus Verilog 13.0 writes every
// net as wire and leaves tri0 and tri1 out, and the pinned Verilator 5.054
// writes every variable as wire (see docs/simulator-differences.md).

`timescale 1ns/1ns

module test_wave_vcd_var_types_of_net_kinds;
  logic d = 1'b0;
  logic en = 1'b0;
  wire w;
  tri tr;
  wand wa;
  wor wo;
  triand ta;
  trior to;
  tri0 t0;
  tri1 t1;
  supply0 s0;
  supply1 s1;
  uwire uw;
  assign w = d;
  assign tr = ~d;
  assign wa = 1'b1;
  assign wa = d;
  assign wo = 1'b0;
  assign wo = d;
  assign ta = 1'b1;
  assign ta = d;
  assign to = 1'b0;
  assign to = d;
  assign t0 = en ? 1'b1 : 1'bz;
  assign t1 = en ? 1'b0 : 1'bz;
  assign uw = en;

  initial begin
    $dumpfile("wave.vcd");
    $dumpvars;
    #10 d = 1'b1;
    en = 1'b1;
    #10 $display("w=%b tr=%b wa=%b wo=%b ta=%b to=%b t0=%b t1=%b s0=%b s1=%b uw=%b",
                 w, tr, wa, wo, ta, to, t0, t1, s0, s1, uw);
    $finish;
  end
endmodule
