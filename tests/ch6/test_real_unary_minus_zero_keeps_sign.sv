/*
:name: test_real_unary_minus_zero_keeps_sign
:description: unary minus on a real zero gives the negative zero of a C double in a variable initializer, in a real parameter and in a procedural expression, as multiplying zero by minus one does, while the sum of a negative and a positive zero is the positive zero and the two zeros compare equal (IEEE 1800-2023 Sections 6.12, 11.4.3 and 20.5)
:tags: ch6
:type: simulation
:lrm: 1800-2023 6.12 11.4.3 20.5
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_real_unary_minus_zero_keeps_sign.expected
*/
// IEEE 1800-2023 §6.12: a real has the representation of a C double, so the
// sign of a zero is part of its value. §11.4.3: unary minus negates its
// operand, so -0.0 and -zero are the negative zero, whose bits $realtobits
// gives as 8000000000000000 (§20.5); so is the product of a zero and a
// negative number. A constant expression has the same value as the same
// expression evaluated at run time: the initializer of init_neg and the real
// parameter NEG_PARAM are the negative zero too. The sum of the negative and
// the positive zero is the positive zero, and the two zeros compare equal,
// both as for a C double. Icarus Verilog 13.0 gives the positive zero for
// -zero and for the initializer (see docs/simulator-differences.md).

module test_real_unary_minus_zero_keeps_sign;
  localparam real NEG_PARAM = -0.0;
  real zero = 0.0;
  real init_neg = -0.0;
  real run_neg, product, sum;

  initial begin
    run_neg = -zero;
    product = zero * -1.0;
    sum = init_neg + zero;
    $display("init=%h param=%h run=%h", $realtobits(init_neg), $realtobits(NEG_PARAM),
             $realtobits(run_neg));
    $display("product=%h sum=%h equal=%0d", $realtobits(product), $realtobits(sum),
             init_neg == zero);
  end
endmodule
