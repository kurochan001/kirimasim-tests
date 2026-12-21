/*
:name: test_nested_default_assignment_pattern
:description: Nested default assignment patterns on a two-dimensional array, and an assignment pattern that initializes a dynamic array of fixed-size arrays (IEEE 1800-2023 Section 10.9.1)
:tags: ch10
:type: simulation
:lrm: 1800-2023 10.9.1 7.5
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_nested_default_assignment_pattern.expected
*/
// The untyped inner pattern has no self-determined type (10.9). The outer
// default therefore descends past each unpacked row to each int (10.9.1).
// An int is a simple bit vector (6.11.1). In that context '{default: 7}
// assigns the low bit of 7 to each of its 32 bits, giving signed -1.
// In b the value that reaches each int is the integer 9, so it stays 9.
// The two explicit rows size the dynamic array data (7.5).
// Icarus Verilog 13.0 rejects the patterns. Verilator 5.052 and 5.054
// print 7 for a, as they do when the inner pattern has an explicit row type.

module test_nested_default_assignment_pattern;
  int a[4][4] = '{default: '{default: 7}};
  int b[2][3] = '{default: 9};
  int data[][2] = '{'{1, 2}, '{3, 4}};

  initial begin
    $display("a: %0d %0d %0d", a[0][0], a[2][1], a[3][3]);
    $display("b: %0d %0d", b[0][0], b[1][2]);
    $display("data: size %0d, %0d %0d %0d %0d", data.size(), data[0][0], data[0][1],
             data[1][0], data[1][1]);
  end
endmodule
