/*
:name: test_scope_randomize_identifier_then_array_write
:description: Scope randomization can choose an index variable before a separate selected write (IEEE 1800-2023 Section 18.12)
:tags: ch18
:type: simulation
:lrm: 1800-2023 18.12 7.4.5
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_scope_randomize_identifier_then_array_write.expected
*/
// IEEE 1800-2023 §18.12 takes a list of variable identifiers. Supply an index
// variable with exactly one solution. Use the resulting index in a separate
// assignment (§7.4.5). Only the middle element changes. Icarus Verilog 13.0
// lacks scope randomization support.

module test_scope_randomize_identifier_then_array_write;
  bit [1:0] index;
  int data [3];
  int ok;

  initial begin
    ok = std::randomize(index) with { index == 1; };
    data[index] = 9;
    $display("ok %0d index %0d cells %0d %0d %0d", ok, index, data[0], data[1], data[2]);
  end
endmodule
