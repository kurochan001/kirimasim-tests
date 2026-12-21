/*
:name: test_illegal_scope_randomize_array_element
:description: A scope randomize argument cannot be an array element (IEEE 1800-2023 Section 18.12)
:tags: ch18
:type: elaboration
:lrm: 1800-2023 18.12
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:should_fail_because: the selected array element is not a variable identifier in the scope randomize argument list
:expected_stderr_regex: test_illegal_scope_randomize_array_element\.sv:23:
*/
// IEEE 1800-2023 §18.12 requires a list of variable identifiers. The selected
// array element is outside this grammar. The companion test randomizes a simple
// variable and uses the selection separately. Icarus Verilog 13.0 rejects the
// call because it lacks scope randomization support. Its syntax error does not
// count. The design is accepted by Verilator 5.054.

module test_illegal_scope_randomize_array_element;
  int data [3];
  initial begin
    void'(std::randomize(data[1]));
  end
endmodule
