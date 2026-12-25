/*
:name: test_disable_task_waiting_for_mailbox_semaphore_process
:description: disable ends a task that is blocked in mailbox get, semaphore get or process await, its caller goes on, and a later message or key is not taken by the ended task (IEEE 1800-2023 Section 9.6.2)
:tags: ch9
:type: simulation
:lrm: 1800-2023 9.6.2 15.3.3 15.4.5 9.7
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_disable_task_waiting_for_mailbox_semaphore_process.expected
*/
// IEEE 1800-2023 §9.6.2: disabling a task ends its activity, and the statement
// after the call is executed next. That holds also while the task is blocked:
// in get() of a mailbox (§15.4.5) or a semaphore (§15.3.3), or in await() of a
// process (§9.7). The three tasks are ended at 5, 6 and 7. The activity that
// waited is gone, so the message and the key that arrive at 8 stay there.
//
// Icarus Verilog 13.0 does not support the classes mailbox, semaphore and
// process.

`timescale 1ns/1ns

module test_disable_task_waiting_for_mailbox_semaphore_process;
  mailbox #(int) messages = new;
  semaphore keys = new(0);
  process sleeper;
  event never;

  task wait_message;
    int m;
    messages.get(m);
    $display("wrong: got message %0d", m);
  endtask

  task wait_key;
    keys.get(1);
    $display("wrong: got a key");
  endtask

  task wait_process;
    #1 sleeper.await();
    $display("wrong: the process ended");
  endtask

  initial begin
    sleeper = process::self();
    @never;
  end

  initial begin wait_message; $display("%0d: after wait_message", $time); end
  initial begin wait_key; $display("%0d: after wait_key", $time); end
  initial begin wait_process; $display("%0d: after wait_process", $time); end

  initial begin
    #5 disable wait_message;
    #1 disable wait_key;
    #1 disable wait_process;
    #1 messages.put(3);
    keys.put(1);
    #1 $display("%0d: %0d message, key %0d", $time, messages.num(),
                keys.try_get(1));
    $finish;
  end
endmodule
