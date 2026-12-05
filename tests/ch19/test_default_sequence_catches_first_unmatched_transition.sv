/*
:name: test_default_sequence_catches_first_unmatched_transition
:description: An illegal default sequence reports an unmatched transition after a known sequence
:tags: ch19
:type: simulation
:lrm: 1800-2023 19.5 19.5.2 19.5.6
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_default_sequence_catches_first_unmatched_transition.expected
:expected_stderr_regex: (?i:\b(?:error|fatal)\b)
*/
// IEEE 1800-2023 §19.5.2, §19.5.6: default sequence collects every
// transition that no other transition bin covers, and an illegal transition
// bin issues a run-time error when such a transition occurs. 1 => 2 is the
// bin known_path; 2 => 5 matches no other bin, so it is caught by
// unmatched_path and the run reports an error. The standard does not fix the
// form of the run-time error, such as the name of the bin in it, so the
// messages of the run are checked only for an error. Until 2026-12-05 the
// test required the name unmatched_path in the error line.
`timescale 1ns/1ns
module test_default_sequence_catches_first_unmatched_transition;
  bit [2:0] value;
  covergroup monitor;
    transitions: coverpoint value {
      bins known_path = (1 => 2);
      illegal_bins unmatched_path = default sequence;
    }
  endgroup
  monitor recorder;

  initial begin
    recorder = new;
    value = 1; recorder.sample();
    value = 2; recorder.sample();
    $display("known sequence accepted");
    #1 value = 5; recorder.sample();
    #1 $finish(0);
  end
endmodule
