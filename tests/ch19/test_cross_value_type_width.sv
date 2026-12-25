/*
:name: test_cross_value_type_width
:description: $bits of CrossValType in the body of a cross is the total width of its coverpoints, and a bin function can compute with it (IEEE 1800-2023 Section 19.6.1.3)
:tags: ch19
:type: simulation
:lrm: 1800-2023 19.6.1.3 19.6.1.4 20.6.2
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_cross_value_type_width.expected
*/
// IEEE 1800-2023 §19.6.1.3: CrossValType is an unpacked structure with one
// member for each coverpoint of the cross, here 3 and 2 bits wide, so $bits
// (§20.6.2) of the type is 5. The function gives the bin width the tuple <5,
// 1> (§19.6.1.4). The other tuples have no bin, because cross_retain_auto_bins
// is 0. A tool that takes the size of the type as 0 gives the bin the tuple
// <0, 1>.
//
// Icarus Verilog 13.0 does not support covergroups, and Verilator 5.054 does
// not support the arguments of get_inst_coverage on a cross, so the expected
// output follows the cited clauses.

module test_cross_value_type_width;
  bit [2:0] a;
  bit [1:0] b;

  covergroup cg;
    ca: coverpoint a;
    cb: coverpoint b;
    axb: cross ca, cb {
      option.cross_retain_auto_bins = 0;
      function CrossQueueType by_width();
        by_width.push_back('{$bits(CrossValType), 1});
      endfunction
      bins width = by_width();
    }
  endgroup

  cg g = new;
  int covered, total;

  task sample(bit [2:0] x, bit [1:0] y);
    a = x;
    b = y;
    g.sample();
    void'(g.axb.get_inst_coverage(covered, total));
    $display("<%0d,%0d>: %0d of %0d", x, y, covered, total);
  endtask

  initial begin
    sample(0, 1);
    sample(5, 0);
    sample(5, 1);
  end
endmodule
