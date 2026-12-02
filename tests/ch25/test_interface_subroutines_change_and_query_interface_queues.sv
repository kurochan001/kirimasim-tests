/*
:name: test_interface_subroutines_change_and_query_interface_queues
:description: Tasks and functions of an interface change and query the interface's own queue with push_back, pop_front, insert, delete and size, and the module that calls them sees the queue they left
:tags: ch25
:type: simulation
:lrm: 1800-2023 25.7 7.10.2 7.10.2.1 7.10.2.2 7.10.2.3 7.10.2.4 7.10.2.7
:oracle: spec iverilog@13.0 verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_interface_subroutines_change_and_query_interface_queues.expected
*/
// IEEE 1800-2023 §25.7: the tasks and functions of an interface reach the
// interface's own variables by their simple names. The queue methods of
// §7.10.2 act on such a queue as on any other: size() counts the elements,
// push_back appends, insert places an element at an index, pop_front removes
// and returns the first element, and delete removes the element at an index.
// The module calls the subroutines through the instance name and reads the
// queue directly after each step, so a method whose result or whose change
// is lost inside the interface shows up in both views.

interface iface_queue_ops;
  int q [$];

  task add(input int value);
    q.push_back(value);
  endtask

  function int count();
    return q.size();
  endfunction

  function void put_at(input int index, input int value);
    q.insert(index, value);
  endfunction

  function int take();
    return q.pop_front();
  endfunction

  function void drop(input int index);
    q.delete(index);
  endfunction
endinterface

module test_interface_subroutines_change_and_query_interface_queues;
  iface_queue_ops u();

  initial begin
    u.add(3);
    u.add(4);
    u.add(5);
    $display("after push_back: count=%0d direct=%0d [2]=%0d", u.count(), u.q.size(), u.q[2]);
    u.put_at(1, 9);
    $display("after insert: count=%0d [1]=%0d [2]=%0d", u.count(), u.q[1], u.q[2]);
    $display("take=%0d count=%0d [0]=%0d", u.take(), u.count(), u.q[0]);
    u.drop(1);
    $display("after delete: count=%0d [0]=%0d [1]=%0d", u.count(), u.q[0], u.q[1]);
  end
endmodule
