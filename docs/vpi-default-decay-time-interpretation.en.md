# The VPI property for the default decay time

[日本語](vpi-default-decay-time-interpretation.md)

<a id="optional-directive"></a>

## A value that relies on an informative annex

IEEE 1800-2023 37.5 lists `vpiDefDecayTime` among the properties of a module. The only way to set a default decay time is `` `default_decay_time `` of Annex E.2. Annex E is informative, and the directives in it are not part of the standard. The standard does not say what a simulator without the directive should return.

- Reading a assumes that the simulator provides the directive. `vpiDefDecayTime` gives the value of the directive in effect at each module.
- Reading b takes the directive as optional. A simulator without it may return 0 or another value without violating the standard.

## Test

[`test_vpi_module_default_decay_time`](../tests/ch37/test_vpi_module_default_decay_time.sv) follows reading a. It has two modules under the directives 120 and 50 and checks that each value can be read. The [ledger](interpretation-splits.en.md) lists it as a test that relies on something the standard does not define. A result that differs in this test is not by itself a defect of the simulator.

Until 2027-01-02 this observation was part of [`test_vpi_module_relations`](../tests/ch37/test_vpi_module_relations.sv). With the two apart, that test checks the top module, the clocking blocks, the `alias` statements and the other relations whether or not the directive is provided.

## Observation

kirimasim 0.7.6 (`52ed108f77e2`) warns that it does not apply the directive and returns 0 for both modules.
