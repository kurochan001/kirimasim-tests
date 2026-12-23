/*
:name: test_inferred_disable_property_operand
:description: A property formal that defaults to $inferred_disable stands for the default disable condition also where it is an operand of the property expression, not only in a disable iff (IEEE 1800-2023 Section 16.14.7)
:tags: ch16
:type: simulation
:lrm: 1800-2023 16.14.7 16.15 16.12.7 14.12
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_inferred_disable_property_operand.expected
*/
// IEEE 1800-2023 §16.14.7: the call of $inferred_disable is replaced by the
// inferred expression, as determined where the property is instantiated, and
// the inferred disable condition is that of the default disable iff whose
// scope includes the call. So the formal r of a_inferred is rst, wherever the
// property uses it. Here r is an operand: a request is not allowed while r is
// 1. The property has its own disable iff (1'b0), which takes the place of the
// default disable iff (§16.15), so the attempts are evaluated during reset.
//
// The rising edges of clk are at 5, 15, 25, 35, 45 and 55, and the inputs
// change at 10, 20 and so on. req is 1 at all of them except 25, and rst is 1
// at 15, 25 and 45. So the property fails at 15 and 45, for a_inferred as for
// a_explicit, which passes rst. A tool that reads r as 0 reports no failure
// for a_inferred.
//
// Icarus Verilog 13.0 does not support default disable iff, Verilator 5.054
// defaults of property formals, and kirimasim 0.7.1 this use of the default,
// so the expected output follows the cited clauses.

`timescale 1ns/1ns

module test_inferred_disable_property_operand;
  localparam bit [0:5] REQ = 6'b110111;
  localparam bit [0:5] RST = 6'b011010;

  logic clk = 0, rst = 0, req = 0;
  string inferred_at = "", explicit_at = "";

  default clocking @(posedge clk); endclocking
  default disable iff (rst);

  property no_request_in_reset(q, r = $inferred_disable);
    disable iff (1'b0) q |-> !r;
  endproperty

  a_inferred: assert property (no_request_in_reset(req))
    else inferred_at = {inferred_at, $sformatf(" %0d", $time)};
  a_explicit: assert property (no_request_in_reset(req, rst))
    else explicit_at = {explicit_at, $sformatf(" %0d", $time)};

  always #5 clk = ~clk;

  initial begin
    for (int i = 0; i < 6; i++) begin
      req = REQ[i];
      rst = RST[i];
      #10;
    end
    $display("inferred: failures at%s", inferred_at);
    $display("explicit: failures at%s", explicit_at);
    $finish;
  end
endmodule
