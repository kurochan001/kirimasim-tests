# Nightly results of kirimasim-tests

[English](README.md) / [日本語](README.ja.md)

The [nightly workflow](https://github.com/kurochan001/kirimasim-tests/actions/workflows/nightly.yml) of [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) writes this branch. Each night it runs the simulation tests on `main` with each simulator, adds the results to `history.json` and draws the charts below. The suite total includes formal-only tests. Each simulator row counts simulation tests. Local runs can also be imported and are marked `local`. A test matches when its output and specified checks agree with the expected result, or an illegal design is rejected with the required diagnostic; see the suite's README for what each status means.

Latest run: 2026-12-20 05:09 UTC, suite commit [`dd3aacc`](https://github.com/kurochan001/kirimasim-tests/commit/dd3aacc4422e804890fc857e36fb9fa0ae990441), 23135 tests, [workflow run](https://github.com/kurochan001/kirimasim-tests/actions/runs/50546960610).

## Latest results per simulator

Each row and chapter-table column uses that simulator's most recent recorded run. Dates, suite commits and test counts can differ; older results retain their own dates and are not treated as part of the latest run.

A green workflow does not mean every test passed: [why Differ can remain](https://github.com/kurochan001/kirimasim-tests/blob/dd3aacc4422e804890fc857e36fb9fa0ae990441/docs/faq.en.md#q11-why-can-nightly-be-green-with-differ-results). Read [status meanings and per-test evidence](https://github.com/kurochan001/kirimasim-tests/blob/dd3aacc4422e804890fc857e36fb9fa0ae990441/docs/faq.en.md#q9-what-do-match-differ-known-difference-and-unsupported-mean) before comparing totals.

| Simulator | Version | Run (UTC) | Suite | Source | Match | Differ | Known differences | Unsupported |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| Icarus Verilog | Icarus Verilog version 14.0 (devel) (s20260301-1679-gd5d9b7f8) | 2026-12-20 05:09 | [`dd3aacc`](https://github.com/kurochan001/kirimasim-tests/commit/dd3aacc4422e804890fc857e36fb9fa0ae990441) | nightly | 12818 (56.1%) | 21 | 10024 | 0 |
| Verilator | Verilator 5.055 devel rev v5.054-666-g82c52b78 | 2026-12-20 05:09 | [`dd3aacc`](https://github.com/kurochan001/kirimasim-tests/commit/dd3aacc4422e804890fc857e36fb9fa0ae990441) | nightly | 11851 (51.8%) | 27 | 10985 | 0 |
| kirimasim | kirimasim 0.7.0 (commit bbabd4ab5d5e), built with GNU 13.3.0 | 2026-12-20 05:09 | [`dd3aacc`](https://github.com/kurochan001/kirimasim-tests/commit/dd3aacc4422e804890fc857e36fb9fa0ae990441) | nightly | 20711 (90.6%) | 731 | 1 | 1420 |
| Lyra | Lyra (commit e6606db171b9) | 2026-12-20 05:09 | [`dd3aacc`](https://github.com/kurochan001/kirimasim-tests/commit/dd3aacc4422e804890fc857e36fb9fa0ae990441) | nightly | 19763 (86.4%) | 1043 | 0 | 2057 |
| Ghost | private build cbd7871392c4 | 2026-12-20 05:09 | [`dd3aacc`](https://github.com/kurochan001/kirimasim-tests/commit/dd3aacc4422e804890fc857e36fb9fa0ae990441) | nightly | 22849 (99.9%) | 11 | 2 | 1 |
| Xezim | xezim version 0.11.8 (commit 50678682cbc7) | 2026-12-20 05:09 | [`dd3aacc`](https://github.com/kurochan001/kirimasim-tests/commit/dd3aacc4422e804890fc857e36fb9fa0ae990441) | nightly | 17271 (75.5%) | 5560 | 0 | 32 |

Ghost: 2 verified alternative standard readings (in Known), 1 not-applicable simulator-specific tests (in Unsupported). The historical totals and denominator retain these records; the README progress chart separates them.

### Normative test match rate (separate from historical totals)

The denominator includes applicable core tests and the independent scalar/array VPI probes; unsupported normative tests remain applicable. Only explicitly designated interpretation probes and tool-specific N/A are excluded. Missing evidence withholds the rate. Historical Match above is unchanged. D/O are observations, not normative passes. See the [interpretation ledger](https://github.com/kurochan001/kirimasim-tests/blob/main/coverage/interpretation-splits.json).

| Simulator | Normative match | Normative differ / known / unsupported / missing | D / O / error / unsupported / missing | N/A |
| --- | ---: | --- | --- | ---: |
| Icarus Verilog | 12818/22863 (56.1%) | 22 / 10022 / 1 / 0 | 0 / 0 / 1 / 1 / 0 | 0 |
| Verilator | 11851/22862 (51.8%) | 29 / 10982 / 0 / 0 | 0 / 0 / 2 / 0 / 0 | 1 |
| kirimasim | 20711/22862 (90.6%) | 729 / 0 / 1422 / 0 | 0 / 0 / 0 / 2 / 0 | 1 |
| Lyra | 19763/22862 (86.4%) | 1042 / 0 / 2057 / 0 | 0 / 0 / 0 / 2 / 0 | 1 |
| Ghost | 22850/22862 (99.9%) | 12 / 0 / 0 / 0 | 0 / 1 / 1 / 0 / 0 | 1 |
| Xezim | 17271/22862 (75.5%) | 5560 / 0 / 31 / 0 | 0 / 0 / 2 / 0 / 0 | 1 |

D = diagram-oriented observation; O = actual-owner-oriented observation. Per-probe verdicts and fingerprints are in history.json and latest/*.json.

Ghost is an unidentified simulator taking part before its public debut. For now, only its test results step out from behind the curtain. Its name, source and build logs remain private; build IDs are executable hashes.

![Tests that match their expected results](charts/overview.svg?v=20261220T050952)

![Share of the tests that match](charts/rate.svg?v=20261220T050952)

## Changes in the latest run

Tests that match now but did not in the previous run of the same simulator, and tests that matched then but do not now. Tests added to the suite are counted in the table above.

### kirimasim

Newly match (1013): `ch10/test_assignment_like_continuous_and_procedural`, `ch10/test_assignment_like_port_connections`, `ch10/test_assignment_like_subroutine_arguments`, `ch10/test_assignment_pattern_variable_and_net_lvalues`, `ch10/test_illegal_lhs_pattern_real_member_not_bitstream`, `ch10/test_illegal_typed_lhs_pattern_real_member_not_bitstream`, `ch10/test_lhs_pattern_unpacked_member_controls`, `ch10/test_syntax_assignment_pattern_forms`, `ch10/test_typed_lhs_pattern_unpacked_member_controls`, `ch10/test_unpacked_array_concat_rules`, `ch10/test_unpacked_concatenation_to_subarray`, `ch11/test_case_equality_operand_types`, `ch11/test_equality_class_interface_chandle_handles`, `ch11/test_illegal_let_chandle_typed_formal`, `ch11/test_let_basic`, `ch11/test_let_binds_in_declaration_scope_local_and_package`, `ch11/test_let_call`, `ch11/test_let_expr`, `ch11/test_let_expression_constant_and_runtime`, `ch11/test_let_expressions`, `ch11/test_let_hierarchy_complex`, `ch11/test_let_module_param`, `ch11/test_let_nested`, `ch11/test_let_parameterized`, `ch11/test_let_sampled_value_clock_from_instance_context`, `ch11/test_let_signed64_minmax`, `ch11/test_let_signed_addsub`, `ch11/test_let_substitution_preserves_actual_expression_and_result_precedence`, `ch11/test_syntax_let_declaration_and_argument_forms`, `ch11/test_syntax_let_typed_formal_ports`, `ch13/test_function_return_type_event`, `ch15/test_event_compare_arguments`, `ch15/test_event_merge`, `ch15/test_event_null_compare`, `ch15/test_event_null_waiter_queue`, `ch15/test_named_event_alias_queue_and_triggered_wait`, `ch15/test_syntax_wait_order_forms`, `ch15/test_wait_order`, `ch15/test_wait_order_first_triggered`, `ch15/test_wait_order_later_event_ignores_earlier_trigger`, `ch16/test_property_declaration_and_argument_forms`, `ch16/test_untyped_formal_arguments`, `ch18/test_rand_join_depth_one_nonterminals`, `ch18/test_rand_join_interleaving`, `ch18/test_rand_join_length_bias`, `ch18/test_rand_join_three_productions`, `ch18/test_randsequence_break_in_loop`, `ch18/test_randsequence_code_block_scopes`, `ch18/test_randsequence_control`, `ch18/test_randsequence_if_case`, `ch18/test_randsequence_production_arguments`, `ch18/test_randsequence_production_heads_rules_and_weights`, `ch18/test_randsequence_recursive_code`, `ch18/test_randsequence_repeat_break`, `ch18/test_randsequence_result_syntactic_order`, `ch18/test_randsequence_return_aborts_production`, `ch18/test_randsequence_return_values`, `ch18/test_randsequence_statement_and_production_list_elements`, `ch18/test_randsequence_ungenerated_result_observation`, `ch18/test_randsequence_weights`, `ch18/test_thread_order_independence`, `ch23/test_instance_before_definition_connection_kinds`, `ch23/test_port_limit_and_port_type_kinds`, `ch27/test_generate_let_advanced`, `ch38/test_vpi_force_release_fixed_memory_word_keeps_other_words_independent`, `ch6/test_event_rebinding_retains_old_wait`, `ch6/test_event_variable_alias_null`, `ch7/test_array_argument_fixed_dynamic_queue_compatibility`, `ch7/test_array_assign_resize_concat_source_slice_overlap`, `ch7/test_array_invalid_index_read_handles_real_string`, `ch7/test_array_locator_first_last_by_range_and_min_tie`, `ch7/test_array_map_method`, `ch7/test_array_method`, `ch7/test_array_method_corner`, `ch7/test_array_method_index_argument_class_assoc_nested`, `ch7/test_array_method_index_argument_without_iterator`, `ch7/test_array_methods_2`, `ch7/test_array_methods_edge_cases`, `ch7/test_array_ordering_methods`, `ch7/test_array_ordering_methods_with_and_iterator`, `ch7/test_array_reduction_with_clause`, `ch7/test_array_shuffle`, `ch7/test_array_shuffle_2`, `ch7/test_comb_array_reduce_sort`, `ch7/test_dynamic_array_methods`, `ch7/test_dynamic_to_fixed_array_size_mismatch_runtime_error`, `ch7/test_ieee1800_2023_array_method_corner`, `ch7/test_illegal_unique_index_without_with_struct_elements`, `ch7/test_illegal_unique_without_with_struct_elements`, `ch7/test_map_element_types_and_index_names`, `ch7/test_map_result_to_same_array`, `ch7/test_map_result_type_range_and_keys`, `ch7/test_map_selects_order_and_empty`, `ch7/test_memory_array_ops`, `ch7/test_queue_assign`, `ch7/test_queue_dimension_and_array_operations`, `ch7/test_queue_ordering`, `ch7/test_queue_to_fixed_array_size_mismatch_runtime_error`, `ch7/test_sort_rsort_shuffle_reverse`, `ch9/test_process_control_statement_forms` and 913 more

### Lyra

Newly match (52): `ch16/test_A_extra_repetitions`, `ch16/test_A_extra_throughout`, `ch16/test_a2_10_assertion_variable_and_sequence_atom`, `ch16/test_abort_condition_sampling`, `ch16/test_abort_operators_accept_and_reject`, `ch16/test_ch16_sim_prop_async_abort`, `ch16/test_ch16_sim_prop_inherited_always`, `ch16/test_ch16_sim_prop_inherited_eventually`, `ch16/test_concurrent_assertion_names_and_control`, `ch16/test_default_disable_iff_nested_module`, `ch16/test_first_match_antecedent`, `ch16/test_followed_by_dual_forms`, `ch16/test_implicit_always_attempts`, `ch16/test_nonoverlapped_implication_expansion`, `ch16/test_nonvacuous_always_eventually`, `ch16/test_nonvacuous_evaluation_forms`, `ch16/test_nonvacuous_followed_by_nexttime`, `ch16/test_nonvacuous_not_and_abort`, `ch16/test_nonvacuous_until_forms`, `ch16/test_property_abort`, `ch16/test_property_abort_nesting`, `ch16/test_property_always_ranges`, `ch16/test_property_binary_operator_forms`, `ch16/test_property_declaration_and_argument_forms`, `ch16/test_property_declaration_names_and_clock`, `ch16/test_property_keeps_realtime_samples_in_one_assertion_context`, `ch16/test_property_mutual_recursion`, `ch16/test_property_nexttime_eventually`, `ch16/test_property_operator_precedence_one_tick`, `ch16/test_property_operator_precedence_temporal`, `ch16/test_property_precedence_if_case_and_abort`, `ch16/test_property_strong_unbounded_operators`, `ch16/test_property_temporal_operator_forms`, `ch16/test_property_until`, `ch16/test_property_until_strong_forms`, `ch16/test_recursive_properties`, `ch16/test_recursive_property_abort_operators`, `ch16/test_recursive_property_time_advance`, `ch16/test_sequence_goto_nonconsecutive`, `ch16/test_sequence_local_formal_arguments`, `ch16/test_sequence_local_formal_assignment`, `ch16/test_sequence_local_variable_initialization`, `ch16/test_sequence_operator_and_delay_forms`, `ch16/test_sequence_operator_precedence`, `ch16/test_sequence_operator_precedence_table`, `ch16/test_sequence_ports_and_instances`, `ch16/test_sva_property_grammar_forms`, `ch16/test_sva_typed_formal_assignment`, `ch16/test_zero_repetition_no_sample`, `ch19/test_cg_sample_from_contexts`, `ch21/test_evcd_real_ports_use_sixteen_significant_digits`, `ch6/test_dollar_cycle_delay_and_actual`

No longer match (2):

- `ch13/test_constant_function_call_constant_argument_forms`: differ — output differs (exit 139): line 1 is missing, expected 'u5: W=5 S=9 B=15 T=12 bits=5 kind=0'
- `ch16/test_nonvacuous_if_nonoverlap_instance_disable`: differ — error: internal error: LowerSequenceExpr: a property operator stands where the grammar admits only a sequence (LRM 16.7) (in unit 'test_nonvacuous_if_nonoverlap_instance_disable')

### Ghost

No longer match (4):

- `ch18/test_disable_soft_size_inline_queue`: differ — output differs
- `ch6/test_nettype_unpacked_union_struct_array_data`: differ — output differs
- `ch6/test_user_nettype_resolution_forms`: differ — output differs
- `ch9/test_process_control_wait_disable_parentage`: differ — output differs

### Xezim

Newly match (1): `ch38/test_vpi_printf_reports_formatted_length_and_encoding_error`

## By chapter

Cells show matching tests / recorded results, including known and unsupported in the denominator: [8/10 example](https://github.com/kurochan001/kirimasim-tests/blob/dd3aacc4422e804890fc857e36fb9fa0ae990441/docs/faq.en.md#q12-what-percentage-does-by-chapter-show). This is [not requirement coverage](https://github.com/kurochan001/kirimasim-tests/blob/dd3aacc4422e804890fc857e36fb9fa0ae990441/docs/faq.en.md#q15-is-the-nightly-match-rate-requirement-coverage).

![Matching tests by chapter](charts/chapters.svg?v=20261220T050952)

## Each simulator over time

![Icarus Verilog: results by status](charts/status-icarus.svg?v=20261220T050952)

![Verilator: results by status](charts/status-verilator.svg?v=20261220T050952)

![kirimasim: results by status](charts/status-kirimasim.svg?v=20261220T050952)

![Lyra: results by status](charts/status-lyra.svg?v=20261220T050952)

![Ghost: results by status](charts/status-ghost.svg?v=20261220T050952)

![Xezim: results by status](charts/status-xezim.svg?v=20261220T050952)

## Recent runs

Matching tests of each simulator, with the change since its previous run. The version is shown when it changed.

| Run (UTC) | Suite | Tests | Icarus Verilog | Verilator | kirimasim | Lyra | Ghost | Xezim |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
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
| [2026-12-02 19:07](https://github.com/kurochan001/kirimasim-tests/actions/runs/46917455636) | [`2400911`](https://github.com/kurochan001/kirimasim-tests/commit/240091193208c0bbe5d44ea88bb5fd129d061d12) | 23066 | 12337 (+20 −0) `14.0 devel f8b324c` | 11696 (+96 −1) `5.055 devel 7d52d0d` | 18026 (+885 −0) `5ff8a0ed5` | 19381 (+35 −4) `58d74fe4e` | 22738 (+97 −0) `private build 6fb5a810a85b` | — |
| [2026-12-01 11:57](https://github.com/kurochan001/kirimasim-tests/actions/runs/46612025542) | [`974102c`](https://github.com/kurochan001/kirimasim-tests/commit/974102c4aa2ee6ab28802d19aea24a26913f2c3b) | 23042 | 12322 | 11607 `5.055 devel e1f0587` | 17151 | 19360 (+4 −1) `c5472293f` | 22651 (+4 −1) `private build 76eee0624130` | — |
| [2026-12-01 09:08](https://github.com/kurochan001/kirimasim-tests/actions/runs/46580445080) | [`974102c`](https://github.com/kurochan001/kirimasim-tests/commit/974102c4aa2ee6ab28802d19aea24a26913f2c3b) | 23042 | 12322 (+10 −0) `14.0 devel 837b0c0` | 11607 (+1771 −0) `5.055 devel b90547e` | 17151 (+15 −0) `5ae300994` | 19357 (+130 −1) `8f078873e` | 22648 (+6091 −40) `private build c8db9a021ea7` | — |
| [2026-11-30 04:28](https://github.com/kurochan001/kirimasim-tests/actions/runs/46335029409) | [`06bd12b`](https://github.com/kurochan001/kirimasim-tests/commit/06bd12b50ff46439f4919ff42128515afd7c9b40) | 23028 | 12312 (+1334 −0) `14.0 devel d83e608` | — | 17136 (+2756 −0) `4f29ce63f` | 19228 (+4532 −0) | — | — |
| [2026-11-29 06:49](https://github.com/kurochan001/kirimasim-tests/actions/runs/46207649437) | [`5c7536c`](https://github.com/kurochan001/kirimasim-tests/commit/5c7536c02631eb065fa8f6ceed329aed33a249c7) | 18188 | 10978 (+412 −0) `14.0 devel a2f4a3a` | 9836 (+421 −0) `5.055 devel 664f884` | 14380 (+906 −1) `1c4a60c23` | 14696 (+814 −0) `8984c1560` | — | — |
| [2026-11-28 04:02](https://github.com/kurochan001/kirimasim-tests/actions/runs/46096069152) | [`1fca5f3`](https://github.com/kurochan001/kirimasim-tests/commit/1fca5f36c37be669d42975bbd9fea38de70e5e16) | 17164 | 10566 (+12 −0) | 9415 (+22 −0) `5.055 devel f56b100` | 13475 (+11 −0) `9f825f60b` | — | — | — |
| [2026-11-27 05:02](https://github.com/kurochan001/kirimasim-tests/actions/runs/45927477463) | [`fcaeb42`](https://github.com/kurochan001/kirimasim-tests/commit/fcaeb425934d56b79c76332d8dc15c3a9092afa9) | 17120 | 10554 | 9393 (+6 −0) `5.055 devel 43872a4` | 13464 `b1ad0cb96` | — | — | — |
| [2026-11-26 06:35](https://github.com/kurochan001/kirimasim-tests/actions/runs/45741415976) | [`3cf9bee`](https://github.com/kurochan001/kirimasim-tests/commit/3cf9bee18ef7b1b3794016cd528cfbb774a2d0fc) | 17114 | 10554 (+88 −0) `14.0 devel 24acba1` | 9387 (+97 −0) `5.055 devel f01db86` | 13464 (+96 −0) `8a20a6d93` | 13882 (+139 −0) `d55cec646` | 16597 (+180 −2) `private build ca9735e98154` | — |

## Files

- `history.json`: one entry per run, with the counts of each simulator by status and by chapter, and the tests whose result changed.
- `latest/<simulator>.json`: the result of every test in the latest run of each simulator, which the next run is compared with.
- `latest/previous/<simulator>.json`: the run before the latest one, which a rerun of the latest run is compared with.
- `charts/*.svg`: the charts above.
