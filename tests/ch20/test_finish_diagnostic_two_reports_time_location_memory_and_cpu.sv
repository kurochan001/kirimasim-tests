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
:args: +finish_level_one
:expected_exit: 0
:expected_stdout: @test_finish_diagnostic_two_reports_time_location_memory_and_cpu.expected
:expected_stderr_regex: \A(?=[\s\S]*(?im:^[^\n]*(?:\$finish\b|simulation time)[^\n]*\b37\b))(?=[\s\S]*(?im:^[^\n]*(?:\.sv[:(]\d+\b|\blocation\b)))
*/
// IEEE 1800-2023 §20.2 Table 20-1. Both runs terminate at time 37.
// The level-one run controls for CPU and memory totals reported on exit
// independently of the task. Level two must add the two kinds of statistics.
// The generic runner checks level one. The dedicated checker runs both levels.
`timescale 1ns/1ns
module test_finish_diagnostic_two_reports_time_location_memory_and_cpu;
  initial begin
    #37;
    $display("finish request at %0d", $time);
    if ($test$plusargs("finish_level_one"))
      $finish(1);
    else
      $finish(2);
    #5 $fatal(1, "execution after finish");
  end
endmodule
