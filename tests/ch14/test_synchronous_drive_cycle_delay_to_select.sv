/*
:name: test_synchronous_drive_cycle_delay_to_select
:description: A synchronous drive with a cycle delay can target one bit or a part of a clockvar and changes only those bits, in the cycle in which a drive of a whole clockvar matures (IEEE 1800-2023 Section 14.16)
:tags: ch14
:type: simulation
:lrm: 1800-2023 14.16 14.11 11.5.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_synchronous_drive_cycle_delay_to_select.expected
*/
// IEEE 1800-2023 §14.16: the target of a synchronous drive is a clockvar with
// an optional select, and ## before the value delays the drive by clocking
// events. The statements run at the rising edge at 5, so the drive with ##1
// matures at 15 and those with ##2 at 25. The drives of a bit and of a part
// change only the selected bits of r (§11.5.1); bit 0 keeps its initial value
// 1. The signal whole is the control.
//
// Icarus Verilog 13.0 does not support clocking blocks.

`timescale 1ns/1ns

module test_synchronous_drive_cycle_delay_to_select;
  logic clk = 0;
  logic [4:0] r = 5'b00001;
  logic [4:0] whole = 5'b00001;

  default clocking cb @(posedge clk);
    output r, whole;
  endclocking

  always #5 clk = ~clk;   // rising edges at 5, 15, 25, ...

  initial begin
    @(cb);
    cb.r[1] <= ##2 1'b1;
    cb.r[4:3] <= ##1 2'b10;
    cb.whole <= ##2 5'b00010;
    #1 repeat (3) begin
      $display("%0d: %b %b", $time, r, whole);
      #10;
    end
    $finish;
  end
endmodule
