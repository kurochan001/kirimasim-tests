# Review candidates

[日本語](review-candidates.ja.md)

Tests and clauses whose expected results rest least on anything but the reading of the standard, from the latest results of each simulator. A candidate is not a finding: a review against the standard decides. [How the reviews are recorded](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/docs/review-candidates.en.md).

## Results read

| Simulator | Version | Time | Suite commit |
| --- | --- | --- | --- |
| Icarus Verilog | `Icarus Verilog version 14.0 (devel) (s20260301-1878-g3d9bdcc7)` | 2026-12-30T03:33:18Z | `677d252b` |
| Verilator | `Verilator 5.055 devel rev v5.054-720-gcc0cb5ce` | 2026-12-30T03:33:18Z | `677d252b` |
| kirimasim | `kirimasim 0.7.5 (commit b6266ce0efea), built with GNU 13.3.0` | 2026-12-30T03:33:18Z | `677d252b` |
| Lyra | `Lyra (commit 388adebdc273)` | 2026-12-30T03:33:18Z | `677d252b` |
| Ghost | `private build 43426de1fb0f` | 2026-12-30T03:33:18Z | `677d252b` |
| Xezim | `xezim version 0.11.8 (commit 2e105fd85fd1)` | 2026-12-30T03:33:18Z | `677d252b` |

## Counts

| Candidate | Number |
| --- | ---: |
| Spec only, failing on Ghost, kirimasim and Lyra | 0 |
| Spec only, passing on kirimasim alone | 2 |
| Other spec-only tests passing nowhere | 2 |
| Release oracle, failing on both Ghost and Lyra | 1 |
| Clauses whose citing tests are all spec only | 254 |
| Tests with contested readings | 292 |

Results: I Icarus Verilog, V Verilator, K kirimasim, L Lyra, G Ghost, X Xezim; p pass, f fail, u unsupported, k known, - not run.

## Spec only, failing on Ghost, kirimasim and Lyra

None.

## Spec only, passing on kirimasim alone

| Test | Results |
| --- | --- |
| [`ch17/test_checker_assume_set_excludes_captured_formal_and_inactive_child`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch17/test_checker_assume_set_excludes_captured_formal_and_inactive_child.sv) | `Ik Vk Kp Lu Gf Xf` |
| [`ch37/test_vpi_scope_lifetimes`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_scope_lifetimes.sv) | `Ik Vk Kp Lu Gf Xf` |

## Other spec-only tests passing nowhere

| Test | Results |
| --- | --- |
| [`ch37/test_vpi_program_array_interface_port_relation`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_program_array_interface_port_relation.sv) | `Ik Vk Kf Lu Gk Xf` |
| [`ch37/test_vpi_program_scalar_interface_port_relation`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_program_scalar_interface_port_relation.sv) | `Ik Vk Kf Lu Gk Xf` |

## Release oracle, failing on both Ghost and Lyra

| Test | Results |
| --- | --- |
| [`ch23/test_non_ansi_port_declaration_kinds`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch23/test_non_ansi_port_declaration_kinds.sv) | `Ik Vp Kp Lf Gf Xf` |

## Clauses whose citing tests are all spec only

| Clause | Citing tests |
| --- | ---: |
| 4.4.3.1 | 2 |
| 4.4.3.5 | 2 |
| 4.4.3.6 | 2 |
| 4.4.3.7 | 2 |
| 4.4.3.8 | 2 |
| 12.4.2.2 | 2 |
| 12.5.3.2 | 2 |
| 16.4.5 | 2 |
| 16.12.20 | 2 |
| 16.14.6.3 | 2 |
| 17.9 | 2 |
| 19.6.1.1 | 2 |
| 20.12 | 2 |
| 21.7.3.7 | 2 |
| 21.7.4.3.2 | 2 |
| 25.3.2 | 2 |
| 30.7.3 | 2 |
| 32.2 | 2 |
| 33.5.3 | 2 |
| 33.5.4 | 2 |
| 33.6.1 | 2 |
| 33.8.1 | 2 |
| 34.5.1.1 | 2 |
| 34.5.2.1 | 2 |
| 34.5.2.2 | 2 |
| 34.5.5.1 | 2 |
| 34.5.6.1 | 2 |
| 34.5.7.1 | 2 |
| 34.5.7.2 | 2 |
| 34.5.8.1 | 2 |
| 34.5.9.1 | 2 |
| 34.5.10.1 | 2 |
| 34.5.11.1 | 2 |
| 34.5.12.1 | 2 |
| 34.5.13.1 | 2 |
| 34.5.14.1 | 2 |
| 34.5.15.1 | 2 |
| 34.5.16.1 | 2 |
| 34.5.17.1 | 2 |
| 34.5.18.1 | 2 |
| 34.5.19.1 | 2 |
| 34.5.20.1 | 2 |
| 34.5.21.1 | 2 |
| 34.5.22.1 | 2 |
| 34.5.23.1 | 2 |
| 34.5.24.1 | 2 |
| 34.5.25.1 | 2 |
| 34.5.26.1 | 2 |
| 34.5.27.1 | 2 |
| 34.5.28.1 | 2 |
| 34.5.29.1 | 2 |
| 34.5.30.1 | 2 |
| 34.5.31.1 | 2 |
| 34.5.31.2 | 2 |
| 34.5.32.1 | 2 |
| 35.5.1.5 | 2 |
| 36.10.3 | 2 |
| 36.12.2.2 | 2 |
| 37.4.1 | 2 |
| 37.69 | 2 |
| 37.79 | 2 |
| 39.4.2.1 | 2 |
| 39.5.3 | 2 |
| 6.6.4.1 | 3 |
| 6.6.4.2 | 3 |
| 9.4.4 | 3 |
| 16.13.7 | 3 |
| 16.14.6.2 | 3 |
| 16.14.6.4 | 3 |
| 19.6.3 | 3 |
| 21.7.3.2 | 3 |
| 21.7.3.3 | 3 |
| 22.11.1 | 3 |
| 23.3.3.7.2 | 3 |
| 30.7.4.2 | 3 |
| 31.8 | 3 |
| 33.3.1.1 | 3 |
| 36.10.1 | 3 |
| 37.7 | 3 |
| 37.8 | 3 |
| 37.38 | 3 |
| 37.45 | 3 |
| 37.55 | 3 |
| 37.56 | 3 |
| 37.62 | 3 |
| 37.65 | 3 |
| 37.70 | 3 |
| 37.73 | 3 |
| 37.76 | 3 |
| 37.77 | 3 |
| 37.78 | 3 |
| 37.82 | 3 |
| 37.84 | 3 |
| 40.2.1 | 3 |
| 40.5.3 | 3 |
| 6.7.2 | 4 |
| 8.30.2 | 4 |
| 16.4.3 | 4 |
| 16.12.5 | 4 |
| 19.6.2 | 4 |
| 21.7.3.4 | 4 |
| 21.7.3.5 | 4 |
| 21.7.3.6.1 | 4 |
| 28.16.2.1 | 4 |
| 28.16.2.2 | 4 |
| 32.4.3 | 4 |
| 33.3.2 | 4 |
| 37.18 | 4 |
| 37.19 | 4 |
| 37.23 | 4 |
| 37.30 | 4 |
| 37.57 | 4 |
| 37.66 | 4 |
| 37.71 | 4 |
| 37.74 | 4 |
| 38.7 | 4 |
| 38.36.1.3 | 4 |
| 6.22.6 | 5 |
| 8.26.4 | 5 |
| 8.26.6.2 | 5 |
| 12.5.3.1 | 5 |
| 16.9.10 | 5 |
| 16.12.4 | 5 |
| 17.4 | 5 |
| 19.6.1.3 | 5 |
| 19.9 | 5 |
| 21.7.4.2 | 5 |
| 21.7.4.3.1 | 5 |
| 31.9.3 | 5 |
| 33.4.2 | 5 |
| 37.3.6 | 5 |
| 37.21 | 5 |
| 37.24 | 5 |
| 37.48 | 5 |
| 37.54 | 5 |
| 37.58 | 5 |
| 37.60 | 5 |
| 37.67 | 5 |
| 37.68 | 5 |
| 37.80 | 5 |
| 37.81 | 5 |
| 4.4.2.5 | 6 |
| 6.7.3 | 6 |
| 7.9.8 | 6 |
| 16.9.1 | 6 |
| 16.9.5 | 6 |
| 16.9.7 | 6 |
| 16.9.8 | 6 |
| 16.13.2 | 6 |
| 19.6.1.4 | 6 |
| 20.16.2 | 6 |
| 20.16.4 | 6 |
| 24.6 | 6 |
| 31.4.5 | 6 |
| 36.8.1 | 6 |
| 37.9 | 6 |
| 37.49 | 6 |
| 37.50 | 6 |
| 37.63 | 6 |
| 37.72 | 6 |
| 37.75 | 6 |
| 38.9 | 6 |
| 39.3.2 | 6 |
| 8.30.5 | 7 |
| 15.5.4 | 7 |
| 16.9.11 | 7 |
| 16.12.19 | 7 |
| 16.12.22 | 7 |
| 16.14.6.1 | 7 |
| 20.16.1 | 7 |
| 25.7.4 | 7 |
| 28.15.2 | 7 |
| 30.7.4.1 | 7 |
| 31.4.1 | 7 |
| 37.3.8 | 7 |
| 37.6 | 7 |
| 37.34 | 7 |
| 37.53 | 7 |
| 37.61 | 7 |
| 37.64 | 7 |
| 37.83 | 7 |
| 38.36.1.2 | 7 |
| 8.30.3 | 8 |
| 8.30.4 | 8 |
| 12.4.2.1 | 8 |
| 19.5.5 | 8 |
| 19.5.7 | 8 |
| 31.4.2 | 8 |
| 32.4.2 | 8 |
| 37.3.4 | 8 |
| 37.29 | 8 |
| 37.36 | 8 |
| 38.36.1.1 | 8 |
| 16.9.6 | 9 |
| 19.5.1.1 | 9 |
| 31.3.5 | 9 |
| 31.7 | 9 |
| 37.15 | 9 |
| 37.22 | 9 |
| 37.46 | 9 |
| 37.51 | 9 |
| 37.52 | 9 |
| 8.30.1 | 10 |
| 16.12.13 | 10 |
| 19.5.6 | 10 |
| 20.16.3 | 10 |
| 37.13 | 10 |
| 16.13.1 | 11 |
| 25.6 | 11 |
| 37.20 | 11 |
| 37.26 | 11 |
| 37.40 | 11 |
| 37.41 | 11 |
| 39.4.1 | 11 |
| 16.12.10 | 12 |
| 16.17 | 12 |
| 19.11.3 | 12 |
| 21.7.4.1 | 12 |
| 23.3.3.7.1 | 12 |
| 39.3.1 | 12 |
| 16.9.2.1 | 13 |
| 19.4.1 | 13 |
| 40.5.2 | 13 |
| 37.25 | 14 |
| 37.44 | 14 |
| 16.12.17 | 15 |
| 39.5.1 | 15 |
| 21.7.3.1 | 16 |
| 37.59 | 16 |
| 40.2.2 | 16 |
| 40.3.2.2 | 16 |
| 17.7.2 | 17 |
| 36.12.1 | 17 |
| 37.33 | 17 |
| 39.5.2 | 17 |
| 11.9 | 18 |
| 37.32 | 18 |
| 37.47 | 18 |
| 31.3.2 | 19 |
| 37.31 | 19 |
| 36.12.2.1 | 21 |
| 16.11 | 22 |
| 31.3.1 | 22 |
| 37.11 | 22 |
| 40.3.2.3 | 22 |
| 16.8.2 | 27 |
| 37.35 | 29 |
| 6.6.8 | 30 |
| 40.3.2.1 | 33 |
| 12.6.3 | 68 |
| 12.6.2 | 73 |
| 12.6.1 | 76 |
| 15.5.5.3 | 78 |
| 7.3.2 | 83 |

## Tests with contested readings

The tests of the [ledger of contested readings](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/docs/interpretation-splits.en.md), listed apart; they stay in the candidates above and no count changes.

| Test | Kind | Status | Results |
| --- | --- | --- | --- |
| [`ch11/test_equality_class_interface_chandle_handles`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch11/test_equality_class_interface_chandle_handles.sv) | `contested` | `unresolved` | `Ik Vk Kp Lp Gp Xp` |
| [`ch11/test_illegal_stream_with_on_two_dimensional_array`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch11/test_illegal_stream_with_on_two_dimensional_array.sv) | `contested` | `unresolved` | `Ip Vp Kp Lf Gp Xf` |
| [`ch16/test_first_match_items_and_boolean_or`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch16/test_first_match_items_and_boolean_or.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xp` |
| [`ch16/test_sequence_consecutive_repetition`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch16/test_sequence_consecutive_repetition.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xp` |
| [`ch16/test_sequence_empty_match_concatenation`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch16/test_sequence_empty_match_concatenation.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xp` |
| [`ch16/test_sequence_empty_match_fusion`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch16/test_sequence_empty_match_fusion.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xp` |
| [`ch16/test_sequence_local_formal_assignment`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch16/test_sequence_local_formal_assignment.sv) | `contested` | `unresolved` | `Ik Vk Kp Lp Gp Xp` |
| [`ch17/test_checker_assertion_placement`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch17/test_checker_assertion_placement.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch18/test_inline_local_scope_binding`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch18/test_inline_local_scope_binding.sv) | `contested` | `unresolved` | `Ik Vk Kp Lp Gp Xp` |
| [`ch18/test_rand_mode_inactive_handle`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch18/test_rand_mode_inactive_handle.sv) | `contested` | `unresolved` | `Ik Vk Kp Lp Gp Xp` |
| [`ch18/test_randomize_callback_override`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch18/test_randomize_callback_override.sv) | `contested` | `unresolved` | `Ik Vk Kp Lp Gp Xp` |
| [`ch19/test_cg_four_state_literal_wildcard_enum`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch19/test_cg_four_state_literal_wildcard_enum.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`ch19/test_cg_option_levels_readback`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch19/test_cg_option_levels_readback.sv) | `contested` | `unresolved` | `Ik Vk Kp Lp Gp Xf` |
| [`ch20/test_pla_all_forms`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch20/test_pla_all_forms.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xp` |
| [`ch20/test_pla_sync_snapshot_versus_async_update`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch20/test_pla_sync_snapshot_versus_async_update.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xp` |
| [`ch21/test_fwrite_unformatted_aggregates`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch21/test_fwrite_unformatted_aggregates.sv) | `contested` | `unresolved` | `Ik Vk Kp Lp Gp Xf` |
| [`ch21/test_illegal_value_plusargs_bad_format`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch21/test_illegal_value_plusargs_bad_format.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`ch22/test_illegal_include_absolute_path_in_angle_brackets`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch22/test_illegal_include_absolute_path_in_angle_brackets.sv) | `contested` | `unresolved` | `Ip Vk Kp Lf Gp Xf` |
| [`ch23/test_defparam_block_task_function_parameters`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch23/test_defparam_block_task_function_parameters.sv) | `contested` | `unresolved` | `If Vk Kp Lf Gp Xf` |
| [`ch23/test_port_collapse_uwire_external_delay`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch23/test_port_collapse_uwire_external_delay.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xp` |
| [`ch25/test_illegal_virtual_interface_component_in_always_event_control`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch25/test_illegal_virtual_interface_component_in_always_event_control.sv) | `contested` | `unresolved` | `Ik Vk Kf Lf Gp Xf` |
| [`ch25/test_illegal_virtual_interface_component_in_always_ff`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch25/test_illegal_virtual_interface_component_in_always_ff.sv) | `contested` | `unresolved` | `Ik Vk Kf Lf Gp Xf` |
| [`ch30/test_illegal_specify_edge_path_same_edge_and_condition`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch30/test_illegal_specify_edge_path_same_edge_and_condition.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`ch31/test_illegal_timing_condition_two_signals`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch31/test_illegal_timing_condition_two_signals.sv) | `contested` | `unresolved` | `Ip Vk Kp Lf Gp Xf` |
| [`ch31/test_recrem_negative_recovery_sum_at_one_precision_unit`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch31/test_recrem_negative_recovery_sum_at_one_precision_unit.sv) | `contested` | `unresolved` | `Ip Vp Kp Lu Gp Xp` |
| [`ch31/test_recrem_negative_removal_sum_at_one_precision_unit`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch31/test_recrem_negative_removal_sum_at_one_precision_unit.sv) | `contested` | `unresolved` | `Ip Vp Kp Lu Gp Xp` |
| [`ch31/test_setuphold_negative_sum_at_one_precision_unit`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch31/test_setuphold_negative_sum_at_one_precision_unit.sv) | `contested` | `unresolved` | `If Vp Kp Lu Gp Xp` |
| [`ch31/test_setuphold_negative_sum_below_precision`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch31/test_setuphold_negative_sum_below_precision.sv) | `contested` | `unresolved` | `Ip Vp Kp Lu Gp Xp` |
| [`ch31/test_timing_check_condition_x`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch31/test_timing_check_condition_x.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xp` |
| [`ch32/test_sdf_scale_type_members`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch32/test_sdf_scale_type_members.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xp` |
| [`ch33/test_config_cell_parameter`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch33/test_config_cell_parameter.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`ch33/test_config_defparam_precedence`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch33/test_config_defparam_precedence.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`ch33/test_config_parameter_override`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch33/test_config_parameter_override.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`ch33/test_config_swaps_cell_bindings_in_work`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch33/test_config_swaps_cell_bindings_in_work.sv) | `contested` | `resolved` | `Ik Vp Kp Lf Gp Xf` |
| [`ch35/test_dpi_import_function_acknowledges_disable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch35/test_dpi_import_function_acknowledges_disable.sv) | `contested` | `unresolved` | `Ik Vk Kf Lp Gp Xf` |
| [`ch35/test_dpi_import_function_rejects_omitted_acknowledgement`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch35/test_dpi_import_function_rejects_omitted_acknowledgement.sv) | `contested` | `unresolved` | `Ik Vk Kf Lf Gp Xf` |
| [`ch35/test_dpi_open_array_2d`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch35/test_dpi_open_array_2d.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`ch35/test_svdpi_h_open_array_queries_and_whole_pointer`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch35/test_svdpi_h_open_array_queries_and_whole_pointer.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`ch36/test_vpi_chk_error_callbacks`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch36/test_vpi_chk_error_callbacks.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch36/test_vpi_compatibility_1800v2017_mode`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch36/test_vpi_compatibility_1800v2017_mode.sv) | `contested` | `unresolved` | `Ik Vk Kf Lu Gp Xf` |
| [`ch36/test_vpi_compatibility_1800v2023_mode`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch36/test_vpi_compatibility_1800v2023_mode.sv) | `contested` | `unresolved` | `Ik Vk Kf Lu Gp Xf` |
| [`ch36/test_vpi_compiletf_sizetf`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch36/test_vpi_compiletf_sizetf.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch37/test_vpi_atomic_task_call_label`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_atomic_task_call_label.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch37/test_vpi_attribute_value_types`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_attribute_value_types.sv) | `contested` | `unresolved` | `Ik Vk Kf Lu Gp Xf` |
| [`ch37/test_vpi_class_relations_scope_typespec`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_class_relations_scope_typespec.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch37/test_vpi_cont_assign_bits_delays`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_cont_assign_bits_delays.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch37/test_vpi_generate_nettype_typedef`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_generate_nettype_typedef.sv) | `standard_gap` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch37/test_vpi_interconnect_array_ranges`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_interconnect_array_ranges.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch37/test_vpi_iterator_objects`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_iterator_objects.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch37/test_vpi_module_paths`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_module_paths.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch37/test_vpi_named_event_relations`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_named_event_relations.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch37/test_vpi_named_events`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_named_events.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch37/test_vpi_net_driver_objects`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_net_driver_objects.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch37/test_vpi_nettype_alias_chain_relations`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_nettype_alias_chain_relations.sv) | `standard_gap` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch37/test_vpi_nettype_declarations`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_nettype_declarations.sv) | `standard_gap` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch37/test_vpi_nettype_net_parts`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_nettype_net_parts.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch37/test_vpi_nettype_relations`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_nettype_relations.sv) | `standard_gap` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch37/test_vpi_prefix_allocation`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_prefix_allocation.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch37/test_vpi_program_array_interface_port_relation`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_program_array_interface_port_relation.sv) | `contested` | `unresolved` | `Ik Vk Kf Lu Gk Xf` |
| [`ch37/test_vpi_program_interface_relations`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_program_interface_relations.sv) | `contested` | `resolved` | `Ik Vk Kp Lu Gp Xp` |
| [`ch37/test_vpi_program_scalar_interface_port_relation`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_program_scalar_interface_port_relation.sv) | `contested` | `unresolved` | `Ik Vk Kf Lu Gk Xf` |
| [`ch37/test_vpi_property_operator_kinds`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_property_operator_kinds.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch37/test_vpi_scalar_continuous_load`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_scalar_continuous_load.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch37/test_vpi_select_objects_event_arrays`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_select_objects_event_arrays.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch37/test_vpi_size_change_callback`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_size_change_callback.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch37/test_vpi_statement_control_kinds`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_statement_control_kinds.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch37/test_vpi_tf_call_kinds_relations`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_tf_call_kinds_relations.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp Xf` |
| [`ch37/test_vpi_unbounded_const_ranges`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch37/test_vpi_unbounded_const_ranges.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch38/test_vpi_error_callback_runtime_errors`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch38/test_vpi_error_callback_runtime_errors.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xp` |
| [`ch38/test_vpi_get_value_array`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch38/test_vpi_get_value_array.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xp` |
| [`ch38/test_vpi_get_value_real_conversion`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch38/test_vpi_get_value_real_conversion.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xp` |
| [`ch38/test_vpi_mcd_open_reuse`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch38/test_vpi_mcd_open_reuse.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch38/test_vpi_value_change_event`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch38/test_vpi_value_change_event.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch39/test_vpi_assertion_reset_restores_initial_state`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch39/test_vpi_assertion_reset_restores_initial_state.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch40/test_coverage_control_package_scope`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch40/test_coverage_control_package_scope.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch40/test_coverage_fsm_next_state_pragmas`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch40/test_coverage_fsm_next_state_pragmas.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xp` |
| [`ch40/test_vpi_coverage_save_merge`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch40/test_vpi_coverage_save_merge.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xf` |
| [`ch6/test_a2_1_3_interconnect_declaration_identifiers`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch6/test_a2_1_3_interconnect_declaration_identifiers.sv) | `contested` | `unresolved` | `Ik Vk Kp Lu Gp Xp` |
| [`ch6/test_builtin_net_declaration_forms`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch6/test_builtin_net_declaration_forms.sv) | `contested` | `unresolved` | `Ik Vk Kp Lp Gp Xf` |
| [`ch7/test_array_ordering_methods_and_index_queries`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch7/test_array_ordering_methods_and_index_queries.sv) | `contested` | `unresolved` | `Ik Vk Kp Lp Gf Xp` |
| [`ch7/test_illegal_string_in_untagged_union`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch7/test_illegal_string_in_untagged_union.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xp` |
| [`ch7/test_illegal_unique_index_without_with_struct_elements`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch7/test_illegal_unique_index_without_with_struct_elements.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`ch7/test_illegal_unique_without_with_struct_elements`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/ch7/test_illegal_unique_without_with_struct_elements.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch20/test_gen_cross_dpiquery_1_down_pos_one_4_open_normal_same_literal`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch20/test_gen_cross_dpiquery_1_down_pos_one_4_open_normal_same_literal.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch20/test_gen_cross_dpiquery_1_down_pos_varied_4_open_normal_switch_variable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch20/test_gen_cross_dpiquery_1_down_pos_varied_4_open_normal_switch_variable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch20/test_gen_cross_dpiquery_1_mixed_neg_varied_4_sized_offset_switch_literal`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch20/test_gen_cross_dpiquery_1_mixed_neg_varied_4_sized_offset_switch_literal.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch20/test_gen_cross_dpiquery_1_up_neg_one_4_sized_offset_same_variable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch20/test_gen_cross_dpiquery_1_up_neg_one_4_sized_offset_same_variable.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch20/test_gen_cross_dpiquery_1_up_neg_varied_33_sized_normal_switch_literal`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch20/test_gen_cross_dpiquery_1_up_neg_varied_33_sized_normal_switch_literal.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch20/test_gen_cross_dpiquery_2_down_neg_one_33_sized_normal_same_literal`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch20/test_gen_cross_dpiquery_2_down_neg_one_33_sized_normal_same_literal.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch20/test_gen_cross_dpiquery_2_down_neg_varied_4_sized_normal_same_literal`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch20/test_gen_cross_dpiquery_2_down_neg_varied_4_sized_normal_same_literal.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch20/test_gen_cross_dpiquery_2_mixed_pos_varied_33_open_offset_same_literal`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch20/test_gen_cross_dpiquery_2_mixed_pos_varied_33_open_offset_same_literal.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch20/test_gen_cross_dpiquery_2_up_pos_one_4_sized_offset_same_variable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch20/test_gen_cross_dpiquery_2_up_pos_one_4_sized_offset_same_variable.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch20/test_gen_cross_dpiquery_2_up_pos_varied_4_open_offset_switch_variable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch20/test_gen_cross_dpiquery_2_up_pos_varied_4_open_offset_switch_variable.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch20/test_gen_cross_dpiquery_3_down_neg_one_4_sized_normal_same_literal`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch20/test_gen_cross_dpiquery_3_down_neg_one_4_sized_normal_same_literal.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch20/test_gen_cross_dpiquery_3_down_neg_varied_33_open_offset_switch_variable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch20/test_gen_cross_dpiquery_3_down_neg_varied_33_open_offset_switch_variable.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch20/test_gen_cross_dpiquery_3_mixed_neg_varied_33_sized_offset_same_literal`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch20/test_gen_cross_dpiquery_3_mixed_neg_varied_33_sized_offset_same_literal.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch20/test_gen_cross_dpiquery_3_mixed_pos_varied_4_sized_normal_switch_variable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch20/test_gen_cross_dpiquery_3_mixed_pos_varied_4_sized_normal_switch_variable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch20/test_gen_cross_dpiquery_3_up_neg_one_4_open_offset_switch_literal`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch20/test_gen_cross_dpiquery_3_up_neg_one_4_open_offset_switch_literal.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch20/test_gen_cross_dpiquery_3_up_neg_varied_4_sized_normal_same_literal`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch20/test_gen_cross_dpiquery_3_up_neg_varied_4_sized_normal_same_literal.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch21/test_gen_cross_litfmt_fill_b_display_param`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch21/test_gen_cross_litfmt_fill_b_display_param.sv) | `contested` | `unresolved` | `Ip Vp Kp Lf Gp Xp` |
| [`gen/ch33/test_gen_cross_config_129_both_set_1_if_local_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_129_both_set_1_if_local_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_129_both_set_2_case_parent_wrapped`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_129_both_set_2_case_parent_wrapped.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_129_default_reset_all_0_case_literal_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_129_default_reset_all_0_case_literal_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lp Gp Xf` |
| [`gen/ch33/test_gen_cross_config_129_default_reset_all_0_if_literal_wrapped`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_129_default_reset_all_0_if_literal_wrapped.sv) | `contested` | `unresolved` | `Ik Vk Kp Lp Gp Xf` |
| [`gen/ch33/test_gen_cross_config_129_defparam_reset_w_0_case_literal_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_129_defparam_reset_w_0_case_literal_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_129_instance_reset_w_0_if_literal_wrapped`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_129_instance_reset_w_0_if_literal_wrapped.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_1_both_reset_all_0_if_literal_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_1_both_reset_all_0_if_literal_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_1_default_reset_all_0_case_literal_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_1_default_reset_all_0_case_literal_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lp Gp Xf` |
| [`gen/ch33/test_gen_cross_config_1_default_reset_w_0_case_literal_wrapped`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_1_default_reset_w_0_case_literal_wrapped.sv) | `contested` | `unresolved` | `Ik Vk Kp Lp Gp Xp` |
| [`gen/ch33/test_gen_cross_config_1_default_set_0_if_literal_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_1_default_set_0_if_literal_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_1_default_set_0_if_local_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_1_default_set_0_if_local_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_1_default_set_1_if_literal_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_1_default_set_1_if_literal_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_1_default_set_2_if_literal_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_1_default_set_2_if_literal_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_1_defparam_set_0_case_parent_wrapped`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_1_defparam_set_0_case_parent_wrapped.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_1_instance_reset_w_0_if_literal_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_1_instance_reset_w_0_if_literal_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_32_both_reset_w_0_case_literal_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_32_both_reset_w_0_case_literal_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_32_default_reset_w_0_if_literal_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_32_default_reset_w_0_if_literal_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lp Gp Xp` |
| [`gen/ch33/test_gen_cross_config_32_default_set_1_if_literal_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_32_default_set_1_if_literal_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_32_default_set_2_case_local_wrapped`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_32_default_set_2_case_local_wrapped.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_32_defparam_reset_all_0_case_literal_wrapped`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_32_defparam_reset_all_0_case_literal_wrapped.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_32_defparam_reset_all_0_if_literal_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_32_defparam_reset_all_0_if_literal_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_32_instance_set_2_if_parent_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_32_instance_set_2_if_parent_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_33_both_reset_w_0_if_literal_wrapped`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_33_both_reset_w_0_if_literal_wrapped.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_33_default_reset_all_0_if_literal_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_33_default_reset_all_0_if_literal_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lp Gp Xf` |
| [`gen/ch33/test_gen_cross_config_33_default_reset_w_0_case_literal_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_33_default_reset_w_0_case_literal_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lp Gp Xp` |
| [`gen/ch33/test_gen_cross_config_33_default_set_0_if_local_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_33_default_set_0_if_local_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_33_default_set_1_if_parent_wrapped`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_33_default_set_1_if_parent_wrapped.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_33_defparam_set_2_case_literal_wrapped`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_33_defparam_set_2_case_literal_wrapped.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_33_instance_reset_all_0_case_literal_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_33_instance_reset_all_0_case_literal_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_64_both_reset_all_0_if_literal_wrapped`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_64_both_reset_all_0_if_literal_wrapped.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_64_default_reset_all_0_case_literal_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_64_default_reset_all_0_case_literal_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lp Gp Xf` |
| [`gen/ch33/test_gen_cross_config_64_default_reset_w_0_case_literal_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_64_default_reset_w_0_case_literal_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lp Gp Xp` |
| [`gen/ch33/test_gen_cross_config_64_default_reset_w_0_if_literal_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_64_default_reset_w_0_if_literal_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lp Gp Xp` |
| [`gen/ch33/test_gen_cross_config_64_defparam_set_2_case_parent_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_64_defparam_set_2_case_parent_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_64_instance_set_1_if_local_wrapped`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_64_instance_set_1_if_local_wrapped.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_65_both_reset_w_0_case_literal_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_65_both_reset_w_0_case_literal_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_65_default_reset_all_0_case_literal_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_65_default_reset_all_0_case_literal_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lp Gp Xf` |
| [`gen/ch33/test_gen_cross_config_65_default_set_2_if_parent_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_65_default_set_2_if_parent_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_65_defparam_reset_w_0_if_literal_wrapped`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_65_defparam_reset_w_0_if_literal_wrapped.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_65_defparam_set_1_case_local_direct`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_65_defparam_set_1_case_local_direct.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch33/test_gen_cross_config_65_instance_reset_all_0_if_literal_wrapped`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch33/test_gen_cross_config_65_instance_reset_all_0_if_literal_wrapped.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_ascending_inout_1_positive_ascending_stable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_ascending_inout_1_positive_ascending_stable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_ascending_inout_3_positive_ascending_stable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_ascending_inout_3_positive_ascending_stable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_ascending_inout_5_positive_ascending_stable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_ascending_inout_5_positive_ascending_stable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_ascending_input_1_positive_ascending_stable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_ascending_input_1_positive_ascending_stable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_ascending_input_3_positive_ascending_stable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_ascending_input_3_positive_ascending_stable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_ascending_input_5_positive_ascending_stable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_ascending_input_5_positive_ascending_stable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_ascending_output_1_mixed_descending_stable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_ascending_output_1_mixed_descending_stable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_ascending_output_3_positive_ascending_stable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_ascending_output_3_positive_ascending_stable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_ascending_output_5_positive_descending_stable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_ascending_output_5_positive_descending_stable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_descending_inout_1_positive_ascending_stable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_descending_inout_1_positive_ascending_stable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_descending_inout_3_positive_ascending_stable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_descending_inout_3_positive_ascending_stable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_descending_inout_5_mixed_ascending_stable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_descending_inout_5_mixed_ascending_stable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_descending_input_1_positive_ascending_stable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_descending_input_1_positive_ascending_stable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_descending_input_3_positive_descending_stable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_descending_input_3_positive_descending_stable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_descending_input_5_positive_ascending_stable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_descending_input_5_positive_ascending_stable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_descending_output_1_mixed_ascending_stable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_descending_output_1_mixed_ascending_stable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_descending_output_3_positive_ascending_stable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_descending_output_3_positive_ascending_stable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_descending_output_5_positive_ascending_stable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_descending_output_5_positive_ascending_stable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_dynamic_inout_1_mixed_descending_resize`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_dynamic_inout_1_mixed_descending_resize.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_dynamic_inout_3_positive_ascending_resize`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_dynamic_inout_3_positive_ascending_resize.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_dynamic_inout_5_positive_ascending_resize`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_dynamic_inout_5_positive_ascending_resize.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_dynamic_input_1_positive_ascending_stable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_dynamic_input_1_positive_ascending_stable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_dynamic_input_3_positive_ascending_stable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_dynamic_input_3_positive_ascending_stable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_dynamic_input_5_positive_descending_stable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_dynamic_input_5_positive_descending_stable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_queue_inout_1_positive_descending_resize`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_queue_inout_1_positive_descending_resize.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_queue_inout_3_positive_ascending_resize`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_queue_inout_3_positive_ascending_resize.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_queue_inout_5_positive_ascending_stable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_queue_inout_5_positive_ascending_stable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_queue_input_1_mixed_ascending_stable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_queue_input_1_mixed_ascending_stable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_queue_input_3_mixed_descending_stable`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_queue_input_3_mixed_descending_stable.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_cross_dpi_array_queue_input_5_positive_ascending_resize`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_cross_dpi_array_queue_input_5_positive_ascending_resize.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w129_r1_normal_bit_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w129_r1_normal_bit_inout.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w129_r1_normal_bit_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w129_r1_normal_bit_input.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w129_r1_normal_bit_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w129_r1_normal_bit_output.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w129_r1_normal_logic_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w129_r1_normal_logic_inout.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w129_r1_normal_logic_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w129_r1_normal_logic_input.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w129_r1_normal_logic_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w129_r1_normal_logic_output.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w129_r1_offset_bit_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w129_r1_offset_bit_inout.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w129_r1_offset_bit_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w129_r1_offset_bit_input.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w129_r1_offset_bit_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w129_r1_offset_bit_output.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w129_r1_offset_logic_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w129_r1_offset_logic_inout.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w129_r1_offset_logic_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w129_r1_offset_logic_input.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w129_r1_offset_logic_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w129_r1_offset_logic_output.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w129_r2_normal_bit_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w129_r2_normal_bit_inout.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w129_r2_normal_bit_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w129_r2_normal_bit_input.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w129_r2_normal_bit_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w129_r2_normal_bit_output.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w129_r2_normal_logic_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w129_r2_normal_logic_inout.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w129_r2_normal_logic_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w129_r2_normal_logic_input.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w129_r2_normal_logic_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w129_r2_normal_logic_output.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w129_r2_offset_bit_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w129_r2_offset_bit_inout.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w129_r2_offset_bit_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w129_r2_offset_bit_input.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w129_r2_offset_bit_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w129_r2_offset_bit_output.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w129_r2_offset_logic_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w129_r2_offset_logic_inout.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w129_r2_offset_logic_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w129_r2_offset_logic_input.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w129_r2_offset_logic_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w129_r2_offset_logic_output.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w31_r1_normal_bit_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w31_r1_normal_bit_inout.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w31_r1_normal_bit_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w31_r1_normal_bit_input.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w31_r1_normal_bit_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w31_r1_normal_bit_output.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w31_r1_normal_logic_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w31_r1_normal_logic_inout.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w31_r1_normal_logic_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w31_r1_normal_logic_input.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w31_r1_normal_logic_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w31_r1_normal_logic_output.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w31_r1_offset_bit_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w31_r1_offset_bit_inout.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w31_r1_offset_bit_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w31_r1_offset_bit_input.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w31_r1_offset_bit_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w31_r1_offset_bit_output.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w31_r1_offset_logic_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w31_r1_offset_logic_inout.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w31_r1_offset_logic_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w31_r1_offset_logic_input.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w31_r1_offset_logic_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w31_r1_offset_logic_output.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w31_r2_normal_bit_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w31_r2_normal_bit_inout.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w31_r2_normal_bit_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w31_r2_normal_bit_input.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w31_r2_normal_bit_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w31_r2_normal_bit_output.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w31_r2_normal_logic_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w31_r2_normal_logic_inout.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w31_r2_normal_logic_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w31_r2_normal_logic_input.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w31_r2_normal_logic_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w31_r2_normal_logic_output.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w31_r2_offset_bit_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w31_r2_offset_bit_inout.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w31_r2_offset_bit_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w31_r2_offset_bit_input.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w31_r2_offset_bit_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w31_r2_offset_bit_output.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w31_r2_offset_logic_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w31_r2_offset_logic_inout.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w31_r2_offset_logic_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w31_r2_offset_logic_input.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w31_r2_offset_logic_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w31_r2_offset_logic_output.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w32_r1_normal_bit_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w32_r1_normal_bit_inout.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w32_r1_normal_bit_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w32_r1_normal_bit_input.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w32_r1_normal_bit_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w32_r1_normal_bit_output.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w32_r1_normal_logic_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w32_r1_normal_logic_inout.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w32_r1_normal_logic_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w32_r1_normal_logic_input.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w32_r1_normal_logic_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w32_r1_normal_logic_output.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w32_r1_offset_bit_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w32_r1_offset_bit_inout.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w32_r1_offset_bit_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w32_r1_offset_bit_input.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w32_r1_offset_bit_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w32_r1_offset_bit_output.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w32_r1_offset_logic_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w32_r1_offset_logic_inout.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w32_r1_offset_logic_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w32_r1_offset_logic_input.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w32_r1_offset_logic_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w32_r1_offset_logic_output.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w32_r2_normal_bit_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w32_r2_normal_bit_inout.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w32_r2_normal_bit_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w32_r2_normal_bit_input.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w32_r2_normal_bit_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w32_r2_normal_bit_output.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w32_r2_normal_logic_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w32_r2_normal_logic_inout.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w32_r2_normal_logic_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w32_r2_normal_logic_input.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w32_r2_normal_logic_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w32_r2_normal_logic_output.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w32_r2_offset_bit_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w32_r2_offset_bit_inout.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w32_r2_offset_bit_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w32_r2_offset_bit_input.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w32_r2_offset_bit_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w32_r2_offset_bit_output.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w32_r2_offset_logic_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w32_r2_offset_logic_inout.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w32_r2_offset_logic_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w32_r2_offset_logic_input.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w32_r2_offset_logic_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w32_r2_offset_logic_output.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w33_r1_normal_bit_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w33_r1_normal_bit_inout.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w33_r1_normal_bit_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w33_r1_normal_bit_input.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w33_r1_normal_bit_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w33_r1_normal_bit_output.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w33_r1_normal_logic_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w33_r1_normal_logic_inout.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w33_r1_normal_logic_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w33_r1_normal_logic_input.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w33_r1_normal_logic_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w33_r1_normal_logic_output.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w33_r1_offset_bit_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w33_r1_offset_bit_inout.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w33_r1_offset_bit_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w33_r1_offset_bit_input.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w33_r1_offset_bit_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w33_r1_offset_bit_output.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w33_r1_offset_logic_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w33_r1_offset_logic_inout.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w33_r1_offset_logic_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w33_r1_offset_logic_input.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w33_r1_offset_logic_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w33_r1_offset_logic_output.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w33_r2_normal_bit_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w33_r2_normal_bit_inout.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w33_r2_normal_bit_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w33_r2_normal_bit_input.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w33_r2_normal_bit_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w33_r2_normal_bit_output.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w33_r2_normal_logic_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w33_r2_normal_logic_inout.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w33_r2_normal_logic_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w33_r2_normal_logic_input.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w33_r2_normal_logic_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w33_r2_normal_logic_output.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w33_r2_offset_bit_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w33_r2_offset_bit_inout.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w33_r2_offset_bit_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w33_r2_offset_bit_input.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w33_r2_offset_bit_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w33_r2_offset_bit_output.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w33_r2_offset_logic_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w33_r2_offset_logic_inout.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w33_r2_offset_logic_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w33_r2_offset_logic_input.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w33_r2_offset_logic_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w33_r2_offset_logic_output.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w65_r1_normal_bit_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w65_r1_normal_bit_inout.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w65_r1_normal_bit_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w65_r1_normal_bit_input.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w65_r1_normal_bit_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w65_r1_normal_bit_output.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w65_r1_normal_logic_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w65_r1_normal_logic_inout.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w65_r1_normal_logic_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w65_r1_normal_logic_input.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w65_r1_normal_logic_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w65_r1_normal_logic_output.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w65_r1_offset_bit_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w65_r1_offset_bit_inout.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w65_r1_offset_bit_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w65_r1_offset_bit_input.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w65_r1_offset_bit_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w65_r1_offset_bit_output.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w65_r1_offset_logic_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w65_r1_offset_logic_inout.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w65_r1_offset_logic_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w65_r1_offset_logic_input.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w65_r1_offset_logic_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w65_r1_offset_logic_output.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w65_r2_normal_bit_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w65_r2_normal_bit_inout.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w65_r2_normal_bit_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w65_r2_normal_bit_input.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w65_r2_normal_bit_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w65_r2_normal_bit_output.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w65_r2_normal_logic_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w65_r2_normal_logic_inout.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w65_r2_normal_logic_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w65_r2_normal_logic_input.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w65_r2_normal_logic_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w65_r2_normal_logic_output.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w65_r2_offset_bit_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w65_r2_offset_bit_inout.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w65_r2_offset_bit_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w65_r2_offset_bit_input.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w65_r2_offset_bit_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w65_r2_offset_bit_output.sv) | `contested` | `unresolved` | `Ik Vp Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w65_r2_offset_logic_inout`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w65_r2_offset_logic_inout.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w65_r2_offset_logic_input`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w65_r2_offset_logic_input.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch35/test_gen_dpi_packed_modes_w65_r2_offset_logic_output`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch35/test_gen_dpi_packed_modes_w65_r2_offset_logic_output.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp Xf` |
| [`gen/ch5/test_gen_cross_literal_fill_unsigned_unsized_one_add_signed_logic_65`](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/tests/gen/ch5/test_gen_cross_literal_fill_unsigned_unsized_one_add_signed_logic_65.sv) | `contested` | `unresolved` | `Ip Vp Kp Lf Gp Xp` |
