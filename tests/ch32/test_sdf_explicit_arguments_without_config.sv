/*
:name: test_sdf_explicit_arguments_without_config
:description: With config_file omitted, $sdf_annotate applies default and explicit mtm_spec choices, scale factors and scale type, including a call with a log file (IEEE 1800-2023 Section 32.9)
:tags: ch32
:type: simulation
:lrm: 1800-2023 32.9 32.6
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_sdf_explicit_arguments_without_config.expected
*/
// IEEE 1800-2023 §32.9: the config file may be omitted when specifying an
// instance, a log, min/typ/max selection, scale factors, and a scale type.
// Compare the annotated path against the triple (2:3:5) and its scaled
// values. The default TOOL_CONTROL may choose any member of the triple.
`timescale 1ns/1ns
module sdf_explicit_args_cell(output y, input a);
  buf (y, a);
  specify
    (a => y) = 1;
  endspecify
endmodule

module sdf_explicit_args_wrap(output y, input a);
  sdf_explicit_args_cell c(y, a);
endmodule

module test_sdf_explicit_arguments_without_config;
  reg a;
  wire [4:0] y;
  time t[5];
  integer f;
  sdf_explicit_args_wrap w0(y[0], a);
  sdf_explicit_args_wrap w1(y[1], a);
  sdf_explicit_args_wrap w2(y[2], a);
  sdf_explicit_args_wrap w3(y[3], a);
  sdf_explicit_args_wrap w4(y[4], a);
  for (genvar i = 0; i < 5; i++) begin : g
    always @(posedge y[i]) t[i] = $time;
  end
  initial begin
    a = 0;
    f = $fopen("explicit_arguments.sdf", "w");
    $fdisplay(f, "(DELAYFILE (SDFVERSION \"3.0\") (TIMESCALE 1ns)");
    $fdisplay(f, "  (CELL (CELLTYPE \"sdf_explicit_args_cell\") (INSTANCE c)");
    $fdisplay(f, "    (DELAY (ABSOLUTE");
    $fdisplay(f, "      (IOPATH a y (2:3:5))))))");
    $fclose(f);
    $sdf_annotate("explicit_arguments.sdf", w0);
    $sdf_annotate("explicit_arguments.sdf", w1, , , "MINIMUM");
    $sdf_annotate("explicit_arguments.sdf", w2, , , "TYPICAL", "2.0:3.0:4.0");
    $sdf_annotate("explicit_arguments.sdf", w3, , , "MAXIMUM", "2.0:3.0:4.0", "FROM_MINIMUM");
    $sdf_annotate("explicit_arguments.sdf", w4, , "explicit_arguments.log", "MAXIMUM");
    #100 a = 1;
    #50;
    $display("default mtm_spec: member of the triple %0d", (t[0] - 100) inside {2, 3, 5});
    $display("MINIMUM: %0d", t[1] - 100);
    $display("TYPICAL, factors: %0d", t[2] - 100);
    $display("MAXIMUM, FROM_MINIMUM: %0d", t[3] - 100);
    $display("MAXIMUM, log file: %0d", t[4] - 100);
    $finish;
  end
endmodule
