/*
:name: test_foreach_two_dimensions_with_delay
:description: A foreach loop over two dimensions visits every element when its body waits, for a dynamic array with rows of different sizes and for a packed dimension (IEEE 1800-2023 Section 12.7.3)
:tags: ch12
:type: simulation
:lrm: 1800-2023 12.7.3 9.4.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_foreach_two_dimensions_with_delay.expected
*/
// IEEE 1800-2023 §12.7.3: foreach with several loop variables acts as nested
// loops, and the loop over a dynamic dimension uses the size of the current
// row. The body can contain timing controls (§9.4.1). rows has rows of 2, 0
// and 3 elements, so the body runs five times. In words the second index runs
// over the packed dimension [1:0] from its left to its right bound.
//
// Icarus Verilog 13.0 does not support dynamic arrays of dynamic arrays.

`timescale 1ns/1ns

module test_foreach_two_dimensions_with_delay;
  int rows[][];
  logic [1:0][3:0] words[2] = '{8'h21, 8'h43};
  string seen;

  initial begin
    rows = new[3];
    rows[0] = '{1, 2};
    rows[2] = '{3, 4, 5};
    seen = "";
    foreach (rows[i, j]) begin
      #1 seen = {seen, $sformatf(" [%0d][%0d]=%0d", i, j, rows[i][j])};
    end
    $display("%0d:%s", $time, seen);
    seen = "";
    foreach (words[i, j])
      #2 seen = {seen, $sformatf(" [%0d][%0d]=%0d", i, j, words[i][j])};
    $display("%0d:%s", $time, seen);
  end
endmodule
