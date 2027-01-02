# Explicit event controls that name a component of a virtual interface

[日本語](virtual-interface-event-control-interpretation.md)

<a id="explicit-event-control"></a>

## Two readings of "sensitivity lists"

IEEE 1800-2023 25.9 says that the components reached through a virtual interface can be used only in procedural statements, and not in continuous assignments or sensitivity lists. It does not say whether the event control at the head of `always @(posedge v.clk)` or `always_ff @(posedge v.clk)` is such a sensitivity list.

- Reading a takes the event control at the head of a procedure as its sensitivity list. Clause 9.4.2.1 calls explicit lists separated by commas or `or` sensitivity lists, and the note in 9.4.2.2 treats a list at the beginning of an `always` procedure as one. A design with `v.clk` there is a compile-time error.
- Reading b takes the sensitivity lists of 25.9 as those that `always_comb` and `@*` infer. An explicit event control is the timing control of a procedural statement, so it may name `v.clk`, as in an `initial` procedure or a task. The design is legal and runs.

## Tests

[`test_illegal_virtual_interface_component_in_always_event_control`](../tests/ch25/test_illegal_virtual_interface_component_in_always_event_control.sv) and [`test_illegal_virtual_interface_component_in_always_ff`](../tests/ch25/test_illegal_virtual_interface_component_in_always_ff.sv) follow reading a and require an error at the line of the event control. Their expectation stays as it is, and the [ledger of contested readings](interpretation-splits.en.md) lists both. The declaration of the virtual interface `v` initializes it. That happens before any procedure starts (6.21), so the order of assignments at time 0 does not affect the result. A result that differs in these two tests is not by itself a defect of the simulator.

## Observation

kirimasim 0.7.6 (`52ed108f77e2`) follows reading b. [D10 of its behavior list](https://github.com/kurochan001/kirimasim/blob/52ed108f77e2/docs/spec/UNSPECIFIED_BEHAVIOR.md) and [#208](https://github.com/kurochan001/kirimasim/issues/208) record that decision. It accepts both designs and runs them to the end with exit code 0. Verilator 5.054 does the same.

Before 2027-01-02 the tests assigned `v` in the `initial` procedure. On kirimasim the wait started before the assignment and the run stopped at time 0 with `null virtual interface`, so the result did not show whether the design had been accepted.
