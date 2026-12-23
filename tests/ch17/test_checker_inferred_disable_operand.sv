/*
:name: test_checker_inferred_disable_operand
:description: A checker formal that defaults to $inferred_disable stands for the default disable condition also where it is an operand in the assertions of the checker, as in !reset throughout (IEEE 1800-2023 Section 17.4)
:tags: ch17
:type: simulation
:lrm: 1800-2023 17.4 17.3 16.14.7 16.15 16.9.9 14.12
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_checker_inferred_disable_operand.expected
*/
// IEEE 1800-2023 §17.4: a context value function may be the default of a
// checker formal. The example there uses the inferred reset as an operand:
// cover property (@clock !reset throughout !test_sig ##1 test_sig). The call
// of $inferred_disable is replaced by the condition of the default disable iff
// at the instance (§16.14.7), so reset is rst in both statements of c_inferred.
// a_request has its own disable iff (1'b0), so it is evaluated during reset.
//
// The rising edges of clk are at 5, 15, ..., 75, and the inputs change between
// them, at 10, 20 and so on. Four transfers start with req at 5, 25, 45 and 65
// and end with done one edge later. rst is 1 at 25, 35 and 55. So one request
// (25) comes during reset, and two transfers (5 to 15 and 65 to 75) complete
// without a reset at either edge. c_explicit passes the clock and rst and has
// to count the same. A tool that reads the inferred reset as 0 counts no
// request in reset and four transfers for c_inferred.
//
// The action blocks assign checker variables, as the example in §17.3 does.
//
// The expected output follows the cited clauses: Icarus Verilog 13.0 and
// kirimasim 0.7.1 do not support checker instances, and Verilator 5.054 does
// not support defaults of checker formals.

`timescale 1ns/1ns

checker transfer_rules(logic req, logic done,
                       event clock = $inferred_clock,
                       logic reset = $inferred_disable,
                       output int in_reset, output int complete);
  int requests = 0;
  int transfers = 0;

  a_request: assert property (@clock disable iff (1'b0) req |-> !reset)
    else requests++;
  c_transfer: cover property (@clock !reset throughout req ##1 done)
    transfers++;

  assign in_reset = requests;
  assign complete = transfers;
endchecker

module test_checker_inferred_disable_operand;
  localparam bit [0:7] REQ  = 8'b1010_1010;
  localparam bit [0:7] DONE = 8'b0101_0101;
  localparam bit [0:7] RST  = 8'b0011_0100;

  logic clk = 0, rst = 0, req = 0, done = 0;
  int inferred_requests, inferred_transfers;
  int explicit_requests, explicit_transfers;

  default clocking @(posedge clk); endclocking
  default disable iff (rst);

  transfer_rules c_inferred(.req(req), .done(done),
                            .in_reset(inferred_requests),
                            .complete(inferred_transfers));
  transfer_rules c_explicit(.req(req), .done(done),
                            .clock(posedge clk), .reset(rst),
                            .in_reset(explicit_requests),
                            .complete(explicit_transfers));

  always #5 clk = ~clk;

  initial begin
    for (int i = 0; i < 8; i++) begin
      req = REQ[i];
      done = DONE[i];
      rst = RST[i];
      #10;
    end
    $display("inferred: %0d request in reset, %0d transfers",
             inferred_requests, inferred_transfers);
    $display("explicit: %0d request in reset, %0d transfers",
             explicit_requests, explicit_transfers);
    $finish;
  end
endmodule
