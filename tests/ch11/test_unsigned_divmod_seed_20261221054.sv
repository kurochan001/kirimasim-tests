/*
:name: test_unsigned_divmod_seed_20261221054
:description: Unsigned 128-bit division by a 128-bit operand gives the quotient and remainder (IEEE 1800-2023 Section 11.4.3)
:tags: ch11
:type: simulation
:lrm: 1800-2023 11.4.3 11.6.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_unsigned_divmod_seed_20261221054.expected
*/
// Reduced from kirimasim random_programs.py seed 20261221054. Both inputs are
// unsigned. IEEE 1800-2023 §11.4.3 discards the fractional part and gives the
// remainder with %. Check the full 128-bit results (§11.6.1). Python divmod
// independently gives q and r with q * denom + r equal to numer and 0 <= r <
// denom.
// Icarus Verilog 13.0 gives a quotient ending in 0787878787878787 instead of
// 0751d59f503c7766. The remainder agrees.

module test_unsigned_divmod_seed_20261221054;
  bit [127:0] numer;
  bit [127:0] denom;

  initial begin
    numer = 128'hffffffffffffffffdce379734fcc1310;
    denom = 128'h22f96a062383b90310;
    $display("q=%h", numer / denom);
    $display("r=%h", numer % denom);
  end
endmodule
