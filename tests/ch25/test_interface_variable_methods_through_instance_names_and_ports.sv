/*
:name: test_interface_variable_methods_through_instance_names_and_ports
:description: The built-in methods of a queue, a dynamic array and a string declared in an interface give the same results when called through the hierarchical name of the instance and through an interface port as inside the interface
:tags: ch25
:type: simulation
:lrm: 1800-2023 25.3 23.6 7.5.2 7.10.2 7.10.2.1 6.16
:oracle: spec verilator@5.054
:spec_check: ai
:fourstate: no
:nondeterministic: no
:expected_stdout: @test_interface_variable_methods_through_instance_names_and_ports.expected
*/
// IEEE 1800-2023 §23.6 and §25.3: u.q names the variable q of the interface
// instance u, and so does p.q in a module that takes u as the interface port
// p. The methods of a queue (§7.10.2), a dynamic array (§7.5.2) and a string
// (§6.16) apply to such a variable as to any other. The interface prints the
// sizes it sees itself through its own function, and push_back through the
// instance name must change the variable that the other ways see.

interface iface_methods_bus;
  int q [$] = {1, 2};
  int d [] = '{4, 5, 6};
  string s = "abc";

  function string own();
    return $sformatf("q=%0d d=%0d s=%0d", q.size(), d.size(), s.len());
  endfunction
endinterface

module iface_methods_user(iface_methods_bus p);
  function string through_port();
    return $sformatf("q=%0d d=%0d s=%0d", p.q.size(), p.d.size(), p.s.len());
  endfunction
endmodule

module test_interface_variable_methods_through_instance_names_and_ports;
  iface_methods_bus u();
  iface_methods_user m(u);

  initial begin
    $display("inside: %s", u.own());
    $display("instance name: q=%0d d=%0d s=%0d", u.q.size(), u.d.size(), u.s.len());
    $display("port: %s", m.through_port());
    u.q.push_back(3);
    $display("after push_back: inside %s, instance q=%0d [2]=%0d, port %s", u.own(),
             u.q.size(), u.q[2], m.through_port());
  end
endmodule
