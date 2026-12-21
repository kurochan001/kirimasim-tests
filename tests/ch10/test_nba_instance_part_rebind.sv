/*
:name: test_nba_instance_part_rebind
:description: A delayed nonblocking part write captures the object and base before rebinding (IEEE 1800-2023 Section 10.4.2)
:tags: ch10
:type: simulation
:lrm: 1800-2023 10.4.2 8.5 11.5.1
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_nba_instance_part_rebind.expected
*/
// IEEE 1800-2023 §10.4.2 evaluates the handle and indexed selection with the
// right side. Change all three before the update. The five bits cross the word
// boundary of the original property (§8.5, §11.5.1). Its guard bits and the
// other object stay unchanged. Icarus Verilog 13.0 rejects the selected
// property. With Verilator 5.054 the five bits change in the second object
// after the delay.

class bank;
  bit [69:0] data;
endclass

module test_nba_instance_part_rebind;
  bank original, other, active;
  int base;
  bit [4:0] value;

  initial begin
    original = new;
    other = new;
    original.data = 70'h200000000000000001;
    other.data = 70'h12;
    active = original;
    base = 62;
    value = 5'b10101;
    active.data[base +: 5] <= #2 value;
    active = other;
    base = 0;
    value = 0;
    #1 $display("before %h %h", original.data, other.data);
    #2 $display("after %h %h", original.data, other.data);
  end
endmodule
