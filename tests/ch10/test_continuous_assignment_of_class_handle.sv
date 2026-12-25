/*
:name: test_continuous_assignment_of_class_handle
:description: A continuous assignment and a port of a class type follow the handle when the source variable gets another object, and do not copy the object (IEEE 1800-2023 Section 10.3.2)
:tags: ch10
:type: simulation
:lrm: 1800-2023 10.3.2 8.4 23.3.3.2
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_continuous_assignment_of_class_handle.expected
*/
// IEEE 1800-2023 §10.3.2: a continuous assignment evaluates its right-hand
// side again when it changes, and assigns the new value. A class variable
// holds a handle (§8.4), so writing another handle is such a change. A
// variable port can have any type, and it is connected like a continuous
// assignment (§23.3.3.2). Both copies refer to the object of current each
// time, and k of b is read through them without another assignment.
//
// Icarus Verilog 13.0 does not support ports of a class type.

`timescale 1ns/1ns

package test_continuous_assignment_of_class_handle_pkg;
  class item;
    int k;
    function new(int k);
      this.k = k;
    endfunction
  endclass
endpackage

import test_continuous_assignment_of_class_handle_pkg::*;

module class_handle_reader (input var item in, output item out);
  assign out = in;
endmodule

module test_continuous_assignment_of_class_handle;
  item a, b, current, assigned, through_ports;

  assign assigned = current;
  class_handle_reader u (.in(current), .out(through_ports));

  initial begin
    a = new(1);
    b = new(2);
    #1 $display("null %0d %0d", assigned == null, through_ports == null);
    current = a;
    #1 $display("a %0d %0d", assigned == a, through_ports == a);
    current = b;
    #1 $display("b %0d %0d", assigned == b, through_ports == b);
    b.k = 7;
    $display("k %0d %0d", assigned.k, through_ports.k);
  end
endmodule
