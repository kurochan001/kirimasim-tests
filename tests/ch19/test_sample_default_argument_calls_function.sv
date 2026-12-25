/*
:name: test_sample_default_argument_calls_function
:description: The default value of an argument of sample can call a function of the module, once for each call of sample that omits the argument (IEEE 1800-2023 Section 19.8.1)
:tags: ch19
:type: simulation
:lrm: 1800-2023 19.8.1 13.5.3
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_sample_default_argument_calls_function.expected
*/
// IEEE 1800-2023 §19.8.1: the overridden sample method is declared with a
// formal argument list, so its arguments can have defaults. §13.5.3: a default
// is evaluated in the scope that contains the declaration, at each call that
// omits the argument, and not at a call that gives it. next_level() is a
// function of the module. The first and the third call sample the levels 1 and
// 2 from it, the second gives 4, so three of the four bins are covered after
// two calls.
//
// Icarus Verilog 13.0 does not support covergroups, and Verilator 5.054 stops
// with an internal error on the default value, so the expected output follows
// the cited clauses.

module test_sample_default_argument_calls_function;
  int calls = 0;

  function automatic int next_level();
    calls++;
    return calls;
  endfunction

  covergroup cg with function sample(int kind, int level = next_level());
    c_kind: coverpoint kind { bins b[] = {1, 2}; }
    c_level: coverpoint level { bins b[] = {[1:4]}; }
  endgroup

  cg g = new;
  int covered, total;

  initial begin
    g.sample(1);
    g.sample(2, 4);
    g.sample(2);
    void'(g.c_level.get_inst_coverage(covered, total));
    $display("%0d calls, level %0d of %0d", calls, covered, total);
    $display("kind %0.0f", g.c_kind.get_inst_coverage());
  end
endmodule
