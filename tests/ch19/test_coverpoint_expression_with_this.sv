/*
:name: test_coverpoint_expression_with_this
:description: A coverpoint of an embedded covergroup can name a class property with this, which reads the object of the covergroup (IEEE 1800-2023 Section 19.4)
:tags: ch19
:type: simulation
:lrm: 1800-2023 19.4 8.11
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_coverpoint_expression_with_this.expected
*/
// IEEE 1800-2023 §19.4: a covergroup declared in a class can cover the
// properties of its class. §8.11: this refers to the current object. Its place
// is in class scope, and the expressions of an embedded covergroup are there,
// so this.v is the same variable as v. Each object has its own covergroup: a
// samples 2, and b samples 0 and 1. A coverpoint of 2 bits has four automatic
// bins.
//
// Icarus Verilog 13.0 does not support covergroups.

module test_coverpoint_expression_with_this;
  class item;
    bit [1:0] v;
    covergroup cg;
      c_plain: coverpoint v;
      c_this: coverpoint this.v;
      c_expression: coverpoint this.v + 2'd1 { bins three = {3}; }
    endgroup
    function new(bit [1:0] v);
      this.v = v;
      cg = new;
    endfunction
  endclass

  item a, b;

  initial begin
    a = new(2);
    b = new(0);
    a.cg.sample();
    b.cg.sample();
    b.v = 1;
    b.cg.sample();
    $display("a %0.0f %0.0f %0.0f", a.cg.c_plain.get_inst_coverage(),
             a.cg.c_this.get_inst_coverage(),
             a.cg.c_expression.get_inst_coverage());
    $display("b %0.0f %0.0f %0.0f", b.cg.c_plain.get_inst_coverage(),
             b.cg.c_this.get_inst_coverage(),
             b.cg.c_expression.get_inst_coverage());
  end
endmodule
