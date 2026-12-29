# VPI handles for continuous assignments that read a variable bit

[日本語](vpi-continuous-load-interpretation.md) / [#191](https://github.com/kurochan001/kirimasim-tests/issues/191) / [Interpretation ledger](interpretation-splits.en.md)

<a id="scalar-load"></a>

## Checking a one-bit load

The variable loads in IEEE 1800-2023 §37.21 include both continuous assignments and continuous assignment bits.
Section 37.47 relates a bit to its parent assignment and counts offsets from the least significant bit.
Annex K describes `vpiContAssignBit` as a bit of a vector assignment. A bit-select on the right alone
does not establish that a simulator must return a bit handle for a scalar assignment.
We also checked the [simulator rationale](https://github.com/kurochan001/kirimasim/issues/422).
This interpretation applies only to the test suite.

The [scalar test](../tests/ch37/test_vpi_scalar_continuous_load.sv) uses `assign ov = v[2];`.
It requires exactly one load of `v[2]`. The assignment itself or the parent of its bit must match the
independently located assignment to `ov`. Only a bit is queried for `vpiOffset`. An immediate
`vpi_chk_error` check must rule out an error before comparing the result with zero.
A failed query on the whole assignment can also return zero. The ledger leaves the choice of
representation unresolved. This test alone cannot establish the bit relation.

## Checking bit offsets

The [vector test](../tests/ch37/test_vpi_variable_driver_load_arrays.sv) assigns `v[2:1]` to a two-bit `ov`.
The driver of `v[2]` has offset 2, its load has offset 1 and the load of `v[1]` has offset 0.
Each relation must yield exactly one `vpiContAssignBit`. Returning the source index or always returning
zero fails this test. It provides the evidence for the assignment bit in the §37.21 load group.
