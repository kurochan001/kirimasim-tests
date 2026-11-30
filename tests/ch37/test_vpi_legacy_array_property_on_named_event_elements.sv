/*
:name: test_vpi_legacy_array_property_on_named_event_elements
:description: The deprecated vpiArray property answers with a Boolean for a standalone named event and for an element of an event array, both of type vpiNamedEvent (IEEE 1800-2023 Sections 37.27 and C.4.3)
:tags: ch37
:type: simulation
:lrm: 1800-2023 37.27 C.4.3
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_vpi_legacy_array_property_on_named_event_elements.expected
:expected_exit: 0
:vpi_c: @test_vpi_legacy_array_property_on_named_event_elements.c
*/
// IEEE 1800-2023 §37.27 lists vpiArray as a deprecated Boolean property of a
// named event. Annex C.4.3 leaves vpiArray only a limited use in the IEEE
// 1364 compatibility modes, so its value is not fixed here: the test checks
// that the standalone event and the element events[-1] are both named
// events and that vpiArray is a Boolean (0 or 1) for each.
module test_vpi_legacy_array_property_on_named_event_elements;
  event standalone;
  event events [-2:-1];

  initial begin
    -> standalone;
    -> events[-1];
    #1 $probe_array_events;
  end
endmodule
