/*
:name: test_nonblocking_assignment_copies_class_handle
:description: A nonblocking assignment of a class handle copies the handle, not the object, to a variable, a class property and an array element, and does so in the NBA region (IEEE 1800-2023 Section 10.4.2)
:tags: ch10
:type: simulation
:lrm: 1800-2023 10.4.2 8.4 8.12
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_nonblocking_assignment_copies_class_handle.expected
*/
// IEEE 1800-2023 §8.12: an assignment of one class variable to another copies
// the handle, so both refer to one object (§8.4). §10.4.2: a nonblocking
// assignment updates its target in the NBA region. The three targets are still
// null right after the assignments. One time unit later each of them equals b,
// and a change of b.n is visible through all of them.
//
// Icarus Verilog 13.0 does not support these member paths. Verilator 5.054
// rejects the assignment to next as one to an automatic variable; §6.21
// forbids that for automatic variables and elements of dynamic arrays, not for
// class properties. With a blocking assignment to next, Verilator prints the
// other values as expected.

`timescale 1ns/1ns

module test_nonblocking_assignment_copies_class_handle;
  class node;
    int n;
    node next;
    task link(node other);
      next <= other;
    endtask
  endclass

  node a, b, shared, list[2];

  initial begin
    a = new;
    b = new;
    b.n = 5;
    shared <= b;
    list[1] <= b;
    a.link(b);
    $display("before %0d %0d %0d", shared == null, list[1] == null,
             a.next == null);
    #1 $display("same object %0d %0d %0d", shared == b, list[1] == b,
                a.next == b);
    b.n = 6;
    $display("n %0d %0d %0d", shared.n, list[1].n, a.next.n);
  end
endmodule
