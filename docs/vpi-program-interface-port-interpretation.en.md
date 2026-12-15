# Program interface ports and VPI

[日本語](vpi-program-interface-port-interpretation.md)

<a id="program-interface-port-ownership"></a>

## Diagram relations and port connections

The diagram in IEEE 1800-2023 clause 37.9 shows iterations from a program to an interface and an interface array, with `vpiInstance` in the reverse direction. The program-item grammar in 24.3 and Annex A.1.7 omits interface instantiation. Program ports can connect interfaces instantiated outside the program. Clause 37.10 says that `vpiInstance` returns the immediate instance in which an object is instantiated.

- Reading a includes connected ports in the iterations shown in 37.9. Under this reading, `vpiInstance` returns the program from objects obtained through those iterations and returns the declaring instance from a separately obtained physical instance.
- Reading b applies the diagram to instances owned by the program. Connecting an external interface through a port preserves its ownership, and this reading finds no requirement to create a separate program-side object for the iteration.

The two interpretation probes follow reading a with scalar and array connections. Ghost read the expected HDL values, returned the declaring module as the owner of the physical instances, and returned empty iterations from the program. Ghost and Slang 12.0.0 rejected a control that instantiates an interface directly in the program body. [Observed results](../coverage/qualification/vpi-program-checkpoint-20261125-ghost-observations.json)

`SV2023-37.9-EXTRACT-DIAGRAM-010` through `013` remain unmapped pending clarification of the diagram's application to ports. The existing seeded [ownership reference](../tests/ch37/vpi_interface_ownership/) exercises traversal after its model explicitly attaches objects to a program. It supplies a control for a model that already has program-owned objects. The standard interpretation issue remains open. [Issue #137](https://github.com/kurochan001/kirimasim-tests/issues/137)

## Independent port-connection probes

The scalar and array probes share `program_vpi/probe.c` and run before the program's last initial process ends. They check two connections to the same actual and a third connection to a decoy. The table lists the parts of the requirement registry that the probes observe. The probes are supplemental tests in the Nightly normative test-count report.

| Observation | Requirement IDs |
| --- | --- |
| Interface-port type and the low connection from a port | `SV2023-37.14-EXTRACT-PORT-FORMAL-TYPE`, `SV2023-37.14-EXTRACT-DIAGRAM-010`, `SV2023-37.15-EXTRACT-DIAGRAM-001` |
| IO declaration expression and actual interface reached from both reference paths | `SV2023-37.13-EXTRACT-DIAGRAM-009`, `SV2023-37.15-EXTRACT-DIAGRAM-009` |
| Object identity between handles and the module that owns the actual | `SV2023-38.3-EXTRACT-COMPARE-SIGNATURE`, `SV2023-38.3-EXTRACT-CURRENT-OBJECT-IDENTITY`, `SV2023-37.10-EXTRACT-MODULE-ENCLOSURE` |
| Indexed lookup of array elements against the elements obtained by name | `SV2023-37.11-EXTRACT-DIAGRAM-002`, `SV2023-38.19-EXTRACT-INDEX-SIGNATURE` |

The December 16 Ghost rerun passed the scalar probe and failed the array probe's distinct-object checks. A reduced VPI example reproduced the comparison of distinct sibling arrays as equal. Both diagram probes returned observation O on the same build. [Targeted results](../coverage/qualification/vpi-program-20261216-ghost.json)

The December 14 Nightly recorded an unavailable scalar VPI header capability on Icarus and a compile failure for its array probe. Verilator failed during compilation, and Xezim produced different output. Kirimasim and Lyra reported the VPI probes as unsupported. [Nightly run](https://github.com/kurochan001/kirimasim-tests/actions/runs/49246022098)
