/*
:name: test_coverpoint_distinguishes_literal_unknowns_from_evaluated_unknowns
:description: Coverage preserves an explicit unknown literal, excludes an evaluated unknown, and expands wildcard bits
:tags: ch19
:type: simulation
:lrm: 1800-2023 19.5.7 19.5.4
:oracle: spec
:spec_check: ai
:fourstate: yes
:nondeterministic: no
:expected_stdout: @test_coverpoint_distinguishes_literal_unknowns_from_evaluated_unknowns.expected
:expected_stderr_regex: (?m)^(?=[^\n]*(?i:\bwarning\b))(?=[^\n]*(?:\bexpression_bin\b|test_coverpoint_distinguishes_literal_unknowns_from_evaluated_unknowns\.sv:37:))[^\n]+
*/
// IEEE 1800-2023 §19.5.4: by default an integral bin definition can specify
// 4-state values; when it includes an x or z, the bin counts only a sample
// with x or z in the same bit positions (===). §19.5.7 b) 3): when a bins
// element b yields a value with x or z bits, the tool issues a warning and a
// singleton element does not take part in the bin values; wildcard bins are
// exempt. Read on a value written with x or z, the two rules conflict. This
// test applies §19.5.4 to a value written with x or z in the bin definition
// and §19.5.7 b) 3) to a value that yields x or z without one; it is the
// only reading under which both rules take effect. UNKNOWN_BIT gets its x
// from a division by zero (§11.4.2), so expression_bin contains no x or z
// in its text. literal_bin keeps 1x0z and counts only 1x0z; expression_bin
// keeps 2 and drops 1x00 with a warning, so 1x00 counts in no bin. The
// wildcard bin 1?0? matches 8, 9, 12 and 13. Until 2026-12-05 the evaluated
// value was 4'b1000 | 4'b0x00, whose text includes an x.
module test_coverpoint_distinguishes_literal_unknowns_from_evaluated_unknowns;
  localparam logic [3:0] UNKNOWN_BIT = 4'b0100 & (4'd1 / 4'd0);
  logic [3:0] literal_sample;
  logic [3:0] wildcard_sample;
  bit [15:0] matched_values;

  covergroup exact_values;
    point: coverpoint literal_sample {
      bins literal_bin = {4'b1x0z};
      bins expression_bin = {4'd2, (4'b1000 | UNKNOWN_BIT)};
    }
  endgroup
  covergroup mask_values;
    option.per_instance = 1;
    point: coverpoint wildcard_sample {
      wildcard bins masked = {4'b1?0?};
    }
  endgroup

  exact_values exact;
  mask_values mask;
  initial begin
    exact = new;
    literal_sample = 4'b1z0z; exact.sample();
    $display("different unknown kind=%.2f", exact.get_inst_coverage());
    literal_sample = 4'b1x00; exact.sample();
    $display("different unknown positions=%.2f", exact.get_inst_coverage());
    literal_sample = 4'b1x0z; exact.sample();
    $display("unknown sample=%.2f", exact.get_inst_coverage());
    literal_sample = 8; exact.sample();
    $display("coercion control=%.2f", exact.get_inst_coverage());
    literal_sample = 2; exact.sample();
    $display("known sample=%.2f", exact.get_inst_coverage());

    for (int value = 0; value < 16; value++) begin
      mask = new;
      wildcard_sample = 4'(value);
      mask.sample();
      matched_values[value] = mask.get_inst_coverage() == 100.0;
    end
    $display("wildcard matches=%04h", matched_values);
  end
endmodule
