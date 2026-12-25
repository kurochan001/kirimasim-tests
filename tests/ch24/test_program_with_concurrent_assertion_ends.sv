/*
:name: test_program_with_concurrent_assertion_ends
:description: The simulation ends when the last initial procedure of the programs ends, although a program holds concurrent assertions and the clock of the design goes on (IEEE 1800-2023 Section 24.3)
:tags: ch24
:type: simulation
:lrm: 1800-2023 24.3 16.14 24.3.1
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_program_with_concurrent_assertion_ends.expected
*/
// IEEE 1800-2023 §24.3: when all initial procedures of all programs have
// ended, the simulation finishes at once, as with $finish. A concurrent
// assertion of a program (§16.14) is not an initial procedure, and neither is
// the clock of the design, so they do not keep the simulation running. a is 1
// from 12 on, and the edges at 15 and 25 are the last before 32. A tool that
// counts the assertions as running threads of the program does not end.
//
// Icarus Verilog 13.0 does not support concurrent assertions, and Verilator
// 5.054 does not support nested programs, so the expected output follows the
// cited clauses.

`timescale 1ns/1ns

module test_program_with_concurrent_assertion_ends;
  logic clk = 0, a = 0;
  int ticks = 0;

  always #5 clk = ~clk;
  always @(posedge clk) ticks++;

  program p;
    int hits = 0, pairs = 0;
    c_property: cover property (@(posedge clk) a) hits++;
    c_sequence: cover sequence (@(posedge clk) a ##1 a) pairs++;
    initial begin
      #12 a = 1;
      #20 $display("%0d: hits %0d, pairs %0d", $time, hits, pairs);
    end
  endprogram

  final $display("ended at %0d after %0d edges", $time, ticks);
endmodule
