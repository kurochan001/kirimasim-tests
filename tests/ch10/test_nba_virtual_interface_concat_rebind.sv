/*
:name: test_nba_virtual_interface_concat_rebind
:description: A nonblocking concatenation captures the virtual interface and both selected destinations (IEEE 1800-2023 Section 10.4.2)
:tags: ch10
:type: simulation
:lrm: 1800-2023 10.4.2 25.9 11.5.1
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_nba_virtual_interface_concat_rebind.expected
*/
// IEEE 1800-2023 §10.4.2 evaluates both targets and the right side when
// scheduling the update. Change the virtual interface (§25.9), part base
// (§11.5.1) and source before it takes effect. Observe both interface instances
// after the scheduled time. Icarus Verilog 13.0 lacks virtual interface
// support. With Verilator 5.054 the second interface receives the update.

interface bus_if;
  bit [7:0] high, low;
endinterface

module test_nba_virtual_interface_concat_rebind;
  bus_if first();
  bus_if second();
  virtual bus_if link;
  int base;
  bit [7:0] value;

  initial begin
    first.high = 8'h01;
    first.low = 8'h80;
    second.high = 8'h12;
    second.low = 8'h34;
    link = first;
    base = 4;
    value = 8'had;
    {link.high[base +: 4], link.low[3:0]} <= #2 value;
    link = second;
    base = 0;
    value = 0;
    #1 $display("before %h %h", first.high, first.low);
    #2 $display("after %h %h %h %h", first.high, first.low, second.high, second.low);
  end
endmodule
