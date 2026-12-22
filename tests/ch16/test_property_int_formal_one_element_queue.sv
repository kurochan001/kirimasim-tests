/*
:name: test_property_int_formal_one_element_queue
:description: An int formal in a property reads a queue with one int at each edge (IEEE 1800-2023 Section 16.12.18)
:tags: ch16
:type: simulation
:lrm: 1800-2023 16.12.18 16.8.1 6.22.4 6.24.3 16.6
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_property_int_formal_one_element_queue.expected
*/
// IEEE 1800-2023 §16.8.1, §16.12.18 requires cast compatibility (§6.22.4).
// A queue of int is a bit-stream type (§6.24.3). Its single element
// supplies exactly 32 bits at each sample. Vary the contents between
// samples to distinguish an actual read from a constant or a stale value.
// Icarus Verilog 13.0 does not support the assertion declaration.
// With Verilator 5.054 the queue is rejected at the call site.

module test_property_int_formal_one_element_queue;
  bit clk;
  int q[$];
  int hits, misses;

  property accepts(int x);
    x == 37;
  endproperty

  assert property (@(posedge clk) accepts(q)) hits++; else misses++;

  initial begin
    q.push_back(37);
    #1 clk = 1;
    #1 clk = 0;
    $display("first %0d %0d", hits, misses);
    q[0] = -2;
    #1 clk = 1;
    #1 $display("second %0d %0d", hits, misses);
  end
endmodule
