/*
:name: test_ordering_methods_on_one_row
:description: The ordering methods work on one row of an array of arrays, a fixed-size row or a queue, and leave the other rows alone (IEEE 1800-2023 Section 7.12.2)
:tags: ch7
:type: simulation
:lrm: 1800-2023 7.12.2 7.4.5
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_ordering_methods_on_one_row.expected
*/
// IEEE 1800-2023 §7.12.2: the ordering methods reorder the elements of any
// unpacked array, of fixed or dynamic size, except an associative array. An
// element of an array of arrays is itself an unpacked array (§7.4.5), so sort,
// rsort and reverse apply to one row, here selected by a constant or a
// variable. Each call changes only that row. The rows are three ints or a
// queue.
//
// Icarus Verilog 13.0 does not parse the ordering methods after a select.

module test_ordering_methods_on_one_row;
  int grid[2][3] = '{'{1, 3, 2}, '{6, 4, 5}};
  int lists[2][$] = '{'{9, 7, 8}, '{3, 1, 2}};
  int row = 1;

  function automatic string text();
    text = "";
    foreach (grid[i, j]) text = {text, $sformatf(" %0d", grid[i][j])};
    text = {text, " |"};
    foreach (lists[i, j]) text = {text, $sformatf(" %0d", lists[i][j])};
  endfunction

  initial begin
    grid[row].sort();
    $display("sort:   %s", text());
    grid[0].reverse();
    $display("reverse:%s", text());
    lists[0].rsort();
    $display("rsort:  %s", text());
    lists[row].sort() with (-item);
    $display("with:   %s", text());
  end
endmodule
