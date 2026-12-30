/*
:name: test_scalar_drive_strength_from_supply_sources
:description: A scalar assignment selects a supply source and applies its own drive strength while the rails keep supply strength
:tags: ch10
:type: simulation
:lrm: 1800-2023 10.3.4 6.6.6 21.2.1.4
:oracle: spec iverilog@13.0
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_scalar_drive_strength_from_supply_sources.expected
*/
// Only the ordinary scalar wire is the target of the assignment.
module test_scalar_drive_strength_from_supply_sources;
  supply0 ground;
  supply1 power;
  logic select_high;
  wire sample;
  assign (weak0, pull1) sample = select_high ? power : ground;
  initial begin
    select_high = 0;
    #1 $display("ground=%v sample=%v", ground, sample);
    select_high = 1;
    #1 $display("power=%v sample=%v", power, sample);
  end
endmodule
