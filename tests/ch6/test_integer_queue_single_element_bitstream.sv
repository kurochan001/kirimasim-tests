/*
:name: test_integer_queue_single_element_bitstream
:description: Casting an int queue with one element to an int preserves the sign and value (IEEE 1800-2023 Section 6.24.3)
:tags: ch6
:type: simulation
:lrm: 1800-2023 6.24.3 6.22.4
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_integer_queue_single_element_bitstream.expected
*/
// IEEE 1800-2023 §6.24.3 includes every element of the source queue.
// A single int gives exactly the 32 bits of the destination. Use the
// same values as in the sequence and property checks, without sampling.
// Icarus 13.0 lacks bit-stream conversion from a queue in vvp.
// With Verilator 5.054 this static cast is unsupported.

module test_integer_queue_single_element_bitstream;
  int q[$];
  initial begin
    q.push_back(37);
    $display("first %0d %0d", int'(q), q.size());
    q[0] = -2;
    $display("second %0d %0d", int'(q), q.size());
  end
endmodule
