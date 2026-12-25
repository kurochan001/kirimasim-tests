/*
:name: test_vpi_array_callback_index_after_nonblocking_write
:description: The value change callback of an array reports the declared index of the element, after a blocking and after a nonblocking assignment and for every kind of range (IEEE 1800-2023 Section 38.36.1)
:tags: ch38
:type: simulation
:lrm: 1800-2023 38.36.1 10.4.2
:oracle: spec iverilog@13.0
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_vpi_array_callback_index_after_nonblocking_write.expected
:vpi_c: @test_vpi_array_callback_index_after_nonblocking_write.c
*/
// IEEE 1800-2023 §38.36.1: a cbValueChange callback can be placed on an array.
// When an element changes, the callback gets the value of the element, and
// index is its index in the rightmost range of the declaration. The arrays
// have a descending range, an ascending range and a range with a negative
// index, and one element of each is written with a blocking and one with a
// nonblocking assignment (§10.4.2). A tool that reports the position in its
// storage gives other numbers.
//
// The 5.054 release of Verilator does not support user-defined system tasks.

`timescale 1ns/1ns

module test_vpi_array_callback_index_after_nonblocking_write;
  logic [7:0] down[7:4];
  logic [7:0] up[4:7];
  logic [7:0] low[-1:1];

  initial begin
    $vt_watch_arrays(down, up, low);
    #1 down[6] = 8'h16;
    #1 up[6] = 8'h26;
    #1 low[-1] = 8'h30;
    #1 down[5] <= 8'h15;
    #1 up[5] <= 8'h25;
    #1 low[1] <= 8'h31;
    #1 $finish;
  end
endmodule
