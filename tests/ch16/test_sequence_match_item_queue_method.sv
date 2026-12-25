/*
:name: test_sequence_match_item_queue_method
:description: A void method of a queue can be a match item of a sequence, and it gets the sampled value of its argument at each match (IEEE 1800-2023 Section 16.11)
:tags: ch16
:type: simulation
:lrm: 1800-2023 16.11 16.5.1 7.10.2.7
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_sequence_match_item_queue_method.expected
*/
// IEEE 1800-2023 §16.11: tasks, void functions and void methods, built-in ones
// included, can be attached to a sequence and are called at each match, and an
// argument passed by value has its sampled value (§16.5.1). push_back is a
// void method of a queue (§7.10.2.7). The sampled values of v at the four
// rising edges are 1, 2, 3 and 4, and those of valid[0] are 1, 1, 0 and 1, so
// taken gets 1, 2 and 4. The two-cycle sequence ends once, at the second edge.
// A tool that reads v when it makes the call stores one more, because v
// changes at the edge.
//
// Icarus Verilog 13.0 does not support sequences, and Verilator 5.054 does not
// support a match item that writes a variable, so the expected output follows
// the cited clauses.

`timescale 1ns/1ns

module test_sequence_match_item_queue_method;
  logic clk = 0;
  logic [3:0] valid = 4'b1011;
  int v = 1;
  int taken[$], ends[$];

  always @(posedge clk) begin
    v = v + 1;
    valid = valid >> 1;
  end

  c_one: cover property (@(posedge clk) (valid[0], taken.push_back(v)));
  c_two: cover property (@(posedge clk)
                         valid[0] ##1 (valid[0], ends.push_back(v)));

  initial begin
    repeat (8) #5 clk = ~clk;   // rising edges at 5, 15, 25 and 35
    #1;
    foreach (taken[i]) $display("taken %0d", taken[i]);
    foreach (ends[i]) $display("end %0d", ends[i]);
  end
endmodule
