/*
:name: test_illegal_virtual_interface_component_in_always_latch
:description: An always_latch sensitivity list cannot include a component read through a virtual interface
:tags: ch25
:type: elaboration
:lrm: 1800-2023 25.9 9.2.2.2.1 9.2.2.3
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:should_fail_because: the implicit sensitivity of always_latch includes selected.payload through a virtual interface
:expected_stderr_regex: test_illegal_virtual_interface_component_in_always_latch\.sv:25:(?:\d+:)?[^\n]*(?i:(?:sensitivity|always_latch)[^\n]*virtual interface|virtual interface[^\n]*(?:sensitivity|always_latch))
*/
interface latch_sensitivity_bus;
  int payload;
endinterface

module test_illegal_virtual_interface_component_in_always_latch;
  latch_sensitivity_bus bus();
  virtual latch_sensitivity_bus selected = bus;
  bit gate;
  int observed;

  // §9.2.2.3 infers sensitivity to selected.payload, restricted by §25.9.
  always_latch if (gate) observed = selected.payload;

  initial begin
    #1 bus.payload = 47;
    gate = 1;
    #1 $display("observed=%0d", observed);
    $finish(0);
  end
endmodule
