/*
:name: test_illegal_scope_randomize_record_member
:description: A scope randomize argument cannot be a record member (IEEE 1800-2023 Section 18.12)
:tags: ch18
:type: elaboration
:lrm: 1800-2023 18.12
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:should_fail_because: the selected record member is not a variable identifier in the scope randomize argument list
:expected_stderr_regex: test_illegal_scope_randomize_record_member\.sv:24:
*/
// IEEE 1800-2023 §18.12 requires a list of variable identifiers. The selected
// record member is outside this grammar. The companion test randomizes a simple
// variable and uses the selection separately. Icarus Verilog 13.0 rejects the
// call because it lacks scope randomization support. Its syntax error does not
// count.

module test_illegal_scope_randomize_record_member;
  typedef struct packed { bit [7:0] x; } rec_t;
  rec_t item;
  initial begin
    void'(std::randomize(item.x));
  end
endmodule
