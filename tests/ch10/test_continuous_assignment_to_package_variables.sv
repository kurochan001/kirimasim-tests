/*
:name: test_continuous_assignment_to_package_variables
:description: Continuous assignments drive a package variable as a whole and its elements, bits and members, by the qualified and by an imported name (IEEE 1800-2023 Section 10.3.2)
:tags: ch10
:type: simulation
:lrm: 1800-2023 10.3.2 26.3 6.5
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_continuous_assignment_to_package_variables.expected
*/
// IEEE 1800-2023 §10.3.2: a continuous assignment can drive a variable. §6.5:
// the elements, members and bits of a variable can each have their own
// continuous assignment. The variable can be declared in a package and be
// named as pkg::name or by an import (§26.3). Every part here has one driver;
// n is 1 and then 5, and all parts follow.
//
// Icarus Verilog 13.0 does not support unpacked structures.

`timescale 1ns/1ns

package test_continuous_assignment_to_package_variables_pkg;
  int whole;
  int list[2];
  logic [7:0] word;
  struct {
    int x;
    int y;
  } pair;
  struct packed {
    logic [3:0] hi;
    logic [3:0] lo;
  } halves;
endpackage

module test_continuous_assignment_to_package_variables;
  import test_continuous_assignment_to_package_variables_pkg::*;
  int n = 1;

  assign test_continuous_assignment_to_package_variables_pkg::whole = n;
  assign test_continuous_assignment_to_package_variables_pkg::list[0] = n + 1;
  assign list[1] = n + 2;
  assign test_continuous_assignment_to_package_variables_pkg::word[3:0] = 4'(n);
  assign word[7:4] = 4'(n + 3);
  assign pair.x = n + 4;
  assign test_continuous_assignment_to_package_variables_pkg::pair.y = n + 5;
  assign halves.hi = 4'(n + 6);
  assign halves.lo = 4'(n + 7);

  task show;
    $display("%0d, %0d %0d, %h, %0d %0d, %h", whole, list[0], list[1], word,
             pair.x, pair.y, halves);
  endtask

  initial begin
    #1 show;
    n = 5;
    #1 show;
  end
endmodule
