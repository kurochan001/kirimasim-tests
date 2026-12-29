/*
:name: test_svdpi_h_sv_mask
:description: svdpi.h defines SV_MASK(N) as the complement of -1 shifted left by N, an int whose N low bits are 1, and SV_GET_UNSIGNED_BITS masks with it (IEEE 1800-2023 Section 35.3.2, H.10.1.2, I.3)
:tags: ch35
:type: simulation
:lrm: 1800-2023 35.3.2 H.10.1.2 I.3
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:dpi_c: @test_svdpi_h_sv_mask.c
:expected_stdout: @test_svdpi_h_sv_mask.expected
*/
// IEEE 1800-2023 §35.3.2: the C layer of DPI uses svdpi.h (H.10.1). H.10.1.2
// and I.3 define SV_MASK(N) as the bitwise complement of -1 shifted left by
// N, so with an int -1 the mask is an int whose N low bits are 1, and
// SV_GET_UNSIGNED_BITS(VALUE, N) keeps the N low bits of VALUE with it.
//
// Compare preprocessing tokens for both macros and inspect the type with
// C11 _Generic or C++ decltype. Evaluating the specified left shift of a
// negative int would have undefined behavior in C11 (6.5.7).
// The svdpi.h of Verilator 5.052 writes it with 0xffffffffU (see
// docs/simulator-differences.md), so :oracle: lists no simulator.

module test_svdpi_h_sv_mask;
  import "DPI-C" function void dpi_check_sv_mask();

  initial dpi_check_sv_mask();
endmodule
