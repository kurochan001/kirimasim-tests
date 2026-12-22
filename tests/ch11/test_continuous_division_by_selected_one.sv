/*
:name: test_continuous_division_by_selected_one
:description: Continuous and procedural unsigned division by a selected bit preserve the full dividend when the bit is one (IEEE 1800-2023 Section 11.4.3)
:tags: ch11
:type: simulation
:lrm: 1800-2023 11.4.3 11.6.1 10.3
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_continuous_division_by_selected_one.expected
*/
// Reduced from random_programs.py seeds 20300009788 and 20300009857.
// All operands are unsigned. For a selected one the quotient is the whole
// input and the remainder is zero (§11.4.3). Compare continuous assignments
// after settling with procedural evaluation at the same width (§11.6.1).
// The 64-bit quotient and division by three serve as controls.
// Icarus Verilog 13.0 returns zero for both wider continuous quotients by one.

module test_continuous_division_by_selected_one;
  logic [63:0] a64;
  logic [64:0] a65;
  logic [69:0] a70;
  logic [0:0] one [0:1];
  wire [63:0] q64 = a64 / one[0];
  wire [64:0] q65 = a65 / one[0];
  wire [69:0] q70 = a70 / a70[14];
  wire [69:0] r70 = a70 % a70[14];
  wire [69:0] q3 = a70 / a70[15:14];
  wire [69:0] r3 = a70 % a70[15:14];

  initial begin
    one[0] = 1;
    one[1] = 0;
    a64 = 64'hd7f5d4825faa4570;
    a65 = 65'h157f5d4825faa4570;
    a70 = 70'h2424e17f6e425fcbee;
    #1;
    $display("w64 %h %h", q64, a64 / one[0]);
    $display("w65 %h %h", q65, a65 / one[0]);
    $display("w70 %h %h %h", q70, a70 / a70[14], r70);
    $display("by3 %h %h", q3, r3);
  end
endmodule
