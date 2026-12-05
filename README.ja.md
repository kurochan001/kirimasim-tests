# kirimasim-tests の夜間実行結果

[English](README.md) / [日本語](README.ja.md)

[kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) の[夜間ワークフロー](https://github.com/kurochan001/kirimasim-tests/actions/workflows/nightly.yml)がこのブランチを更新します。毎晩、main ブランチのシミュレーションテストを各シミュレータで実行し、結果を `history.json` に追加して、以下の図を生成します。スイート総数には形式検証専用テストも含みます。各シミュレータの行はシミュレーションテストの集計です。ローカル実行の結果も取り込むことができ、`local` と表示します。出力と指定された検査が期待結果に一致する場合、または不正な設計が必要な診断付きで拒否される場合に、テストを「一致」と数えます。各ステータスの意味はスイートの README を参照してください。

最新の実行: 2026-12-05 17:25 UTC、スイートのコミット [`9bf0dd3`](https://github.com/kurochan001/kirimasim-tests/commit/9bf0dd3890bed07223324a7b60b4100eae507bd8)、テスト23099件、[ワークフロー実行](https://github.com/kurochan001/kirimasim-tests/actions/runs/47537912140)。

## シミュレータごとの最新結果

各行と章別表の各列には、そのシミュレータの最新の実行記録を使います。実行日時、スイートのコミット、テスト数は異なる場合があります。古い結果の日時はそのまま保持し、最新の実行に含まれる結果としては扱いません。

緑のworkflowは全テストの合格を意味しません。[Nightlyが緑でもDifferが残る理由](https://github.com/kurochan001/kirimasim-tests/blob/9bf0dd3890bed07223324a7b60b4100eae507bd8/docs/faq.md#q11-why-can-nightly-be-green-with-differ-results)と、[区分・個別テストの確認先](https://github.com/kurochan001/kirimasim-tests/blob/9bf0dd3890bed07223324a7b60b4100eae507bd8/docs/faq.md#q9-what-do-match-differ-known-difference-and-unsupported-mean)を読んでから件数を比較してください。

| シミュレータ | バージョン | 実行 (UTC) | スイート | 取り込み元 | 一致 (pass) | 不一致 (fail) | 既知の差異 (known) | 未対応 (unsupported) |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| Icarus Verilog | Icarus Verilog version 14.0 (devel) (s20260301-1399-g73a3a2a2) | 2026-12-05 17:25 | [`9bf0dd3`](https://github.com/kurochan001/kirimasim-tests/commit/9bf0dd3890bed07223324a7b60b4100eae507bd8) | nightly | 12353 (54.1%) | 21 | 10453 | 0 |
| Verilator | Verilator 5.055 devel rev v5.054-541-g7d38c2ce | 2026-12-05 17:25 | [`9bf0dd3`](https://github.com/kurochan001/kirimasim-tests/commit/9bf0dd3890bed07223324a7b60b4100eae507bd8) | nightly | 11738 (51.4%) | 29 | 11060 | 0 |
| kirimasim | kirimasim 0.5.0 (commit 214df8c530d0), built with GNU 13.3.0 | 2026-12-05 17:25 | [`9bf0dd3`](https://github.com/kurochan001/kirimasim-tests/commit/9bf0dd3890bed07223324a7b60b4100eae507bd8) | nightly | 18761 (82.2%) | 235 | 1 | 3830 |
| Lyra | Lyra (commit 165052c14680) | 2026-12-05 17:25 | [`9bf0dd3`](https://github.com/kurochan001/kirimasim-tests/commit/9bf0dd3890bed07223324a7b60b4100eae507bd8) | nightly | 19432 (85.1%) | 1185 | 0 | 2210 |
| Ghost | private build 4761beb63148 | 2026-12-05 17:25 | [`9bf0dd3`](https://github.com/kurochan001/kirimasim-tests/commit/9bf0dd3890bed07223324a7b60b4100eae507bd8) | nightly | 22796 (99.9%) | 4 | 0 | 27 |

Ghost は正式公開前に参加している匿名のシミュレータです。現在公開しているのはテスト結果のみです。名称、ソースコード、ビルドログは非公開で、ビルドIDには実行ファイルのハッシュを使用します。

![期待結果に一致するテスト数](charts/overview.ja.svg?v=20261205T172509)

![一致したテストの割合](charts/rate.ja.svg?v=20261205T172509)

## 最新の実行での変化

同じシミュレータの前回実行では一致せず今回は一致したテストと、前回は一致したものの今回は一致しなくなったテストです。スイートに追加されたテストの件数は上の表に示します。

### Icarus Verilog

新たに一致（3件）: `ch10/test_nba_then_event_control_same_step`, `ch25/test_virtual_interface_event_control_inside_always_begin_end`, `ch25/test_virtual_interface_procedural_edge_controls`

### kirimasim

新たに一致（204件）: `ch10/test_nba_then_event_control_same_step`, `ch13/test_function_nonblocking_statements_no_delay`, `ch14/test_clocking_block_and_signal_names`, `ch14/test_clocking_block_default_and_signal_skews`, `ch14/test_clocking_blocks`, `ch14/test_clocking_blocks_each_own_clock_and_skews`, `ch14/test_clocking_blocks_edge_cases`, `ch14/test_clocking_both_edges_event`, `ch14/test_clocking_default_input_skew`, `ch14/test_clocking_default_output_skew`, `ch14/test_clocking_default_skew`, `ch14/test_clocking_drive_and_nba_same_step_both_take_place`, `ch14/test_clocking_drive_between_edges`, `ch14/test_clocking_drive_last_wins`, `ch14/test_clocking_drive_off_event_waits_next_event`, `ch14/test_clocking_drive_prefix_default_cycles_rhs_target_cycles`, `ch14/test_clocking_drive_rhs_now_update_after_cycles_and_skew`, `ch14/test_clocking_drives_glitch_in_two_re_nba_iterations`, `ch14/test_clocking_drives_mature_in_their_own_cycles`, `ch14/test_clocking_event_controls`, `ch14/test_clocking_event_cycle_delay`, `ch14/test_clocking_future_drive_in_re_nba`, `ch14/test_clocking_inout_drive_keeps_input`, `ch14/test_clocking_input_output_skew`, `ch14/test_clocking_input_skew_fractional`, `ch14/test_clocking_input_skew_longer_than_period`, `ch14/test_clocking_input_step_skew`, `ch14/test_clocking_input_zero_skew_observed`, `ch14/test_clocking_interface_modport`, `ch14/test_clocking_interface_plain_port`, `ch14/test_clocking_multiple_blocks`, `ch14/test_clocking_negedge_event`, `ch14/test_clocking_net_outputs_strong_drivers_resolved`, `ch14/test_clocking_ops`, `ch14/test_clocking_output_net_driver`, `ch14/test_clocking_output_part_select_skew`, `ch14/test_clocking_output_skew_cycle_delay`, `ch14/test_clocking_output_skew_zero`, `ch14/test_clocking_output_uses_shadowing_task_local_handle`, `ch14/test_clocking_output_variable_procedural_write_holds`, `ch14/test_clocking_posedge_and_negedge_skew`, `ch14/test_clocking_same_cycle_drives_last_executed_wins`, `ch14/test_clocking_scope_names`, `ch14/test_clocking_skew_time_unit`, `ch14/test_clocking_zero_skew_drive_in_re_nba`, `ch14/test_clocking_zero_skew_input_not_resampled`, `ch14/test_cycle_delay`, `ch14/test_cycle_delay_clocking`, `ch14/test_cycle_delay_forms_and_zero_drive_delay`, `ch14/test_default_clocking_nested_module_scope`, `ch14/test_syntax_clocking_drive_forms`, `ch16/test_assertion_default_strength_at_end_of_trace`, `ch16/test_assume_property_defaults_to_weak_at_end_of_trace`, `ch16/test_concurrent_assertion_names_and_control`, `ch16/test_cover_property_defaults_to_strong_under_property_negation`, `ch19/test_cg_clocking_block_coverpoint`, `ch19/test_cg_sample_time_evaluation`, `ch19/test_get_coverage_no_contributing_groups`, `ch19/test_get_coverage_two_types`, `ch19/test_get_coverage_weights`, `ch23/test_module_items_nonport_kinds`, `ch24/test_program_clocking_default_skew`, `ch24/test_program_clocking_input`, `ch24/test_program_clocking_output`, `ch25/test_interface_modport_forms`, `ch25/test_interface_specify_modport_allows_input_to_output_path`, `ch25/test_interface_specify_paths_treat_unqualified_signals_as_terminals`, `ch25/test_modport_clocking_block`, `ch25/test_sv_virtual_if`, `ch25/test_virtual_if_array`, `ch25/test_virtual_interface`, `ch25/test_virtual_interface_2`, `ch25/test_virtual_interface_clocking_access_with_and_without_modport`, `ch25/test_virtual_interface_clocking_block`, `ch25/test_virtual_interface_clocking_drive`, `ch25/test_virtual_interface_clocking_drive_net_and_variable`, `ch25/test_virtual_interface_clocking_read_after_forever_wait`, `ch25/test_virtual_interface_corner`, `ch25/test_virtual_interface_data_type_forms`, `ch25/test_virtual_interface_modport`, `ch25/test_virtual_interface_null`, `ch25/test_virtual_interface_signal_access`, `ch25/test_virtual_interface_subroutine_calls_reach_the_assigned_instance`, `ch25/test_virtual_interface_type_forms`, `ch25/test_virtual_intf_edge_cases`, `ch25/test_virtual_modport_clocking_keeps_only_the_selected_sampling_view`, `ch25/test_virtual_modport_clocking_output_skew`, `ch25/test_virtual_modport_handle_alias_and_null`, `ch25/test_virtual_modport_task_wait_selects_rebound_interface`, `ch30/test_illegal_edge_parallel_path_part_select_destination`, `ch30/test_illegal_edge_parallel_path_vector_destination`, `ch30/test_illegal_specify_ifnone_with_unconditional_path`, `ch30/test_module_path_delay_input_inout_ports`, `ch30/test_specify_derived_x_transition_delays`, `ch30/test_specify_edge_path_full_polarity_data_source`, `ch30/test_specify_edge_path_source_edge_kinds`, `ch30/test_specify_edge_sensitive_path_declarations`, `ch30/test_specify_full_parallel_connection`, `ch30/test_specify_full_path_unequal_widths_and_mixed_lists`, `ch30/test_specify_inout_paths`、ほか104件

### Lyra

新たに一致（8件）: `ch15/test_ipc_classes_extended_shadowed_and_created`, `ch18/test_disable_soft_direct_reference`, `ch18/test_disable_soft_enclosing_condition_kept`, `ch18/test_discarded_soft_distribution`, `ch18/test_soft_handle_priority`, `ch18/test_soft_priority_layers`, `ch18/test_solve_before_partial_latest_set`, `ch35/test_dpi_nested_import_function_cannot_enable_export_task`

### Ghost

新たに一致（1件）: `ch21/test_vcd_vector_net_bits_keep_declared_indices`

一致しなくなったテスト（2件）:

- `ch38/test_vpi_enter_thread_resume_identity`: 不一致 (fail) — output differs
- `gen/ch18/test_gen_cross_randreduce_8_signed_dynamic_sum_wide_2_fail_sat_fail`: 不一致 (fail) — timed out

## 章別の結果

各セルは一致数／結果登録数で、known・unsupportedも分母に含みます。[8/10の具体例](https://github.com/kurochan001/kirimasim-tests/blob/9bf0dd3890bed07223324a7b60b4100eae507bd8/docs/faq.md#q12-what-percentage-does-by-chapter-show)と、[要求カバレッジとの違い](https://github.com/kurochan001/kirimasim-tests/blob/9bf0dd3890bed07223324a7b60b4100eae507bd8/docs/faq.md#q15-is-the-nightly-match-rate-requirement-coverage)を確認してください。

![章別の一致テスト数](charts/chapters.ja.svg?v=20261205T172509)

## シミュレータごとの推移

![Icarus Verilog：ステータス別の結果](charts/status-icarus.ja.svg?v=20261205T172509)

![Verilator：ステータス別の結果](charts/status-verilator.ja.svg?v=20261205T172509)

![kirimasim：ステータス別の結果](charts/status-kirimasim.ja.svg?v=20261205T172509)

![Lyra：ステータス別の結果](charts/status-lyra.ja.svg?v=20261205T172509)

![Ghost：ステータス別の結果](charts/status-ghost.ja.svg?v=20261205T172509)

## 最近の実行

各シミュレータの一致したテスト数と、その前回実行からの増減です。バージョンは変更されたときに表示します。

| 実行 (UTC) | スイート | テスト数 | Icarus Verilog | Verilator | kirimasim | Lyra | Ghost |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [2026-12-05 17:25](https://github.com/kurochan001/kirimasim-tests/actions/runs/47537912140) | [`9bf0dd3`](https://github.com/kurochan001/kirimasim-tests/commit/9bf0dd3890bed07223324a7b60b4100eae507bd8) | 23099 | 12353 (+6 −0) `14.0 devel 73a3a2a` | 11738 (+38 −0) `5.055 devel 7d38c2c` | 18761 (+246 −0) `214df8c53` | 19432 (+51 −0) `165052c14` | 22796 (+45 −2) `private build 4761beb63148` |
| [2026-12-05 05:08](https://github.com/kurochan001/kirimasim-tests/actions/runs/47464320001) | [`473402c`](https://github.com/kurochan001/kirimasim-tests/commit/473402c9d4a9791a2888f7ec05a9d0031b5f686f) | 23062 | 12355 `14.0 devel 9044170` | 11706 (+2 −0) `5.055 devel ed8c248` | 18524 (+67 −0) `81e6e9f21` | 19390 (+1 −0) `a23206c63` | 22763 `private build d27fe685b1bf` |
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

## ファイル

- `history.json`: 実行ごとに1件の記録。各シミュレータのステータス別・章別の件数と、結果が変わったテストを保存します。
- `latest/<simulator>.json`: 各シミュレータの最新実行における全テストの結果。次回実行の比較元になります。
- `latest/previous/<simulator>.json`: 最新の1つ前の実行。最新の実行を再実行したときの比較元になります。
- `charts/*.svg`: 上記の図。日本語版は `.ja.svg`、英語版は `.svg` です。
