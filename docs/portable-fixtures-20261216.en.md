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

For [#147](https://github.com/kurochan001/kirimasim-tests/issues/147), clause 10.3.4 gives no explicit requirement to reject strength specifications on whole vectors or supply nets. Execution credit requires three passes in one run covering [resolution against a pull driver](../tests/ch10/test_scalar_continuous_drive_strength_resolves_against_pull_driver.sv), [independent bit strengths](../tests/ch10/test_continuous_strength_on_individual_net_bits.sv) and [supply rails as sources](../tests/ch10/test_scalar_drive_strength_from_supply_sources.sv). Ghost prints the correct bit values but loses the individual strengths.

<a id="limits"></a>

## Sums with a negative limit

For `$setuphold` in [#148](https://github.com/kurochan001/kirimasim-tests/issues/148), clause 31.3.3 requires a sum greater than one precision unit when a limit is negative. Some implementations read this as a static constraint. The clause specifies no mandatory rejection or diagnostic wording. Clause 31.9.1 rules out violations in windows shorter than two precision units and addresses inconsistent limits. Whether an isolated check requires a warning remains open.

The [sum of −3](../tests/ch31/test_setuphold_negative_sum_below_precision.sv) and [sum of 1](../tests/ch31/test_setuphold_negative_sum_at_one_precision_unit.sv) cases permit warnings and require simulation to reach the display. Ghost rejects both. The interpretation ledger records this difference. Only the [sum of 2](../tests/ch31/test_setuphold_negative_sum_two_precision_units.sv) case with negative timing enabled counts toward the requirement. For a clock edge at time 20 and data transitions at 15, 16 and 17, only the interior transition at 16 toggles its notifier.

See the results for [kirimasim](../coverage/results/portable-fixtures-20261216-kirimasim.json), [Ghost](../coverage/results/portable-fixtures-20261216-ghost.json), [Icarus Verilog](../coverage/results/portable-fixtures-20261216-icarus.json) and [Verilator](../coverage/results/portable-fixtures-20261216-verilator.json). The runs include eleven additional tests that share the changed clause 22 include search directory.

<a id="recrem"></a>

## Recovery and removal event order

[#149](https://github.com/kurochan001/kirimasim-tests/issues/149) separates the `$recrem` checks under 31.3.6 and 31.9.1. At a sum of one precision unit the [negative recovery](../tests/ch31/test_recrem_negative_recovery_sum_at_one_precision_unit.sv) and [negative removal](../tests/ch31/test_recrem_negative_removal_sum_at_one_precision_unit.sv) cases allow warnings and check that simulation starts. Ghost rejects both. The interpretation ledger records this difference.

At a sum of two precision units we enable negative timing. For [negative recovery](../tests/ch31/test_recrem_negative_recovery_two_tick_window.sv) the clock edge precedes reset release. For [negative removal](../tests/ch31/test_recrem_negative_removal_two_tick_window.sv) reset release precedes the clock edge. Of the event gaps of three, four and five ticks, only four gives a violation. Execution credit requires both directions to pass in the same run.

[Fixture changes](https://github.com/kurochan001/kirimasim-tests/commit/d15eb955d3ae7e0072a5f0147dd0b634bbb62081) · [kirimasim](../coverage/results/recrem-boundary-20261216-kirimasim.json) · [Ghost](../coverage/results/recrem-boundary-20261216-ghost.json) · [Icarus Verilog](../coverage/results/recrem-boundary-20261216-icarus.json) · [Verilator](../coverage/results/recrem-boundary-20261216-verilator.json)
