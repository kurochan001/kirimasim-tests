/*
:name: test_wave_hierarchy_and_variable_count
:description: $dumpvars with no arguments dumps the variables and nets of every scope, a module instance and a named block below the top included, with the VCD types of logic, bit, int and packed arrays; an unpacked array is not dumped; a viewer reading the VCD or the FST file with wellen sees these scopes and variables and their values (IEEE 1800-2023 Sections 21.7.1.2, 21.7.2.3 and 21.7.5)
:tags: ch21
:type: simulation
:lrm: 1800-2023 21.7.1.2 21.7.2.3 21.7.5
:oracle: spec iverilog@13.0
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_wave_hierarchy_and_variable_count.expected
:wave_expected: @test_wave_hierarchy_and_variable_count.wave.expected
*/
// IEEE 1800-2023 §21.7.1.2: $dumpvars with no arguments dumps all the
// variables of the model. §21.7.2.3: each scope has a $scope section, a
// module instance of type module and a named sequential block of type
// begin, and each variable a $var with its size. §21.7.5: logic and bit are
// dumped as reg of their packed size, int as integer of size 32, a packed
// array as one reg vector of its whole width, and an unpacked array is not
// dumped. tools/run_wave.py runs the design once with a VCD dump and once
// with an FST dump and reads each file with wellen, the reader of the
// Surfer viewer; both have to show the three scopes, the seven variables and
// the values of the .wave.expected file. The scope types are not compared
// (FST has its own), nor the header sections; the comment of
// tools/wave_reader.py says what the text keeps. The design prints the values
// it dumped last. The pinned Verilator 5.054 writes every variable as wire
// and the unpacked array as one vector (see docs/simulator-differences.md).

`timescale 1ns/1ns

module wave_hierarchy_child;
  logic [3:0] cnt = 4'd2;
  int count = 7;
  initial #10 cnt = 4'd9;
endmodule

module test_wave_hierarchy_and_variable_count;
  logic flag = 1'b0;
  bit [7:0] data = 8'h3c;
  logic [1:0][3:0] packed2 = 8'ha5;
  logic table_of [0:3];
  wire w;
  assign w = flag;
  wave_hierarchy_child child();

  initial begin : stim
    logic seen;
    seen = 1'b1;
    table_of[0] = 1'b1;
    $dumpfile("wave.vcd");
    $dumpvars;
    #10 flag = 1'b1;
    data = 8'hc3;
    #10 $display("flag=%b w=%b data=%h packed2=%h seen=%b cnt=%0d count=%0d",
                 flag, w, data, packed2, seen, child.cnt, child.count);
    $finish;
  end
endmodule
