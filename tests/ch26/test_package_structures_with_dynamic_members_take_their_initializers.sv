/*
:name: test_package_structures_with_dynamic_members_take_their_initializers
:description: A package variable of an unpacked structure type whose members are a queue, a dynamic array, a string and a nested structure starts with every member of its initializer, as the same variable in a module does
:tags: ch26
:type: simulation
:lrm: 1800-2023 26.2 6.8 7.2 10.9.2
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_package_structures_with_dynamic_members_take_their_initializers.expected
*/
// IEEE 1800-2023 §7.2: an unpacked structure may have members of any data
// type, a queue and a dynamic array among them. §10.9.2 builds the value from
// a named assignment pattern, with nested patterns for the queue, the dynamic
// array and the inner structure. §26.2 and §6.8: a package variable gets its
// initializer before any initial procedure starts. The package variables hold
// a queue member, a dynamic array member, a string member and a nested
// structure; the module declares the same variables of the package types as
// the control.

package pkg_dynamic_members;
  typedef struct { int id; int items [$]; } queue_bag_t;
  typedef struct { int id; int items []; } array_bag_t;
  typedef struct { int id; string name; queue_bag_t inner; } nested_t;

  queue_bag_t qbag = '{id: 1, items: '{4, 5}};
  array_bag_t dbag = '{id: 2, items: '{6, 7, 8}};
  nested_t nest = '{id: 3, name: "abc", inner: '{id: 4, items: '{9}}};
endpackage

module test_package_structures_with_dynamic_members_take_their_initializers;
  pkg_dynamic_members::queue_bag_t qbag = '{id: 1, items: '{4, 5}};
  pkg_dynamic_members::nested_t nest = '{id: 3, name: "abc", inner: '{id: 4, items: '{9}}};

  initial begin
    $display("package queue member: id=%0d size=%0d [1]=%0d", pkg_dynamic_members::qbag.id,
             pkg_dynamic_members::qbag.items.size(), pkg_dynamic_members::qbag.items[1]);
    $display("package dynamic member: id=%0d size=%0d [2]=%0d", pkg_dynamic_members::dbag.id,
             pkg_dynamic_members::dbag.items.size(), pkg_dynamic_members::dbag.items[2]);
    $display("package nested: id=%0d name=%s inner=%0d %0d", pkg_dynamic_members::nest.id,
             pkg_dynamic_members::nest.name, pkg_dynamic_members::nest.inner.id,
             pkg_dynamic_members::nest.inner.items.size());
    $display("module control: queue=%0d %0d nested=%0d %s %0d", qbag.id, qbag.items.size(), nest.id,
             nest.name, nest.inner.items[0]);
  end
endmodule
