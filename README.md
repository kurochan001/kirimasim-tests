# Nightly results of kirimasim-tests

[English](README.md) / [日本語](README.ja.md)

The [nightly workflow](https://github.com/kurochan001/kirimasim-tests/actions/workflows/nightly.yml) of [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) writes this branch. Each night it runs the simulation tests on `main` with each simulator, adds the results to `history.json` and draws the charts below. The suite total includes formal-only tests. Each simulator row counts simulation tests. Local runs can also be imported and are marked `local`. A test matches when its output and specified checks agree with the expected result, or an illegal design is rejected with the required diagnostic; see the suite's README for what each status means.

Latest run: 2026-12-28 02:37 UTC, suite commit [`6b21052`](https://github.com/kurochan001/kirimasim-tests/commit/6b2105298d294ccf01641e5559e5010bf74393ce), 23221 tests, [workflow run](https://github.com/kurochan001/kirimasim-tests/actions/runs/52184622333).

## Latest results per simulator

Each row and chapter-table column uses that simulator's most recent recorded run. Dates, suite commits and test counts can differ; older results retain their own dates and are not treated as part of the latest run.

A green workflow does not mean every test passed: [why Differ can remain](https://github.com/kurochan001/kirimasim-tests/blob/6b2105298d294ccf01641e5559e5010bf74393ce/docs/faq.en.md#q11-why-can-nightly-be-green-with-differ-results). Read [status meanings and per-test evidence](https://github.com/kurochan001/kirimasim-tests/blob/6b2105298d294ccf01641e5559e5010bf74393ce/docs/faq.en.md#q9-what-do-match-differ-known-difference-and-unsupported-mean) before comparing totals.

| Simulator | Version | Run (UTC) | Suite | Source | Match | Differ | Known differences | Unsupported |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| Icarus Verilog | Icarus Verilog version 14.0 (devel) (s20260301-1792-g3fe0dedf) | 2026-12-28 02:37 | [`6b21052`](https://github.com/kurochan001/kirimasim-tests/commit/6b2105298d294ccf01641e5559e5010bf74393ce) | nightly | 12902 (56.2%) | 21 | 10026 | 0 |
| Verilator | Verilator 5.055 devel rev v5.054-711-g90890076 | 2026-12-28 02:37 | [`6b21052`](https://github.com/kurochan001/kirimasim-tests/commit/6b2105298d294ccf01641e5559e5010bf74393ce) | nightly | 11901 (51.9%) | 27 | 11021 | 0 |
| kirimasim | kirimasim 0.7.5 (commit 632a8c0b9fe9), built with GNU 13.3.0 | 2026-12-28 02:37 | [`6b21052`](https://github.com/kurochan001/kirimasim-tests/commit/6b2105298d294ccf01641e5559e5010bf74393ce) | nightly | 22785 (99.3%) | 59 | 1 | 104 |
| Lyra | Lyra (commit 5342dca177d6) | 2026-12-28 02:37 | [`6b21052`](https://github.com/kurochan001/kirimasim-tests/commit/6b2105298d294ccf01641e5559e5010bf74393ce) | nightly | 19750 (86.1%) | 1140 | 0 | 2059 |
| Ghost | private build a0c3da890e5a | 2026-12-28 02:37 | [`6b21052`](https://github.com/kurochan001/kirimasim-tests/commit/6b2105298d294ccf01641e5559e5010bf74393ce) | nightly | 22918 (99.9%) | 28 | 2 | 1 |
| Xezim | xezim version 0.11.8 (commit b05fda126be5) | 2026-12-28 02:37 | [`6b21052`](https://github.com/kurochan001/kirimasim-tests/commit/6b2105298d294ccf01641e5559e5010bf74393ce) | nightly | 18022 (78.5%) | 4896 | 0 | 31 |

Ghost: 2 verified alternative standard readings (in Known), 1 not-applicable simulator-specific tests (in Unsupported). The historical totals and denominator retain these records; the README progress chart separates them.

### Normative test match rate (separate from historical totals)

The denominator includes applicable core tests and the independent scalar/array VPI probes; unsupported normative tests remain applicable. Only explicitly designated interpretation probes and tool-specific N/A are excluded. Missing evidence withholds the rate. Historical Match above is unchanged. D/O are observations, not normative passes. See the [interpretation ledger](https://github.com/kurochan001/kirimasim-tests/blob/main/coverage/interpretation-splits.json).

| Simulator | Normative match | Normative differ / known / unsupported / missing | D / O / error / unsupported / missing | N/A |
| --- | ---: | --- | --- | ---: |
| Icarus Verilog | 12902/22949 (56.2%) | 21 / 10024 / 2 / 0 | 0 / 0 / 0 / 2 / 0 | 0 |
| Verilator | 11901/22948 (51.9%) | 29 / 11018 / 0 / 0 | 0 / 0 / 2 / 0 / 0 | 1 |
| kirimasim | 22786/22948 (99.3%) | 58 / 0 / 104 / 0 | 0 / 2 / 0 / 0 / 0 | 1 |
| Lyra | 19750/22948 (86.1%) | 1139 / 0 / 2059 / 0 | 0 / 0 / 0 / 2 / 0 | 1 |
| Ghost | 22919/22948 (99.9%) | 29 / 0 / 0 / 0 | 0 / 1 / 1 / 0 / 0 | 1 |
| Xezim | 18022/22948 (78.5%) | 4896 / 0 / 30 / 0 | 0 / 0 / 2 / 0 / 0 | 1 |

D = diagram-oriented observation; O = actual-owner-oriented observation. Per-probe verdicts and fingerprints are in history.json and latest/*.json.

Ghost is an unidentified simulator taking part before its public debut. For now, only its test results step out from behind the curtain. Its name, source and build logs remain private; build IDs are executable hashes.

![Tests that match their expected results](charts/overview.svg?v=20261228T023742)

![Share of the tests that match](charts/rate.svg?v=20261228T023742)

## Changes in the latest run

Tests that match now but did not in the previous run of the same simulator, and tests that matched then but do not now. Tests added to the suite are counted in the table above.

### Icarus Verilog

Newly match (9): `ch20/test_dimensions_of_types_without_dimensions`, `gen/ch6/test_gen_enum_nav_17_bit_invalid_zero`, `gen/ch6/test_gen_enum_nav_17_logic_invalid_zero`, `gen/ch6/test_gen_enum_nav_33_bit_invalid_zero`, `gen/ch6/test_gen_enum_nav_33_logic_invalid_zero`, `gen/ch6/test_gen_enum_nav_5_bit_invalid_zero`, `gen/ch6/test_gen_enum_nav_5_logic_invalid_zero`, `gen/ch6/test_gen_enum_nav_65_bit_invalid_zero`, `gen/ch6/test_gen_enum_nav_65_logic_invalid_zero`

### Verilator

Newly match (1): `ch20/test_dimensions_of_types_without_dimensions`

### kirimasim

Newly match (152): `ch10/test_continuous_assignment_of_class_handle`, `ch10/test_nonblocking_assignment_copies_class_handle`, `ch11/test_class_stream_cycle_observation`, `ch11/test_conditional_class_branches_result_type`, `ch11/test_stream_item_order_struct_union_object_assoc`, `ch11/test_stream_unpack_consumes_left_converts_state_keeps_objects`, `ch13/test_function_controls_other_and_own_process`, `ch13/test_function_declaration_scoped_and_override_forms`, `ch16/test_assertion_clock_expressions_global_clock`, `ch16/test_assertion_gated_clock_current_value`, `ch16/test_assertion_sequence_clock_delay`, `ch16/test_concurrent_boolean_truth_array_samples`, `ch16/test_deferred_assertion_flush`, `ch16/test_expect_action_control`, `ch16/test_sampled_automatic_const_current`, `ch16/test_sampled_operands_of_inside_equivalence_and_queries`, `ch16/test_sampled_value_time_zero_defaults`, `ch16/test_sequence_match_item_and_triggered_method`, `ch18/test_active_constraint_functions_execute`, `ch18/test_constraint_foreach_scope_dimensions`, `ch18/test_constraint_function_argument_priority_holds_for_narrow_arguments`, `ch18/test_constraint_function_cycle_runtime_error`, `ch18/test_constraint_function_order`, `ch18/test_constraint_function_priority_does_not_prune_high_randc_cycle`, `ch18/test_constraint_function_priority_partition`, `ch18/test_constraint_inside_state_variables`, `ch18/test_dist_on_associative_array_element`, `ch18/test_extern_constraint_function`, `ch18/test_foreach_dynamic_multidim_constraint`, `ch18/test_rand_mode_struct_members`, `ch18/test_rand_two_dimensional_array_of_structures`, `ch18/test_random_array_kinds`, `ch18/test_solve_before_between_elements_of_one_array`, `ch18/test_unique_array_slice_single`, `ch19/test_19_extra_type_option_mutation`, `ch19/test_cg_bins_with_distribution_order`, `ch19/test_cg_block_event_begin_end`, `ch19/test_cg_coverage_event_kinds`, `ch19/test_cg_derived_option_override`, `ch19/test_cg_embedded_inheritance`, `ch19/test_cg_extends_inherited_event_base_handle`, `ch19/test_cg_extends_type_option_inherited`, `ch19/test_cg_inheritance_args_and_cross`, `ch19/test_cg_merge_auto_and_transition_names`, `ch19/test_cg_merge_auto_bin_names`, `ch19/test_cg_merge_state_bin_names`, `ch19/test_cg_real_fixed_bin_items_and_names`, `ch19/test_cg_real_open_bin_names_merge`, `ch19/test_cg_sampling_instant_and_strobe`, `ch19/test_cg_type_coverage_merge`, `ch19/test_cg_zero_denominator_groups`, `ch19/test_class_covergroup_extends_inherits_and_adds_sampled_bins`, `ch19/test_covergroup_block_event_forms`, `ch19/test_covergroup_declaration_and_option_forms`, `ch20/test_dimensions_of_types_without_dimensions`, `ch20/test_finish_ends_simulation`, `ch20/test_isunbounded_package_and_hierarchical_parameter_names`, `ch20/test_printtimescale_unit_root_names`, `ch21/test_illegal_readmem_address_outside_slice`, `ch21/test_illegal_readmem_higher_range`, `ch21/test_readmem_dynamic_array_not_resized`, `ch21/test_sscanf_m_hierarchical_path`, `ch21/test_sscanf_t_uses_timeformat`, `ch21/test_sscanf_v_strength_values`, `ch21/test_writemem_dynamic_array_no_addresses`, `ch23/test_ansi_port_ref_inout_initialized_output_default_input`, `ch23/test_module_ref_port`, `ch23/test_non_ansi_port_declaration_kinds`, `ch23/test_port_data_types_and_ref_share`, `ch23/test_syntax_port_declaration_forms`, `ch25/test_broadcast_read_updates_only_addressed_bank`, `ch25/test_extern_forkjoin_disable_interface_and_module`, `ch25/test_extern_forkjoin_without_definition_runtime_error`, `ch25/test_interface_abstract_methods_and_broadcast`, `ch25/test_interface_extern_and_generate_items`, `ch25/test_interface_task_export`, `ch25/test_modport_import_export_prototypes_clocking_and_named_port`, `ch26/test_std_package_system_types`, `ch28/test_gate_delay_forms`, `ch3/test_port_kinds_connect_two_name_spaces`, `ch3/test_step_is_global_time_precision`, `ch35/test_35_extra_H_8_10_1_string_arrays`, `ch35/test_a2_5_dpi_open_array_packed_dimension`, `ch35/test_dpi_open_array_unsized_ranges_per_call`, `ch35/test_dpi_open_packed_dimension`, `ch35/test_dpi_range_mapping_import_export`, `ch35/test_dpi_reference_arguments_forwarded`, `ch35/test_dpi_unpacked_aggregate_arguments`, `ch35/test_dpi_unpacked_struct`, `ch35/test_dpi_unpacked_struct_native_layout`, `ch35/test_dpi_unpacked_types_c_layout_and_embedded_arrays`, `ch35/test_svdpi_h_open_array_queries_and_whole_pointer`, `ch37/test_vpi_attribute_object`, `ch37/test_vpi_attribute_parents`, `ch37/test_vpi_attribute_ports_params`, `ch37/test_vpi_callback_relationship_arrows`, `ch37/test_vpi_direct_modport_expression`, `ch37/test_vpi_extended_attribute_owners`, `ch37/test_vpi_interface_program`, `ch37/test_vpi_interface_tf_decl_relations` and 52 more

No longer match (1):

- `ch37/test_vpi_attribute_value_types`: differ — output differs: line 4 is 'text: format vpiStringVal, string AB', expected 'text: format vpiVectorVal, aval 4142 bval 0'

### Lyra

Newly match (4): `ch16/test_expect_action_control`, `ch20/test_dimensions_of_types_without_dimensions`, `ch26/test_std_package_system_types`, `ch7/test_associative_key_uses_queue_and_string_values_structurally`

### Ghost

Newly match (36): `ch10/test_continuous_assignment_to_package_variables`, `ch10/test_force_package_variable_and_rooted_names`, `ch13/test_function_struct_return_member_or_scope`, `ch17/test_checker_assumptions_see_active_and_reactive_clock_events_at_same_time`, `ch18/test_constraint_inside_mixed_signedness`, `ch18/test_dist_on_associative_array_element`, `ch18/test_rand_two_dimensional_array_of_structures`, `ch18/test_randcase_weights_wider_than_64_bits`, `ch18/test_random_array_resize_modes`, `ch18/test_scope_randomize_array_variables`, `ch21/test_monitor_list_is_shared_by_all_instances`, `ch27/test_same_class_name_in_generate_blocks`, `ch28/test_supply_net_arrays_resolve_each_element`, `ch37/test_vpi_literal_argument_constant_types`, `ch6/test_enum_base_type_range_selects`, `ch9/test_disable_task_waiting_for_mailbox_semaphore_process`, `gen/ch17/test_gen_cross_checksample_1_interface_named_edge_blocking_posedge_explicit_parity`, `gen/ch17/test_gen_cross_checksample_8_interface_positional_edge_blocking_posedge_default_nonzero`, `gen/ch8/test_gen_cross_class_array_dynamic_1_1_first_alias_source_element`, `gen/ch8/test_gen_cross_class_array_dynamic_1_3_first_shallow_source_resize`, `gen/ch8/test_gen_cross_class_array_dynamic_33_1_last_shallow_source_element`, `gen/ch8/test_gen_cross_class_array_dynamic_33_3_first_alias_source_resize`, `gen/ch8/test_gen_cross_class_array_dynamic_8_1_first_alias_copy_resize`, `gen/ch8/test_gen_cross_class_array_dynamic_8_3_last_shallow_copy_resize`, `gen/ch8/test_gen_cross_class_array_fixed_1_1_last_shallow_source_element`, `gen/ch8/test_gen_cross_class_array_fixed_1_3_first_alias_source_element`, `gen/ch8/test_gen_cross_class_array_fixed_33_1_first_alias_source_element`, `gen/ch8/test_gen_cross_class_array_fixed_33_3_last_shallow_copy_element`, `gen/ch8/test_gen_cross_class_array_fixed_8_1_first_alias_copy_element`, `gen/ch8/test_gen_cross_class_array_fixed_8_1_first_shallow_source_element`, `gen/ch8/test_gen_cross_class_array_queue_1_1_first_alias_source_resize`, `gen/ch8/test_gen_cross_class_array_queue_1_3_first_shallow_copy_element`, `gen/ch8/test_gen_cross_class_array_queue_33_1_first_alias_source_element`, `gen/ch8/test_gen_cross_class_array_queue_33_1_last_shallow_source_resize`, `gen/ch8/test_gen_cross_class_array_queue_8_1_first_shallow_source_element`, `gen/ch8/test_gen_cross_class_array_queue_8_3_last_alias_source_element`

No longer match (28):

- `ch10/test_continuous_assignment_of_class_handle`: differ — output differs
- `ch23/test_non_ansi_port_declaration_kinds`: differ — output differs
- `ch23/test_port_limit_and_port_type_kinds`: differ — output differs
- `ch23/test_syntax_port_declaration_forms`: differ — output differs
- `ch4/test_switch_unknown_control_same_value_resolution`: differ — output differs
- `ch6/test_cast_corner`: differ — output differs
- `ch8/test_class_copy_corner`: differ — output differs
- `ch8/test_class_inheritance_corner`: differ — output differs
- `gen/ch23/test_gen_cross_import_129_bit_known_explicit_none_qualified`: differ — output differs
- `gen/ch23/test_gen_cross_import_129_bit_z_wild_none_named`: differ — output differs
- `gen/ch23/test_gen_cross_import_129_logic_z_wild_none_short`: differ — output differs
- `gen/ch23/test_gen_cross_import_1_bit_z_explicit_none_qualified`: differ — output differs
- `gen/ch23/test_gen_cross_import_32_bit_z_explicit_none_named`: differ — output differs
- `gen/ch23/test_gen_cross_import_32_logic_z_explicit_none_star`: differ — output differs
- `gen/ch23/test_gen_cross_import_33_bit_known_explicit_none_short`: differ — output differs
- `gen/ch23/test_gen_cross_import_33_bit_x_explicit_none_named`: differ — output differs
- `gen/ch23/test_gen_cross_import_33_logic_x_wild_none_qualified`: differ — output differs
- `gen/ch23/test_gen_cross_import_33_logic_z_wild_none_qualified`: differ — output differs
- `gen/ch23/test_gen_cross_import_64_bit_known_explicit_none_star`: differ — output differs
- `gen/ch23/test_gen_cross_import_64_bit_x_explicit_none_qualified`: differ — output differs
- `gen/ch23/test_gen_cross_import_64_logic_x_explicit_none_short`: differ — output differs
- `gen/ch23/test_gen_cross_import_65_bit_known_wild_none_named`: differ — output differs
- `gen/ch23/test_gen_cross_import_65_bit_x_wild_none_qualified`: differ — output differs
- `gen/ch23/test_gen_cross_import_65_logic_known_explicit_none_named`: differ — output differs
- `gen/ch23/test_gen_cross_import_65_logic_x_explicit_none_star`: differ — output differs
- `gen/ch23/test_gen_cross_import_65_logic_z_explicit_none_short`: differ — output differs
- `gen/ch4/test_gen_cross_sense_assign_fnglobal_read_task`: differ — output differs
- `gen/ch4/test_gen_cross_sense_netdecl_fnglobal_read_nba`: differ — output differs

### Xezim

Newly match (91): `ch16/test_sequence_instance_vs_triggered`, `ch16/test_sequence_match_item_queue_method`, `ch16/test_sequence_method_empty_matches`, `ch16/test_triggered_local_variable_threads`, `ch16/test_triggered_matched_multiclock`, `ch18/test_random_stability_seeding`, `ch18/test_thread_stability_fork`, `ch19/test_cg_auto_bins_illegal_ignore`, `ch19/test_cg_zero_denominator_items`, `ch26/test_package_declaration_forms`, `ch6/test_bitstream_cast_destination_layout`, `ch6/test_bitstream_cast_source_domain`, `ch6/test_bitstream_cast_source_orders`, `ch6/test_logic_reg_same_type`, `ch6/test_type_operator_matching_types`, `ch6/test_variable_categories_and_modifiers`, `ch7/test_assoc_wildcard_packed_key_order`, `ch8/test_class_property_initializers_of_containers_and_structures`, `ch8/test_local_method_receiver_beats_derived_same_name_array`, `gen/ch6/test_gen_bitstream_frame_w129_frame_dynamic_n1_known`, `gen/ch6/test_gen_bitstream_frame_w129_frame_dynamic_n1_xz`, `gen/ch6/test_gen_bitstream_frame_w129_frame_dynamic_n2_known`, `gen/ch6/test_gen_bitstream_frame_w129_frame_dynamic_n2_xz`, `gen/ch6/test_gen_bitstream_frame_w129_frame_dynamic_n4_known`, `gen/ch6/test_gen_bitstream_frame_w129_frame_dynamic_n4_xz`, `gen/ch6/test_gen_bitstream_frame_w129_frame_queue_n1_known`, `gen/ch6/test_gen_bitstream_frame_w129_frame_queue_n1_xz`, `gen/ch6/test_gen_bitstream_frame_w129_frame_queue_n2_known`, `gen/ch6/test_gen_bitstream_frame_w129_frame_queue_n2_xz`, `gen/ch6/test_gen_bitstream_frame_w129_frame_queue_n4_known`, `gen/ch6/test_gen_bitstream_frame_w129_frame_queue_n4_xz`, `gen/ch6/test_gen_bitstream_frame_w129_greedy_n1_known`, `gen/ch6/test_gen_bitstream_frame_w129_greedy_n1_xz`, `gen/ch6/test_gen_bitstream_frame_w129_greedy_n2_known`, `gen/ch6/test_gen_bitstream_frame_w129_greedy_n2_xz`, `gen/ch6/test_gen_bitstream_frame_w129_greedy_n4_known`, `gen/ch6/test_gen_bitstream_frame_w129_greedy_n4_xz`, `gen/ch6/test_gen_bitstream_frame_w31_frame_dynamic_n1_known`, `gen/ch6/test_gen_bitstream_frame_w31_frame_dynamic_n1_xz`, `gen/ch6/test_gen_bitstream_frame_w31_frame_dynamic_n2_known`, `gen/ch6/test_gen_bitstream_frame_w31_frame_dynamic_n2_xz`, `gen/ch6/test_gen_bitstream_frame_w31_frame_dynamic_n4_known`, `gen/ch6/test_gen_bitstream_frame_w31_frame_dynamic_n4_xz`, `gen/ch6/test_gen_bitstream_frame_w31_frame_queue_n1_known`, `gen/ch6/test_gen_bitstream_frame_w31_frame_queue_n1_xz`, `gen/ch6/test_gen_bitstream_frame_w31_frame_queue_n2_known`, `gen/ch6/test_gen_bitstream_frame_w31_frame_queue_n2_xz`, `gen/ch6/test_gen_bitstream_frame_w31_frame_queue_n4_known`, `gen/ch6/test_gen_bitstream_frame_w31_frame_queue_n4_xz`, `gen/ch6/test_gen_bitstream_frame_w31_greedy_n1_known`, `gen/ch6/test_gen_bitstream_frame_w31_greedy_n1_xz`, `gen/ch6/test_gen_bitstream_frame_w31_greedy_n2_known`, `gen/ch6/test_gen_bitstream_frame_w31_greedy_n2_xz`, `gen/ch6/test_gen_bitstream_frame_w31_greedy_n4_known`, `gen/ch6/test_gen_bitstream_frame_w31_greedy_n4_xz`, `gen/ch6/test_gen_bitstream_frame_w33_frame_dynamic_n1_known`, `gen/ch6/test_gen_bitstream_frame_w33_frame_dynamic_n1_xz`, `gen/ch6/test_gen_bitstream_frame_w33_frame_dynamic_n2_known`, `gen/ch6/test_gen_bitstream_frame_w33_frame_dynamic_n2_xz`, `gen/ch6/test_gen_bitstream_frame_w33_frame_dynamic_n4_known`, `gen/ch6/test_gen_bitstream_frame_w33_frame_dynamic_n4_xz`, `gen/ch6/test_gen_bitstream_frame_w33_frame_queue_n1_known`, `gen/ch6/test_gen_bitstream_frame_w33_frame_queue_n1_xz`, `gen/ch6/test_gen_bitstream_frame_w33_frame_queue_n2_known`, `gen/ch6/test_gen_bitstream_frame_w33_frame_queue_n2_xz`, `gen/ch6/test_gen_bitstream_frame_w33_frame_queue_n4_known`, `gen/ch6/test_gen_bitstream_frame_w33_frame_queue_n4_xz`, `gen/ch6/test_gen_bitstream_frame_w33_greedy_n1_known`, `gen/ch6/test_gen_bitstream_frame_w33_greedy_n1_xz`, `gen/ch6/test_gen_bitstream_frame_w33_greedy_n2_known`, `gen/ch6/test_gen_bitstream_frame_w33_greedy_n2_xz`, `gen/ch6/test_gen_bitstream_frame_w33_greedy_n4_known`, `gen/ch6/test_gen_bitstream_frame_w33_greedy_n4_xz`, `gen/ch6/test_gen_bitstream_frame_w65_frame_dynamic_n1_known`, `gen/ch6/test_gen_bitstream_frame_w65_frame_dynamic_n1_xz`, `gen/ch6/test_gen_bitstream_frame_w65_frame_dynamic_n2_known`, `gen/ch6/test_gen_bitstream_frame_w65_frame_dynamic_n2_xz`, `gen/ch6/test_gen_bitstream_frame_w65_frame_dynamic_n4_known`, `gen/ch6/test_gen_bitstream_frame_w65_frame_dynamic_n4_xz`, `gen/ch6/test_gen_bitstream_frame_w65_frame_queue_n1_known`, `gen/ch6/test_gen_bitstream_frame_w65_frame_queue_n1_xz`, `gen/ch6/test_gen_bitstream_frame_w65_frame_queue_n2_known`, `gen/ch6/test_gen_bitstream_frame_w65_frame_queue_n2_xz`, `gen/ch6/test_gen_bitstream_frame_w65_frame_queue_n4_known`, `gen/ch6/test_gen_bitstream_frame_w65_frame_queue_n4_xz`, `gen/ch6/test_gen_bitstream_frame_w65_greedy_n1_known`, `gen/ch6/test_gen_bitstream_frame_w65_greedy_n1_xz`, `gen/ch6/test_gen_bitstream_frame_w65_greedy_n2_known`, `gen/ch6/test_gen_bitstream_frame_w65_greedy_n2_xz`, `gen/ch6/test_gen_bitstream_frame_w65_greedy_n4_known`, `gen/ch6/test_gen_bitstream_frame_w65_greedy_n4_xz`

No longer match (5):

- `ch19/test_illegal_cg_cross_name_in_method`: differ — the design was accepted, but it is illegal
- `ch19/test_illegal_cg_point_name_in_method`: differ — the design was accepted, but it is illegal
- `ch30/test_illegal_pathpulse_input_bit_select`: differ — the design was accepted, but it is illegal
- `ch30/test_illegal_pathpulse_output_part_select`: differ — the design was accepted, but it is illegal
- `gen/ch23/test_gen_cross_hierproc_trigger_root_waiting_task`: differ — output differs: line 2 is '8 end x=0', expected '2 woke x=0'

## By chapter

Cells show matching tests / recorded results, including known and unsupported in the denominator: [8/10 example](https://github.com/kurochan001/kirimasim-tests/blob/6b2105298d294ccf01641e5559e5010bf74393ce/docs/faq.en.md#q12-what-percentage-does-by-chapter-show). This is [not requirement coverage](https://github.com/kurochan001/kirimasim-tests/blob/6b2105298d294ccf01641e5559e5010bf74393ce/docs/faq.en.md#q15-is-the-nightly-match-rate-requirement-coverage).

![Matching tests by chapter](charts/chapters.svg?v=20261228T023742)

## Each simulator over time

![Icarus Verilog: results by status](charts/status-icarus.svg?v=20261228T023742)

![Verilator: results by status](charts/status-verilator.svg?v=20261228T023742)

![kirimasim: results by status](charts/status-kirimasim.svg?v=20261228T023742)

![Lyra: results by status](charts/status-lyra.svg?v=20261228T023742)

![Ghost: results by status](charts/status-ghost.svg?v=20261228T023742)

![Xezim: results by status](charts/status-xezim.svg?v=20261228T023742)

## Recent runs

Matching tests of each simulator, with the change since its previous run. The version is shown when it changed.

| Run (UTC) | Suite | Tests | Icarus Verilog | Verilator | kirimasim | Lyra | Ghost | Xezim |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [2026-12-28 02:37](https://github.com/kurochan001/kirimasim-tests/actions/runs/52184622333) | [`6b21052`](https://github.com/kurochan001/kirimasim-tests/commit/6b2105298d294ccf01641e5559e5010bf74393ce) | 23221 | 12902 (+9 −0) `14.0 devel 3fe0ded` | 11901 (+1 −0) `5.055 devel 9089007` | 22785 (+153 −1) `632a8c0b9` | 19750 (+5 −0) `5342dca17` | 22918 (+37 −28) `private build a0c3da890e5a` | 18022 (+92 −5) `b05fda126` |
| [2026-12-27 04:54](https://github.com/kurochan001/kirimasim-tests/actions/runs/52020793986) | [`2f12e8b`](https://github.com/kurochan001/kirimasim-tests/commit/2f12e8bd15416783ac25ae18c9f8b7b130e83359) | 23221 | 12893 (+55 −0) `14.0 devel 54277f8` | 11900 `5.055 devel 11755de` | 22633 (+22 −0) `53a5c5595` | 19745 (+56 −170) `fffc3532c` | — | 17936 (+114 −6) `ab813bc5b` |
| [2026-12-26 00:50](https://github.com/kurochan001/kirimasim-tests/actions/runs/51864256984) | [`31fe0bc`](https://github.com/kurochan001/kirimasim-tests/commit/31fe0bc3b18c41d0e19584e9c422883a2a113008) | 23221 | 12838 (+4 −0) `14.0 devel 4bf876f` | 11900 (+25 −0) `5.055 devel fd909f1` | 22611 (+1100 −0) `da17b6457` | — | 22910 (+30 −0) `private build ef5233598b58` | 17828 (+95 −12) `56caba9b0` |
| [2026-12-25 02:46](https://github.com/kurochan001/kirimasim-tests/actions/runs/51687361394) | [`92f5cbe`](https://github.com/kurochan001/kirimasim-tests/commit/92f5cbe67d182beb2082ef6a731f13f583663f43) | 23178 | 12834 | 11875 `5.055 devel bc9a266` | — | 19859 `96aa6f7a3` | 22880 (+0 −22) `private build 46e5df0d8dd0` | 17745 (+95 −10) `98180a790` |
| [2026-12-24 04:16](https://github.com/kurochan001/kirimasim-tests/actions/runs/51466474227) | [`92f5cbe`](https://github.com/kurochan001/kirimasim-tests/commit/92f5cbe67d182beb2082ef6a731f13f583663f43) | 23178 | 12834 | 11875 `5.055 devel 1465346` | 21511 `ed5e3c2f1` | 19859 (+54 −2) `b88a068f1` | 22902 (+27 −1) `private build 3ff08067e271` | 17660 (+115 −0) `b83c3c190` |
| [2026-12-23 03:29](https://github.com/kurochan001/kirimasim-tests/actions/runs/51202196112) | [`bf2a0a8`](https://github.com/kurochan001/kirimasim-tests/commit/bf2a0a8b29bc5716eb5cb1daa8665bf04ccf9d94) | 23174 | 12834 (+0 −1) | 11875 (+2 −0) `5.055 devel f838e6b` | 21511 (+166 −0) `053feadaa` | 19807 (+43 −0) `bf6ca2bb3` | 22876 (+7 −0) `private build dca5c0d955d0` | 17545 (+111 −3) `a3a3ff9e1` |
| [2026-12-22 05:13](https://github.com/kurochan001/kirimasim-tests/actions/runs/50946256561) | [`299a234`](https://github.com/kurochan001/kirimasim-tests/commit/299a23484ff38e824114ddc8169848fdd3af4910) | 23165 | 12835 (+8 −0) | 11873 (+23 −1) `5.055 devel d0b4a4a` | 21345 (+363 −0) `efc4dcdb1` | — | 22869 (+16 −0) `private build c46dd9d55ed2` | 17437 (+167 −2) `b82321cd0` |
| [2026-12-21 03:33](https://github.com/kurochan001/kirimasim-tests/actions/runs/50689184938) | [`ebb2dbe`](https://github.com/kurochan001/kirimasim-tests/commit/ebb2dbee850f549b911123d7347de44bf72eff00) | 23135 | 12827 (+9 −0) `14.0 devel eb2f75a` | 11851 `5.055 devel 5e643a0` | 20982 (+343 −72) `1e2a3d396` | 19764 (+1 −0) `f325bb716` | 22853 (+6 −2) `private build f2f5062cfedb` | 17272 (+1 −0) `5b13f0493` |
| [2026-12-20 05:09](https://github.com/kurochan001/kirimasim-tests/actions/runs/50546960610) | [`dd3aacc`](https://github.com/kurochan001/kirimasim-tests/commit/dd3aacc4422e804890fc857e36fb9fa0ae990441) | 23135 | 12818 `14.0 devel d5d9b7f` | 11851 `5.055 devel 82c52b7` | 20711 (+1013 −0) `bbabd4ab5` | 19763 (+52 −2) `e6606db17` | 22849 (+0 −4) `private build cbd7871392c4` | 17271 (+1 −0) `50678682c` |
| [2026-12-19 00:19](https://github.com/kurochan001/kirimasim-tests/actions/runs/50405477718) | [`c4e6f66`](https://github.com/kurochan001/kirimasim-tests/commit/c4e6f66d788b3581bd983c11c731b50e777d5115) | 23135 | 12818 (+0 −1) `14.0 devel eace79c` | 11851 (+26 −0) `5.055 devel 3dd6e3d` | 19698 (+525 −0) `039052772` | — | 22853 (+1 −3) `private build 2a2a0f411ffd` | 17270 (+60 −5) `0ea8aed6e` |
| [2026-12-18 04:30](https://github.com/kurochan001/kirimasim-tests/actions/runs/50177507455) | [`7330ad3`](https://github.com/kurochan001/kirimasim-tests/commit/7330ad3f353d5c266af02c16185d0e93f4a05fbe) | 23135 | 12819 (+6 −0) `14.0 devel 9ec699c` | 11825 (+1 −0) `5.055 devel e818d24` | 19174 `795504b5c` | 19713 (+1 −0) `269630710` | 22855 `private build 455f709efb59` | 17215 (+42 −0) `66e498c5a` |
| [2026-12-17 04:16](https://github.com/kurochan001/kirimasim-tests/actions/runs/49946259230) | [`08796c2`](https://github.com/kurochan001/kirimasim-tests/commit/08796c261b58eb07da795888e2aaa89492ab435b) | 23135 | 12813 (+82 −0) `14.0 devel bf28ba1` | 11824 (+4 −0) `5.055 devel 53dea66` | 19174 `00e538d1f` | 19712 `08247b1e8` | 22855 (+11 −0) `private build 42fc46c84e5e` | 17173 (+2 −72) `ee0dc470f` |
| [2026-12-16 11:11](https://github.com/kurochan001/kirimasim-tests/actions/runs/49758407983) | [`08796c2`](https://github.com/kurochan001/kirimasim-tests/commit/08796c261b58eb07da795888e2aaa89492ab435b) | 23135 | 12731 (+77 −4) `14.0 devel 4be3376` | 11820 (+8 −0) `5.055 devel 4d361d7` | 19174 (+33 −0) `dd31846ae` | — | — | 17243 (+310 −7) `5138a6c3f` |
| [2026-12-15 22:25](https://github.com/kurochan001/kirimasim-tests/actions/runs/49649750964) | [`a4bfa4a`](https://github.com/kurochan001/kirimasim-tests/commit/a4bfa4a9164fab3065cd6d406b4725b58adab9d2) | 23135 | 12658 | 11812 | 19141 (+53 −0) `32537a7f8` | 19712 (+17 −0) | 22844 (+1 −0) `private build facfb7a0f1e8` | 16940 (+1 −1) |
| [2026-12-15 21:48](https://github.com/kurochan001/kirimasim-tests/actions/runs/49646559313) | [`d7de4e4`](https://github.com/kurochan001/kirimasim-tests/commit/d7de4e44b8d3f11e33a2e8866ef47adac6e7c51e) | 23135 | 12658 (+83 −0) `14.0 devel 5cbbda7` | 11812 (+6 −0) `5.055 devel d5b8baa` | 19088 (+47 −0) `44f5b255a` | 19695 (+1 −0) | 22844 (+6 −2) `private build 269ec4c56cc0` | 16941 (+6 −1) |
| [2026-12-15 18:56](https://github.com/kurochan001/kirimasim-tests/actions/runs/49579811230) | [`1c8777e`](https://github.com/kurochan001/kirimasim-tests/commit/1c8777e35e68403d451d1b9c12545e5bee10cbad) | 23133 | 12575 `14.0 devel dd2c995` | 11806 `5.055 devel b692d26` | 19041 (+29 −0) `0bc884221` | 19694 | 22847 (+2 −8) `private build 78f9b593fb59` | 16937 |
| [2026-12-15 17:59](https://github.com/kurochan001/kirimasim-tests/actions/runs/49566313446) | [`edd2ecc`](https://github.com/kurochan001/kirimasim-tests/commit/edd2ecc5cd16d0f5950498ef074b4684ea331622) | 23130 | 12575 (+21 −7) `14.0 devel 57dd3ce` | 11806 (+0 −1) `5.055 devel 1147d5a` | 19012 (+95 −2) `1980a56b8` | 19694 (+22 −0) `fb43c14f1` | 22853 (+2 −0) `private build 06a1ce5a08d0` | 16937 (+158 −55) `8621a14fa` |
| [2026-12-14 12:32](https://github.com/kurochan001/kirimasim-tests/actions/runs/49246022098) | [`edd2ecc`](https://github.com/kurochan001/kirimasim-tests/commit/edd2ecc5cd16d0f5950498ef074b4684ea331622) | 23130 | 12561 `14.0 devel 6cfd0f6` | 11807 `5.055 devel 27b0a2d` | 18919 `5ddda7333` | 19672 (+2 −17) `63fb744d3` | 22851 (+0 −1) `private build 9ab607056fe2` | 16834 `207f8d1f2` |
| [2026-12-13 09:53](https://github.com/kurochan001/kirimasim-tests/actions/runs/49084652752) | [`edd2ecc`](https://github.com/kurochan001/kirimasim-tests/commit/edd2ecc5cd16d0f5950498ef074b4684ea331622) | 23130 | 12561 (+67 −0) `14.0 devel da458dc` | 11807 (+8 −4) `5.055 devel 0207a71` | 18919 (+13 −0) `121dfc3f8` | 19687 | 22852 (+0 −1) `private build bc1fdad78f04` | 16834 (+0 −1) |
| [2026-12-12 15:31](https://github.com/kurochan001/kirimasim-tests/actions/runs/48961672846) | [`d7299b0`](https://github.com/kurochan001/kirimasim-tests/commit/d7299b087cd634ea68c62b5ae4c32361c9a92b3c) | 23130 | 12494 (+2 −3) `14.0 devel 61b856f` | 11803 (+8 −0) `5.055 devel e8d4dfa` | 18906 (+1 −0) `29098508a` | 19687 (+28 −0) `010d52125` | 22853 `private build 08a61c6a5f96` | 16835 `22a8ad2f6` |
| [2026-12-11 12:43](https://github.com/kurochan001/kirimasim-tests/actions/runs/48757303393) | [`875355f`](https://github.com/kurochan001/kirimasim-tests/commit/875355f57f2628651ff519d5206acc60fce98ff9) | 23130 | 12495 (+50 −0) `14.0 devel a784aa3` | 11795 (+2 −14) `5.055 devel d1a2eb2` | 18905 `da750929b` | 19659 (+103 −0) `e24a87f62` | 22853 (+22 −0) `private build f369fbcfe717` | — |
| [2026-12-10 10:51](https://github.com/kurochan001/kirimasim-tests/actions/runs/48503787624) | [`c1bfecc`](https://github.com/kurochan001/kirimasim-tests/commit/c1bfecce95a5f86a33f96e29dafc633d0670cded) | 23130 | 12445 (+93 −1) `14.0 devel 7a93fe4` | 11807 `5.055 devel a4fe542` | 18905 | 19556 (+46 −0) `2c25f65a3` | 22831 `private build 03491499452e` | — |
| [2026-12-09 06:27](https://github.com/kurochan001/kirimasim-tests/actions/runs/48226255735) | [`c1bfecc`](https://github.com/kurochan001/kirimasim-tests/commit/c1bfecce95a5f86a33f96e29dafc633d0670cded) | 23130 | 12353 `14.0 devel 560a289` | 11807 `5.055 devel fe8c5b0` | 18905 `2fc029a53` | 19510 (+36 −0) `9e5402cb5` | 22831 `private build deb8a9ba200d` | — |
| [2026-12-08 09:12](https://github.com/kurochan001/kirimasim-tests/actions/runs/48002501368) | [`c1bfecc`](https://github.com/kurochan001/kirimasim-tests/commit/c1bfecce95a5f86a33f96e29dafc633d0670cded) | 23130 | 12353 (+1 −0) `14.0 devel ec8436c` | 11807 (+14 −9) `5.055 devel 822dc1e` | 18905 `6351c8286` | 19474 (+14 −0) `9f236c66d` | 22831 (+2 −0) `private build 80706ea2fc31` | — |
| [2026-12-07 04:11](https://github.com/kurochan001/kirimasim-tests/actions/runs/47728073130) | [`6cbd8f1`](https://github.com/kurochan001/kirimasim-tests/commit/6cbd8f1df3f42b8a46321c580d03dabb4e863dfc) | 23130 | 12352 (+0 −1) `14.0 devel 226425a` | 11802 (+32 −0) `5.055 devel 9cc4d2c` | 18905 (+68 −0) `8c789ccfa` | 19460 `8970056a0` | 22829 (+2 −2) `private build 0ee2f820175a` | — |
| [2026-12-06 04:56](https://github.com/kurochan001/kirimasim-tests/actions/runs/47590894789) | [`ee849e9`](https://github.com/kurochan001/kirimasim-tests/commit/ee849e95a46b92067f69ceb4cb50ba236d6d44ae) | 23130 | 12353 `14.0 devel 8e9401f` | 11770 (+32 −0) `5.055 devel af99c32` | 18837 (+76 −0) `1a5838e35` | 19460 (+28 −0) | 22829 (+33 −0) `private build 663f4ea98f50` | — |
| [2026-12-05 17:25](https://github.com/kurochan001/kirimasim-tests/actions/runs/47537912140) | [`9bf0dd3`](https://github.com/kurochan001/kirimasim-tests/commit/9bf0dd3890bed07223324a7b60b4100eae507bd8) | 23099 | 12353 (+6 −0) `14.0 devel 73a3a2a` | 11738 (+38 −0) `5.055 devel 7d38c2c` | 18761 (+246 −0) `214df8c53` | 19432 (+51 −0) `165052c14` | 22796 (+45 −2) `private build 4761beb63148` | — |
| [2026-12-05 05:08](https://github.com/kurochan001/kirimasim-tests/actions/runs/47464320001) | [`473402c`](https://github.com/kurochan001/kirimasim-tests/commit/473402c9d4a9791a2888f7ec05a9d0031b5f686f) | 23062 | 12355 `14.0 devel 9044170` | 11706 (+2 −0) `5.055 devel ed8c248` | 18524 (+67 −0) `81e6e9f21` | 19390 (+1 −0) `a23206c63` | 22763 `private build d27fe685b1bf` | — |
| [2026-12-05 02:33](https://github.com/kurochan001/kirimasim-tests/actions/runs/47454250154) | [`473402c`](https://github.com/kurochan001/kirimasim-tests/commit/473402c9d4a9791a2888f7ec05a9d0031b5f686f) | 23062 | 12355 (+25 −5) `14.0 devel b2ec1b4` | 11704 (+12 −9) `5.055 devel d246a9d` | 18457 (+297 −0) `e7ed320fb` | 19389 (+3 −0) `e3ccc7d10` | 22763 (+24 −0) `private build 932d5087f19e` | — |
| [2026-12-04 12:19](https://github.com/kurochan001/kirimasim-tests/actions/runs/47193526969) | [`79f38ec`](https://github.com/kurochan001/kirimasim-tests/commit/79f38ec404fd88fb0f048198195048d84b785aac) | 23066 | 12337 `14.0 devel df626f7` | 11701 (+5 −0) `5.055 devel 53f7e42` | 18162 (+136 −0) `d9d771544` | 19389 (+16 −8) `283cf5bea` | 22739 (+4 −3) `private build a94e01922a76` | — |

## Files

- `history.json`: one entry per run, with the counts of each simulator by status and by chapter, and the tests whose result changed.
- `latest/<simulator>.json`: the result of every test in the latest run of each simulator, which the next run is compared with.
- `latest/previous/<simulator>.json`: the run before the latest one, which a rerun of the latest run is compared with.
- `charts/*.svg`: the charts above.
