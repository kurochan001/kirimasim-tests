/*
:name: test_vpi_legacy_array_property_on_variable_elements
:description: The deprecated vpiArray property answers with a Boolean for a standalone variable and for an array element, of two variable types, which vpiArrayMember tells apart (IEEE 1800-2023 Sections 37.17 and C.4.3)
:tags: ch37
:type: simulation
:lrm: 1800-2023 37.17 C.4.3
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_vpi_legacy_array_property_on_variable_elements.expected
:expected_exit: 0
:vpi_c: @test_vpi_legacy_array_property_on_variable_elements.c
*/
// IEEE 1800-2023 §37.17 lists vpiArray as a deprecated Boolean property of a
// variable, and its detail 2 makes vpiArrayMember true for a member of an
// array variable and false otherwise. Annex C.4.3 leaves vpiArray only a
// limited use in the IEEE 1364 compatibility modes, so its value is not
// fixed here: for a logic vector and an int, the test checks only that it
// is a Boolean (0 or 1) for the standalone variable and for the element, and
// that vpiArrayMember is 0 for the first and 1 for the second.
module test_vpi_legacy_array_property_on_variable_elements;
  logic [7:0] standalone_logic = 8'h31;
  logic [7:0] logic_rows [3:4];
  int standalone_int = 11;
  int int_rows [-3:-2];

  initial begin
    logic_rows[4] = 8'h82;
    int_rows[-2] = 37;
    #1 $probe_array_vars;
  end
endmodule
