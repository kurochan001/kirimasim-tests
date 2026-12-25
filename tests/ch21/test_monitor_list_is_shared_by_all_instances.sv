/*
:name: test_monitor_list_is_shared_by_all_instances
:description: A $monitor in another module instance replaces the active one, and $monitoroff and $monitoron of a third module act on it (IEEE 1800-2023 Section 21.2.3)
:tags: ch21
:type: simulation
:lrm: 1800-2023 21.2.3
:oracle: spec iverilog@13.0 verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_monitor_list_is_shared_by_all_instances.expected
*/
// IEEE 1800-2023 §21.2.3: only one $monitor display list can be active at a
// time in the whole simulation; a new $monitor replaces it, from whichever
// module it is called. $monitoroff and $monitoron switch the active list off
// and on, and $monitoron displays the values immediately. The list of instance
// a ends at 20, so the change of a.n at 25 displays nothing.

`timescale 1ns/1ns

module monitor_owner #(parameter int ID = 1, parameter int START = 10);
  int n = 0;
  initial #START $monitor("%0d: instance %0d, n %0d", $time, ID, n);
endmodule

module test_monitor_list_is_shared_by_all_instances;
  monitor_owner #(1, 10) a ();
  monitor_owner #(2, 20) b ();

  initial begin
    #12 a.n = 1;
    #13 a.n = 2;   // 25: the list of a is no longer active
    #1 b.n = 3;    // 26
    #1 $monitoroff;
    #1 b.n = 4;    // 28: not displayed
    #2 $monitoron; // 30: displays at once
    #1 b.n = 5;
    #1 $finish;
  end
endmodule
