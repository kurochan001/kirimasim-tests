/*
:name: test_ref_class_property_rebind_wait
:description: A reference to an instance property continues to name the original object across a wait (IEEE 1800-2023 Section 13.5.2)
:tags: ch13
:type: simulation
:lrm: 1800-2023 13.5.2 8.5
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_ref_class_property_rebind_wait.expected
*/
// IEEE 1800-2023 §13.5.2 shares a variable with the caller. The actual is the
// property (§8.5) reached at call time. While the task waits, switch the handle
// and modify the original object via another handle. Check both directions
// before the task returns. Icarus Verilog 13.0 lacks reference port support.

class cell_t;
  int value;
endclass

module test_ref_class_property_rebind_wait;
  cell_t first, second, active;

  task automatic edit(ref int v);
    v = 11;
    #2;
    $display("seen %0d", v);
    v += 5;
    #2;
  endtask

  initial begin
    first = new;
    second = new;
    first.value = 1;
    second.value = 2;
    active = first;
    fork
      edit(active.value);
      begin
        #1;
        active = second;
        $display("first %0d %0d", first.value, active.value);
        first.value = 20;
        #2 $display("later %0d %0d", first.value, active.value);
      end
    join
  end
endmodule
