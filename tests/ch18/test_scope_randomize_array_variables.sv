/*
:name: test_scope_randomize_array_variables
:description: std::randomize accepts a fixed-size array, a dynamic array and a queue, keeps their sizes without a size constraint and resizes them with one (IEEE 1800-2023 Section 18.12)
:tags: ch18
:type: simulation
:lrm: 1800-2023 18.12 18.4 18.5.7.1
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_scope_randomize_array_variables.expected
*/
// IEEE 1800-2023 §18.12: the scope randomize function treats the variables in
// its argument list as the randomize() of a class treats its random variables.
// So an array can be an argument, foreach (§18.5.7.1) constrains its elements,
// and a dynamic array or a queue keeps its size unless a constraint on size()
// asks for another one (§18.4). The constraints leave one value for each
// element.
//
// Icarus Verilog 13.0 does not support std::randomize. Verilator 5.054 prints
// the first two lines as expected, but its third call returns 0 and resizes
// neither array.

module test_scope_randomize_array_variables;
  int row[3];
  byte list[];
  int items[$];
  int ok;

  initial begin
    ok = std::randomize(row) with { foreach (row[i]) row[i] == 10 + i; };
    $display("%0d: %0d %0d %0d", ok, row[0], row[1], row[2]);
    list = new[2];
    ok = std::randomize(list) with { foreach (list[i]) list[i] == 5 * i + 1; };
    $display("%0d: size %0d, %0d %0d", ok, list.size(), list[0], list[1]);
    ok = std::randomize(list, items) with {
      list.size() == 3;
      items.size() == 2;
      foreach (list[i]) list[i] == i - 1;
      foreach (items[i]) items[i] == i + 7;
    };
    $display("%0d: sizes %0d %0d, %0d %0d %0d, %0d %0d", ok, list.size(),
             items.size(), list[0], list[1], list[2], items[0], items[1]);
  end
endmodule
