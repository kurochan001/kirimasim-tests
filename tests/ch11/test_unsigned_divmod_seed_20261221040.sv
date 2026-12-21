/*
:name: test_unsigned_divmod_seed_20261221040
:description: Unsigned 192-bit division by a 65-bit operand gives the quotient and remainder (IEEE 1800-2023 Section 11.4.3)
:tags: ch11
:type: simulation
:lrm: 1800-2023 11.4.3 11.6.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_unsigned_divmod_seed_20261221040.expected
*/
// Reduced from kirimasim random_programs.py seed 20261221040. Both inputs are
// unsigned. IEEE 1800-2023 §11.4.3 discards the fractional part and gives the
// remainder with %. Check the full 192-bit results (§11.6.1). Python divmod
// independently gives q and r with q * denom + r equal to numer and 0 <= r <
// denom.
// Icarus Verilog 13.0 times out at 60 seconds in vvp.

module test_unsigned_divmod_seed_20261221040;
  bit [191:0] numer;
  bit [64:0] denom;

  initial begin
    numer = 192'h54fa8f3f8c836b7f54fa8f3f8c836b7f54fa8f3f8c836b7f;
    denom = 65'h19095d0663d90587d;
    $display("q=%h", numer / denom);
    $display("r=%h", numer % denom);
  end
endmodule
