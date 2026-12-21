/*
:name: test_pattern_associative_records_matrix_members
:description: Pattern formatting traverses an associative array of records with matrix members (IEEE 1800-2023 Section 21.2.1.6)
:tags: ch21
:type: simulation
:lrm: 1800-2023 21.2.1.6 21.3.3 7.8.4
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_pattern_associative_records_matrix_members.expected
*/
// IEEE 1800-2023 §21.2.1.6 requires %p to name structure fields and traverse
// arrays. Use enumeration names (§21.2.1.6) to check distinct cells without
// fixing integer radix, whitespace, index order or optional labels. For %0p the
// representation is implementation specific. Check that formatting finishes
// between two markers and leaves both records intact (§21.3.3).
// Icarus Verilog 13.0 lacks unpacked structure support. With Verilator 5.054
// neither pair of enumeration names is found.

module test_pattern_associative_records_matrix_members;
  typedef enum int {BLUE, GREEN, RED, GOLD} color_t;
  typedef struct {
    int tag;
    color_t grid [0:1][0:1];
  } record_t;
  record_t items [int];
  string full, compact;

  function automatic bit has(input string text, token);
    for (int i = 0; i + token.len() <= text.len(); i++)
      if (text.substr(i, i + token.len() - 1) == token) return 1;
    return 0;
  endfunction

  initial begin
    items[5] = '{7, '{'{BLUE, BLUE}, '{BLUE, GREEN}}};
    items[8] = '{8, '{'{RED, GOLD}, '{RED, RED}}};
    full = $sformatf("%p", items);
    compact = $sformatf("L%0pR", items);
    $display("fields %b %b", has(full, "tag"), has(full, "grid"));
    $display("records %b %b", has(full, "BLUE") && has(full, "GREEN"),
             has(full, "RED") && has(full, "GOLD"));
    $display("markers %b %b", compact.getc(0) == "L", compact.getc(compact.len() - 1) == "R");
    $display("intact %b %b", items[5].grid[1][1] == GREEN, items[8].grid[0][1] == GOLD);
  end
endmodule
