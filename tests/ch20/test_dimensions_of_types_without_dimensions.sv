/*
:name: test_dimensions_of_types_without_dimensions
:description: $dimensions is 1 and $unpacked_dimensions is 0 for a string, a packed structure and a byte, while an array of reals has its unpacked dimensions (IEEE 1800-2023 Section 20.7)
:tags: ch20
:type: simulation
:lrm: 1800-2023 20.7
:oracle: spec iverilog@13.0 verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_dimensions_of_types_without_dimensions.expected
*/
// IEEE 1800-2023 §20.7: $dimensions returns the number of dimensions of an
// array, 1 for the string type and for a type that is equivalent to a simple
// bit vector, and 0 for any other type. $unpacked_dimensions returns the
// number of unpacked dimensions, 0 for any type that is no array. A real
// variable and an unpacked structure are not used here: the functions are for
// arrays, integral types and strings, so a tool may reject the call. An array
// of reals is an array.

module test_dimensions_of_types_without_dimensions;
  typedef struct packed {
    logic [3:0] a;
    logic b;
  } packed_t;

  packed_t p;
  string text;
  byte b;
  real table_of_reals[2][3];

  initial begin
    $display("packed structure %0d %0d", $dimensions(p),
             $unpacked_dimensions(p));
    $display("string %0d %0d", $dimensions(text), $unpacked_dimensions(text));
    $display("byte %0d %0d", $dimensions(b), $unpacked_dimensions(b));
    $display("reals %0d %0d", $dimensions(table_of_reals),
             $unpacked_dimensions(table_of_reals));
  end
endmodule
