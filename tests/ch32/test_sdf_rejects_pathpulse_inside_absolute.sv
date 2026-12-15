/*
:name: test_sdf_rejects_pathpulse_inside_absolute
:description: An SDF parser diagnoses a PATHPULSE entry nested inside ABSOLUTE (IEEE 1497-2001 Annex A.1.3)
:tags: ch32
:type: simulation
:lrm: 1800-2023 32.4.1 32.5
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: nonzero
:expected_stderr_regex: nested_pathpulse\.sdf:[0-9]+:(?:[0-9]+:)?[^\n]*(?i:expected a delay definition|(?:invalid|unexpected|illegal)[^\n]*PATHPULSE)
:expected_stdout: @test_sdf_rejects_pathpulse_inside_absolute.expected
*/
// IEEE 1497-2001 Annex A.1.3 places PATHPULSE directly inside DELAY.
// test_sdf_pathpulse_constructs exercises the supported grammar with pulses.
`timescale 1ns/1ns
module sdf_nested_pathpulse_cell(input a, output y);
  buf (y, a);
  specify
    (a => y) = 10;
  endspecify
endmodule

module test_sdf_rejects_pathpulse_inside_absolute;
  reg a = 0;
  wire y;
  integer f;
  sdf_nested_pathpulse_cell u(a, y);

  initial begin
    f = $fopen("nested_pathpulse.sdf", "w");
    $fdisplay(f, "(DELAYFILE (SDFVERSION \"3.0\") (TIMESCALE 1ns)");
    $fdisplay(f, "  (CELL (CELLTYPE \"sdf_nested_pathpulse_cell\") (INSTANCE u)");
    $fdisplay(f, "    (DELAY (ABSOLUTE (PATHPULSE a y (2) (3))))))");
    $fclose(f);
    $sdf_annotate("nested_pathpulse.sdf");
    $display("annotation returned");
  end
endmodule
