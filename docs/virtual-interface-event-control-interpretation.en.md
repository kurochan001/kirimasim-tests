# Explicit event controls that name a component of a virtual interface

[日本語](virtual-interface-event-control-interpretation.md)

<a id="explicit-event-control"></a>

## Two readings of "sensitivity lists"

IEEE 1800-2023 25.9 says that the components reached through a virtual interface can be used only in procedural statements, and not in continuous assignments or sensitivity lists. It does not say whether the event control at the head of `always @(posedge v.clk)` or `always_ff @(posedge v.clk)` is such a sensitivity list.

- Reading a takes the event control at the head of a procedure as its sensitivity list. Clause 9.4.2.1 calls explicit lists separated by commas or `or` sensitivity lists, and the note in 9.4.2.2 treats a list at the beginning of an `always` procedure as one. A design with `v.clk` there is a compile-time error.
- Reading b takes the sensitivity lists of 25.9 as those that `always_comb` and `@*` infer. An explicit event control is the timing control of a procedural statement, so it may name `v.clk`, as in an `initial` procedure or a task. The design is legal and runs.

## Tests

[`test_illegal_virtual_interface_component_in_always_event_control`](../tests/ch25/test_illegal_virtual_interface_component_in_always_event_control.sv) and [`test_illegal_virtual_interface_component_in_always_ff`](../tests/ch25/test_illegal_virtual_interface_component_in_always_ff.sv) follow reading a and require an error at the line of the event control. They stay as they are, and the [ledger of contested readings](interpretation-splits.en.md) lists both. A result that differs in these two tests is not by itself a defect of the simulator.

## Observation

kirimasim `053feadaa250` follows reading b. [D10 of its behavior list](https://github.com/kurochan001/kirimasim/blob/053feadaa250/docs/spec/UNSPECIFIED_BEHAVIOR.md) and [#208](https://github.com/kurochan001/kirimasim/issues/208) record that decision. Both tests stop at time 0 with `null virtual interface` and exit code 1, because the wait starts before the `initial` procedure assigns `v`. Verilator 5.054 accepts both designs too.
