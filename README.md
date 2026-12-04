# Nightly results of kirimasim-tests

[English](README.md) / [日本語](README.ja.md)

The [nightly workflow](https://github.com/kurochan001/kirimasim-tests/actions/workflows/nightly.yml) of [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) writes this branch. Each night it runs the simulation tests on `main` with each simulator, adds the results to `history.json` and draws the charts below. The suite total includes formal-only tests. Each simulator row counts simulation tests. Local runs can also be imported and are marked `local`. A test matches when its output and specified checks agree with the expected result, or an illegal design is rejected with the required diagnostic; see the suite's README for what each status means.

Latest run: 2026-12-04 12:19 UTC, suite commit [`79f38ec`](https://github.com/kurochan001/kirimasim-tests/commit/79f38ec404fd88fb0f048198195048d84b785aac), 23066 tests, [workflow run](https://github.com/kurochan001/kirimasim-tests/actions/runs/47193526969).

## Latest results per simulator

Each row and chapter-table column uses that simulator's most recent recorded run. Dates, suite commits and test counts can differ; older results retain their own dates and are not treated as part of the latest run.

A green workflow does not mean every test passed: [why Differ can remain](https://github.com/kurochan001/kirimasim-tests/blob/79f38ec404fd88fb0f048198195048d84b785aac/docs/faq.en.md#q11-why-can-nightly-be-green-with-differ-results). Read [status meanings and per-test evidence](https://github.com/kurochan001/kirimasim-tests/blob/79f38ec404fd88fb0f048198195048d84b785aac/docs/faq.en.md#q9-what-do-match-differ-known-difference-and-unsupported-mean) before comparing totals.

| Simulator | Version | Run (UTC) | Suite | Source | Match | Differ | Known differences | Unsupported |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| Icarus Verilog | Icarus Verilog version 14.0 (devel) (s20260301-1375-gdf626f7b) | 2026-12-04 12:19 | [`79f38ec`](https://github.com/kurochan001/kirimasim-tests/commit/79f38ec404fd88fb0f048198195048d84b785aac) | nightly | 12337 (54.1%) | 21 | 10439 | 0 |
| Verilator | Verilator 5.055 devel rev v5.054-511-g53f7e427 | 2026-12-04 12:19 | [`79f38ec`](https://github.com/kurochan001/kirimasim-tests/commit/79f38ec404fd88fb0f048198195048d84b785aac) | nightly | 11701 (51.3%) | 28 | 11068 | 0 |
| kirimasim | kirimasim 0.4.0 (commit d9d771544d55), built with GNU 13.3.0 | 2026-12-04 12:19 | [`79f38ec`](https://github.com/kurochan001/kirimasim-tests/commit/79f38ec404fd88fb0f048198195048d84b785aac) | nightly | 18162 (79.7%) | 241 | 1 | 4393 |
| Lyra | Lyra (commit 283cf5beaff5) | 2026-12-04 12:19 | [`79f38ec`](https://github.com/kurochan001/kirimasim-tests/commit/79f38ec404fd88fb0f048198195048d84b785aac) | nightly | 19389 (85.1%) | 1196 | 0 | 2212 |
| Ghost | private build a94e01922a76 | 2026-12-04 12:19 | [`79f38ec`](https://github.com/kurochan001/kirimasim-tests/commit/79f38ec404fd88fb0f048198195048d84b785aac) | nightly | 22739 (99.7%) | 33 | 0 | 25 |

Ghost is an unidentified simulator taking part before its public debut. For now, only its test results step out from behind the curtain. Its name, source and build logs remain private; build IDs are executable hashes.

![Tests that match their expected results](charts/overview.svg?v=20261204T121934)

![Share of the tests that match](charts/rate.svg?v=20261204T121934)

## Changes in the latest run

Tests that match now but did not in the previous run of the same simulator, and tests that matched then but do not now. Tests added to the suite are counted in the table above.

### Verilator

Newly match (5): `ch15/test_delayed_nonblocking_event_preserves_large_integer_tick`, `ch15/test_event_nonblocking_trigger`, `ch15/test_nonblocking_event_with_condition_uses_nba_of_enabled_edge`, `ch9/test_a6_5_event_trigger_forms`, `gen/ch15/test_gen_combo_event_control_trigger_after_issuer_end`

### kirimasim

Newly match (136): `ch11/test_assignment_operator_row_takes_whole_right_operand`, `ch11/test_dist_integral_operand_kinds`, `ch11/test_dist_weight_operands_include_arithmetic_and_conditionals`, `ch11/test_precedence_dist_takes_whole_expression`, `ch13/test_default_argument_declaring_scope`, `ch13/test_subroutine_call_forms_arguments_scopes_and_selects`, `ch13/test_subroutine_call_scoped_attributed_and_randomize_forms`, `ch15/test_ipc_objects_created_per_call`, `ch15/test_semaphore_new`, `ch18/test_a1_10_constraint_primary_forms`, `ch18/test_constraint_bidirectional_solver`, `ch18/test_constraint_final_constraint_mode_inline`, `ch18/test_constraint_guard_error_sifting`, `ch18/test_constraint_if_else_bidirectional`, `ch18/test_constraint_implication_ifelse`, `ch18/test_constraint_inherit_add_and_pure_chain`, `ch18/test_constraint_inheritance_override`, `ch18/test_constraint_mode_hierarchy`, `ch18/test_constraint_override_specifiers_prototypes_pure_param`, `ch18/test_constraint_override_specifiers_three_levels`, `ch18/test_constructor_seed_before_first_access`, `ch18/test_discarded_soft_distribution`, `ch18/test_dist_weight_ratios`, `ch18/test_dist_weights_changed`, `ch18/test_dist_zero_weight`, `ch18/test_global_constraints_rand_handles`, `ch18/test_implication_constrains_condition`, `ch18/test_inline_constraint_local_qualifier_binding`, `ch18/test_inline_constraint_this_super`, `ch18/test_inline_local_scope_binding`, `ch18/test_mode_method_signatures`, `ch18/test_object_stability_seeding`, `ch18/test_pre_post_randomize`, `ch18/test_rand_constraints_hold`, `ch18/test_rand_enum_solver_finds_solution`, `ch18/test_rand_mode_constraint_mode`, `ch18/test_rand_mode_inactive_handle`, `ch18/test_rand_packed_enum_member`, `ch18/test_rand_uniform_full_range`, `ch18/test_randcase_selection`, `ch18/test_random_stability_seeding`, `ch18/test_random_state_restore`, `ch18/test_randomize_callback_override`, `ch18/test_randomize_failure_keeps_values`, `ch18/test_randomize_with_local_scope`, `ch18/test_randomize_with_local_this`, `ch18/test_rng_state_format_and_replay`, `ch18/test_scope_randomize_all_constraints`, `ch18/test_scope_randomize_keeps_selected_variables_after_failure`, `ch18/test_soft_search_stages`, `ch18/test_solve_before_probability`, `ch18/test_solve_before_same_solutions`, `ch18/test_srandom_object_repeatable`, `ch18/test_static_initializer_seeding`, `ch18/test_std_randomize_call_forms`, `ch18/test_std_randomize_with`, `ch20/test_stacktrace_resumed_task_context`, `ch20/test_stacktrace_task_and_function_results`, `ch21/test_fst_dump_control_keeps_header`, `ch21/test_fst_header_and_dumpfile`, `ch25/test_illegal_interface_specify_uses_modport_output_for_source`, `ch25/test_illegal_interface_specify_uses_ref_modport_terminal`, `ch26/test_package_item_declaration_kinds`, `ch26/test_std_package_access`, `ch26/test_std_package_implicit_import`, `ch3/test_compilation_unit_shared_across_files`, `ch3/test_declaration_across_file_boundary`, `ch3/test_illegal_per_file_unit_scope_cannot_name_previous_file_declaration`, `ch3/test_per_file_compilation_does_not_share_macro_or_default_nettype`, `ch3/test_per_file_compilation_keeps_unit_declarations_private`, `ch3/test_per_file_timescale_does_not_override_next_unit_timeunit`, `ch3/test_single_compilation_unit_can_name_previous_file_declaration`, `ch5/test_directive_crosses_files_in_one_compilation_unit`, `ch8/test_illegal_method_extends_followed_by_initial_in_single_declaration`, `ch8/test_illegal_weak_reference_untyped_member_has_no_default`, `ch8/test_illegal_weak_reference_without_required_type_parameter`, `ch9/test_await_resumes_after_normal_and_forced_exit_then_rejects_self`, `ch9/test_process_await_rejects_current_process`, `ch9/test_process_random_state`, `ch9/test_process_self_status_kill`, `gen/ch15/test_gen_cross_mailbox_129_bit_known_typed_get_before_bounded_object`, `gen/ch15/test_gen_cross_mailbox_129_bit_z_typed_try_get_before_bounded_object`, `gen/ch15/test_gen_cross_mailbox_129_logic_known_typed_peek_both_unbounded_null`, `gen/ch15/test_gen_cross_mailbox_129_logic_x_typed_get_before_bounded_object`, `gen/ch15/test_gen_cross_mailbox_1_bit_known_typed_get_before_bounded_object`, `gen/ch15/test_gen_cross_mailbox_1_bit_x_typed_try_peek_after_bounded_object`, `gen/ch15/test_gen_cross_mailbox_1_logic_known_typed_get_before_bounded_object`, `gen/ch15/test_gen_cross_mailbox_1_logic_x_typed_try_get_both_unbounded_null`, `gen/ch15/test_gen_cross_mailbox_1_logic_z_typed_get_before_bounded_object`, `gen/ch15/test_gen_cross_mailbox_32_bit_x_typed_peek_before_unbounded_object`, `gen/ch15/test_gen_cross_mailbox_32_logic_known_typed_get_after_unbounded_object`, `gen/ch15/test_gen_cross_mailbox_32_logic_x_typed_get_before_bounded_object`, `gen/ch15/test_gen_cross_mailbox_32_logic_z_typed_get_before_bounded_object`, `gen/ch15/test_gen_cross_mailbox_33_bit_known_typed_try_peek_both_bounded_object`, `gen/ch15/test_gen_cross_mailbox_33_bit_x_typed_get_after_bounded_object`, `gen/ch15/test_gen_cross_mailbox_33_logic_known_typed_peek_both_bounded_object`, `gen/ch15/test_gen_cross_mailbox_33_logic_z_typed_get_before_bounded_object`, `gen/ch15/test_gen_cross_mailbox_64_bit_known_typed_peek_before_bounded_null`, `gen/ch15/test_gen_cross_mailbox_64_bit_x_typed_get_both_unbounded_object`, `gen/ch15/test_gen_cross_mailbox_64_bit_z_typed_try_peek_after_unbounded_object` and 36 more

### Lyra

Newly match (16): `ch22/test_resetall_ends_unconnected_drive`, `ch22/test_unconnected_drive`, `ch22/test_unconnected_drive_instances_restore`, `ch25/test_illegal_interface_specify_uses_modport_output_for_source`, `ch25/test_illegal_interface_specify_uses_ref_modport_terminal`, `ch25/test_virtual_interface_type_forms`, `ch27/test_generate_recursive_module`, `ch4/test_ieee1800_2023_delta_convergence`, `ch8/test_illegal_method_extends_followed_by_initial_in_single_declaration`, `ch8/test_illegal_weak_reference_untyped_member_has_no_default`, `ch8/test_illegal_weak_reference_without_required_type_parameter`, `ch9/test_process_random_state`, `ch9/test_process_self_status_kill`, `gen/ch24/test_gen_cross_progif_module_hier_delayed_blocking_comb_module`, `gen/ch24/test_gen_cross_progif_module_modport_delayed_blocking_always_interface`, `gen/ch24/test_gen_cross_progif_module_virtual_delayed_blocking_always_interface`

No longer match (8):

- `ch31/test_31_extra_event_grammar`: unsupported — error: the timing check '$setup' is not yet supported
- `ch31/test_31_extra_fullskew_active_flag`: unsupported — error: the timing check '$fullskew' is not yet supported
- `ch31/test_A_extra_nochange_offsets`: unsupported — error: the timing check '$nochange' is not yet supported
- `ch31/test_A_extra_setuphold_conditions`: unsupported — error: the timing check '$setuphold' is not yet supported
- `ch31/test_recrem_allows_both_negative_limit_signs_above_sum_boundary`: unsupported — error: the timing check '$recrem' is not yet supported
- `ch31/test_timing_check_condition_forms`: unsupported — error: the timing check '$setup' is not yet supported
- `ch31/test_timing_check_forms_and_arguments`: unsupported — error: the timing check '$setup' is not yet supported
- `ch31/test_timing_zero_limits_never_violate`: unsupported — error: the timing check '$removal' is not yet supported

### Ghost

Newly match (4): `ch19/test_coverpoint_distinguishes_literal_unknowns_from_evaluated_unknowns`, `ch20/test_stacktrace_resumed_task_context`, `ch20/test_stacktrace_task_and_function_results`, `ch37/test_vpi_size_callbacks_precede_value_callbacks_and_report_new_size`

No longer match (3):

- `ch20/test_finish_diagnostic_two_reports_time_location_memory_and_cpu`: differ — output differs
- `ch33/test_annex_library_map_path_lists`: unsupported — requires ordered library maps
- `ch33/test_annex_library_map_source_boundary`: unsupported — requires ordered library maps

## By chapter

Cells show matching tests / recorded results, including known and unsupported in the denominator: [8/10 example](https://github.com/kurochan001/kirimasim-tests/blob/79f38ec404fd88fb0f048198195048d84b785aac/docs/faq.en.md#q12-what-percentage-does-by-chapter-show). This is [not requirement coverage](https://github.com/kurochan001/kirimasim-tests/blob/79f38ec404fd88fb0f048198195048d84b785aac/docs/faq.en.md#q15-is-the-nightly-match-rate-requirement-coverage).

![Matching tests by chapter](charts/chapters.svg?v=20261204T121934)

## Each simulator over time

![Icarus Verilog: results by status](charts/status-icarus.svg?v=20261204T121934)

![Verilator: results by status](charts/status-verilator.svg?v=20261204T121934)

![kirimasim: results by status](charts/status-kirimasim.svg?v=20261204T121934)

![Lyra: results by status](charts/status-lyra.svg?v=20261204T121934)

![Ghost: results by status](charts/status-ghost.svg?v=20261204T121934)

## Recent runs

Matching tests of each simulator, with the change since its previous run. The version is shown when it changed.

| Run (UTC) | Suite | Tests | Icarus Verilog | Verilator | kirimasim | Lyra | Ghost |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [2026-12-04 12:19](https://github.com/kurochan001/kirimasim-tests/actions/runs/47193526969) | [`79f38ec`](https://github.com/kurochan001/kirimasim-tests/commit/79f38ec404fd88fb0f048198195048d84b785aac) | 23066 | 12337 `14.0 devel df626f7` | 11701 (+5 −0) `5.055 devel 53f7e42` | 18162 (+136 −0) `d9d771544` | 19389 (+16 −8) `283cf5bea` | 22739 (+4 −3) `private build a94e01922a76` |
| [2026-12-02 19:07](https://github.com/kurochan001/kirimasim-tests/actions/runs/46917455636) | [`2400911`](https://github.com/kurochan001/kirimasim-tests/commit/240091193208c0bbe5d44ea88bb5fd129d061d12) | 23066 | 12337 (+20 −0) `14.0 devel f8b324c` | 11696 (+96 −1) `5.055 devel 7d52d0d` | 18026 (+885 −0) `5ff8a0ed5` | 19381 (+35 −4) `58d74fe4e` | 22738 (+97 −0) `private build 6fb5a810a85b` |
| [2026-12-01 11:57](https://github.com/kurochan001/kirimasim-tests/actions/runs/46612025542) | [`974102c`](https://github.com/kurochan001/kirimasim-tests/commit/974102c4aa2ee6ab28802d19aea24a26913f2c3b) | 23042 | 12322 | 11607 `5.055 devel e1f0587` | 17151 | 19360 (+4 −1) `c5472293f` | 22651 (+4 −1) `private build 76eee0624130` |
| [2026-12-01 09:08](https://github.com/kurochan001/kirimasim-tests/actions/runs/46580445080) | [`974102c`](https://github.com/kurochan001/kirimasim-tests/commit/974102c4aa2ee6ab28802d19aea24a26913f2c3b) | 23042 | 12322 (+10 −0) `14.0 devel 837b0c0` | 11607 (+1771 −0) `5.055 devel b90547e` | 17151 (+15 −0) `5ae300994` | 19357 (+130 −1) `8f078873e` | 22648 (+6091 −40) `private build c8db9a021ea7` |
| [2026-11-30 04:28](https://github.com/kurochan001/kirimasim-tests/actions/runs/46335029409) | [`06bd12b`](https://github.com/kurochan001/kirimasim-tests/commit/06bd12b50ff46439f4919ff42128515afd7c9b40) | 23028 | 12312 (+1334 −0) `14.0 devel d83e608` | — | 17136 (+2756 −0) `4f29ce63f` | 19228 (+4532 −0) | — |
| [2026-11-29 06:49](https://github.com/kurochan001/kirimasim-tests/actions/runs/46207649437) | [`5c7536c`](https://github.com/kurochan001/kirimasim-tests/commit/5c7536c02631eb065fa8f6ceed329aed33a249c7) | 18188 | 10978 (+412 −0) `14.0 devel a2f4a3a` | 9836 (+421 −0) `5.055 devel 664f884` | 14380 (+906 −1) `1c4a60c23` | 14696 (+814 −0) `8984c1560` | — |
| [2026-11-28 04:02](https://github.com/kurochan001/kirimasim-tests/actions/runs/46096069152) | [`1fca5f3`](https://github.com/kurochan001/kirimasim-tests/commit/1fca5f36c37be669d42975bbd9fea38de70e5e16) | 17164 | 10566 (+12 −0) | 9415 (+22 −0) `5.055 devel f56b100` | 13475 (+11 −0) `9f825f60b` | — | — |
| [2026-11-27 05:02](https://github.com/kurochan001/kirimasim-tests/actions/runs/45927477463) | [`fcaeb42`](https://github.com/kurochan001/kirimasim-tests/commit/fcaeb425934d56b79c76332d8dc15c3a9092afa9) | 17120 | 10554 | 9393 (+6 −0) `5.055 devel 43872a4` | 13464 `b1ad0cb96` | — | — |
| [2026-11-26 06:35](https://github.com/kurochan001/kirimasim-tests/actions/runs/45741415976) | [`3cf9bee`](https://github.com/kurochan001/kirimasim-tests/commit/3cf9bee18ef7b1b3794016cd528cfbb774a2d0fc) | 17114 | 10554 (+88 −0) `14.0 devel 24acba1` | 9387 (+97 −0) `5.055 devel f01db86` | 13464 (+96 −0) `8a20a6d93` | 13882 (+139 −0) `d55cec646` | 16597 (+180 −2) `private build ca9735e98154` |
| [2026-11-25 05:36](https://github.com/kurochan001/kirimasim-tests/actions/runs/45537366608) | [`f029182`](https://github.com/kurochan001/kirimasim-tests/commit/f029182b31bfe8fded04eeb649f19517d988ca97) | 16877 | 10466 (+115 −0) `14.0 devel 3f05f92` | 9290 (+115 −0) `5.055 devel 342ca8e` | 13368 (+188 −0) `a50ec73c3` | 13743 (+246 −0) `b1666593b` | 16419 (+318 −1) `private build a4db8bcf783c` |
| [2026-11-24 07:22](https://github.com/kurochan001/kirimasim-tests/actions/runs/45325586796) | [`cbbd51a`](https://github.com/kurochan001/kirimasim-tests/commit/cbbd51a3258858ad65d0759ba41cb7d4b44fd540) | 16371 | 10351 (+24 −0) `14.0 devel addeab3` | 9175 (+31 −0) `5.055 devel 9dee5c5` | 13180 (+20 −0) `e93839fdc` | 13497 (+31 −0) `3a8b6c77f` | 16102 (+32 −1) `private build ddc1a7154d2d` |
| [2026-11-23 04:25](https://github.com/kurochan001/kirimasim-tests/actions/runs/45088300638) | [`c317984`](https://github.com/kurochan001/kirimasim-tests/commit/c3179844ed6b0dcb893e4e3f3f5aa45044560de5) | 16338 | 10327 (+6 −1) `14.0 devel 8a4ce42` | 9144 `5.055 devel a53cbcd` | 13160 `1d2cac97a` | 13466 (+8 −4) `12bffd35e` | 16071 (+24 −0) `private build d495d11ae498` |
| [2026-11-22 03:51](https://github.com/kurochan001/kirimasim-tests/actions/runs/44963740828) | [`8569148`](https://github.com/kurochan001/kirimasim-tests/commit/8569148236db9a89e43ebd5bd56fa5ffe904aaf1) | 16338 | 10322 `14.0 devel a225510` | 9144 `5.055 devel 005ee50` | 13160 (+17 −0) `ad004a67d` | 13462 (+19 −1) `387248dcd` | 16047 (+3 −0) `private build 1663bc821744` |
| [2026-11-21 05:35](https://github.com/kurochan001/kirimasim-tests/actions/runs/44846517415) | [`82b5713`](https://github.com/kurochan001/kirimasim-tests/commit/82b5713ffacca6048e89ffac200dd42bcca8e93a) | 16338 | 10322 (+13 −4) `14.0 devel c20d73f` | 9144 (+16 −0) `5.055 devel 9b3b1d9` | 13143 (+22 −0) `256839f71` | 13444 (+50 −0) `e17c9a53c` | 16044 (+34 −3) `private build dbabb459b24a` |
| [2026-11-20 06:49](https://github.com/kurochan001/kirimasim-tests/actions/runs/44656954132) | [`7e233e9`](https://github.com/kurochan001/kirimasim-tests/commit/7e233e9afefc1a6e975ef85ed0ea7cffddb158de) | 16298 | 10313 (+42 −3) `14.0 devel befc352` | 9128 | 13121 | 13394 | 16013 |
| [2026-11-20 06:26](https://github.com/kurochan001/kirimasim-tests/actions/runs/44656954132) | [`7e233e9`](https://github.com/kurochan001/kirimasim-tests/commit/7e233e9afefc1a6e975ef85ed0ea7cffddb158de) | 16298 | — | 9128 `5.055 devel 53a7271` | 13121 | 13394 | 16013 (+5 −0) `private build da2a4afe0dc9` |
| [2026-11-20 04:35](https://github.com/kurochan001/kirimasim-tests/actions/runs/44652861270) | [`3be3ed0`](https://github.com/kurochan001/kirimasim-tests/commit/3be3ed023e92bd9d8bd8c28f3aaa29cda54acc4d) | 16291 | 10274 (+10 −0) | 9128 (+8 −0) `5.055 devel 8dfa22d` | 13121 (+9 −0) `cb97fc93b` | 13394 (+10 −0) | 16008 (+20 −1) `private build 8afc1893d8a1` |
| [2026-11-20 01:21](https://github.com/kurochan001/kirimasim-tests/actions/runs/44631823505) | [`03b2e10`](https://github.com/kurochan001/kirimasim-tests/commit/03b2e107c60de3163952376dc1c1944f9d95f781) | 16271 | 10264 (+14 −0) `14.0 devel c717fc3` | 9120 (+11 −0) `5.055 devel 3bdc686` | 13112 (+16 −0) | 13384 (+1849 −0) `9a9813a48` | 15989 (+341 −0) `private build d72b3e26ad6a` |
| [2026-11-19 20:50](https://github.com/kurochan001/kirimasim-tests/actions/runs/44540686011) | [`68ce2bc`](https://github.com/kurochan001/kirimasim-tests/commit/68ce2bc2a458f118cae0e4e65f1e042c3b90aa6e) | 16244 | 10250 (+1466 −1) `14.0 devel 6550412` | 9109 (+830 −0) `5.055 devel 464643f` | 13096 (+1886 −0) `bd81035d9` | — | 15648 (+2361 −12) `private build 0b90acaa7ed6` |
| [2026-11-19 06:47](https://github.com/kurochan001/kirimasim-tests/actions/runs/44435742536) | [`a00ad6a`](https://github.com/kurochan001/kirimasim-tests/commit/a00ad6ad86a9a6da1bb76e7622969c35057e14b9) | 14310 | 8785 (+129 −1) `14.0 devel cf020c5` | 8279 (+324 −0) `5.055 devel b3694de` | 11210 (+314 −0) `a6222f065` | 11535 (+311 −0) `f164508a8` | — |
| [2026-11-18 05:07](https://github.com/kurochan001/kirimasim-tests/actions/runs/44217725110) | [`befffe9`](https://github.com/kurochan001/kirimasim-tests/commit/befffe9069ef17894f2559328d1b8494732917d3) | 13842 | 8657 (+3 −0) `14.0 devel ec433ed` | 7955 `5.055 devel 4c85863` | 10896 `441dddbd0` | 11224 | 13299 (+1 −0) `private build 15d7fdeeb7d9` |
| [2026-11-17 08:08](https://github.com/kurochan001/kirimasim-tests/actions/runs/44003441634) | [`77dc1f7`](https://github.com/kurochan001/kirimasim-tests/commit/77dc1f7657aab90277f65cb008524ef7bd9ae323) | 13842 | 8654 (+72 −2) `14.0 devel 98bdb3a` | 7955 (+18 −0) `5.055 devel 2d6aba6` | 10896 (+42 −0) `26f359bcd` | 11224 (+43 −0) `5d2288cdc` | 13298 (+98 −3) `private build 5a7fd8588bb0` |
| [2026-11-16 05:12](https://github.com/kurochan001/kirimasim-tests/actions/runs/43774666796) | [`9f9121f`](https://github.com/kurochan001/kirimasim-tests/commit/9f9121f0a5290dd2f2fdf1def77df5dded32ad9a) | 13800 | 8584 (+1007 −5) `14.0 devel 32d891a` | 7937 (+986 −0) `5.055 devel 1e30e73` | 10854 (+1106 −0) `c152d237a` | 11181 (+1120 −0) `05225260a` | 13203 (+1423 −8) `private build c82f33747734` |
| [2026-11-15 06:20](https://github.com/kurochan001/kirimasim-tests/actions/runs/43651437455) | [`ed5ded9`](https://github.com/kurochan001/kirimasim-tests/commit/ed5ded9a0130470fb1e36fa46a9094a3326b0ad6) | 12630 | 7582 (+166 −4) `14.0 devel 77bb46f` | 6951 (+108 −0) `5.055 devel 9fc843a` | 9748 (+174 −0) `c3571569b` | 10061 (+193 −0) | — |
| [2026-11-14 07:31](https://github.com/kurochan001/kirimasim-tests/actions/runs/43533749064) | [`aef04b9`](https://github.com/kurochan001/kirimasim-tests/commit/aef04b93c6ebe776c598f3a40474eeea1e88dfec) | 12344 | 7420 (+53 −0) `14.0 devel 27a70c8` | 6843 (+40 −1) `5.055 devel afacb7a` | 9574 (+82 −0) `c093a2a97` | 9868 (+76 −0) `2f842a92f` | 11788 (+132 −2) `private build 17224fd34b2f` |
| [2026-11-13 06:56](https://github.com/kurochan001/kirimasim-tests/actions/runs/43338039082) | [`67d26cf`](https://github.com/kurochan001/kirimasim-tests/commit/67d26cfdbe3799438b00a2117c56689b0be5f446) | 12272 | 7367 (+7 −0) `14.0 devel c489c3a` | 6804 (+6 −13) `5.055 devel ab558b4` | 9492 (+15 −0) `614332613` | 9792 (+7 −0) | 11658 (+7 −3) `private build ace38e2ddc53` |
| [2026-11-12 08:32](https://github.com/kurochan001/kirimasim-tests/actions/runs/43135452856) | [`68f5ecc`](https://github.com/kurochan001/kirimasim-tests/commit/68f5ecc7507d6157f7944b48aa50c61fcc6fa2e1) | 12262 | 7360 (+17 −0) `14.0 devel 3c970ad` | 6811 (+11 −0) `5.055 devel 12ce860` | 9477 (+17 −0) `cae3134e4` | 9785 (+49 −1) `0d94fc7d2` | 11654 (+46 −1) `private build 909f828b22b0` |
| [2026-11-11 07:32](https://github.com/kurochan001/kirimasim-tests/actions/runs/42928672063) | [`a155aec`](https://github.com/kurochan001/kirimasim-tests/commit/a155aec8d7a87178f5abfa352286105aa5afbb58) | 12268 | 7362 (+1 −1) `14.0 devel bd5af29` | 6813 (+3 −0) `5.055 devel 18c1650` | 9479 | 9759 | 11638 (+2 −3) `private build 8d5097472bdb` |
| [2026-11-10 11:08](https://github.com/kurochan001/kirimasim-tests/actions/runs/42741584464) | [`a155aec`](https://github.com/kurochan001/kirimasim-tests/commit/a155aec8d7a87178f5abfa352286105aa5afbb58) | 12268 | 7362 (+33 −0) | 6810 (+45 −0) `5.055 devel 4ab62c3` | 9479 (+62 −0) `7de185f77` | 9759 (+85 −0) `eaaea0380` | 11639 (+407 −0) `private build edda91f4108d` |
| [2026-11-09 06:18](https://github.com/kurochan001/kirimasim-tests/actions/runs/42532762726) | [`9eab9bf`](https://github.com/kurochan001/kirimasim-tests/commit/9eab9bf2f4316112651e9637bcb03fe555016b95) | 12165 | 7329 (+23 −0) `14.0 devel 3e2189b` | 6765 (+2 −2) `5.055 devel 448e1ab` | 9417 `82b300377` | — | 11232 (+11 −1) `private build b0ba803c6b49` |

## Files

- `history.json`: one entry per run, with the counts of each simulator by status and by chapter, and the tests whose result changed.
- `latest/<simulator>.json`: the result of every test in the latest run of each simulator, which the next run is compared with.
- `latest/previous/<simulator>.json`: the run before the latest one, which a rerun of the latest run is compared with.
- `charts/*.svg`: the charts above.
