/*
:name: test_readmemb_stops_after_enum_value_beyond_base_range
:description: A binary memory load stops when an enum word exceeds its base range
:tags: ch21
:type: simulation
:lrm: 1800-2023 21.4.2
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_readmemb_stops_after_enum_value_beyond_base_range.expected
:expected_stderr_regex: (?im)^(?=[^\n]*\b(?:error|fatal)\b)(?=[^\n]*(?:enum|readmemb))(?=[^\n]*(?:range|width|value))[^\n]+
*/
module test_readmemb_stops_after_enum_value_beyond_base_range;
  typedef enum bit [2:0] {EMPTY = 0, FIRST = 2, KEEP = 4, LATER = 7} word_t;
  word_t words[0:2];

  initial begin
    int file;
    foreach (words[i])
      words[i] = KEEP;
    file = $fopen("enum_b_range.mem", "w");
    if (file == 0)
      $fatal(1, "cannot create enum memory fixture");
    $fdisplay(file, "010 1111 111");
    $fclose(file);

    $readmemb("enum_b_range.mem", words);
  end

  // An error may terminate the initial process before the next statement.
  final begin
    $display("first=%0d later stayed=%0d later loaded=%0d",
             words[0] == FIRST, words[2] == KEEP, words[2] == LATER);
    if (words[1] != KEEP)
      $display("out-of-range word was stored: %0d", words[1]);
  end
endmodule
