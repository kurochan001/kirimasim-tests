/*
:name: test_associative_whole_array_member_ref
:description: A whole array member passed by reference creates a missing record and remains live as keys change (IEEE 1800-2023 Section 7.8.7)
:tags: ch7
:type: simulation
:lrm: 1800-2023 7.8.7 13.5.2 7.2.2 7.9.3
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_associative_whole_array_member_ref.expected
*/
// IEEE 1800-2023 §7.8.7 allocates the missing record for the ref call. Observe
// existence (§7.9.3) and type defaults (§7.2.2) before the first write. During
// the wait edit unrelated keys and change a cell through the container. Test
// both directions of the alias (§13.5.2).
// Icarus Verilog 13.0 lacks unpacked structure support. The external reference
// in the delayed task is unsupported by Verilator 5.054.

module test_associative_whole_array_member_ref;
  typedef int row_t [0:2];
  typedef struct {
    int tag = 7;
    row_t data = '{11, 12, 13};
  } record_t;
  record_t items [int];

  task automatic edit(ref row_t row);
    $display("entry %0d %0d", items.exists(42), row[1]);
    row[0] = 50;
    #2;
    $display("alias %0d %0d", row[0], row[1]);
    row[2] = 52;
  endtask

  initial begin
    $display("before %0d", items.exists(42));
    fork
      edit(items[42].data);
      begin
        #1;
        items[5].tag = 1;
        items[80].tag = 2;
        items.delete(5);
        $display("live %0d", items[42].data[0]);
        items[42].data[1] = 51;
      end
    join
    $display("final %0d %0d %0d", items[42].tag, items[42].data[2], items[80].tag);
  end
endmodule
