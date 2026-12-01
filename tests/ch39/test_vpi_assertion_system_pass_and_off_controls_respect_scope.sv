/*
:name: test_vpi_assertion_system_pass_and_off_controls_respect_scope
:description: Assertion system pass-action and off/on controls given a scope act only on the assertions of that scope, and a null handle acts on all
:tags: ch39
:type: simulation
:lrm: 1800-2023 39.5.1
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_vpi_assertion_system_pass_and_off_controls_respect_scope.expected
:vpi_c: @test_vpi_assertion_system_pass_and_off_controls_respect_scope.c
*/
// IEEE 1800-2023 §39.5.1: vpi_control() with an assertion system control
// takes "a second handle argument that is a vpiHandle for a scope. A NULL
// handle signifies that the control applies to all assertions regardless of
// scope." vpiAssertionSysDisablePassAction and vpiAssertionSysEnablePassAction
// switch the pass actions, and vpiAssertionSysOff stops new attempts until
// vpiAssertionSysOn. Each instance of scope_leaf has an assertion that always
// passes and one that always fails, and counts their action blocks. The C
// code gives the scope test.left to the first four controls and NULL to the
// last one, so the instance right is the control of the first four: it counts
// a pass and a failure at every clock edge until the global pass-action
// disable at 38. The counts are printed one time unit after each edge, as
// left passes/failures and right passes/failures. The ch39 fail-action test
// checks the scope of the fail-action controls.

`timescale 1ns/1ns

module scope_leaf(input bit clk, output int passes, output int failures);
  initial begin
    passes = 0;
    failures = 0;
  end
  always_passes: assert property (@(posedge clk) 1'b1) passes++;
  always_fails: assert property (@(posedge clk) 1'b0) else failures++;
endmodule

module test_vpi_assertion_system_pass_and_off_controls_respect_scope;
  bit clk;
  int left_passes, left_failures, right_passes, right_failures;
  scope_leaf left(clk, left_passes, left_failures);
  scope_leaf right(clk, right_passes, right_failures);

  task automatic show(input string label);
    $display("%s: left=%0d/%0d right=%0d/%0d", label, left_passes, left_failures,
             right_passes, right_failures);
  endtask

  initial begin
    #1 $vt_scoped_control(0);
    #4 clk = 1;
    #1 show("pass actions off in left");
    #2 $vt_scoped_control(1);
    #2 clk = 0;
    #5 clk = 1;
    #1 show("pass actions on in left");
    #2 $vt_scoped_control(2);
    #2 clk = 0;
    #5 clk = 1;
    #1 show("left off");
    #2 $vt_scoped_control(3);
    #2 clk = 0;
    #5 clk = 1;
    #1 show("left on");
    #2 $vt_scoped_control(4);
    #2 clk = 0;
    #5 clk = 1;
    #1 show("pass actions off everywhere");
    $finish;
  end
endmodule
