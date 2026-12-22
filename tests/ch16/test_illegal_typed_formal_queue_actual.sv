/*
:name: test_illegal_typed_formal_queue_actual
:description: An int formal in a sequence rejects a queue of real values (IEEE 1800-2023 Section 16.8.1)
:tags: ch16
:type: elaboration
:lrm: 1800-2023 16.8.1 6.22.4 6.24.3
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:should_fail_because: a queue of real values is not a bit-stream type
:expected_stderr_regex: test_illegal_typed_formal_queue_actual\.sv:29:
*/
// IEEE 1800-2023 §16.8.1 requires a cast-compatible actual.
// A queue of real elements is not a bit-stream type (§6.24.3).
// Use the same declaration with a legal actual before the failing call.
// Icarus Verilog 13.0 cannot parse the assertion declaration. That does
// not establish rejection of the actual argument.

module test_illegal_typed_formal_queue_actual;
  bit clk;
  real q[$];

  sequence accepts(int x);
    x == 37;
  endsequence

  a_ok: assert property (@(posedge clk) accepts(37));
  a_bad: assert property (@(posedge clk) accepts(q));
endmodule
