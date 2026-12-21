/*
:name: test_dpi_open_formal_descending_negative_index
:description: An open array import reads a descending int array from its negative low index (IEEE 1800-2023 Section 35.5.6.1)
:tags: ch35
:type: simulation
:lrm: 1800-2023 35.5.6.1 H.7.6 H.12.2 H.12.3
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:dpi_c: @test_dpi_open_formal_descending_negative_index.c
:expected_stdout: @test_dpi_open_formal_descending_negative_index.expected
*/
// IEEE 1800-2023 §35.5.6.1 and H.7.6 retain the actual bounds for the open
// dimension. Check both bounds and the size (H.12.2) before reading each
// element by its original index (H.12.3). The coefficients 1 through 5 give 5 +
// 8 + 9 + 8 + 5. Changing only index -1 increases the sum by 10.
// Icarus Verilog 13.0 lacks DPI support.

module test_dpi_open_formal_descending_negative_index;
  import "DPI-C" function int weigh_open(input int a[]);
  int data [3:-1] = '{1, 2, 3, 4, 5};

  initial begin
    $display("before %0d", weigh_open(data));
    data[-1] += 10;
    $display("after %0d", weigh_open(data));
  end
endmodule
