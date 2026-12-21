/*
:name: test_constant_function_scalar_one_bit_update
:description: Prefix and postfix updates of a scalar bit wrap before widening in a constant function (IEEE 1800-2023 Section 11.4.2)
:tags: ch11
:type: simulation
:lrm: 1800-2023 11.4.2 13.4.3 6.24.1
:oracle: spec iverilog@13.0 verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_constant_function_scalar_one_bit_update.expected
*/
// IEEE 1800-2023 §11.4.2 makes each increment or decrement a blocking
// assignment. In a constant function (§13.4.3) the new value must fit the
// one-bit target before a separate cast to int (§6.24.1). The result of the
// operator itself is discarded. Read the updated value in a later statement.

module test_constant_function_scalar_one_bit_update;
  function automatic int inc(input bit post);
    bit x;
    x = 1'b1;
    if (post)
      x++;
    else
      ++x;
    return int'(x);
  endfunction

  function automatic int dec(input bit post);
    logic x;
    x = 1'b0;
    if (post)
      x--;
    else
      --x;
    return int'(x);
  endfunction

  localparam int POST_INC = inc(1);
  localparam int POST_DEC = dec(1);
  localparam int PRE_INC = inc(0);
  localparam int PRE_DEC = dec(0);

  initial begin
    $display("post %0d %0d", POST_INC, POST_DEC);
    $display("pre %0d %0d", PRE_INC, PRE_DEC);
  end
endmodule
