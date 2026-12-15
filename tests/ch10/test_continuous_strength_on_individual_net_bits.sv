/*
:name: test_continuous_strength_on_individual_net_bits
:description: Separate continuous assignments drive two bit selects with opposite asymmetric strengths
:tags: ch10
:type: simulation
:lrm: 1800-2023 10.3.4 6.3.2 21.2.1.4
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_continuous_strength_on_individual_net_bits.expected
*/
// Each assignment drives a single bit. Reversing the input exercises
// both the zero strength and the one strength of each driver.
module test_continuous_strength_on_individual_net_bits;
  logic source;
  wire [1:0] bus;
  assign (weak0, pull1) bus[0] = source;
  assign (strong0, weak1) bus[1] = source;
  initial begin
    source = 0;
    #1 $display("low bits=%b strengths=%v %v", bus, bus[1], bus[0]);
    source = 1;
    #1 $display("high bits=%b strengths=%v %v", bus, bus[1], bus[0]);
  end
endmodule
