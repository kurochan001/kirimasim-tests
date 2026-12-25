/*
:name: test_inline_constraint_if_on_caller_variables
:description: The condition of if else, the left side of an implication, the body of foreach and a dist item in an inline constraint can read automatic variables of the caller (IEEE 1800-2023 Section 18.7)
:tags: ch18
:type: simulation
:lrm: 1800-2023 18.7 18.5.6 18.5.5 18.5.7.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_inline_constraint_if_on_caller_variables.expected
*/
// IEEE 1800-2023 §18.7: a name in an inline constraint is looked up first in
// the class of the object and then in the scope that contains the call. mode
// and base are not members of item, so they are the argument and the automatic
// variable of the task, wherever the constraint uses them: in the condition of
// if-else (§18.5.6), in an implication (§18.5.5), in the body of foreach
// (§18.5.7.1) and as a value of dist.
//
// Icarus Verilog 13.0 does not support constraints.

module test_inline_constraint_if_on_caller_variables;
  class item;
    rand int w;
    rand int list[3];
  endclass

  item p = new;

  task automatic run(int mode);
    int base = 10 * mode;
    int ok;

    ok = p.randomize() with { if (mode == 1) w == 4; else w == base; };
    $display("if %0d: %0d %0d", mode, ok, p.w);
    ok = p.randomize() with { (mode == 1) -> w == base + 5; w inside {[1:99]}; };
    $display("implication %0d: %0d %0d", mode, ok,
             mode == 1 ? p.w == 15 : p.w inside {[1:99]});
    ok = p.randomize() with { foreach (list[i]) list[i] == base + i; };
    $display("foreach %0d: %0d %0d %0d %0d", mode, ok, p.list[0], p.list[1],
             p.list[2]);
    ok = p.randomize() with { w dist {base := 1, base + 1 := 0}; };
    $display("dist %0d: %0d %0d", mode, ok, p.w);
  endtask

  initial begin
    run(1);
    run(2);
  end
endmodule
