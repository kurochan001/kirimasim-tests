/*
:name: test_static_locals_of_automatic_functions_keep_containers_between_calls
:description: A variable declared static in an automatic function or task has one copy whose initializer is applied once, so a queue, a dynamic array and a string with initializers keep what each call changed, like an initialized int
:tags: ch6
:type: simulation
:lrm: 1800-2023 6.21 6.8 13.3.2 13.4.2 7.5 7.10
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_static_locals_of_automatic_functions_keep_containers_between_calls.expected
*/
// IEEE 1800-2023 §6.21: a variable declared static in an automatic task or
// function has a single copy for all calls, and §6.8 applies its initializer
// once, before any procedure runs, not at each call. Each call below appends
// to a queue, grows a dynamic array, extends a string and counts in an int,
// all declared static with initializers in automatic subroutines. Three calls
// must see the growth of the earlier calls. An automatic local of the same
// function, with the same initializer, is the control: it starts again on
// every call (§13.4.2).

module test_static_locals_of_automatic_functions_keep_containers_between_calls;
  function automatic string step();
    static int q [$] = {1, 2, 3};
    static int d [] = '{7};
    static string s = "a";
    static int n = 10;
    automatic int fresh [$] = {1, 2, 3};
    q.push_back(4);
    d = new[d.size() + 1](d);
    s = {s, "b"};
    n++;
    fresh.push_back(4);
    return $sformatf("q=%0d d=%0d s=%s n=%0d fresh=%0d", q.size(), d.size(), s, n, fresh.size());
  endfunction

  task automatic count(output int size);
    static int tq [$] = {5};
    tq.push_front(6);
    size = tq.size();
  endtask

  initial begin
    int size;
    $display("first: %s", step());
    $display("second: %s", step());
    $display("third: %s", step());
    count(size);
    $write("task: %0d", size);
    count(size);
    $display(" %0d", size);
  end
endmodule
