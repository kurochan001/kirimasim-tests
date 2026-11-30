/*
:name: test_wave_dumpvars_level_two_and_added_variable
:description: $dumpvars with level 2 dumps the variables of the named module instance and of the instances one level below it but not of their own instances, and a second $dumpvars at the same time naming one variable two levels further down adds that variable alone; a viewer reading the VCD file with wellen sees those scopes and variables and only their changes (IEEE 1800-2023 Section 21.7.1.2)
:tags: ch21
:type: simulation
:lrm: 1800-2023 21.7.1.2 21.7.2.1
:oracle: spec iverilog@13.0
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_wave_dumpvars_level_two_and_added_variable.expected
:wave_expected: @test_wave_dumpvars_level_two_and_added_variable.wave.expected
:wave_formats: vcd
*/
// IEEE 1800-2023 §21.7.1.2: the first argument of $dumpvars is the number of
// levels of hierarchy to dump below each module instance named after it; with
// 2, the variables of the named instance and of the instances directly below
// it are dumped, and those of the instances below them are not. A variable
// named as an argument is dumped alone, and every $dumpvars has to run at the
// same time. Here the top has two instances of lvl_mid, mid and side, each
// with an instance leaf; level 2 from the top dumps top_bit and the two
// mid_bit variables, and the second call adds side.leaf.leaf_bit only. At 10
// the design writes all five bits by hierarchical names; the changes of
// mid.leaf.leaf_bit and side.leaf.other_leaf_bit, which are not dumped, do not
// appear, nor does a change of side.mid_bit, which keeps its value.
// tools/run_wave.py reads the VCD file with wellen, the reader of the Surfer
// viewer. FST is not checked: kirimasim makes FST only with --wave, which
// dumps everything. The design prints the values it holds at the end.

`timescale 1ns/1ns

module lvl_leaf;
  logic leaf_bit = 1'b1;
  logic other_leaf_bit = 1'b0;
endmodule

module lvl_mid;
  logic mid_bit = 1'b0;
  lvl_leaf leaf();
endmodule

module test_wave_dumpvars_level_two_and_added_variable;
  logic top_bit = 1'b1;
  lvl_mid mid();
  lvl_mid side();

  initial begin
    $dumpfile("wave.vcd");
    $dumpvars(2, test_wave_dumpvars_level_two_and_added_variable);
    $dumpvars(0, test_wave_dumpvars_level_two_and_added_variable.side.leaf.leaf_bit);
    #10 top_bit = 1'b0;
    mid.mid_bit = 1'b1;
    mid.leaf.leaf_bit = 1'b0;
    side.leaf.leaf_bit = 1'b0;
    side.leaf.other_leaf_bit = 1'b1;
    #10 $display("top=%b mid=%b side=%b mid.leaf=%b side.leaf=%b/%b", top_bit,
                 mid.mid_bit, side.mid_bit, mid.leaf.leaf_bit, side.leaf.leaf_bit,
                 side.leaf.other_leaf_bit);
    $finish;
  end
endmodule
