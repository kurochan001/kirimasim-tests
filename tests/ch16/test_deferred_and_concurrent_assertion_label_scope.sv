/*
:name: test_deferred_and_concurrent_assertion_label_scope
:description: The label of a deferred or concurrent assertion is the last part of the name that %m prints in its action block, in a module, an interface and a checker (IEEE 1800-2023 Section 16.4)
:tags: ch16
:type: simulation
:lrm: 1800-2023 16.4 16.3 16.14 21.2.1.5
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_deferred_and_concurrent_assertion_label_scope.expected
*/
// IEEE 1800-2023 §16.3: the label of an immediate assertion creates a named
// block around it, and %m shows its name; deferred assertions (§16.4) are
// immediate assertions. §16.14: a concurrent assertion can be referenced by
// its hierarchical name, and one without a name creates no scope. §21.2.1.5:
// %m prints the hierarchical name of the labeled statement that invokes the
// system task. So each of the five labels ends the printed name, and the
// assertion without a label at 6 prints the name of the block. Each assertion
// runs in a time step of its own. test_immediate_assertion_label_scope checks
// simple assertions.
//
// Icarus Verilog 13.0 does not support concurrent assertions.

`timescale 1ns/1ns

interface label_scope_bus (input logic clk);
  p_bus: assert property (@(posedge clk) 0) else $display("%0d: %m", $time);
endinterface

checker label_scope_checker (logic clk);
  p_check: assert property (@(posedge clk) 0) else $display("%0d: %m", $time);
endchecker

module test_deferred_and_concurrent_assertion_label_scope;
  logic clk1 = 0, clk2 = 0, clk3 = 0, a = 1;

  label_scope_bus bus (clk1);
  label_scope_checker check (clk2);
  p_module: assert property (@(posedge clk3) 0) else $display("%0d: %m", $time);

  initial begin : body
    #1 clk1 = 1;
    #1 clk2 = 1;
    #1 clk3 = 1;
    #1 d_zero: assert #0 (!a) else $display("%0d: %m", $time);
    #1 d_final: assert final (!a) else $display("%0d: %m", $time);
    #1 assert #0 (!a) else $display("%0d: %m", $time);
  end
endmodule
