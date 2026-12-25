/*
:name: test_sampled_operands_of_inside_equivalence_and_queries
:description: inside, <->, a replication and the array query functions in a concurrent assertion use the sampled values of variables that change at the clock edge (IEEE 1800-2023 Section 16.6)
:tags: ch16
:type: simulation
:lrm: 1800-2023 16.6 16.5.1 11.4.13 20.7
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_sampled_operands_of_inside_equivalence_and_queries.expected
*/
// IEEE 1800-2023 §16.6, §16.5.1: the expressions of a concurrent assertion are
// evaluated with the sampled values of their variables, whatever operator or
// system function reads them. At the four rising edges the sampled value of n
// is 0, 1, 2 and 3 and the sampled queue has as many elements, so no assertion
// fails. n and the queue change in the Active region of the same time step. A
// tool that reads their new values in one of the operators sees 4 at the last
// edge and reports a failure.
//
// Icarus Verilog 13.0 does not support concurrent assertions.

`timescale 1ns/1ns

module test_sampled_operands_of_inside_equivalence_and_queries;
  logic clk = 0;
  int n = 0;
  int list[$];
  int ticks = 0, bad[4];

  always @(posedge clk) begin
    n = n + 1;
    list.push_back(n);
  end

  a_ticks: cover property (@(posedge clk) 1) ticks++;
  a_inside: assert property (@(posedge clk) n inside {[0:3]}) else bad[0]++;
  a_equiv: assert property (@(posedge clk) (n < 4) <-> 1'b1) else bad[1]++;
  a_repl: assert property (@(posedge clk) {2{n[3:0]}} != 8'h44) else bad[2]++;
  a_size: assert property (@(posedge clk) $size(list) == n && $size(list) < 4)
    else bad[3]++;

  initial begin
    repeat (8) #5 clk = ~clk;   // four rising edges
    #1 $display("%0d ticks, failures %0d %0d %0d %0d", ticks, bad[0], bad[1],
                bad[2], bad[3]);
    $display("now n %0d, size %0d", n, list.size());
  end
endmodule
