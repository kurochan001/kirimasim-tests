/*
:name: test_svdpi_h_mask_numeric_boundaries
:description: DPI masks and signed extraction give the expected words at boundary widths (IEEE 1800-2023 Section 35.3.2)
:tags: ch35
:type: simulation
:lrm: 1800-2023 35.3.2 H.10.1.2 I.3
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:dpi_c: @test_svdpi_h_mask_numeric_boundaries.c
:expected_stdout: @test_svdpi_h_mask_numeric_boundaries.expected
*/
// IEEE 1800-2023 §35.3.2, H.10.1.2 and I.3 specify a low-bit mask. Signed
// extraction tests bit N, retaining the lower N bits and filling the rest from
// bit N. Both extractions preserve the word at N = 32. Compare uint32_t values
// independently of expansion text. Avoid a direct shift by the word width and
// omit signed 1 << 31 in C. A separate token check covers spelling.
// Icarus Verilog 13.0 lacks DPI support.

module test_svdpi_h_mask_numeric_boundaries;
  import "DPI-C" function int mask_values();
  import "DPI-C" function int signed_values();

  initial begin
    $display("mask %0d", mask_values());
    $display("signed %0d", signed_values());
  end
endmodule
