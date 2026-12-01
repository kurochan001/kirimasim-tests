/*
:name: test_wave_dumpon_dumps_values_written_through_hierarchical_names
:description: values written while dumping is off, through a hierarchical name or a hierarchical task call into another instance as well as from inside the instance, are the values $dumpon dumps, as a viewer reading the VCD and the FST dump with wellen sees (IEEE 1800-2023 Sections 21.7.1.3 and 23.6)
:tags: ch21
:type: simulation
:lrm: 1800-2023 21.7.1.3 21.7.2.1 23.6
:oracle: spec iverilog@13.0
:spec_check: ai
:fourstate: yes
:nondeterministic: no
:expected_stdout: @test_wave_dumpon_dumps_values_written_through_hierarchical_names.expected
:wave_expected: @test_wave_dumpon_dumps_values_written_through_hierarchical_names.wave.expected
*/
// IEEE 1800-2023 §21.7.1.3: $dumpoff makes a checkpoint in which every dumped
// variable is x and stops dumping changes; $dumpon dumps every variable with
// its value at that time. The value is the one the variable holds, however it
// got it. While dumping is off, between 20 and 30, the top module writes
// first.v through a hierarchical name (§23.6) and calls the task set of the
// instance second through a hierarchical name, which writes second.v; the
// instance third writes its own w, and the top module its own local_v, as
// controls. At 30 $dumpon must dump 9, 5, c and 7, not the values held
// before $dumpoff. A hierarchical write at 35, while dumping is on, is dumped
// as a change. tools/run_wave.py reads the VCD and the FST dump with wellen,
// the reader of the Surfer viewer, which keeps a record only where a value
// changes. The design prints the values at the end.

`timescale 1ns/1ns

module wave_resume_unit;
  logic [3:0] v = 4'h0;

  task automatic set(input logic [3:0] value);
    v = value;
  endtask
endmodule

module wave_resume_self;
  logic [3:0] w = 4'h0;

  initial #25 w = 4'hc;
endmodule

module test_wave_dumpon_dumps_values_written_through_hierarchical_names;
  wave_resume_unit first();
  wave_resume_unit second();
  wave_resume_self third();
  logic [3:0] local_v = 4'h0;

  initial begin
    $dumpfile("wave.vcd");
    $dumpvars;
    #10 first.v = 4'h3;
    #10 $dumpoff;
    #5 first.v = 4'h9;
    second.set(4'h5);
    local_v = 4'h7;
    #5 $dumpon;
    #5 first.v = 4'h2;
    #5 $display("first=%h second=%h third=%h local=%h", first.v, second.v, third.w, local_v);
    $finish;
  end
endmodule
