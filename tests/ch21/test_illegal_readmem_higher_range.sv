/*
:name: test_illegal_readmem_higher_range
:description: $readmemh rejects a slice followed by another index (IEEE 1800-2023 Section 21.4)
:tags: ch21
:type: elaboration
:lrm: 1800-2023 21.4
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:should_fail_because: the slice in m[0:1][0] precedes another select
:expected_stderr_regex: test_illegal_readmem_higher_range\.sv:21:
*/
// 21.4 allows a slice on the rightmost specified dimension, even if
// there are trailing unspecified dimensions. Here a further index follows
// the slice, violating both that restriction and the select grammar.

module test_illegal_readmem_higher_range;
  logic [7:0] m[0:1][0:2][0:1];
  initial begin
    $readmemh("words.txt", m[0:1][0]);
  end
endmodule

// Both fixed releases reject the legal slice in the companion test as
// well, so their diagnostics do not distinguish this misuse.
