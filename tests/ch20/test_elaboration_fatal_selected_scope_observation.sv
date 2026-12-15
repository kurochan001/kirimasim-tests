/*
:name: test_elaboration_fatal_selected_scope_observation
:description: A selected elaboration fatal prevents the initial block from running
:tags: ch20
:type: simulation
:lrm: 1800-2023 20.10.1
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: nonzero
:expected_stdout: @test_elaboration_fatal_reports_logical_location_and_blocks_simulation.expected
:expected_stderr_regex: test_elaboration_fatal_selected_scope_observation\.sv:18:(?:\d+:)?[^\n]*(?i:fatal)[^\n]*ELAB_FATAL_LIMIT
*/
// Require the selected branch's fatal before any simulation output.
module severity_fatal_cell #(parameter bit ENABLED = 1);
  if (ENABLED) begin : selected
    $fatal(0, "ELAB_FATAL_LIMIT");
  end else begin : dormant
    $fatal(0, "ELAB_DORMANT");
  end
endmodule

module test_elaboration_fatal_selected_scope_observation;
  severity_fatal_cell selected_instance();
  initial $display("SIMULATION_STARTED");
endmodule
