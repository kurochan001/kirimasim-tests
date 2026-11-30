/*
:name: test_finish_diagnostic_two_reports_time_location_memory_and_cpu
:description: A level-two finish reports time, location, memory and CPU statistics and ends simulation
:tags: ch20
:type: simulation
:lrm: 1800-2023 20.2
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_exit: 0
:expected_stdout: @test_finish_diagnostic_two_reports_time_location_memory_and_cpu.expected
:expected_stderr_regex: \A(?=[\s\S]*(?im:^[^\n]*(?:\$finish\b|simulation time)[^\n]*\b37\b))(?=[\s\S]*(?im:^[^\n]*(?:\.sv:20\b|\blocation\b)))(?=[\s\S]*(?im:^(?=[^\n]*\d)[^\n]*(?:\b(?:memory|RSS|heap)\b|\b\d+(?:\.\d+)?\s*(?:[KMGT]i?B|bytes)\b)))(?=[\s\S]*(?im:^(?=[^\n]*\d)[^\n]*\b(?:CPU|processor)\b))
*/
// IEEE 1800-2023 §20.2 Table 20-1: $finish(2) prints the simulation time and
// the location, and statistics about the memory and the CPU time used. The
// standard fixes these facts, not their wording, their stream or how they
// are laid out on lines, so the messages of the run are matched one fact at a
// time: the time 37 with $finish or "simulation time", the location (line 20
// or the word location), a line with a number and either a word for memory
// or a size in bytes (such as 17 MB), and a line with a number and CPU or
// processor. The only output of the design itself is the line before
// $finish; a runner removes what the tool prints around it.
`timescale 1ns/1ns
module test_finish_diagnostic_two_reports_time_location_memory_and_cpu;
  initial begin
    #37;
    $display("finish request at %0d", $time);
    $finish(2);
    #5 $display("execution after finish");
  end
endmodule
