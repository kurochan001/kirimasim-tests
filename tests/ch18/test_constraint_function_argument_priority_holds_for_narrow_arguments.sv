/*
:name: test_constraint_function_argument_priority_holds_for_narrow_arguments
:description: A random variable passed to a function in a constraint is solved first even when it has only a few values, so it is drawn over all of them and randomize fails whenever the lower constraints reject the drawn value
:tags: ch18
:type: simulation
:lrm: 1800-2023 18.5.11 18.4.1
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_constraint_function_argument_priority_holds_for_narrow_arguments.expected
*/
// IEEE 1800-2023 §18.5.11: random variables passed as function arguments have
// a higher priority than the variables that use the function result. The
// constraints that use only higher-priority variables are solved first,
// "without considering lower priority constraints at all", and the
// higher-priority values are then state values for the rest. Here no
// constraint uses only y, so y is drawn uniformly over all its values
// (§18.4.1), and the call fails whenever y is not 0,
// because x == idf(y) and x == 0 then conflict. A solver that chooses y with
// the lower constraints in view picks 0 and never fails; the width of y must
// not change that. Each width runs 128 calls. The bounds are far below the
// expected failure rate 1 - 2^-w (64, 96 and 120 failures for widths 1, 2
// and 4): a correct solver misses one with a probability below 1e-8. A
// successful call must have y == 0. The control joint has no function, so x
// and y are solved together and no call fails.

class narrow_argument #(int W = 1);
  rand bit [W-1:0] x, y;

  function automatic bit [W-1:0] idf(bit [W-1:0] value);
    return value;
  endfunction

  constraint lower { x == idf(y); x == 0; }
endclass

class joint_choice;
  rand bit [1:0] x, y;
  constraint lower { x == y; x == 0; }
endclass

module test_constraint_function_argument_priority_holds_for_narrow_arguments;
  narrow_argument #(1) one = new;
  narrow_argument #(2) two = new;
  narrow_argument #(4) four = new;
  joint_choice joint = new;

  initial begin
    int failures[3];
    automatic int bad = 0;
    automatic int joint_failures = 0;

    repeat (128) begin
      if (!one.randomize()) failures[0]++;
      else if (one.y != 0 || one.x != 0) bad++;
      if (!two.randomize()) failures[1]++;
      else if (two.y != 0 || two.x != 0) bad++;
      if (!four.randomize()) failures[2]++;
      else if (four.y != 0 || four.x != 0) bad++;
      if (!joint.randomize()) joint_failures++;
      else if (joint.y != 0 || joint.x != 0) bad++;
    end
    $display("width 1: at least 32 of 128 calls fail %b", failures[0] >= 32);
    $display("width 2: at least 64 of 128 calls fail %b", failures[1] >= 64);
    $display("width 4: at least 96 of 128 calls fail %b", failures[2] >= 96);
    $display("joint control failures %0d, bad solutions %0d", joint_failures, bad);
  end
endmodule
