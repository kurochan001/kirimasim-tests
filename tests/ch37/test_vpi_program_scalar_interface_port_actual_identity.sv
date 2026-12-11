/*
:name: test_vpi_program_scalar_interface_port_actual_identity
:description: Program scalar interface port actual identity and ownership
:tags: ch37
:type: simulation
:lrm: 1800-2023 37.13 37.14 37.15 37.10 38.3 24.3
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:top_module: test_vpi_program_scalar_interface_port_actual_identity
:vpi_c: @test_vpi_program_port_actual_identity.c
:expected_stdout: @test_vpi_program_scalar_interface_port_actual_identity.expected
*/
`timescale 1ns/1ns
// The formal port/IODecl paths must resolve to the actual, not an invented
// program-owned concrete instance. A shared connection and a distinct
// decoy test both positive and negative object identity. Do not query the
// disputed program -> concrete interface iterator in this fixture.
interface scalar_identity_link;
  logic bit_value;
endinterface

program scalar_identity_program(scalar_identity_link port_link,
                   scalar_identity_link alias_link,
                   scalar_identity_link decoy_link);
  initial begin
    #1;
    $display("scalar data=%b alias=%b decoy=%b",
             port_link.bit_value, alias_link.bit_value, decoy_link.bit_value);
    $vt_program_port_actual(0);
  end
endprogram

module test_vpi_program_scalar_interface_port_actual_identity;
  scalar_identity_link physical();
  scalar_identity_link decoy();
  scalar_identity_program subject(physical, physical, decoy);
  initial begin
    physical.bit_value = 1'b1;
    decoy.bit_value = 1'b0;
  end
endmodule
