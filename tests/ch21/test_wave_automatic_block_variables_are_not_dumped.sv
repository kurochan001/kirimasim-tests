/*
:name: test_wave_automatic_block_variables_are_not_dumped
:description: variables declared automatic in the blocks of static initial procedures, an int and a class handle in an unnamed block and an int in a named block, are not dumped, while a module variable and a static variable of the named block are, as a viewer reading the VCD and the FST dump with wellen sees (IEEE 1800-2023 Sections 21.7.5 and 6.21)
:tags: ch21
:type: simulation
:lrm: 1800-2023 21.7.5 6.21
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_wave_automatic_block_variables_are_not_dumped.expected
:wave_expected: @test_wave_automatic_block_variables_are_not_dumped.wave.expected
*/
// IEEE 1800-2023 §21.7.5: automatic variables are not dumped. §6.21: a
// variable declared with the keyword automatic in a block of a static
// procedure has the lifetime of that block, while a variable declared
// static there keeps its static lifetime. Here the unnamed block of the
// first initial procedure has the automatic int a and the automatic class
// handle h, and the named block of the second has the automatic int b and
// the static int s. The dump has the module variable keep and named.s only,
// with their changes at 10; the changes of a and b are not dumped. The
// existing VCD test of §21.7.5 checks the automatic variable of an automatic
// task. tools/run_wave.py reads the VCD and the FST dump with wellen, the
// reader of the Surfer viewer. The design prints the values at 10. Icarus
// Verilog 13.0 does not support automatic declarations in static blocks.

`timescale 1ns/1ns

class wave_auto_box;
  int x;
endclass

module test_wave_automatic_block_variables_are_not_dumped;
  logic keep = 1'b0;

  initial begin
    automatic int a = 5;
    automatic wave_auto_box h = new;
    $dumpfile("wave.vcd");
    $dumpvars;
    #10 a = 6;
    keep = 1'b1;
    h.x = a;
  end

  initial begin : named
    automatic int b = 7;
    static int s = 8;
    #10 b = 9;
    s = 10;
    #1 $display("keep=%b b=%0d s=%0d", keep, b, s);
    $finish;
  end
endmodule
