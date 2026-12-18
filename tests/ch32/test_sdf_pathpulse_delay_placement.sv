/*
:name: test_sdf_pathpulse_delay_placement
:description: PATHPULSE directly inside DELAY rejects, corrupts and passes pulses at the two limits
:tags: ch32
:type: simulation
:lrm: 1800-2023 32.4.1 32.7 30.7
:oracle: spec
:spec_check: ai
:fourstate: yes
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_sdf_pathpulse_delay_placement.expected
*/
// IEEE 1497-2001 Annex A.1.3 places PATHPULSE directly inside DELAY.
// For delay 10 and limits 2 and 3, widths 1, 2 and 3 respectively
// disappear, drive X and pass. Only the separate diagnostic probe selects
// the nested spelling shown in the IEEE 1800-2023 32.5 example.
`timescale 1ns/1ns
module sdf_nested_pathpulse_cell(input a, output y);
  buf (y, a);
  specify
    (a => y) = 10;
  endspecify
endmodule

module test_sdf_pathpulse_delay_placement;
  reg a = 0;
  wire y;
  integer f;
  sdf_nested_pathpulse_cell u(a, y);

  always @(y) if ($time >= 20) $display("t=%0d y=%b", $time, y);

  initial begin
    f = $fopen("nested_pathpulse.sdf", "w");
    $fdisplay(f, "(DELAYFILE (SDFVERSION \"3.0\") (TIMESCALE 1ns)");
    $fdisplay(f, "  (CELL (CELLTYPE \"sdf_nested_pathpulse_cell\") (INSTANCE u)");
    if ($test$plusargs("nested_pathpulse"))
      $fdisplay(f, "    (DELAY (ABSOLUTE (PATHPULSE a y (2) (3))))))");
    else
      $fdisplay(f, "    (DELAY (PATHPULSE a y (2) (3)))))");
    $fclose(f);
    $sdf_annotate("nested_pathpulse.sdf");
    $display("annotation returned");
    #20 a = 1;
    #1  a = 0;
    #19 a = 1;
    #2  a = 0;
    #18 a = 1;
    #3  a = 0;
    #20 $finish(0);
  end
endmodule
