/*
:name: test_package_variable_initializers_of_containers_and_structures
:description: Variables declared in a package and in the compilation-unit scope start with the values of their initializers when they are queues, dynamic arrays (from a literal or new), associative arrays, unpacked structures or arrays read from another package variable, as the same declarations in a module do
:tags: ch26
:type: simulation
:lrm: 1800-2023 26.2 26.3 6.8 3.12.1 7.5.1 7.8 7.10 10.9.1 10.9.2
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_package_variable_initializers_of_containers_and_structures.expected
*/
// IEEE 1800-2023 §26.2: a package may declare variables, and §3.12.1 lets the
// compilation-unit scope declare them too. §6.8: a static variable gets the
// value of its initializer before any initial or always procedure starts.
// The initializers here are a queue literal (§7.10), a dynamic array from an
// assignment pattern and from new[2] (§7.5.1), an associative array literal
// (§7.8, §10.9.1), an unpacked structure from a named assignment pattern
// (§10.9.2), and a fixed array whose initializer reads another package array.
// The module declares the same variables as the control. new[2] creates two
// elements with the default value 0. The structure type is declared in the
// package, because a package shall not refer to the compilation-unit scope
// (§26.3); the compilation-unit variables use it through the package name.

package pkg_init_values;
  typedef struct { int a; logic [7:0] b; } pair_t;
  int base [2] = '{10, 20};
  int q [$] = {3, 4};
  int d_lit [] = '{1, 2};
  int d_new [] = new[2];
  int aa [string] = '{"x": 1, "y": 2};
  pair_t s = '{a: -3, b: 8'h5a};
  int derived [2] = '{base[1] + 1, base[0] + 2};
  string name = "pkg";
endpackage

int unit_q [$] = {5, 6, 7};
pkg_init_values::pair_t unit_s = '{a: 9, b: 8'h3c};

module test_package_variable_initializers_of_containers_and_structures;
  int q [$] = {3, 4};
  int d_lit [] = '{1, 2};
  pkg_init_values::pair_t s = '{a: -3, b: 8'h5a};

  initial begin
    $display("package queue size=%0d [0]=%0d [1]=%0d", pkg_init_values::q.size(),
             pkg_init_values::q[0], pkg_init_values::q[1]);
    $display("package dynamic sizes=%0d %0d values=%0d %0d %0d", pkg_init_values::d_lit.size(),
             pkg_init_values::d_new.size(), pkg_init_values::d_lit[1], pkg_init_values::d_new[0],
             pkg_init_values::d_new[1]);
    $display("package associative size=%0d x=%0d y=%0d", pkg_init_values::aa.num(),
             pkg_init_values::aa["x"], pkg_init_values::aa["y"]);
    $display("package structure a=%0d b=%h", pkg_init_values::s.a, pkg_init_values::s.b);
    $display("package derived=%0d %0d name=%s", pkg_init_values::derived[0],
             pkg_init_values::derived[1], pkg_init_values::name);
    $display("unit queue size=%0d [2]=%0d structure a=%0d b=%h", unit_q.size(), unit_q[2],
             unit_s.a, unit_s.b);
    $display("module control queue size=%0d dynamic size=%0d structure a=%0d b=%h", q.size(),
             d_lit.size(), s.a, s.b);
  end
endmodule
