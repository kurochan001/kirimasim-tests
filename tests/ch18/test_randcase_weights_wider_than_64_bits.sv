/*
:name: test_randcase_weights_wider_than_64_bits
:description: The weights of randcase can be wider than 64 bits, and an item of weight 0 is never taken (IEEE 1800-2023 Section 18.16)
:tags: ch18
:type: simulation
:lrm: 1800-2023 18.16
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: 20 20 20 0
*/
// IEEE 1800-2023 §18.16: the weights are expressions with their own precision,
// and the sum has the width of the widest weight. A weight of 65 or 80 bits is
// therefore legal, also when its only set bit is above bit 63. An item whose
// weight is 0 is not taken, so the one item with another weight is taken each
// time.
//
// Icarus Verilog 13.0 does not support randcase. Verilator 5.054 never takes
// the item whose weight has only bit 79 set; with bit 20 instead it prints the
// expected line.

module test_randcase_weights_wider_than_64_bits;
  bit [64:0] one = 1, none = 0;
  bit [79:0] top_bit = 80'd1 << 79;
  int literal = 0, taken = 0, skipped = 0, top_bit_taken = 0;

  initial begin
    repeat (20) begin
      randcase
        65'd1: literal++;
      endcase
      randcase
        none: skipped++;
        one: taken++;
        none: skipped++;
      endcase
      randcase
        none: skipped++;
        top_bit: top_bit_taken++;
      endcase
    end
    $display("%0d %0d %0d %0d", literal, taken, top_bit_taken, skipped);
  end
endmodule
