/*
:name: test_queue_whole_array_member_ref
:description: A whole array member passed by reference follows a live queue element across two index changes (IEEE 1800-2023 Section 7.10.3)
:tags: ch7
:type: simulation
:lrm: 1800-2023 7.10.3 13.5.2 7.10.2.6 7.10.2.3
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_queue_whole_array_member_ref.expected
*/
// IEEE 1800-2023 §7.10.3 preserves aliases to surviving queue elements. Pass
// the whole array member (§13.5.2) and change the queue at distinct ticks. A
// write in either direction must be visible even after the index changes. The
// tag and guard distinguish the two records.
// Icarus Verilog 13.0 lacks unpacked structure support.

module test_queue_whole_array_member_ref;
  typedef int row_t [0:2];
  typedef struct {
    int tag = 7;
    row_t data = '{11, 12, 13};
  } record_t;
  record_t q [$];
  record_t seed;
  record_t guard = '{8, '{41, 42, 43}};

  task automatic edit(ref row_t row);
    row[0] = 50;
    #2;
    $display("alias %0d %0d", row[0], row[1]);
    #2;
    row[2] = 52;
  endtask

  initial begin
    q.push_back(seed);
    fork
      edit(q[0].data);
      begin
        #1;
        q.push_front(guard);
        $display("moved %0d %0d %0d", q[1].tag, q[1].data[0], q[0].data[0]);
        q[1].data[1] = 51;
        #2;
        q.delete(0);
      end
    join
    $display("final %0d %0d %0d %0d", q[0].tag, q[0].data[0], q[0].data[1], q[0].data[2]);
  end
endmodule
