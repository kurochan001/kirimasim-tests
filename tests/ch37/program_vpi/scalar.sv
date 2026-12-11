/*
:name: program_vpi_scalar_actual_identity
:description: Program scalar interface port ref-object and actual identity, sharing and distinctness
:tags: ch37
:type: simulation
:lrm: 1800-2023 37.13 37.14 37.15 37.10 38.3
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:top_module: program_vpi_scalar_top
:vpi_c: @probe.c
:expected_stdout: @scalar.expected
:expected_exit: 0
*/
`timescale 1ns/1ns
interface scalar_identity_link;
  logic bit_value;
endinterface

program scalar_identity_program(
    scalar_identity_link port_link,
    scalar_identity_link shared_link,
    scalar_identity_link other_link);
  initial begin
    #1;
    $display("HDL %b %b %b", port_link.bit_value, shared_link.bit_value, other_link.bit_value);
    $vt_program_actual_identity(0);
  end
endprogram

module program_vpi_scalar_top;
  scalar_identity_link physical();
  scalar_identity_link decoy();
  scalar_identity_program subject(physical, physical, decoy);
  initial begin
    physical.bit_value = 1'b1;
    decoy.bit_value = 1'b0;
  end
endmodule
