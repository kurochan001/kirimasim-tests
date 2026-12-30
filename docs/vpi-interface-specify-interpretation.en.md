# Specify blocks in interfaces and VPI

[日本語](vpi-interface-specify-interpretation.md)

<a id="interface-specify-path-ownership"></a>

## Two readings of the standard

The diagram in IEEE 1800-2023 clause 37.6 shows a relationship from an interface to its module paths. Clause 37.39 describes an interface-owned path whose `vpiInstance` returns the interface and whose legacy `vpiModule` returns NULL.

Annex A.1.6 defines interface items by enumerating productions that include `module_common_item`. Annex A.1.4 places `specify_block` under `non_port_module_item`. A parser following those productions rejects `specify` inside an interface.
