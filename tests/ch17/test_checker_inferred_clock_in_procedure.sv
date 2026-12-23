/*
:name: test_checker_inferred_clock_in_procedure
:description: An always_ff procedure of a checker whose event control is a formal that defaults to $inferred_clock runs at the default clocking event of the instance (IEEE 1800-2023 Section 17.4)
:tags: ch17
:type: simulation
:lrm: 1800-2023 17.4 17.5 17.3 16.14.7 14.12
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_checker_inferred_clock_in_procedure.expected
*/
// IEEE 1800-2023 §17.4, §16.14.7: a checker formal that is left to its default
// $inferred_clock stands for the event expression determined at the location
// of the instance, here the default clocking event of the module (§14.12).
// §17.3: the actual is substituted for each reference to the formal in the
// body of the checker, so it is also the event control of a procedure (§17.5).
//
// The checker counts the events of its clock and keeps the last sampled data.
// data is 1 from time 0 and grows by 1 at 12, 22, 32 and 42. The rising edges
// of clk are at 5, 15, 25, 35 and 45, those of slow_clk at 10 and 30. The
// default clocking of the test module is posedge clk, so c_inferred runs 5
// times and takes 5 last, like c_explicit, which passes posedge clk. The
// default clocking of the module other is posedge slow_clk, so its instance
// runs twice and takes 3 last. A tool that does not give the inferred clock to
// the procedure leaves the counts at 0.
//
// The expected output follows the cited clauses: Icarus Verilog 13.0 and
// kirimasim 0.7.1 do not support checker instances, and Verilator 5.054 does
// not support defaults of checker formals.

`timescale 1ns/1ns

checker last_sample(logic [3:0] data, event clock = $inferred_clock,
                    output int events, output logic [3:0] last);
  int n = 0;
  logic [3:0] sample = 0;

  always_ff @(clock) begin
    n <= n + 1;
    sample <= data;
  end

  assign events = n;
  assign last = sample;
endchecker

module other(input logic slow_clk, input logic [3:0] data,
             output int events, output logic [3:0] last);
  default clocking @(posedge slow_clk); endclocking
  last_sample c(.data(data), .events(events), .last(last));
endmodule

module test_checker_inferred_clock_in_procedure;
  logic clk = 0, slow_clk = 0;
  logic [3:0] data = 1;
  int inferred_events, explicit_events, other_events;
  logic [3:0] inferred_last, explicit_last, other_last;

  default clocking @(posedge clk); endclocking

  last_sample c_inferred(.data(data), .events(inferred_events),
                         .last(inferred_last));
  last_sample c_explicit(.data(data), .clock(posedge clk),
                         .events(explicit_events), .last(explicit_last));
  other o(.slow_clk(slow_clk), .data(data), .events(other_events),
          .last(other_last));

  always #5 clk = ~clk;
  always #10 slow_clk = ~slow_clk;

  initial begin
    #2;
    repeat (4) #10 data = data + 1;   // 12, 22, 32 and 42
    #6;                               // 48
    $display("inferred: %0d events, last %0d", inferred_events, inferred_last);
    $display("explicit: %0d events, last %0d", explicit_events, explicit_last);
    $display("other: %0d events, last %0d", other_events, other_last);
    $finish;
  end
endmodule
