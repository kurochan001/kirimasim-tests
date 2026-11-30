/*
:name: test_wave_dump_limit_stops_changes
:description: after the VCD file of a dump reaches the size given to $dumplimit, no later change is dumped, so a viewer reading the file with wellen sees the changes before the limit and none after it (IEEE 1800-2023 Section 21.7.1.5)
:tags: ch21
:type: simulation
:lrm: 1800-2023 21.7.1.5
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_wave_dump_limit_stops_changes.expected
:wave_expected: @test_wave_dump_limit_stops_changes.wave.expected
:wave_formats: vcd
*/
// IEEE 1800-2023 §21.7.1.5: when the VCD file reaches the size given to
// $dumplimit, in bytes, dumping stops and a comment says so. The size of the
// header differs between tools, so the limit of 2048 bytes is placed far from
// both of its sides: the header and the values of time 0 take a few hundred
// bytes and the change of the 1024-bit vector at 10 about 1030, which keeps
// the file below the limit before 20, whether a tool looks at the size before
// or after it writes a time; the change at 20 brings it above the limit, so
// the change of m at 30 is not dumped. tools/run_wave.py reads the file with
// wellen, the reader of the Surfer viewer, which does not show the comment.
// The limit is a size of the VCD text only: what it means for the compressed
// blocks of an FST file is left to the tool, so only VCD is checked. The
// design prints the values it holds at the end. Icarus Verilog 13.0 dumps as
// expected but also prints a warning on the standard output, which the
// expected output does not have; the pinned Verilator 5.054 ignores
// $dumplimit and dumps the change at 30.

`timescale 1ns/1ns

module test_wave_dump_limit_stops_changes;
  logic [1023:0] big = '0;
  logic m = 1'b0;

  initial begin
    $dumplimit(2048);
    $dumpfile("wave.vcd");
    $dumpvars;
    #10 big = {512{2'b10}};
    #10 big = {512{2'b01}};
    #10 m = 1'b1;
    #10 $display("big[1:0]=%b m=%b", big[1:0], m);
    $finish;
  end
endmodule
