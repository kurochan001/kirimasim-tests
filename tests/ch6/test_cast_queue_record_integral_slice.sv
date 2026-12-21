/*
:name: test_cast_queue_record_integral_slice
:description: A successful integral dynamic cast writes only the selected slice of a queue record (IEEE 1800-2023 Section 6.24.2)
:tags: ch6
:type: simulation
:lrm: 1800-2023 6.24.2 6.22.4 7.10 11.5.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_cast_queue_record_integral_slice.expected
*/
// IEEE 1800-2023 §6.24.2 and §6.22.4 allow a cast between these integral types.
// Truncate 42 to its low nibble. Check the return value and the written nibble
// in an unpacked queue record (§7.10, §11.5.1). The other nibble, tag and
// adjacent record guard against an incorrect write. Icarus Verilog 13.0 lacks
// unpacked structure support.

module test_cast_queue_record_integral_slice;
  typedef struct {
    int tag;
    bit [7:0] data;
  } rec_t;
  rec_t q [$];
  rec_t guard = '{7, 8'h12};
  rec_t target = '{8, 8'h05};
  int value;
  int index, offset, ok;

  initial begin
    q.push_back(guard);
    q.push_back(target);
    index = 1;
    offset = 4;
    value = 42;
    ok = $cast(q[index].data[offset +: 4], value);
    $display("ok %0d records %0d %h %0d %h", ok, q[0].tag, q[0].data, q[1].tag, q[1].data);
  end
endmodule
