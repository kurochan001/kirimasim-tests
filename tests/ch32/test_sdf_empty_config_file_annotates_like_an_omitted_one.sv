/*
:name: test_sdf_empty_config_file_annotates_like_an_omitted_one
:description: For a simulator that accepts an empty annotation configuration file, naming a configuration file that holds no directive annotates the same delays as leaving the argument out, for the default and each explicit mtm_spec, with and without scale arguments (IEEE 1800-2023 Section 32.9)
:tags: ch32
:type: simulation
:lrm: 1800-2023 32.9 32.6
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_sdf_empty_config_file_annotates_like_an_omitted_one.expected
*/
// IEEE 1800-2023 §32.9: config_file is an optional character string argument
// that names a configuration file, whose information can give detailed
// control over the annotation. The standard does not define the grammar of
// that file. This probe requires a simulator that accepts an empty file.
// There are no directives, so annotation follows the SDF file and
// the explicit arguments as when config_file is left out. The test pairs
// each call that leaves config_file out with the same call naming an empty
// file, each annotating its own wrapper (32.6). The SDF file gives the path
// a => y the triple (2:3:5). The default mtm_spec, TOOL_CONTROL, lets the
// simulator choose the member, so for that pair the test prints only whether
// the two delays are equal and come from the triple. MINIMUM gives 2;
// TYPICAL with the factors 2.0:3.0:4.0 gives 3*3; MAXIMUM with those factors
// and FROM_MINIMUM gives 2*4; MAXIMUM with a log file gives 5.
// The final pair repeats the scale_type test's w13 with and without the
// configuration file. All seven arguments on w11 give 5*4 = 20. a rises at
// 100, and the test prints how long each output took to follow. The
// override of directives that a configuration file holds is not tested
// here, because the standard leaves the file's grammar to the tool.
// test_sdf_explicit_arguments_without_config tests the same explicit
// arguments with config_file omitted. Icarus
// Verilog 13.0 uses only the first two arguments of $sdf_annotate, and
// $sdf_annotate has no effect in Verilator.
`timescale 1ns/1ns
module sdf_cfg_cell(output y, input a);
  buf (y, a);
  specify
    (a => y) = 1;
  endspecify
endmodule

module sdf_cfg_wrap(output y, input a);
  sdf_cfg_cell c(y, a);
endmodule

module test_sdf_empty_config_file_annotates_like_an_omitted_one;
  reg a;
  wire [11:0] y;
  time t[12];
  integer f;
  sdf_cfg_wrap w0(y[0], a);
  sdf_cfg_wrap w1(y[1], a);
  sdf_cfg_wrap w2(y[2], a);
  sdf_cfg_wrap w3(y[3], a);
  sdf_cfg_wrap w4(y[4], a);
  sdf_cfg_wrap w5(y[5], a);
  sdf_cfg_wrap w6(y[6], a);
  sdf_cfg_wrap w7(y[7], a);
  sdf_cfg_wrap w8(y[8], a);
  sdf_cfg_wrap w9(y[9], a);
  sdf_cfg_wrap w10(y[10], a);
  sdf_cfg_wrap w11(y[11], a);
  for (genvar i = 0; i < 12; i++) begin : g
    always @(posedge y[i]) t[i] = $time;
  end
  initial begin
    a = 0;
    f = $fopen("empty_config.sdf", "w");
    $fdisplay(f, "(DELAYFILE (SDFVERSION \"3.0\") (TIMESCALE 1ns)");
    $fdisplay(f, "  (CELL (CELLTYPE \"sdf_cfg_cell\") (INSTANCE c)");
    $fdisplay(f, "    (DELAY (ABSOLUTE");
    $fdisplay(f, "      (IOPATH a y (2:3:5))))))");
    $fclose(f);
    f = $fopen("empty_config.cfg", "w");
    $fclose(f);
    $sdf_annotate("empty_config.sdf", w0);
    $sdf_annotate("empty_config.sdf", w1, "empty_config.cfg");
    $sdf_annotate("empty_config.sdf", w2, , , "MINIMUM");
    $sdf_annotate("empty_config.sdf", w3, "empty_config.cfg", , "MINIMUM");
    $sdf_annotate("empty_config.sdf", w4, , , "TYPICAL", "2.0:3.0:4.0");
    $sdf_annotate("empty_config.sdf", w5, "empty_config.cfg", , "TYPICAL", "2.0:3.0:4.0");
    $sdf_annotate("empty_config.sdf", w6, , , "MAXIMUM", "2.0:3.0:4.0", "FROM_MINIMUM");
    $sdf_annotate("empty_config.sdf", w7, "empty_config.cfg", , "MAXIMUM", "2.0:3.0:4.0",
                  "FROM_MINIMUM");
    $sdf_annotate("empty_config.sdf", w8, , "empty_config_omitted.log", "MAXIMUM");
    $sdf_annotate("empty_config.sdf", w9, "empty_config.cfg", "empty_config_named.log",
                  "MAXIMUM");
    $sdf_annotate("empty_config.sdf", w10, , "scaled_omitted.log",
                  "MAXIMUM", "2.0:3.0:4.0", "FROM_MAXIMUM");
    $sdf_annotate("empty_config.sdf", w11, "empty_config.cfg", "scaled_named.log",
                  "MAXIMUM", "2.0:3.0:4.0", "FROM_MAXIMUM");
    #100 a = 1;
    #50;
    $display("default mtm_spec: same delay %0d, a member of the triple %0d", t[0] == t[1],
             (t[0] - 100) inside {2, 3, 5});
    $display("MINIMUM: omitted %0d, empty file %0d", t[2] - 100, t[3] - 100);
    $display("TYPICAL, factors: omitted %0d, empty file %0d", t[4] - 100, t[5] - 100);
    $display("MAXIMUM, FROM_MINIMUM: omitted %0d, empty file %0d", t[6] - 100, t[7] - 100);
    $display("MAXIMUM, log file: omitted %0d, empty file %0d", t[8] - 100, t[9] - 100);
    $display("MAXIMUM, FROM_MAXIMUM, log file: omitted %0d, empty file %0d",
             t[10] - 100, t[11] - 100);
    $finish;
  end
endmodule
