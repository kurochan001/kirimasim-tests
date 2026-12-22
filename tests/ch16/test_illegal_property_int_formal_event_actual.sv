/*
:name: test_illegal_property_int_formal_event_actual
:description: An int formal in a property rejects an event (IEEE 1800-2023 Section 16.12.18)
:tags: ch16
:type: elaboration
:lrm: 1800-2023 16.12.18 16.8.1 6.22.4 6.24.3
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:should_fail_because: an event has no conversion to an integer
:expected_stderr_regex: test_illegal_property_int_formal_event_actual\.sv:30:
*/
// IEEE 1800-2023 §16.8.1, §16.12.18 requires a cast-compatible actual.
// An event has no implicit or explicit cast to int (§6.22.4, §6.24.3).
// Use the same declaration with a legal actual before the failing call.
// Icarus Verilog 13.0 cannot parse the assertion declaration. That does
// not establish rejection of the actual argument.
// With Verilator 5.054 the event actual is accepted.

module test_illegal_property_int_formal_event_actual;
  bit clk;
  event q;

  property accepts(int x);
    x == 37;
  endproperty

  a_ok: assert property (@(posedge clk) accepts(37));
  a_bad: assert property (@(posedge clk) accepts(q));
endmodule
