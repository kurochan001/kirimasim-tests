<a id="inventory-of-the-suite-2026-10-21"></a>

# スイートの棚卸し（2026-10-21）

[English](inventory-20261021.md) / [日本語](inventory-20261021.ja.md)

> 以下の件数、割合、未解決の所見は、作業の各段階で記録した時点のものです。
> 現在のスイートと残りの作業については、[要求カバレッジ集計](behavior-coverage-summary.md)と
> [更新済みの引継ぎ資料](handover-20261028.md)を参照してください。

拡張作業のフェーズ0です。何かを追加する前に、スイートに既にあるものを調べました。このファイル以外は変更していません。件数はコミット6177339時点の`main`のものです（テスト3403件）。

<a id="versions"></a>

## バージョン

|ツール|版|
| --- | --- |
|`PATH`上の`iverilog`|14.0（devel）（s20260301-411-gca6b8d376）。13.0ではない|
|オラクルに使ったIcarus Verilog|13.0（stable）（v13_0）。Homebrewの13.0のkeg。`--iverilog-bin`でランナーに渡す|
| `verilator` | 5.052 2026-09-05 |

`PATH`上の`iverilog`は開発版なので、README.mdの説明どおり、オラクルの実行では毎回`--iverilog-bin`で13.0のディレクトリを指定します。

<a id="where-the-request-and-the-existing-conventions-differ"></a>

## 依頼と既存の慣習が異なる箇所

依頼には、既存の慣習と異なる場合は既存の慣習を優先すると書かれています。該当する箇所と、後のフェーズでの扱いは次のとおりです。

|依頼|既存の慣習|方針|
| --- | --- | --- |
|正規化した標準出力だけを判定し、終了コードと標準エラー出力は判定しない|テストが指定していれば、`:expected_exit:`と`:expected_stderr_regex:`で既に判定している（README.md、"How a test is judged"）|維持|
|`:type: elaboration`と`:should_fail_because:`を追加する。終了コードが0以外なら合格|どちらもある（規格違反の設計121件）。`:expected_stderr_regex:`の行を示すエラーが出たときだけ合格とするので、別の理由による拒否は合格にならない|より厳しい既存の規則を維持|
|`:expected_exit: 0 \| nonzero`を追加する|既にある。`0`、`nonzero`、または数値を指定する（5件のテスト）|維持|
|`:plusargs:`を追加する|plusargsは`:args:`で指定する（5件のテスト）|`:args:`を維持する。同じ目的のフィールドを2つにしない|
|`:files:`を追加する|既にある。テストより前にコンパイルするソースと、インクルードするファイルを指定する。後者はそのディレクトリをインクルードディレクトリにする（6件のテスト）|維持|
|`:defines:`、`:incdirs:`、`:top_module:`を追加する|ない|フェーズ1で追加|
|kirimasimの"unsupported"は、拒否を期待するテストの合格にしない|`tools/run_kirimasim.py`は既にそうしている|維持|
|拒否を期待するテストをリリース版が拒否することを、check.ymlで検査する|既にそうしている。`:oracle:`に`iverilog@13.0`または`verilator@5.052`がある規格違反の設計は、テストが示す行で拒否されなければならない|維持|
|すべての期待出力をIcarus VerilogとVerilatorの両方で確認する|まずIcarus Verilog 13.0、それが失敗するものはVerilator 5.052を使う。両方で実行したテストには、期待出力を出したものをすべて記録する|新しいテストは両方で実行し、既存の規則で記録する|
| `tests/ch04` |ディレクトリは先頭の0を付けない`tests/chNN`（`tests/ch4`）| `tests/ch4` |
|`tools/gen_wide_tests.py`。出力は手書きテストと同じ場所|生成器は`generators/`に置き、`tests/gen/chNN/`に書き出し、オラクルを`generators/oracles.txt`に記録する。幅63〜1000は`width_sign`が既に扱っている|`generators/`に新しい生成器を置き、`tests/gen/`に書き出す。`width_sign`と同じことは繰り返さない|
|関数にはfork-join_noneを書けない（3-2）|IEEE 1800-2023 13.4.4は、関数内のfork-join_noneを認めている。関数内で規格違反になるのはfork-joinとfork-join_any（`ch13/test_illegal_function_fork_join`）|合法なfork-join_noneをテストする。条項の記述に従う|

<a id="ieee-1800-2023-features"></a>

## IEEE 1800-2023の機能

すべてのテストのコードを、コメントを除いて検索しました。

|機能|テスト数|該当するテスト|
| --- | ---: | --- |
|三重引用符の文字列`"""`（5.9）| 0 | — |
|式を使う`` `ifdef ``（22.6）| 0 | — |
| `class :final` (8.13) | 0 | — |
|`:initial`、`:extends`、`:final`を付けたメソッド（8.20）| 0 | — |
|配列メソッド`map()`（7.12.5）| 2 | `ch7/test_array_map_method`, `ch7/test_map_result_to_same_array` |
|配列メソッドのindex引数（7.12）| 0 | — |
| `rand real` (18.4.1) | 0 | — |
| `$timeunit`, `$timeprecision` (20.4.1) | 2 | `ch20/test_timeunit_timeprecision_functions`, `ch20/test_timeunit_unit_root` |
| `$stacktrace` (20.17.2) | 1 | `ch20/test_stacktrace_function` |
| `[a +/- b]` (11.4.13, 18.5.3, 19.5) | 0 | — |
| `[a +%- b]` (11.4.13, 18.5.3, 19.5) | 0 | — |
| `weak_reference` (8.30) | 5 | `ch8/test_illegal_weak_reference_non_class`, `ch8/test_object_strongly_reachable`, `ch8/test_weak_reference_get_clear`, `ch8/test_weak_reference_get_id`, `ch8/test_weak_reference_wait_cleared` |
| `type(this)` (8.11, 6.23) | 0 | — |
|distの`default :/`（18.5.3）| 0 | — |
| `super.new(default)` (8.17) | 0 | — |
| `union soft` (7.3.1) | 0 | — |
| covergroup `extends` (19.4.1) | 1 | `ch19/test_cg_embedded_inheritance` |

xとzを含む比較の結果（11.4.4〜11.4.6）は、`xz_propagation`生成器と第11章の手書きテストで扱っています。

<a id="illegal-designs-that-phase-3-1-asks-for"></a>

## フェーズ3-1が求める規格違反の設計

|規則|既存のテスト|
| --- | --- |
|ネットへの手続き代入（10.4）| `ch10/test_illegal_procedural_assign_to_net` |
|関数内のタイミング制御（13.4.4）| `ch13/test_illegal_function_delay`, `ch13/test_illegal_function_event_control` |
|静的サブルーチンのref引数（13.5.2）| `ch13/test_illegal_ref_in_static_task` |
|抽象クラスの`new`（8.21）| `ch8/test_illegal_abstract_class_new` |
|`:final`クラスの継承（8.13）、`:final`メソッドのオーバーライド（8.20）。どちらも2023で追加された規則|なし|
|modportの方向（25.5）| `ch25/test_illegal_modport_input_written` |
|importした名前の衝突（26.3）| `ch26/test_illegal_wildcard_import_conflict` |
|パック配列の要素にしたreal（7.4.1）|なし（realのメンバを持つパック構造体（7.2.1）は`ch7/test_illegal_packed_struct_real_member`）|
|always_comb内の遅延（9.2.2.2）|なし|
|always_ffの変数への、別のプロセスからの書込み（9.2.2.4）|`ch9/test_illegal_always_ff_other_writer`ほか3件|
|const変数への代入（6.20.6）| `ch6/test_illegal_const_assigned` |
|整数や別の列挙型からの、列挙型への代入（6.19.3）| `ch6/test_illegal_enum_from_int`, `ch6/test_illegal_enum_from_other_enum` |
|`` `default_nettype none ``での未宣言のネット(22.8)| `ch22/test_illegal_default_nettype_none_assign`, `ch22/test_illegal_default_nettype_none_port` |

<a id="scheduling-items-of-phase-3-2"></a>

## フェーズ3-2のスケジューリング項目

手書きテストの説明に基づく対応です。`scheduling`の生成テスト325件は、README.mdに挙げた書込み・読取り・場所の組合せを加えます。フェーズ3-2では、テストを追加する前に各項目を詳しく調べます。

|項目|既存のテスト|
| --- | --- |
|Active、Inactive（`#0`）、NBA、Postponedの順序|`ch4/test_edge_event_regions`、`ch4/test_event_delta_cycles`、`ch4/test_nba_after_zero_delay`、`ch4/test_sched_strobe_after_nba`、生成器|
|ノンブロッキング更新の順序（10.4.2）、1つの変数への複数の更新|`ch4/test_array_element_noop_nba_keeps_override_order`、ch10のテスト、生成器|
|時刻ごとに1回の`$monitor`|`ch21/test_monitor_end_of_step`、生成器|
|続けて書いた複数の`#0`| `ch4/test_event_delta_cycles`, `ch10/test_edge_delta_cycle_chain` |
|ノンブロッキング更新で起床するイベント制御| `ch4/test_sched_strobe_after_nba`, `ch10/test_nba_intra_assignment_event_control` |
|`wait`とノンブロッキング更新|少ない。追加する|
|always_ffの出力がalways_combに入り、1サイクル後に現れる動作| `ch9/test_always_comb_latch_ff` |
|Observed領域の遅延アサーション（`assert #0`）| `ch16/test_deferred_assertion_flush`, `ch16/test_deferred_assertion_per_process` |
|fork-join_noneの子プロセスは、親がブロックしてから始まる（9.3.2）| `ch9/test_join_none_children_start_after_parent_blocks`, `ch9/test_fork_join_block_timing` |
|`disable fork`が終了させる対象（9.6.3）| `ch9/test_disable_fork_ends_loops_and_class_tasks`, `ch9/test_wait_fork_disable_fork` |
|関数内のfork-join_none（13.4.4）|合法な使い方のテストはなし|
|遅延0のループ（`$time`は変わらない）|なし|

<a id="tests-of-chapters-4-14-to-19-22-24-and-35"></a>

## 第4章、第14〜19章、第22章、第24章、第35章のテスト

これらの章で観測できる動作を定める条項は、すべてテストから引用されています（[docs/tests/clauses.md](tests/clauses.ja.md)）。1件のテストだけが引用する条項は、確認が最も手薄です。各テストの説明はカタログ（[docs/tests/](tests/README.ja.md)）にあります。

<a id="chapter-4"></a>

### 第4章

手書きテスト26件と生成テスト325件。対象の27条項はすべて引用されています。そのうち次の14条項を引用するテストは1件だけです：4.4.1、4.4.2.1、4.4.2.5、4.4.2.7、4.4.2.8、4.4.3.2、4.4.3.4、4.4.3.9、4.4.3.10、4.9.1、4.9.2、4.9.3、4.9.5、4.9.7。

|テスト| `:lrm:` |オラクル|
| --- | --- | --- |
| `test_nba_cross_module` | 4.3 10.4.2 4.6 |iverilog@13.0|
| `test_nba_cross_module_timing` | 4.3 |iverilog@13.0|
| `test_nba_port_propagation` | 4.3 10.4.2 4.9.6 10.3 |iverilog@13.0|
| `test_preponed_sampling` | 4.4.2.1 16.5.1 16.9.3 |verilator@5.052|
| `test_edge_event_regions` | 4.4.2.2 4.4.2.3 4.4.2.4 21.2.2 |iverilog@13.0 verilator@5.052|
| `test_delta_cycle` | 4.4.2.3 4.6 10.4.2 10.3.2 |iverilog@13.0|
| `test_delta_cycles` | 4.4.2.3 3.14.2.3 22.7 21.3.2 |iverilog@13.0|
| `test_delta_scheduler` | 4.4.2.3 9.2.2.2 10.4.2 |iverilog@13.0|
| `test_event_delta_cycles` | 4.4.2.3 4.7 9.4.1 |iverilog@13.0|
| `test_nba_after_zero_delay` | 4.4.2.3 4.4.2.4 10.4.2 |iverilog@13.0|
| `test_reactive_region_set_order` | 4.4.2.7 4.4.2.8 4.5 24.3 |規格のみ|
| `test_sched_strobe_after_nba` | 4.4.2.9 21.2.2 10.4.2 |iverilog@13.0 verilator@5.052|
| `test_pli_pre_active_write` | 4.4.3.2 4.10 38.36.2 38.34 |iverilog@13.0|
| `test_pli_read_write_synch_write` | 4.4.3.4 4.4.3.3 4.10 38.36.2 |iverilog@13.0|
| `test_pli_end_of_time_write` | 4.4.3.9 4.4.3.10 4.10 4.5 38.36.2 |iverilog@13.0|
| `test_ieee1800_2023_delta_convergence` | 4.5 4.4.2.3 10.3 |iverilog@13.0|
| `test_array_element_noop_nba_keeps_override_order` | 4.6 10.4.2 |iverilog@13.0|
| `test_port_complex_expr_extended` | 4.7 23.3.2 23.3.3 4.9.6 |iverilog@13.0|
| `test_range_select_lhs` | 4.9 11.5.1 |iverilog@13.0|
| `test_sched_contassign_zero_delay` | 4.9.1 4.4.2.2 4.4.2.3 10.3.2 |iverilog@13.0|
| `test_sched_procedural_assign_deassign` | 4.9.2 10.6.1 |規格のみ|
| `test_sched_intra_assignment_target` | 4.9.3 4.9.4 9.4.5 10.4.1 10.4.2 |iverilog@13.0|
| `test_switch_x_gate_resolution` | 4.9.5 28.8 28.12 |iverilog@13.0|
| `test_sched_subroutine_copy_out` | 4.9.7 13.3 13.5.1 13.5.2 |verilator@5.052|
| `test_pli_nba_synch_callback` | 4.10 4.4.3.3 38.36.2 |規格のみ|
| `test_pli_region_callbacks` | 4.10 4.4.3 38.36.2 |iverilog@13.0|

生成テスト325件（`tests/gen/ch4/`）は、`scheduling`生成器によるものです（README.md、"Generated tests"）。

<a id="chapter-14"></a>

### 第14章

手書きテスト29件。対象の14条項はすべて引用されています。そのうち次の3条項を引用するテストは1件だけです：14.7、14.9、14.15。

|テスト| `:lrm:` |オラクル|
| --- | --- | --- |
| `test_clocking_blk_edge_cases` | 14.3 14.13 |verilator@5.052|
| `test_clocking_blocks` | 14.3 14.13 14.16 |verilator@5.052|
| `test_clocking_blocks_edge_cases` | 14.3 14.13 14.16 |verilator@5.052|
| `test_clocking_input` | 14.3 14.4 14.13 |verilator@5.052|
| `test_clocking_input_with_expression` | 14.3 14.13 |verilator@5.052|
| `test_clocking_ops` | 14.3 14.13 14.16 |verilator@5.052|
|`test_illegal_clocking_read_output_clockvar`（規格違反）| 14.3 |verilator@5.052|
|`test_illegal_clocking_write_input_clockvar`（規格違反）| 14.3 14.16 |verilator@5.052|
|`test_illegal_unnamed_clocking_not_default`（規格違反）| 14.3 14.12 |verilator@5.052|
| `test_clocking_input_output_skew` | 14.4 14.13 14.16 14.5 |verilator@5.052|
| `test_clocking_input_skew_fractional` | 14.4 14.3 3.14.2.2 |規格のみ|
| `test_clocking_multiple_blocks` | 14.6 14.5 14.4 14.13 |verilator@5.052|
| `test_clocking_interface_modport` | 14.9 25.5 14.16 14.10 |規格のみ|
| `test_clocking_event_cycle_delay` | 14.10 14.11 14.12 |verilator@5.052|
| `test_cycle_delay` | 14.11 14.12 |verilator@5.052|
| `test_cycle_delay_clocking` | 14.11 14.12 14.16 |verilator@5.052|
|`test_illegal_cycle_delay_intra_assignment`（規格違反）| 14.11 10.4 |verilator@5.052|
|`test_illegal_cycle_delay_without_default_clocking`（規格違反）| 14.11 14.12 |verilator@5.052|
|`test_illegal_clocking_two_default`（規格違反）| 14.12 |verilator@5.052|
| `test_global_clocking` | 14.14 |規格のみ|
|`test_illegal_two_global_clocking`（規格違反）| 14.14 |verilator@5.052|
| `test_clocking_synchronous_events` | 14.15 14.7 14.13 14.3 |規格のみ|
| `test_clocking_drive_between_edges` | 14.16 14.11 14.12 |verilator@5.052|
| `test_clocking_output_net_driver` | 14.16 14.16.2 6.6.1 |規格のみ|
|`test_illegal_clocking_blocking_write`（規格違反）| 14.16 |verilator@5.052|
|`test_illegal_clocking_drive_intra_delay`（規格違反）| 14.16 14.16.1 |verilator@5.052|
| `test_clocking_inout_drive_keeps_input` | 14.16.1 14.3 14.13 14.16 |verilator@5.052|
| `test_clocking_drive_last_wins` | 14.16.2 14.16.1 14.16 14.3 |verilator@5.052|
| `test_clocking_two_blocks_one_output` | 14.16.2 14.6 14.16 |verilator@5.052|

<a id="chapter-15"></a>

### 第15章

手書きテスト26件。対象の20条項はすべて引用されています。そのうち次の12条項を引用するテストは1件だけです：15.4.2、15.4.3、15.4.4、15.4.5、15.4.6、15.4.7、15.4.8、15.4.9、15.5.2、15.5.4、15.5.5.2、15.5.5.3。

|テスト| `:lrm:` |オラクル|
| --- | --- | --- |
| `test_semaphore_basic` | 15.3 |verilator@5.052|
| `test_semaphore_edge` | 15.3 |verilator@5.052|
| `test_semaphore_edge_cases` | 15.3 |verilator@5.052|
| `test_semaphore_multiple` | 15.3 |verilator@5.052|
| `test_semaphore_new` | 15.3 15.3.1 |verilator@5.052|
| `test_semaphore_try_get` | 15.3 15.3.4 |verilator@5.052|
| `test_semaphore_blocking_keys` | 15.3.3 15.3.2 15.3.1 15.3.4 |verilator@5.052|
| `test_semaphore_fifo_order` | 15.3.3 15.3.1 15.3.2 |verilator@5.052|
| `test_mailbox_6` | 15.4 |verilator@5.052|
| `test_mailbox_basic` | 15.4 |verilator@5.052|
| `test_mailbox_basic_2` | 15.4 |verilator@5.052|
| `test_mailbox_bounded` | 15.4 |verilator@5.052|
| `test_mailbox_bounded_methods` | 15.4 15.4.1 15.4.2 15.4.4 15.4.6 15.4.7 15.4.8 |verilator@5.052|
| `test_mailbox_edge` | 15.4 |verilator@5.052|
| `test_mailbox_edge_cases` | 15.4 |verilator@5.052|
| `test_mailbox_edge_cases_2` | 15.4 |verilator@5.052|
| `test_mailbox_blocking_put_get` | 15.4.3 15.4.5 15.4.9 15.4.1 |verilator@5.052|
| `test_event_named` | 15.5 15.5.1 |verilator@5.052|
| `test_event_nonblocking_trigger` | 15.5.1 4.4.2.4 9.4 |規格のみ|
| `test_event_ordering` | 15.5.1 9.4.2 4.4.2.3 |iverilog@13.0|
| `test_hierarchical_event_trigger` | 15.5.1 15.5.3 23.6 |verilator@5.052|
| `test_event_triggered` | 15.5.3 |verilator@5.052|
| `test_event_triggered_same_step` | 15.5.3 15.5.2 15.5.1 |verilator@5.052|
| `test_wait_order` | 15.5.4 15.5.1 |規格のみ|
| `test_event_merge` | 15.5.5.1 15.5.5 15.5.1 |規格のみ|
| `test_event_null_compare` | 15.5.5.3 15.5.5.2 15.5.5.1 |規格のみ|

<a id="chapter-16"></a>

### 第16章

手書きテスト73件。対象の66条項はすべて引用されています。そのうち次の37条項を引用するテストは1件だけです：16.4.3、16.4.4、16.4.5、16.5.2、16.9.1、16.9.2.1、16.9.8、16.9.10、16.11、16.12.1、16.12.3、16.12.4、16.12.5、16.12.6、16.12.8、16.12.9、16.12.10、16.12.11、16.12.12、16.12.13、16.12.14、16.12.15、16.12.16、16.12.17、16.12.19、16.13.2、16.13.3、16.13.5、16.13.7、16.14.4、16.14.5、16.14.6.2、16.14.6.3、16.14.6.4、16.14.8、16.17、16.18。

|テスト| `:lrm:` |オラクル|
| --- | --- | --- |
| `test_assert_imm` | 16.3 |iverilog@13.0|
| `test_assert_imm_edge_cases` | 16.3 |iverilog@13.0|
| `test_assert_immed` | 16.3 |iverilog@13.0|
| `test_assert_immed_2` | 16.3 |規格のみ|
| `test_assert_immed_edge_cases` | 16.3 |iverilog@13.0|
| `test_assert_simple` | 16.3 |iverilog@13.0|
| `test_assertion_basic_edge_cases` | 16.3 |iverilog@13.0|
| `test_diag_assert` | 16.3 |iverilog@13.0|
| `test_immed_assert_edge_cases` | 16.3 |iverilog@13.0|
| `test_immediate_assert` | 16.3 |iverilog@13.0|
| `test_immediate_assert_assume` | 16.3 |iverilog@13.0|
| `test_immediate_assert_compound_expr` | 16.3 |iverilog@13.0|
| `test_immediate_assert_pass_action` | 16.3 |iverilog@13.0|
| `test_immediate_assert_value_checks` | 16.3 |iverilog@13.0|
| `test_immediate_assertions` | 16.3 |iverilog@13.0|
| `test_immediate_assertions_2` | 16.3 |規格のみ|
| `test_immediate_assume` | 16.3 |iverilog@13.0|
| `test_immediate_simple` | 16.3 |iverilog@13.0|
| `test_deferred_assertion_flush` | 16.4 16.4.1 16.4.2 16.4.3 16.4.4 16.3 24.3 |規格のみ|
| `test_deferred_assertion_per_process` | 16.4.5 16.4.2 16.4 |規格のみ|
| `test_assertion_clock_sampled_value` | 16.5.2 16.5.1 16.14.1 |verilator@5.052|
| `test_sequence_linear_and_ranges` | 16.7 16.14.3 16.9.2 |verilator@5.052|
| `test_sequence_formal_arguments` | 16.8 16.8.1 16.12.1 16.12.18 16.14.3 |規格のみ|
| `test_untyped_formal_arguments` | 16.8 16.12 11.12 16.14.3 |規格のみ|
| `test_sequence_local_formal_arguments` | 16.8.2 16.10 16.12.7 16.14.1 |規格のみ|
| `test_sequence_operator_precedence` | 16.9.1 16.9.7 16.9.5 16.9.9 |規格のみ|
| `test_sequence_consecutive_repetition` | 16.9.2 16.9.2.1 16.14.3 |規格のみ|
| `test_sequence_goto_nonconsecutive` | 16.9.2 16.14.3 |規格のみ|
| `test_comb_stable_multiinstance` | 16.9.3 |verilator@5.052|
| `test_past_deep_history` | 16.9.3 16.5.1 16.14.7 |verilator@5.052|
| `test_past_gating_expression` | 16.9.3 16.5.1 16.14.6 |規格のみ|
| `test_sampled_function` | 16.9.3 |verilator@5.052|
| `test_sampled_in_action_block` | 16.9.3 16.14.1 16.5.1 4.4.2 |規格のみ|
| `test_system_sampled` | 16.9.3 |verilator@5.052|
| `test_value_change_first_tick` | 16.9.3 16.5.1 16.14.6 6.8 |規格のみ|
| `test_value_change_functions_on_vectors` | 16.9.3 16.14.7 |verilator@5.052|
| `test_global_clocking_sampled_functions` | 16.9.4 16.9.3 14.14 16.14.1 16.14.3 |規格のみ|
| `test_sequence_and_or_intersect` | 16.9.5 16.9.6 16.9.7 16.14.3 |規格のみ|
| `test_sequence_first_match` | 16.9.8 16.9.7 16.14.3 |規格のみ|
| `test_sequence_throughout_within` | 16.9.9 16.9.10 16.9.6 16.14.3 |規格のみ|
| `test_sequence_instance_vs_triggered` | 16.9.11 16.13.6 16.7 |規格のみ|
| `test_sequence_local_variables` | 16.10 16.11 16.12.7 16.14.1 16.14.3 |規格のみ|
| `test_comb_assert_binary_ops` | 16.12 11.4.3 11.4.10 |verilator@5.052|
| `test_sva_array_bitselect` | 16.12 16.6 |verilator@5.052|
| `test_sva_cast_expression` | 16.12 6.24.1 |verilator@5.052|
| `test_sva_range_select` | 16.12 11.4.13 |verilator@5.052|
| `test_property_not_or_and` | 16.12.3 16.12.4 16.12.5 16.12.2 16.12.7 16.14.1 |規格のみ|
| `test_property_if_else_case` | 16.12.6 16.12.16 16.12.7 16.14.1 |verilator@5.052|
| `test_property_implies_iff_followed_by` | 16.12.8 16.12.9 16.12.7 16.14.1 |規格のみ|
| `test_property_nexttime_eventually` | 16.12.10 16.12.13 16.12.7 16.14.1 |規格のみ|
| `test_property_always_ranges` | 16.12.11 16.12.15 16.12.7 16.14.1 |verilator@5.052|
| `test_property_until` | 16.12.12 16.12.7 16.14.1 |verilator@5.052|
| `test_property_abort` | 16.12.14 16.5.1 16.12.7 16.14.1 |規格のみ|
| `test_recursive_properties` | 16.12.17 16.12.19 16.12.7 16.14.1 |規格のみ|
|`test_illegal_nonoverlapping_antecedent_no_match`（規格違反）| 16.12.22 16.12.7 16.9.6 |規格のみ|
|`test_illegal_overlapping_antecedent_empty_only`（規格違反）| 16.12.22 16.12.7 |規格のみ|
|`test_illegal_sequence_property_empty_match`（規格違反）| 16.12.22 16.12 |規格のみ|
| `test_multiclock_sequences` | 16.13.1 16.13.2 16.13.3 16.14.1 16.14.3 |規格のみ|
| `test_sequence_matched_across_clocks` | 16.13.5 16.13.6 16.14.3 |規格のみ|
| `test_sequence_triggered` | 16.13.6 9.4.2.4 9.4.3 24.3 16.14.3 |規格のみ|
| `test_sequence_local_variable_initialization` | 16.13.7 16.10 16.8 |規格のみ|
| `test_assertion_clocked_by_named_event` | 16.14.1 16.5 16.14.6 16.16 |verilator@5.052|
| `test_cover_disable_iff` | 16.14.3 16.12 16.15 |規格のみ|
| `test_cover_property_restrict` | 16.14.3 16.14.4 16.14.2 16.12.2 |規格のみ|
| `test_procedural_assertion_in_initial` | 16.14.6 16.14.5 16.14.1 |規格のみ|
| `test_procedural_concurrent_assertions` | 16.14.6 16.14.6.1 16.14.6.4 16.5.1 16.14.1 |規格のみ|
| `test_procedural_assertion_no_glitch` | 16.14.6.2 16.14.6.3 16.14.6 16.14.6.1 |規格のみ|
| `test_inferred_clock_disable` | 16.14.7 16.15 14.12 16.12 |規格のみ|
| `test_default_disable_iff` | 16.15 16.12 16.14.1 |verilator@5.052|
|`test_illegal_multiclock_two_leading_clocks`（規格違反）| 16.16.1 16.16 |規格のみ|
| `test_multiclock_leading_clock` | 16.16.1 16.13.1 16.16 |規格のみ|
| `test_expect_statement` | 16.17 |規格のみ|
| `test_clocking_block_assertions` | 16.18 14.3 14.4 16.5.1 16.14.1 |規格のみ|

<a id="chapter-17"></a>

### 第17章

手書きテスト20件。対象の9条項はすべて引用されています。そのうち次の4条項を引用するテストは1件だけです：17.4、17.6、17.7.2、17.7.3。

|テスト| `:lrm:` |オラクル|
| --- | --- | --- |
| `test_checker_always_comb_output` | 17.2 17.5 17.7.1 17.3 |規格のみ|
| `test_checker_concurrent_assertion` | 17.2 17.3 16.14 14.12 |規格のみ|
| `test_checker_in_package` | 17.2 17.3 17.8 16.9.3 |規格のみ|
|`test_illegal_checker_module_instance`（規格違反）| 17.2 |verilator@5.052|
| `test_checker_port_connections` | 17.3 17.2 17.5 17.7.1 |規格のみ|
| `test_checker_procedural_instance` | 17.3 16.14.6 17.5 |規格のみ|
|`test_illegal_checker_in_checker_procedure`（規格違反）| 17.3 17.5 |規格のみ|
|`test_illegal_checker_in_fork`（規格違反）| 17.3 9.3.2 |規格のみ|
| `test_checker_context_inference` | 17.4 16.14.7 14.12 16.15 |規格のみ|
| `test_checker_always_ff_sampled` | 17.5 17.7 17.7.1 17.2 16.5.1 |規格のみ|
|`test_illegal_checker_plain_always`（規格違反）| 17.5 |規格のみ|
| `test_checker_covergroup` | 17.6 17.7.1 19.3 19.11.1 |規格のみ|
| `test_checker_free_variables_assigned` | 17.7 17.7.1 17.7.2 17.3 |規格のみ|
|`test_illegal_checker_net_declaration`（規格違反）| 17.7 17.2 |verilator@5.052|
|`test_illegal_checker_always_ff_blocking`（規格違反）| 17.7.1 17.5 |規格のみ|
|`test_illegal_checker_free_variable_continuous_assign`（規格違反）| 17.7.1 17.7 |規格のみ|
|`test_illegal_checker_variable_hierarchical_write`（規格違反）| 17.7.1 23.6 |規格のみ|
|`test_illegal_checker_variable_initial_assignment`（規格違反）| 17.7.1 17.5 |規格のみ|
| `test_checker_reactive_triggered` | 17.7.3 17.5 16.13.6 4.4.2.5 |規格のみ|
| `test_checker_default_arg_function` | 17.8 17.2 17.3 17.7.1 |規格のみ|

<a id="chapter-18"></a>

### 第18章

手書きテスト36件。対象の44条項はすべて引用されています。そのうち次の23条項を引用するテストは1件だけです：18.3、18.4.1、18.5.1、18.5.2、18.5.4、18.5.5、18.5.7.1、18.5.7.2、18.5.8、18.5.11、18.5.12、18.5.13.1、18.5.13.2、18.7.1、18.10、18.11.1、18.12.1、18.14.3、18.15、18.16、18.17.2、18.17.3、18.17.5。

|テスト| `:lrm:` |オラクル|
| --- | --- | --- |
| `test_randc_full_cycle` | 18.4.2 |verilator@5.052|
| `test_extern_constraint_function` | 18.5.1 18.5.11 |verilator@5.052|
| `test_constraint_inheritance_override` | 18.5.2 18.6.3 |verilator@5.052|
| `test_dist_zero_weight` | 18.5.3 |verilator@5.052|
| `test_constraint_unique` | 18.5.4 |verilator@5.052|
| `test_constraint_implication_ifelse` | 18.5.5 18.5.6 18.7 |verilator@5.052|
| `test_constraint_foreach_sum` | 18.5.7.1 18.5.7.2 |verilator@5.052|
| `test_global_constraints_rand_handles` | 18.5.8 18.4 18.6.1 |verilator@5.052|
|`test_illegal_solve_before_randc`（規格違反）| 18.5.9 18.4.2 |verilator@5.052|
|`test_illegal_solve_before_state_variable`（規格違反）| 18.5.9 |規格のみ|
| `test_solve_before_same_solutions` | 18.5.9 18.5.6 18.6.1 |verilator@5.052|
| `test_static_constraint_mode` | 18.5.10 18.9 |verilator@5.052|
| `test_constraint_guard_null` | 18.5.12 18.5.6 |規格のみ|
| `test_soft_constraint_priority` | 18.5.13.1 18.5.13.2 18.5.13 18.7 |verilator@5.052|
| `test_rand_constraints_hold` | 18.6.1 18.3 18.4.1 18.5 11.4.13 |verilator@5.052|
| `test_pre_post_randomize` | 18.6.2 18.4 |verilator@5.052|
| `test_randomize_failure_keeps_values` | 18.6.3 18.6.2 18.12 |規格のみ|
| `test_randomize_with_local_scope` | 18.7.1 18.7 |verilator@5.052|
|`test_illegal_rand_mode_non_random`（規格違反）| 18.8 |verilator@5.052|
| `test_rand_mode_array_element` | 18.8 18.4 8.9 |規格のみ|
| `test_rand_mode_constraint_mode` | 18.8 18.9 |verilator@5.052|
| `test_dist_weights_changed` | 18.10 18.5.3 18.5.6 |verilator@5.052|
| `test_randomize_argument_list` | 18.11 18.6.1 18.4 |verilator@5.052|
| `test_randomize_null_checker` | 18.11.1 18.11 |verilator@5.052|
| `test_std_randomize_with` | 18.12.1 18.12 |verilator@5.052|
| `test_urandom_seed_repeatable` | 18.13.1 18.14.2 7.4.6 |verilator@5.052|
| `test_urandom_range_bounds` | 18.13.2 18.13.1 |iverilog@13.0|
| `test_random_state_restore` | 18.13.4 18.13.5 18.13.3 18.14.3 18.13.2 |verilator@5.052|
| `test_thread_stability_fork` | 18.14.2 18.14.1 18.13.4 18.13.5 |verilator@5.052|
| `test_srandom_object_repeatable` | 18.15 18.13.3 18.14.1 |verilator@5.052|
| `test_randcase_zero_weight` | 18.16 |verilator@5.052|
| `test_randsequence` | 18.17 18.17.1 18.17.3 |verilator@5.052|
| `test_randsequence_control` | 18.17 18.17.2 18.17.4 18.17.6 18.17.7 |verilator@5.052|
| `test_randsequence_weights` | 18.17.1 18.17 18.17.4 |verilator@5.052|
| `test_rand_join_interleaving` | 18.17.5 18.17 |verilator@5.052|
| `test_randsequence_return_values` | 18.17.7 18.17 18.17.6 |規格のみ|

<a id="chapter-19"></a>

### 第19章

手書きテスト26件。対象の22条項はすべて引用されています。そのうち次の15条項を引用するテストは1件だけです：19.4.1、19.5.1.1、19.5.1.2、19.5.2、19.5.4、19.5.5、19.5.6、19.5.7、19.6.1.3、19.6.1.4、19.6.3、19.8.1、19.9、19.10、19.11.3。

|テスト| `:lrm:` |オラクル|
| --- | --- | --- |
| `test_cg_clocking_event` | 19.3 19.11.1 |verilator@5.052|
| `test_cg_embedded_in_class` | 19.4 19.11.1 |verilator@5.052|
| `test_cg_embedded_inheritance` | 19.4.1 19.4 19.11 19.11.1 19.8 |規格のみ|
| `test_cg_iff_guard` | 19.5 19.11.1 |verilator@5.052|
| `test_cg_fixed_count_bins` | 19.5.1 19.11.1 |規格のみ|
| `test_cg_value_bins_default` | 19.5.1 19.5 19.11.1 19.8 |verilator@5.052|
| `test_cg_bins_with_set_expr` | 19.5.1.1 19.5.1.2 19.5.1 19.8 19.11.1 |規格のみ|
| `test_cg_transition_bins` | 19.5.2 19.11.1 |verilator@5.052|
| `test_cg_auto_bins_max` | 19.5.3 19.7 19.11.1 |verilator@5.052|
| `test_cg_enum_auto_bins` | 19.5.3 19.11.1 |規格のみ|
| `test_cg_wildcard_bins` | 19.5.4 19.11.1 |verilator@5.052|
| `test_cg_ignore_bins` | 19.5.5 19.11.1 |規格のみ|
| `test_cg_illegal_bins_removed` | 19.5.6 19.11.1 |規格のみ|
| `test_cg_bins_value_resolution` | 19.5.7 19.5 19.11.1 |規格のみ|
| `test_cg_cross_coverage` | 19.6 19.11.2 19.11 |規格のみ|
| `test_cg_cross_select_bins` | 19.6.1 19.6.1.1 19.6.2 19.11.2 19.8 |規格のみ|
| `test_cg_cross_with_expression` | 19.6.1.2 19.6.1 19.6.2 19.11.2 |規格のみ|
| `test_cg_cross_set_expression` | 19.6.1.4 19.6.1.3 19.6.1.2 19.11.2 |規格のみ|
| `test_cg_cross_illegal_excluded` | 19.6.3 19.6.1 19.11.2 |規格のみ|
| `test_cg_at_least` | 19.7 19.11.1 |規格のみ|
| `test_cg_start_stop_counts` | 19.8 19.11.1 |規格のみ|
| `test_cg_sample_arguments` | 19.8.1 19.8 19.11.1 |verilator@5.052|
| `test_get_coverage_weights` | 19.9 19.7.1 19.11 19.11.1 |規格のみ|
| `test_option_struct_members` | 19.10 19.7 19.7.1 |規格のみ|
| `test_cg_item_weighted_average` | 19.11 19.11.1 19.7 |規格のみ|
| `test_cg_type_coverage_merge` | 19.11.3 19.7 19.7.1 19.8 19.5.1 |規格のみ|

<a id="chapter-22"></a>

### 第22章

手書きテスト30件。対象の20条項はすべて引用されています。そのうち次の10条項を引用するテストは1件だけです：22.5.3、22.9、22.10、22.14.2、22.14.3、22.14.4、22.14.6、22.14.7、22.14.8、22.14.9。

|テスト| `:lrm:` |オラクル|
| --- | --- | --- |
| `test_resetall_default_nettype` | 22.3 22.8 6.10 |iverilog@13.0 verilator@5.052|
| `test_include_file_declarations` | 22.4 |iverilog@13.0|
| `test_include_guard_twice` | 22.4 22.6 22.5.1 |iverilog@13.0|
| `test_include_guard_two_files` | 22.4 22.5.1 3.12.1 |iverilog@13.0|
| `test_include_nested` | 22.4 |iverilog@13.0|
| `test_compiler_directives` | 22.5.1 22.6 22.7 22.8 |iverilog@13.0|
| `test_compiler_directives_comprehensive` | 22.5.1 22.5.2 22.6 22.7 |iverilog@13.0|
| `test_conditional_compilation_2` | 22.5.1 22.6 |iverilog@13.0|
| `test_define_with_args` | 22.5.1 |iverilog@13.0|
| `test_directive_corner_cases` | 22.5.1 22.6 22.13 |iverilog@13.0|
| `test_directive_nested` | 22.5.1 22.6 |iverilog@13.0|
| `test_ieee_ch22_directives_edge` | 22.5.1 22.6 |iverilog@13.0|
| `test_macro_advanced` | 22.5.1 22.6 |iverilog@13.0|
| `test_macro_args` | 22.5.1 |iverilog@13.0|
| `test_macro_concat` | 22.5.1 |iverilog@13.0|
| `test_macro_redefine_string_literal` | 22.5.1 |iverilog@13.0|
| `test_undef` | 22.5.2 22.6 |iverilog@13.0|
| `test_undefineall` | 22.5.3 22.5.1 22.6 |verilator@5.052|
| `test_conditional_compilation` | 22.6 |iverilog@13.0|
| `test_ifdef_nested` | 22.6 |iverilog@13.0|
| `test_timescale_child_units_in_parent` | 22.7 3.14.2.3 20.3.1 |iverilog@13.0|
| `test_timescale_delay_rounded_to_precision` | 22.7 20.3.3 |iverilog@13.0|
|`test_illegal_default_nettype_none_assign`（規格違反）| 22.8 |iverilog@13.0|
|`test_illegal_default_nettype_none_port`（規格違反）| 22.8 6.10 |iverilog@13.0|
| `test_unconnected_drive` | 22.9 |iverilog@13.0|
| `test_vpi_celldefine` | 22.10 22.3 37.10 |iverilog@13.0|
| `test_pragma_unrecognized` | 22.11 |iverilog@13.0 verilator@5.052|
| `test_line_directive` | 22.12 22.13 |iverilog@13.0 verilator@5.052|
| `test_begin_keywords_1364_2005` | 22.14 22.14.5 |iverilog@13.0 verilator@5.052|
| `test_begin_keywords_versions` | 22.14 22.14.2 22.14.3 22.14.4 22.14.5 22.14.6 22.14.7 22.14.8 22.14.9 |iverilog@13.0 verilator@5.052|

<a id="chapter-24"></a>

### 第24章

手書きテスト18件。対象の6条項はすべて引用されています。そのうち次の1条項を引用するテストは1件だけです：24.3.2。

|テスト| `:lrm:` |オラクル|
| --- | --- | --- |
|`test_illegal_anonymous_program_hierarchical_reference`（規格違反）| 24.3 24.6 |規格のみ|
|`test_illegal_program_always`（規格違反）| 24.3 |iverilog@13.0 verilator@5.052|
|`test_illegal_program_module_instance`（規格違反）| 24.3 |iverilog@13.0 verilator@5.052|
|`test_illegal_program_signal_from_module`（規格違反）| 24.3 23.6 |規格のみ|
| `test_program_automatic_lifetime` | 24.3 13.4.2 6.21 |iverilog@13.0 verilator@5.052|
| `test_program_comprehensive` | 24.3 24.2 4.4 |iverilog@13.0|
| `test_program_end_kills_descendants` | 24.3 9.2.3 |規格のみ|
| `test_program_hierarchical_reference_between_programs` | 24.3 24.5 23.6 |iverilog@13.0|
| `test_program_reactive` | 24.3 24.4 4.4 |iverilog@13.0|
| `test_program_variables` | 24.3 |iverilog@13.0|
| `test_program_reactive_sees_nba` | 24.3.1 4.4.1 4.4.2.6 |規格のみ|
| `test_program_port_reactive` | 24.3.2 24.3.1 4.5 |規格のみ|
| `test_program_stimulus_after_clock_edge` | 24.4 24.3.1 4.4.2.6 |規格のみ|
|`test_illegal_module_calls_program_task`（規格違反）| 24.5 24.3 |規格のみ|
| `test_program_calls_module_task` | 24.5 24.3.1 4.4.2.6 |規格のみ|
| `test_anonymous_program` | 24.6 24.3 3.12.1 |規格のみ|
| `test_exit_outside_program_ignored` | 24.7 24.3 |規格のみ|
| `test_program_exit` | 24.7 24.3 9.2.3 |規格のみ|

<a id="chapter-35"></a>

### 第35章

手書きテスト21件。対象の17条項はすべて引用されています。そのうち次の8条項を引用するテストは1件だけです：35.2.1、35.5.1.1、35.5.1.2、35.5.1.3、35.5.1.4、35.5.1.5、35.6.1.1、35.6.2。

|テスト| `:lrm:` |オラクル|
| --- | --- | --- |
| `test_dpi_one_function_two_imports` | 35.2.1 13.6 35.5.4 35.6 |verilator@5.052|
| `test_dpi_linkage_names` | 35.4 35.5.4 |verilator@5.052|
| `test_dpi_import_zero_time` | 35.5.1.1 35.5.1 10.3.2 4.4.2.3 |verilator@5.052|
| `test_dpi_pure_context_properties` | 35.5.1.3 35.5.2 35.5.3 35.7 |verilator@5.052|
| `test_dpi_chandle_foreign_memory` | 35.5.1.4 6.14 35.5.6 |verilator@5.052|
| `test_dpi_import_task_reentrant` | 35.5.1.5 35.8 35.5.3 |規格のみ|
| `test_dpi_pure_function` | 35.5.2 35.5.4 10.3 |verilator@5.052|
| `test_dpi_import_small_types` | 35.5.5 35.5.6 H.7.4 H.8.7 H.8.9 H.8.10 |verilator@5.052|
| `test_dpi_shortreal` | 35.5.6 H.7.4 H.8.7 H.8.9 6.12 |規格のみ|
| `test_dpi_sized_unpacked_array` | 35.5.6 H.7.6 H.8.7 |verilator@5.052|
| `test_dpi_unpacked_struct` | 35.5.6 H.7.8 H.8.7 |規格のみ|
| `test_dpi_unsigned_types` | 35.5.6 35.5.5 H.7.4 H.8.9 |verilator@5.052|
| `test_dpi_open_array` | 35.5.6.1 35.6.1.1 H.12.1 H.12.2 H.12.3 H.12.7 |verilator@5.052|
| `test_dpi_open_array_2d` | 35.5.6.1 H.12.2 H.12.3 H.7.6 |verilator@5.052|
| `test_dpi_import_output_inout` | 35.6.2 35.5.1.2 35.6.1 H.8.8 H.8.10 |verilator@5.052|
| `test_dpi_export_function` | 35.7 35.5.3 35.4 |verilator@5.052|
| `test_dpi_export_task_time` | 35.8 35.5.3 35.5.4 35.9 |規格のみ|
| `test_dpi_disable_import_task` | 35.9 35.8 35.5.3 |規格のみ|
| `test_dpi_packed_canonical` | H.7.7 H.8.4 H.11.5 35.5.6 |verilator@5.052|
| `test_dpi_context_scope` | H.9.3 35.5.3 H.9.2 |verilator@5.052|
| `test_dpi_logic_values` | H.10.1.1 H.10.1.2 H.7.7 H.8.8 |規格のみ|


<a id="tests-whose-expected-output-follows-the-standard-only"></a>

## 期待出力の根拠が規格のみのテスト

人によるレビューのための一覧です。`:oracle: spec`だけのテスト、つまりIcarus Verilog 13.0もVerilator 5.052も期待出力を出さないテストを挙げます。各リリース版が規格と異なる理由は、[docs/simulator-differences.md](simulator-differences.ja.md)と各テストのコメントにあります。

|章|テスト数|テスト名|
| ---: | ---: | --- |
| 3 | 2 | `test_name_spaces`, `test_timeunit_precedence` |
| 4 | 3 | `test_pli_nba_synch_callback`, `test_reactive_region_set_order`, `test_sched_procedural_assign_deassign` |
| 5 | 1 | `test_string_literal_to_unpacked_byte_array` |
| 6 | 19 | `test_enum_default_and_invalid_index`, `test_enum_wider_than_64_bits_name`, `test_event_variable_alias_null`, `test_illegal_anonymous_struct_not_equivalent`, `test_illegal_interconnect_assigned`, `test_illegal_interconnect_data_type`, `test_illegal_net_type_then_reg`, `test_nettype_initial_value_resolution`, `test_nettype_rename_matches`, `test_nettype_resolution`, `test_shortreal_single_precision`, `test_string_conversion`, `test_string_edge`, `test_string_functions_comprehensive`, `test_string_getc_is_byte`, `test_string_ops_edge_cases`, `test_trireg_default_value_strength`, `test_trireg_holds_charge`, `test_type_operator_matching_types` |
| 7 | 8 | `test_array_index_wider_than_64_bits`, `test_array_map_method`, `test_assoc_allocate_on_write`, `test_assoc_array_unknown_index`, `test_assoc_traversal_narrow_index`, `test_queue_method_edges`, `test_queue_reference_persistence`, `test_tagged_union_packed` |
| 8 | 14 | `test_class_extends`, `test_class_inheritance`, `test_class_inheritance_virtual_super`, `test_illegal_class_implements_type_parameter`, `test_illegal_implements_forward_typedef`, `test_illegal_interface_class_typedef_conflict`, `test_illegal_weak_reference_non_class`, `test_interface_class_cast`, `test_interface_class_randomize`, `test_interface_class_typedef_conflict_resolved`, `test_object_strongly_reachable`, `test_weak_reference_get_clear`, `test_weak_reference_get_id`, `test_weak_reference_wait_cleared` |
| 9 | 9 | `test_always_comb_sensitivity_exceptions`, `test_illegal_always_comb_other_writer`, `test_illegal_always_ff_other_writer`, `test_illegal_always_ff_written_via_function`, `test_illegal_always_latch_other_writer`, `test_process_await_from_fork_child`, `test_process_kill_self`, `test_process_suspend_resume_await`, `test_wait_sequence_triggered` |
| 10 | 4 | `test_alias_part_select_and_ports`, `test_assignment_like_contexts`, `test_net_delay_port_driver_and_undriven`, `test_unpacked_array_concat_rules` |
| 11 | 5 | `test_inside_nested_unpacked_arrays`, `test_memory_invalid_address_2state`, `test_real_operand_result_types`, `gen/ch11/test_gen_xz_cond_07`, `gen/ch11/test_gen_xz_cond_08` |
| 12 | 1 | `test_pattern_matching` |
| 13 | 2 | `test_illegal_function_in_continuous_assign_output`, `test_illegal_ref_in_static_task` |
| 14 | 5 | `test_clocking_input_skew_fractional`, `test_clocking_interface_modport`, `test_clocking_output_net_driver`, `test_clocking_synchronous_events`, `test_global_clocking` |
| 15 | 4 | `test_event_merge`, `test_event_nonblocking_trigger`, `test_event_null_compare`, `test_wait_order` |
| 16 | 41 | `test_assert_immed_2`, `test_clocking_block_assertions`, `test_cover_disable_iff`, `test_cover_property_restrict`, `test_deferred_assertion_flush`, `test_deferred_assertion_per_process`, `test_expect_statement`, `test_global_clocking_sampled_functions`, `test_illegal_multiclock_two_leading_clocks`, `test_illegal_nonoverlapping_antecedent_no_match`, `test_illegal_overlapping_antecedent_empty_only`, `test_illegal_sequence_property_empty_match`, `test_immediate_assertions_2`, `test_inferred_clock_disable`, `test_multiclock_leading_clock`, `test_multiclock_sequences`, `test_past_gating_expression`, `test_procedural_assertion_in_initial`, `test_procedural_assertion_no_glitch`, `test_procedural_concurrent_assertions`, `test_property_abort`, `test_property_implies_iff_followed_by`, `test_property_nexttime_eventually`, `test_property_not_or_and`, `test_recursive_properties`, `test_sampled_in_action_block`, `test_sequence_and_or_intersect`, `test_sequence_consecutive_repetition`, `test_sequence_first_match`, `test_sequence_formal_arguments`, `test_sequence_goto_nonconsecutive`, `test_sequence_instance_vs_triggered`, `test_sequence_local_formal_arguments`, `test_sequence_local_variable_initialization`, `test_sequence_local_variables`, `test_sequence_matched_across_clocks`, `test_sequence_operator_precedence`, `test_sequence_throughout_within`, `test_sequence_triggered`, `test_untyped_formal_arguments`, `test_value_change_first_tick` |
| 17 | 18 | `test_checker_always_comb_output`, `test_checker_always_ff_sampled`, `test_checker_concurrent_assertion`, `test_checker_context_inference`, `test_checker_covergroup`, `test_checker_default_arg_function`, `test_checker_free_variables_assigned`, `test_checker_in_package`, `test_checker_port_connections`, `test_checker_procedural_instance`, `test_checker_reactive_triggered`, `test_illegal_checker_always_ff_blocking`, `test_illegal_checker_free_variable_continuous_assign`, `test_illegal_checker_in_checker_procedure`, `test_illegal_checker_in_fork`, `test_illegal_checker_plain_always`, `test_illegal_checker_variable_hierarchical_write`, `test_illegal_checker_variable_initial_assignment` |
| 18 | 5 | `test_constraint_guard_null`, `test_illegal_solve_before_state_variable`, `test_rand_mode_array_element`, `test_randomize_failure_keeps_values`, `test_randsequence_return_values` |
| 19 | 18 | `test_cg_at_least`, `test_cg_bins_value_resolution`, `test_cg_bins_with_set_expr`, `test_cg_cross_coverage`, `test_cg_cross_illegal_excluded`, `test_cg_cross_select_bins`, `test_cg_cross_set_expression`, `test_cg_cross_with_expression`, `test_cg_embedded_inheritance`, `test_cg_enum_auto_bins`, `test_cg_fixed_count_bins`, `test_cg_ignore_bins`, `test_cg_illegal_bins_removed`, `test_cg_item_weighted_average`, `test_cg_start_stop_counts`, `test_cg_type_coverage_merge`, `test_get_coverage_weights`, `test_option_struct_members` |
| 20 | 10 | `test_array_query_fixed_dimensions`, `test_assert_action_control_tasks`, `test_assertcontrol`, `test_assertion_control_levels_and_scopes`, `test_associative_array_query_functions`, `test_illegal_array_query_variable_dimension`, `test_pla_async_array_plane`, `test_system_call_null_command`, `test_timeunit_timeprecision_functions`, `test_timeunit_unit_root` |
| 21 | 4 | `test_display_format`, `test_format_p_struct`, `test_readmem_multidim_packed`, `test_vcd_dump_readback` |
| 23 | 8 | `test_empty_named_connection_ignores_default`, `test_extern_module`, `test_illegal_defparam_early_resolution`, `test_illegal_interface_port_unconnected`, `test_illegal_named_interface_port_other_type`, `test_interconnect_port_merge`, `test_interconnect_primitive_terminal`, `test_vpi_port_kind_defaults` |
| 24 | 11 | `test_anonymous_program`, `test_exit_outside_program_ignored`, `test_illegal_anonymous_program_hierarchical_reference`, `test_illegal_module_calls_program_task`, `test_illegal_program_signal_from_module`, `test_program_calls_module_task`, `test_program_end_kills_descendants`, `test_program_exit`, `test_program_port_reactive`, `test_program_reactive_sees_nba`, `test_program_stimulus_after_clock_edge` |
| 25 | 4 | `test_illegal_specify_ref_port_terminal`, `test_interface_specify_terminal`, `test_interface_task_export`, `test_modport_clocking_block` |
| 26 | 1 | `test_package_variable_wakes_processes` |
| 27 | 1 | `test_genvar_hierarchical_reference` |
| 28 | 34 | `test_rcmos_reduction`, `test_trireg_charge_decay`, `test_trireg_charge_strength`, `test_trireg_three_delay_form`, `test_wired_logic_strength`, `gen/ch28/test_gen_strength_triand_02`, `gen/ch28/test_gen_strength_triand_03`, `gen/ch28/test_gen_strength_triand_04`, `gen/ch28/test_gen_strength_triand_05`, `gen/ch28/test_gen_strength_triand_06`, `gen/ch28/test_gen_strength_triand_07`, `gen/ch28/test_gen_strength_triand_08`, `gen/ch28/test_gen_strength_trior_02`, `gen/ch28/test_gen_strength_trior_03`, `gen/ch28/test_gen_strength_trior_04`, `gen/ch28/test_gen_strength_trior_05`, `gen/ch28/test_gen_strength_trior_06`, `gen/ch28/test_gen_strength_trior_07`, `gen/ch28/test_gen_strength_trior_08`, `gen/ch28/test_gen_strength_wand_01`, `gen/ch28/test_gen_strength_wand_02`, `gen/ch28/test_gen_strength_wand_03`, `gen/ch28/test_gen_strength_wand_04`, `gen/ch28/test_gen_strength_wand_05`, `gen/ch28/test_gen_strength_wand_06`, `gen/ch28/test_gen_strength_wand_07`, `gen/ch28/test_gen_strength_wand_08`, `gen/ch28/test_gen_strength_wor_02`, `gen/ch28/test_gen_strength_wor_03`, `gen/ch28/test_gen_strength_wor_04`, `gen/ch28/test_gen_strength_wor_05`, `gen/ch28/test_gen_strength_wor_06`, `gen/ch28/test_gen_strength_wor_07`, `gen/ch28/test_gen_strength_wor_08` |
| 29 | 3 | `test_illegal_udp_conflicting_entries`, `test_udp_initial_value_not_delayed`, `test_udp_instance_array_delays` |
| 30 | 4 | `test_illegal_showcancelled_after_path`, `test_negative_pulse_cancelled`, `test_specify_condition_unknown_true`, `test_specify_pulse_filtering` |
| 31 | 18 | `test_illegal_nochange_edge_control`, `test_illegal_period_reference_not_edge`, `test_illegal_width_reference_not_edge`, `test_timing_conditioned_event`, `test_timing_edge_control_specifier`, `test_timing_fullskew_event_based`, `test_timing_nochange`, `test_timing_nochange_window_endpoints`, `test_timing_notifier_x_and_z`, `test_timing_recovery_removal_recrem`, `test_timing_recrem_windows`, `test_timing_setup_hold_notifier`, `test_timing_setuphold`, `test_timing_skew_checks`, `test_timing_timeskew_flags`, `test_timing_timeskew_remain_active`, `test_timing_vector_signal`, `test_timing_width_period_notifier` |
| 32 | 10 | `test_sdf_cond_iopath`, `test_sdf_device_all_paths`, `test_sdf_device_primitive_without_paths`, `test_sdf_increment_absolute`, `test_sdf_label_specparam`, `test_sdf_mtm_spec`, `test_sdf_port_delay`, `test_sdf_scale_factors`, `test_sdf_timing_check_limits`, `test_sdf_width_period_limits` |
| 33 | 14 | `test_config_defparam_precedence`, `test_config_design_top`, `test_config_design_two_tops`, `test_config_hierarchical`, `test_config_instance_deep_path`, `test_config_instance_use`, `test_config_library_binding_format`, `test_config_parameter_override`, `test_illegal_config_cell_library_liblist`, `test_illegal_config_hierarchical_name_in_expression`, `test_illegal_config_instance_inside_other_config`, `test_illegal_config_localparam_not_literal`, `test_illegal_config_package_binding`, `test_illegal_config_two_default_liblists` |
| 35 | 6 | `test_dpi_disable_import_task`, `test_dpi_export_task_time`, `test_dpi_import_task_reentrant`, `test_dpi_logic_values`, `test_dpi_shortreal`, `test_dpi_unpacked_struct` |
| 36 | 6 | `test_vpi_chk_error_callbacks`, `test_vpi_compiletf_sizetf`, `test_vpi_expression_operands`, `test_vpi_systf_argument_on_demand`, `test_vpi_systf_function_in_continuous_assign`, `test_vpi_systf_function_types` |
| 37 | 46 | `test_vpi_active_time_format`, `test_vpi_array_var`, `test_vpi_callback_objects`, `test_vpi_case_loop_force_stmts`, `test_vpi_class_definitions`, `test_vpi_class_obj_id`, `test_vpi_clocking_blocks`, `test_vpi_constant_select`, `test_vpi_constraint_items`, `test_vpi_cont_assign_drivers`, `test_vpi_delay_expressions`, `test_vpi_file_line`, `test_vpi_frames_and_threads`, `test_vpi_generate_scopes`, `test_vpi_instance_arrays`, `test_vpi_interconnect_elements`, `test_vpi_interface_program`, `test_vpi_interface_typespecs`, `test_vpi_is_protected_property`, `test_vpi_iterator_objects`, `test_vpi_let_expr_arguments`, `test_vpi_module_paths`, `test_vpi_module_relations`, `test_vpi_named_events`, `test_vpi_net_properties`, `test_vpi_nettype_declarations`, `test_vpi_packed_array_vars`, `test_vpi_parameters`, `test_vpi_ports`, `test_vpi_prefix_has_actual`, `test_vpi_process_statements`, `test_vpi_property_sequence_decls`, `test_vpi_property_sequence_exprs`, `test_vpi_put_value_side_effect`, `test_vpi_ref_obj_actual`, `test_vpi_relationships_and_tags`, `test_vpi_scopes`, `test_vpi_struct_typespecs`, `test_vpi_systf_argument_expressions`, `test_vpi_time_queue`, `test_vpi_timing_checks`, `test_vpi_type_strings`, `test_vpi_udp_definitions`, `test_vpi_variable_drivers_loads`, `test_vpi_variable_properties`, `test_vpi_virtual_interface_vars` |
| 38 | 8 | `test_vpi_gate_delays`, `test_vpi_get_cb_info`, `test_vpi_get_value_array`, `test_vpi_handle_by_multi_index`, `test_vpi_put_value_array`, `test_vpi_put_value_delay_modes`, `test_vpi_statement_callbacks`, `test_vpi_value_change_event` |
| 39 | 13 | `test_vpi_assertion_callback_scope_removal`, `test_vpi_assertion_callbacks`, `test_vpi_assertion_control`, `test_vpi_assertion_deferred_queue`, `test_vpi_assertion_gclk_future_callback`, `test_vpi_assertion_handles`, `test_vpi_assertion_immediate_callbacks`, `test_vpi_assertion_kill_reset`, `test_vpi_assertion_procedural_queue`, `test_vpi_assertion_step_callbacks`, `test_vpi_assertion_system_control`, `test_vpi_assertion_system_lock_reset`, `test_vpi_assertion_system_vacuous_actions` |
| 40 | 11 | `test_coverage_api_minimum_types`, `test_coverage_control_bad_arguments`, `test_coverage_control_results`, `test_coverage_get_values`, `test_coverage_reset_and_stop`, `test_coverage_root_hierarchy`, `test_coverage_save_merge`, `test_coverage_scope_sums`, `test_vpi_coverage_assertion`, `test_vpi_coverage_control`, `test_vpi_fsm_from_pragmas` |


<a id="plan-for-phases-1-to-4"></a>

## フェーズ1〜4の計画

<a id="phase-1-runners"></a>

### フェーズ1：ランナー

- `tools/suite_results.py`に`:defines:`（空白で区切った`NAME`または`NAME=VALUE`）、`:incdirs:`（テストからの相対ディレクトリ）、`:top_module:`を追加し、すべてのランナーから渡します。Icarus Verilogは`-D`、`-I`、`-s`、Verilatorは`-D`、`-I`、`--top-module`、kirimasimは`+define+`、`+incdir+`、`--top=`です（kirimasimのCLI.mdに記載）。`:args:`、`:files:`、`:expected_exit:`と規格違反の設計の扱いは変えません。
- README.md："Metadata"に新しいフィールドと、ランナーでの使い方を書きます。
- 新しいフィールドごとに小さなテストを1件用意します。`:defines:`で渡したマクロの値、`:incdirs:`で見つかる`` `include ``、最上位の候補が2つあり`:top_module:`で一方を選ぶ設計です。ほかのフィールドには既にテストがあります。

<a id="phase-2-lint-and-template"></a>

### フェーズ2：lintとひな型

- `tools/lint_metadata.py`。check.ymlのreadmeジョブで実行します。検査するのは、必須のフィールド、使える値、`1800-2023 N.N...`の形式で最初の章がディレクトリと一致する`:lrm:`、`:tags:`、xやzのリテラルがあるのに`:fourstate: no`としていないか、空でない既存のファイルを指す`:expected_stdout:`、`:type: elaboration`と`:expected_stderr_regex:`がある場合だけの`:should_fail_because:`です。"Contributing"の規則のうちスクリプトで調べられるもの（行の長さ、Verilatorという語で始まるコメント行の禁止、時刻を出力するときの`` `timescale ``）も検査します。既存のテストが該当した場合は一覧にするだけで、変更しません。
- `tools/new_test.py ch16 test_name --lrm "16.9.3"`は、ヘッダと空の`.expected`を作ります。使い方はREADME.mdの"Contributing"に書きます。

<a id="phase-3-tests"></a>

### フェーズ3：テスト

- 3-1：規格違反の設計を20件以上追加します。まず、上の表でテストがない3つの規則（`:final`、パック配列のreal、always_comb内の遅延）、次に同じ種類のほかの規則を、規格に基づいて書きます。kirimasimの`tests/suite/`には期待するエラー付きの規格違反の設計があります。移植するときは、このスイートの形式に書き直します。
- 3-2：上の項目のテストを`tests/ch4`に30件以上追加します。特に、ノンブロッキング更新と`wait`、`#0`の連鎖、遅延0のループ、関数内のfork-join_noneを扱います。どれも規格が順序を定めているものに限ります。
- 3-3：64ビットより広い値を扱う生成器を`generators/`に追加します。`width_sign`が使わない経路（関数の結果、`?:`の両方の枝、refとoutputの引数、タスクの引数、`+:`・`-:`・変数の添字による部分選択、部分書込み、連結と複製、64を超えるシフト、比較、`%h`、`%b`、`%d`、`$bits`）を通します。2状態と4状態、符号付きと符号なしを扱い、上位の部分にxとzを置きます。`tests/gen/`に約40ファイルを書き出し、再生成できるように生成器を残します。
- 3-4：上の表でテストがない機能です。三重引用符の文字列、`` `ifdef ``の式、`:final`、`:initial`、`:extends`、配列メソッドのindex引数、`rand real`、`[a +/- b]`と`[a +%- b]`、`type(this)`、distの`default :/`、`super.new(default)`、`union soft`を扱います。それぞれに合法なテストを用意し、条項に規則があれば規格違反の設計も用意します。既にテストがある機能(`map（）`、`$timeunit`、`$timeprecision`、`$stacktrace`、`weak_reference`、covergroupの`extends`)は、テストがない条項がある場合だけ追加します。
- 3-5：約10件のテストを追加します。`:args:`（`$value$plusargs`の各書式、複数が一致する場合の最初のもの、一致がない場合の0）、`:defines:`、`:incdirs:`、`:files:`（別々のファイルにあるパッケージとインタフェース、複数のコンパイル単位と`$unit`（3.12.1）。ツールがファイルをどうまとめるかには依存させません）、`:top_module:`です。

<a id="phase-4-nightly-ratchet-optional"></a>

### フェーズ4：Nightlyの後退検査（任意）

nightly.ymlに追加するジョブです。`results`ブランチにある前回の実行（`latest/kirimasim.json`）で一致したkirimasimのテストが、一致しなくなると失敗します。新しいテストと未対応のテストでは失敗しません。前回の実行がなければ検査を飛ばします。

各フェーズでは、すべてのテストをIcarus VerilogとVerilatorのランナーで実行し、READMEの表とカタログをスクリプトで更新して、1つのコミットにします。依頼があるまでpushしません。

<a id="final-report"></a>

## 最終報告

上のフェーズは2026-10-21に、それぞれローカルのコミットとして実施しました。ce32c60（この棚卸し）、b82e845（フェーズ1）、5a86259（フェーズ2）、59d87b3・afc9988・78194e0・05507ef・87fbcac（フェーズ3-1〜3-5）、66fa34f（フェーズ4）と、この報告を追加するコミットです。

<a id="tests-added"></a>

### 追加したテスト

136件です。87件は実行するテスト（simulation）、49件は`generators/wide_paths.py`による生成テストで、47件は規格違反の設計です。オラクルの列は`:oracle:`に従い、「両方」は`iverilog@13.0 verilator@5.052`を指します。

|章|テスト数|両方|Icarus Verilog 13.0のみ|Verilator 5.052のみ|規格のみ|規格違反の設計|生成|
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 30 | 24 | 2 | 2 | 2 |||
| 5 | 2 | 1 || 1 || 1 ||
| 6 | 11 | 1 | 8 | 2 || 4 | 7 |
| 7 | 19 | 1 | 8 | 8 | 2 | 3 | 14 |
| 8 | 16 | 2 | 1 | 8 | 5 | 12 ||
| 9 | 4 || 4 ||| 4 ||
| 11 | 15 || 14 || 1 || 14 |
| 12 | 1 |||| 1 | 1 ||
| 13 | 18 | 2 | 6 | 8 | 2 | 4 | 14 |
| 18 | 4 ||| 1 | 3 | 2 ||
| 21 | 2 | 2 ||||||
| 22 | 9 | 7 || 2 || 2 ||
| 23 | 2 | 2 ||||||
| 25 | 1 ||| 1 ||||
| 26 | 2 | 1 | 1 ||| 1 ||
|合計| 136 | 43 | 44 | 33 | 16 | 34 | 49 |

表の規格違反の設計は、フェーズ3-1（22件）と3-4（12件）のものです。テストのほかに、すべてのランナーに3つのメタデータフィールド（`:defines:`、`:incdirs:`、`:top_module:`）を追加しました。また、`tools/lint_metadata.py`と`tools/lint_baseline.txt`、`tools/new_test.py`、`tools/results_ratchet.py`、Nightlyのkirimasimジョブの後退検査を追加しました。

<a id="where-the-work-followed-the-existing-conventions"></a>

### 既存の慣習に従った箇所

このファイルの最初の表のほかに、次の箇所があります。

- フェーズ3は1つのコミットではなく、部分ごとに分けて5つのコミットにしました。
- フェーズ3-3は約40ファイルではなく、7系列×7種類の幅で49ファイルです。
- フェーズ3-5では、21.6のテストが既に確認していること（`$value$plusargs`の各書式、最初の一致、一致なし、`$test$plusargs`の前方一致）は繰り返しませんでした。ファイルをまたぐ`$unit`は扱っていません。ファイルをどのようにコンパイル単位にまとめるかはツールが決めることであり（3.12.1）、スイートはそれに依存しないためです。
- lintは、`tools/lint_baseline.txt`にない問題だけで失敗します。規則に反する既存のテストは、変更せずに報告だけします。

<a id="where-icarus-verilog-130-and-verilator-5052-disagreed"></a>

### Icarus Verilog 13.0とVerilator 5.052の結果が異なった箇所

両方のリリース版が出力または判定まで進み、結果が異なったテストです。条項の記述に従って判断しました。各箇所はdocs/simulator-differences.mdに記載しています。

|テスト| Icarus Verilog 13.0 | Verilator 5.052 |条項|
| --- | --- | --- | --- |
| `ch4/test_sched_strobe_after_zero_delays_and_nba` |規格どおり|`$strobe`がノンブロッキング更新前の値を表示する| 21.2.2, 4.4.2.9 |
| `ch4/test_sched_monitor_once_per_time_step` |規格どおり|`$monitor`が、`#0`の後の書込みより前の値を表示する| 21.2.3, 4.4.2.9 |
| `ch4/test_sched_fork_join_none_in_function` |生成したプロセス内の遅延を拒否する|規格どおり| 13.4.4 |
| `ch4/test_sched_disable_fork_in_called_task` |タスク内のdisable forkが、呼出し元の子プロセスを終了させない|規格どおり| 9.6.3 |
| `ch8/test_type_this` |type(this)に未対応|静的メソッド内のtype(this)を拒否する| 6.23, 8.11 |
| `gen/ch7/test_gen_wide_select_*_2state` |パック配列の変数の添字による書込みを拒否し、その後、内部アサーションで停止する|規格どおり| 7.4.5, 11.5.1 |
|`ch13/test_illegal_function_fork_join_any`、`ch12/test_illegal_break_in_fork_to_outer_loop`と、次の一覧にあるほかのテスト|受理・拒否は次の一覧のとおり|||

このほかに2件の不一致がありましたが、最初に書いた形ではテストにしませんでした。`ch4/test_sched_deferred_action_arguments`は、最初の期待値が誤っていました。16.4によれば、遅延アサーションのアクションブロックの値渡しの引数は、アサーションの式と同時に評価されます。このことと、const ref引数の動作を示すようにテストを書き直しました。Verilatorはアクションブロックをすぐに実行し、Icarus Verilogは遅延アサーションに対応していません。もう1件は、ツールのオプションで定義したマクロをソース内で再定義するテストで、採用しませんでした。Icarus Verilogはソースの定義を、Verilator（とkirimasim）はオプションの定義を残しますが、規格はオプションの扱いをツールに任せているためです。

<a id="illegal-designs-that-a-release-accepts"></a>

### リリース版が受理する規格違反の設計

- Icarus Verilog 13.0：`ch13/test_illegal_function_fork_join_any`と`ch12/test_illegal_break_in_fork_to_outer_loop`を受理します。`ch6/test_illegal_dynamic_array_element_continuous`では内部アサーションで停止します。
- Verilator 5.052：`ch7/test_illegal_packed_array_of_real`、`ch9/test_illegal_always_comb_delay`、`ch9/test_illegal_always_comb_event_control`、`ch9/test_illegal_always_comb_fork_join`、`ch9/test_illegal_always_latch_delay`、`ch13/test_illegal_ref_in_static_function`、`ch8/test_illegal_global_constant_assigned_in_constructor`、`ch8/test_illegal_static_instance_constant`、`ch6/test_illegal_enum_sized_literal_width`、`ch12/test_illegal_break_in_fork_to_outer_loop`、`ch26/test_illegal_local_declaration_after_import`、`ch8/test_illegal_final_pure_virtual`。

Icarus Verilog 13.0による拒否のうち12件は、未対応の構文が原因で、それがテストの示す行に当たったものです（`:final`、`:initial`、`:extends`、`type(this)`、`static const`、ref引数、`` `ifdef ``の式、制約、キューの`sum`、`super.new`の`default`）。各テストのコメントにそのことを書いています。Checkワークフローはこれらを NOW MATCHES と表示し、現在は38行あります。

<a id="existing-tests-that-the-lint-flags"></a>

### lintが指摘する既存のテスト

`tools/lint_baseline.txt`には378件の問題があります。どれも変更していません。

- width：コメント行が80桁を超えるか、コード行が100桁を超えるテストが368件。Contributingにこの規則ができる前に書いたものです。
- fourstate：`ch5/test_operator_token_lengths`、`ch19/test_cg_wildcard_bins`、`ch20/test_pla_async_array_plane`、`ch37/test_vpi_case_loop_force_stmts`は、`:fourstate: no`なのにx、z、`?`のリテラルがあります。
- chapter：`ch35/test_dpi_context_scope`、`ch35/test_dpi_logic_values`、`ch35/test_dpi_packed_canonical`は最初に附属書Hの条項を引用し、`ch36/test_vpi_systf_argument_on_demand`は最初に第37章の条項を引用しています。
- timescale：`ch21/test_display_format_edge_cases`は時刻0の`%t`を出力し、`ch37/test_vpi_active_time_format`は`$timeformat`を呼びますが、どちらにも`` `timescale ``がありません。この検査は目安で、どちらの出力も時間単位には依存しないようです。

<a id="tests-whose-expected-output-follows-the-standard-only-1"></a>

### 期待出力の根拠が規格のみのテスト

既存のものは、上の章別の一覧にあります。この作業で16件が加わりました：`ch4/test_sched_deferred_action_arguments`、`ch4/test_sched_nonblocking_event_trigger`、`ch7/test_array_method_index_argument`、`ch7/test_illegal_iterator_argument_without_with`、`ch8/test_illegal_final_pure_virtual`、`ch8/test_illegal_static_instance_constant`、`ch8/test_illegal_super_new_default_without_default`、`ch8/test_super_new_default`、`ch8/test_type_this`、`ch11/test_inside_tolerance_ranges`、`ch12/test_illegal_break_in_fork_to_outer_loop`、`ch13/test_illegal_ref_in_static_function`、`ch18/test_dist_default_weight`、`ch18/test_illegal_dist_two_defaults`、`ch18/test_rand_real_constraint`、`gen/ch13/test_gen_wide_subroutine_w65_4state`。

<a id="kirimasim-on-the-new-tests"></a>

### 新しいテストでのkirimasimの結果

kirimasimのローカルビルド（コミット8b23f517c274）では、136件のうち125件が一致しました。8件は未対応の機能を使い、3件は結果が異なります。

- `ch13/test_illegal_function_fork_join_any`：テストが示す行は`fork`（22行目）ですが、kirimasimは`join_any`（25行目）でエラーを報告します。kirimasimに合わせてテストを変えることはしませんでした。エラーの場所は文の始まりであるforkです。その後、`ch13/test_illegal_function_fork_join`もforkだけを示すように変更しました。kirimasimはこちらも`join`で報告するため、一致しなくなりました。kirimasimのissue [#34](https://github.com/kurochan001/kirimasim/issues/34)で、両方のエラーをforkの位置で報告するよう求めています。
- `ch26/test_illegal_local_declaration_after_import`：kirimasimは`limit`をimportする参照（25行目）を報告します。26.3で規格違反になるのは、その後のローカル宣言（26行目）です。
- `ch21/test_plusargs_key_from_variable`：21.6は整数型の変数をplusargの文字列に使うことを認めていますが、kirimasimは受け付けません。

<a id="versions-of-the-local-simulators"></a>

### 使用したシミュレータの版

`PATH`上の`iverilog`は14.0（devel）です。オラクルの実行には、すべて`--iverilog-bin`で指定したIcarus Verilog 13.0（stable）（v13_0）を使いました。Verilatorは5.052 2026-09-05です。

<a id="tests-added-after-this-report"></a>

## この報告の後に追加したテスト

以下のテストは、上の報告の後、2026-10-22に追加しました。報告の作業の後でテストが最も少なかったのは、第3、14、17、24、26、29、32、33、36、39、40章です。その後の2つのコミット`b43cfa4`（12件）と`3c2472f`（7件）で、これらの章に19件を追加しました。この時点でスイートのテストは3699件です。

|章|テスト数|内容|
| ---: | ---: | --- |
| 3 | 2 |`timeprecision`と`timeunit`の順序、`$unit`を通して共有する状態|
| 14 | 2 |クロッキングの既定のスキュー、`iff`で条件を付けたクロッキングイベント|
| 17 | 3 |チェッカ内の`always_latch`とgenerateループ、関数内にチェッカのインスタンスを置く規格違反|
| 24 | 3 |タスク内の`$exit`、programインスタンスの状態とパラメータ、programのfinal手続き|
| 26 | 2 |`export *::*`、インタフェースのヘッダでのimport|
| 29 | 1 |順序UDPのインスタンスの立上り遅延と立下り遅延|
| 32 | 2 |SDFファイルの`TIMESCALE`、未知の`COND`条件|
| 33 | 1 |cell規則より優先されるinstance規則|
| 36 | 1 |program内とfinal手続き内で使うユーザ定義システムタスク|
| 39 | 1 |cover propertyの`cbAssertionSuccess`コールバック|
| 40 | 1 |カバレッジ関数のスコープに指定したインタフェースのインスタンス|

`:oracle:`で分けると、Icarus Verilog 13.0で確認したものが7件、Verilator 5.052（シード1と7）が7件、規格だけに基づくものが5件です。1件は規格違反の設計、2件はVPIのCコードを持ち、2件はxまたはzの値に依存します。

これらのテストで、リリース版が規格と異なる箇所が4つ見つかりました。すべて[simulator-differences.md](simulator-differences.ja.md)に記載しています。

- Verilator 5.052：タスク内で`$exit`を呼ぶと、programのinitial手続きを終了せず、タスクから戻るだけです（24.7）。
- Verilator 5.052：遅延を2つ指定した順序UDPのインスタンスが、どちらの遅延も使わず、クロックエッジで出力を変えます（29.8）。
- Icarus Verilog 13.0：SDFファイルの`TIMESCALE`を無視し、遅延値を設計の時間単位で読みます（32.3）。
- Icarus Verilog 13.0：SDFの`COND`の条件が未知の場合に偽として扱います。規格では真です（30.4.4.1、32.4.1）。

<a id="six-more-tests"></a>

### さらに6件のテスト

3つ目のコミット`b0994fd`で、テストが最も少ない章に6件を追加しました。この時点でスイートのテストは3705件です。Verilatorは初期化していない変数に乱数の初期値を与えるため、シード7で`test_program_clocking_output`の結果が変わりました。そこで`0641d74`で、このテストの出力ポートを初期化しました。

|章|テスト数|内容|
| ---: | ---: | --- |
| 3 | 2 |コンパイル単位スコープでのimport、パッケージ内のクラスの時間単位|
| 24 | 1 |program内のクロッキングブロックとその出力スキュー|
| 36 | 1 |always手続きから呼ぶユーザ定義システムタスク|
| 39 | 1 |cover propertyのすべての評価試行での`cbAssertionStart`コールバック|
| 40 | 1 |カバレッジ関数のスコープに指定したprogramのインスタンス|

第3章の2件は、オラクルにIcarus Verilog 13.0とVerilator 5.052の両方を記録しています。第36章のテストはIcarus Verilog 13.0、第24章のテストはVerilator 5.052、第39章と第40章のテストは規格だけに基づきます。シミュレータの新しい差異は見つかりませんでした。

<a id="five-more-tests"></a>

### さらに5件のテスト

4つ目のコミット`fea36a2`で5件を追加しました。この時点でスイートのテストは3710件です。

|章|テスト数|内容|
| ---: | ---: | --- |
| 3 | 1 |インタフェース内のタスクの時間単位|
| 24 | 1 |program内のクロッキングブロックの入力スキュー|
| 36 | 1 |クラスのメソッドから呼ぶユーザ定義システムタスク|
| 39 | 1 |VPIによる即時アサーションの無効化|
| 40 | 1 |カバレッジ関数のスコープに指定したパッケージ|

第3章のテストは、オラクルにIcarus Verilog 13.0とVerilator 5.052の両方を記録しています。第36章のテストはIcarus Verilog 13.0、第24章のテストはVerilator 5.052、第39章と第40章のテストは規格だけに基づきます。シミュレータの新しい差異は見つかりませんでした。

<a id="three-more-tests"></a>

### さらに3件のテスト

5つ目のコミット`4ff57d6`で3件を追加しました。この時点でスイートのテストは3713件です。

|章|テスト数|内容|
| ---: | ---: | --- |
| 32 | 1 |SDFファイルで別々に書いた`SETUP`と`HOLD`|
| 33 | 1 |パラメータを上書きしてインスタンスを束縛するcell規則|
| 39 | 1 |即時のassert文、assume文、cover文のVPIハンドル|

3件とも、Icarus Verilog 13.0でもVerilator 5.052でも期待出力が得られないため、規格だけに基づきます。シミュレータの新しい差異は見つかりませんでした。

<a id="three-further-tests"></a>

### 続けて追加した3件のテスト

6つ目のコミット`c7d3edb`で3件を追加しました。この時点でスイートのテストは3716件です。

|章|テスト数|内容|
| ---: | ---: | --- |
| 3 | 1 |programの時間単位|
| 39 | 1 |一致しないcoverでは失敗のコールバックが呼ばれないこと|
| 40 | 1 |停止した後のカバレッジの保存|

第3章のテストはVerilator 5.052で期待出力が得られます。第39章と第40章のテストは規格だけに基づきます。シミュレータの新しい差異は見つかりませんでした。

<a id="three-tests-of-sdf-vpi-and-coverage"></a>

### SDF、VPI、カバレッジの3件のテスト

7つ目のコミット`f6b1fab`で3件を追加しました。この時点でスイートのテストは3719件です。

|章|テスト数|内容|
| ---: | ---: | --- |
| 32 | 1 |SDFファイルの`RECREM`|
| 36 | 1 |generateブロックから呼ぶユーザ定義システムタスク|
| 40 | 1 |インスタンスのないモジュール定義に対して返す`NOCOV`|

第36章のテストはIcarus Verilog 13.0で期待出力が得られます。第32章と第40章のテストは規格だけに基づきます。シミュレータの新しい差異は見つかりませんでした。

<a id="61-more-tests"></a>

### さらに61件のテスト

最後に61件をまとめて追加し、追加の合計は100件（39 + 61）になりました。テストが最も少ない章に書いたものです。

|章|テスト数|内容|
| ---: | ---: | --- |
| 3 | 7 |時間単位と時間精度。単位より粗い精度を指定する規格違反を含む|
| 14 | 14 |クロッキングブロックの入力・出力・既定・エッジ指定のスキュー|
| 17 | 6 |チェッカのポート、always手続き、generate内のインスタンス、コンテキスト|
| 24 | 6 |programのポート、initial手続きとfinal手続き、クロッキング、`$exit`|
| 26 | 6 |明示的なimportとワイルドカードのimport、export、ヘッダでのimport|
| 29 | 12 |UDPの遅延、エッジ記号、初期値、表の照合|
| 36 | 5 |タスク、fork、起動時、compiletfから呼ぶシステムタスク|
| 39 | 3 |アサーションのシステム制御、手続きアサーションのコールバック、インスタンスごとの制御|
| 40 | 2 |カバレッジのリセットとマージ、定義またはインスタンスを指定した制御|

`:oracle:`で分けると、Icarus Verilog 13.0で確認したものが33件、Verilator 5.052が21件、規格だけに基づくものが7件です。2件は規格違反の設計です。リリース版が規格と異なる箇所がさらに3つ見つかり、すべて[simulator-differences.md](simulator-differences.ja.md)に記載しています。Verilatorの明示的なimportの優先順位（26.3）とprogram内のforkからの`$exit`（24.7）、Icarus Verilogのパッケージ名を指定したワイルドカードexport（26.5）です。

<a id="12-second-tests-for-the-priority-queue"></a>

### 優先一覧の条項に追加した2件目のテスト12件

検査深度の報告では、テストが1件だけで、しかも規格だけに基づく条項が68件ありました。最初の分として、そのうち12件に2件目のテストを追加しました。

|条項|新しいテスト|オラクル|
| ---: | --- | --- |
| 4.9.2 | `ch4/test_sched_procedural_assign_part_select` |両方|
| 7.8.7 | `ch7/test_assoc_allocate_on_write_types` | Verilator |
| 7.10.2.1 | `ch7/test_queue_size_method` |両方|
| 7.10.2.2 | `ch7/test_queue_insert_positions` |両方|
| 7.10.2.4 | `ch7/test_queue_pop_front_order` |両方|
| 7.10.2.5 | `ch7/test_queue_pop_back_order` |両方|
| 10.10.2 | `ch10/test_unpacked_concat_vector_string` |両方|
| 14.7 | `ch14/test_clocking_scope_names` | Verilator |
| 14.9 | `ch14/test_clocking_interface_plain_port` | Verilator |
| 14.15 | `ch14/test_clocking_event_controls` | Verilator |
| 21.4.3 | `ch21/test_readmemh_address_range` |両方|
| 33.7 | `ch33/test_config_binding_nested` | Verilator |

優先一覧の条項は68から55に、テストが1件だけの条項は191から177に、規格だけに基づくテストしかない条項は265から252に減りました。両方のリリース版をオラクルに持つテストは164から171に増えました。次は残りの55条項を続けて扱います。

条項の本文は`%L`も求めています。`ch33/test_config_binding_upper`でこれを追加し、オラクルにVerilatorを記録しました。この時点でスイートのテストは3793件です。

<a id="clause-text-corrections"></a>

### 条項の本文に基づく修正

IEEE 1800-2023のPDFで条項の本文を読み、メタデータに修正すべき点が3つ見つかりました。

- `3.11`は「Overview of hierarchy」で、最上位モジュールの動作を定めるものではありません。`test_top_level_instances`を`ch23`に移して`23.3.1`を引用するようにし、`3.11`のタグは`none`に戻しました。テストが1件だけの条項が178ではなく177なのは、これが理由の一つです。
- `37.69`は「Repeat control」です。引用しているテストは正しく、条項の一覧にも加えました。
- `21.7.1.1`〜`21.7.1.4`と`21.7.1.6`が扱うのは、`$dumpfile`、`$dumpvars`、`$dumpoff`/`$dumpon`、`$dumpall`、`$dumpflush`の制御で、VCDファイルの内容ではありません。そのため対象に戻しました。`dump`タグを残すのは、`21.7.1.5`（`$dumplimit`）と、どのテストも読まないVCDの内容の条項だけです。
- `21.7.2.1`〜`21.7.2.3`と`21.7.5`はVCDの内容の条項ですが、`test_vcd_dump_readback`が読み戻しているので、`dump`タグを外しました。READMEにも、この4つが対象であることを書いています。
- `8.30.1`は概要ですが、`weak_reference`の型パラメータはクラス型でなければならないとも書いており、これは動作の規定です。`none`タグを外しました。`25.3.3`は例とされていますが、非ANSIのポートリストで汎用インタフェース参照を使うのは規格違反だとも書いています。こちらも`none`タグを外しました。
- `25.7.2`と`25.7.3`は、modport内のタスクとタスクのexportの例で、動作の規定ではありません。これらを引用していた2件のテストは、代わりに25.5を引用します。
- `25.3.1`はインタフェースを使わない例、`34.5.x.1`は対象外の第34章の構文の節です。どちらも条項の一覧に加え、それぞれ`none`と`excluded`のタグを付けました。

<a id="vpi-object-model-and-binding-properties"></a>

### VPIのオブジェクトモデルと束縛のプロパティ

VPIの文に関する11条項（37.55、37.62、37.66、37.67、37.70、37.71、37.73、37.74、37.77、37.78、37.83）と、33.7のプロパティ`vpiLibrary`、`vpiCell`、`vpiConfig`は、どのリリース版でも実行できません。規格だけに基づく3件のテストで扱います。1件は文の型を列挙し、1件は属性オブジェクトを読み、1件はモジュールの3つのプロパティを読みます。`tools/clauses.txt`にこの11条項を戻しました。そのため検査深度の報告では、テストが1件で規格だけに基づく条項が11件増えます。2件目のテストを作るには、VPIに対応したシミュレータが必要です。

<a id="review-fixes-of-2026-10-22"></a>

### 2026-10-22のレビューによる修正

[test-content-review-20261022.md](test-content-review-20261022.md)の内容レビューで、24件のテストに12の問題が見つかりました。すべて修正しました。

- F01：部分選択への手続き的なassignは、`ch10/test_sched_procedural_assign_part_select`で規格違反の設計として扱うようにしました。条項の一覧とシミュレータの差異の資料には、Icarus Verilog 13.0とVerilator 5.052がこれを受理することを書いています。
- F02：パッケージのexportの2件のテストは、再エクスポートする名前を明示的にimportするようにしました。両方のリリース版で再現し、26.6を引用しています。
- F03：programとチェッカのテストで、outputが駆動する変数の宣言から初期値を取り除きました。
- F04：programのテストで、モジュール側の観測が終わるまで2つ目のinitial手続きを動かしておくようにしました。24.3の暗黙の終了で観測が打ち切られないようにするためです。
- F05：カバレッジ保存のテストで、予約語の`before`を`value_before`に変えました。
- F06：VPIの文のテストで、expect文にクロック`@(posedge en)`を明示しました。
- F07：contextのテストの速い方のチェッカは、時刻42のエッジを過ぎるまで`fast_ok`を0に保つようにしました。
- F08：VPIの9つのCファイルは、38.11の規定どおり、`vpi_get_str()`の結果を次の呼出しの前にコピーするようにしました。
- F09：再入可能なDPIのテストで、exportする待機タスクをautomaticにしました。
- F10：setup違反は、データが変わる時刻7ではなく、基準エッジの時刻10で報告されるように直しました。
- F11：recremの検査は`(d, posedge clk, ...)`を使い、RECREMは別にある`$removal`の検査にも注釈を付けます。notifierの期待値を更新しました。
- F12：カバレッジ定義のテストは、どの制御や問合せでも`SV_COV_ERROR`を不合格にします。`SV_COV_NOCOV`と`SV_COV_PARTIAL`は認めます。すべてにERRORを返す実装は合格できなくなりました。

[test-content-review-followup-20261022.md](test-content-review-followup-20261022.md)の追加レビューで、残っていた3点が見つかり、すべて修正しました。

- R01：programのクロッキングの2件のテストで、programのoutput仮引数に初期値を与えました。時刻6でq=0、時刻8でq=1を再び観測できます。
- R02：カバレッジ定義のテストは、STARTがNOCOVやPARTIALを返しても受け入れ、ERRORのときだけ失敗します。
- R03：2つの問合せの値を比べる前に、どちらもERRORでないことを確認します。定義全体のstartとstopも検査します。

<a id="matching-rounds-of-2026-10-25-and-2026-10-26"></a>

### 2026-10-25と2026-10-26の照合

保留していた13のバッチ（p01、p05、p07、p12、p09、p10、p13、p15と、附属書のバッチa01-a05、g05、g08、g09、h01、h02）を独立に検証して取り込みました。提案1388件のうち1365件を採用し、23件を却下しました。新しいテストは620件です。記録には、取り込む前に不具合のあるテスト18件を直したとあります。ただし、挙げられた内訳の合計は17件です（`input var`のポート8件、診断の行4件、コメントの行幅1件、`:oracle:`の記載3件、条項の引用1件）。差の理由は元の記録に書かれていません。意味の誤りが残る4件のテストは取り込みませんでした。ch22のインクルード用ファイルを復元したため、既存の対応10件でインクルードディレクトリのダイジェストが変わりました。ハッシュを計算し直して再実行し、理由をベースラインの更新に記録しています。

次の作成作業で、ヘッダと分布のテストを18件追加しました。K.2（31件を採用）、I.3（55件）、N.2（7件）です。配列パターンの期待値が逆になっていたI.3のテスト1件は除きました。

別の作成作業で、アサーション制御（20.11、42件を採用）、カバレッジの制御とVPIのカバレッジ（40.3.2.1/40.5.2、20件）、チェッカの宣言（17.2/17.3/17.7.2、29件）、1364との互換性（36.12.1、8件）のテストを30件追加しました。programの暗黙の終了に頼るチェッカのテスト1件は除きました。

最後の作業では、附属書Aの文法を4つに分けて扱いました。提案517件のうち369件の対応を登録し、独立したレビューの後に93件のテストを残しました。期待値の誤りや規格違反の構文があるテスト15件は取り込みませんでした。修正した5件のテストは、先に検証し直しました。これで対応済みは12319行中9244行（75.04%）となり、目標の75%を超えました。

続いて、実行結果の監査としてスイート全体を実行しました。規格だけに基づくとしていたテストのうち277件で、出力または診断が既にIcarus Verilog 13.0と一致していました。これらには`iverilog@13.0`を記録し、対応する要求を実行確認済みに数えます。Verilatorと一致したものはありませんでした。

候補のテストがある4つの区間（33.4.1-37.10、37.12-37.32、37.33-38.31、38.32-40.4.5）をさらに照合し、60件の対応を採用して、275件の観測を保留しました。

p01-p04（3.4-6.11.1、6.12-7.7、7.8-9.2.2.2、9.2.2.2.1-11.5.1）の照合では、99件の対応を採用し、334件の観測を保留しました。

p05-p08（11.5.2-14.16、14.16.1-16.13.5、16.13.6-18.5.6、18.5.7.1-19.7）の照合では、89件の対応を採用し、388件の観測を保留しました。

p09-p12（19.7.1-21.7.1.1、21.7.1.2-23.3.2、23.3.3-26.5、27.3-33.3.1）の照合では、93件の対応を採用し、395件の観測を保留しました。

90%を目標とする作業は、p17-p18の照合と、g・hの区分の新しいテストから始めました。320件の対応を採用し、137件のテストを追加しました。

第2回は第16、19、21章を扱い、98件の対応を採用して、レビュー後に57件のテストを残しました。

第3回は第18、23、37章のテストの下書きを仕上げ、181件の対応を採用して、65件のテストを残しました。

第4回は第38章、第6/7/8章、第11/9/4章、第20/31/32/33/35/40章を扱い、157件の対応を採用し、51件の観測を保留して、93件のテストを残しました。

第5回は第37章、第38/17章、第16/18章、附属書A/H、第6/7/8/9章の残りの要求を扱い、144件の対応を採用して、97件のテストを残しました。

第6回は第37章、第38/17章、第16/12章、附属書A/H、第21/19章、第6/35/23章の残りの要求を扱い、91件の対応を採用して、51件のテストを残しました。

第7回は第6/8/11/13章、第19/21/40章、第37/17章、第38/16章のまとまりで途中だった下書きをレビューし、40件の対応を採用して、35件のテストを残しました。

第8回は、既存のテストが条件の一部しか観測していない要求に、補うテストを書きました。29件の対応を採用して、18件のテストを残しました。

形式検証の第1回では、`:type: formal`とランナーrun_sby.pyを追加し、既存のSymbiYosysの40ケースを附属書Fの要求に対応付けました。第2回ではF.3.4.3の21ケースを追加し、新しい対応18件を採用しました。

形式検証の第3回では、F.3.4.2とF.5.2の20ケースを追加し、新しい対応19件を採用しました。

形式検証の第4回では、F.5.3.1の17ケースを追加し、新しい対応16件を採用しました。

形式検証の第5回では、nonvacuityの関係とF.5.3.3の9ケースを追加し、新しい対応9件を採用しました。

形式検証の第6回では、F.3、F.5.1、F.5.4-F.5.6、F.6、F.7の93ケースを追加し、新しい対応91件を採用しました。

形式検証の第7回では、F.4.1/F.4.2の平坦化の規則と、F.4/F.4.3の宣言と代入の書換えに40ケースを追加してF.4を終え、新しい対応40件を採用しました。

形式検証の第8回で附属書Fを終えました。F.2のモデル、F.3.2/F.3.3の表記、F.5の語の演算、代入と宣言の残りの規則、accept_on、F.3.4.6のfree checkerの書換えに19ケースを追加しました。附属書Fの要求253件は、すべて対応付け済みです。

続いて品質監査を行いました。13214件の対応すべてについて、テストの欠落、古い証拠、章をまたぐ過剰な対応付けを調べ、附属書・VPI・ch16の対応を抜取りで確認し、形式検証のすべてのケースをレビューしました。形式検証のすべてのケースに、到達できることを示すcoverが付きました。形式検証のカタログは518件がPASSで、5件のミュータントは期待どおり失敗します。VPIのヘッダのテスト2件は、規格のヘッダを両方インクルードするように広げました。第9回では、第16章に残っていた要求69件のうち37件を対応付けました。形式検証の既存の31ケースを再利用し、新しく8ケースを追加しています。分母のレビューの結果、分母はまだ承認できないことが分かりました。解釈の行が21、原文の範囲がない行が92、未監査の節が20残っています。ランナーはシミュレータ別の期待出力に対応し、実行の証拠は固定版のIcarus 13.0とVerilator 5.052で取り直しました。台帳では12319行のうち10793行（87.61%）が対応付け済みで、6117行（49.66%）が実行確認済みです。

<a id="state-after-these-commits-historical"></a>

### これらのコミットの後の状態（当時の記録）

これらのコミットの後、スイートのテストは37章で6799件、そのうち生成テストは1308件です。`:oracle:`で分けると、Icarus Verilog 13.0を記録したものが4092件、Verilator 5.052が1339件、規格だけに基づくものが1368件です。855件はxまたはzの値に依存し、512件はCコード（DPI 97件、VPI 415件）を持ち、1695件は規格違反の設計で、33件は終了コードを指定しています。これらは作業のこの段階での件数です。その後の追加と承認済みの分母は、[要求カバレッジ集計](behavior-coverage-summary.md)と[更新済みの引継ぎ資料](handover-20261028.md)にあります。

<a id="tests-added-in-this-work"></a>

### この作業で追加したテスト

|章|テスト数|
| ---: | ---: |
| 3 | 13 |
| 14 | 16 |
| 17 | 9 |
| 24 | 11 |
| 26 | 8 |
| 29 | 13 |
| 32 | 4 |
| 33 | 2 |
| 36 | 9 |
| 39 | 8 |
| 40 | 7 |
|**合計**| **100** |

これに、検査深度の追加作業での2件目のテスト12件、`%L`のテスト1件、クロッキングの規格違反のテスト5件、規格だけに基づくVPIのテスト3件を加え、この作業で追加したテストは合計121件です。

<a id="147-illegal-placements"></a>

### 14.7で規格違反になる配置

条項の本文は、クロッキングブロックを宣言できる場所も定めています。欠けていた負のテストとして、規格違反の設計を5件追加しました。関数内、タスク内、パッケージ内、別のクロッキングブロックの中、コンパイル単位スコープでの宣言です。Verilator 5.052は、どれもテストの示す行で拒否します。Icarus Verilog 13.0も拒否しますが、理由はクロッキングブロックに対応していないことです。
