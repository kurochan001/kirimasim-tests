/*
:name: test_structure_matrix_member_defaults
:description: A multidimensional structure member takes its declared rows unless the variable has an initializer (IEEE 1800-2023 Section 7.2.2)
:tags: ch7
:type: simulation
:lrm: 1800-2023 7.2.2 10.9.1
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_structure_matrix_member_defaults.expected
*/
// IEEE 1800-2023 §7.2.2 permits constant member initializers and suppresses
// them when the variable has its own initializer. Each nested pattern supplies
// a row (§10.9.1). Update one copy to distinguish it from the original.
// Icarus Verilog 13.0 lacks unpacked structure support. With Verilator 5.054
// the three default cells read as zeros.

module test_structure_matrix_member_defaults;
  typedef int row_t [0:2];
  typedef struct {
    int tag = 7;
    row_t grid [0:1] = '{'{11, 12, 13}, '{21, 22, 23}};
  } record_t;
  record_t original, copy;
  record_t other = '{8, '{'{31, 32, 33}, '{41, 42, 43}}};

  initial begin
    copy = original;
    copy.grid[1][1]++;
    $display("default %0d %0d %0d %0d", original.tag, original.grid[0][0],
             original.grid[1][1], original.grid[1][2]);
    $display("copy %0d %0d", copy.grid[1][1], copy.grid[0][1]);
    $display("explicit %0d %0d %0d", other.tag, other.grid[0][0], other.grid[1][2]);
  end
endmodule
