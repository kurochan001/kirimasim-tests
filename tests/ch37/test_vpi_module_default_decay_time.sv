/*
:name: test_vpi_module_default_decay_time
:description: vpiDefDecayTime gives the default decay time of each module, here the value of the optional directive `default_decay_time in effect at the module (IEEE 1800-2023 Section 37.5, Annex E.2)
:tags: ch37
:type: simulation
:lrm: 1800-2023 37.5
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:vpi_c: @test_vpi_module_default_decay_time.c
:expected_stdout: @test_vpi_module_default_decay_time.expected
*/
// IEEE 1800-2023 §37.5: vpiDefDecayTime is the default decay time of a module.
// Only the directive `default_decay_time of Annex E.2 sets it. That annex is
// informative and a simulator need not provide the directive, so the value
// does not decide conformance. Two modules follow different directives: a
// simulator that provides them gives 120 for the leaf and 50 for the top.

`timescale 1ns/1ns
`default_decay_time 120

module test_vpi_module_default_decay_time_leaf;
  trireg held;
endmodule

`default_decay_time 50

module test_vpi_module_default_decay_time;
  trireg held;

  test_vpi_module_default_decay_time_leaf leaf();

  initial #1 $vt_decay;
endmodule

`resetall
