/*
:name: test_wave_dump_off_on_all_flush_timing
:description: a viewer reading the VCD and the FST dump with wellen sees every variable as x from the time of $dumpoff, no change until $dumpon, the values of the time of $dumpon from then, and no change of value at $dumpall or $dumpflush (IEEE 1800-2023 Sections 21.7.1.3, 21.7.1.4 and 21.7.1.6)
:tags: ch21
:type: simulation
:lrm: 1800-2023 21.7.1.3 21.7.1.4 21.7.1.6
:oracle: spec iverilog@13.0
:spec_check: ai
:fourstate: yes
:nondeterministic: no
:expected_stdout: @test_wave_dump_off_on_all_flush_timing.expected
:wave_expected: @test_wave_dump_off_on_all_flush_timing.wave.expected
*/
// IEEE 1800-2023 §21.7.1.3: $dumpoff makes a checkpoint in which every
// dumped variable is x, no change is dumped until $dumpon, and $dumpon dumps
// each variable with its value then. §21.7.1.4: $dumpall dumps the current
// values. §21.7.1.6: $dumpflush writes out the buffered data. Here $dumpoff
// runs at 20 and 60, the changes at 25 are not dumped, $dumpon runs at 30
// after a change of the same time, $dumpall and $dumpflush run at 40. At 60
// a change follows $dumpoff in the same time step; whether a tool writes it
// before the checkpoint is not fixed, but the value at the end of 60 is x
// either way. tools/run_wave.py reads the VCD and the FST dump with wellen,
// the reader of the Surfer viewer, which keeps a record only where a value
// changes: the $dumpall checkpoint repeats the values and so is not seen,
// and nor is $dumpflush, which changes no value. No real variable is dumped:
// a real has no x, and what a tool writes for it at $dumpoff is its choice.
// The design prints the values it holds at the end. The pinned Verilator
// 5.054 ignores $dumpoff: it writes no x and dumps the changes of 25.

`timescale 1ns/1ns

module test_wave_dump_off_on_all_flush_timing;
  logic a = 1'b0;
  logic [3:0] n = 4'h3;

  initial begin
    $dumpfile("wave.vcd");
    $dumpvars;
    #10 a = 1'b1;
    n = 4'h4;
    #10 $dumpoff;
    #5 a = 1'b0;
    n = 4'h5;
    #5 n = 4'h6;
    $dumpon;
    #10 $dumpall;
    $dumpflush;
    #10 n = 4'h7;
    #10 $dumpoff;
    n = 4'h8;
    #10 $display("a=%b n=%h", a, n);
    $finish;
  end
endmodule
