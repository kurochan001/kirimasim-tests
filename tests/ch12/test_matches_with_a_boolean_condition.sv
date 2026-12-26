/*
:name: test_matches_with_a_boolean_condition
:description: A Boolean condition is combined with a pattern match by &&& when both have to hold, and by an else-if arm when one of them is enough (IEEE 1800-2023 Section 12.6.2)
:tags: ch12
:type: simulation
:lrm: 1800-2023 12.6.2 12.4 A.6.6
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_matches_with_a_boolean_condition.expected
*/
// IEEE 1800-2023 §12.6.2 and A.6.6: a predicate is a list of terms joined by
// &&&, and a term is an expression or "expression matches pattern". matches is
// no operator of an expression (Table 11-2 does not have it), so it cannot be
// an operand of && or ||: "allow && code matches (3'b101)" would compare the
// one-bit result of allow && code with the pattern. The rule that matches has
// a higher precedence than && and || belongs to the select expressions of a
// cross (19.6, footnote 30 of A.10), which
// ch19/test_cg_cross_matches_binds_before_or checks.
//
// The four calls give all combinations of the Boolean condition and the match.
// Icarus Verilog 13.0 does not support matches, and Verilator 5.054 does not
// support &&&.

module test_matches_with_a_boolean_condition;
  task automatic check(input bit allow, input bit [2:0] code);
    bit both, either;
    both = 0;
    either = 0;
    if (allow &&& code matches (3'b101)) both = 1;
    if (allow) either = 1;
    else if (code matches (3'b101)) either = 1;
    $display("allow=%b code=%0d and=%b or=%b", allow, code, both, either);
  endtask

  initial begin
    check(0, 5);
    check(1, 4);
    check(1, 5);
    check(0, 4);
  end
endmodule
