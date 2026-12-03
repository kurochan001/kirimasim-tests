/*
:name: test_vcd_dumpvars_selects_single_bit_with_nonzero_vector_indices
:description: Dumping a named scalar driven by a nonzero-index vector bit records only that bit's changes
:tags: ch21
:type: simulation
:lrm: 1800-2023 21.7.1.2 21.7.2.3
:oracle: spec iverilog@13.0
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_vcd_dumpvars_selects_single_bit_with_nonzero_vector_indices.expected
*/
`timescale 1ns/1ns
module test_vcd_dumpvars_selects_single_bit_with_nonzero_vector_indices;
  logic [5:2] value;
  wire [5:2] bus = value;
  logic selected_bit;
  assign selected_bit = bus[4];

  initial begin
    int fd, width, declarations, narrow, changes_high, changes_low;
    string word, kind, id_code, signal_name, selected_code;
    value = '0;
    $dumpfile("one_bit.vcd");
    // Pass a variable identifier as in §21.7.1.2.
    $dumpvars(0, selected_bit);
    #2 value[5] = 1;
    #2 value[4] = 1;
    #2 value[3] = 1;
    #2 value[4] = 0;
    #2 $dumpflush;
    fd = $fopen("one_bit.vcd", "r");
    if (fd == 0)
      $fatal(1, "could not open selected-bit waveform");

    while ($fscanf(fd, "%s", word) == 1 && word != "$enddefinitions") begin
      if (word == "$var" &&
          $fscanf(fd, "%s %d %s %s", kind, width, id_code, signal_name) == 4) begin
        declarations++;
        if (width == 1 && signal_name == "selected_bit") begin
          narrow++;
          selected_code = id_code;
        end
      end
    end

    while ($fscanf(fd, "%s", word) == 1) begin
      if (word == {"1", selected_code})
        changes_high++;
      else if (word == {"0", selected_code})
        changes_low++;
    end
    $fclose(fd);
    $display("declarations=%0d scalar=%0d high=%0d low=%0d",
             declarations, narrow, changes_high, changes_low);
  end
endmodule
