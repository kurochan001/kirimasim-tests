/*
:name: test_class_property_string_containers_hold_full_strings
:description: The elements of string queues and dynamic arrays held in class properties, initialized or filled later, are strings whose len, toupper and copies give their full text
:tags: ch8
:type: simulation
:lrm: 1800-2023 8.7 8.9 6.16 6.16.1 6.16.4 7.5 7.10
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_class_property_string_containers_hold_full_strings.expected
*/
// IEEE 1800-2023 §8.7: new gives each instance property the value of its
// initializer; §8.9: a static property gets its initializer once. The
// elements of a queue (§7.10) or a dynamic array (§7.5) of strings are
// strings, so len() (§6.16.1) and toupper() (§6.16.4) apply to them, and a
// string variable assigned from an element holds the same text. The class
// has an initialized string queue, one filled later, an initialized static
// string queue and an initialized string dynamic array; an element pushed
// onto the initialized queue later must behave the same.

class string_lists;
  string initialized [$] = {"ab", "cde"};
  string filled [$];
  static string shared [$] = {"fg", "hij"};
  string dynamic [] = '{"kl", "mnop"};
endclass

module test_class_property_string_containers_hold_full_strings;
  string_lists h;
  string copy;

  initial begin
    h = new;
    h.filled.push_back("qrs");
    copy = h.initialized[1];
    $display("initialized: %s len=%0d copy=%s/%0d upper=%s", h.initialized[1],
             h.initialized[1].len(), copy, copy.len(), h.initialized[1].toupper());
    $display("filled: len=%0d upper=%s", h.filled[0].len(), h.filled[0].toupper());
    $display("static: len=%0d dynamic: len=%0d upper=%s", string_lists::shared[1].len(),
             h.dynamic[1].len(), h.dynamic[1].toupper());
    h.initialized.push_back("tuvw");
    $display("pushed later: len=%0d upper=%s", h.initialized[2].len(), h.initialized[2].toupper());
  end
endmodule
