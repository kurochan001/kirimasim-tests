# Specify blocks in interfaces and VPI

[日本語](vpi-interface-specify-interpretation.md)

<a id="interface-specify-path-ownership"></a>

## Two readings of the standard

The diagram in IEEE 1800-2023 clause 37.6 shows a relationship from an interface to its module paths. Clause 37.39 describes an interface-owned path whose `vpiInstance` returns the interface and whose legacy `vpiModule` returns NULL.

Annex A.1.6 defines interface items by enumerating productions that include `module_common_item`. Annex A.1.4 places `specify_block` under `non_port_module_item`. A parser following those productions rejects `specify` inside an interface.

The generic suite tests paths declared in a module, including [paths with modport terminals](../tests/ch37/test_vpi_modport_specify_paths_belong_to_enclosing_module.sv). The [two reference inputs and their VPI client](../tools/fixtures/vpi_interface_specify/) retain the clause 37.39 expectations for any implementation that accepts the interface syntax. Ghost, Icarus Verilog 13.0, and Verilator 5.052 and 5.054 rejected those inputs in the recorded comparison. [Run record](../coverage/qualification/vpi-delay-ownership-20261125.json)
