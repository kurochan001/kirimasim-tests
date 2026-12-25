/*
:name: test_constraint_inside_state_variables
:description: The set of inside in a constraint can hold state variables, an expression of them and a queue, whose current values are legal choices (IEEE 1800-2023 Section 18.3)
:tags: ch18
:type: simulation
:lrm: 1800-2023 18.3 11.4.13
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_constraint_inside_state_variables.expected
*/
// IEEE 1800-2023 §18.3: a constraint can read state variables, and their
// values at the time of the call count. The set of inside (§11.4.13) here
// holds the state variable w, the expression w + 1 and the queue q, whose
// elements are members of the set. A second constraint on each random variable
// leaves one value. With w equal to 3 no value is left for single, so the last
// call fails, returns 0 and keeps all three variables.
//
// Icarus Verilog 13.0 does not support constraints.

module test_constraint_inside_state_variables;
  class item;
    rand int single, sum, element;
    int w = 7;
    int q[$] = '{50, 51};
    constraint c_single { single inside {w, 3}; single != 3; }
    constraint c_sum { sum inside {w + 1, 3}; sum > 3; }
    constraint c_element { element inside {3, q}; element > 50; }
  endclass

  item p = new;
  int ok;

  initial begin
    ok = p.randomize();
    $display("%0d: %0d %0d %0d", ok, p.single, p.sum, p.element);
    p.w = 20;
    p.q = '{8, 90};
    ok = p.randomize();
    $display("%0d: %0d %0d %0d", ok, p.single, p.sum, p.element);
    p.w = 3;
    ok = p.randomize();
    $display("%0d: %0d %0d %0d", ok, p.single, p.sum, p.element);
  end
endmodule
