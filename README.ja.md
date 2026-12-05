# kirimasim-tests の夜間実行結果

[English](README.md) / [日本語](README.ja.md)

[kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) の[夜間ワークフロー](https://github.com/kurochan001/kirimasim-tests/actions/workflows/nightly.yml)がこのブランチを更新します。毎晩、main ブランチのシミュレーションテストを各シミュレータで実行し、結果を `history.json` に追加して、以下の図を生成します。スイート総数には形式検証専用テストも含みます。各シミュレータの行はシミュレーションテストの集計です。ローカル実行の結果も取り込むことができ、`local` と表示します。出力と指定された検査が期待結果に一致する場合、または不正な設計が必要な診断付きで拒否される場合に、テストを「一致」と数えます。各ステータスの意味はスイートの README を参照してください。

最新の実行: 2026-12-05 02:33 UTC、スイートのコミット [`473402c`](https://github.com/kurochan001/kirimasim-tests/commit/473402c9d4a9791a2888f7ec05a9d0031b5f686f)、テスト23062件、[ワークフロー実行](https://github.com/kurochan001/kirimasim-tests/actions/runs/47454250154)。

## シミュレータごとの最新結果

各行と章別表の各列には、そのシミュレータの最新の実行記録を使います。実行日時、スイートのコミット、テスト数は異なる場合があります。古い結果の日時はそのまま保持し、最新の実行に含まれる結果としては扱いません。

緑のworkflowは全テストの合格を意味しません。[Nightlyが緑でもDifferが残る理由](https://github.com/kurochan001/kirimasim-tests/blob/473402c9d4a9791a2888f7ec05a9d0031b5f686f/docs/faq.md#q11-why-can-nightly-be-green-with-differ-results)と、[区分・個別テストの確認先](https://github.com/kurochan001/kirimasim-tests/blob/473402c9d4a9791a2888f7ec05a9d0031b5f686f/docs/faq.md#q9-what-do-match-differ-known-difference-and-unsupported-mean)を読んでから件数を比較してください。

| シミュレータ | バージョン | 実行 (UTC) | スイート | 取り込み元 | 一致 (pass) | 不一致 (fail) | 既知の差異 (known) | 未対応 (unsupported) |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| Icarus Verilog | Icarus Verilog version 14.0 (devel) (s20260301-1380-gb2ec1b4e) | 2026-12-05 02:33 | [`473402c`](https://github.com/kurochan001/kirimasim-tests/commit/473402c9d4a9791a2888f7ec05a9d0031b5f686f) | nightly | 12355 (54.2%) | 21 | 10417 | 0 |
| Verilator | Verilator 5.055 devel rev v5.054-531-gd246a9d5 | 2026-12-05 02:33 | [`473402c`](https://github.com/kurochan001/kirimasim-tests/commit/473402c9d4a9791a2888f7ec05a9d0031b5f686f) | nightly | 11704 (51.3%) | 29 | 11060 | 0 |
| kirimasim | kirimasim 0.4.1 (commit e7ed320fb05a), built with GNU 13.3.0 | 2026-12-05 02:33 | [`473402c`](https://github.com/kurochan001/kirimasim-tests/commit/473402c9d4a9791a2888f7ec05a9d0031b5f686f) | nightly | 18457 (81.0%) | 221 | 1 | 4114 |
| Lyra | Lyra (commit e3ccc7d10c7a) | 2026-12-05 02:33 | [`473402c`](https://github.com/kurochan001/kirimasim-tests/commit/473402c9d4a9791a2888f7ec05a9d0031b5f686f) | nightly | 19389 (85.1%) | 1194 | 0 | 2210 |
| Ghost | private build 932d5087f19e | 2026-12-05 02:33 | [`473402c`](https://github.com/kurochan001/kirimasim-tests/commit/473402c9d4a9791a2888f7ec05a9d0031b5f686f) | nightly | 22763 (99.9%) | 3 | 0 | 27 |

Ghost は正式公開前に参加している匿名のシミュレータです。現在公開しているのはテスト結果のみです。名称、ソースコード、ビルドログは非公開で、ビルドIDには実行ファイルのハッシュを使用します。

![期待結果に一致するテスト数](charts/overview.ja.svg?v=20261205T023354)

![一致したテストの割合](charts/rate.ja.svg?v=20261205T023354)

## 最新の実行での変化

同じシミュレータの前回実行では一致せず今回は一致したテストと、前回は一致したものの今回は一致しなくなったテストです。スイートに追加されたテストの件数は上の表に示します。

### Icarus Verilog

新たに一致（24件）: `ch20/test_finish_diagnostic_two_reports_time_location_memory_and_cpu`, `ch21/test_vcd_dumpvars_selects_single_bit_with_nonzero_vector_indices`, `ch25/test_illegal_continuous_drive_through_virtual_interface`, `ch25/test_illegal_virtual_interface_assigned_integer`, `ch25/test_illegal_virtual_interface_assigned_other_interface`, `ch25/test_illegal_virtual_interface_compared_other_interface`, `ch25/test_illegal_virtual_interface_component_in_continuous_assign`, `ch25/test_illegal_virtual_interface_procedural_net_write`, `ch25/test_illegal_virtual_interface_relational_operator`, `ch25/test_sv_virtual_if`, `ch25/test_virtual_interface`, `ch25/test_virtual_interface_2`, `ch25/test_virtual_interface_handle_rebinding_in_procedural_block_bodies`, `ch25/test_virtual_interface_null`, `ch25/test_virtual_interface_null_component_access_fatal`, `ch25/test_virtual_interface_signal_access`, `ch25/test_virtual_intf_edge_cases`, `gen/ch25/test_gen_cross_vif_class_1_bit_full_a_shallow_copy_method`, `gen/ch25/test_gen_cross_vif_class_1_bit_full_b_alias_source_property`, `gen/ch25/test_gen_cross_vif_class_1_logic_full_a_alias_source_property`, `gen/ch25/test_gen_cross_vif_class_33_bit_full_a_shallow_source_method`, `gen/ch25/test_gen_cross_vif_class_33_bit_full_b_alias_copy_property`, `gen/ch25/test_gen_cross_vif_class_8_bit_full_a_shallow_copy_property`, `gen/ch25/test_gen_cross_vif_class_8_logic_full_a_alias_source_property`

一致しなくなったテスト（5件）:

- `ch25/test_illegal_virtual_interface_as_union_member`: 既知の差異 (known) — no error matches 'test_illegal_virtual_interface_as_union_member\\.sv:33:'
- `ch25/test_illegal_virtual_interface_with_interface_port`: 既知の差異 (known) — the design was accepted, but it is illegal
- `ch25/test_illegal_virtual_interface_with_outside_reference`: 既知の差異 (known) — the design was accepted, but it is illegal
- `ch6/test_illegal_continuous_assign_reads_dynamic_element`: 既知の差異 (known) — no error matches 'test_illegal_continuous_assign_reads_dynamic_element\\.sv:23:'; the first is: 1 error(s) during elaboration.
- `ch6/test_illegal_continuous_assign_reads_queue_element`: 既知の差異 (known) — no error matches 'test_illegal_continuous_assign_reads_queue_element\\.sv:26:'; the first is: 1 error(s) during elaboration.

### Verilator

新たに一致（12件）: `gen/ch11/test_gen_cross_index_w129_z_a_b_u_before_known`, `gen/ch11/test_gen_cross_index_w65_n_a_b_s_before_known`, `gen/ch13/test_gen_array_ref_dynamic_equal_assignment_w1_signed`, `gen/ch13/test_gen_array_ref_dynamic_equal_assignment_w1_unsigned`, `gen/ch13/test_gen_array_ref_dynamic_equal_assignment_w32_signed`, `gen/ch13/test_gen_array_ref_dynamic_equal_assignment_w32_unsigned`, `gen/ch13/test_gen_array_ref_dynamic_equal_assignment_w33_signed`, `gen/ch13/test_gen_array_ref_dynamic_equal_assignment_w33_unsigned`, `gen/ch13/test_gen_array_ref_dynamic_equal_assignment_w8_signed`, `gen/ch13/test_gen_array_ref_dynamic_equal_assignment_w8_unsigned`, `gen/ch7/test_gen_cross_qref_w32_b_u_l_copy_known`, `gen/ch7/test_gen_cross_qref_w33_b_t_m_copy_known`

一致しなくなったテスト（9件）:

- `ch6/test_illegal_parameter_from_specparam`: 不一致 (fail) — the design was accepted, but it is illegal
- `gen/ch13/test_gen_array_ref_dynamic_delete_recreate_w1_signed`: 既知の差異 (known) — output differs: line 12 is 'inside item[1]=0', expected 'inside item[1]=1'
- `gen/ch13/test_gen_array_ref_dynamic_delete_recreate_w1_unsigned`: 既知の差異 (known) — output differs: line 12 is 'inside item[1]=0', expected 'inside item[1]=1'
- `gen/ch13/test_gen_array_ref_dynamic_delete_recreate_w32_signed`: 既知の差異 (known) — output differs: line 12 is 'inside item[1]=10101010101010101010101010101010', expected 'inside item[1]=01010101010101010101010101010101'
- `gen/ch13/test_gen_array_ref_dynamic_delete_recreate_w32_unsigned`: 既知の差異 (known) — output differs: line 12 is 'inside item[1]=10101010101010101010101010101010', expected 'inside item[1]=01010101010101010101010101010101'
- `gen/ch13/test_gen_array_ref_dynamic_delete_recreate_w33_signed`: 既知の差異 (known) — output differs: line 12 is 'inside item[1]=010101010101010101010101010101010', expected 'inside item[1]=101010101010101010101010101010101'
- `gen/ch13/test_gen_array_ref_dynamic_delete_recreate_w33_unsigned`: 既知の差異 (known) — output differs: line 12 is 'inside item[1]=010101010101010101010101010101010', expected 'inside item[1]=101010101010101010101010101010101'
- `gen/ch13/test_gen_array_ref_dynamic_delete_recreate_w8_signed`: 既知の差異 (known) — output differs: line 12 is 'inside item[1]=10101010', expected 'inside item[1]=01010101'
- `gen/ch13/test_gen_array_ref_dynamic_delete_recreate_w8_unsigned`: 既知の差異 (known) — output differs: line 12 is 'inside item[1]=10101010', expected 'inside item[1]=01010101'

### kirimasim

新たに一致（296件）: `ch12/test_case_qualifier_report_respects_assertcontrol`, `ch12/test_unique_if_report_deferred_and_matured_in_observed`, `ch15/test_semaphore_get_negative_count_error`, `ch15/test_semaphore_put_negative_count_error`, `ch16/test_A_extra_repetitions`, `ch16/test_A_extra_throughout`, `ch16/test_a2_10_assertion_variable_and_sequence_atom`, `ch16/test_assertion_clock_multiple_transitions_observation`, `ch16/test_assertion_clock_sampled_value`, `ch16/test_assertion_kinds_checked_covered_restricted`, `ch16/test_assertions_in_interface_and_program`, `ch16/test_assume_property_actions`, `ch16/test_ch16_edge_instance_flow`, `ch16/test_ch16_sim_declaration_inert`, `ch16/test_ch16_sim_glitch_free`, `ch16/test_ch16_sim_prop_inherited_always`, `ch16/test_ch16_sim_prop_inherited_case`, `ch16/test_ch16_sim_prop_inherited_conditional`, `ch16/test_ch16_sim_prop_inherited_eventually`, `ch16/test_ch16_sim_reported_interval`, `ch16/test_comb_assert_binary_ops`, `ch16/test_concurrent_assert_actions`, `ch16/test_cover_disable_iff`, `ch16/test_cover_pass_statements`, `ch16/test_cover_property_restrict`, `ch16/test_cover_property_sequence_counters`, `ch16/test_default_disable_iff`, `ch16/test_default_disable_iff_nested_module`, `ch16/test_default_disable_iff_scopes`, `ch16/test_disable_iff_attempt_interval`, `ch16/test_first_match_antecedent`, `ch16/test_followed_by_dual_forms`, `ch16/test_followed_by_existential`, `ch16/test_immediate_assertion_default_error`, `ch16/test_immediate_assertion_statement_places`, `ch16/test_nonoverlapped_implication_expansion`, `ch16/test_nonvacuous_always_eventually`, `ch16/test_nonvacuous_evaluation_forms`, `ch16/test_nonvacuous_followed_by_nexttime`, `ch16/test_nonvacuous_if_nonoverlap_instance_disable`, `ch16/test_nonvacuous_property_case`, `ch16/test_nonvacuous_sequence_strong_weak`, `ch16/test_nonvacuous_until_forms`, `ch16/test_past_deep_history`, `ch16/test_property_always_ranges`, `ch16/test_property_argument_lists_named_only_and_property_actual`, `ch16/test_property_binary_operator_forms`, `ch16/test_property_expression_operands_bind_first`, `ch16/test_property_if_case_forms`, `ch16/test_property_if_else_case`, `ch16/test_property_implication_operator_forms`, `ch16/test_property_implies_iff_followed_by`, `ch16/test_property_negation_of_instances`, `ch16/test_property_nested_if_case`, `ch16/test_property_nexttime_eventually`, `ch16/test_property_not_or_and`, `ch16/test_property_operator_precedence_temporal`, `ch16/test_property_strong_unbounded_operators`, `ch16/test_property_temporal_operator_forms`, `ch16/test_property_until`, `ch16/test_property_until_strong_forms`, `ch16/test_rose_fell_lsb_four_state`, `ch16/test_sampled_in_action_block`, `ch16/test_sampled_value_functions_with_clocking_event`, `ch16/test_sampled_without_clocking_event`, `ch16/test_sequence_consecutive_repetition`, `ch16/test_sequence_default_actuals_and_name_scopes`, `ch16/test_sequence_empty_match_concatenation`, `ch16/test_sequence_empty_match_fusion`, `ch16/test_sequence_expression_forms_and_match_items`, `ch16/test_sequence_formal_arguments_substitution`, `ch16/test_sequence_goto_nonconsecutive`, `ch16/test_sequence_instance_vs_triggered`, `ch16/test_sequence_intersect_within_precedence`, `ch16/test_sequence_linear_and_ranges`, `ch16/test_sequence_local_formal_assignment`, `ch16/test_sequence_local_variable_initialization`, `ch16/test_sequence_local_variables`, `ch16/test_sequence_match_search_and_extension`, `ch16/test_sequence_operator_and_delay_forms`, `ch16/test_sequence_operator_precedence`, `ch16/test_sequence_operator_precedence_table`, `ch16/test_sequence_or_and_local_flow`, `ch16/test_sequence_ports_and_instances`, `ch16/test_sequence_precedence_repetition_within`, `ch16/test_sequence_repetition_and_concat_precedence`, `ch16/test_sequence_repetition_and_delay_shorthands`, `ch16/test_sequence_throughout_within`, `ch16/test_sequence_throughout_within_expansions`, `ch16/test_sequence_triggered_replaces_ended`, `ch16/test_static_assertions_start_every_tick`, `ch16/test_strong_weak_first_match_same_truth`, `ch16/test_sva_property_grammar_forms`, `ch16/test_sva_satisfaction_fail_strong`, `ch16/test_value_change_first_tick`, `ch16/test_value_change_functions_on_vectors`, `ch16/test_zero_repetition_no_sample`, `ch18/test_constraint_guard_null`, `ch18/test_constraint_unique`, `ch18/test_illegal_solve_before_circular`、ほか196件

### Lyra

新たに一致（2件）: `ch20/test_finish_diagnostic_two_reports_time_location_memory_and_cpu`, `ch21/test_vcd_dumpvars_selects_single_bit_with_nonzero_vector_indices`

### Ghost

新たに一致（22件）: `ch20/test_finish_diagnostic_two_reports_time_location_memory_and_cpu`, `ch21/test_vcd_dumpvars_selects_single_bit_with_nonzero_vector_indices`, `ch25/test_virtual_interface_handle_rebinding_in_procedural_block_bodies`, `ch31/test_inconsistent_negative_limits_clear_numerically_smallest_limit`, `ch31/test_inconsistent_negative_timing_recalculates_after_each_relaxation`, `ch31/test_negative_recrem_delayed_condition_roles`, `ch31/test_negative_setup_shift_clamps_adjusted_hold_and_warns`, `ch31/test_negative_setuphold_delayed_condition_roles`, `ch31/test_negative_setuphold_explicit_and_implicit_latches`, `ch31/test_negative_setuphold_has_exclusive_window_endpoints`, `ch31/test_negative_setuphold_notifier_tracks_repeated_delayed_edges`, `ch31/test_negative_timing_adjusts_all_check_categories`, `ch31/test_negative_timing_condition_compares_undelayed_input_at_delayed_edge`, `ch31/test_negative_timing_copies_align_setup_and_hold`, `ch31/test_negative_timing_notifiers_follow_delayed_violating_edges`, `ch31/test_recrem_negative_limits_apply_timestamp_and_timecheck_conditions`, `ch31/test_setuphold_and_recrem_shift_the_same_violation_window`, `ch31/test_setuphold_negative_limits_event_roles_and_conditions`, `ch31/test_setuphold_uses_explicit_delayed_reference_for_both_checks`, `ch31/test_skew_checks_use_undelayed_timing_inputs`, `ch31/test_specify_output_waits_for_longer_negative_timing_delay`, `ch31/test_timing_condition_can_use_explicit_delayed_reference_value`

## 章別の結果

各セルは一致数／結果登録数で、known・unsupportedも分母に含みます。[8/10の具体例](https://github.com/kurochan001/kirimasim-tests/blob/473402c9d4a9791a2888f7ec05a9d0031b5f686f/docs/faq.md#q12-what-percentage-does-by-chapter-show)と、[要求カバレッジとの違い](https://github.com/kurochan001/kirimasim-tests/blob/473402c9d4a9791a2888f7ec05a9d0031b5f686f/docs/faq.md#q15-is-the-nightly-match-rate-requirement-coverage)を確認してください。

![章別の一致テスト数](charts/chapters.ja.svg?v=20261205T023354)

## シミュレータごとの推移

![Icarus Verilog：ステータス別の結果](charts/status-icarus.ja.svg?v=20261205T023354)

![Verilator：ステータス別の結果](charts/status-verilator.ja.svg?v=20261205T023354)

![kirimasim：ステータス別の結果](charts/status-kirimasim.ja.svg?v=20261205T023354)

![Lyra：ステータス別の結果](charts/status-lyra.ja.svg?v=20261205T023354)

![Ghost：ステータス別の結果](charts/status-ghost.ja.svg?v=20261205T023354)

## 最近の実行

各シミュレータの一致したテスト数と、その前回実行からの増減です。バージョンは変更されたときに表示します。

| 実行 (UTC) | スイート | テスト数 | Icarus Verilog | Verilator | kirimasim | Lyra | Ghost |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [2026-12-05 02:33](https://github.com/kurochan001/kirimasim-tests/actions/runs/47454250154) | [`473402c`](https://github.com/kurochan001/kirimasim-tests/commit/473402c9d4a9791a2888f7ec05a9d0031b5f686f) | 23062 | 12355 (+25 −5) `14.0 devel b2ec1b4` | 11704 (+12 −9) `5.055 devel d246a9d` | 18457 (+297 −0) `e7ed320fb` | 19389 (+3 −0) `e3ccc7d10` | 22763 (+24 −0) `private build 932d5087f19e` |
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

## ファイル

- `history.json`: 実行ごとに1件の記録。各シミュレータのステータス別・章別の件数と、結果が変わったテストを保存します。
- `latest/<simulator>.json`: 各シミュレータの最新実行における全テストの結果。次回実行の比較元になります。
- `latest/previous/<simulator>.json`: 最新の1つ前の実行。最新の実行を再実行したときの比較元になります。
- `charts/*.svg`: 上記の図。日本語版は `.ja.svg`、英語版は `.svg` です。
