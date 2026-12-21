/*
:name: test_svdpi_h_mask_expansion_only
:description: The replacement tokens of SV_MASK are checked without evaluating a shift (IEEE 1800-2023 Section 35.3.2)
:tags: ch35
:type: simulation
:lrm: 1800-2023 35.3.2 H.10.1.2 I.3
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:dpi_c: @test_svdpi_h_mask_expansion_only.c
:expected_stdout: @test_svdpi_h_mask_expansion_only.expected
*/
// IEEE 1800-2023 §35.3.2, H.10.1.2 and I.3 supply a specific macro in svdpi.h.
// Stringify the expansion on the C side and compare its punctuators, literal
// and argument. Whitespace may differ. No mask expression is evaluated.
// Icarus Verilog 13.0 lacks DPI support. The macro in Verilator 5.054 uses an
// unsigned hexadecimal constant and therefore has different tokens.

module test_svdpi_h_mask_expansion_only;
  import "DPI-C" function int mask_text();
  initial $display("tokens %0d", mask_text());
endmodule
