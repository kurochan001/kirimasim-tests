/*
:name: test_property_formal_cast_sum_width
:description: A typed property argument sizes a sum and stops the enclosing comparison from resizing it (IEEE 1800-2023 Section 16.12.18)
:tags: ch16
:type: simulation
:lrm: 1800-2023 16.12.18 16.8.1 10.8 11.8.2 6.24.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_property_formal_cast_sum_width.expected
*/
// IEEE 1800-2023 §16.8.1 and §16.12.18 require conversion of a non-lvalue
// actual to the formal type before substitution. The two-bit cast supplies
// context for 1 + 1, while the one-bit cast prevents comparison with a wider
// operand from changing that sum (§10.8, §11.8.2, §6.24.1). Inside a
// concatenation the untyped sum takes its own width. An explicit cast at the
// call provides a control. Read the four action flags a tick after the only
// clock edge.
// Icarus Verilog 13.0 lacks support for these concurrent assertions.

module test_property_formal_cast_sum_width;
  bit clk;
  logic a = 1, b = 1;
  typedef logic [1:0] pair_t;
  bit wide_ok, narrow_ok, untyped_ok, cast_ok;

  property wide(logic [1:0] x);
    {1'b0, x} == 3'd2;
  endproperty
  property narrow(logic x);
    x == 2'd0;
  endproperty
  property plain(untyped x);
    {1'b0, x} == 2'd0;
  endproperty

  assert property (@(posedge clk) wide(a + b)) wide_ok = 1; else wide_ok = 0;
  assert property (@(posedge clk) narrow(a + b)) narrow_ok = 1; else narrow_ok = 0;
  assert property (@(posedge clk) plain(a + b)) untyped_ok = 1; else untyped_ok = 0;
  assert property (@(posedge clk) wide(pair_t'(a + b))) cast_ok = 1; else cast_ok = 0;

  initial begin
    #1 clk = 1;
    #1 $display("wide=%b narrow=%b untyped=%b cast=%b", wide_ok, narrow_ok, untyped_ok, cast_ok);
  end
endmodule
