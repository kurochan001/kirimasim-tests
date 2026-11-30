/*
:name: test_wave_values_four_state_and_real
:description: the values that a viewer reads with wellen from the VCD and the FST dump are the values of the design at each time: 1-bit and vector values with 0, 1, x and z, a real, and at the time of $dumpvars the values at the end of that time step rather than those before later assignments of the same time step (IEEE 1800-2023 Sections 21.7.1.3, 21.7.2.1 and 21.7.2.2)
:tags: ch21
:type: simulation
:lrm: 1800-2023 21.7.1.3 21.7.2.1 21.7.2.2
:oracle: spec iverilog@13.0
:spec_check: ai
:fourstate: yes
:nondeterministic: no
:expected_stdout: @test_wave_values_four_state_and_real.expected
:wave_expected: @test_wave_values_four_state_and_real.wave.expected
*/
// IEEE 1800-2023 §21.7.1.3: dumping starts at the end of the time step in
// which $dumpvars runs, so the first values are those after every
// assignment of time 0, not the x that the variables hold before them.
// §21.7.2.1: each time lists the variables whose value changed, a 1-bit or
// vector value in 0, 1, x and z, and a real in the %.16g form; §21.7.2.2
// lets a vector be written shortened, and its left bits are then 0 before a
// leading 1 and copies of the leading x, z or 0 otherwise. tools/run_wave.py
// reads the VCD and the FST dump with wellen, the reader of the Surfer
// viewer, and the full width of every value has to come back the same from
// both: the shortened forms are the writer's choice and are not compared.
// The design prints the values it dumped last. The pinned Verilator 5.054
// writes every variable as wire.

`timescale 1ns/1ns

module test_wave_values_four_state_and_real;
  logic one;
  logic [7:0] bus;
  logic [3:0] mixed;
  real r;

  initial begin
    $dumpfile("wave.vcd");
    $dumpvars;
    one = 1'b0;
    bus = 8'b0000_zzzz;
    mixed = 4'b1x0z;
    r = -0.25;
    #10 one = 1'b1;
    bus = 8'b1010_0101;
    r = 0.001;
    #10 mixed = 4'bzzzz;
    bus = 8'bx;
    r = 123456.789;
    #10 one = 1'bz;
    mixed = 4'b0001;
    bus = 8'b0000_0001;
    #10 r = 0.1;
    #10 $display("one=%b bus=%b mixed=%b r=%g", one, bus, mixed, r);
    $finish;
  end
endmodule
