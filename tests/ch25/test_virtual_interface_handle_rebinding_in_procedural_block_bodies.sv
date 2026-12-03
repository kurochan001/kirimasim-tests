/*
:name: test_virtual_interface_handle_rebinding_in_procedural_block_bodies
:description: An always_ff body reads the rebound virtual interface on the next physical clock edge
:tags: ch25
:type: simulation
:lrm: 1800-2023 25.9 9.2.2.4 11.5.3
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_virtual_interface_handle_rebinding_in_procedural_block_bodies.expected
*/
interface procedural_source;
  logic [3:0] data;
endinterface

module test_virtual_interface_handle_rebinding_in_procedural_block_bodies;
  procedural_source unused(), first(), second();
  virtual procedural_source selected = unused;
  bit sample_clock;
  logic [3:0] sampled = 0;

  // The explicit event control depends only on the physical clock.
  always_ff @(posedge sample_clock) sampled <= selected.data;

  initial begin
    first.data = 1;
    second.data = 7;
    #2 selected = first;
    #1 $display("before first edge=%0d", sampled);
    sample_clock = 1;
    #1 $display("first edge=%0d", sampled);
    sample_clock = 0;
    #1 selected = second;
    #1 $display("after rebind=%0d", sampled);
    sample_clock = 1;
    #1 $display("second edge=%0d", sampled);
  end
endmodule
