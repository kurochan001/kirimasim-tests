/*
:name: test_vpi_legacy_array_property_on_net_elements
:description: The deprecated vpiArray property answers with a Boolean for a packed vector net and for an unpacked net array element, which vpiArrayMember tells apart (IEEE 1800-2023 Sections 37.16 and C.4.3)
:tags: ch37
:type: simulation
:lrm: 1800-2023 37.16 C.4.3
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_vpi_legacy_array_property_on_net_elements.expected
:vpi_c: @test_vpi_legacy_array_property_on_net_elements.c
*/
// IEEE 1800-2023 §37.16 lists vpiArray as a deprecated Boolean property of a
// net, and its detail 2 makes vpiArrayMember true for an element of an array
// net and false otherwise. Annex C.4.3 leaves vpiArray only a limited use in
// the IEEE 1364 compatibility modes, so its value is not fixed here: the
// test checks only that it is a Boolean (0 or 1) for both nets, and that
// vpiArrayMember is 0 for individual_net and 1 for array_net[5].
module test_vpi_legacy_array_property_on_net_elements;
  wire [3:0] individual_net = 4'b1011;
  wire [3:0] array_net [4:5];
  assign array_net[4] = 4'b0101;
  assign array_net[5] = 4'b0011;
  initial #1 $finish;
endmodule
