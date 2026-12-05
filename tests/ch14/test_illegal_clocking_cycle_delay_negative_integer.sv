/*
:name: test_illegal_clocking_cycle_delay_negative_integer
:description: A procedural clocking cycle delay rejects a negative integer expression
:tags: ch14
:type: elaboration
:lrm: 1800-2023 14.11
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:should_fail_because: the procedural cycle-delay expression evaluates to minus one
:expected_stderr_regex: ^(?=[^\n]*test_illegal_clocking_cycle_delay_negative_integer\.sv:28:)(?![^\n]*(?i:\b(?:unsupported|not implemented)\b))[^\n]*(?i:\b(?:negative|non[- ]?negative|greater than or equal|below zero|less than (?:0|zero))\b)
*/
// IEEE 1800-2023 §14.11: a cycle delay can be any expression that
// evaluates to a non-negative integer value, so ##(-1) is an error. The
// diagnostic can name the rule (negative, non-negative, greater than or
// equal) or the value (below zero, less than zero); either way it is an
// error on the line of the delay.
`timescale 1ns/1ns
module test_illegal_clocking_cycle_delay_negative_integer;
  bit clock;
  always #5 clock = ~clock;
  default clocking cb @(posedge clock);
  endclocking

  localparam int NEGATIVE = -1;
  initial begin
    ##(NEGATIVE) $display("after negative delay"); // illegal
    $finish;
  end
  initial #20 $finish;
endmodule
