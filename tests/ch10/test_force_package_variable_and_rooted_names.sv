/*
:name: test_force_package_variable_and_rooted_names
:description: force and release accept a package variable and names that start with $root, and an ordinary write and a wait see the variable again after release (IEEE 1800-2023 Section 10.6.2)
:tags: ch10
:type: simulation
:lrm: 1800-2023 10.6.2 26.3 23.6 9.4.3
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_force_package_variable_and_rooted_names.expected
*/
// IEEE 1800-2023 §10.6.2: a force overrides the procedural assignments of a
// variable and the drivers of a net until release. After release the net has
// the value of its drivers at once, and the variable keeps the forced value
// until the next assignment. The target can be a package variable (§26.3) or a
// hierarchical name from $root (§23.6). The writes of count and b.v at 1 have
// no effect, those at 3 do, and wait (§9.4.3) sees the write of count.
// Instance a is not forced.
//
// Icarus Verilog 13.0 reports a syntax error for the package variable after
// force.

`timescale 1ns/1ns

package test_force_package_variable_and_rooted_names_pkg;
  int count;
endpackage

module force_rooted_leaf;
  wire n;
  logic v = 0;
  assign n = 0;
endmodule

module test_force_package_variable_and_rooted_names;
  import test_force_package_variable_and_rooted_names_pkg::count;
  force_rooted_leaf a (), b ();

  initial begin
    wait (count == 9);
    $display("%0d: wait sees 9", $time);
  end

  initial begin
    force test_force_package_variable_and_rooted_names_pkg::count = 5;
    force $root.test_force_package_variable_and_rooted_names.b.n = 1;
    force $root.test_force_package_variable_and_rooted_names.b.v = 1;
    #1 count = 7;
    b.v = 0;
    #1 $display("forced: %0d, a %b %b, b %b %b", count, a.n, a.v, b.n, b.v);
    release test_force_package_variable_and_rooted_names_pkg::count;
    release $root.test_force_package_variable_and_rooted_names.b.n;
    release $root.test_force_package_variable_and_rooted_names.b.v;
    #1 $display("released: %0d, a %b %b, b %b %b", count, a.n, a.v, b.n, b.v);
    count = 9;
    b.v = 0;
    #1 $display("written: %0d, a %b %b, b %b %b", count, a.n, a.v, b.n, b.v);
  end
endmodule
