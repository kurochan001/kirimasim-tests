/*
:name: test_statement_after_event_or_wait_control_finishes_before_the_next
:description: A statement controlled by an event control or a wait finishes, including its own delays, event controls, loop and fork, before the next statement of the block runs; delay controls are the controls (IEEE 1800-2023 Sections 9.3.1 and 9.4)
:tags: ch9
:type: simulation
:lrm: 1800-2023 9.3.1 9.4 9.4.1 9.4.2 9.4.3 9.3.2 12.7.2 13.3 A.6.5
:oracle: spec iverilog@13.0 verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_statement_after_event_or_wait_control_finishes_before_the_next.expected
*/
// IEEE 1800-2023 A.6.5, §9.4.2, §9.4.3: an event control or a wait and the
// statement that follows it form one statement. §9.3.1: the statements of a
// sequential block run one after another, so the next statement starts only
// when that whole statement has finished, including any delay, event
// control, repeat loop (§12.7.2) or fork...join (§9.3.2) inside it. A task
// call finishes when the task body has (§13.3).
//
// clk rises at 5, 15, 25 and so on and falls at 10, 20 and so on. e is
// triggered at 3 and go is set at 13. Each procedure waits at a different
// time, so no two procedures print in the same time step:
//   @(e) #1 runs its statement at 4, and the next statement at 4;
//   @(posedge clk) @(negedge clk) runs at 10, and the next at 10;
//   wait (go) #1 runs at 14, and the next at 14;
//   #20 @(posedge clk) begin #1 ...; #1 ...; end runs at 26 and 27, and the
//   next at 27;
//   #30 @(posedge clk) repeat (2) #1 lets the next run at 37;
//   #40 @(posedge clk) fork #1 ... join runs the branch once at 46, and the
//   next at 46;
//   a task whose body is @(posedge clk) #1, called at 50, returns at 56.
// The controls are a delay after a delay (62) and an event control after a
// delay (65). A simulator that resumes the block when the event control or
// wait is satisfied prints the next statement too early.

`timescale 1ns/1ns
module test_statement_after_event_or_wait_control_finishes_before_the_next;
  bit clk;
  bit go;
  event e;

  always #5 clk = ~clk;

  initial begin
    #3 -> e;
    #10 go = 1'b1;
  end

  initial begin
    @(e) #1 $display("event, delay: statement at %0t", $time);
    $display("event, delay: next at %0t", $time);
  end

  initial begin
    @(posedge clk) @(negedge clk) $display("event, event: statement at %0t", $time);
    $display("event, event: next at %0t", $time);
  end

  initial begin
    wait (go) #1 $display("wait, delay: statement at %0t", $time);
    $display("wait, delay: next at %0t", $time);
  end

  initial begin
    #20 @(posedge clk) begin
      #1 $display("event, block: first at %0t", $time);
      #1 $display("event, block: second at %0t", $time);
    end
    $display("event, block: next at %0t", $time);
  end

  initial begin
    #30 @(posedge clk) repeat (2) #1;
    $display("event, repeat: next at %0t", $time);
  end

  initial begin
    #40 @(posedge clk) fork
      #1 $display("event, fork: branch at %0t", $time);
    join
    $display("event, fork: next at %0t", $time);
  end

  task automatic edge_then_delay;
    @(posedge clk) #1;
  endtask

  initial begin
    #50 edge_then_delay();
    $display("task: next at %0t", $time);
  end

  initial begin
    #60 #1 #1;
    $display("delay, delay: next at %0t", $time);
    #1 @(posedge clk) $display("delay, event: statement at %0t", $time);
    $display("delay, event: next at %0t", $time);
    #10 $finish;
  end
endmodule
