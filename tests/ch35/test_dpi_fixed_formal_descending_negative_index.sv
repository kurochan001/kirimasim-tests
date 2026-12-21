/*
:name: test_dpi_fixed_formal_descending_negative_index
:description: A fixed array import reads a descending int array from its negative low index (IEEE 1800-2023 Section 35.5.6)
:tags: ch35
:type: simulation
:lrm: 1800-2023 35.5.6 H.7.6 H.8.7
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:dpi_c: @test_dpi_fixed_formal_descending_negative_index.c
:expected_stdout: @test_dpi_fixed_formal_descending_negative_index.expected
*/
// IEEE 1800-2023 §35.5.6 permits a sized array of int. The actual has the same
// type and bounds. C receives a const pointer (H.8.7) with element zero at the
// lowest SystemVerilog index even for a descending range (H.7.6). The
// coefficients 1 through 5 give 5 + 8 + 9 + 8 + 5. Changing only index -1
// increases the sum by 10.
// Icarus Verilog 13.0 lacks DPI support.

module test_dpi_fixed_formal_descending_negative_index;
  import "DPI-C" function int weigh_fixed(input int a[3:-1]);
  int data [3:-1] = '{1, 2, 3, 4, 5};

  initial begin
    $display("before %0d", weigh_fixed(data));
    data[-1] += 10;
    $display("after %0d", weigh_fixed(data));
  end
endmodule
