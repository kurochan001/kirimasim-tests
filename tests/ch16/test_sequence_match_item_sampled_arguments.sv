/*
:name: test_sequence_match_item_sampled_arguments
:description: A task, a void function and $display attached to a sequence get the sampled values of their arguments, although the variable changes at the clock edge (IEEE 1800-2023 Section 16.11)
:tags: ch16
:type: simulation
:lrm: 1800-2023 16.11 16.5.1 16.6
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_sequence_match_item_sampled_arguments.expected
*/
// IEEE 1800-2023 §16.11: the arguments that a call attached to a sequence
// passes by value are evaluated with sampled values, like the other
// expressions of the sequence (§16.5.1, §16.6). v grows by 10 at each rising
// edge, before the Observed region evaluates the sequences and before the
// Reactive region runs the calls. So the calls get 1 and 11, the values before
// the edges at 5 and 15, not 11 and 21. At 25 the sampled value is 21, and
// nothing matches.
//
// Icarus Verilog 13.0 does not support sequences. Verilator 5.054 gives the
// expected values but also displays v 21 at 25, where the condition of the
// sequence is false.

`timescale 1ns/1ns

module test_sequence_match_item_sampled_arguments;
  logic clk = 0;
  int v = 1;
  int by_task, by_function, by_expression;

  task automatic store(int x);
    by_task = x;
  endtask

  function automatic void note(int x, int y);
    by_function = x;
    by_expression = y;
  endfunction

  always @(posedge clk) v = v + 10;

  c_task: cover property (@(posedge clk) (v < 20, store(v)));
  c_function: cover property (@(posedge clk) (v < 20, note(v, v * 2)));
  c_display: cover property (@(posedge clk) (v < 20, $display("v %0d", v)));

  initial begin
    repeat (3) begin
      #5 clk = 1;
      #5 clk = 0;
      $display("%0d: task %0d, function %0d %0d, now %0d", $time, by_task,
               by_function, by_expression, v);
    end
  end
endmodule
