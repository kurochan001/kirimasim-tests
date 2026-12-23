/*
:name: test_checker_inferred_disable_in_procedure
:description: A checker formal that defaults to $inferred_disable has the default disable condition of the instance, or 1'b0 where there is none, in an always_ff procedure of the checker (IEEE 1800-2023 Section 17.4)
:tags: ch17
:type: simulation
:lrm: 1800-2023 17.4 17.5 17.3 16.14.7 16.15
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_checker_inferred_disable_in_procedure.expected
*/
// IEEE 1800-2023 §17.4, §16.14.7: a checker formal that is left to its default
// $inferred_disable stands for the condition of the default disable iff whose
// scope includes the instance, and for 1'b0 if there is none. §17.3: the actual
// is substituted for each reference to the formal in the body of the checker,
// so a procedure (§17.5) reads the same condition as an assertion does.
//
// The checker counts the clock edges since the last reset. The rising edges of
// clk are at 5, 15, ..., 75; rst is 1 at 5, 15 and 55 and changes between the
// edges, so its sampled value is its current value. The count is 3 after the
// edge at 45 and 2 after the edge at 75, for c_inferred as for c_explicit,
// which passes rst. The module without_default has no default disable iff, so
// its instance counts every edge: 5 and 8. A tool that reads the inferred
// reset as 0 prints 5 and 8 for c_inferred too.
//
// The expected output follows the cited clauses: Icarus Verilog 13.0 and
// kirimasim 0.7.1 do not support checker instances, and Verilator 5.054 does
// not support defaults of checker formals.

`timescale 1ns/1ns

checker edges_since_reset(event clock, logic reset = $inferred_disable,
                          output int count);
  int n = 0;

  always_ff @(clock)
    if (reset) n <= 0;
    else n <= n + 1;

  assign count = n;
endchecker

module without_default(input logic clk, output int count);
  edges_since_reset c(.clock(posedge clk), .count(count));
endmodule

module test_checker_inferred_disable_in_procedure;
  localparam bit [0:7] RST = 8'b1100_0100;

  logic clk = 0, rst = 1;
  int inferred_count, explicit_count, no_default_count;

  default disable iff (rst);

  edges_since_reset c_inferred(.clock(posedge clk), .count(inferred_count));
  edges_since_reset c_explicit(.clock(posedge clk), .reset(rst),
                               .count(explicit_count));
  without_default none(.clk(clk), .count(no_default_count));

  always #5 clk = ~clk;

  initial
    for (int i = 0; i < 8; i++) begin
      rst = RST[i];
      #10;
      if (i == 4 || i == 7)
        $display("%0d: inferred %0d, explicit %0d, no default %0d", $time,
                 inferred_count, explicit_count, no_default_count);
      if (i == 7) $finish;
    end
endmodule
