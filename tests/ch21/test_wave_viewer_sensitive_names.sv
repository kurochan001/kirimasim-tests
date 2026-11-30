/*
:name: test_wave_viewer_sensitive_names
:description: a viewer reading the VCD and the FST dump with wellen finds each dumped variable under its own name and scope when the names hold a dot or a dollar sign in an escaped identifier, an escaped instance name, generate blocks of a loop and of an if, an interface instance, a program instance and a packed array of two dimensions; an unpacked array is not dumped (IEEE 1800-2023 Sections 21.7.1.2, 21.7.2.3, 21.7.5 and 5.6.1)
:tags: ch21
:type: simulation
:lrm: 1800-2023 21.7.1.2 21.7.2.3 21.7.5 5.6.1 24.3 27.4 27.5
:oracle: spec iverilog@13.0
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_wave_viewer_sensitive_names.expected
:wave_expected: @test_wave_viewer_sensitive_names.wave.expected
*/
// IEEE 1800-2023 §21.7.2.3: a $var names the variable as it is named in the
// model, and every scope of the dump has a $scope with its name. §5.6.1: the
// backslash and the white space that end an escaped identifier are not part
// of the name, so \a.b is the name a.b. A viewer has to keep such a name
// apart from the scopes: a.b here is a variable of the top scope, not b of a
// scope a, and u.x is an instance, not u. §27.4 and §27.5: a generate loop
// gives its blocks the names gen[0] and gen[1], and an if block its label.
// §21.7.5: a packed array of two dimensions is one reg vector of 8 bits, and
// an unpacked array is not dumped. tools/run_wave.py reads the VCD and the
// FST dump with wellen, the reader of the Surfer viewer; the names come back
// without the backslash, which a tool may write or leave out, and the scope
// lines tell a name with a dot from a scope. The parameters of the generate
// blocks are not compared. A name that ends in [n], such as \c[0], is not
// tested: wellen reads that part as a bit select. The design prints the
// values it dumped, apart from the program's, which a module cannot name
// (§24.3). The pinned Verilator 5.054 writes every variable as wire, the
// unpacked array as one vector and the parameters as variables.

`timescale 1ns/1ns

interface wave_names_bus;
  logic [1:0] req = 2'b01;
endinterface

program wave_names_program;
  bit done = 1'b1;
endprogram

module wave_names_leaf #(parameter int W = 1);
  logic [W-1:0] q = '1;
endmodule

module test_wave_viewer_sensitive_names;
  logic \a.b = 1'b1;
  logic \sp$x = 1'b0;
  logic [1:0][3:0] packed2 = 8'h5a;
  logic memory [0:1];
  wave_names_bus bus();
  wave_names_program prog();
  wave_names_leaf \u.x ();

  for (genvar g = 0; g < 2; g++) begin : gen
    wave_names_leaf #(.W(g + 1)) u();
  end

  if (1) begin : blk
    logic inner = 1'b1;
  end

  initial begin
    memory[0] = 1'b1;
    $dumpfile("wave.vcd");
    $dumpvars;
    #10 $display("a.b=%b sp$x=%b packed2=%h req=%b q=%b,%b,%b inner=%b",
                 \a.b , \sp$x , packed2, bus.req, \u.x .q, gen[0].u.q, gen[1].u.q,
                 blk.inner);
    $finish;
  end
endmodule
