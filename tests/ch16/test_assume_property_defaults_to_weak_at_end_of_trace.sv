/*
:name: test_assume_property_defaults_to_weak_at_end_of_trace
:description: An unfinished weak or strong assumption runs no action statement at the end of the run: the strong obligation is pending, not failed
:tags: ch16
:type: simulation
:lrm: 1800-2023 16.12.2 16.12.21 16.14.2 F.5.3.2
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_assume_property_defaults_to_weak_at_end_of_trace.expected
*/
// IEEE 1800-2023 §16.12.2: in assume property an unqualified sequence is
// weak; strong(...) makes it strong. The weak evaluation Holds at the end
// and the strong one is Pending.
// §16.12.21 and Annex F.5.3.2: on a finite trace, an evaluation with no bad
// state and unmet obligations is Pending, and one with no bad state and all
// obligations met Holds; neither is a failure. The fail statements of an
// assertion run when its property is evaluated to be false, and the pass
// statements when it is evaluated to be true (§16.14.1, §16.14.2); the pass
// statement of a cover runs in the time step in which an attempt succeeds
// (§16.14.3). Here start is 1 and done stays 0, the only clock tick is at
// 5 and the run ends at 7, so completion = start ##[1:$] done never
// matches and never becomes impossible: every attempt is still running at
// the end and no action statement runs. A tool can report pending
// obligations in its own messages, which are not compared. The default
// strength of §16.12.2 cannot be told apart by the action statements of a
// finite run. Until 2026-12-05 the test required an action statement at the
// end of the run (Issue #132).
`timescale 1ns/1ns
module test_assume_property_defaults_to_weak_at_end_of_trace;
  bit clk, start, done;
  always #5 clk = ~clk;

  sequence completion;
    start ##[1:$] done;
  endsequence

  assume property (@(posedge clk) completion)
    $display("implicit completed");
  else
    $display("implicit failed");

  assume property (@(posedge clk) strong(completion))
    $display("strong completed");
  else
    $display("strong assumption failed");

  initial begin
    start = 1;
    done = 0;
    #7 $display("end of run at %0t", $time);
    $finish;
  end
endmodule
