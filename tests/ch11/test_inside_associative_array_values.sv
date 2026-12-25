/*
:name: test_inside_associative_array_values
:description: An associative array in the set of inside stands for the values of its elements, not for its keys, and an empty one adds nothing (IEEE 1800-2023 Section 11.4.13)
:tags: ch11
:type: simulation
:lrm: 1800-2023 11.4.13 7.8
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_inside_associative_array_values.expected
*/
// IEEE 1800-2023 §11.4.13: an unpacked array in the set of inside is traversed
// down to its singular elements, and each is compared with the left operand.
// An associative array (§7.8) is an unpacked array whose elements are the
// stored values; the keys are not elements. by_number has the values 7 and 8
// at the keys 100 and 200, so 200 is not a member. An empty array has no
// element to compare.
//
// Icarus Verilog 13.0 does not parse this operand. Verilator 5.054 rejects it
// with the message that inside is not specified on associative arrays, but
// §11.4.13 speaks of any unpacked array, and §7.8 makes no exception.

module test_inside_associative_array_values;
  int by_name[string] = '{"one": 1, "two": 2, "ten": 10};
  int by_number[int] = '{100: 7, 200: 8};
  int empty[int];

  initial begin
    $display("by name: %b %b %b", 2 inside {by_name}, 10 inside {by_name},
             3 inside {by_name});
    $display("by number: %b %b", 8 inside {by_number}, 200 inside {by_number});
    $display("with other items: %b %b", 3 inside {by_name, [3:5]},
             7 inside {5, by_number});
    $display("empty: %b %b", 0 inside {empty}, 4 inside {empty, 4});
    by_name.delete("two");
    by_name["six"] = 6;
    $display("changed: %b %b", 2 inside {by_name}, 6 inside {by_name});
  end
endmodule
