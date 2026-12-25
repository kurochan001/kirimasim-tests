/*
:name: test_net_alias_of_array_element
:description: An alias can join a net with one element of an unpacked array of nets, in both directions, and leaves the other elements alone (IEEE 1800-2023 Section 10.11)
:tags: ch10
:type: simulation
:lrm: 1800-2023 10.11 7.4.2
:oracle: spec
:spec_check: ai
:fourstate: yes
:nondeterministic: no
:expected_stdout: @test_net_alias_of_array_element.expected
*/
// IEEE 1800-2023 §10.11: alias makes the nets on both sides one net, whatever
// side drives it. A member of an alias is a net lvalue, and that can be a bit
// or part of a vector or an element of a net array (§7.4.2) with a constant
// index. words[1] and plain are one net: it is driven through the element
// first and through plain later. words[2] is the upper half of wide.
//
// Icarus Verilog 13.0 does not support alias, and Verilator 5.054 no select in
// it, so the expected output follows the cited clauses.

`timescale 1ns/1ns

module test_net_alias_of_array_element;
  wire [3:0] words[0:2];
  wire [3:0] plain;
  wire [7:0] wide;
  logic [3:0] from_plain = 'z, from_word = 4'h5;

  alias plain = words[1];
  alias wide[7:4] = words[2];

  assign words[0] = 4'h1;
  assign words[1] = from_word;
  assign plain = from_plain;
  assign wide = 8'ha3;

  initial begin
    #1 $display("%h %h %h, %h %h", words[0], words[1], words[2], plain, wide);
    from_word = 'z;
    from_plain = 4'h6;
    #1 $display("%h %h %h, %h %h", words[0], words[1], words[2], plain, wide);
  end
endmodule
