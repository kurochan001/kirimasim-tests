/*
:name: test_dpi_open_output_fixed_controls
:description: An open DPI output accepts a fixed array alongside dynamic and queue inputs (IEEE 1800-2023 Section 7.7)
:tags: ch7
:type: simulation
:lrm: 1800-2023 7.7 35.5.6.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:dpi_c: @dpi_open_output_controls.c
:expected_stdout: @test_dpi_open_output_fixed_controls.expected
*/
// IEEE 1800-2023 §7.7, §35.5.6.1. Use the same imports as the negative
// tests. Observe each input length and first element, then check all four
// slots copied back to the fixed array passed to the open output.
// Icarus Verilog 13.0 does not support DPI.

module test_dpi_open_output_fixed_controls;
  import "DPI-C" function int show(input int a []);
  import "DPI-C" function void fill(output int a []);
  int d [] = '{1, 2, 3};
  int q [$] = '{7, 8};
  int f [4];
  int first, second;
  initial begin
    first = show(d);
    second = show(q);
    fill(f);
    $display("inputs %0d %0d", first, second);
    $display("fixed %0d %0d %0d %0d", f[0], f[1], f[2], f[3]);
  end
endmodule
