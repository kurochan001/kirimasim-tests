/*
:name: program_vpi_array_actual_identity
:description: Program array interface port ref-object and actual identity, sharing and distinctness
:tags: ch37
:type: simulation
:lrm: 1800-2023 37.13 37.14 37.15 37.10 38.3
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:top_module: program_vpi_array_top
:vpi_c: @probe.c
:expected_stdout: @array.expected
:expected_exit: 0
*/
`timescale 1ns/1ns
interface array_identity_link;
  logic bit_value;
endinterface

program array_identity_program(
    array_identity_link port_link[2],
    array_identity_link shared_link[2],
    array_identity_link other_link[2]);
  initial begin
    #1;
    $display("HDL %b%b %b%b %b%b", port_link[0].bit_value, port_link[1].bit_value, shared_link[0].bit_value, shared_link[1].bit_value, other_link[0].bit_value, other_link[1].bit_value);
    $vt_program_actual_identity(1);
  end
endprogram

module program_vpi_array_top;
  array_identity_link physical[2]();
  array_identity_link decoy[2]();
  array_identity_program subject(physical, physical, decoy);
  initial begin
    physical[0].bit_value = 1'b0;
    physical[1].bit_value = 1'b1;
    decoy[0].bit_value = 1'b1;
    decoy[1].bit_value = 1'b0;
  end
endmodule
