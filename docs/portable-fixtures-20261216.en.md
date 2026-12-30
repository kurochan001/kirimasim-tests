# Test review of December 16, 2026

[日本語](portable-fixtures-20261216.md)

Compare the [original inputs](https://github.com/kurochan001/kirimasim-tests/tree/9d07415b3987136736da33df8aab504ce2529c6a/tests) with the [fixture changes](https://github.com/kurochan001/kirimasim-tests/commit/2ad2d548f45a5c773cfde85fa11649c47e692b0c). Clause numbers refer to IEEE 1800-2023.

## Identifiers, path conditions and connections

- [#143](https://github.com/kurochan001/kirimasim-tests/issues/143) replaces the reserved word `include` with `celldefine` in the [directive test](../tests/ch22/test_ifdef_directive_names_not_defined.sv). Clause 22.6 leads to the third branch. Removing the definition of A changes only the final expression to false.
- [#145](https://github.com/kurochan001/kirimasim-tests/issues/145) uses repeated concatenation in a [state-dependent path](../tests/ch30/test_A_extra_module_path.sv) consistent with both 30.4.4.1 and A.8.4. The test leaves design function calls and delay selection outside its scope.
- [#146](https://github.com/kurochan001/kirimasim-tests/issues/146) removes explicit signing from the [interconnect declaration](../tests/ch6/test_interconnect_declaration_generic_forms.sv) under 6.7.1. The ports remain signed, so the receiver still reads −3. kirimasim parses the declaration but lacks runtime support.

<a id="bindings"></a>

## Duplicate cells and explicit configuration

The original test for [#144](https://github.com/kurochan001/kirimasim-tests/issues/144) defined a module twice in one file and required both the later definition and a warning under 33.3.1.1. How this interacts with the naming restriction in 3.13 a) remains open. The [new configuration](../tests/ch33/test_config_swaps_cell_bindings_in_work.sv) swaps distinctly named cells per instance. It prints `left=2b right=1a`, or `left=1a right=2b` with the configuration removed. The duplicate-definition requirement remains on interpretation hold and receives no credit from this test.

## Drive strengths

The suite separates [scalar drive strength](../tests/ch10/test_scalar_continuous_drive_strength_resolves_against_pull_driver.sv), [individual net bits](../tests/ch10/test_continuous_strength_on_individual_net_bits.sv) and [supply sources](../tests/ch10/test_scalar_drive_strength_from_supply_sources.sv).

<a id="limits"></a>

## Sums with a negative limit

For `$setuphold` in [#148](https://github.com/kurochan001/kirimasim-tests/issues/148), clause 31.3.3 requires a sum greater than one precision unit when a limit is negative. Some implementations read this as a static constraint. The clause specifies no mandatory rejection or diagnostic wording. Clause 31.9.1 rules out violations in windows shorter than two precision units and addresses inconsistent limits. Whether an isolated check requires a warning remains open.

<a id="recrem"></a>

## Recovery and removal event order

At a sum of two precision units we enable negative timing. For [negative recovery](../tests/ch31/test_recrem_negative_recovery_two_tick_window.sv) the clock edge precedes reset release. For [negative removal](../tests/ch31/test_recrem_negative_removal_two_tick_window.sv) reset release precedes the clock edge. Of the event gaps of three, four and five ticks, only four gives a violation. Execution credit requires both directions to pass in the same run.
