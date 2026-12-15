/*
:name: test_checker_explicit_binding_takes_precedence_over_wildcard
:description: An explicit checker input overrides a wildcard while an omitted input takes the default
:tags: ch17
:type: simulation
:lrm: 1800-2023 17.2 17.3 16.8 23.3.2.4 A.4.1.4
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_checker_explicit_binding_takes_precedence_over_wildcard.expected
*/
// At the three clock edges gate is 0, 0, 1. The explicit complement
// matches twice. Both connections to gate match once. Omitting the port
// without a wildcard uses the default on all three edges. An explicit
// empty .gate() would depend on how 17.2 and 17.3 apply 23.3.2.2.
package checker_binding_observations;
  int hits[4];
endpackage

checker checker_binding_monitor(input bit clk, input bit gate = 1, input int slot = 0);
  observed: cover property (@(posedge clk) 1'b1)
    if (gate) checker_binding_observations::hits[slot]++;
endchecker

module test_checker_explicit_binding_takes_precedence_over_wildcard;
  bit clk = 0, gate = 0;
  checker_binding_monitor explicit_binding(
      .*, (* keep = 1 *) .gate(!gate), .slot(0));
  checker_binding_monitor wildcard_binding(.slot(1), .*);
  checker_binding_monitor written_binding(.clk(clk), .gate(gate), .slot(2));
  checker_binding_monitor default_binding(.clk(clk), .slot(3));

  initial begin
    #5 clk = 1;
    #1 clk = 0;
    #4 clk = 1;
    #1 clk = 0;
    gate = 1;
    #4 clk = 1;
    #1 $display("explicit=%0d wildcard=%0d written=%0d default=%0d",
                checker_binding_observations::hits[0],
                checker_binding_observations::hits[1],
                checker_binding_observations::hits[2],
                checker_binding_observations::hits[3]);
  end
endmodule
