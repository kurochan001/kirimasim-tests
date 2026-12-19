# kirimasim-tests の夜間実行結果

[English](README.md) / [日本語](README.ja.md)

[kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) の[夜間ワークフロー](https://github.com/kurochan001/kirimasim-tests/actions/workflows/nightly.yml)がこのブランチを更新します。毎晩、main ブランチのシミュレーションテストを各シミュレータで実行し、結果を `history.json` に追加して、以下の図を生成します。スイート総数には形式検証専用テストも含みます。各シミュレータの行はシミュレーションテストの集計です。ローカル実行の結果も取り込むことができ、`local` と表示します。出力と指定された検査が期待結果に一致する場合、または不正な設計が必要な診断付きで拒否される場合に、テストを「一致」と数えます。各ステータスの意味はスイートの README を参照してください。

最新の実行: 2026-12-19 00:19 UTC、スイートのコミット [`c4e6f66`](https://github.com/kurochan001/kirimasim-tests/commit/c4e6f66d788b3581bd983c11c731b50e777d5115)、テスト23135件、[ワークフロー実行](https://github.com/kurochan001/kirimasim-tests/actions/runs/50405477718)。

## シミュレータごとの最新結果

各行と章別表の各列には、そのシミュレータの最新の実行記録を使います。実行日時、スイートのコミット、テスト数は異なる場合があります。古い結果の日時はそのまま保持し、最新の実行に含まれる結果としては扱いません。

緑のworkflowは全テストの合格を意味しません。[Nightlyが緑でもDifferが残る理由](https://github.com/kurochan001/kirimasim-tests/blob/c4e6f66d788b3581bd983c11c731b50e777d5115/docs/faq.md#q11-why-can-nightly-be-green-with-differ-results)と、[区分・個別テストの確認先](https://github.com/kurochan001/kirimasim-tests/blob/c4e6f66d788b3581bd983c11c731b50e777d5115/docs/faq.md#q9-what-do-match-differ-known-difference-and-unsupported-mean)を読んでから件数を比較してください。

| シミュレータ | バージョン | 実行 (UTC) | スイート | 取り込み元 | 一致 (pass) | 不一致 (fail) | 既知の差異 (known) | 未対応 (unsupported) |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| Icarus Verilog | Icarus Verilog version 14.0 (devel) (s20260301-1663-geace79c5) | 2026-12-19 00:19 | [`c4e6f66`](https://github.com/kurochan001/kirimasim-tests/commit/c4e6f66d788b3581bd983c11c731b50e777d5115) | nightly | 12818 (56.1%) | 21 | 10024 | 0 |
| Verilator | Verilator 5.055 devel rev v5.054-663-g3dd6e3d4 | 2026-12-19 00:19 | [`c4e6f66`](https://github.com/kurochan001/kirimasim-tests/commit/c4e6f66d788b3581bd983c11c731b50e777d5115) | nightly | 11851 (51.8%) | 27 | 10985 | 0 |
| kirimasim | kirimasim 0.6.2 (commit 0390527726db), built with GNU 13.3.0 | 2026-12-19 00:19 | [`c4e6f66`](https://github.com/kurochan001/kirimasim-tests/commit/c4e6f66d788b3581bd983c11c731b50e777d5115) | nightly | 19698 (86.2%) | 733 | 1 | 2431 |
| Lyra | Lyra (commit 269630710ebb) | 2026-12-18 04:30 | [`7330ad3`](https://github.com/kurochan001/kirimasim-tests/commit/7330ad3f353d5c266af02c16185d0e93f4a05fbe) | nightly | 19713 (86.2%) | 1046 | 0 | 2104 |
| Ghost | private build 2a2a0f411ffd | 2026-12-19 00:19 | [`c4e6f66`](https://github.com/kurochan001/kirimasim-tests/commit/c4e6f66d788b3581bd983c11c731b50e777d5115) | nightly | 22853 (100.0%) | 7 | 2 | 1 |
| Xezim | xezim version 0.11.7 (commit 0ea8aed6e0cf) | 2026-12-19 00:19 | [`c4e6f66`](https://github.com/kurochan001/kirimasim-tests/commit/c4e6f66d788b3581bd983c11c731b50e777d5115) | nightly | 17270 (75.5%) | 5561 | 0 | 32 |

Ghost：規格の別解釈と一致した 2 件（既知の差異の内数）、他ツール固有で適用対象外の 1 件（未対応の内数）。履歴の総数・分母は維持し、READMEの進捗図では別区分で表示します。

### 規格適合テスト一致率（従来集計とは別）

分母には適用可能な既存テストと独立した scalar/array VPI 検証を含み、規格機能の未対応は除きません。指定された解釈保留テストと他ツール固有 N/A のみ除外します。欠測時は率を表示しません。従来の一致数・率は変更しません。D/O は観測であり規格上の合格ではありません。[解釈台帳](https://github.com/kurochan001/kirimasim-tests/blob/main/coverage/interpretation-splits.json)参照。

| シミュレータ | 規格適合一致 | 不一致 / 既知 / 未対応 / 欠測 | D / O / 異常 / 未対応 / 欠測 | N/A |
| --- | ---: | --- | --- | ---: |
| Icarus Verilog | 12818/22863 (56.1%) | 22 / 10022 / 1 / 0 | 0 / 0 / 1 / 1 / 0 | 0 |
| Verilator | 11851/22862 (51.8%) | 29 / 10982 / 0 / 0 | 0 / 0 / 2 / 0 / 0 | 1 |
| kirimasim | 19698/22862 (86.2%) | 731 / 0 / 2433 / 0 | 0 / 0 / 0 / 2 / 0 | 1 |
| Lyra | 19713/22862 (86.2%) | 1045 / 0 / 2104 / 0 | 0 / 0 / 0 / 2 / 0 | 1 |
| Ghost | 22855/22862 (100.0%) | 7 / 0 / 0 / 0 | 0 / 2 / 0 / 0 / 0 | 1 |
| Xezim | 17270/22862 (75.5%) | 5561 / 0 / 31 / 0 | 0 / 0 / 2 / 0 / 0 | 1 |

D＝関係図に沿う観測、O＝実体の所有関係に沿う観測。個別の判定と指紋は history.json と latest/*.json にあります。

Ghost は正式公開前に参加している匿名のシミュレータです。現在公開しているのはテスト結果のみです。名称、ソースコード、ビルドログは非公開で、ビルドIDには実行ファイルのハッシュを使用します。

![期待結果に一致するテスト数](charts/overview.ja.svg?v=20261219T001922)

![一致したテストの割合](charts/rate.ja.svg?v=20261219T001922)

## 最新の実行での変化

同じシミュレータの前回実行では一致せず今回は一致したテストと、前回は一致したものの今回は一致しなくなったテストです。スイートに追加されたテストの件数は上の表に示します。

### Icarus Verilog

一致しなくなったテスト（1件）:

- `ch38/test_vpi_readonly_callback_rejects_immediate_write`: 既知の差異 (known) — output differs: line 1 is 'write error=0', expected 'write error=1'

### Verilator

新たに一致（26件）: `ch10/test_alias_overlapping_statements_accumulate`, `ch10/test_alias_part_select_and_ports`, `ch10/test_illegal_alias_wand_to_wor`, `ch10/test_unpacked_concat_bounded_queue_overflow`, `ch7/test_bounded_queue_assign_discards_beyond_bound`, `ch7/test_bounded_queue_methods_discard_beyond_bound`, `ch7/test_dynamic_array_and_queue_operations`, `ch7/test_queue_dimension_and_array_operations`, `ch7/test_queue_edge_2`, `ch7/test_queue_refs_outdated_by_bounded_push_and_assignment`, `gen/ch7/test_gen_cross_qref_w129_b_t_l_insert_known`, `gen/ch7/test_gen_cross_qref_w1_b_t_m_concat_known`, `gen/ch7/test_gen_cross_qref_w1_b_t_m_push_back_known`, `gen/ch7/test_gen_cross_qref_w32_b_t_l_concat_known`, `gen/ch7/test_gen_cross_qref_w33_b_t_l_push_back_known`, `gen/ch7/test_gen_cross_qref_w64_b_t_f_insert_known`, `gen/ch7/test_gen_cross_qref_w64_b_t_f_push_front_known`, `gen/ch7/test_gen_cross_qref_w65_l_t_f_concat_known`, `gen/ch7/test_gen_cross_queue_w1_b_u_c2_n2_push_front_known`, `gen/ch7/test_gen_cross_queue_w1_b_u_c3_n3_insert_known`, `gen/ch7/test_gen_cross_queue_w1_b_u_c3_n3_write_end_known`, `gen/ch7/test_gen_cross_queue_w65_b_s_c2_n2_push_back_known`, `gen/ch7/test_gen_queue_hold_33_bounded_insert_1_known`, `gen/ch7/test_gen_queue_hold_33_bounded_insert_2_known`, `gen/ch7/test_gen_queue_hold_8_bounded_insert_1_known`, `gen/ch7/test_gen_queue_hold_8_bounded_insert_2_known`

### kirimasim

新たに一致（524件）: `ch13/test_dpi_import_calls_exported_value`, `ch13/test_implicit_variable_from_each_call_category`, `ch20/test_annex_n_reference_helpers`, `ch21/test_file_binary_mode_matches_host_translation`, `ch21/test_readmemb_stops_after_enum_value_beyond_base_range`, `ch21/test_readmemh_stops_after_enum_value_beyond_base_range`, `ch26/test_package_dpi_and_assertion_items`, `ch27/test_generate_unnamed_block_external_names`, `ch27/test_unnamed_generate_vpi_name_counts_unselected_construct`, `ch27/test_vpi_unnamed_loop_blocks_have_external_indices`, `ch3/test_global_precision_from_timeprecision`, `ch3/test_global_precision_from_timescale`, `ch3/test_global_precision_from_timeunit_slash`, `ch32/test_sdf_scale_type_members`, `ch35/test_35_extra_35_5_1_6_cxx_linkage`, `ch35/test_35_extra_35_5_3_chain_attribute`, `ch35/test_c_identifier_dpi_linkage_names`, `ch35/test_dpi_and_vpi_handles_use_distinct_apis`, `ch35/test_dpi_annex_j_calls_user_built_shared_objects`, `ch35/test_dpi_annex_j_combines_bootstrap_files_and_direct_libraries`, `ch35/test_dpi_annex_j_isolates_versioned_dependencies`, `ch35/test_dpi_annex_j_keeps_multiple_prebuilt_objects_available`, `ch35/test_dpi_annex_j_resolves_roots_and_deduplicates_bootstrap_aliases`, `ch35/test_dpi_bit_elem_vecval_index_forms`, `ch35/test_dpi_bit_scalar_elem_index_forms`, `ch35/test_dpi_black_box_native_equivalence`, `ch35/test_dpi_c_without_deprecated_packed_declarations`, `ch35/test_dpi_call_directions_and_context_chain`, `ch35/test_dpi_caller_info`, `ch35/test_dpi_chandle_foreign_memory`, `ch35/test_dpi_coercion_dual_types_and_qualifiers`, `ch35/test_dpi_context_and_noncontext_access_in_two_instances`, `ch35/test_dpi_context_call_chain`, `ch35/test_dpi_context_chain_escape_observation`, `ch35/test_dpi_context_import_optimization_barrier`, `ch35/test_dpi_context_requires_separate_vpi_activation`, `ch35/test_dpi_context_scope`, `ch35/test_dpi_context_scope_of_declaration`, `ch35/test_dpi_context_scope_switch`, `ch35/test_dpi_context_task_does_not_authorize_noncontext_child_import`, `ch35/test_dpi_cxx_function_and_task_boundaries`, `ch35/test_dpi_cxx_import_handles_local_exception_before_return`, `ch35/test_dpi_declaration_scope_kinds`, `ch35/test_dpi_declaration_site_types`, `ch35/test_dpi_disable_import_task`, `ch35/test_dpi_disabled_import_rejects_second_exported_task`, `ch35/test_dpi_disabled_import_task_cannot_call_another_export`, `ch35/test_dpi_disabled_transfer_values`, `ch35/test_dpi_enum_base_type_representation`, `ch35/test_dpi_export_caller_allocated_arguments`, `ch35/test_dpi_export_function`, `ch35/test_dpi_export_string_directions`, `ch35/test_dpi_export_task_and_result`, `ch35/test_dpi_export_task_c_result`, `ch35/test_dpi_export_task_disable_status`, `ch35/test_dpi_export_task_result`, `ch35/test_dpi_export_task_time`, `ch35/test_dpi_foreign_precondition_observations`, `ch35/test_dpi_formal_integer_logic_time`, `ch35/test_dpi_identical_signature_two_scopes`, `ch35/test_dpi_import_declaration_forms`, `ch35/test_dpi_import_export_forms`, `ch35/test_dpi_import_formal_names_defaults`, `ch35/test_dpi_import_function_zero_time_callers`, `ch35/test_dpi_import_names_and_export_scope`, `ch35/test_dpi_import_output_inout`, `ch35/test_dpi_import_result_logic_shortreal_void`, `ch35/test_dpi_import_result_types_all_small`, `ch35/test_dpi_import_small_types`, `ch35/test_dpi_import_task_consumes_time`, `ch35/test_dpi_import_task_reentrant`, `ch35/test_dpi_import_task_reentrant_wait`, `ch35/test_dpi_import_task_rejects_disable_status_after_normal_return`, `ch35/test_dpi_import_task_rejects_wrong_status_after_disable`, `ch35/test_dpi_import_task_status_matches_normal_and_disabled_exports`, `ch35/test_dpi_import_unit_interface_program`, `ch35/test_dpi_import_unnamed_formal_arguments`, `ch35/test_dpi_import_zero_time`, `ch35/test_dpi_imported_function_cannot_enable_exported_task`, `ch35/test_dpi_imported_function_cannot_enable_untimed_exported_task`, `ch35/test_dpi_input_actual_and_output_values`, `ch35/test_dpi_input_copy_const_and_lifetime`, `ch35/test_dpi_library_keys_isolate_two_instances_in_reverse_order`, `ch35/test_dpi_linkage_names`, `ch35/test_dpi_logic_elem_vecval_index_forms`, `ch35/test_dpi_logic_scalar_elem_index_forms`, `ch35/test_dpi_logic_values`, `ch35/test_dpi_matching_scalar_version_crosses_package_and_module`, `ch35/test_dpi_matching_versions_allow_multiple_aliases_for_one_linkage`, `ch35/test_dpi_memory_ownership_handles`, `ch35/test_dpi_native_types_and_passing`, `ch35/test_dpi_nested_import_function_cannot_enable_export_task`, `ch35/test_dpi_nested_noncontext_call_cannot_inherit_export_permission`, `ch35/test_dpi_one_function_two_imports`, `ch35/test_dpi_open_array`, `ch35/test_dpi_open_array_2d`, `ch35/test_dpi_open_array_actual_sizes`, `ch35/test_dpi_open_array_elem_ptr_bounds`, `ch35/test_dpi_open_array_element_access`, `ch35/test_dpi_open_array_handle_all_directions`、ほか424件

### Ghost

一致しなくなったテスト（3件）:

- `ch19/test_cg_with_construction_freezes_filter`: 不一致 (fail) — output differs
- `ch37/test_vpi_variable_driver_load_arrays`: 不一致 (fail) — output differs (exit 1)
- `ch38/test_vpi_time_callback_rejects_zero_delay_start_after_entering_time_slice`: 不一致 (fail) — output differs

### Xezim

新たに一致（60件）: `ch10/test_nested_default_assignment_pattern`, `ch15/test_mailbox_typeless_try_type_check`, `ch15/test_std_mailbox_default_type_parameter`, `ch16/test_deferred_assertion_action_arguments`, `ch16/test_deferred_assertion_forked_processes`, `ch16/test_deferred_assertion_per_process`, `ch16/test_deferred_immediate_syntax_placement`, `ch16/test_sequence_local_variable_threads_and_merge`, `ch16/test_static_deferred_assertion_always_comb`, `ch19/test_cg_sample_from_contexts`, `ch21/test_display_empty_arguments`, `ch23/test_module_nested_declaration_kinds`, `ch23/test_module_program_and_assertion_items`, `ch24/test_program_port_reactive_variable_and_net`, `ch25/test_broadcast_read_updates_only_addressed_bank`, `ch25/test_interface_abstract_methods_and_broadcast`, `ch28/test_pass_switch_direction_and_control_kinds`, `ch28/test_resistive_pass_switch_reduction_each_level`, `ch28/test_rtran_reduction_table`, `ch28/test_rtranif_control_and_reduction`, `ch32/test_sdf_empty_config_file_annotates_like_an_omitted_one`, `ch32/test_sdf_explicit_arguments_without_config`, `ch32/test_sdf_mtm_and_scale_factors`, `ch32/test_sdf_named_log_has_distinct_entries_for_two_paths`, `ch32/test_sdf_scale_factors`, `ch32/test_sdf_scale_type_members`, `ch37/test_vpi_program_interface_relations`, `ch38/test_vpi_readonly_callback_rejects_immediate_write`, `ch38/test_vpi_time_callback_reentrant_start_stays_before_active_events`, `ch38/test_vpi_time_callback_rejects_zero_delay_start_after_entering_time_slice`, `ch4/test_program_renba_after_zero_delay`, `ch4/test_sched_deferred_action_arguments`, `ch5/test_system_call_argument_forms`, `ch7/test_dynamic_array_new_forms_order_and_size`, `gen/ch13/test_gen_cross_deferarg_129_signed_constref_same_task_final_nba`, `gen/ch13/test_gen_cross_deferarg_129_unsigned_constref_same_function_observed_blocking`, `gen/ch13/test_gen_cross_deferarg_1_unsigned_constref_same_function_final_blocking`, `gen/ch13/test_gen_cross_deferarg_1_unsigned_constref_same_function_observed_nba`, `gen/ch13/test_gen_cross_deferarg_32_signed_constref_same_task_observed_blocking`, `gen/ch13/test_gen_cross_deferarg_32_unsigned_constref_same_function_final_blocking`, `gen/ch13/test_gen_cross_deferarg_33_unsigned_constref_same_function_final_blocking`, `gen/ch13/test_gen_cross_deferarg_33_unsigned_constref_same_function_observed_blocking`, `gen/ch13/test_gen_cross_deferarg_64_unsigned_constref_same_function_final_blocking`, `gen/ch13/test_gen_cross_deferarg_64_unsigned_constref_same_function_observed_blocking`, `gen/ch13/test_gen_cross_deferarg_65_unsigned_constref_same_function_final_blocking`, `gen/ch13/test_gen_cross_deferarg_65_unsigned_constref_same_task_observed_blocking`, `gen/ch16/test_gen_cross_deferdis_assertion_assert_odd_inverse_before_function_change`, `gen/ch16/test_gen_cross_deferdis_assertion_assert_odd_positive_after_variable_stable`, `gen/ch16/test_gen_cross_deferdis_assertion_assume_even_positive_before_function_stable`, `gen/ch16/test_gen_cross_deferdis_assertion_assume_odd_alternating_after_variable_change`, `gen/ch16/test_gen_cross_deferdis_assertion_cover_even_inverse_after_variable_stable`, `gen/ch24/test_gen_cross_progif_program_hier_delayed_nba_nba_module`, `gen/ch24/test_gen_cross_progif_program_hier_direct_nba_assign_interface`, `gen/ch24/test_gen_cross_progif_program_hier_task_blocking_nba_interface`, `gen/ch24/test_gen_cross_progif_program_modport_direct_blocking_nba_interface`, `gen/ch24/test_gen_cross_progif_program_modport_task_nba_comb_module`, `gen/ch24/test_gen_cross_progif_program_port_function_nba_assign_interface`, `gen/ch24/test_gen_cross_progif_program_virtual_delayed_blocking_nba_interface`, `gen/ch24/test_gen_cross_progif_program_virtual_wrapper_nba_always_interface`, `imported/ch21/test_empty_argument_matrix`

一致しなくなったテスト（5件）:

- `ch17/test_illegal_checker_declares_interface`: 不一致 (fail) — the design was accepted, but it is illegal
- `ch24/test_illegal_program_nested_interface_declaration`: 不一致 (fail) — the design was accepted, but it is illegal
- `ch25/test_illegal_hierarchical_task_definition_not_declared`: 不一致 (fail) — the design was accepted, but it is illegal
- `ch25/test_illegal_modport_export_task_prototype_mismatch`: 不一致 (fail) — the design was accepted, but it is illegal
- `ch38/test_vpi_printf_reports_formatted_length_and_encoding_error`: 不一致 (fail) — output differs: line 2 is 'printed count=20 log contains=0', expected 'printed count=20 log contains=1'

## 章別の結果

各セルは一致数／結果登録数で、known・unsupportedも分母に含みます。[8/10の具体例](https://github.com/kurochan001/kirimasim-tests/blob/c4e6f66d788b3581bd983c11c731b50e777d5115/docs/faq.md#q12-what-percentage-does-by-chapter-show)と、[要求カバレッジとの違い](https://github.com/kurochan001/kirimasim-tests/blob/c4e6f66d788b3581bd983c11c731b50e777d5115/docs/faq.md#q15-is-the-nightly-match-rate-requirement-coverage)を確認してください。

![章別の一致テスト数](charts/chapters.ja.svg?v=20261219T001922)

## シミュレータごとの推移

![Icarus Verilog：ステータス別の結果](charts/status-icarus.ja.svg?v=20261219T001922)

![Verilator：ステータス別の結果](charts/status-verilator.ja.svg?v=20261219T001922)

![kirimasim：ステータス別の結果](charts/status-kirimasim.ja.svg?v=20261219T001922)

![Lyra：ステータス別の結果](charts/status-lyra.ja.svg?v=20261219T001922)

![Ghost：ステータス別の結果](charts/status-ghost.ja.svg?v=20261219T001922)

![Xezim：ステータス別の結果](charts/status-xezim.ja.svg?v=20261219T001922)

## 最近の実行

各シミュレータの一致したテスト数と、その前回実行からの増減です。バージョンは変更されたときに表示します。

| 実行 (UTC) | スイート | テスト数 | Icarus Verilog | Verilator | kirimasim | Lyra | Ghost | Xezim |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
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
| [2026-11-25 05:36](https://github.com/kurochan001/kirimasim-tests/actions/runs/45537366608) | [`f029182`](https://github.com/kurochan001/kirimasim-tests/commit/f029182b31bfe8fded04eeb649f19517d988ca97) | 16877 | 10466 (+115 −0) `14.0 devel 3f05f92` | 9290 (+115 −0) `5.055 devel 342ca8e` | 13368 (+188 −0) `a50ec73c3` | 13743 (+246 −0) `b1666593b` | 16419 (+318 −1) `private build a4db8bcf783c` | — |

## ファイル

- `history.json`: 実行ごとに1件の記録。各シミュレータのステータス別・章別の件数と、結果が変わったテストを保存します。
- `latest/<simulator>.json`: 各シミュレータの最新実行における全テストの結果。次回実行の比較元になります。
- `latest/previous/<simulator>.json`: 最新の1つ前の実行。最新の実行を再実行したときの比較元になります。
- `charts/*.svg`: 上記の図。日本語版は `.ja.svg`、英語版は `.svg` です。
