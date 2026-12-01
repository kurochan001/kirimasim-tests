/*
:name: test_wave_interface_port_is_not_a_dumped_variable
:description: an interface port of a module instance is not a variable or a net, so $dumpvars does not dump it; the variable of the interface is dumped once, in the scope of the interface instance, with the values written through the port, as a viewer reading the VCD and the FST dump with wellen sees (IEEE 1800-2023 Sections 21.7.1.2, 21.7.2.3 and 25.3)
:tags: ch21
:type: simulation
:lrm: 1800-2023 21.7.1.2 21.7.2.3 25.3
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_wave_interface_port_is_not_a_dumped_variable.expected
:wave_expected: @test_wave_interface_port_is_not_a_dumped_variable.wave.expected
*/
// IEEE 1800-2023 §25.3: an interface port connects a module instance to an
// interface instance; the port is a reference to that instance, not a
// variable or a net of the module. §21.7.1.2: $dumpvars dumps variables, and
// §21.7.2.3 gives each a $var of its type and size. So the dump has the
// variable v of the interface instance link once, in the scope link, and the
// instance user has no variable at all. The module writes link.v through its
// port at 10 and 20, and the dump shows those values for link.v.
// tools/run_wave.py reads the VCD and the FST dump with wellen, the reader of
// the Surfer viewer. The design prints the value at the end. Icarus Verilog
// 13.0 does not accept the interface port, and the pinned Verilator 5.054
// writes every variable as wire (see docs/simulator-differences.md).

`timescale 1ns/1ns

interface wave_port_link;
  logic v = 1'b0;
endinterface

module wave_port_user(wave_port_link port);
  initial begin
    #10 port.v = 1'b1;
    #10 port.v = 1'b0;
  end
endmodule

module test_wave_interface_port_is_not_a_dumped_variable;
  wave_port_link link();
  wave_port_user user(link);

  initial begin
    $dumpfile("wave.vcd");
    $dumpvars;
    #30 $display("link.v=%b", link.v);
    $finish;
  end
endmodule
