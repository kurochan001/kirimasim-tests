/*
:name: test_associative_matrix_member_missing_update
:description: Incrementing one cell of a missing associative record starts from its matrix defaults (IEEE 1800-2023 Section 7.8.7)
:tags: ch7
:type: simulation
:lrm: 1800-2023 7.8.7 7.2.2 7.9.3 11.4.2
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_associative_matrix_member_missing_update.expected
*/
// IEEE 1800-2023 §7.8.7 allocates a missing entry before a read-modify-write.
// The initial cells come from §7.2.2. Observe existence before and after
// (§7.9.3), the updated cell (§11.4.2) and untouched fields.
// Icarus Verilog 13.0 lacks unpacked structure support. With Verilator 5.054
// the three observed cells are 0, 1 and 0.

module test_associative_matrix_member_missing_update;
  typedef int row_t [0:2];
  typedef struct {
    int tag = 7;
    row_t grid [0:1] = '{'{11, 12, 13}, '{21, 22, 23}};
  } record_t;
  record_t table_by_id [int];

  initial begin
    $display("before %0d", table_by_id.exists(42));
    table_by_id[42].grid[1][1]++;
    $display("after %0d %0d %0d %0d %0d", table_by_id.exists(42), table_by_id[42].tag,
             table_by_id[42].grid[0][1], table_by_id[42].grid[1][1], table_by_id[42].grid[1][2]);
  end
endmodule
