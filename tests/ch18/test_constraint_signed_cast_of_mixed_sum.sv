/*
:name: test_constraint_signed_cast_of_mixed_sum
:description: A cast to signed in a constraint reads the self-determined unsigned sum of a signed and an unsigned member as a signed number of the same width (IEEE 1800-2023 Section 18.3)
:tags: ch18
:type: simulation
:lrm: 1800-2023 18.3 6.24.1 11.6.1 11.8.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: solved 200, right 200, negative s seen 1
*/
// IEEE 1800-2023 §6.24.1: the operand of a cast is self-determined, and
// signed'() changes only how its bits are read. s + u has an unsigned operand,
// so the sum is unsigned, 5 bits wide, and s is extended with zeros (§11.6.1,
// §11.8.1). The cast result is negative exactly when bit 4 of that sum is 1.
// The test computes the sum again after each call. Every one of the 200 calls
// has to succeed (§18.3) and to give such a sum. Half of the 256 pairs are
// solutions, with negative and other values of s, so 200 calls without a
// negative s are practically impossible.
//
// Icarus Verilog 13.0 does not support constraints.

module test_constraint_signed_cast_of_mixed_sum;
  class item;
    rand bit [4:0] u;
    rand bit signed [2:0] s;
    constraint c_negative { signed'(s + u) < 0; }
  endclass

  item p = new;
  bit [4:0] sum;
  int solved = 0, right = 0, negative_s = 0;

  initial begin
    repeat (200) begin
      solved += p.randomize();
      sum = {2'b00, p.s} + p.u;
      right += int'(sum[4]);
      negative_s += int'(p.s < 0);
    end
    $display("solved %0d, right %0d, negative s seen %0d", solved, right,
             negative_s > 0);
  end
endmodule
