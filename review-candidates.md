# Review candidates

[日本語](review-candidates.ja.md)

Tests and clauses whose expected results rest least on anything but the reading of the standard, from the latest results of each simulator. A candidate is not a finding: a review against the standard decides. [How the reviews are recorded](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/docs/review-candidates.en.md).

## Results read

| Simulator | Version | Time | Suite commit |
| --- | --- | --- | --- |
| Icarus Verilog | `Icarus Verilog version 14.0 (devel) (s20260301-1307-g837b0c0e)` | 2026-12-01T09:08:19Z | `974102c4` |
| Verilator | `Verilator 5.055 devel rev v5.054-469-gb90547e6` | 2026-12-01T09:08:19Z | `974102c4` |
| kirimasim | `kirimasim 0.3.0 (commit 5ae30099481d), built with GNU 13.3.0` | 2026-12-01T09:08:19Z | `974102c4` |
| Lyra | `Lyra (commit 8f078873e71a)` | 2026-12-01T09:08:19Z | `974102c4` |
| Ghost | `private build c8db9a021ea7` | 2026-12-01T09:08:19Z | `974102c4` |

## Counts

| Candidate | Number |
| --- | ---: |
| Spec only, failing on Ghost, kirimasim and Lyra | 22 |
| Spec only, passing on kirimasim alone | 25 |
| Other spec-only tests passing nowhere | 34 |
| Release oracle, failing on both Ghost and Lyra | 6 |
| Clauses whose citing tests are all spec only | 255 |
| Tests with contested readings | 82 |

Results: I Icarus Verilog, V Verilator, K kirimasim, L Lyra, G Ghost; p pass, f fail, u unsupported, k known, - not run.

## Spec only, failing on Ghost, kirimasim and Lyra

| Test | Results |
| --- | --- |
| [`ch20/test_finish_diagnostic_two_reports_time_location_memory_and_cpu`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch20/test_finish_diagnostic_two_reports_time_location_memory_and_cpu.sv) | `Ik Vk Kf Lf Gf` |
| [`ch20/test_stop_suspends_each_call_and_resumes_same_tick`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch20/test_stop_suspends_each_call_and_resumes_same_tick.sv) | `Ik Vk Kf Lf Gf` |
| [`ch21/test_scan_reports_destination_for_suppressed_conversion`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch21/test_scan_reports_destination_for_suppressed_conversion.sv) | `Ik Vk Kf Lf Gf` |
| [`ch21/test_vcd_dumpvars_selects_single_bit_with_nonzero_vector_indices`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch21/test_vcd_dumpvars_selects_single_bit_with_nonzero_vector_indices.sv) | `Ik Vk Kf Lf Gf` |
| [`ch22/test_angle_include_search_uses_only_standard_files`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch22/test_angle_include_search_uses_only_standard_files.sv) | `Ik Vk Kf Lf Gf` |
| [`ch22/test_selected_default_keyword_set_controls_bit`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch22/test_selected_default_keyword_set_controls_bit.sv) | `Ik Vk Kf Lf Gf` |
| [`ch3/test_library_contains_all_seven_cell_categories`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch3/test_library_contains_all_seven_cell_categories.sv) | `Ik Vk Kf Lf Gf` |
| [`ch33/test_config_precompiled_cells`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch33/test_config_precompiled_cells.sv) | `Ik Vk Kf Lf Gf` |
| [`ch33/test_config_precompiled_transitive_cells`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch33/test_config_precompiled_transitive_cells.sv) | `Ik Vk Kf Lf Gf` |
| [`ch33/test_illegal_library_map_contains_a_module_declaration`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch33/test_illegal_library_map_contains_a_module_declaration.sv) | `Ik Vk Kf Lf Gf` |
| [`ch33/test_illegal_library_map_same_priority_file_match`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch33/test_illegal_library_map_same_priority_file_match.sv) | `Ik Vk Kf Lf Gf` |
| [`ch33/test_library_map_dot_and_parent_are_relative_to_the_map`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch33/test_library_map_dot_and_parent_are_relative_to_the_map.sv) | `Ik Vk Kf Lf Gf` |
| [`ch33/test_library_map_grammar_binds_config_and_local_include_lists`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch33/test_library_map_grammar_binds_config_and_local_include_lists.sv) | `Ik Vk Kf Lf Gf` |
| [`ch33/test_library_map_hierarchical_wildcard_matches_zero_and_nested_directories`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch33/test_library_map_hierarchical_wildcard_matches_zero_and_nested_directories.sv) | `Ik Vk Kf Lf Gf` |
| [`ch33/test_library_map_include_preserves_its_own_relative_paths`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch33/test_library_map_include_preserves_its_own_relative_paths.sv) | `Ik Vk Kf Lf Gf` |
| [`ch33/test_library_map_question_matches_exactly_one_character`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch33/test_library_map_question_matches_exactly_one_character.sv) | `Ik Vk Kf Lf Gf` |
| [`ch33/test_library_map_relative_directory_path_aliases`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch33/test_library_map_relative_directory_path_aliases.sv) | `Ik Vk Kf Lf Gf` |
| [`ch33/test_library_map_reversed_order_changes_selected_cell`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch33/test_library_map_reversed_order_changes_selected_cell.sv) | `Ik Vk Kf Lf Gf` |
| [`ch33/test_library_map_star_stays_within_a_path_component`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch33/test_library_map_star_stays_within_a_path_component.sv) | `Ik Vk Kf Lf Gf` |
| [`ch33/test_library_maps_prefer_explicit_then_wildcard_then_directory`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch33/test_library_maps_prefer_explicit_then_wildcard_then_directory.sv) | `Ik Vk Kf Lf Gf` |
| [`ch33/test_library_search_option_overrides_map_default_order`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch33/test_library_search_option_overrides_map_default_order.sv) | `Ik Vk Kf Lf Gf` |
| [`ch33/test_nested_library_map_includes_restore_the_containing_directory`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch33/test_nested_library_map_includes_restore_the_containing_directory.sv) | `Ik Vk Kf Lf Gf` |

## Spec only, passing on kirimasim alone

| Test | Results |
| --- | --- |
| [`ch4/test_primitive_terminal_direct_connections`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch4/test_primitive_terminal_direct_connections.sv) | `Ik Vk Kp Lu Gf` |
| [`gen/ch29/test_gen_cross_udp_129_andnot_pull_weak_down_down_vector`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch29/test_gen_cross_udp_129_andnot_pull_weak_down_down_vector.sv) | `Ik Vk Kp Lf Gf` |
| [`gen/ch29/test_gen_cross_udp_129_andnot_strong_weak_weak_down_down_scalar`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch29/test_gen_cross_udp_129_andnot_strong_weak_weak_down_down_scalar.sv) | `Ik Vk Kp Lf Gf` |
| [`gen/ch29/test_gen_cross_udp_129_ornot_default_strong_down_up_scalar`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch29/test_gen_cross_udp_129_ornot_default_strong_down_up_scalar.sv) | `Ik Vk Kp Lf Gf` |
| [`gen/ch29/test_gen_cross_udp_129_ornot_weak_strong_pull_up_up_vector`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch29/test_gen_cross_udp_129_ornot_weak_strong_pull_up_up_vector.sv) | `Ik Vk Kp Lf Gf` |
| [`gen/ch29/test_gen_cross_udp_1_andnot_weak_strong_weak_up_down_vector`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch29/test_gen_cross_udp_1_andnot_weak_strong_weak_up_down_vector.sv) | `Ik Vk Kp Lf Gf` |
| [`gen/ch29/test_gen_cross_udp_1_ornot_pull_pull_down_up_vector`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch29/test_gen_cross_udp_1_ornot_pull_pull_down_up_vector.sv) | `Ik Vk Kp Lf Gf` |
| [`gen/ch29/test_gen_cross_udp_1_ornot_strong_weak_weak_down_up_scalar`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch29/test_gen_cross_udp_1_ornot_strong_weak_weak_down_up_scalar.sv) | `Ik Vk Kp Lf Gf` |
| [`gen/ch29/test_gen_cross_udp_32_andnot_default_pull_down_up_vector`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch29/test_gen_cross_udp_32_andnot_default_pull_down_up_vector.sv) | `Ik Vk Kp Lf Gf` |
| [`gen/ch29/test_gen_cross_udp_32_andnot_pull_weak_up_up_scalar`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch29/test_gen_cross_udp_32_andnot_pull_weak_up_up_scalar.sv) | `Ik Vk Kp Lf Gf` |
| [`gen/ch29/test_gen_cross_udp_32_ornot_strong_weak_strong_up_down_vector`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch29/test_gen_cross_udp_32_ornot_strong_weak_strong_up_down_vector.sv) | `Ik Vk Kp Lf Gf` |
| [`gen/ch29/test_gen_cross_udp_32_ornot_weak_strong_strong_down_down_scalar`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch29/test_gen_cross_udp_32_ornot_weak_strong_strong_down_down_scalar.sv) | `Ik Vk Kp Lf Gf` |
| [`gen/ch29/test_gen_cross_udp_33_andnot_default_weak_down_up_vector`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch29/test_gen_cross_udp_33_andnot_default_weak_down_up_vector.sv) | `Ik Vk Kp Lf Gf` |
| [`gen/ch29/test_gen_cross_udp_33_andnot_weak_strong_pull_down_up_scalar`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch29/test_gen_cross_udp_33_andnot_weak_strong_pull_down_up_scalar.sv) | `Ik Vk Kp Lf Gf` |
| [`gen/ch29/test_gen_cross_udp_33_ornot_pull_strong_up_down_scalar`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch29/test_gen_cross_udp_33_ornot_pull_strong_up_down_scalar.sv) | `Ik Vk Kp Lf Gf` |
| [`gen/ch29/test_gen_cross_udp_33_ornot_strong_weak_pull_down_down_vector`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch29/test_gen_cross_udp_33_ornot_strong_weak_pull_down_down_vector.sv) | `Ik Vk Kp Lf Gf` |
| [`gen/ch29/test_gen_cross_udp_64_andnot_pull_pull_up_up_vector`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch29/test_gen_cross_udp_64_andnot_pull_pull_up_up_vector.sv) | `Ik Vk Kp Lf Gf` |
| [`gen/ch29/test_gen_cross_udp_64_andnot_strong_weak_strong_down_down_scalar`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch29/test_gen_cross_udp_64_andnot_strong_weak_strong_down_down_scalar.sv) | `Ik Vk Kp Lf Gf` |
| [`gen/ch29/test_gen_cross_udp_64_andnot_weak_strong_strong_down_up_scalar`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch29/test_gen_cross_udp_64_andnot_weak_strong_strong_down_up_scalar.sv) | `Ik Vk Kp Lf Gf` |
| [`gen/ch29/test_gen_cross_udp_64_ornot_default_weak_down_down_vector`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch29/test_gen_cross_udp_64_ornot_default_weak_down_down_vector.sv) | `Ik Vk Kp Lf Gf` |
| [`gen/ch29/test_gen_cross_udp_64_ornot_pull_weak_down_down_scalar`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch29/test_gen_cross_udp_64_ornot_pull_weak_down_down_scalar.sv) | `Ik Vk Kp Lf Gf` |
| [`gen/ch29/test_gen_cross_udp_65_andnot_pull_strong_down_up_scalar`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch29/test_gen_cross_udp_65_andnot_pull_strong_down_up_scalar.sv) | `Ik Vk Kp Lf Gf` |
| [`gen/ch29/test_gen_cross_udp_65_andnot_strong_weak_pull_down_up_vector`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch29/test_gen_cross_udp_65_andnot_strong_weak_pull_down_up_vector.sv) | `Ik Vk Kp Lf Gf` |
| [`gen/ch29/test_gen_cross_udp_65_ornot_default_pull_up_down_scalar`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch29/test_gen_cross_udp_65_ornot_default_pull_up_down_scalar.sv) | `Ik Vk Kp Lf Gf` |
| [`gen/ch29/test_gen_cross_udp_65_ornot_weak_strong_weak_down_down_vector`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch29/test_gen_cross_udp_65_ornot_weak_strong_weak_down_down_vector.sv) | `Ik Vk Kp Lf Gf` |

## Other spec-only tests passing nowhere

| Test | Results |
| --- | --- |
| [`ch14/test_illegal_clocking_cycle_delay_negative_integer`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch14/test_illegal_clocking_cycle_delay_negative_integer.sv) | `Ik Vk Ku Lf Gf` |
| [`ch18/test_constraint_function_priority_does_not_prune_high_randc_cycle`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch18/test_constraint_function_priority_does_not_prune_high_randc_cycle.sv) | `Ik Vk Ku Lf Gf` |
| [`ch18/test_constraint_function_priority_partition`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch18/test_constraint_function_priority_partition.sv) | `Ik Vk Ku Lf Gf` |
| [`ch19/test_coverpoint_distinguishes_literal_unknowns_from_evaluated_unknowns`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch19/test_coverpoint_distinguishes_literal_unknowns_from_evaluated_unknowns.sv) | `Ik Vk Ku Lf Gf` |
| [`ch19/test_default_sequence_catches_first_unmatched_transition`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch19/test_default_sequence_catches_first_unmatched_transition.sv) | `Ik Vk Ku Lf Gf` |
| [`ch20/test_stacktrace_resumed_task_context`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch20/test_stacktrace_resumed_task_context.sv) | `Ik Vk Kf Lu Gf` |
| [`ch20/test_stacktrace_task_and_function_results`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch20/test_stacktrace_task_and_function_results.sv) | `Ik Vk Kf Lu Gf` |
| [`ch31/test_inconsistent_negative_limits_clear_numerically_smallest_limit`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch31/test_inconsistent_negative_limits_clear_numerically_smallest_limit.sv) | `Ik Vk Ku Lf Gf` |
| [`ch31/test_inconsistent_negative_timing_recalculates_after_each_relaxation`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch31/test_inconsistent_negative_timing_recalculates_after_each_relaxation.sv) | `Ik Vk Ku Lf Gf` |
| [`ch31/test_negative_recrem_delayed_condition_roles`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch31/test_negative_recrem_delayed_condition_roles.sv) | `Ik Vk Ku Lf Gf` |
| [`ch31/test_negative_setup_shift_clamps_adjusted_hold_and_warns`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch31/test_negative_setup_shift_clamps_adjusted_hold_and_warns.sv) | `Ik Vk Ku Lf Gf` |
| [`ch31/test_negative_setuphold_delayed_condition_roles`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch31/test_negative_setuphold_delayed_condition_roles.sv) | `Ik Vk Ku Lf Gf` |
| [`ch31/test_negative_setuphold_explicit_and_implicit_latches`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch31/test_negative_setuphold_explicit_and_implicit_latches.sv) | `Ik Vk Ku Lf Gf` |
| [`ch31/test_negative_setuphold_has_exclusive_window_endpoints`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch31/test_negative_setuphold_has_exclusive_window_endpoints.sv) | `Ik Vk Ku Lf Gf` |
| [`ch31/test_negative_setuphold_notifier_tracks_repeated_delayed_edges`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch31/test_negative_setuphold_notifier_tracks_repeated_delayed_edges.sv) | `Ik Vk Ku Lf Gf` |
| [`ch31/test_negative_timing_adjusts_all_check_categories`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch31/test_negative_timing_adjusts_all_check_categories.sv) | `Ik Vk Ku Lf Gf` |
| [`ch31/test_negative_timing_condition_compares_undelayed_input_at_delayed_edge`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch31/test_negative_timing_condition_compares_undelayed_input_at_delayed_edge.sv) | `Ik Vk Ku Lf Gf` |
| [`ch31/test_negative_timing_copies_align_setup_and_hold`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch31/test_negative_timing_copies_align_setup_and_hold.sv) | `Ik Vk Ku Lf Gf` |
| [`ch31/test_negative_timing_notifiers_follow_delayed_violating_edges`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch31/test_negative_timing_notifiers_follow_delayed_violating_edges.sv) | `Ik Vk Ku Lf Gf` |
| [`ch31/test_recrem_negative_limits_apply_timestamp_and_timecheck_conditions`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch31/test_recrem_negative_limits_apply_timestamp_and_timecheck_conditions.sv) | `Ik Vk Ku Lf Gf` |
| [`ch31/test_setuphold_and_recrem_shift_the_same_violation_window`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch31/test_setuphold_and_recrem_shift_the_same_violation_window.sv) | `Ik Vk Ku Lf Gf` |
| [`ch31/test_setuphold_negative_limits_event_roles_and_conditions`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch31/test_setuphold_negative_limits_event_roles_and_conditions.sv) | `Ik Vk Ku Lf Gf` |
| [`ch31/test_setuphold_uses_explicit_delayed_reference_for_both_checks`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch31/test_setuphold_uses_explicit_delayed_reference_for_both_checks.sv) | `Ik Vk Ku Lf Gf` |
| [`ch31/test_skew_checks_use_undelayed_timing_inputs`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch31/test_skew_checks_use_undelayed_timing_inputs.sv) | `Ik Vk Ku Lf Gf` |
| [`ch31/test_specify_output_waits_for_longer_negative_timing_delay`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch31/test_specify_output_waits_for_longer_negative_timing_delay.sv) | `Ik Vk Ku Lf Gf` |
| [`ch31/test_timing_condition_can_use_explicit_delayed_reference_value`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch31/test_timing_condition_can_use_explicit_delayed_reference_value.sv) | `Ik Vk Ku Lf Gf` |
| [`ch32/test_sdf_task_arguments_override_configuration_scaling`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch32/test_sdf_task_arguments_override_configuration_scaling.sv) | `Ik Vk Ku Lu Gf` |
| [`ch35/test_dpi_export_task_result`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch35/test_dpi_export_task_result.sv) | `Ik Vk Ku Lf Gf` |
| [`ch37/test_vpi_interface_and_module_specify_paths_distinguish_legacy_owner`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_interface_and_module_specify_paths_distinguish_legacy_owner.sv) | `Ik Vk Ku Lu Gf` |
| [`ch37/test_vpi_interface_specify_paths_keep_interface_owner`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_interface_specify_paths_keep_interface_owner.sv) | `Ik Vk Ku Lu Gf` |
| [`ch37/test_vpi_program_array_interface_port_relation`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_program_array_interface_port_relation.sv) | `Ik Vk Ku Lu Gf` |
| [`ch37/test_vpi_program_scalar_interface_port_relation`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_program_scalar_interface_port_relation.sv) | `Ik Vk Ku Lu Gf` |
| [`ch37/test_vpi_size_callbacks_precede_value_callbacks_and_report_new_size`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_size_callbacks_precede_value_callbacks_and_report_new_size.sv) | `Ik Vk Ku Lu Gf` |
| [`ch39/test_vpi_assertion_system_fail_action_controls_respect_scope`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch39/test_vpi_assertion_system_fail_action_controls_respect_scope.sv) | `Ik Vk Ku Lu Gf` |

## Release oracle, failing on both Ghost and Lyra

| Test | Results |
| --- | --- |
| [`ch35/test_dpi_export_task_and_result`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch35/test_dpi_export_task_and_result.sv) | `Ik Vf Ku Lf Gf` |
| [`ch5/test_tool_system_function_raw_simulation_time`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch5/test_tool_system_function_raw_simulation_time.sv) | `Ip Vk Kf Lf Gf` |
| [`ch6/test_vectored_bit_select_when_permitted`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch6/test_vectored_bit_select_when_permitted.sv) | `Ip Vp Kf Lf Gf` |
| [`ch6/test_vectored_part_select_when_permitted`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch6/test_vectored_part_select_when_permitted.sv) | `Ip Vp Kf Lf Gf` |
| [`gen/ch29/test_gen_cross_udp_1_andnot_default_strong_down_down_scalar`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch29/test_gen_cross_udp_1_andnot_default_strong_down_down_scalar.sv) | `Ip Vk Kp Lf Gf` |
| [`imported/ch28/test_gate_containers`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/imported/ch28/test_gate_containers.sv) | `Ip Vk Kp Lf Gf` |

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
| 17.4 | 2 |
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
| 19.6.1.3 | 4 |
| 19.6.2 | 4 |
| 21.7.3.4 | 4 |
| 21.7.3.5 | 4 |
| 21.7.3.6.1 | 4 |
| 28.16.2.1 | 4 |
| 28.16.2.2 | 4 |
| 32.4.3 | 4 |
| 33.3.1.1 | 4 |
| 33.3.2 | 4 |
| 37.18 | 4 |
| 37.19 | 4 |
| 37.21 | 4 |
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
| 16.12.18 | 5 |
| 19.6.1.4 | 5 |
| 19.9 | 5 |
| 21.7.4.2 | 5 |
| 21.7.4.3.1 | 5 |
| 31.9.3 | 5 |
| 33.4.2 | 5 |
| 37.3.6 | 5 |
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
| 37.6 | 9 |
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
| 39.5.1 | 14 |
| 16.12.17 | 15 |
| 37.59 | 15 |
| 21.7.3.1 | 16 |
| 40.2.2 | 16 |
| 40.3.2.2 | 16 |
| 17.7.2 | 17 |
| 36.12.1 | 17 |
| 37.33 | 17 |
| 37.47 | 17 |
| 39.5.2 | 17 |
| 11.9 | 18 |
| 37.32 | 18 |
| 31.3.2 | 19 |
| 37.31 | 19 |
| 16.11 | 20 |
| 36.12.2.1 | 21 |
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

The tests of the [ledger of contested readings](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/docs/interpretation-splits.en.md), listed apart; they stay in the candidates above and no count changes.

| Test | Kind | Status | Results |
| --- | --- | --- | --- |
| [`ch11/test_equality_class_interface_chandle_handles`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch11/test_equality_class_interface_chandle_handles.sv) | `contested` | `unresolved` | `Ik Vk Ku Lf Gp` |
| [`ch11/test_illegal_stream_with_on_two_dimensional_array`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch11/test_illegal_stream_with_on_two_dimensional_array.sv) | `contested` | `unresolved` | `Ip Vp Ku Lf Gp` |
| [`ch16/test_first_match_items_and_boolean_or`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch16/test_first_match_items_and_boolean_or.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch16/test_sequence_consecutive_repetition`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch16/test_sequence_consecutive_repetition.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch16/test_sequence_empty_match_concatenation`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch16/test_sequence_empty_match_concatenation.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch16/test_sequence_empty_match_fusion`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch16/test_sequence_empty_match_fusion.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch16/test_sequence_local_formal_assignment`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch16/test_sequence_local_formal_assignment.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch17/test_checker_assertion_placement`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch17/test_checker_assertion_placement.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch18/test_inline_local_scope_binding`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch18/test_inline_local_scope_binding.sv) | `contested` | `unresolved` | `Ik Vk Ku Lp Gp` |
| [`ch18/test_rand_mode_inactive_handle`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch18/test_rand_mode_inactive_handle.sv) | `contested` | `unresolved` | `Ik Vk Ku Lp Gp` |
| [`ch18/test_randomize_callback_override`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch18/test_randomize_callback_override.sv) | `contested` | `unresolved` | `Ik Vk Ku Lp Gp` |
| [`ch19/test_cg_four_state_literal_wildcard_enum`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch19/test_cg_four_state_literal_wildcard_enum.sv) | `contested` | `unresolved` | `Ik Vk Ku Lf Gp` |
| [`ch19/test_cg_option_levels_readback`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch19/test_cg_option_levels_readback.sv) | `contested` | `unresolved` | `Ik Vk Ku Lp Gp` |
| [`ch20/test_pla_all_forms`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch20/test_pla_all_forms.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch20/test_pla_sync_snapshot_versus_async_update`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch20/test_pla_sync_snapshot_versus_async_update.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch21/test_fwrite_unformatted_aggregates`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch21/test_fwrite_unformatted_aggregates.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch21/test_illegal_value_plusargs_bad_format`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch21/test_illegal_value_plusargs_bad_format.sv) | `contested` | `unresolved` | `Ik Vk Ku Lf Gp` |
| [`ch22/test_illegal_include_absolute_path_in_angle_brackets`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch22/test_illegal_include_absolute_path_in_angle_brackets.sv) | `contested` | `unresolved` | `Ip Vk Kf Lf Gp` |
| [`ch23/test_defparam_block_task_function_parameters`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch23/test_defparam_block_task_function_parameters.sv) | `contested` | `unresolved` | `If Vk Kp Lf Gp` |
| [`ch23/test_port_collapse_uwire_external_delay`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch23/test_port_collapse_uwire_external_delay.sv) | `contested` | `unresolved` | `Ik Vp Kf Lf Gp` |
| [`ch30/test_illegal_specify_edge_path_same_edge_and_condition`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch30/test_illegal_specify_edge_path_same_edge_and_condition.sv) | `contested` | `unresolved` | `Ip Vk Ku Lf Gp` |
| [`ch31/test_illegal_setuphold_negative_sum`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch31/test_illegal_setuphold_negative_sum.sv) | `contested` | `unresolved` | `Ik Vk Ku Lf Gp` |
| [`ch31/test_illegal_timing_condition_two_signals`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch31/test_illegal_timing_condition_two_signals.sv) | `contested` | `unresolved` | `Ip Vk Ku Lf Gp` |
| [`ch31/test_timing_check_condition_x`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch31/test_timing_check_condition_x.sv) | `contested` | `unresolved` | `Ik Vk Ku Lf Gp` |
| [`ch32/test_sdf_scale_type_members`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch32/test_sdf_scale_type_members.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch33/test_config_cell_parameter`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch33/test_config_cell_parameter.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp` |
| [`ch33/test_duplicate_cell_last_definition_wins`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch33/test_duplicate_cell_last_definition_wins.sv) | `contested` | `unresolved` | `Ik Vk Kf Lf Gp` |
| [`ch36/test_vpi_chk_error_callbacks`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch36/test_vpi_chk_error_callbacks.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch36/test_vpi_compatibility_1800v2017_mode`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch36/test_vpi_compatibility_1800v2017_mode.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch36/test_vpi_compatibility_1800v2023_mode`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch36/test_vpi_compatibility_1800v2023_mode.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch36/test_vpi_compiletf_sizetf`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch36/test_vpi_compiletf_sizetf.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch37/test_vpi_atomic_task_call_label`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_atomic_task_call_label.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch37/test_vpi_attribute_value_types`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_attribute_value_types.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch37/test_vpi_class_relations_scope_typespec`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_class_relations_scope_typespec.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch37/test_vpi_cont_assign_bits_delays`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_cont_assign_bits_delays.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch37/test_vpi_generate_nettype_typedef`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_generate_nettype_typedef.sv) | `standard_gap` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch37/test_vpi_interconnect_array_ranges`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_interconnect_array_ranges.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch37/test_vpi_interface_and_module_specify_paths_distinguish_legacy_owner`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_interface_and_module_specify_paths_distinguish_legacy_owner.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gf` |
| [`ch37/test_vpi_interface_specify_paths_keep_interface_owner`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_interface_specify_paths_keep_interface_owner.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gf` |
| [`ch37/test_vpi_iterator_objects`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_iterator_objects.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch37/test_vpi_module_paths`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_module_paths.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch37/test_vpi_named_event_relations`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_named_event_relations.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch37/test_vpi_named_events`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_named_events.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch37/test_vpi_net_driver_objects`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_net_driver_objects.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch37/test_vpi_nettype_alias_chain_relations`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_nettype_alias_chain_relations.sv) | `standard_gap` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch37/test_vpi_nettype_declarations`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_nettype_declarations.sv) | `standard_gap` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch37/test_vpi_nettype_net_parts`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_nettype_net_parts.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch37/test_vpi_nettype_relations`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_nettype_relations.sv) | `standard_gap` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch37/test_vpi_prefix_allocation`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_prefix_allocation.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch37/test_vpi_program_array_interface_port_relation`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_program_array_interface_port_relation.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gf` |
| [`ch37/test_vpi_program_interface_relations`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_program_interface_relations.sv) | `contested` | `resolved` | `Ik Vk Ku Lu Gp` |
| [`ch37/test_vpi_program_scalar_interface_port_relation`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_program_scalar_interface_port_relation.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gf` |
| [`ch37/test_vpi_property_operator_kinds`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_property_operator_kinds.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch37/test_vpi_select_objects_event_arrays`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_select_objects_event_arrays.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch37/test_vpi_size_change_callback`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_size_change_callback.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch37/test_vpi_statement_control_kinds`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_statement_control_kinds.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch37/test_vpi_tf_call_kinds_relations`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_tf_call_kinds_relations.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch37/test_vpi_unbounded_const_ranges`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch37/test_vpi_unbounded_const_ranges.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch38/test_vpi_error_callback_runtime_errors`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch38/test_vpi_error_callback_runtime_errors.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch38/test_vpi_get_value_array`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch38/test_vpi_get_value_array.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch38/test_vpi_get_value_real_conversion`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch38/test_vpi_get_value_real_conversion.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch38/test_vpi_mcd_open_reuse`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch38/test_vpi_mcd_open_reuse.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch38/test_vpi_value_change_event`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch38/test_vpi_value_change_event.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch39/test_vpi_assertion_reset_restores_initial_state`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch39/test_vpi_assertion_reset_restores_initial_state.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch40/test_coverage_control_package_scope`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch40/test_coverage_control_package_scope.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch40/test_coverage_fsm_next_state_pragmas`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch40/test_coverage_fsm_next_state_pragmas.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch40/test_vpi_coverage_save_merge`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch40/test_vpi_coverage_save_merge.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch6/test_a2_1_3_interconnect_declaration_identifiers`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch6/test_a2_1_3_interconnect_declaration_identifiers.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch6/test_builtin_net_declaration_forms`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch6/test_builtin_net_declaration_forms.sv) | `contested` | `unresolved` | `Ik Vk Ku Lu Gp` |
| [`ch7/test_array_ordering_methods_and_index_queries`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch7/test_array_ordering_methods_and_index_queries.sv) | `contested` | `unresolved` | `Ik Vk Ku Lf Gp` |
| [`ch7/test_illegal_string_in_untagged_union`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch7/test_illegal_string_in_untagged_union.sv) | `contested` | `unresolved` | `Ik Vk Kp Lf Gp` |
| [`ch7/test_illegal_unique_index_without_with_struct_elements`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch7/test_illegal_unique_index_without_with_struct_elements.sv) | `contested` | `unresolved` | `Ik Vk Ku Lf Gp` |
| [`ch7/test_illegal_unique_without_with_struct_elements`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/ch7/test_illegal_unique_without_with_struct_elements.sv) | `contested` | `unresolved` | `Ik Vk Ku Lf Gp` |
| [`gen/ch20/test_gen_cross_dpiquery_1_up_neg_one_4_sized_offset_same_variable`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch20/test_gen_cross_dpiquery_1_up_neg_one_4_sized_offset_same_variable.sv) | `contested` | `unresolved` | `Ik Vk Ku Lf Gp` |
| [`gen/ch20/test_gen_cross_dpiquery_2_up_pos_one_4_sized_offset_same_variable`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch20/test_gen_cross_dpiquery_2_up_pos_one_4_sized_offset_same_variable.sv) | `contested` | `unresolved` | `Ik Vk Ku Lf Gp` |
| [`gen/ch20/test_gen_cross_dpiquery_3_up_neg_one_4_open_offset_switch_literal`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch20/test_gen_cross_dpiquery_3_up_neg_one_4_open_offset_switch_literal.sv) | `contested` | `unresolved` | `Ik Vk Ku Lf Gp` |
| [`gen/ch21/test_gen_cross_litfmt_fill_b_display_param`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch21/test_gen_cross_litfmt_fill_b_display_param.sv) | `contested` | `unresolved` | `Ip Vp Kp Lf Gp` |
| [`gen/ch33/test_gen_cross_config_1_both_reset_all_0_if_literal_direct`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch33/test_gen_cross_config_1_both_reset_all_0_if_literal_direct.sv) | `contested` | `unresolved` | `Ik Vk Kf Lf Gp` |
| [`gen/ch33/test_gen_cross_config_32_defparam_reset_all_0_case_literal_wrapped`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch33/test_gen_cross_config_32_defparam_reset_all_0_case_literal_wrapped.sv) | `contested` | `unresolved` | `Ik Vk Kf Lf Gp` |
| [`gen/ch33/test_gen_cross_config_32_defparam_reset_all_0_if_literal_direct`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch33/test_gen_cross_config_32_defparam_reset_all_0_if_literal_direct.sv) | `contested` | `unresolved` | `Ik Vk Kf Lf Gp` |
| [`gen/ch33/test_gen_cross_config_64_both_reset_all_0_if_literal_wrapped`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch33/test_gen_cross_config_64_both_reset_all_0_if_literal_wrapped.sv) | `contested` | `unresolved` | `Ik Vk Kf Lf Gp` |
| [`gen/ch5/test_gen_cross_literal_fill_unsigned_unsized_one_add_signed_logic_65`](https://github.com/kurochan001/kirimasim-tests/blob/974102c4aa2ee6ab28802d19aea24a26913f2c3b/tests/gen/ch5/test_gen_cross_literal_fill_unsigned_unsized_one_add_signed_logic_65.sv) | `contested` | `unresolved` | `Ip Vp Kp Lf Gp` |
