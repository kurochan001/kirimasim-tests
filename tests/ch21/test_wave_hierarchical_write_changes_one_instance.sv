/*
:name: test_wave_hierarchical_write_changes_one_instance
:description: an assignment through a hierarchical name to the variable of one instance changes that variable only, so the VCD and the FST dump list a change for that instance and none for the same variable of another instance of the module, as a viewer reading them with wellen sees (IEEE 1800-2023 Sections 21.7.2.1 and 23.6)
:tags: ch21
:type: simulation
:lrm: 1800-2023 21.7.2.1 23.6
:oracle: spec iverilog@13.0
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_wave_hierarchical_write_changes_one_instance.expected
:wave_expected: @test_wave_hierarchical_write_changes_one_instance.wave.expected
*/
// IEEE 1800-2023 §23.6: a hierarchical name names one object, here the
// variable v of the instance first or of the instance second of the same
// module. §21.7.2.1: each time in the dump lists the variables whose value
// changed then. The design writes first.v at 10 and second.v at 20 through
// hierarchical names, and second.v back to 0 at 30, so each time lists the
// one variable written; the other instance keeps its value. A write made
// inside an instance is the control: third, of another module without
// parameters, changes its v at 40 from its own initial procedure.
// tools/run_wave.py reads the VCD and the FST dump with wellen, the reader of
// the Surfer viewer. The design prints the values at the end.

`timescale 1ns/1ns

module wave_hier_unit;
  logic v = 1'b0;
endmodule

module wave_hier_self;
  logic v = 1'b0;
  initial #40 v = 1'b1;
endmodule

module test_wave_hierarchical_write_changes_one_instance;
  wave_hier_unit first();
  wave_hier_unit second();
  wave_hier_self third();

  initial begin
    $dumpfile("wave.vcd");
    $dumpvars;
    #10 first.v = 1'b1;
    #10 second.v = 1'b1;
    #10 second.v = 1'b0;
    #20 $display("first=%b second=%b third=%b", first.v, second.v, third.v);
    $finish;
  end
endmodule
