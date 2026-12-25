# Nightly results of kirimasim-tests

[English](README.md) / [日本語](README.ja.md)

The [nightly workflow](https://github.com/kurochan001/kirimasim-tests/actions/workflows/nightly.yml) of [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) writes this branch. Each night it runs the simulation tests on `main` with each simulator, adds the results to `history.json` and draws the charts below. The suite total includes formal-only tests. Each simulator row counts simulation tests. Local runs can also be imported and are marked `local`. A test matches when its output and specified checks agree with the expected result, or an illegal design is rejected with the required diagnostic; see the suite's README for what each status means.

Latest run: 2026-12-25 02:46 UTC, suite commit [`92f5cbe`](https://github.com/kurochan001/kirimasim-tests/commit/92f5cbe67d182beb2082ef6a731f13f583663f43), 23178 tests, [workflow run](https://github.com/kurochan001/kirimasim-tests/actions/runs/51687361394).

## Latest results per simulator

Each row and chapter-table column uses that simulator's most recent recorded run. Dates, suite commits and test counts can differ; older results retain their own dates and are not treated as part of the latest run.

A green workflow does not mean every test passed: [why Differ can remain](https://github.com/kurochan001/kirimasim-tests/blob/92f5cbe67d182beb2082ef6a731f13f583663f43/docs/faq.en.md#q11-why-can-nightly-be-green-with-differ-results). Read [status meanings and per-test evidence](https://github.com/kurochan001/kirimasim-tests/blob/92f5cbe67d182beb2082ef6a731f13f583663f43/docs/faq.en.md#q9-what-do-match-differ-known-difference-and-unsupported-mean) before comparing totals.

| Simulator | Version | Run (UTC) | Suite | Source | Match | Differ | Known differences | Unsupported |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| Icarus Verilog | Icarus Verilog version 14.0 (devel) (s20260301-1708-geb2f75a2) | 2026-12-25 02:46 | [`92f5cbe`](https://github.com/kurochan001/kirimasim-tests/commit/92f5cbe67d182beb2082ef6a731f13f583663f43) | nightly | 12834 (56.0%) | 21 | 10051 | 0 |
| Verilator | Verilator 5.055 devel rev v5.054-695-gbc9a2666 | 2026-12-25 02:46 | [`92f5cbe`](https://github.com/kurochan001/kirimasim-tests/commit/92f5cbe67d182beb2082ef6a731f13f583663f43) | nightly | 11875 (51.8%) | 27 | 11004 | 0 |
| kirimasim | kirimasim 0.7.2 (commit ed5e3c2f12b2), built with GNU 13.3.0 | 2026-12-24 04:16 | [`92f5cbe`](https://github.com/kurochan001/kirimasim-tests/commit/92f5cbe67d182beb2082ef6a731f13f583663f43) | nightly | 21511 (93.9%) | 421 | 1 | 973 |
| Lyra | Lyra (commit 96aa6f7a33b4) | 2026-12-25 02:46 | [`92f5cbe`](https://github.com/kurochan001/kirimasim-tests/commit/92f5cbe67d182beb2082ef6a731f13f583663f43) | nightly | 19859 (86.7%) | 994 | 0 | 2053 |
| Ghost | private build 46e5df0d8dd0 | 2026-12-25 02:46 | [`92f5cbe`](https://github.com/kurochan001/kirimasim-tests/commit/92f5cbe67d182beb2082ef6a731f13f583663f43) | nightly | 22880 (99.9%) | 23 | 2 | 1 |
| Xezim | xezim version 0.11.8 (commit 98180a790c99) | 2026-12-25 02:46 | [`92f5cbe`](https://github.com/kurochan001/kirimasim-tests/commit/92f5cbe67d182beb2082ef6a731f13f583663f43) | nightly | 17745 (77.5%) | 5129 | 0 | 32 |

Ghost: 2 verified alternative standard readings (in Known), 1 not-applicable simulator-specific tests (in Unsupported). The historical totals and denominator retain these records; the README progress chart separates them.

### Normative test match rate (separate from historical totals)

The denominator includes applicable core tests and the independent scalar/array VPI probes; unsupported normative tests remain applicable. Only explicitly designated interpretation probes and tool-specific N/A are excluded. Missing evidence withholds the rate. Historical Match above is unchanged. D/O are observations, not normative passes. See the [interpretation ledger](https://github.com/kurochan001/kirimasim-tests/blob/main/coverage/interpretation-splits.json).

| Simulator | Normative match | Normative differ / known / unsupported / missing | D / O / error / unsupported / missing | N/A |
| --- | ---: | --- | --- | ---: |
| Icarus Verilog | 12834/22906 (56.0%) | 22 / 10049 / 1 / 0 | 0 / 0 / 1 / 1 / 0 | 0 |
| Verilator | 11875/22905 (51.8%) | 29 / 11001 / 0 / 0 | 0 / 0 / 2 / 0 / 0 | 1 |
| kirimasim | 21511/22905 (93.9%) | 419 / 0 / 975 / 0 | 0 / 0 / 0 / 2 / 0 | 1 |
| Lyra | 19859/22905 (86.7%) | 993 / 0 / 2053 / 0 | 0 / 0 / 0 / 2 / 0 | 1 |
| Ghost | 22881/22905 (99.9%) | 24 / 0 / 0 / 0 | 0 / 1 / 1 / 0 / 0 | 1 |
| Xezim | 17745/22905 (77.5%) | 5129 / 0 / 31 / 0 | 0 / 0 / 2 / 0 / 0 | 1 |

D = diagram-oriented observation; O = actual-owner-oriented observation. Per-probe verdicts and fingerprints are in history.json and latest/*.json.

Ghost is an unidentified simulator taking part before its public debut. For now, only its test results step out from behind the curtain. Its name, source and build logs remain private; build IDs are executable hashes.

![Tests that match their expected results](charts/overview.svg?v=20261225T024641)

![Share of the tests that match](charts/rate.svg?v=20261225T024641)

## Changes in the latest run

Tests that match now but did not in the previous run of the same simulator, and tests that matched then but do not now. Tests added to the suite are counted in the table above.

### Ghost

No longer match (22):

- `ch13/test_function_struct_return_member_or_scope`: differ — output differs
- `ch18/test_random_array_resize_modes`: differ — output differs
- `gen/ch17/test_gen_cross_checksample_1_interface_named_edge_blocking_posedge_explicit_parity`: differ — output differs
- `gen/ch17/test_gen_cross_checksample_8_interface_positional_edge_blocking_posedge_default_nonzero`: differ — output differs
- `gen/ch8/test_gen_cross_class_array_dynamic_1_1_first_alias_source_element`: differ — output differs
- `gen/ch8/test_gen_cross_class_array_dynamic_1_3_first_shallow_source_resize`: differ — output differs
- `gen/ch8/test_gen_cross_class_array_dynamic_33_1_last_shallow_source_element`: differ — output differs
- `gen/ch8/test_gen_cross_class_array_dynamic_33_3_first_alias_source_resize`: differ — output differs
- `gen/ch8/test_gen_cross_class_array_dynamic_8_1_first_alias_copy_resize`: differ — output differs
- `gen/ch8/test_gen_cross_class_array_dynamic_8_3_last_shallow_copy_resize`: differ — output differs
- `gen/ch8/test_gen_cross_class_array_fixed_1_1_last_shallow_source_element`: differ — output differs
- `gen/ch8/test_gen_cross_class_array_fixed_1_3_first_alias_source_element`: differ — output differs
- `gen/ch8/test_gen_cross_class_array_fixed_33_1_first_alias_source_element`: differ — output differs
- `gen/ch8/test_gen_cross_class_array_fixed_33_3_last_shallow_copy_element`: differ — output differs
- `gen/ch8/test_gen_cross_class_array_fixed_8_1_first_alias_copy_element`: differ — output differs
- `gen/ch8/test_gen_cross_class_array_fixed_8_1_first_shallow_source_element`: differ — output differs
- `gen/ch8/test_gen_cross_class_array_queue_1_1_first_alias_source_resize`: differ — output differs
- `gen/ch8/test_gen_cross_class_array_queue_1_3_first_shallow_copy_element`: differ — output differs
- `gen/ch8/test_gen_cross_class_array_queue_33_1_first_alias_source_element`: differ — output differs
- `gen/ch8/test_gen_cross_class_array_queue_33_1_last_shallow_source_resize`: differ — output differs
- `gen/ch8/test_gen_cross_class_array_queue_8_1_first_shallow_source_element`: differ — output differs
- `gen/ch8/test_gen_cross_class_array_queue_8_3_last_alias_source_element`: differ — output differs

### Xezim

Newly match (95): `ch11/test_conditional_predicate_terms_and_attribute`, `ch11/test_tagged_union_expression_and_matches_precedence`, `ch12/test_case_inside_evaluation_order_by_qualifier`, `ch12/test_case_qualifier_flush_is_local_to_retriggered_process`, `ch12/test_case_qualifier_flush_on_comb_and_latch_retrigger`, `ch12/test_case_qualifier_report_respects_assertcontrol`, `ch12/test_for_comma_items_and_earlier_local`, `ch12/test_foreach_dimensions_and_string_bytes`, `ch12/test_illegal_break_in_fork_to_outer_loop`, `ch12/test_illegal_break_outside_loop`, `ch12/test_illegal_case_inside_two_default_items`, `ch12/test_illegal_case_matches_member_not_in_type`, `ch12/test_illegal_case_matches_two_default_items`, `ch12/test_illegal_case_two_default_items`, `ch12/test_illegal_continue_outside_loop`, `ch12/test_illegal_for_init_declares_after_existing`, `ch12/test_illegal_foreach_index_assignment_in_body`, `ch12/test_illegal_foreach_loop_variable_named_as_array`, `ch12/test_illegal_foreach_more_loop_variables_than_dimensions`, `ch12/test_illegal_if_matches_pattern_of_other_type`, `ch12/test_illegal_pattern_constant_of_real_type`, `ch12/test_illegal_pattern_identifier_used_twice`, `ch12/test_illegal_priority_if_second_else_unique_if`, `ch12/test_illegal_return_outside_subroutine`, `ch12/test_illegal_return_without_value_in_int_function`, `ch12/test_illegal_return_wrong_type_in_int_function`, `ch12/test_illegal_unique0_if_else_priority_if`, `ch12/test_illegal_unique_if_else_unique0_if`, `ch12/test_pattern_case_priority_allows_overlap_and_reports_miss`, `ch12/test_pattern_case_unique_reports_overlap_and_miss`, `ch12/test_pattern_casez_casex_ignored_bits`, `ch12/test_pattern_conditional_predicate`, `ch12/test_pattern_filters_and_conditional_fallback`, `ch12/test_pattern_if_clause_order_scope_and_filter`, `ch12/test_pattern_if_unique_and_priority`, `ch12/test_pattern_matching`, `ch12/test_syntax_cond_predicate_forms`, `ch12/test_syntax_loop_statement_forms`, `ch12/test_unique_and_priority_report_when_no_branch_matches`, `ch12/test_unique_and_unique0_overlap_reports_first_branch`, `ch12/test_unique_case_matching_expressions_in_one_item`, `ch12/test_unique_case_no_match_report_and_default`, `ch12/test_unique_case_qualifier_forms_overlap_first_item`, `ch12/test_unique_if_evaluates_every_condition`, `ch12/test_unique_if_rechecks_overlapping_predicates_after_false_guard`, `ch12/test_unique_if_report_deferred_and_matured_in_observed`, `ch12/test_unique_if_report_flush_on_comb_latch_retrigger`, `ch12/test_unique_if_report_flush_on_event_or_wait_resume`, `ch12/test_unique_overlap_optional_evaluation`, `ch12/test_unique_violation_in_function_comb_callers`, `ch12/test_unique_violation_in_function_per_calling_process`, `ch16/test_sequence_triggered`, `ch23/test_defparam_last_in_source_text_wins`, `ch23/test_illegal_defparam_array_sibling_instance`, `ch23/test_illegal_defparam_generate_changes_outside`, `ch23/test_illegal_defparam_generate_sibling_iteration`, `ch23/test_illegal_defparam_instance_array_changes_outside`, `ch23/test_illegal_defparam_rhs_other_module_parameter`, `ch24/test_program_calls_module_task`, `ch25/test_illegal_interface_contains_module_instance`, `ch27/test_a4_2_genvar_iteration_and_for_step`, `ch27/test_illegal_generate_interface_block_gate`, `ch9/test_sim_ends_when_programs_finish`, `gen/ch12/test_gen_tag_pattern_33_packed_named_filtered`, `gen/ch12/test_gen_tag_pattern_33_packed_named_inner`, `gen/ch12/test_gen_tag_pattern_33_packed_named_match`, `gen/ch12/test_gen_tag_pattern_33_packed_named_outer`, `gen/ch12/test_gen_tag_pattern_33_unpacked_named_filtered`, `gen/ch12/test_gen_tag_pattern_33_unpacked_named_inner`, `gen/ch12/test_gen_tag_pattern_33_unpacked_named_outer`, `gen/ch12/test_gen_tag_pattern_4_packed_named_filtered`, `gen/ch12/test_gen_tag_pattern_4_packed_named_inner`, `gen/ch12/test_gen_tag_pattern_4_packed_named_match`, `gen/ch12/test_gen_tag_pattern_4_packed_named_outer`, `gen/ch12/test_gen_tag_pattern_4_unpacked_named_filtered`, `gen/ch12/test_gen_tag_pattern_4_unpacked_named_inner`, `gen/ch12/test_gen_tag_pattern_4_unpacked_named_outer`, `gen/ch12/test_gen_tag_pattern_65_packed_named_filtered`, `gen/ch12/test_gen_tag_pattern_65_packed_named_inner`, `gen/ch12/test_gen_tag_pattern_65_packed_named_match`, `gen/ch12/test_gen_tag_pattern_65_packed_named_outer`, `gen/ch12/test_gen_tag_pattern_65_unpacked_named_filtered`, `gen/ch12/test_gen_tag_pattern_65_unpacked_named_inner`, `gen/ch12/test_gen_tag_pattern_65_unpacked_named_outer`, `gen/ch12/test_gen_tag_pattern_9_packed_named_filtered`, `gen/ch12/test_gen_tag_pattern_9_packed_named_inner`, `gen/ch12/test_gen_tag_pattern_9_packed_named_match`, `gen/ch12/test_gen_tag_pattern_9_packed_named_outer`, `gen/ch12/test_gen_tag_pattern_9_unpacked_named_filtered`, `gen/ch12/test_gen_tag_pattern_9_unpacked_named_inner`, `gen/ch12/test_gen_tag_pattern_9_unpacked_named_outer`, `gen/ch20/test_gen_cross_simend_exit_fork_change_program_none`, `gen/ch20/test_gen_cross_simend_exit_function_delay_program_finish`, `gen/ch20/test_gen_cross_simend_exit_initial_change_program_none`, `gen/ch20/test_gen_cross_simend_exit_task_event_program_fatal`

No longer match (10):

- `ch23/test_defparam_targets_module_interface_program`: differ — compile failed: tests/ch23/test_defparam_targets_module_interface_program.sv:55:12: error: defparam cannot override 'Q' of program 'defparam_targets_mip_p' — a defparam shall not change a parameter of a program instance (IEEE 1800-2023 §23.10.1); --no-strict accepts it
- `ch3/test_interface_instantiates_interface_program_and_checker`: differ — compile failed: tests/ch3/test_interface_instantiates_interface_program_and_checker.sv:58:3: error: module instantiation of 'ih_and_chk' inside interface 'ih_outer_if' is not allowed: within an interface_declaration it shall only be legal for a generate_item to be an interface_or_generate_item (IEEE 1800-2023 §25.3, Syntax 27-1 note 35)
- `ch4/test_postponed_strobe_monitor_after_reactive_writes`: differ — output differs: line 1 is 'strobe at 5: a=3', expected 'strobe at 5: a=4'
- `ch6/test_param_override_three_ways_module_interface_program`: differ — compile failed: tests/ch6/test_param_override_three_ways_module_interface_program.sv:47:12: error: defparam cannot override 'P2' of program 'pov_p' — a defparam shall not change a parameter of a program instance (IEEE 1800-2023 §23.10.1); --no-strict accepts it
- `gen/ch17/test_gen_cross_checksample_1_interface_named_edge_blocking_posedge_explicit_parity`: differ — compile failed: tests/gen/ch17/test_gen_cross_checksample_1_interface_named_edge_blocking_posedge_explicit_parity.sv:68:3: error: module instantiation of 'sample_checker' inside interface 'sample_site' is not allowed: within an interface_declaration it shall only be legal for a generate_item to be an interface_or_generate_item (IEEE 1800-2023 §25.3, Syntax 27-1 note 35)
- `gen/ch17/test_gen_cross_checksample_1_interface_positional_after_blocking_posedge_explicit_zero`: differ — compile failed: tests/gen/ch17/test_gen_cross_checksample_1_interface_positional_after_blocking_posedge_explicit_zero.sv:68:3: error: module instantiation of 'sample_checker' inside interface 'sample_site' is not allowed: within an interface_declaration it shall only be legal for a generate_item to be an interface_or_generate_item (IEEE 1800-2023 §25.3, Syntax 27-1 note 35)
- `gen/ch17/test_gen_cross_checksample_1_interface_wildcard_edge_nba_negedge_explicit_zero`: differ — compile failed: tests/gen/ch17/test_gen_cross_checksample_1_interface_wildcard_edge_nba_negedge_explicit_zero.sv:68:3: error: module instantiation of 'sample_checker' inside interface 'sample_site' is not allowed: within an interface_declaration it shall only be legal for a generate_item to be an interface_or_generate_item (IEEE 1800-2023 §25.3, Syntax 27-1 note 35)
- `gen/ch17/test_gen_cross_checksample_33_interface_positional_before_nba_posedge_explicit_parity`: differ — compile failed: tests/gen/ch17/test_gen_cross_checksample_33_interface_positional_before_nba_posedge_explicit_parity.sv:68:3: error: module instantiation of 'sample_checker' inside interface 'sample_site' is not allowed: within an interface_declaration it shall only be legal for a generate_item to be an interface_or_generate_item (IEEE 1800-2023 §25.3, Syntax 27-1 note 35)
- `gen/ch24/test_gen_cross_progmod_child_inst_two_absolute_defparam_read_none`: differ — compile failed: tests/gen/ch24/test_gen_cross_progmod_child_inst_two_absolute_defparam_read_none.sv:54:12: error: defparam cannot override 'D' of program 'worker' — a defparam shall not change a parameter of a program instance (IEEE 1800-2023 §23.10.1); --no-strict accepts it
- `gen/ch24/test_gen_cross_progmod_top_inst_two_absolute_defparam_none_none`: differ — compile failed: tests/gen/ch24/test_gen_cross_progmod_top_inst_two_absolute_defparam_none_none.sv:49:12: error: defparam cannot override 'D' of program 'worker' — a defparam shall not change a parameter of a program instance (IEEE 1800-2023 §23.10.1); --no-strict accepts it

## By chapter

Cells show matching tests / recorded results, including known and unsupported in the denominator: [8/10 example](https://github.com/kurochan001/kirimasim-tests/blob/92f5cbe67d182beb2082ef6a731f13f583663f43/docs/faq.en.md#q12-what-percentage-does-by-chapter-show). This is [not requirement coverage](https://github.com/kurochan001/kirimasim-tests/blob/92f5cbe67d182beb2082ef6a731f13f583663f43/docs/faq.en.md#q15-is-the-nightly-match-rate-requirement-coverage).

![Matching tests by chapter](charts/chapters.svg?v=20261225T024641)

## Each simulator over time

![Icarus Verilog: results by status](charts/status-icarus.svg?v=20261225T024641)

![Verilator: results by status](charts/status-verilator.svg?v=20261225T024641)

![kirimasim: results by status](charts/status-kirimasim.svg?v=20261225T024641)

![Lyra: results by status](charts/status-lyra.svg?v=20261225T024641)

![Ghost: results by status](charts/status-ghost.svg?v=20261225T024641)

![Xezim: results by status](charts/status-xezim.svg?v=20261225T024641)

## Recent runs

Matching tests of each simulator, with the change since its previous run. The version is shown when it changed.

| Run (UTC) | Suite | Tests | Icarus Verilog | Verilator | kirimasim | Lyra | Ghost | Xezim |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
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
| [2026-12-02 19:07](https://github.com/kurochan001/kirimasim-tests/actions/runs/46917455636) | [`2400911`](https://github.com/kurochan001/kirimasim-tests/commit/240091193208c0bbe5d44ea88bb5fd129d061d12) | 23066 | 12337 (+20 −0) `14.0 devel f8b324c` | 11696 (+96 −1) `5.055 devel 7d52d0d` | 18026 (+885 −0) `5ff8a0ed5` | 19381 (+35 −4) `58d74fe4e` | 22738 (+97 −0) `private build 6fb5a810a85b` | — |
| [2026-12-01 11:57](https://github.com/kurochan001/kirimasim-tests/actions/runs/46612025542) | [`974102c`](https://github.com/kurochan001/kirimasim-tests/commit/974102c4aa2ee6ab28802d19aea24a26913f2c3b) | 23042 | 12322 | 11607 `5.055 devel e1f0587` | 17151 | 19360 (+4 −1) `c5472293f` | 22651 (+4 −1) `private build 76eee0624130` | — |
| [2026-12-01 09:08](https://github.com/kurochan001/kirimasim-tests/actions/runs/46580445080) | [`974102c`](https://github.com/kurochan001/kirimasim-tests/commit/974102c4aa2ee6ab28802d19aea24a26913f2c3b) | 23042 | 12322 (+10 −0) `14.0 devel 837b0c0` | 11607 (+1771 −0) `5.055 devel b90547e` | 17151 (+15 −0) `5ae300994` | 19357 (+130 −1) `8f078873e` | 22648 (+6091 −40) `private build c8db9a021ea7` | — |

## Files

- `history.json`: one entry per run, with the counts of each simulator by status and by chapter, and the tests whose result changed.
- `latest/<simulator>.json`: the result of every test in the latest run of each simulator, which the next run is compared with.
- `latest/previous/<simulator>.json`: the run before the latest one, which a rerun of the latest run is compared with.
- `charts/*.svg`: the charts above.
