/*
:name: test_readmem_slice_before_unspecified_dimension
:description: A memory load can slice the last specified dimension and leave another dimension unspecified
:tags: ch21
:type: simulation
:lrm: 1800-2023 21.4 21.4.3
:oracle: spec
:spec_check: ai
:fourstate: yes
:nondeterministic: no
:expected_stdout: rows=112233 445566
*/
// 21.4 permits m[0:1] because no select follows the slice. The six
// words fill the two rows in order, with the last subscript varying first.
module test_readmem_slice_before_unspecified_dimension;
  logic [7:0] m[0:1][0:2];
  int fd;
  initial begin
    fd = $fopen("words.txt", "w");
    $fdisplay(fd, "11 22 33 44 55 66");
    $fclose(fd);
    $readmemh("words.txt", m[0:1]);
    $display("rows=%h%h%h %h%h%h", m[0][0], m[0][1], m[0][2], m[1][0], m[1][1], m[1][2]);
  end
endmodule
