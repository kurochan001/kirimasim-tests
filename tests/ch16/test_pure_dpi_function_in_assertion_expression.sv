/*
:name: test_pure_dpi_function_in_assertion_expression
:description: A pure imported DPI function can be called in a concurrent assertion, gets the sampled value of its argument and gives the same matches as a SystemVerilog function (IEEE 1800-2023 Section 16.6)
:tags: ch16
:type: simulation
:lrm: 1800-2023 16.6 16.5.1 35.5.2
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: import 1, function 1, failures 0
:dpi_c: @test_pure_dpi_function_in_assertion_expression.c
*/
// IEEE 1800-2023 §16.6: a function called in an assertion expression has no
// output, inout or ref argument, keeps no state and has no side effect. An
// imported function that is declared pure (§35.5.2) promises the same, so it
// can be called there like next(). The argument is the sampled value of v
// (§16.5.1): 3, 4 and 5 at the three edges. Both cover properties match once,
// at 15.
//
// Icarus Verilog 13.0 has no DPI.

`timescale 1ns/1ns

module test_pure_dpi_function_in_assertion_expression;
  import "DPI-C" pure function int vt_pure_assertion_next(input int value);

  logic clk = 0;
  int v = 3;
  int by_import = 0, by_function = 0, failures = 0;

  function automatic int next(int value);
    return value + 1;
  endfunction

  always @(posedge clk) v = v + 1;

  c_import: cover property (@(posedge clk) vt_pure_assertion_next(v) == 5)
    by_import++;
  c_function: cover property (@(posedge clk) next(v) == 5) by_function++;
  a_same: assert property (@(posedge clk) vt_pure_assertion_next(v) == next(v))
    else failures++;

  initial begin
    repeat (6) #5 clk = ~clk;   // rising edges at 5, 15 and 25
    #1 $display("import %0d, function %0d, failures %0d", by_import,
                by_function, failures);
  end
endmodule
