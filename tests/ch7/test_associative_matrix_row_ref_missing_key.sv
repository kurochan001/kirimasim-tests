/*
:name: test_associative_matrix_row_ref_missing_key
:description: Passing a missing record row by reference allocates its key and survives edits to other keys (IEEE 1800-2023 Section 7.8.7)
:tags: ch7
:type: simulation
:lrm: 1800-2023 7.8.7 7.9.11 13.5.2 7.9.3
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_associative_matrix_row_ref_missing_key.expected
*/
// IEEE 1800-2023 §7.9.11 supplies a default without creating the key. The ref
// call must allocate the entry before the first read in the task (§7.8.7,
// §7.9.3). Writes through the alias and through the entry must both be visible
// (§13.5.2). Only unrelated keys are inserted or removed.
// Icarus Verilog 13.0 lacks unpacked structure support. The external reference
// in the delayed task is unsupported by Verilator 5.054.

module test_associative_matrix_row_ref_missing_key;
  typedef int row_t [0:2];
  typedef struct {
    int tag;
    row_t grid [0:1];
  } record_t;
  localparam record_t PRESET = '{7, '{'{11, 12, 13}, '{21, 22, 23}}};
  record_t items [int] = '{default:PRESET};

  task automatic edit(ref row_t row);
    $display("entry %0d %0d", items.exists(42), row[1]);
    row[1] = 91;
    #2;
    $display("alias %0d %0d", row[0], row[1]);
    row[2] = 93;
  endtask

  initial begin
    $display("default %0d", items[42].grid[1][1]);
    $display("exists %0d", items.exists(42));
    fork
      edit(items[42].grid[1]);
      begin
        #1;
        items[5].tag = 1;
        items[80].tag = 2;
        items.delete(5);
        $display("live %0d", items[42].grid[1][1]);
        items[42].grid[1][0] = 90;
      end
    join
    $display("final %0d %0d %0d %0d", items[42].tag, items[42].grid[0][2],
             items[42].grid[1][2], items[80].tag);
  end
endmodule
