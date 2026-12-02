/*
:name: test_class_property_queue_initializers_keep_element_types
:description: The elements of initialized queue properties of a class keep the element type of the queue, real, shortreal, enumeration, byte or structure, in each new object and in elements pushed later
:tags: ch8
:type: simulation
:lrm: 1800-2023 8.7 7.10 7.10.2.7 6.12 6.19 7.2
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_class_property_queue_initializers_keep_element_types.expected
*/
// IEEE 1800-2023 §8.7: new gives each instance property the value of its
// initializer. A queue (§7.10) holds elements of its declared type, so the
// elements of a real queue keep their fractions (§6.12), a shortreal queue
// its single-precision values, an enumeration queue its names (§6.19) and a
// structure queue its members (§7.2); push_back (§7.10.2.7) adds an element
// of the same type. A real queue declared in the module, and a real queue
// property filled later, are the controls.

class typed_queues;
  typedef enum {LOW, MID, HIGH} level_t;
  typedef struct { int x; string tag; } entry_t;
  real reals [$] = {1.5, -2.25};
  shortreal shorts [$] = {0.75};
  level_t levels [$] = {MID, HIGH};
  byte bytes [$] = {8'h41, 8'h42};
  entry_t entries [$] = '{'{x: 1, tag: "one"}, '{x: 2, tag: "two"}};
  real filled [$];
endclass

module test_class_property_queue_initializers_keep_element_types;
  real control [$] = {1.5, -2.25};
  typed_queues first, second;

  initial begin
    first = new;
    second = new;
    first.reals.push_back(3.125);
    first.filled.push_back(-0.5);
    $display("real: %0.3f %0.3f pushed=%0.3f filled=%0.3f control=%0.3f", first.reals[0],
             first.reals[1], first.reals[2], first.filled[0], control[1]);
    $display("shortreal: %0.2f enum: %s %s byte: %c%c", second.shorts[0], second.levels[0].name(),
             second.levels[1].name(), second.bytes[0], second.bytes[1]);
    $display("structure: %0d %s second object reals: %0d %0.3f", second.entries[1].x,
             second.entries[1].tag, second.reals.size(), second.reals[1]);
  end
endmodule
