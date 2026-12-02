/*
:name: test_interface_variable_array_and_string_methods
:description: Array reduction and ordering methods and string methods applied to variables of an interface give the same results inside an interface function and through the instance name as on module variables
:tags: ch25
:type: simulation
:lrm: 1800-2023 25.7 23.6 7.12.1 7.12.3 6.16.4 6.16.5 6.16.8 6.19.5.2
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_interface_variable_array_and_string_methods.expected
*/
// IEEE 1800-2023 §25.7 and §23.6: an interface function names the interface's
// variables directly, and the module names them through the instance. The
// array reduction methods sum and product (§7.12.3), the locator methods min
// and max (§7.12.1), the string methods toupper, tolower and substr (§6.16.4,
// §6.16.5, §6.16.8) and the enumeration methods name and next (§6.19.5.2)
// apply to these variables as to any other. The module has the same variables
// as the control. The enumeration methods are a second control: they need no
// array or string storage.

interface iface_method_values;
  typedef enum {RED, GREEN, BLUE} color_t;
  color_t c = GREEN;
  int arr [4] = '{3, 1, 4, 2};
  int q [$] = {5, 9, 2};
  string s = "MixEd";

  function string report();
    return $sformatf({"sum=%0d product=%0d min=%0d max=%0d qsum=%0d ",
                      "upper=%s lower=%s part=%s color=%s %s"},
                     arr.sum(), arr.product(), arr.min()[0], arr.max()[0], q.sum(),
                     s.toupper(), s.tolower(), s.substr(1, 3), c.name(), c.next().name());
  endfunction
endinterface

module test_interface_variable_array_and_string_methods;
  iface_method_values u();
  int arr [4] = '{3, 1, 4, 2};
  string s = "MixEd";

  initial begin
    $display("inside: %s", u.report());
    $display("instance name: sum=%0d max=%0d qsum=%0d upper=%s part=%s color=%s",
             u.arr.sum(), u.arr.max()[0], u.q.sum(), u.s.toupper(), u.s.substr(1, 3),
             u.c.name());
    $display("module control: sum=%0d max=%0d upper=%s part=%s", arr.sum(), arr.max()[0],
             s.toupper(), s.substr(1, 3));
  end
endmodule
