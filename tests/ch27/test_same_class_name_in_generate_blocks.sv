/*
:name: test_same_class_name_in_generate_blocks
:description: Classes of one name in two generate blocks, in the iterations of a loop and in the module are different classes with their own static members and constants (IEEE 1800-2023 Section 27.4)
:tags: ch27
:type: simulation
:lrm: 1800-2023 27.4 27.5 23.9 8.9
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_same_class_name_in_generate_blocks.expected
*/
// IEEE 1800-2023 §27.4, §27.5: every generate block that is instantiated is a
// scope of its own, and each iteration of a loop generate creates another one.
// A declaration inside, such as a class, belongs to that scope and hides the
// class of the module with the same name (§23.9). So there are six classes
// counter, each with its own static n (§8.9) and, in the loop, its own values
// of i and STEP. The first block and loop[1] are called twice.
//
// Icarus Verilog 13.0 ends with a failed internal check when it compiles a
// class in a generate block.

module test_same_class_name_in_generate_blocks;
  class counter;
    static int n = 500;
    static function int next();
      return ++n;
    endfunction
  endclass

  if (1) begin : first
    class counter;
      static int n = 10;
      static function int next();
        return ++n;
      endfunction
    endclass
    function automatic int run();
      return counter::next();
    endfunction
  end

  if (1) begin : second
    class counter;
      static int n = 20;
      static function int next();
        return (n += 2);
      endfunction
    endclass
    function automatic int run();
      return counter::next();
    endfunction
  end

  for (genvar i = 0; i < 3; i++) begin : loop
    localparam int STEP = 100 * (i + 1);
    class counter;
      static int n = i;
      static function int next();
        return (n += STEP);
      endfunction
    endclass
    function automatic int run();
      return counter::next();
    endfunction
  end

  initial begin
    void'(first.run());
    void'(loop[1].run());
    $display("first %0d, second %0d", first.run(), second.run());
    $display("loop %0d %0d %0d", loop[0].run(), loop[1].run(), loop[2].run());
    $display("module %0d", counter::next());
  end
endmodule
