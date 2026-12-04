/*
:name: test_vcd_vector_net_bits_keep_declared_indices
:description: the bits of a descending and an ascending vector net with nonzero indices read back from the VCD file under their declared indices, whether the dumper declares each net as one vector or each of its bits separately (IEEE 1800-2023 Section 21.7.2.3)
:tags: ch21
:type: simulation
:lrm: 1800-2023 21.7.2.3 21.7.1.2 21.7.2.2
:oracle: spec iverilog@13.0
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_vcd_vector_net_bits_keep_declared_indices.expected
*/
// IEEE 1800-2023 §21.7.2.3: in a $var declaration the msb index is the most
// significant index and the lsb index the least significant one, and c) the
// individual bits of vector nets can be dumped individually. A dumper may so
// declare bus [7:4] either as one 4-bit reference bus [7:4] or as four 1-bit
// references bus [7] to bus [4]; the reference may also be the bare name.
// The test accepts each form and reads every declared bit back under its own
// index. bus is descending, asc ascending ([2:5], asc[2] most significant),
// and asc[2] to asc[5] follow drive[4] to drive[7], so each bit of asc
// copies a bit of bus at the other end. $dumpvars names the two nets
// (§21.7.1.2) one time unit after time 0, so that the dump starts from
// settled values. A vector value shorter than its size is extended on the
// left (§21.7.2.2). The test prints the changes of each bit in index order,
// as time=value; a bit that no declaration covers is reported as missing.
`timescale 1ns/1ns

module test_vcd_vector_net_bits_keep_declared_indices;
  logic [7:4] drive = 4'b0000;
  wire [7:4] bus = drive;
  wire [2:5] asc = {drive[4], drive[5], drive[6], drive[7]};

  // Tracked bits: 0..3 are bus[7]..bus[4], 4..7 are asc[2]..asc[5].
  string code_of[8], trace[8], last[8];
  int pos_of[8], width_of[8];

  function automatic int slot(input string name, input int index);
    if (name == "bus" && index <= 7 && index >= 4) return 7 - index;
    if (name == "asc" && index >= 2 && index <= 5) return index + 2;
    return -1;
  endfunction

  // Record one $var reference: a bare name, name[msb:lsb] or name[bit].
  task automatic declare(input string reference, input string code, input int width);
    int open, colon, msb, lsb, first, step;
    string name, bracketed;
    open = -1;
    colon = -1;
    for (int i = 0; i < reference.len(); i++)
      if (reference[i] == "[" && open < 0) open = i;
      else if (reference[i] == ":" && open >= 0) colon = i;
    if (open < 0) name = reference;
    else name = reference.substr(0, open - 1);
    if (name == "bus") first = 7;
    else if (name == "asc") first = 2;
    else return;
    step = name == "bus" ? -1 : 1;
    if (open < 0) begin
      msb = first;
      lsb = first + 3 * step;
    end else begin
      bracketed = reference.substr(open + 1, reference.len() - 2);
      if (colon < 0) begin
        if ($sscanf(bracketed, "%d", msb) != 1) return;
        lsb = msb;
      end else if ($sscanf(bracketed, "%d:%d", msb, lsb) != 2) begin
        return;
      end
    end
    if (width != (msb > lsb ? msb - lsb : lsb - msb) + 1) return;
    for (int i = 0; i < 4; i++) begin
      int index = first + i * step;
      bit inside_range = msb >= lsb ? index <= msb && index >= lsb
                                    : index >= msb && index <= lsb;
      if (inside_range) begin
        code_of[slot(name, index)] = code;
        pos_of[slot(name, index)] = msb >= lsb ? index - lsb : lsb - index;
        width_of[slot(name, index)] = width;
      end
    end
  endtask

  task automatic change(input string value, input string code, input int timestamp);
    for (int b = 0; b < 8; b++) begin
      string extended, bit_value;
      if (code_of[b] != code) continue;
      extended = value;
      while (extended.len() < width_of[b]) begin
        string fill = extended.substr(0, 0);
        if (fill != "x" && fill != "X" && fill != "z" && fill != "Z") fill = "0";
        extended = {fill, extended};
      end
      bit_value = extended.substr(width_of[b] - 1 - pos_of[b], width_of[b] - 1 - pos_of[b]);
      if (bit_value != last[b]) begin
        trace[b] = {trace[b], $sformatf(" %0d=%s", timestamp, bit_value)};
        last[b] = bit_value;
      end
    end
  endtask

  task automatic inspect_dump;
    integer fd, timestamp, parsed_time, width;
    string item, var_type, code, reference, word;
    bit recording;

    fd = $fopen("vector_bits.vcd", "r");
    if (!fd) $fatal(1, "cannot read the VCD file");
    timestamp = 0;
    while ($fscanf(fd, "%s", item) == 1) begin
      if (item == "$var") begin
        if ($fscanf(fd, "%s %d %s", var_type, width, code) != 3) continue;
        reference = "";
        while ($fscanf(fd, "%s", word) == 1 && word != "$end") reference = {reference, word};
        declare(reference, code, width);
      end else if (item == "$comment") begin
        while ($fscanf(fd, "%s", word) == 1 && word != "$end") ;
      end else if (item == "$enddefinitions") begin
        recording = 1;
      end else if (!recording) begin
        continue;
      end else if ($sscanf(item, "#%d", parsed_time) == 1) begin
        timestamp = parsed_time;
      end else if (item[0] == "b" || item[0] == "B") begin
        if ($fscanf(fd, "%s", code) == 1) change(item.substr(1, item.len() - 1), code, timestamp);
      end else if (item[0] == "r" || item[0] == "R") begin
        void'($fscanf(fd, "%s", code));
      end else if (item.len() > 1 && item[0] != "$") begin
        change(item.substr(0, 0), item.substr(1, item.len() - 1), timestamp);
      end
    end
    $fclose(fd);
    for (int b = 0; b < 8; b++) begin
      if (code_of[b] == "") trace[b] = " missing";
      if (b < 4) $display("bus[%0d]%s", 7 - b, trace[b]);
      else $display("asc[%0d]%s", b - 2, trace[b]);
    end
  endtask

  initial begin
    $dumpfile("vector_bits.vcd");
    #1 $dumpvars(0, bus, asc);
    #2 drive = 4'b1000;
    #2 drive = 4'b1100;
    #2 drive = 4'b0110;
    #2 drive = 4'b0011;
    #2 $dumpflush;
    inspect_dump();
    $finish(0);
  end
endmodule
