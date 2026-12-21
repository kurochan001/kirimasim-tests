/*
:name: test_pattern_associative_records_array_members
:description: Formatting an associative array of records traverses each fixed array member (IEEE 1800-2023 Section 21.2.1.6)
:tags: ch21
:type: simulation
:lrm: 1800-2023 21.2.1.6 21.3.3 7.8.4
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_pattern_associative_records_array_members.expected
*/
// IEEE 1800-2023 §21.2.1.6 makes %p a pattern with named structure fields and
// enumeration names. Check distinct members and both keys via their values,
// leaving order and spacing free. Only require %0p to complete between markers
// (§21.3.3). Check the original data afterwards.
// Icarus Verilog 13.0 lacks unpacked structure support. With Verilator 5.054
// neither pair of enumeration names is found.

module test_pattern_associative_records_array_members;
  typedef enum int {NORTH, SOUTH, EAST, WEST} direction_t;
  typedef struct {
    int tag;
    direction_t path [2];
  } record_t;
  record_t items [int];
  string full, compact;

  function automatic bit has(input string text, token);
    for (int i = 0; i + token.len() <= text.len(); i++)
      if (text.substr(i, i + token.len() - 1) == token) return 1;
    return 0;
  endfunction

  initial begin
    items[5] = '{7, '{NORTH, SOUTH}};
    items[8] = '{8, '{EAST, WEST}};
    full = $sformatf("%p", items);
    compact = $sformatf("L%0pR", items);
    $display("fields %b %b", has(full, "tag"), has(full, "path"));
    $display("records %b %b", has(full, "NORTH") && has(full, "SOUTH"),
             has(full, "EAST") && has(full, "WEST"));
    $display("markers %b %b", compact.getc(0) == "L", compact.getc(compact.len() - 1) == "R");
    $display("intact %b %b", items[5].path[1] == SOUTH, items[8].path[0] == EAST);
  end
endmodule
