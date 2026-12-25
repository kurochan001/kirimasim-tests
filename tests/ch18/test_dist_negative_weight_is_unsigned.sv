/*
:name: test_dist_negative_weight_is_unsigned
:description: The weight of a dist item is read as an unsigned number, so a weight of -1 is a very large one (IEEE 1800-2023 Section 18.5.3)
:tags: ch18
:type: simulation
:lrm: 1800-2023 18.5.3
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: solved 100: 100 100 100
*/
// IEEE 1800-2023 §18.5.3: the weights are integral expressions whose values
// are taken as unsigned. The int -1 is then 4294967295, against a total of 6
// or 3 for the other items. The expected counts are not certain, but another
// value in the 300 draws has a probability below one in a million. A tool that
// takes -1 as a negative weight never chooses the item or fails.
//
// Icarus Verilog 13.0 does not support constraints.

module test_dist_negative_weight_is_unsigned;
  class item;
    rand bit [3:0] a, b, c;
    int w = -1;
    constraint c_literal { a dist {1 := -1, 2 := 3, 3 := 3}; }
    constraint c_divided { b dist {[4:5] :/ -2, 6 := 3}; }
    constraint c_variable { c dist {7 := w, 8 := 3}; }
  endclass

  item p = new;
  int solved = 0, a_count = 0, b_count = 0, c_count = 0;

  initial begin
    repeat (100) begin
      solved += p.randomize();
      a_count += int'(p.a == 1);
      b_count += int'(p.b inside {4, 5});
      c_count += int'(p.c == 7);
    end
    $display("solved %0d: %0d %0d %0d", solved, a_count, b_count, c_count);
  end
endmodule
