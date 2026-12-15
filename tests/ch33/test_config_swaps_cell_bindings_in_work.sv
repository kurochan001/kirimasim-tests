/*
:name: test_config_swaps_cell_bindings_in_work
:description: A configuration binds two instances to opposite cell definitions in the default work library, independently of declaration order
:tags: ch33
:type: simulation
:lrm: 1800-2023 33.3.1 33.3.3 33.4.1.3 33.4.1.6
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:top_module: test_config_swaps_cell_bindings_in_work
:expected_stdout: @test_config_swaps_cell_bindings_in_work.expected
*/
// Two uniquely named cells enter work. Each use clause selects the other
// implementation for its instance. Ignoring the binding or applying one
// definition to both instances produces a different pair.
module dcl_first(output wire [7:0] value);
  assign value = 8'h1a;
endmodule

module dcl_second(output wire [7:0] value);
  assign value = 8'h2b;
endmodule

module test_config_swaps_cell_bindings_in_work;
  wire [7:0] left, right;
  dcl_first a(left);
  dcl_second b(right);
  initial #1 $display("left=%h right=%h", left, right);
endmodule

config swap_cells;
  design work.test_config_swaps_cell_bindings_in_work;
  default liblist work;
  instance test_config_swaps_cell_bindings_in_work.a use work.dcl_second;
  instance test_config_swaps_cell_bindings_in_work.b use work.dcl_first;
endconfig
