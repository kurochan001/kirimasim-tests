/*
:name: test_associative_array_default_aggregate_pattern
:description: The default of an associative array literal can be an assignment pattern for a structure or for an unpacked array, and a missing key reads it member by member (IEEE 1800-2023 Section 7.9.11)
:tags: ch7
:type: simulation
:lrm: 1800-2023 7.9.11 10.9.1 10.9.2
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_associative_array_default_aggregate_pattern.expected
*/
// IEEE 1800-2023 §7.9.11: an associative array literal can give a default
// value, which a read of a nonexistent element returns. The value is assigned
// to an element, so it can be an assignment pattern for the element type: a
// structure (§10.9.2) or a fixed-size unpacked array (§10.9.1). pairs has one
// entry and the default '{7, 8}; rows starts with the default alone. A read of
// a missing key creates no entry, so num() counts only the key 5 and the key
// "one".
//
// Icarus Verilog 13.0 does not support unpacked structures.

module test_associative_array_default_aggregate_pattern;
  typedef struct {
    int tag;
    int count;
  } pair_t;
  typedef int row_t[0:2];

  pair_t pairs[int] = '{5: '{1, 2}, default: '{7, 8}};
  row_t rows[string] = '{default: '{11, 12, 13}};

  initial begin
    $display("pairs[5] %0d %0d, pairs[6] %0d %0d", pairs[5].tag, pairs[5].count,
             pairs[6].tag, pairs[6].count);
    $display("rows %0d %0d %0d", rows["none"][0], rows["none"][1],
             rows["none"][2]);
    rows["one"] = '{21, 22, 23};
    $display("rows %0d %0d", rows["one"][1], rows["two"][1]);
    $display("entries %0d %0d", pairs.num(), rows.num());
  end
endmodule
