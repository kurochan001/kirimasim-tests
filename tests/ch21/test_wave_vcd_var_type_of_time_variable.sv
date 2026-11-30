/*
:name: test_wave_vcd_var_type_of_time_variable
:description: a time variable is dumped with the var type time and size 64, next to an integer (integer, 32) and a real, with its value at each time, as a viewer reading the VCD and the FST dump with wellen sees it (IEEE 1800-2023 Sections 21.7.2.1, 21.7.2.3 and 6.11)
:tags: ch21
:type: simulation
:lrm: 1800-2023 21.7.2.1 21.7.2.3 6.11
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_wave_vcd_var_type_of_time_variable.expected
:wave_expected: @test_wave_vcd_var_type_of_time_variable.wave.expected
*/
// IEEE 1800-2023 §21.7.2.1 has the var types integer, real, realtime and
// time for the variable types of IEEE 1364 with those names; §21.7.5 maps only
// the types that SystemVerilog adds. A time variable is a 64-bit unsigned
// integer (§6.11), so its $var is time with size 64, as an integer's is
// integer with size 32 and a real's is real. A realtime variable is not
// dumped here: §6.12 makes realtime and real interchangeable, and tools write
// either var type for it. The variables take the simulation time at 0, 7 and
// 15. tools/run_wave.py reads the VCD and the FST dump with wellen, the reader
// of the Surfer viewer; both have to give the var types and values of the
// .wave.expected file. The design prints the values at the end. Icarus
// Verilog 13.0 writes the time variable as reg 64, and the pinned Verilator
// 5.054 writes the integer as wire (see docs/simulator-differences.md).

`timescale 1ns/1ns

module test_wave_vcd_var_type_of_time_variable;
  time stamp = 0;
  integer count = 0;
  real ratio = 0.0;

  initial begin
    $dumpfile("wave.vcd");
    $dumpvars;
    #7 stamp = $time;
    count = 1;
    ratio = 0.5;
    #8 stamp = $time;
    count = -2;
    #5 $display("stamp=%0t count=%0d ratio=%0.2f", stamp, count, ratio);
    $finish;
  end
endmodule
