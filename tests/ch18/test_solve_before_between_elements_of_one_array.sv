/*
:name: test_solve_before_between_elements_of_one_array
:description: solve before can order two elements of the same array, which changes neither the legal values nor the success of randomize (IEEE 1800-2023 Section 18.5.9)
:tags: ch18
:type: simulation
:lrm: 1800-2023 18.5.9 18.4
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: solved 400, broken 0, pairs 011101110
*/
// IEEE 1800-2023 §18.5.9: solve before orders random variables of an integral
// or real type, and an element of an array of such a type is one. The order of
// a[0], a[1] and a[2] is not circular. It changes the probabilities but not
// the set of solutions, so all six pairs of different values of a[0] and a[1]
// stay possible. Each has the probability 1/6; 400 calls miss one with a
// probability of about 10 to the power -31. The bits 0, 4 and 8 of seen, equal
// values, stay 0.
//
// Icarus Verilog 13.0 does not support constraints.

module test_solve_before_between_elements_of_one_array;
  class item;
    rand bit [1:0] a[3];
    constraint c_values { foreach (a[i]) a[i] < 3; a[0] != a[1]; }
    constraint c_order { solve a[0] before a[1]; solve a[1] before a[2]; }
  endclass

  item p = new;
  int solved = 0, broken = 0;
  bit [8:0] seen = 0;

  initial begin
    repeat (400) begin
      solved += p.randomize();
      if (p.a[0] > 2 || p.a[1] > 2 || p.a[2] > 2 || p.a[0] == p.a[1]) broken++;
      else seen[p.a[0] * 3 + p.a[1]] = 1;
    end
    $display("solved %0d, broken %0d, pairs %b", solved, broken, seen);
  end
endmodule
