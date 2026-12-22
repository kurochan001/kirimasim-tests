/*
:name: test_illegal_property_int_formal_array_actual
:description: An int formal in a property rejects a fixed array of two int elements (IEEE 1800-2023 Section 16.12.18)
:tags: ch16
:type: elaboration
:lrm: 1800-2023 16.12.18 16.8.1 6.22.4 6.24.3
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:should_fail_because: the fixed unpacked array contains 64 bits and the formal has 32
:expected_stderr_regex: test_illegal_property_int_formal_array_actual\.sv:29:
*/
// IEEE 1800-2023 §16.8.1, §16.12.18 requires a cast-compatible actual.
// The fixed unpacked source has 64 bits and int has 32 (§6.24.3).
// Use the same declaration with a legal actual before the failing call.
// Icarus Verilog 13.0 cannot parse the assertion declaration. That does
// not establish rejection of the actual argument.

module test_illegal_property_int_formal_array_actual;
  bit clk;
  int q[0:1];

  property accepts(int x);
    x == 37;
  endproperty

  a_ok: assert property (@(posedge clk) accepts(37));
  a_bad: assert property (@(posedge clk) accepts(q));
endmodule
