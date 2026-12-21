/*
:name: test_bit_formal_after_modulus
:description: A remainder passed to a bit input gives the same value in three calling contexts (IEEE 1800-2023 Section 6.11.2)
:tags: ch6
:type: simulation
:lrm: 1800-2023 6.11.2 11.4.3 10.3 9.2.2.2 13.5.1
:oracle: spec
:spec_check: ai
:fourstate: yes
:nondeterministic: no
:expected_stdout: @test_bit_formal_after_modulus.expected
*/
// Reduced from kirimasim random_programs.py seed 20300003545. A zero divisor
// gives an unknown remainder (§11.4.3). The one-bit input copy converts any
// unknown bit to zero (§6.11.2, §13.5.1). Compare continuous, always_comb and
// procedural calls after a tick (§10.3, §9.2.2.2). The known remainders 1 and 2
// contribute low bits 1 and 0. Icarus Verilog 13.0 reports x only in the
// continuous call for a zero divisor. The other two calls agree. A two-state
// run does not test the intermediate unknown value.

module test_bit_formal_after_modulus;
  bit [2:0] dividend = 5;
  bit [2:0] divisor;
  function automatic logic one(input bit arg);
    return arg;
  endfunction

  wire direct = one(dividend % divisor);
  logic comb;
  always_comb comb = one(dividend % divisor);

  task automatic show();
    $display("%b %b %b", direct, comb, one(dividend % divisor));
  endtask

  initial begin
    #1 show();
    divisor = 2;
    #1 show();
    divisor = 0;
    #1 show();
    divisor = 3;
    #1 show();
  end
endmodule
