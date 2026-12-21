/*
:name: test_queue_record_matrix_row_ref_move
:description: A reference to a whole row follows its queue record across insertion and deletion of other records (IEEE 1800-2023 Section 7.10.3)
:tags: ch7
:type: simulation
:lrm: 1800-2023 7.10.3 13.5.2 7.10.2.3 7.10.2.6
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_queue_record_matrix_row_ref_move.expected
*/
// IEEE 1800-2023 §7.10.3 keeps references to surviving elements valid across
// queue method calls. The record moves from index 1 to 2 and back to 1. Check
// writes in each direction during the call (§13.5.2) and a last write after the
// deletion. Keep the inserted record as a guard.
// Icarus Verilog 13.0 lacks unpacked structure support.

module test_queue_record_matrix_row_ref_move;
  typedef int row_t [0:2];
  typedef struct {
    int tag;
    row_t grid [0:1];
  } record_t;
  record_t q [$];
  record_t first = '{1, '{'{11, 12, 13}, '{14, 15, 16}}};
  record_t second = '{2, '{'{21, 22, 23}, '{24, 25, 26}}};
  record_t guard = '{3, '{'{31, 32, 33}, '{34, 35, 36}}};

  task automatic edit(ref row_t row);
    row[0] = 80;
    #2;
    $display("inside %0d %0d", row[0], row[1]);
    row[2] = 82;
    #2;
    row[1] = 99;
  endtask

  initial begin
    q.push_back(first);
    q.push_back(second);
    fork
      edit(q[1].grid[1]);
      begin
        #1;
        q.push_front(guard);
        $display("moved %0d %0d", q[2].tag, q[2].grid[1][0]);
        q[2].grid[1][1] = 81;
        #2;
        q.delete(1);
        $display("kept %0d %0d", q[1].tag, q[1].grid[1][2]);
      end
    join
    $display("final %0d %0d %0d %0d", q[1].grid[1][0], q[1].grid[1][1],
             q[1].grid[0][1], q[0].grid[1][1]);
  end
endmodule
