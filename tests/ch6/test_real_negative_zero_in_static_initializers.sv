/*
:name: test_real_negative_zero_in_static_initializers
:description: the initializers of static variables keep the sign of a negative zero, for a shortreal, an element of an unpacked real array, the real and shortreal members of an unpacked structure, a real initialized by a function call, a package variable and a product of minus one and zero, as the initializer of an automatic variable does (IEEE 1800-2023 Sections 6.8, 6.12 and 11.4.3)
:tags: ch6
:type: simulation
:lrm: 1800-2023 6.8 6.12 11.4.3 20.5
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_real_negative_zero_in_static_initializers.expected
*/
// IEEE 1800-2023 §6.12: a real has the representation of a C double and a
// shortreal that of a C float, so -0.0 is the negative zero of each, with only
// the sign bit set ($realtobits and $shortrealtobits, §20.5). §6.8: a variable
// declaration may have an initializer, applied to a static variable before any
// procedure starts, and the initializer may call a function. The static
// variables here are initialized with -0.0 directly, through an assignment
// pattern of an unpacked array and of an unpacked structure, through a function
// that returns -0.0, in a package, and with the product -1.0 * 0.0, which is
// the negative zero as for a C double; the automatic variable of the task is
// the control. Each keeps the sign, while the second array element, 0.0, is the
// positive zero. Icarus Verilog 13.0 does not support unpacked structures, and
// the pinned Verilator 5.054 keeps a shortreal as a real (see
// docs/simulator-differences.md).

package real_zero_static_pkg;
  real pkg_init = -0.0;
endpackage

module test_real_negative_zero_in_static_initializers;
  typedef struct {real r; shortreal s;} pair_t;
  shortreal sr_init = -0.0;
  real arr_init [0:1] = '{-0.0, 0.0};
  pair_t pair_init = '{r: -0.0, s: -0.0};
  real from_func = neg_zero();
  real product_init = -1.0 * 0.0;

  function automatic real neg_zero();
    return -0.0;
  endfunction

  task automatic show_local();
    real local_init = -0.0;
    $display("local=%h", $realtobits(local_init));
  endtask

  initial begin
    $display("shortreal=%h array=%h/%h", $shortrealtobits(sr_init),
             $realtobits(arr_init[0]), $realtobits(arr_init[1]));
    $display("struct=%h/%h function=%h", $realtobits(pair_init.r),
             $shortrealtobits(pair_init.s), $realtobits(from_func));
    $display("package=%h product=%h", $realtobits(real_zero_static_pkg::pkg_init),
             $realtobits(product_init));
    show_local();
  end
endmodule
