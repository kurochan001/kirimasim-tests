/*
:name: test_class_property_initializers_of_containers_and_structures
:description: Static class properties hold the values of their initializers before any initial procedure runs, and the instance properties of each new object hold theirs, when the properties are queues, dynamic arrays, associative arrays with integral and string keys, unpacked structures or fixed arrays
:tags: ch8
:type: simulation
:lrm: 1800-2023 8.9 8.7 6.8 7.5.1 7.8 7.9.1 7.10 10.9.1 10.9.2
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_class_property_initializers_of_containers_and_structures.expected
*/
// IEEE 1800-2023 §8.9: a static property is shared by all objects and, as a
// static variable, gets its initializer before any initial procedure starts
// (§6.8). §8.7: new gives each object its own instance properties, with the
// values of their initializers. The initializers are a queue literal (§7.10),
// a dynamic array from an assignment pattern (§7.5.1), associative array
// literals with int and string keys (§7.8, §10.9.1), an unpacked structure
// from a named assignment pattern (§10.9.2) and a fixed array. num() counts
// the entries of an associative array (§7.9.1). The static properties are
// read through the class name and through a handle; the instance properties
// of a second object are read after the first object changes its own.

class prop_init_holder;
  typedef struct { int a; logic [7:0] b; } pair_t;

  static int sq [$] = {3, 4};
  static int sd [] = '{1, 2, 3};
  static int saa [int] = '{5: 50, 6: 60};
  static int sname [string] = '{"x": 1};
  static pair_t ss = '{a: -3, b: 8'h5a};
  static int sfixed [2] = '{7, 8};

  int q [$] = {9};
  int aa [int] = '{1: 10, 2: 20};
  pair_t s = '{a: 4, b: 8'h44};
endclass

module test_class_property_initializers_of_containers_and_structures;
  prop_init_holder first, second;

  initial begin
    $display("static: q=%0d %0d d=%0d %0d aa=%0d %0d %0d name=%0d %0d",
             prop_init_holder::sq.size(), prop_init_holder::sq[1], prop_init_holder::sd.size(),
             prop_init_holder::sd[2], prop_init_holder::saa.num(), prop_init_holder::saa[6],
             prop_init_holder::saa.exists(5), prop_init_holder::sname.num(),
             prop_init_holder::sname["x"]);
    $display("static: s=%0d %h fixed=%0d", prop_init_holder::ss.a, prop_init_holder::ss.b,
             prop_init_holder::sfixed[1]);
    first = new;
    second = new;
    $display("through a handle: aa=%0d q=%0d", first.saa.num(), first.sq.size());
    first.q.push_back(5);
    first.aa[3] = 30;
    first.s.a = 0;
    $display("first: q=%0d aa=%0d s=%0d", first.q.size(), first.aa.num(), first.s.a);
    $display("second: q=%0d %0d aa=%0d %0d s=%0d %h", second.q.size(), second.q[0], second.aa.num(),
             second.aa[2], second.s.a, second.s.b);
  end
endmodule
