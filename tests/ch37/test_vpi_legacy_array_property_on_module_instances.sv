/*
:name: test_vpi_legacy_array_property_on_module_instances
:description: The deprecated vpiArray property answers with a Boolean for an ordinary module instance and for an instance array member, which vpiArrayMember tells apart (IEEE 1800-2023 Sections 37.10 and C.4.3)
:tags: ch37
:type: simulation
:lrm: 1800-2023 37.10 C.4.3
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_vpi_legacy_array_property_on_module_instances.expected
:vpi_c: @test_vpi_legacy_array_property_on_module_instances.c
*/
// IEEE 1800-2023 §37.10 lists vpiArray as a deprecated Boolean property of a
// module instance, and vpiArrayMember tells a member of an instance array
// from an ordinary instance. Annex C.4.3 leaves vpiArray only a limited use
// in the IEEE 1364 compatibility modes, so its value is not fixed here: the
// test checks only that it is a Boolean (0 or 1) for both instances, and
// that vpiArrayMember is 0 for scalar_instance and 1 for instances[5].
module fixture(input wire active);
  wire observed = active;
endmodule
module test_vpi_legacy_array_property_on_module_instances;
  fixture scalar_instance(1'b1);
  fixture instances [4:5](2'b01);
  initial #1 $finish;
endmodule
