/*
:name: test_string_methods_on_array_elements_and_structure_members
:description: putc changes, and getc, len and toupper read, a string that is an element of a fixed array, a queue or a dynamic array, or a member of an unpacked structure, as they do a string variable
:tags: ch6
:type: simulation
:lrm: 1800-2023 6.16.2 6.16 6.16.3 6.16.1 6.16.4 7.2 7.4 7.5 7.10
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_string_methods_on_array_elements_and_structure_members.expected
*/
// IEEE 1800-2023 §6.16: the string methods apply to any expression of string
// type with the dot notation, so to an element of an array of strings (§7.4,
// §7.5, §7.10) and to a string member of a structure (§7.2) as well. putc
// (§6.16.2) replaces one character of its receiver, which here is the element
// or the member itself; getc (§6.16.3), len (§6.16.1) and toupper (§6.16.4)
// read it. A string variable gets the same calls as the control.

module test_string_methods_on_array_elements_and_structure_members;
  typedef struct { string name; int id; } record_t;
  string fixed [3] = '{"one", "two", "six"};
  string queue [$] = {"aa", "bbb"};
  string dynamic [] = '{"xy"};
  record_t record = '{name: "rec", id: 1};
  string plain = "two";

  initial begin
    fixed[1].putc(0, "T");
    queue[1].putc(1, "X");
    dynamic[0].putc(1, "Z");
    record.name.putc(2, "d");
    plain.putc(0, "T");
    $display("putc: %s %s %s %s control=%s", fixed[1], queue[1], dynamic[0], record.name, plain);
    $display("getc=%0d len=%0d %0d upper=%s %s", fixed[2].getc(1), queue[1].len(),
             record.name.len(), fixed[0].toupper(), record.name.toupper());
  end
endmodule
