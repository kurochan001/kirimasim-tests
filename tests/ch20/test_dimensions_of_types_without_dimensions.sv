/*
:name: test_dimensions_of_types_without_dimensions
:description: $dimensions and $unpacked_dimensions are 0 for a real and for an unpacked structure, while a string and an integral value have one dimension (IEEE 1800-2023 Section 20.7)
:tags: ch20
:type: simulation
:lrm: 1800-2023 20.7
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_dimensions_of_types_without_dimensions.expected
*/
// IEEE 1800-2023 §20.7: $dimensions returns the number of dimensions of an
// array, 1 for the string type and for a type that is equivalent to a simple
// bit vector, and 0 for any other type. $unpacked_dimensions returns the
// number of unpacked dimensions, 0 for any type that is no array. So the call
// is legal for types without a dimension, and the result is 0. An unpacked
// structure is no array, whatever its members are.
//
// Icarus Verilog 13.0 does not support unpacked structures. Verilator 5.054
// returns 1 as $dimensions of the unpacked structure; its other lines are as
// expected.

module test_dimensions_of_types_without_dimensions;
  typedef struct {
    int a[3];
    int b;
  } unpacked_t;
  typedef struct packed {
    logic [3:0] a;
    logic b;
  } packed_t;

  real r;
  shortreal s;
  unpacked_t u;
  packed_t p;
  string text;
  byte b;
  real table_of_reals[2][3];

  initial begin
    $display("real %0d %0d", $dimensions(r), $unpacked_dimensions(r));
    $display("shortreal %0d %0d", $dimensions(s), $unpacked_dimensions(s));
    $display("unpacked structure %0d %0d", $dimensions(u),
             $unpacked_dimensions(u));
    $display("packed structure %0d %0d", $dimensions(p),
             $unpacked_dimensions(p));
    $display("string %0d %0d", $dimensions(text), $unpacked_dimensions(text));
    $display("byte %0d %0d", $dimensions(b), $unpacked_dimensions(b));
    $display("reals %0d %0d", $dimensions(table_of_reals),
             $unpacked_dimensions(table_of_reals));
  end
endmodule
