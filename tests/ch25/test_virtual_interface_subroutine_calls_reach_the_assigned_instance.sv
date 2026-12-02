/*
:name: test_virtual_interface_subroutine_calls_reach_the_assigned_instance
:description: A task, a void function and a function with a result of an interface, called through a virtual interface variable, act on the instance the variable holds, and after the variable is assigned another instance they act on that one
:tags: ch25
:type: simulation
:lrm: 1800-2023 25.9 25.7
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_virtual_interface_subroutine_calls_reach_the_assigned_instance.expected
*/
// IEEE 1800-2023 §25.9: a virtual interface variable represents an interface
// instance; a name selected through it, including a task or function of the
// interface (§25.7), is the name in the instance it holds. Here v first holds
// first and then second. The task put and the void function set, called
// through v, write the variable x of the instance v holds; get, called through
// v, returns it. Direct writes and calls on the instances are the controls:
// a call through v must see what a direct call on the same instance wrote,
// and must not touch the other instance.

interface vif_calls_bus;
  logic [7:0] x = 8'h11;

  task put(input logic [7:0] value);
    x = value;
  endtask

  function void set(input logic [7:0] value);
    x = value;
  endfunction

  function logic [7:0] get();
    return x;
  endfunction
endinterface

module test_virtual_interface_subroutine_calls_reach_the_assigned_instance;
  vif_calls_bus first();
  vif_calls_bus second();
  virtual vif_calls_bus v;

  initial begin
    v = first;
    v.put(8'h5a);
    $display("task through v: first=%h second=%h", first.x, second.x);
    v.set(8'h6b);
    $display("function through v: first=%h second=%h", first.x, second.x);
    first.put(8'h7c);
    $display("direct task, read through v: %h %h", v.x, v.get());
    v = second;
    v.put(8'h2d);
    $display("after reassignment: first=%h second=%h get=%h", first.x, second.x, v.get());
  end
endmodule
