/*
:name: test_illegal_dynamic_array_to_dpi_open_output
:description: a dynamic array cannot be the actual argument of a DPI import formal argument that has an unsized dimension and the direction output (IEEE 1800-2023 Section 7.7)
:tags: ch7
:type: elaboration
:lrm: 1800-2023 7.7 35.5.6.1
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:dpi_c: @dpi_open_output_controls.c
:should_fail_because: fill receives a dynamic array for an unsized output formal
:expected_stderr_regex: test_illegal_dynamic_array_to_dpi_open_output\.sv:31:
*/
// IEEE 1800-2023 §7.7 forbids a dynamic array or queue actual for a DPI
// output with an unsized dimension. The open input and the fixed-size
// actual passed to the open output are legal (§35.5.6.1). Resolve both C
// symbols so an earlier call cannot mask acceptance of the illegal call.
// Icarus Verilog 13.0 does not support DPI. Rejection of the import
// does not establish a diagnostic on the argument.

module test_illegal_dynamic_array_to_dpi_open_output;
  import "DPI-C" function int show(input int a []);
  import "DPI-C" function void fill(output int a []);
  int d [] = '{1, 2, 3};
  int f [4];
  int seen;
  initial begin
    seen = show(d);
    fill(f);
    fill(d);   // illegal
  end
endmodule
