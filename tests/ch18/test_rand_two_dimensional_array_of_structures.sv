/*
:name: test_rand_two_dimensional_array_of_structures
:description: A random two-dimensional array of unpacked structures gets values for its rand members under a foreach constraint and keeps its other members (IEEE 1800-2023 Section 18.4)
:tags: ch18
:type: simulation
:lrm: 1800-2023 18.4 18.5.7.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: 1: v 1 2 3 11 12 13, fixed 0 1 2 1 2 3
*/
// IEEE 1800-2023 §18.4: the elements of a random unpacked array are random,
// and of an unpacked structure the members declared rand get values. Here the
// elements of a two-dimensional array are structures. The foreach constraint
// (§18.5.7.1) leaves one value for each v. The member fixed is a state
// variable and keeps the value that the test wrote.
//
// Icarus Verilog 13.0 does not support constraints.

module test_rand_two_dimensional_array_of_structures;
  typedef struct {
    rand int v;
    int fixed;
  } part_t;

  class item;
    rand part_t a[2][3];
    constraint c_index { foreach (a[i, j]) a[i][j].v == 10 * i + j + 1; }
  endclass

  item p = new;
  int ok;
  string values, others;

  initial begin
    foreach (p.a[i, j]) p.a[i][j].fixed = i + j;
    ok = p.randomize();
    foreach (p.a[i, j]) begin
      values = {values, $sformatf(" %0d", p.a[i][j].v)};
      others = {others, $sformatf(" %0d", p.a[i][j].fixed)};
    end
    $display("%0d: v%s, fixed%s", ok, values, others);
  end
endmodule
