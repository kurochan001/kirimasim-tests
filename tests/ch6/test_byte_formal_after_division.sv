/*
:name: test_byte_formal_after_division
:description: A quotient passed to a byte input loses unknown bits in continuous and procedural calls (IEEE 1800-2023 Section 6.11.2)
:tags: ch6
:type: simulation
:lrm: 1800-2023 6.11.2 11.4.3 10.3 13.5.1
:oracle: spec
:spec_check: ai
:fourstate: yes
:nondeterministic: no
:expected_stdout: @test_byte_formal_after_division.expected
*/
// Reduced from kirimasim random_programs.py seed 20300002522. IEEE 1800-2023
// §11.4.3 gives an unknown quotient for a divisor containing X or Z and for
// zero. The input copy (§13.5.1) converts it to a two-state byte (§6.11.2).
// Wait a tick before comparing the raw quotient, the continuous call (§10.3)
// and two procedural calls. Known divisors check recovery. Icarus Verilog 13.0
// prints x bits for the continuous call on the second and third lines. The
// procedural calls give zero. A two-state simulation cannot check the raw X
// value.

module test_byte_formal_after_division;
  logic [7:0] divisor;

  function automatic logic [7:0] copy_byte(input byte value);
    return value;
  endfunction

  wire [7:0] raw = 8'hff / divisor;
  wire [7:0] driven = copy_byte(8'hff / divisor);

  task automatic show();
    $display("%b %b %b %b", raw, driven, copy_byte(raw), copy_byte(8'hff / divisor));
  endtask

  initial begin
    divisor = 8'h55;
    #1 show();
    divisor = 8'b1x0z_10xz;
    #1 show();
    divisor = 0;
    #1 show();
    divisor = 8'h11;
    #1 show();
  end
endmodule
