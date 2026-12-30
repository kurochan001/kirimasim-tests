# Nightly results of kirimasim-tests

[English](README.md) / [日本語](README.ja.md)

The [nightly workflow](https://github.com/kurochan001/kirimasim-tests/actions/workflows/nightly.yml) of [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) writes this branch. Each night it runs the simulation tests on `main` with each simulator, adds the results to `history.json` and draws the charts below. The suite total includes formal-only tests. Each simulator row counts simulation tests. Local runs can also be imported and are marked `local`. A test matches when its output and specified checks agree with the expected result, or an illegal design is rejected with the required diagnostic; see the suite's README for what each status means.

Latest run: 2026-12-30 03:33 UTC, suite commit [`677d252`](https://github.com/kurochan001/kirimasim-tests/commit/677d252b7543fcae87f3fc3c1c66d8e4e5317e22), 23223 tests, [workflow run](https://github.com/kurochan001/kirimasim-tests/actions/runs/52649079950).

## Latest results per simulator

Each row and chapter-table column uses that simulator's most recent recorded run. Dates, suite commits and test counts can differ; older results retain their own dates and are not treated as part of the latest run.

A green workflow does not mean every test passed: [why Differ can remain](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/docs/faq.en.md#q11-why-can-nightly-be-green-with-differ-results). Read [status meanings and per-test evidence](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/docs/faq.en.md#q9-what-do-match-differ-known-difference-and-unsupported-mean) before comparing totals.

| Simulator | Version | Run (UTC) | Suite | Source | Match | Differ | Known differences | Unsupported |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| Icarus Verilog | Icarus Verilog version 14.0 (devel) (s20260301-1878-g3d9bdcc7) | 2026-12-30 03:33 | [`677d252`](https://github.com/kurochan001/kirimasim-tests/commit/677d252b7543fcae87f3fc3c1c66d8e4e5317e22) | nightly | 13103 (57.1%) | 14 | 9834 | 0 |
| Verilator | Verilator 5.055 devel rev v5.054-720-gcc0cb5ce | 2026-12-30 03:33 | [`677d252`](https://github.com/kurochan001/kirimasim-tests/commit/677d252b7543fcae87f3fc3c1c66d8e4e5317e22) | nightly | 11898 (51.8%) | 30 | 11023 | 0 |
| kirimasim | kirimasim 0.7.5 (commit b6266ce0efea), built with GNU 13.3.0 | 2026-12-30 03:33 | [`677d252`](https://github.com/kurochan001/kirimasim-tests/commit/677d252b7543fcae87f3fc3c1c66d8e4e5317e22) | nightly | 22849 (99.6%) | 34 | 1 | 67 |
| Lyra | Lyra (commit 388adebdc273) | 2026-12-30 03:33 | [`677d252`](https://github.com/kurochan001/kirimasim-tests/commit/677d252b7543fcae87f3fc3c1c66d8e4e5317e22) | nightly | 20160 (87.8%) | 1100 | 0 | 1691 |
| Ghost | private build 43426de1fb0f | 2026-12-30 03:33 | [`677d252`](https://github.com/kurochan001/kirimasim-tests/commit/677d252b7543fcae87f3fc3c1c66d8e4e5317e22) | nightly | 22910 (99.8%) | 38 | 2 | 1 |
| Xezim | xezim version 0.11.8 (commit 2e105fd85fd1) | 2026-12-30 03:33 | [`677d252`](https://github.com/kurochan001/kirimasim-tests/commit/677d252b7543fcae87f3fc3c1c66d8e4e5317e22) | nightly | 18212 (79.4%) | 4708 | 0 | 31 |

Ghost: 2 verified alternative standard readings (in Known), 1 not-applicable simulator-specific tests (in Unsupported). The historical totals and denominator retain these records; the README progress chart separates them.

### Normative test match rate (separate from historical totals)

The denominator includes applicable core tests and the independent scalar/array VPI probes; unsupported normative tests remain applicable. Only explicitly designated interpretation probes and tool-specific N/A are excluded. Missing evidence withholds the rate. Historical Match above is unchanged. D/O are observations, not normative passes. See the [interpretation ledger](https://github.com/kurochan001/kirimasim-tests/blob/main/coverage/interpretation-splits.json).

| Simulator | Normative match | Normative differ / known / unsupported / missing | D / O / error / unsupported / missing | N/A |
| --- | ---: | --- | --- | ---: |
| Icarus Verilog | 13103/22951 (57.1%) | 14 / 9832 / 2 / 0 | 0 / 0 / 0 / 2 / 0 | 0 |
| Verilator | 11898/22950 (51.8%) | 32 / 11020 / 0 / 0 | 0 / 0 / 2 / 0 / 0 | 1 |
| kirimasim | 22851/22950 (99.6%) | 32 / 0 / 67 / 0 | 0 / 2 / 0 / 0 / 0 | 1 |
| Lyra | 20160/22950 (87.8%) | 1099 / 0 / 1691 / 0 | 0 / 0 / 0 / 2 / 0 | 1 |
| Ghost | 22911/22950 (99.8%) | 39 / 0 / 0 / 0 | 0 / 1 / 1 / 0 / 0 | 1 |
| Xezim | 18212/22950 (79.4%) | 4708 / 0 / 30 / 0 | 0 / 0 / 2 / 0 / 0 | 1 |

D = diagram-oriented observation; O = actual-owner-oriented observation. Per-probe verdicts and fingerprints are in history.json and latest/*.json.

Ghost is an unidentified simulator taking part before its public debut. For now, only its test results step out from behind the curtain. Its name, source and build logs remain private; build IDs are executable hashes.

![Tests that match their expected results](charts/overview.svg?v=20261230T033318)

![Share of the tests that match](charts/rate.svg?v=20261230T033318)

## Changes in the latest run

Tests that match now but did not in the previous run of the same simulator, and tests that matched then but do not now. Tests added to the suite are counted in the table above.

### Icarus Verilog

Newly match (15): `ch12/test_priority_if`, `ch12/test_priority_if_listed_order_first_true`, `ch12/test_syntax_conditional_statement_forms`, `ch12/test_unique_and_priority_report_when_no_branch_matches`, `ch12/test_unique_and_unique0_condition_contract`, `ch12/test_unique_and_unique0_overlap_reports_first_branch`, `ch12/test_unique_if`, `ch12/test_unique_if_evaluates_every_condition`, `ch12/test_unique_if_rechecks_overlapping_predicates_after_false_guard`, `ch12/test_unique_if_report_flush_on_comb_latch_retrigger`, `ch12/test_unique_if_report_flush_on_event_or_wait_resume`, `ch12/test_unique_priority`, `ch12/test_unique_priority_2`, `ch12/test_unique_priority_edge_cases`, `ch8/test_illegal_protected_member_outside`

No longer match (3):

- `ch12/test_illegal_priority_if_second_else_unique_if`: known difference — the design was accepted, but it is illegal
- `ch12/test_illegal_unique0_if_else_priority_if`: known difference — the design was accepted, but it is illegal
- `ch12/test_illegal_unique_if_else_unique0_if`: known difference — the design was accepted, but it is illegal

### kirimasim

Newly match (30): `ch20/test_assertcontrol_callbacks_system`, `ch20/test_control_diagnostic_argument_defaults_to_one`, `ch20/test_stop_suspends_each_call_and_resumes_same_tick`, `ch20/test_system_call_null_command`, `ch20/test_system_call_status`, `ch22/test_angle_include_search_uses_only_standard_files`, `ch22/test_selected_default_keyword_set_controls_bit`, `ch37/test_vpi_class_internal_scopes`, `ch37/test_vpi_control_statement_child_relations`, `ch37/test_vpi_delay_source_and_effective`, `ch37/test_vpi_frame_and_thread_handle_release`, `ch37/test_vpi_frame_automatics_thread`, `ch37/test_vpi_handle_creating_routines`, `ch37/test_vpi_indexed_ports_and_input_delays`, `ch37/test_vpi_interconnect_net_type_size`, `ch37/test_vpi_interconnect_net_typespec`, `ch37/test_vpi_interface_modport_links`, `ch37/test_vpi_intermod_path_delays`, `ch37/test_vpi_local_connectivity_ports`, `ch37/test_vpi_scope_lifetimes`, `ch37/test_vpi_variable_driver_load_arrays`, `ch38/test_38_extra_intermod_delays`, `ch38/test_vpi_class_reclaim_lifetimes`, `ch38/test_vpi_gate_delays`, `ch38/test_vpi_protected_statement_callbacks`, `ch38/test_vpi_put_delays_layout_flags`, `ch38/test_vpi_put_delays_primitive_counts`, `ch40/test_vpi_covered_count_assertion_successes`, `ch40/test_vpi_covered_count_fsm_state_sum`, `ch7/test_array_ordering_methods_and_index_queries`

### Lyra

Newly match (275): `ch10/test_alias_bidirectional_shared_drivers`, `ch10/test_alias_chain_with_typed_net_assignment_pattern`, `ch10/test_continuous_strength_on_individual_net_bits`, `ch10/test_scalar_drive_strength_from_supply_sources`, `ch10/test_syntax_continuous_assign_forms`, `ch11/test_A_extra_specparam_range`, `ch11/test_equality_class_interface_chandle_handles`, `ch11/test_operand_categories_every_kind`, `ch14/test_clocking_net_outputs_strong_drivers_resolved`, `ch18/test_std_randomize_int_return_type`, `ch19/test_cg_bins_value_resolution`, `ch19/test_cg_coverpoint_type_resolution`, `ch19/test_cg_cross_set_array_literal_tuples`, `ch19/test_cg_cross_set_expression`, `ch19/test_cg_warn_negative_unsigned`, `ch19/test_cg_warn_nonrepresentable`, `ch19/test_cg_warned_bin_elements_removed`, `ch19/test_coverpoint_excludes_ranges_with_unknown_endpoints`, `ch20/test_signed_unsigned_keep_state_type`, `ch20/test_typename_predefined_width_distinct`, `ch21/test_display_strength_format`, `ch21/test_evcd_explicit_port_range_from_internal_net`, `ch21/test_format_upper_lower_name_strength_time`, `ch21/test_illegal_readmem_higher_range`, `ch21/test_sformat_only_second_argument_is_format`, `ch21/test_sscanf_suppressed_fields_do_not_consume_destinations`, `ch25/test_modport_expression_element_concatenation_pattern`, `ch28/test_ambiguous_strengths`, `ch28/test_bufif_gate_truth_table_all_inputs`, `ch28/test_charge_strength_forms`, `ch28/test_drive_strength_components_on_gates_and_assigns`, `ch28/test_drive_strength_forms`, `ch28/test_gate_instance_array`, `ch28/test_gate_strength_keywords_and_highz`, `ch28/test_net_types_pull_and_supply_strength_levels`, `ch28/test_not_and_three_state_gate_drive_strength`, `ch28/test_notif_gate_truth_table_all_inputs`, `ch28/test_pull_gate_instances_terminal_and_strength`, `ch28/test_pull_supply_net_strength`, `ch28/test_syntax_enable_gates`, `ch28/test_syntax_n_input_n_output_gates`, `ch28/test_syntax_pullup_pulldown_strengths`, `ch28/test_three_state_gate_unknown_output_delay`, `ch28/test_trireg_charge_strength`, `ch28/test_wired_logic_ambiguous_strength_combinations`, `ch28/test_wired_logic_strength`, `ch6/test_builtin_net_declaration_forms`, `ch6/test_builtin_net_undriven_values`, `ch6/test_continuous_assign_to_variable_converts_and_drops_strength`, `ch6/test_gate_drive_strength_beside_net_value`, `ch6/test_logic_reg_same_type`, `ch6/test_net_declaration_drive_strength`, `ch6/test_net_declaration_drive_strength_pairs`, `ch6/test_net_declaration_legal_strength_pairs`, `ch6/test_param_literal_initializers_follow_type`, `ch6/test_parameter_and_const_lifetime`, `ch6/test_port_variable_net_implied_continuous`, `ch6/test_real_ieee754_double_and_realtime`, `ch6/test_specparam_declaration_with_pulse_control`, `ch6/test_specparam_declared_and_inferred_range`, `ch6/test_specparam_edge_cases`, `ch6/test_specparam_select_in_specparam_constant`, `ch6/test_tri0_tri1_resolution_tables`, `ch6/test_trireg_default_value_strength`, `ch6/test_trireg_holds_charge`, `ch6/test_type_compatibility_five_levels`, `ch6/test_type_matching_rules_by_type_compare`, `ch6/test_type_operator_matching_types`, `ch6/test_type_operator_self_determined_and_uses`, `ch6/test_type_param_restricted_abstract_final_scoped`, `ch6/test_type_reference_declare_cast_compare`, `ch6/test_wire_tri_resolution_table`, `ch7/test_array_ordering_methods_and_index_queries`, `ch7/test_assoc_array_unknown_index`, `ch8/test_type_this_final_class_typedef`, `ch8/test_type_this_inherited_method_lexical_class`, `ch8/test_type_this_parameterized_specialization`, `ch8/test_weak_reference_static_id_associative_key`, `ch8/test_weak_reference_type_argument_resolves_after_class_forward_declaration`, `ch9/test_ch9_extra_specparam_delay`, `gen/ch11/test_gen_fourstate_boundary_merge_w129`, `gen/ch11/test_gen_fourstate_boundary_merge_w255`, `gen/ch11/test_gen_fourstate_boundary_merge_w256`, `gen/ch11/test_gen_fourstate_boundary_merge_w257`, `gen/ch21/test_gen_cross_strength_format_tri0_a_stronger_ab_display_normal`, `gen/ch21/test_gen_cross_strength_format_tri0_a_stronger_ba_display_inverse`, `gen/ch21/test_gen_cross_strength_format_tri0_b_stronger_ba_display_normal`, `gen/ch21/test_gen_cross_strength_format_tri0_b_stronger_ba_sformatf_inverse`, `gen/ch21/test_gen_cross_strength_format_tri0_equal_pull_ab_display_normal`, `gen/ch21/test_gen_cross_strength_format_tri0_equal_pull_ba_swrite_inverse`, `gen/ch21/test_gen_cross_strength_format_tri0_equal_strong_ab_swrite_inverse`, `gen/ch21/test_gen_cross_strength_format_tri0_equal_strong_ba_sformatf_normal`, `gen/ch21/test_gen_cross_strength_format_tri0_equal_weak_ab_sformatf_normal`, `gen/ch21/test_gen_cross_strength_format_tri0_equal_weak_ab_swrite_inverse`, `gen/ch21/test_gen_cross_strength_format_tri1_a_stronger_ab_sformatf_inverse`, `gen/ch21/test_gen_cross_strength_format_tri1_a_stronger_ba_swrite_normal`, `gen/ch21/test_gen_cross_strength_format_tri1_b_stronger_ab_swrite_normal`, `gen/ch21/test_gen_cross_strength_format_tri1_b_stronger_ba_swrite_inverse`, `gen/ch21/test_gen_cross_strength_format_tri1_equal_pull_ba_display_normal`, `gen/ch21/test_gen_cross_strength_format_tri1_equal_pull_ba_sformatf_inverse` and 175 more

No longer match (3):

- `ch20/test_finish_diagnostic_default`: differ — no message matches '(?im)^(?=[^\\n]*test_finish_diagnostic_default\\.sv:20\\b)(?=[^\\n]*\\$finish)[^\\n]*\\b37\\b'
- `ch20/test_finish_diagnostic_one`: differ — no message matches '(?im)^(?=[^\\n]*test_finish_diagnostic_one\\.sv:20\\b)(?=[^\\n]*\\$finish)[^\\n]*\\b37\\b'
- `ch20/test_finish_diagnostic_two_reports_time_location_memory_and_cpu`: differ — no message matches '\\A(?=[\\s\\S]*(?im:^[^\\n]*(?:\\$finish\\b|simulation time)[^\\n]*\\b37\\b))(?=[\\s\\S]*(?im:^[^\\n]*(?:\\.sv[:(]\\d+\\b|\\blocation\\b)))'

### Ghost

No longer match (9):

- `ch16/test_ch16_sim_checker_history`: differ — output differs
- `ch17/test_checker_assume_set_excludes_captured_formal_and_inactive_child`: differ — output differs
- `ch17/test_checker_assume_stability`: differ — output differs
- `ch17/test_checker_deterministic_random_models`: differ — output differs
- `ch17/test_checker_free_const_stability`: differ — output differs
- `ch17/test_checker_free_joint_solutions`: differ — output differs
- `ch17/test_checker_free_variable_constants`: differ — output differs
- `ch37/test_vpi_scope_lifetimes`: differ — output differs
- `ch7/test_array_ordering_methods_and_index_queries`: differ — output differs

### Xezim

Newly match (55): `ch11/test_case_equality_operand_types`, `ch11/test_operand_categories_every_kind`, `ch13/test_illegal_function_name_redeclared_in_declaring_scope`, `ch13/test_illegal_function_name_redeclared_in_importing_scope`, `ch13/test_illegal_function_name_redeclared_inside_function`, `ch16/test_ch16_sim_checker_history`, `ch18/test_illegal_constraint_block_and_prototype`, `ch18/test_illegal_constraint_block_name_twice`, `ch18/test_illegal_pure_constraint_with_block`, `ch18/test_illegal_pure_constraint_with_prototype`, `ch19/test_cg_merge_auto_and_transition_names`, `ch19/test_cg_merge_auto_bin_names`, `ch19/test_cg_merge_state_bin_names`, `ch19/test_cg_real_open_bin_names_merge`, `ch19/test_cg_type_and_instance_coverage`, `ch19/test_cg_type_coverage_item_weights`, `ch19/test_cg_type_coverage_merge`, `ch23/test_23_extra_duplicate_port_name`, `ch23/test_illegal_ansi_port_net_type_added_in_body`, `ch23/test_illegal_ansi_port_redeclared_in_body`, `ch23/test_illegal_nonansi_second_port_declaration`, `ch23/test_illegal_scope_duplicate_in_unselected_generate`, `ch23/test_illegal_scope_gate_named_as_output_net`, `ch23/test_illegal_scope_task_and_variable_same_name`, `ch24/test_illegal_anonymous_program_name_duplicates_package_item`, `ch25/test_interface_modport`, `ch26/test_illegal_package_explicit_import_local_name`, `ch26/test_illegal_search_order_explicit_import_of_local_name`, `ch27/test_illegal_empty_generate_array_name_collision`, `ch27/test_illegal_generate_block_array_name_clash`, `ch27/test_illegal_generate_block_name_in_other_conditional`, `ch27/test_illegal_generate_two_block_arrays_same_name`, `ch28/test_ambiguous_strength_ranges_and_levels`, `ch28/test_delay2_gates_and_enabled_pass_versus_plain_pass`, `ch28/test_gate_delay_independent_of_input_strength`, `ch28/test_high_impedance_drive_yields_to_opposing_small_strength`, `ch28/test_nonresistive_pass_preserves_pull_strength`, `ch28/test_nonresistive_switch_strength`, `ch28/test_nonresistive_switch_strength_each_level`, `ch28/test_pass_switch_control_delay_forms`, `ch28/test_syntax_pass_switches`, `ch28/test_syntax_resistive_mos_switches`, `ch28/test_tranif0_control_turn_on_off_delays`, `ch3/test_interface_ports_of_module_program_and_interface`, `ch4/test_switch_unknown_control_same_value_resolution`, `ch4/test_switch_x_gate_resolution`, `ch6/test_illegal_enum_repeated_name`, `ch6/test_illegal_enum_same_name_two_enums`, `ch6/test_illegal_typedef_used_before_declaration`, `ch7/test_array_ordering_methods_and_index_queries`, `ch7/test_assoc_composite_empty_null_key_order`, `ch8/test_illegal_local_member_from_subclass`, `gen/ch28/test_gen_cross_gatearray_nmos_down_whole_down_whole_down_scalar_two_z`, `gen/ch28/test_gen_cross_gatearray_nmos_offset_concat_scalar_scalar_one_z`, `gen/ch28/test_gen_cross_gatearray_nmos_offset_part_scalar_vector_three_z`

## By chapter

Cells show matching tests / recorded results, including known and unsupported in the denominator: [8/10 example](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/docs/faq.en.md#q12-what-percentage-does-by-chapter-show). This is [not requirement coverage](https://github.com/kurochan001/kirimasim-tests/blob/677d252b7543fcae87f3fc3c1c66d8e4e5317e22/docs/faq.en.md#q15-is-the-nightly-match-rate-requirement-coverage).

![Matching tests by chapter](charts/chapters.svg?v=20261230T033318)

## Each simulator over time

![Icarus Verilog: results by status](charts/status-icarus.svg?v=20261230T033318)

![Verilator: results by status](charts/status-verilator.svg?v=20261230T033318)

![kirimasim: results by status](charts/status-kirimasim.svg?v=20261230T033318)

![Lyra: results by status](charts/status-lyra.svg?v=20261230T033318)

![Ghost: results by status](charts/status-ghost.svg?v=20261230T033318)

![Xezim: results by status](charts/status-xezim.svg?v=20261230T033318)

## Recent runs

Matching tests of each simulator, with the change since its previous run. The version is shown when it changed.

| Run (UTC) | Suite | Tests | Icarus Verilog | Verilator | kirimasim | Lyra | Ghost | Xezim |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [2026-12-30 03:33](https://github.com/kurochan001/kirimasim-tests/actions/runs/52649079950) | [`677d252`](https://github.com/kurochan001/kirimasim-tests/commit/677d252b7543fcae87f3fc3c1c66d8e4e5317e22) | 23223 | 13103 (+15 −3) `14.0 devel 3d9bdcc` | 11898 | 22849 (+32 −0) `b6266ce0e` | 20160 (+276 −3) `388adebdc` | 22910 (+1 −9) `private build 43426de1fb0f` | 18212 (+55 −0) `2e105fd85` |
| [2026-12-29 06:34](https://github.com/kurochan001/kirimasim-tests/actions/runs/52433672528) | [`6b21052`](https://github.com/kurochan001/kirimasim-tests/commit/6b2105298d294ccf01641e5559e5010bf74393ce) | 23221 | 13091 (+189 −0) `14.0 devel 3541ac2` | 11898 (+0 −3) `5.055 devel cc0cb5c` | 22817 (+32 −0) `47050bf60` | 19887 (+137 −0) `e5362eb42` | 22918 `private build 7add36d71caa` | 18157 (+136 −1) `f82cf0c94` |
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

## Files

- `history.json`: one entry per run, with the counts of each simulator by status and by chapter, and the tests whose result changed.
- `latest/<simulator>.json`: the result of every test in the latest run of each simulator, which the next run is compared with.
- `latest/previous/<simulator>.json`: the run before the latest one, which a rerun of the latest run is compared with.
- `charts/*.svg`: the charts above.
