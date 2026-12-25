/*
:name: test_dist_on_associative_array_element
:description: A dist constraint can be given for one element of a random associative array by its key, and other elements are not restricted by it (IEEE 1800-2023 Section 18.5.3)
:tags: ch18
:type: simulation
:lrm: 1800-2023 18.5.3 18.4
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_dist_on_associative_array_element.expected
*/
// IEEE 1800-2023 §18.4: the elements of a random associative array are random
// variables. §18.5.3: dist restricts an expression with a random variable to
// the listed values with a weight above 0. So a["low"] is 1, 2 or 3, each with
// the probability 1/3, and never 9, whose weight is 0. a["any"] can take all
// sixteen values. The entries exist before the calls, and randomize() adds
// none. In 200 calls each expected value is missing with a probability below
// 10 to the power -30.
//
// Icarus Verilog 13.0 does not support constraints.

module test_dist_on_associative_array_element;
  class item;
    rand bit [3:0] a[string];
    constraint c_low { a["low"] dist {1 := 1, [2:3] :/ 2, 9 := 0}; }
    function new();
      a["low"] = 0;
      a["any"] = 0;
    endfunction
  endclass

  item p = new;
  int solved = 0, broken = 0;
  bit [3:0] low_seen = 0;
  bit high_seen = 0;

  initial begin
    repeat (200) begin
      solved += p.randomize();
      if (p.a["low"] inside {[1:3]}) low_seen[p.a["low"]] = 1;
      else broken++;
      if (p.a["any"] > 3) high_seen = 1;
    end
    $display("solved %0d, broken %0d", solved, broken);
    $display("low %b, any above 3: %b, entries %0d", low_seen, high_seen,
             p.a.num());
  end
endmodule
