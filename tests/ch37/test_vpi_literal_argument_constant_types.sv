/*
:name: test_vpi_literal_argument_constant_types
:description: A literal argument of a user-defined system task is a constant whose vpiConstType tells the base of the literal, and whose size and value are those of the literal (IEEE 1800-2023 Section 37.59)
:tags: ch37
:type: simulation
:lrm: 1800-2023 37.59 37.42 5.7.1 5.9
:oracle: spec
:spec_check: ai
:fourstate: yes
:nondeterministic: no
:expected_stdout: @test_vpi_literal_argument_constant_types.expected
:vpi_c: @test_vpi_literal_argument_constant_types.c
*/
// IEEE 1800-2023 §37.59: a constant is an expression with the property
// vpiConstType, whose values tell a decimal, binary, octal, hexadecimal,
// string and real constant apart. The arguments of a call are expressions
// (§37.42). The size of a sized literal is the one written (§5.7.1), and a
// string literal has 8 bits for each character (§5.9). The value is read with
// vpiBinStrVal, for the string with vpiStringVal and for the real with
// vpiRealVal.
//
// Icarus Verilog 13.0 returns vpiBinaryConst for the decimal and hexadecimal
// literals, and Verilator 5.054 does not support user-defined system tasks, so
// the expected output follows the cited clauses.

module test_vpi_literal_argument_constant_types;
  initial $vt_literals(8'd7, 4'b10x1, 12'hA5, 6'o17, "abc", 2.5);
endmodule
