/*
:name: test_vpi_scalar_continuous_load
:description: The sole load of a variable bit identifies its scalar continuous assignment and only a bit handle has an offset
:tags: ch37
:type: simulation
:lrm: 1800-2023 37.21 37.47 38.2 38.19
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:vpi_c: @test_vpi_scalar_continuous_load.c
:expected_stdout: scalar load count=1 assignment=1
*/
// 37.21 includes assignments and their bits in the load group. For a
// scalar, check the assignment identity under either reading of 37.47.
// The neighboring assignment must not be the load. A bit must have a
// valid offset of zero. See docs/vpi-continuous-load-interpretation.en.md.
module test_vpi_scalar_continuous_load;
  logic [3:0] v = 4'b0100;
  wire peer, ov;
  assign peer = v[1];
  assign ov = v[2];
  initial #1 $vt_scalar_load;
endmodule
