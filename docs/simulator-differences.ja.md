<a id="where-icarus-verilog-130-and-verilator-5052-differ-from-the-standard"></a>

# Icarus Verilog 13.0とVerilator 5.052が規格と異なる箇所

[English](simulator-differences.md) / [日本語](simulator-differences.ja.md)

スイートの期待出力はIEEE 1800-2023に従い、Icarus Verilog 13.0とVerilator 5.052で確認しています（READMEの[期待出力の決め方](../README.ja.md#where-the-expected-outputs-come-from)を参照）。2026-11-14から固定版を移すまでに追加したテストは、代わりにVerilator 5.054で確認します。それらのテストで見つかった5.054の差異は、[Verilator 5.054の節](#verilator-5054-interim)とその後の節にあります。このファイルは、これらのリリースが、引用した条項の求める結果と異なる結果を出す箇所と、規格違反の設計を受理してしまう箇所のうち、これまでに見つかったものを、それを示すテストとともに並べたものです。これらのリリースの差異ではない、関連する観測を記録した節もいくつかあります。slangと、それを使うkirimasimとLyraが取る規格の読み方（2026-11-08と2026-11-09）、kirimasimに現れたslangの退行（2026-11-08）、開発版の実行（2026-11-12）などで、どの節にもその旨を書いています。期待出力が規格の2つの読み方の一方に従うテストは、[読み方が割れるテスト](interpretation-splits.md)にまとめています。

リリースがまったく対応していない構文（エラー、「sorry」、「unsupported」のメッセージで止まるもの）は、ここに挙げません。それらは、コンパイルできない既知の差異として表示されます。2状態シミュレータであるVerilatorにx、z、強度がないことも挙げません。構文に対応していないという理由だけでリリースが拒否する規格違反の設計も、同じように挙げません。そのエラーがテストの指定した行で出れば、ランナーは拒否として数えます。`:oracle:`にそのリリースを書かない理由は、テストのコメントに書いてあります。

これらは、どれも各プロジェクトに報告していません。報告する前に、現在の開発版で確かめてください。[Nightlyのレポート](https://github.com/kurochan001/kirimasim-tests/tree/results#readme)は、両方の最新の`master`を実行しています。[差異一覧のテストの最新masterでの結果](https://github.com/kurochan001/kirimasim-tests/blob/results/differences-on-master.ja.md)は、ここに挙げた各テストについて、その実行でまだ異なるか、一致するようになったかを、実行した版と時刻とともに示します。そこで一致しても、このファイルは変わりません。人が確かめてから、項目を直します。

新しいテストでこのような箇所が見つかったら、ここに追加し、テストのコメントにも書いてください。[相互作用ガイド](interaction-verification.md)には、2026-10-30に追加した複合シフトと集合の所属判定（inside）について、根拠の条項、独立した検算、対応していないまま残したケースを書いています。その[保存した実行の概要](interaction-verification.md#保存実行の概要)では、それらの実行を、CIとNightlyから分けて示しています。固定版のリリースでの観測は、その後の開発版について何かを述べるものではありません。

## Icarus Verilog 13.0

<a id="results"></a>

### 結果

| 条項 | Icarus Verilog 13.0 が何をするか | テスト |
| --- | --- | --- |
| 6.19.5.3、6.19.5.4、6.8 | 移動回数がゼロの場合、列挙型のメンバーにない入力値をそのまま返すことがある。規格では基底型の既定値を返す。 | `gen/ch6/test_gen_enum_nav_17_bit_invalid_zero`、`gen/ch6/test_gen_enum_nav_17_logic_invalid_zero` |
| 6.19.5.6 | 欠番がある符号付き33ビットのbit基底列挙型で、先頭と末尾のメンバー名が空文字列になる。 | `gen/ch6/test_gen_enum_nav_33_bit_first_many` |
| 21.3.4.2 | バイナリファイルの行にゼロバイトがあると、パック型への読み込みでバイト数が減る。入力 `41 00 0a` に対して3バイトのところ1バイトを返す。バイト単位の読み込みではゼロを確認できる。 | `gen/ch21/test_gen_fgets_window_24_blank_lf_start` |
| 7.10.1 | 1要素のキューでスライスの境界にZを含むケースは、コンパイル後に `vvp` のスレッドコンテキストのアサーションで停止する。期待されるスライスは空キュー。 | `gen/ch7/test_gen_queue_slice_1_copy_unknown` |
| 6.12.1 | −0.25を符号付き65ビットのパック型に変換するとビット64が立ち、ゼロとの比較は不一致になる。最も近い整数はゼロで、同じ入力から符号付き64ビットの `longint` への変換はゼロになる。 | `gen/ch6/test_gen_real_round_zero_neg_assign` |
| 6.12.1 | 符号ビットが1で、ほかの位置にXを含む符号付き129ビット値を `real` に変換すると、最初の入力は負のゼロになる。Xだけを個別にゼロへ置き換えた対照では、ゼロ以外の負の値になる。 | `gen/ch6/test_gen_integral_real_129_signed_x_data_assign` |
| 11.4.10, 6.11.2 | packedのbit型の格納先に対する、シフト量がX／Zの複合シフト6件で、元のベクトルが残る。シフト結果は不定になり、bitへ格納するときに0へ変換されなければならない。 | [cross26-icarus-13.json](../coverage/interaction-results/cross26-icarus-13.json)のうち、代入先がbitでシフト量がX／Zの複合シフト6件。[129ビットのスカラのケース](../tests/gen/ch11/test_gen_cross_compound_shift_w129_b_u_scalar_shl_z_c8_known.sv)を含む |
| 11.4.1, 11.4.10 | 符号ビットがZの、符号付き65ビットのlogic配列要素を65だけ算術右シフトすると、Zが繰り返されず0になる。下に挙げた、添字付きのintの複合代入で先に見つけた内容を広げたもの。 | [test_gen_cross_compound_shift_w65_l_s_element_ashr_width_c65_z](../tests/gen/ch11/test_gen_cross_compound_shift_w65_l_s_element_ashr_width_c65_z.sv) |
| 20.9 |32ビットの倍数でない連結／複製引数の`$countones`は再実行やホスト間で異なる：9つの選択例は6つのローカル実行で異なり，12個はUbuntu 24.04で異なる（引数幅2 , 33と34）。これらの21はどれもIcarusオラクルを受け取らない。2026-11-12に、macOS arm64のIcarus Verilog 13.0で2,250回実行したが、出力は変動しなかった。60ケースを各20回、21ケースをさらに各50回（環境変数の大きさと出力ファイル名を変えて）実行した。以前に保存したUbuntuのログでは、`ones=`の値が異なっている。[補助証跡](../coverage/interaction-qualification/README.md) を参照。2026-11-21の[メタモルフィック検査](metamorphic.md)では、macOS arm64でも3〜8本が再実行で変わり、`test_gen_cross_query_w129_l_prefix_x_low_zero`は12回の実行で`ones=`が2・8・9になった（規格の値は2）。|21 `gen/ch20/test_gen_cross_query_*`のケースは `icarus_unstable`が`generators/interaction_query.py`で同定した|
| 23.3.3.8, 10.7 | スイートのランナーが渡す`-ginterconnect`オプションを付けると、広い入力ポートにつないだ符号付きの親側の値をゼロ拡張する。元の値は符号拡張しなければならない。`-ginterconnect`を付けなければ、同じケースは一致する。 | `gen/ch23/test_gen_cross_port_w32_i_s_w_k_l_n_a`, `gen/ch23/test_gen_cross_port_w33_i_s_w_x_b_p_n` |
| 11.4.11 | 条件がxまたはzのとき、両オペランドの同じビットがzなら`?:`がzを返す。表11-20ではxになる。 | `gen/ch11/test_gen_xz_cond_07`, `_08`; `gen/ch11/test_gen_cross_cond_w129_ss_x_same_xz_w_l`, `gen/ch11/test_gen_cross_cond_w65_uu_z_same_xz_n_l` |
| 28.12.1, 28.12.4 | wand、wor、triand、triorのnetで、ドライバの強度を無視する。値を論理関数で組み合わせ、結果をstrongの強度にする。強いドライバが勝たなければならず、組み合わせるのは強度が等しいドライバだけで、結果の強度もその強度になる。 | `:oracle: spec`を持つ`gen/ch28/test_gen_strength_{wand,wor,triand,trior}_*`の29本 |
| 30.4.4.1, 32.4.1 | 状態依存パスの条件が x または z のときは false とする。SDFファイルのCONDエントリでも、真として扱わなければならない。 | `ch30/test_specify_condition_unknown_true`, `ch32/test_sdf_cond_unknown_true` |
| 28.14 | rcmosが、strongの駆動をstrongのまま通す。rtranやrtranifと同じように、pullへ下げなければならない。 | `ch28/test_rcmos_reduction` |
| 29.7 | 逐次UDPインスタンスの遅延が初期値にも適用され、それまではxが見える。 | `ch29/test_udp_initial_value_not_delayed` |
| 24.3 | programのinitial手続きが終わっても、そこからforkしたスレッドが動き続ける。programと一緒に終わらなければならない。 | `ch24/test_program_end_kills_descendants` |
| 24.3 |すべてのprogramのinitial手続きが終わった後も、時刻50の表示のようなmoduleの後の事象を実行し続ける。暗黙の`$finish`で終わらなければならない。| `gen/ch24/test_gen_cross_progmod_{top_inst,child_inst,implicit_top}_*`のケース |
| 24.5, 24.3.1 | programのスレッドと、そこから呼び出したmoduleのtaskを、Reactive領域ではなく、moduleのプロセスと同じActive領域で実行する。そのため、呼び出した側には、その時刻のノンブロッキング更新より前の変数が見える。また、再開した時刻では、module自身のプロセスより先に動く。 | `ch24/test_program_calls_module_task` |
| 24.3.1 | programのプロセスには、そのタイムステップのノンブロッキング更新前の値が見える（Verilator 5.052も同様）。 | `ch24/test_program_reactive_sees_nba`, `ch24/test_program_stimulus_after_clock_edge` |
| 10.6.1, 4.9.2 | `assign`（手続き的連続代入）が右辺を1回しか評価しないため、変数がその後の変化に追従しない（この点について警告を出す。Verilator 5.052も同じ）。 | `ch4/test_sched_procedural_assign_deassign` |
| 11.5.2, 7.4.5 | 2状態のメモリを無効なアドレスで読むと、既定値の0ではなくxを返す。 | `ch11/test_memory_invalid_address_2state` |
| 22.5.3 | `` `undefineall ``を認識せず空のマクロとして扱うため、マクロの定義が残る。 | `ch22/test_undefineall` |
| 32.5 | SDFファイルのINCREMENT遅延を、絶対遅延として適用する。 | `ch32/test_sdf_increment_absolute` |
| 32.3 | DELAYFILEのTIMESCALEを無視し、設計の時間単位で遅延値を読み取る。 | `ch32/test_sdf_timescale` |
| 32.4.1 | CONDの付いたエントリが示すモジュールパスの遅延を、specifyブロックの値のままにする。 | `ch32/test_sdf_cond_iopath` |
| 32.4.3 | SDFファイルのLABELセクションを読み取らない。 | `ch32/test_sdf_label_specparam` |
| 32.9 | `$sdf_annotate`の最初の2つの引数しか使わず、モジュールインスタンスの引数を空にすると拒否する。 | `ch32/test_sdf_mtm_spec`, `ch32/test_sdf_scale_factors` |
| 33 | config宣言をエラーなしで読み飛ばすため、設計にconfigが適用されない。 | `ch33/test_config_cell_use`, `ch33/test_config_cell_with_library`, `ch33/test_config_binding_nested`, `ch33/test_config_defparam_precedence`, `ch33/test_config_design_top`, `ch33/test_config_design_two_tops`, `ch33/test_config_instance_deep_path`, `ch33/test_config_instance_over_cell`, `ch33/test_config_instance_use`, `ch33/test_config_library_binding_format` |
| 31 | `$setup`、`$timeskew`、`$fullskew`などのタイミングチェックをエラーなしで読み飛ばすため、notifierがまったく変化しない。 | `ch31/test_timing_timeskew_flags`, `ch31/test_timing_timeskew_remain_active`, `ch31/test_timing_fullskew_event_based`, `ch31/test_timing_notifier_x_and_z`と、`:oracle: spec`を持つ31章のほかのテスト、`ch32/test_sdf_recrem_limits`, `ch32/test_sdf_timing_check_limits`, `ch32/test_sdf_separate_setup_hold`, `ch32/test_sdf_width_period_limits` |
| 36.10.1, 38.36.2 | 規格がエラーと定めるコールバックを`vpi_register_cb`が拒否しても、`vpi_chk_error`はエラーを報告しない。また、遅延0のcbAtStartOfSimTimeで内部アサーションにより停止する。 | `ch36/test_vpi_chk_error_callbacks`, `ch36/test_vpi_chk_error_status` |
| 37.42 | アプリケーションが一度も読み出さないユーザー定義システムタスクの引数を評価する。このような引数を評価してはならない。 | `ch36/test_vpi_systf_argument_on_demand` |
| 38.34 | `vpi_put_value`が、3つの遅延モードのどれでも、予定したイベントをすべて残す。慣性遅延では、保留中のイベントを取り消さなければならない。 | `ch38/test_vpi_put_value_delay_modes` |
| 38.36.1 | 名前付きイベントの値変化コールバックに、値の構造体が渡される。 | `ch38/test_vpi_value_change_event` |
| 36.8.1 | ユーザー定義システム関数は、コンパイル時に戻り値の型を必要とする（`.sft`ファイルに記載）。これがない場合、手続きコード内の呼出しは32-bitの結果として扱われ、連続代入内の呼出しはコンパイルされず、最初の実数結果で停止する。 | `ch36/test_vpi_systf_function_types`, `ch36/test_vpi_systf_function_in_continuous_assign` |
| 9.6.1, 9.6.3 | 内部アサーションで停止する。 | `ch9/test_wait_fork_disable_fork` |
| 7.10.2.4, 7.10.2.5, 7.4.5 | intの空キューに対する`pop_front()`と`pop_back()`がxを返し、その後int変数にもxが格納される。表7-1では0となる。packed bit要素の空キューも、0の代わりにxを返す。 | `ch7/test_queue_method_edges`; `gen/ch7/test_gen_cross_queue_w129_b_s_c2_n0_pop_back_z`, `gen/ch7/test_gen_cross_queue_w1_b_u_c3_n0_pop_back_known`, `gen/ch7/test_gen_cross_queue_w65_b_u_c3_n0_pop_front_z` |
| 7.10.2.2, 7.10.2.6, 7.10.2.7, 6.11.2 | packed logicを要素とするキューへ、より広い引数をpushまたはinsertする7件は、コンパイルは通るが、実行時にアサーション`value.size() == wid`で止まる。引数は、格納する前に要素の型へ変換しなければならない。 | [相互作用ガイド](interaction-verification.md)に挙げた、アサーションで止まる7件。`gen/ch7/test_gen_cross_queue_w129_l_s_c2_n0_insert_known`を含む |
| 20.17.2 | `$stacktrace`を関数として呼ぶと、コンパイラが内部アサーションで止まる。 | `ch20/test_stacktrace_function` |
| 37.3.5 | 添字に副作用のあるシステムタスクの引数へ`vpi_put_value`を行うと、エラーを報告せず内部アサーションで止まる。 | `ch37/test_vpi_put_value_side_effect` |
| 30.7.4.2 | showcancelled宣言が機能せず、負のパルスでxを表示する代わりに出力が変化しない。 | `ch30/test_negative_pulse_cancelled` |
| 29.3.2 | 出力をregと宣言した組合せUDPでは、エラーを報告せず、内部アサーションで停止する。 | `ch29/test_illegal_udp_combinational_reg` |
| 6.21, 7.5 | 動的配列の要素への連続代入に対して、エラーを報告せず内部アサーションで止まる。 | `ch6/test_illegal_dynamic_array_element_continuous` |
| 13.4.4 | 遅延を持つプロセスをfork-join_noneで起動する関数を、関数自体が遅延を持つかのように拒否する。起動したプロセスには、taskで使える文をすべて書ける。 | `ch4/test_sched_fork_join_none_in_function` |
| 20.10.1 |エラボレーション時の重大度タスクの引数にある定数関数の呼出しを、定数でないとして拒否する。テストが示す変数の引数も拒否するので、テストには`iverilog@13.0`を付けている。| `ch20/test_illegal_elaboration_severity_nonconstant_argument` |
| 9.6.3 | タスク内のdisable forkは、呼出し元プロセスが呼出し前に起動したプロセスを終了させない。 | `ch4/test_sched_disable_fork_in_called_task` |
| 21.2.1.3 | 関数呼出しなどの式に対する`%h`は、最上位の桁が4ビット未満で、そのビットがすべてxの場合、xではなくXを出力する。同じ値の変数はxを出力する | `gen/ch13/test_gen_wide_subroutine_w65_4state` |
| 7.4.5, 11.5.1 | `m[i][7:0] = v`のように、変数の添字で選んだpacked配列の要素の部分選択へ書き込むと、拒否し（"Array index expressions must be constant here"）、内部アサーションで止まる。 | `gen/ch7/test_gen_wide_select_*_2state`の7本 |
| 20.9 | `$countbits`は、`$countones`の検査後に、内部アサーションで実行を停止する（終了コード134）。 | `ch20/test_countones_bits` |
| 6.16.12, 6.16.9 | 負のintに対する`hextoa`は、マイナス符号と絶対値の桁を出力する（32'hDEADBEEFでは`-21524111`）。符号を読み取らない`atohex`の逆変換であるため、値の16進数の桁を出力しなければならない。 | `ch6/test_string_hextoa` |
| 21.2.1.2 | `%h`のフィールド幅を指定すると、空白で埋める（8'habに対する`%4h`で`[  ab]`）。十進数以外では、先頭のゼロを常に表示する。 | `ch21/test_display_format` |
| 16.3 | 即時cover文は、式が真でも成功文を実行しない（Verilator 5.052も同様）。 | `ch16/test_assert_immed_2` |
| 30.7.1 | `PATHPULSE$`を無視する。モジュールパスの遅延より短いパルスが、`PATHPULSE$`のreject/error限界に従えば伝播するかxになる場合でも、除去される。 | `ch30/test_specify_pulse_filtering`, `ch30/test_specify_pulsestyle_ondetect` |
| 36.3.2 | `$signed`または`$unsigned`として登録されたVPIアプリケーションは、組み込み関数を置き換えない。組み込み関数の結果は、sizetfルーチンが返す幅ではなく、引数の幅を保持する。 | `ch36/test_vpi_systf_override_signed_width` |
| 37.3.5 | 関数呼出しや`k++`など、副作用を持つシステムタスク引数への`vpi_get_value`は、副作用を含めて引数を再評価せず、毎回タスク呼出し時の値を返す。 | `ch37/test_vpi_get_value_side_effects` |
| 37.20 | vpiMemoryとvpiMemoryWordの関係が、型vpiRegArrayとvpiRegではなく、型vpiMemoryとvpiMemoryWordのオブジェクトを返す。また、ワードのvpiIndexが配列の宣言範囲内の添字ではなく、0から数えた値になる。 | `ch37/test_vpi_memory_word_objects` |
| 38.3 | `mem[j]`のような可変添字を使って要素またはビットを選ぶ引数について、`vpi_compare_objects`は、添字が選ぶ要素またはビットに対して0を返す。 | `ch38/test_vpi_compare_objects_variable_select` |
| 38.22 | 階層の異なるレベルのポートを`vpi_handle_multi(vpiInterModPath, ...)`に渡すと、パスを挿入できないと報告してNULLを返す。 | `ch38/test_vpi_intermod_path_levels` |
| 38.4, 20.2 | 診断レベル0は何も出力しない規定（表20-1）だが、`vpi_control(vpiStop, 0)`が実行する`$stop`は、シミュレーション時刻付きのレポートを出力する。 | `ch38/test_38_extra_control_stop` |

<a id="illegal-designs-that-it-accepts"></a>

### 受理してしまう規格違反の設計

| 条項 | 設計 | テスト |
| --- | --- | --- |
| 10.6.1 | 変数の部分選択に対する手続き的assign文 | `ch10/test_sched_procedural_assign_part_select` |
| 9.2.2.2〜9.2.2.4 | always_ff、always_comb、always_latchが書く変数に、別のプロセスも書き込む（関数を通す場合も含む） | `ch9/test_illegal_always_ff_other_writer`, `ch9/test_illegal_always_comb_other_writer`, `ch9/test_illegal_always_latch_other_writer`, `ch9/test_illegal_always_ff_written_via_function` |
| 6.5 | 変数として宣言した入力ポートに、そのモジュールが代入する | `ch6/test_illegal_input_port_variable_assigned` |
| 25.5 | 所属interfaceが宣言していない信号を指定するmodport | `ch25/test_illegal_modport_undeclared_name` |
| 8.10 | 静的でないプロパティを読む静的メソッド | `ch8/test_illegal_static_method_uses_property` |
| 13.4 | 関数の中のfork-joinまたはfork-join_any | `ch13/test_illegal_function_fork_join`, `ch13/test_illegal_function_fork_join_any` |
| 6.20.5 | 値がspecifyパラメータを使用するパラメータ | `ch6/test_illegal_parameter_from_specparam` |
| 33.4.1.2, 33.4.1.4, 33.4.2 | 2つのdefault liblist句、ライブラリとliblistの両方を持つcell句、ほかのconfigの階層の中にあるインスタンスを指すinstance句（config宣言を読み飛ばす） | `ch33/test_illegal_config_two_default_liblists`, `ch33/test_illegal_config_cell_library_liblist`, `ch33/test_illegal_config_instance_inside_other_config` |
| 6.7.1 | net型のキーワードの直後に`reg`を書く（`wire reg`） | `ch6/test_illegal_net_type_then_reg` |
| 23.10.4.2 | generateブロックのエラボレーション後に、階層名が別のパラメータへ解決されるdefparam | `ch23/test_illegal_defparam_early_resolution` |
| 30.7.4.2 | モジュールパスの後に置いた、そのパスの出力を指すshowcancelled宣言 | `ch30/test_illegal_showcancelled_after_path` |
| 24.3, 24.5 | programの変数を読むmoduleと、programのtaskを呼ぶmodule | `ch24/test_illegal_program_signal_from_module`, `ch24/test_illegal_module_calls_program_task` |
| 3.13 |programと同じ名前のprimitive、primitiveと同じ名前のmodule| `ch3/test_illegal_definition_name_program_reused_by_primitive`, `ch3/test_illegal_definition_name_primitive_reused_by_module` |
| 12.8 | fork-joinブロック内から、そのブロックを囲むループを終了するbreak | `ch12/test_illegal_break_in_fork_to_outer_loop` |
| 29.3.4, 29.6 | 同じ入力に異なる出力を与える2つのエントリを持つUDPの表と、2つの入力に遷移を書いたエントリ | `ch29/test_illegal_udp_conflicting_entries`, `ch29/test_illegal_udp_two_transitions_in_entry` |
| 31.4.4, 31.4.5, 31.4.6 | 基準イベントにエッジがない`$width`と`$period`、およびエッジ制御指定子を持つ`$nochange`（タイミングチェックを読み飛ばす） | `ch31/test_illegal_width_reference_not_edge`, `ch31/test_illegal_period_reference_not_edge`, `ch31/test_illegal_nochange_edge_control` |

また、一部の規格違反の設計は、違反とは別の理由で拒否します。関数のrefポートとoutput引数に対応しておらず、モジュールのインタフェースポートに書いたmodportを解析できないためです。

## Verilator 5.052

<a id="additional-array-reduction-constraint-checks-2026-11-02"></a>

### 配列リダクション制約の追加確認（2026-11-02）

§18.5.7.2・7.12.3の型と演算幅を確認する新規13件は、固定Verilator 5.052の両seedとも元の全出力が一致しません。
固定配列8件では通常のリダクションを広い観測変数へ代入した結果が狭幅に収まらず、動的配列5件では戻り値や診断を含む出力が異なります。
[seed 1](../coverage/interaction-results/cross65-randreduce-verilator5052-seed1.json)・
[seed 73](../coverage/interaction-results/cross65-randreduce-verilator5052-seed73.json)に版と入力ハッシュを保存しています。
元の期待値とspecを保持し、観測用代入だけへ要素型キャストを加えた固定配列の補助対照は別扱いにします。
[設計と補助対照の限界](interaction-verification.md#array-reduction-constraints-and-retention)を参照してください。


<a id="additional-associative-query-checks-2026-11-02"></a>

### 連想配列問い合わせの追加確認（2026-11-02）

§20.7の連想配列問い合わせで、新規18件は固定Verilator 5.052の両seedとも出力不一致です。
最初の空配列で`$right`が0、`$increment`が1となり、添字型の最大値と-1という期待値と異なります。
[seed 1](../coverage/interaction-results/cross64-assocquery-verilator5052-seed1.json)・
[seed 73](../coverage/interaction-results/cross64-assocquery-verilator5052-seed73.json)に実行版と入力ハッシュを保存しています。
固定版oracleは登録せず、合法な正例と規格に基づく期待値を保持しています。
固定Icarusのビルド拒否、独立計算、Python仕様モデル変異の確認範囲は[モデルの設計](interaction-verification.md#associative-array-domains-and-allocation)を参照してください。


<a id="results-1"></a>

### 結果

| 条項 | Verilator 5.052の動作 | テスト |
| --- | --- | --- |
| 35.6.1, 35.6.1.1, 35.6.2 | imported int仮引数へ渡す合法な65ビット配列要素のoutput/inout実引数4件が、両seedでビルド時のサイズ変換の内部エラーとなる。規格由来の変換・書戻しの期待値を維持し、固定oracleを付けない。 | `gen/ch35/test_gen_cross_dpi_nba_*_65_*`; [範囲と両seedの記録](interaction-verification.md#dpi-copyback-and-nba-capture) |
| 13.5.1, 13.5.2 | refとして渡した129ビットのbitベクトルのキュー要素と、const refとして渡した65ビットのbitベクトルの動的配列要素が、呼出し側で元の要素を変えた後も、呼び出した時点の値のままになる。両方のシードで一致しない。const refとrefからは、呼出し側の更新が見えなければならない。 | `gen/ch13/test_gen_cross_bind_w129_b_known_ref_queue_same`, `gen/ch13/test_gen_cross_bind_w65_b_known_const_ref_dynamic_next` |
| 13.5.2 | 型が等価なlogicベクトルの要素をconst refの実引数として渡すと拒否する。33ビットのキュー要素と64ビットの固定長配列要素で、両方のシードともref引数の型の診断が出る。等価な型を持つ配列の要素は、正しい実引数である。 | `gen/ch13/test_gen_cross_bind_w33_l_known_const_ref_queue_invalid`, `gen/ch13/test_gen_cross_bind_w64_l_known_const_ref_fixed_same`; [モデルと保存実行](interaction-verification.md#引数の結合と呼出し後の添字変更) |
| 14.16, 4.4.2 | 出力スキューが0でないクロッキング出力で、駆動する時刻のActive領域での観測から、すでに新しい値が見える。駆動は、その観測より後のRe-NBAで更新しなければならない。Postponed領域での観測では、新しい値が見える。両方の固定シードで、時刻8が一致しない。 | `ch14/test_clocking_default_skew`; [レビューと保存実行](issues-40-44-review-20261031.md) |
| 8.16, 8.26.5 | nullを保持するクラスまたはinterface classのハンドル変数からサブクラスへの`$cast`が成功し、nullを代入する。この変数はオブジェクトを保持せず、リテラルのnullでもないので、キャストは失敗して代入先を保持しなければならない。両方の固定シードで不一致となる。 | `ch8/test_dynamic_cast`、`ch8/test_interface_class_null_handle_cast`; [レビューと保存実行](issues-45-47-review-20261107.md) |
| 11.4.1, 11.5.1 | 変数の位置を使うpackedの部分選択への複合シフト2件で、添字の関数を2回評価するため、次の添字と、選択していないビットまで変わる。左辺の添字は1回だけ評価しなければならない。両方のシードで、呼出しが1回ではなく2回になる。[全出力と故障対照](../coverage/interaction-qualification/20261030-compound-shift.json)を保存している。 | [33ビットの符号付きの親のケース](../tests/gen/ch11/test_gen_cross_compound_shift_w33_l_s_part_ashr_last_c8_known.sv), [129ビットのケース](../tests/gen/ch11/test_gen_cross_compound_shift_w129_b_u_part_shr_width_c8_known.sv) |
| 11.4.13, 11.4.6, 11.8.2 | 128ビットの符号付きですべて1の検索値が、すべて1の値と1とを並べた129ビット符号なしの集合に対して1を返す。共通の型である符号なしで比べるときは、検索値をゼロ拡張して0にしなければならない。両方のシードで、最後の入力フェーズが一致しない。2ビットの符号付き`11`も、3ビットの符号なし要素`111`に対して符号拡張される（個別に並べた場合も配列の場合も、0が正しいところで1になる）。 | [test_gen_cross_inside_w129_n_su_b_list_n3_known](../tests/gen/ch11/test_gen_cross_inside_w129_n_su_b_list_n3_known.sv), [test_inside_array_set_mixed_sign_width](../tests/ch11/test_inside_array_set_mixed_sign_width.sv) |
| 11.4.13, 11.8.1, 11.8.2 | insideの集合が2ビットの符号付き要素のunpacked配列のとき、3ビットの符号なしの検索値`111`が、`{11}`と`{01, 11}`に含まれると判定される。同じ要素を1つずつ並べると、正しい0になる（要素は`011`へゼロ拡張される）。両方のシードで同じ出力になる。[全出力](../coverage/interaction-qualification/20261030-inside-fc4cc356.json)を保存している。 | [test_inside_array_set_mixed_sign_width](../tests/ch11/test_inside_array_set_mixed_sign_width.sv) |
| 11.4.13, 11.8.1, 11.8.2 | 上限が`$`の範囲で、検索値が下限以上でも0になる。2ビットの符号なし`01`と`11`が、値が1の1ビットの`lo`を使う`[lo:$]`にも`[1'b1:$]`にも含まれない。8ビットの符号なし`5`と`200`が、値が3の変数`lo`を使う`[lo:$]`に含まれない（定数の`[3:$]`では正しい1になる）。`$`の側は、検索値の型が取り得るすべての値で成り立つ。8ビットの符号付きの検索値-5は、値が10の8ビット符号なしの`hi`を使う`[$:hi]`に含まれると判定されるが、符号なしの比較251 \<= 10は0である。一方、128ビットの符号付きの検索値は、最下位以外がすべて1の129ビット符号なしの`hi`を使う`[$:hi]`に、まったく含まれない。ゼロ拡張した検索値は、必ずこの範囲に入る。同じ境界を関係演算子で書けば、正しい結果になる。両方のシードで同じ出力になる。[確認用の設計とその出力](../coverage/interaction-qualification/20261030-range.json)を保存している。 | [test_gen_cross_range_w1_w_uu_b_high_open_known_s](../tests/gen/ch11/test_gen_cross_range_w1_w_uu_b_high_open_known_s.sv), [test_gen_cross_range_w129_n_su_b_low_open_known_s](../tests/gen/ch11/test_gen_cross_range_w129_n_su_b_low_open_known_s.sv) |
| 12.5.4, 12.5 | 通常のcase insideでは、最初の項目が一致しても第3項目のカウント関数を呼び出す（0が正しい場合の`probe=1`）。これは、一致後の項目評価について`ch12/test_case_inside_evaluation_order_by_qualifier`が記録している動作である。両方のシードで同じ出力となる。 | [test_gen_cross_caseinside_w1_s_uu_b_list_known_pc](../tests/gen/ch12/test_gen_cross_caseinside_w1_s_uu_b_list_known_pc.sv) |
| 11.5.1 | 昇順のbitベクトルを変数の添字で選び、一部が範囲外になるときに、読取りは0、書込みは無視という動作にならない場合がある。両方の固定シードで一致しない。負の範囲や、ワードの大きさに合わないベクトルで、境界の問題が現れる。 | `gen/ch11/test_gen_cross_index_w129_z_a_b_u_before_known`, `gen/ch11/test_gen_cross_index_w64_n_a_b_u_after_known`, `gen/ch11/test_gen_cross_index_w65_n_a_b_s_before_known` |
| 7.10.5 | 満杯の上限付きキューへのpushと書込みで、内容は正しいが、必要なオーバーフローの警告が出ない。3要素で満杯のbitのキューは、insertすると4要素に増える。 | `gen/ch7/test_gen_cross_queue_w1_b_u_c2_n2_push_front_known`, `gen/ch7/test_gen_cross_queue_w1_b_u_c3_n3_write_end_known`, `gen/ch7/test_gen_cross_queue_w65_b_s_c2_n2_push_back_known`; `gen/ch7/test_gen_cross_queue_w1_b_u_c3_n3_insert_known` |
| 7.12.3, 6.24.1, 11.8.2 | 配列リダクションの結果、その拡張、または式の幅が異なるものがある。符号なし1ビットの動的配列で1を3つ足した和は、`01`ではなく`11`へ拡張される。33ビットのwith式を使う32ビットの積も、広い代入先へ代入すると一致しない。見つかった7件の出力差は[相互作用ガイド](interaction-verification.md)に挙げた。 | `gen/ch7/test_gen_cross_method_w1_b_u_d_sum_plain_known`, `gen/ch7/test_gen_cross_method_w32_l_u_f_product_widen_known`と、ガイドに挙げたほかの5件 |
| 11.4.14.3 | スライスの大きさを4として33ビットを左向きにストリーミングでアンパックすると、パックの並べ替えの逆ではなく、パックと同じ並べ替えになる。端数のブロックがあるため、2つの並べ替えは異なる。両方の固定シードで同じ差異になる。 | `gen/ch11/test_gen_cross_stream_w33_l_s4_p_unpack_b_k` |
| 16.12.11, 16.16.1 | 手続きの外の`always a`のassert propertyが、`a`を偽とサンプルしたtickで1回しか失敗しない。評価の試行はtickごとに始まるので、そのtickまでの3つのtickで始まった試行が、どれもそこで失敗しなければならない（時刻25で3回）。両方のシードで同じ出力になる。 | `ch16/test_ch16_sim_prop_inherited_always` |
| 20.10 | `$error`が実行を止める。エラーを報告したうえで、実行を続けなければならない。ランナーは`+verilator+error+limit+1000000`を渡しており、これを付けると続行する。 | `ch20/test_error_does_not_end_run`（このオプションを付けない場合） |
| 20.10, 9.2.3 | `$fatal`で実行を終了すると、final手続きは実行されない。 | `ch20/test_fatal_runs_final_procedures` |
| 4.4.2.3, 21.2.2, 21.2.3 | 時刻0で、`$strobe`と`$monitor`が、`#0`の後の書込みやノンブロッキング代入より前の値を表示する。`$monitor`は、インタフェースのインスタンスの変数が変わったことも見落とす。 | 一致しない`gen/ch4/test_gen_sched_*_{strobe,monitor}_*`の45本、`ch4/test_sched_strobe_after_zero_delays_and_nba`, `ch4/test_sched_monitor_once_per_time_step` |
| 4.9.1, 4.4.2.3 | 2回目の`#0`の後も、連続代入の古い値を示す。 | `ch4/test_sched_contassign_zero_delay` |
| 9.2.2.2.2 | `always @*`が時刻0で実行され、また、呼び出した関数の中でしか読んでいない変数の変化でも起床する。 | `ch9/test_always_comb_vs_always_star` |
| 9.4.2 | 何も変化していないのに、イベント制御が時刻0で1回起床する。 | `ch9/test_event_nested_struct_member`, `ch12/test_foreach_index_shadows_outer`, `ch16/test_deferred_assertion_disable_inner_scope` |
| 11.4.4 | オペランドにxまたはzのビットを含む関係演算子が、xではなく既知ビットから1または0を返す。`4'b1x00 > 4'b0001`は1、`4'b001z <= 4'b1111`は1になる。 | `ch11/test_relational_equality_wildcard_one_bit_results_extension` |
| 24.3.1 | programのプロセスには、そのタイムステップのノンブロッキング更新前の値が見える（Icarus Verilog 13.0と同様）。 | `ch24/test_program_reactive_sees_nba`, `ch24/test_program_stimulus_after_clock_edge` |
| 24.7 | moduleのプロセスから`$exit`を呼ぶと、シミュレーションが終わる。無視しなければならない。 | `ch24/test_exit_outside_program_ignored` |
| 24.7 | programのtask内で`$exit`を呼び出すとtaskから戻り、initial手続きが続行する。programのすべてのinitial手続きを終了させなければならない。 | `ch24/test_program_exit_in_task` |
| 24.7 | programでforkしたスレッドから`$exit`を呼ぶと、シミュレーション全体が終わる。そのprogramのinitial手続きだけを終わらせなければならない。 | `ch24/test_program_exit_from_fork` |
| 16.4, 16.4.2, 16.4.4 | Observed遅延アサーションのアクションブロックを、Reactive領域ではなく、アサーションの位置で直ちに実行する。そのため、const ref引数はノンブロッキング更新前の値を読み、flush点でもdisable文でも報告を取り消せない。 | `ch4/test_sched_deferred_action_arguments`, `ch16/test_deferred_assertion_forked_processes`, `ch16/test_deferred_assertion_disable_inner_scope` |
| 15.5.1 | `->>`でトリガしたイベントを待つプロセスが起床しない。両方の固定シードで、イベントのORとiffを使う名前付きイベントのケースと、ソースが混在するケースでも、イベントの回数を数えるカウンタが0のままになる。 | `ch4/test_sched_nonblocking_event_trigger`, `gen/ch9/test_gen_cross_iff_or_named_change_first_known_nba`, `gen/ch9/test_gen_cross_iff_comma_mixed_negedge_both_known_nba` |
| 26.3 | 名前の明示importが、同じ名前を別のpackageから与えるワイルドカードimportより優先されない。明示importが勝たなければならない。 | `ch26/test_package_explicit_import_hides_wildcard` |
| 8.11, 6.23 | 静的メソッドの中の`type(this)`を拒否する（"Cannot use 'this' in a static method"）。`type(this)`は、クラスの中のどこに書いても、そのクラスの型を表す。 | `ch8/test_type_this` |
| 10.6.1, 4.9.2 | `assign`（手続き的連続代入）は、右辺の後続の変化に追従しない（Icarus Verilog 13.0と同様）。 | `ch4/test_sched_procedural_assign_deassign` |
| 10.9, 10.9.1 | Verilator 5.052 と 5.054 は `'{default: '{default: 7}}` で `a: 7 7 7` と表示します。内側のパターンに自己決定の型がないため、外側の default は各 `int` まで再帰します。各ビットに 7 の最下位ビットが入り、期待値は `a: -1 -1 -1` です。 | [`ch10/test_nested_default_assignment_pattern`](../tests/ch10/test_nested_default_assignment_pattern.sv) |
| 11.5.2, 7.4.5 | メモリの無効なアドレスの上位ビットが失われるため、別の要素を読み書きする。 | `ch11/test_memory_invalid_address_2state` |
| 29.7, 29.8 | 遅延を持つ逐次UDPのインスタンスが、遅延が過ぎる前に出力を変える。遅延が2つあると、クロックのエッジで変わり、どちらの遅延も使わない。 | `ch29/test_udp_initial_value_not_delayed`, `ch29/test_udp_instance_rise_fall_delay` |
| 14.16 | net上のクロッキング出力への同期駆動が、netに届かない。このテストでは、弱い1に対する0の駆動と、wandのnetへの駆動が該当する。 | `ch14/test_clocking_output_net_driver` |
| 33.4.1.1, 33.5.4 | design文に2つのセルを書いたconfigを使うと、インスタンス化していない別のmoduleも最上位のmoduleになる。 | `ch33/test_config_design_two_tops` |
| 30 | specifyブロックのモジュールパス遅延をエラーなしで無視するため、出力が遅延なしで変わる。 | `:oracle:`に`iverilog@13.0`がある30章のテスト。例えば`ch30/test_specify_path_rise_fall` |
| 31 | タイミングチェックをエラーなしで読み飛ばすため、notifierがまったく変化しない。 | `:oracle: spec`を持つ31章のテスト（`ch31/test_timing_recrem_windows`など）と、`ch32/test_sdf_recrem_limits`, `ch32/test_sdf_timing_check_limits`, `ch32/test_sdf_separate_setup_hold`, `ch32/test_sdf_width_period_limits` |
| 20.4.2 | `$printtimescale`が、設計要素の名前を括弧を付けずに出力する。 | `ch20/test_printtimescale_other_module`, `ch3/test_timeunit_with_precision` |
| 21.2.3 | `$monitoron`が何も出力しない。 | `ch21/test_monitor_end_of_step` |
| 21.3.7 | エラーがないとき、`$ferror`が文字列に"Undefined error: 0"を入れる。 | `ch21/test_file_fflush_ferror` |
| 21.3.5 | ファイルの終端から`$fseek`を行うと、EOFを読み、誤った位置を報告する。 | `ch21/test_file_seek_tell_rewind` |
| 35.5.6, H.7.4 | インポート関数のshortreal引数と戻り値が誤っている（0.0）。 | `ch35/test_dpi_shortreal` |
| 18.5.12 | 制約のガードが、nullハンドルの参照を防がない。 | `ch18/test_constraint_guard_null` |
| 18.6.3 | ランダム化が失敗してもpost_randomizeを呼び出し、`std::randomize`へ渡した変数を変更する。 | `ch18/test_randomize_failure_keeps_values` |
| 8.26.5 | あるinterface classのハンドルから別のinterface classのハンドルへのキャストが失敗する。 | `ch8/test_interface_class_cast` |
| 19.5, 19.5.7 | coverpointの型へのキャストで保持できないビンの値が除外されず、サンプル値もcoverpointの型へ変換されないままビンと比較される。 | `ch19/test_cg_bins_value_resolution`, `ch19/test_cg_coverpoint_type_resolution` |
| 19.5.1 | ビンの個数の指定を無視し、値ごとに1つのビンを作る。 | `ch19/test_cg_fixed_count_bins` |
| 19.5.3 | enumのcoverpointで、自動ビンの個数が正しくない。 | `ch19/test_cg_enum_auto_bins` |
| 19.5.5, 19.5.6 | ignore_binsとillegal_binsの値が、自動ビンも含めてビンに残り、数えられる。遷移ビンにも、ignore_binsやillegal_binsの遷移を含むシーケンスが残る。 | `ch19/test_cg_ignore_bins`, `ch19/test_cg_illegal_bins_removed`, `ch19/test_cg_auto_bins_illegal_ignore`, `ch19/test_cg_excluded_transitions` |
| 19.7 | `at_least`が無視され、ビンは1回のヒットでカバー済みとなる。 | `ch19/test_cg_at_least` |
| 19.6, 19.11 | クロス、および重みを付けたcovergroupのカバレッジは、weightオプションを無視した、全ビンに対する割合となる。 | `ch19/test_cg_cross_coverage`, `ch19/test_cg_item_weighted_average` |
| 19.8 | `stop()`の後もサンプリングが続き、`get_coverage`が2つの引数をどちらも0にする。 | `ch19/test_cg_start_stop_counts` |
| 11.3.1 | shortrealをrealとして保持し計算するため、realのオペランドがなくshortrealのオペランドを含む式も、realの精度になる。16777216.0 + 1の結果は16777217.0になるが、shortrealでは表せない値である。 | `ch11/test_real_operand_result_types`, `ch11/test_shortreal_result_and_condition_types` |
| 7.10.3, 13.5.2 | キュー要素への参照が、要素ではなく位置に付いてしまう。要素を削除した後に参照を通して書き込むと、その位置へ移ってきた要素が変わる。キュー全体に代入した後は、もうキューのものではないメモリを読む。両方の固定シードで、キュー参照のクロスモデルでも、移動、削除、全体代入の後に9か所の出力差がある。 | `ch7/test_queue_reference_persistence`; [キュー参照ケースと保存実行](interaction-verification.md#キュー要素への参照と要素の寿命) |
| 7.10.3, 7.10.4, 13.5.2 | 満杯の上限付きキューの最後のワードへの参照を持ったまま、連結の代入とその後の書込みを行うと、両方の固定シードでSIGBUSで終わり、出力がない。ビルドは成功する。実装上の原因は調べていない。 | `gen/ch7/test_gen_cross_qref_w32_b_t_l_concat_known`; [ブラックボックスでの再確認](../coverage/interaction-qualification/20261031-queue-ref-verilator.json) |
| 16.9.1 | `x throughout y ##1 z`を`(x throughout y) ##1 z`としてグループ化する。`##`はthroughoutより強く結合しなければならない。 | `ch16/test_sequence_operator_precedence` |
| 20.4.1 | 引数のない`$timeprecision`が、設計要素の精度ではなくシミュレーションの精度を返す。 | `ch20/test_timeunit_timeprecision_functions` |
| 20.7 | 動的次元の後にある固定サイズ次元への`$size`は、0を返す。 | `ch20/test_array_query_fixed_dimensions` |
| 21.2.1.6 | `%p`は、intメンバを`'h`付きの16進数で、enumメンバを名前ではなく数値で出力する。 | `ch21/test_format_p_struct` |
| 28.3.3, 28.10 | 遅延の付いたpullupで、内部エラーになり止まる。このエラーがpullupの行を示すので、ランナーはテストが求める拒否として数える。`:oracle:`に`verilator@5.052`は書いていない。 | `ch28/test_illegal_pullup_delay` |
| 6.6.3 | wand、wor、triand、triorのnetは、全ドライバのANDまたはORではなく、1つのドライバの値を取る（`1 & 0`は1、`0 \| 1`は0となる）。 | `ch6/test_net_wand`, `ch6/test_net_wor`, `ch6/test_net_triand`, `ch6/test_net_trior`, `ch6/test_edge_wor_wand`, `ch6/test_net_resolution`, `ch6/test_net_types_resolution` |
| 20.5 | `$shortrealtobits`は0（0.0001では他のビット）を返し、`$bitstoshortreal`は0.0を返す。 | `ch20/test_shortreal_ieee754`, `ch20/test_system_shortrealtobits`, `ch20/test_system_bitstoshortreal`, `ch20/test_real_bits_simple`, `ch20/test_real_literal_type`, `ch20/test_realtobits_bitstoreal`, `ch20/test_realtobits_corner_cases`, `ch20/test_math_special_values`, `ch20/test_type_conversion` |
| 20.8.2, 6.12 | 定義域を外れた数学関数や`$bitstoreal`で生じたNaNが、nanと表示されるのに、自分自身と等しいと判定される（`v != v`が偽）。realはCのdoubleであり、そのNaNはどの値とも等しくない。 | `ch20/test_math_special_values`, `ch20/test_math_advanced`, `ch20/test_math_hyperbolic_special_values`, `ch20/test_system_functions_edge`, `ch20/test_realtobits_bitstoreal` |
| 4.4.2.3, 4.5 | `#0`の直後に、その前の書込みで起床した連続代入とalways_combブロックが、まだ古い値を示す。プロセスが再開するのは、Active領域が空になってからである。 | `ch4/test_delta_cycle`, `ch4/test_ieee1800_2023_delta_convergence`, `ch9/test_always_comb_cascade_propagation` |
| 9.2.2.2, 4.4.2.3 | `a = 1; b = 2; #0; a = 3; b = 4; #1`の後、`a + b`のalways_combは3を保持する。`#0`の後の書込みでは起床しない。 | `ch9/test_sensitivity_edge_cases` |
| 9.4.2.2 | 自分が読む変数（カウンタ）に書き込む`always @*`ブロックが、DIDNOTCONVERGEで実行を止める。自分の書込みは、待っている間ではなく実行中に起きるので、そのブロックをもう一度起床させることはない。 | `ch9/test_implicit_event` |
| 21.3.4.3 | `$sscanf`はフィールド幅を無視し、`%4d%4d`は`12345678`全体を最初の変数へ読み込む。`%d`は、数値の一部として読むべきアンダースコアで停止する。 | `ch21/test_scanf_comprehensive`, `ch21/test_numeric_edge_cases` |
| 6.16.9 | `atoi`は符号を読み取り、先頭の空白をスキップする（`"-9876"`は-9876、`"   42"`は42を返す）。先頭の数字とアンダースコアだけを読み取り、両方に0を返さなければならない。 | `ch6/test_string_atoi`, `ch6/test_string_atoi_2` |
| 5.7.1 | 2147483648以上のサイズ未指定の十進数に、その絶対値に必要なビットだけを割り当てて符号付きと解釈するため、負値となる。`1000000000000`は-99511627776を返し、2147483648のlongintは`2147483648`と等しくないと判定される。 | `ch6/test_int_types_edge_cases`, `ch11/test_ieee1800_2023_arithmetic_edge` |
| 11.6.1, 11.6.2 | intに対する`INT_MIN / -1`は、0を返す。商2147483648を32ビットへ切り詰めた結果は-2147483648である。 | `ch11/test_ieee1800_2023_arithmetic_edge` |
| 29.6 | クロックの立ち上がりで出力を反転する表を持つ逐次UDP（初期値0のTフリップフロップ）が、エッジ後も0を保持する。 | `ch29/test_udp_seq` |
| 21.2.1.1 | `%E`と`%G`は小文字の`e`を書く。実数の書式はCの書式に従い、この場合`E`と出力しなければならない。 | `ch21/test_format_advanced`, `ch21/test_format_float` |
| 16.3 | 即時cover文は、式が真でも成功文を実行しない（Icarus Verilog 13.0と同様）。 | `ch16/test_assert_immed_2` |
| 15.4.9 | 型パラメータなしで宣言したmailboxを拒否する（"Class parameter type without default value"）。そのようなmailboxは、型指定のないmailboxである。 | `ch15/test_mailbox_typeless_try_type_check` |
| 16.4.3, 9.2.2.2.1 | アクションブロックが変数を書き込む、手続きコード外の遅延アサーションは、DIDNOTCONVERGEで実行を停止させる。アクションブロックの式は感度に含まれないにもかかわらず、その書込みで再び起床する。 | `ch16/test_static_deferred_assertion_always_comb` |
| 16.12.7, 16.9.8 | `a ##[1:3] b \|=> c`は、前件のいずれかのマッチ後に後件が成立すると成功する。`first_match`でも同様である。各マッチ後に成立する必要があり、`first_match`では最初のマッチ後に成立する必要がある。 | `ch16/test_first_match_antecedent` |
| 16.12.14 | kが評価を打ち切ると、`not (accept_on (k) ...)`が成功する。打切りはオペランドを真にするので、否定は失敗しなければならない。 | `ch16/test_property_abort_nesting` |
| 18.5.13.1 | 外部制約ブロックのソフト制約の優先順位が、プロトタイプの順ではなく、ブロックの順になる。 | `ch18/test_soft_priority_layers` |
| 18.5.13.2 | `disable soft x`が、優先度の低いソフト制約を、xを使わないものも含めてすべて取り除く。 | `ch18/test_disable_soft_direct_reference` |
| 18.5.8, 18.11 | 引数を渡した`randomize()`が、引数に挙げていないrandのハンドルのオブジェクトまでランダム化し、その制約を適用する。 | `ch18/test_global_constraints_nested_inactive` |
| 18.5.7.1, 18.4 | `randomize() with { q.size() == 3; }`で、`q[0]`を3にし、`q`のサイズは前のままにする。サイズが3にならなければならない。 | `ch18/test_foreach_dynamic_multidim_constraint` |
| 18.11.1 | ランダム変数のないオブジェクトの`randomize()`が、制約が成り立たないときも1を返す。0を返さなければならない。 | `ch18/test_randomize_checker_state_only` |
| 18.16 | randcaseの実行ごとに、randcase項目の重み式を2回評価する。評価は最大1回までである。 | `ch18/test_randcase_weight_precision` |
| 35.6.1.1, H.7.6 | 範囲の向きが逆の仮引数へ渡したunpacked配列（`int a[3:0]`へ渡した`int up[0:3]`）が、実引数の順でCへ渡るため、Cの要素0が`up[0]`になる。実引数は左から右の順で仮引数へ代入されるので、Cの要素0は`a[0]`、すなわち`up[3]`になる。 | `ch35/test_dpi_wysiwyg_formal_types` |
| 35.5.3 | importの呼出し連鎖から呼んだexportが戻ると、連鎖のスコープが、呼び出した時のものへ戻らず、exportの中で設定したスコープのままになる。 | `ch35/test_dpi_context_call_chain` |
| 38.6, 37.17 | int、byte、longintの変数の`vpiType`が、vpiIntVar、vpiByteVar、vpiLongIntVarではなくvpiLogicVarになる。realの変数のvpiScalarが1になる。vpiTimeUnitとvpiTimePrecisionが、モジュールとシミュレーションの時間単位とは異なる値を返す。 | `ch38/test_vpi_get_property_values` |
| 38.35 | 二次元配列への`vpi_put_value_array`が、別の要素から始めて、別の順序で値を書き込む。 | `ch38/test_vpi_put_value_array_order` |
| 38.36.1 | 値変化コールバックの`s_cb_data`で渡される時刻が、現在時刻ではなく0になる。 | `ch38/test_vpi_release_handle_keeps_object` |

<a id="illegal-designs-that-it-accepts-1"></a>

### 受理してしまう規格違反の設計

| 条項 | 設計 | テスト |
| --- | --- | --- |
| 10.6.1 | 変数の部分選択に対する手続き的assign文 | `ch10/test_sched_procedural_assign_part_select` |
| 9.2.2.2〜9.2.2.4 | always_ff、always_comb、always_latchが書く変数に、別のプロセスも書き込む（警告MULTIDRIVENを出すだけ） | `ch9/test_illegal_always_ff_other_writer`, `ch9/test_illegal_always_comb_other_writer`, `ch9/test_illegal_always_latch_other_writer`, `ch9/test_illegal_always_ff_written_via_function` |
| 9.2.2.4 | 遅延または2つ目のイベント制御を持つalways_ff | `ch9/test_illegal_always_ff_delay`, `ch9/test_illegal_always_ff_two_event_controls` |
| 6.6.2 | ドライバが2つあるuwireのnet | `ch6/test_illegal_uwire_two_drivers` |
| 6.5 | 変数の重なり合うビットへの連続代入と、出力ポートが駆動し、別の場所でも代入する変数 | `ch6/test_illegal_overlapping_continuous_assigns`, `ch6/test_illegal_output_port_variable_also_assigned` |
| 26.3 | 2つのワイルドカードimportが与える名前への参照 | `ch26/test_illegal_wildcard_import_conflict` |
| 13.5.2 | 静的なtaskまたは関数のref引数 | `ch13/test_illegal_ref_in_static_task`, `ch13/test_illegal_ref_in_static_function` |
| 13.4 | output引数を持つ関数を連続代入の中で呼ぶ | `ch13/test_illegal_function_in_continuous_assign_output` |
| 30.4.1, 30.4.5 | 出力ポートから始まるモジュールパス、入力ポートで終わるモジュールパス、幅の異なるベクタの間の並列パス | `ch30/test_illegal_specify_path_from_output`, `ch30/test_illegal_specify_path_to_input`, `ch30/test_illegal_specify_parallel_width_mismatch` |
| 33.4.1.2, 33.4.1.4 | 2つのdefault liblist句と、ライブラリとliblistの両方を持つcell句 | `ch33/test_illegal_config_two_default_liblists`, `ch33/test_illegal_config_cell_library_liblist` |
| 6.7.1 | net型のキーワードの直後に`reg`を書く（`wire reg`） | `ch6/test_illegal_net_type_then_reg` |
| 6.22.2, 6.22.3 | 別々の宣言による無名のunpacked構造体型の変数の間の代入。この2つの型は等価ではない | `ch6/test_illegal_anonymous_struct_not_equivalent` |
| 23.10.4.2 | 後で作られるgenerateブロックがあると別のパラメータを指すことになる階層名を使うdefparam | `ch23/test_illegal_defparam_early_resolution` |
| 8.26.4 | 型パラメータをimplementsするクラスと、interface classの前方typedefをimplementsするクラス | `ch8/test_illegal_class_implements_type_parameter`, `ch8/test_illegal_implements_forward_typedef` |
| 8.26.6.2 | 2つのinterface classから同じ名前のtypedefを継承し、それを自分で宣言しないinterface class | `ch8/test_illegal_interface_class_typedef_conflict` |
| 16.12.22 | 決してマッチしないシーケンスを前件に置いた`\|=>` | `ch16/test_illegal_nonoverlapping_antecedent_no_match` |
| 20.7.1 | キューの次元を指す次元番号を渡した`$size` | `ch20/test_illegal_array_query_variable_dimension` |
| 20.10.1 | エラボレーション時の`$error`を、警告USERERRORとして報告する。ランナーが渡す`-Wno-fatal`を指定すると、シミュレーションが開始する。 | `ch20/test_illegal_elaboration_error_task` |
| 25.6, 30.7.4.2 | モジュールパスの端子としてのrefポートと、パスの後のshowcancelled宣言（specifyブロックを無視する） | `ch25/test_illegal_specify_ref_port_terminal`, `ch30/test_illegal_showcancelled_after_path` |
| 28.3.4 | 名前のないゲートインスタンスの配列 | `ch28/test_illegal_unnamed_gate_array` |
| 3.14.2.2 | moduleのほかの項目より後のtimeunit宣言と、最初の宣言と一致しない2回目のtimeunit宣言 | `ch3/test_illegal_timeunit_after_item`, `ch3/test_illegal_timeunit_mismatch` |
| 17.5, 17.7.1 | checkerの中の、普通のalways手続き、always_ffの中のブロッキング代入、initial手続きの中でのchecker変数への代入。およびchecker変数へ階層名で代入するmodule | `ch17/test_illegal_checker_plain_always`, `ch17/test_illegal_checker_always_ff_blocking`, `ch17/test_illegal_checker_variable_initial_assignment`, `ch17/test_illegal_checker_variable_hierarchical_write` |
| 18.5.9 | randと宣言していないプロパティを指定するsolve-before制約 | `ch18/test_illegal_solve_before_state_variable` |
| 24.3, 24.5 | programの変数を読むmoduleと、programのtaskを呼ぶmodule | `ch24/test_illegal_program_signal_from_module`, `ch24/test_illegal_module_calls_program_task` |
| 29.3.1, 29.3.4, 29.7 | ベクトル入力を持つUDP、同一入力に対して異なる出力を与える2つのエントリを持つUDPテーブル、およびUDPのinitial文内の遅延。 | `ch29/test_illegal_udp_vector_port`, `ch29/test_illegal_udp_conflicting_entries`, `ch29/test_illegal_udp_initial_delay` |
| 31.4.4, 31.4.5, 31.4.6 | 基準イベントにエッジがない`$width`と`$period`、notifierがありthresholdがない`$width`、およびエッジ制御指定子を持つ`$nochange`（specifyブロックを無視する） | `ch31/test_illegal_width_reference_not_edge`, `ch31/test_illegal_period_reference_not_edge`, `ch31/test_illegal_width_notifier_without_threshold`, `ch31/test_illegal_nochange_edge_control` |
| 33.4 | パッケージ名を別のパッケージに結び付けるcell句 | `ch33/test_illegal_config_package_binding` |
| 7.4.1 | realとして定義した型に付けたpacked次元 | `ch7/test_illegal_packed_array_of_real` |
| 9.2.2.2.2, 9.2.2.3 | always_comb内の遅延・イベント制御・fork-join、およびalways_latch内の遅延 | `ch9/test_illegal_always_comb_delay`, `ch9/test_illegal_always_comb_event_control`, `ch9/test_illegal_always_comb_fork_join`, `ch9/test_illegal_always_latch_delay` |
| 8.19 | コンストラクタ内で、初期値を持つクラス定数への代入、およびstaticと宣言したインスタンス定数 | `ch8/test_illegal_global_constant_assigned_in_constructor`, `ch8/test_illegal_static_instance_constant` |
| 6.19 | 基底型より狭いサイズ付きリテラルで与えたenumの値 | `ch6/test_illegal_enum_sized_literal_width` |
| 12.8 | fork-joinブロック内から、そのブロックを囲むループを終了するbreak | `ch12/test_illegal_break_in_fork_to_outer_loop` |
| 26.3 | ワイルドカードimportですでに見えるようになった名前の、局所の宣言 | `ch26/test_illegal_local_declaration_after_import` |
| 8.20 | `:final`を付けて宣言したpure virtualメソッド | `ch8/test_illegal_final_pure_virtual` |
| 35.5.1.3, 35.5.4 | pureとして宣言したimportのtask | `ch35/test_illegal_dpi_pure_import_task` |

<a id="cases-added-by-the-2026-10-22-depth-extension"></a>

## 2026-10-22の深さの拡張で追加したケース

これらのケースは、直接引用するテストが1本しかなかった条項を補うものです。期待結果は、リリースで実行する前に導きました。対応していない構文は、独立したオラクルによる確認とは扱わず、ソースのコメントに書いています。観測できる差異として、次のものが残っています。

- Icarus 13.0は、最後の要素をpopしたときに、キューのサイズを待つwaitを起床させません（7.10.2.7）：[test_queue_size_wait_after_pop](../tests/ch7/test_queue_size_wait_after_pop.sv)。
- Icarus 13.0は型付きコンストラクタで派生オブジェクトを生成しますが、基底ハンドル経由では基底クラスのvirtualメソッドを呼びます（8.8、8.20）：[test_typed_constructor_into_base_handle](../tests/ch8/test_typed_constructor_into_base_handle.sv)。
- Icarus 13.0は、`undefineall`後もソースマクロの定義を保持する（22.5.3）：`ch22/test_undefineall_clears_nested_macro_expansion`。
- Icarus 13.0は、引数を取らない`$stacktrace`の呼出しに値の引数を渡しても受理します（20.17.2）：[test_illegal_stacktrace_argument](../tests/ch20/test_illegal_stacktrace_argument.sv)。
- 両リリースとも、入力に反応するモジュールのNBAの処理が完了する前に、programの継続代入による出力を伝播します（24.3.2）：[test_program_output_after_module_nba_chain](../tests/ch24/test_program_output_after_module_nba_chain.sv)。
- 5.052版は、符号付き連想配列のキーを、ゼロをまたいで符号なしの値として並べます（7.8.4）：[test_assoc_signed_boundary_order](../tests/ch7/test_assoc_signed_boundary_order.sv)。
- 5.052版は、realのメンバを含む型を連想配列のキー型として受理します（7.8.5）：[test_illegal_assoc_real_member_key](../tests/ch7/test_illegal_assoc_real_member_key.sv)。
- 5.052版は、内側の文字列連結を1つの文字列の項目として保たず、2つのキュー要素に分けます（10.10.3）：[test_unpacked_concat_typed_array_and_string_item](../tests/ch10/test_unpacked_concat_typed_array_and_string_item.sv)。
- 5.052版では、ブロック外のメソッド定義で既定値を（規格どおりに）省略すると、プロトタイプの既定値が失われます（8.24）：[test_extern_method_scoped_return_type](../tests/ch8/test_extern_method_scoped_return_type.sv)。
- 5.052版は、異なる種類のイベントを並べた感度リストのプロセスを、その後の4回の入力変化だけでなく時刻0でも実行します（9.4.2.1、6.8）：[test_event_or_mixed_comma_forms](../tests/ch9/test_event_or_mixed_comma_forms.sv)。
- 5.052版は、定数を実引数とする仮引数を参照する、checkerの中のcovergroupを受理します（17.6）：[test_illegal_checker_covergroup_constant_actual](../tests/ch17/test_illegal_checker_covergroup_constant_actual.sv)。
- 5.052版は、文字を押し戻した状態でシークすると異なる位置になり、また、入出力操作が成功した後もエラー文字列を消しません（21.3.5、21.3.7）：[test_fseek_cancels_ungetc_and_clears_error](../tests/ch21/test_fseek_cancels_ungetc_and_clears_error.sv)。
- 5.052版は、NBA更新の後に動くアサーションの成功アクションで、現在の値を参照する箇所にサンプル値を出力します（4.4.2.5、16.5.1）：[test_preponed_sample_observed_before_action](../tests/ch4/test_preponed_sample_observed_before_action.sv)。
- Icarus 13.0では、LABELのアノテーションを使えません。5.052版は、新しく追加した、ラベルに依存する式のケースとパルスの境界のケースも含め、SDFのアノテーションを無視します（32.4.3、32.7）：[test_sdf_label_recomputes_delay_expression](../tests/ch32/test_sdf_label_recomputes_delay_expression.sv)、[test_sdf_pulse_limit_near_delay_boundary](../tests/ch32/test_sdf_pulse_limit_near_delay_boundary.sv)。

<a id="cases-added-after-the-2026-10-23-expression-review"></a>

## 2026-10-23の式レビュー後に追加したケース

- IEEE 11.7、6.24.1、20.7：Icarus 13.0は、`ch11/test_signed_system_cast_shape_and_value`と`ch6/test_size_cast_intermediate_context`にあるキャスト式への配列問合せをコンパイルすると、セグメンテーション違反で止まります。固定サイズの整数型の式への問合せは、規格に合っています。Verilator 5.052は、両方のテストに一致します。
- IEEE 11.3.5：Icarus 13.0は、`ch11/test_short_circuit_suppresses_fatal_operand`で、評価してはならないオペランドを評価し、その`$fatal`を実行します。選ばれるオペランドには、呼出しも、副作用も、実行時エラーもありません。Verilator 5.052は5つの呼出しをすべて飛ばし、期待出力に一致します。
- IEEE 11.3.1と6.12：`ch11/test_shortreal_result_and_condition_types`では、Icarus 13.0とVerilator 5.052がshortrealをrealとして保持し計算するため、shortrealの結果がrealの値になります（16777216.0 + 1は16777217.0、3とshortreal 0.1の積は0.3000000000）。期待出力は、規格どおりのshortrealの結果のままにしています。どちらのリリースも、このテストのオラクルとして記録していません。このテストは2026-10-28まで、realとshortrealには使えない`$bits`で型を調べていました（6.24.3、20.6.2）。

新しい`ch11/test_real_boolean_results_without_shortreal`は、realの論理演算、関係演算、insideの1ビットの結果だけを取り出して確かめます。shortrealへの対応を必要とせず、Verilator 5.052と一致します。Icarus 13.0は、`inside`に対応していないとして拒否します。このコンパイルの失敗は、実行に成功した証拠にはなりません。

<a id="cases-added-after-the-2026-10-23-associative-array-review"></a>

## 2026-10-23の連想配列レビュー後に追加したケース

新しいケースの期待値は、IEEE 1800-2023から導いたものです。Verilator 5.052（2026-09-05、vUNKNOWN-built20260905）は、初期値のシード1と73の両方で、15件のうち8件に一致します。次の7件の差異が残っており、どれも実行成功には数えません。

- IEEE 7.9.3–7.9.7：`ch7/test_assoc_method_expression_types`では、どのメソッドの式も`int`になるはずですが、`exists()`は`logic[31:0]`、first/last/next/prevは`integer`と報告されます。別のテスト`ch7/test_assoc_count_expression_types`は、num/sizeの型と個数に一致します。
- IEEE 7.9.6：`ch7/test_assoc_traversal_gaps_and_preserved_keys`では、既存のキー10と30の間にある存在しないキーから`next()`を呼ぶと、状態0を返し、キーは20のままです。1を返し、キーを30にしなければなりません。
- IEEE 7.8.7：`ch7/test_assoc_ref_allocates_before_callee_write`は、連想配列の要素を実引数にしているため、「Function/task ref argument is not of allowed type」というエラーで拒否されます。このテストは、呼び出された側が読み書きする前に要素が割り当てられることを観測します。対応していない呼出しからは、割当てを確かめられません。
- IEEE 7.8.4：`ch7/test_assoc_signed_and_unsigned_key_order`では、符号付き8ビットのキー0を、-128より先にたどります。符号付きの順序では、-128、-1、0でなければなりません。
- IEEE 7.8.4：`ch7/test_assoc_integral_index_cast_context`では、`4'hf + 4'h1`を、8ビットの添字へのキャストの文脈でのキー16ではなく、キー0と評価します。
- IEEE 7.8.6と表7-1：`ch7/test_assoc_missing_read_reports_diagnostic`では、存在しない`integer`の要素を読むと、`xxxxxxxx`ではなく、初期化された既知のビット列になります（例えば、シード1では`f7df13e4`）。この出力の不一致だけでは、もう一方の確認項目である警告については何も分かりません。
- IEEE 7.8.6：`ch7/test_assoc_invalid_write_reports_diagnostic`では、Xを含むキーに対して2つ目のエントリを作ります。この書込みは警告を出して無視し、元の1つのエントリだけを残さなければなりません。

Icarus Verilog 13.0安定版（v13_0-dirty）は、連想配列またはunpacked構造体に対応していないため、15件ともコンパイルに失敗します。これらは実際にコンパイルを試みた結果であり、合格ではなく既知の差異として記録しています。

すべての入力、変異検査、結果のスナップショット、カバレッジの変化は、[テスト追加の報告](associative-gap-tests-20261023.md)にあります。最初の15件の実行と、その後にワイルドカードと個数の確認を改良した1件の実行は、別のスナップショットとして保存しています。部分的な成功をまとめて1回の実行とは扱いません。

<a id="cases-added-by-the-2026-10-23-header-and-vpi-model-tests"></a>

## 2026-10-23のヘッダとVPIモデルのテストで追加したケース

規定のCヘッダ（附属書I、K、L、M）の新しいテストは、シミュレータが提供するヘッダの定数、型、インクルードガード、宣言を、附属書の内容と比べます。規格と異なる定義をしているヘッダが1つあります。

- IEEE H.10.1.2、I.3：Verilator 5.052のsvdpi.hは、`SV_MASK(N)`を符号なしintの`~(0xffffffffU << (N))`と定義しています。規格の定義は、intの`~(-1 << (N))`です。1になる下位ビットは同じです。[`ch35/test_svdpi_h_sv_mask`](../tests/ch35/test_svdpi_h_sv_mask.sv)は、C11で負数の左シフトを評価せずに展開後のトークンと型を照合します。空白を無視してもこの差は残ります。境界での値は[数値テスト](../tests/ch35/test_svdpi_h_mask_numeric_boundaries.sv)で別に調べます。

これらのテストが示すほかの差異は、上と同じく、対応していない機能として載せていません。Icarus Verilog 13.0のvpi_user.hとsv_vpi_user.hは、K.2とM.2の855個の定数のうち218個を定義しており、値はすべて附属書のとおりです。K.2とM.2の宣言は、ほとんどありません。そのため、定数のテストでは行が欠け、宣言のテストはコンパイルできません。vpi_compatibility.hは、どちらのリリースも提供していません（Verilatorのvpi_user.hでは、これをincludeする行がコメントになっています）。そのため、`ch36/test_vpi_compatibility_h_*`の6本では、ルーチン名が置き換わらないまま表示されます。同じ日に追加した37章のVPIの新しいテスト24本（`ch37/test_vpi_*`）は、Icarus Verilog 13.0のヘッダにない定数と、vpi_register_systfで登録したシステムタスクを使います。Verilator 5.052は、このシステムタスクを呼び出せません。24本のうち1本はIcarus Verilog 13.0に一致し、ほかは`:oracle: spec`です。

<a id="cases-added-by-the-2026-10-24-keyword-tests"></a>

## 2026-10-24のキーワードのテストで追加したケース

`generators/keywords.py`で生成したテストは、各予約語を、その語を予約する版の`begin_keywords`の領域の中で変数名として宣言します。両方のリリースが、496本のうち493本を宣言の位置で拒否します。

- IEEE 5.6、附属書B、22.14.7：Verilator 5.052は、`global`を予約する`begin_keywords "1800-2023"`と`begin_keywords "1800-2009"`の下でも、これを変数名として受理します。`gen/ch5/test_gen_kw_2023_global`、`gen/ch22/test_gen_kw_1800_2009_global`
- IEEE 5.6、22.14.2：Verilator 5.052は、`ifnone`を予約する`begin_keywords "1364-1995"`の下でも、これを変数名として受理します。`gen/ch22/test_gen_kw_1364_1995_ifnone`
- IEEE 22.14：Icarus Verilog 13.0は、版の文字列"1800-2017"と"1800-2023"を認識せず、無視すると出力して、既定のキーワード集合を使い続けます。22.14は、どちらも規格の版として挙げ、認識できない版をエラーとしています。既定の集合は附属書Bのキーワードをすべて予約しているので、`gen/ch5/test_gen_kw_2023_*`の248本は、それでも一致します。

<a id="cases-added-by-the-2026-10-24-gap-tests"></a>

## 2026-10-24の不足を補うテストで追加したケース

テストのなかった要求のために書いたテスト（[結果報告](gap-tests-20261024.md)）は、次の差異を示します。これらは、テストの作成者が残したメモから取り出し、独立したレビュー担当者が確かめたものです。上と同じように、リリースが拒否する構文や対応していない構文、内部エラー、ヘッダにない定数、リリースがモデル化していないVPIの関係、Verilatorの2状態の値は載せていません。

<a id="icarus-verilog-130-results"></a>

### Icarus Verilog 13.0：結果

| 条項 | 動作 | テスト |
| --- | --- | --- |
| 6.16（表6-9） | `string s_b = "b"`のとき、`s_b < "ab"`が1を返す（`s_b > "ab"`も1を返す）。 | `ch6/test_string_comparison_operators_and_literals` |
| 6.11.3, 6.8 |`integer unsigned u = '1;`は、`%0d`で-1と表示される。比較とシフトでは符号なしの値として扱われる。| `ch6/test_integer_unsigned_keyword` |
| 6.12, 6.13 | `1.0 + 2.0 ** -30`で初期化したshortrealが、1.0と等しくないと判定される（値を倍精度で保持している）。一方、`$shortrealtobits`の結果は3f800000である。 | `ch6/test_shortreal_ieee754_single` |
| 6.10, 23.2.2.1, 22.8 | `` `default_nettype wand ``の下で、ポート宣言だけを持つ非ANSIポート（`output [3:0] y;`）の暗黙ネットがwireになる。2つのドライバ1101と0110は、x1xxへ解決される。（連続代入、ポート接続、ゲート端子から生じる暗黙netはwandとなる。`ch6/test_implicit_net_scope_and_lookup`は一致する。） | `ch6/test_implicit_port_expression_nets` |
| 6.16.10 | 文字列配列の要素への`s[i].atoreal()`は、すべての要素に0.0を返す（`"2.5e3xyz"`、`"3.75"`、…）。空の要素は空白として出力される。 | `ch6/test_string_atoreal_scan_rules` |
| 6.19, 6.24.1 | `bit [4:0]` enumのenum値式`4'hf + 4'h1`を、5-bit基底型へのキャストの文脈（Q = 16、R = 17）ではなく、オペランドの4-bit幅（Q = 0、R = 1）で評価する。 | `ch6/test_enum_encoding_cast_to_base` |
| 6.16, 6.20 | NUL文字（`"\0"`）を含むリテラルで初期化した`parameter string S`に、NUL文字が残る。`S.len()`は、NUL文字を取り除いた文字列の長さである3ではなく、7になる。 | `ch6/test_param_literal_initializers_follow_type` |
| 7.3.1, 6.11.2 | 4状態メンバも持つpacked共用体の2状態メンバ`bit [7:0] b2`を読み出すと、格納されたx/zビットが0へ変換されず（`10001001`、0、`10001010`）、そのまま返る（`b2=1x0z10x1`、`$isunknown(m.b2)=1`、`b2+1=xxxxxxxx`）。b2の初回読取りも、`00000000`ではなく`xxxxxxxx`となる。 | `ch7/test_packed_union_mixed_two_four_state` |
| 7.4.4 | `typedef tri_t row_t [0:3]; row_t tab [0:1];`では、typedefのunpacked次元が最も遅く変化する次元となり（`$size(tab,1)=4`、`$size(tab,2)=2`、`tab[1][2]`で範囲外と報告）、部分配列への代入`one_row = tab[1]`が拒否される。typedefによる次元は宣言側の次元より速く変化するため、tabは[0:1][0:3]になる。 | `ch7/test_multidim_typedef_stages_and_shared_declaration` |
| 7.10.1 | 境界が変数であるキュースライス`q[a:b]`は、すべての境界の組に対してキュー全体`size=5: 10 20 30 40 50`を返す。 | `ch7/test_queue_slice_bounds_clip_and_empty` |
| 11.4.7, 11.3.5 | 最初のオペランドが偽でも、`->`の第2オペランドを評価する。`lhs(1'b0) -> rhs(1'b0)`がrhsを呼び出す（`nr=1`）。`&&`と`->`では、最初のオペランドが論理的に偽なら、第2オペランドを評価してはならない。 | `ch11/test_logical_operands_evaluated_once_and_unknown_left` |
| 11.4.1, 11.4.10 | -16を格納した`int arr[4]`の要素に対する`arr[k] >>>= 2`が、0を詰めてシフトした1073741820になる。int変数に対する`x >>>= 2`と`arr[1] = arr[1] >>> 2`は、-4になる。複合代入の意味は、二項演算子を使ったブロッキング代入と同じである。また、符号付きオペランドの\>\>\>は、符号ビットを詰める。 | `ch11/test_compound_assignment_index_evaluated_once` |
| 11.5.1 | 2状態の`bit [7:0] b`に対するビット選択は、範囲外の添字（`b[i8]`、i8 = 8）またはxの添字でxを読み出す。また、全範囲が範囲外となる`q4 = b[i9 +: 4]`では、2状態の`bit [3:0] q4`にxが残る（`xxxx`）。2状態値の不正な選択で、0を読み取る。 | `ch11/test_vector_select_declared_bounds_direction_and_invalid` ;不正なbit型の`gen/ch11/test_gen_cross_index_*`のケース18件 |
| 26.3 | `import lp::*;`より前に記述した`localparam int k_first = k;`は、import後に`k`を再度参照すると`lp::k`を返す（5）。後続の参照がない場合は、コンパイル単位の`k`（100）になる。参照より前のワイルドカード候補だけを使えるため、100でなければならない。 | `ch26/test_package_lookup_reference_point` |
| 28.6 | データが0または1で、制御がxまたはzのnotif0とnotif1が、StXを示す。表28-5では、H（データ0）とL（データ1）であり、StHとStLと表示される。 | `ch28/test_notif_gate_truth_table_all_inputs` |
| 28.7, 28.14 | ネットの唯一のドライバであるrnmosとrpmosが、出力をstrongの強度（St0、St1、StX）で表示し、表28-6がLまたはHと定める箇所でもStXを表示する。規格では、strongのデータをpullへ下げなければならない（Pu0、Pu1、PuX、PuL、PuH）。netにzの2つ目のドライバがあると、rnmosは正しい値を示すが、rpmosは正しくならない。nmosとpmosは一致する。 | `ch28/test_mos_switch_truth_tables` |
| 28.9, 28.14 | rcmosが、strongのデータをstrongのまま通す（St0、St1）。28.14ではpullへ下げなければならず、同じネットに接続したrnmosとrpmosの対ではその結果になる。rcmosの既知の差異を、その対と比べたもの。 | `ch28/test_rcmos_switch_rnmos_rpmos_equivalence` |
| 28.8 | 2つの遅延（d1、d2）を持つtranif0が、制御が1へ立ち上がるとき（スイッチがオフになるとき）にd1を、0へ立ち下がるとき（オンになるとき）にd2を使う。28.8では、最初の遅延がターンオン遅延、2番目がターンオフ遅延である。tranif1は一致する（tests/ch28/test_pass_switch_control_delay_forms.sv）。 | `ch28/test_tranif0_control_turn_on_off_delays` |
| 28.12.4 | 強度の定まらないドライバを持つwandとworで、650、65X、56X、56Xではなく、St0、St1、St0、StXになる（wired netでドライバの強度を無視する、既知の差異）。 | `ch28/test_wired_logic_ambiguous_strength_combinations` |
| 30.5.1 | 負のモジュールパス遅延（-3のspecparam、または1-6）がゼロとして扱われず、遅延なしで生じるべき出力変化が実行中に一度も現れない。 | `ch30/test_specify_negative_path_delay` |
| 30.7.4.2 | showcancelledとpulsestyle_ondetectを無視する。負パルスにより、on-eventなら15、on-detectなら12から17までxになるべきところ、出力が1に留まる。 | `ch30/test_showcancelled_negative_pulse_x` |
| 32.3 | 対応するモジュールパスのないIOPATHエントリを、警告ではなく"SDF ERROR: Unable to match ModPath"として報告する。ほかのエントリの注釈は行う。 | `ch32/test_sdf_unannotatable_entry_warning` |
| 36.5, 36.8.1 | sizetfが12を返すvpiSizedFuncが、32ビットを返す（"function result: 00000f01"）。Icarusは、sizetfではなく、コンパイル時の.sftファイルから幅を取る。ほかの行はすべて一致する。 | `ch36/test_vpi_systf_task_function_places` |
| 37.39 | パス端子のvpi_get(vpiDirection)がvpiInput、vpiOutput以外の値を返し、vpi_handle(vpiModPath, path_term)がNULLを返す。パスのvpiModuleと、パスのvpi_get_delays、vpi_put_delaysは一致する。 | `ch37/test_vpi_mod_path_relations_delays` |
| 37.41, 13.4 | 関数に対するvpiFuncTypeが、integerではvpiSizedFunc、timeではvpiSizedSignedFuncを返す。37.41は、それらの型にこの値を定めていない。 | `ch37/test_vpi_function_decl_type_range` |
| 38.3 | vpi_compare_objectsは、同じハンドルにだけ1を返す（jが範囲外のmem[j]も含む）。同じ要素への異なるハンドルには0を返す。例えば、j == kでのmem[j]とmem[k]、およびmem[j]とvpi_handle_by_index(mem, 0)である。 | `ch38/test_vpi_compare_objects_current_object` |
| 38.15, K.2 | vpi_user.hが、s_vpi_vecvalのavalとbvalを、PLI_UINT32ではなくPLI_INT32として宣言している（図38-8）。 | `ch38/test_vpi_value_time_delay_structures` |
| 38.34 | vpiInertialDelayとvpiTransportDelayが予約済みイベントを除去せず、3モードすべてがvpiPureTransportDelayと同じ動作になる。 | `ch38/test_vpi_put_value_delay_modes_queue` |
| 38.19 | vpi_handle_by_index(scalar, 0)がハンドルs[0]を返す。スカラのビット選択は規格違反（11.5.1）なので、38.19ではNULLでなければならない。使っていない変数も、VPIのモデルに含まれない。 | `ch38/test_vpi_handle_by_name_scope_index` |
| 38.27, 38.25 | vpi_mcd_openまたは$fopenですでに開いているファイルにvpi_mcd_openを行うと、既存の記述子ではなく新しい記述子を返す。ファイルを開いていないチャネルへのvpi_mcd_flushが0を返す（fflush(NULL)を呼んでいる）。 | `ch38/test_vpi_mcd_open_reuse` |

<a id="icarus-verilog-130-illegal-designs-that-it-accepts"></a>

### Icarus Verilog 13.0：受理してしまう規格違反の設計

| 条項 | 動作 | テスト |
| --- | --- | --- |
| 6.21 | 動的配列の要素へのノンブロッキング代入`da[1] <= 2;`を受理する。 | `ch6/test_illegal_nonblocking_to_dynamic_array_element` |
| 7.4.1 | 単一のサイズで指定したpacked次元`bit [8] octet;`を、エラーなしで受理する。packed次元には、`[ constant_expression : constant_expression ]`の範囲が必要である。 | `ch7/test_illegal_packed_dimension_single_size` |
| 8.17 | extends句ですでにコンストラクタの引数を与えているサブクラス（`extends base_c(5)`）で、明示的な`super.new(3)`を受理する。 | `ch8/test_illegal_super_new_with_extends_arguments` |
| 29.7 | 出力regではなく入力に代入するUDPのinitial文を受理する。 | `ch29/test_illegal_udp_initial_assigns_input` |
| 30.4.2, 30.4.5, 30.4.6 | 始点のリスト`(a, b => y)`や終点のリスト`(b => y, z)`を持つ並列のモジュールパスを受理する。構文30-3では、並列接続の入力端子と出力端子は1つずつであり、30.4.5と30.4.6は、始点や終点が複数のときに完全接続を求める。（Verilator 5.052も受理する。specifyのパスを検査しない。） | `ch30/test_illegal_specify_parallel_multiple_sources`, `ch30/test_illegal_specify_parallel_multiple_destinations` |

<a id="verilator-5052-results"></a>

### Verilator 5.052：結果

| 条項 | 動作 | テスト |
| --- | --- | --- |
| 17.3, A.4.1.4 | パッケージの外に置いたcheckerのインスタンスで、空の実引数（実引数のない位置指定のエントリと`.formal()`）を受理します。slangは拒否し、17.3と16.8はどちらの読みにも根拠を与えるので、スイートはどちらの読みも許容し、これに依存するテストはありません。 | なし（`ch17/test_checker_instantiation_connection_forms`のコメントを参照） |
| 6.16.3 | `getc()`の型が、プロトタイプの符号付き`byte`（`byte`、-23）ではなく、符号なしの`bit[7:0]`になる。`$typename`は`bit[7:0]`を出力し、文字8'he9に対する`s.getc(64'h1_0000_0002)`は233を出力する。 | `ch6/test_string_getc_index_rules` |
| 6.16.9 | atoi、atohex、atooctが、Cのstrtolと同じように、先頭の空白を読み飛ばして符号を解釈する。`" 12".atoi()=12`、`"-12".atoi()=-12`、`"+12".atoi()=12`、`"-ff".atohex()=-255`、`"-7".atooct()=-7`。規格では、先頭の数字とアンダースコアだけを読み、符号を解釈しないので、これらはすべて0になる。 | `ch6/test_string_ato_integer_scan_rules` |
| 6.19.5.3, 6.19.5.4 | メンバでない値（{A = 1、B = 2、C = 3}に対する`t_t'(7)`）では、next()がA、prev()がB、next(2)がBを返す。logic [2:0]のenumの`l_t'(3'd6)`では、next()とprev()がP（001）を返す。規格では、enumの既定の初期値、すなわち基底型がintなら0、logicならxxxを返す。（既定の値0自体に対しては、prev()が0を返す。） | `ch6/test_enum_next_prev_from_non_member` |
| 6.19.5.5, 20.6.1 | `$typename(c.num())`が、num()のプロトタイプの戻り値の型`int`ではなく`bit[31:0]`を出力する（値3と、符号付きの比較`c.num() - 5 < 0`は正しい）。 | `ch6/test_enum_num_name_result_types` |
| 6.22.1 f, 7.4.2 | `int fa [0:3]`と`int fd [4]`に対する`type(fa) == type(fd)`が0を返す。`[4]`は範囲[0:3]の宣言であり（7.4.2）、固定長配列の範囲と対応する要素が同じなので、2つの型は合致する（1になる）。 | `ch6/test_type_matching_rules_by_type_compare` |
| 6.24.1, 20.6.1 | `bit [3:0] b`に対する`$typename(signed'(b))`と、`bit signed [3:0] bs`に対する`$typename(unsigned'(bs))`が、`logic[3:0]`になる。2状態のオペランドの符号キャストが4状態のベクタになっている。要素はbitでなければならない（サイズキャスト`8'(b)`は、規格どおり`bit[7:0]`になる）。`$typename`の出力には`signed`も出ない（`$typename(bit signed [3:0])`が`bit[3:0]`になる）。Icarus Verilog 13.0には、データ型を渡す`$typename`がない。 | `ch6/test_cast_size_sign_keep_state_domain` |
| 20.5, 6.24.1 | `$shortrealtobits`が、32ビットの単精度のビット列（`c0200000`、`40580000`）ではなく、64ビットの倍精度のビット列を返す（-2.5に対する`$shortrealtobits(n)`は`c004000000000000`と表示され、`$shortrealtobits(3.375)`を代入した32ビットの変数は0になる）。 | `ch6/test_cast_shortreal_round_vs_bit_pattern` |
| 7.4.1, 6.22.1 e, 6.23 | 幅が決まっている整数型と、それに対応するベクタ型を比べると0になる（`type(byte) == type(bit signed [7:0])`。そのベクタのtypedefでも同じ。shortint、int、longint、integer、timeでも同じ）。`type(int) == type(int)`は1になる。規格では、これらは合致する型なので1になる。 | `ch7/test_integer_atom_types_match_vector_types` |
| 7.4.5 表7-1 | real、shortreal、string、クラス、interface class、virtual interfaceを要素とする固定長のunpacked配列を、範囲外の添字（[0:3]に対する7）や、xのビットを含む添字で読むと、0.0、""、nullではなく、格納されている要素の値（1.5、2.5、"full"、nullでないハンドル）を返す。また、イベントの配列の要素を読むか`== null`と比べると、C++のビルドに失敗する（`cannot convert 'VlEvent' to 'IData'`）。 | `ch7/test_array_invalid_index_read_handles_real_string` |
| 7.4.5 表7-1 | キュー、動的配列、連想配列、固定長配列、unpacked構造体、unpacked共用体を要素とする`[0:1]`の配列を添字5または2'bx0で読むと、格納されている要素（サイズ2/3/1、1,2,3、格納されている構造体と共用体）を返す。規格では、空の配列、'x/'0の配列、メンバの既定値を持つ構造体（初期値の代入c = 9を含む）、最初のメンバが'xの共用体になる。 | `ch7/test_array_invalid_index_read_aggregates` |
| 7.4.5 表7-1 | C側で要素をNULLでないポインタにした`chandle ch [0:3]`を、添字7または2'b1xで読むと、nullではなく、nullでないchandle（`null=0`）を返す。 | `ch7/test_array_invalid_index_read_chandle` |
| 7.5.1, 13.5.2 |`d = new[3](d)`によって、タスクの`d[1]`への`ref int r`が古くなった後、タスク内の後続の書込み`r = 99`は、古くなった要素だけを変える（`5 6 7`）のではなく、新しい配列を変える（`t=4: 5 99 7`）。| `ch7/test_dynamic_array_new_discards_data_and_references` |
| 7.10.1 | q = {10,20,30,40,50}のとき、`q[5:5]`が`{}`ではなく`{50}`を、`q[-1:-1]`が`{}`ではなくキュー全体を、`q[1:3'b0z1]`（境界にzのビットを含む）が`{}`ではなく1要素を返す。範囲内のスライス、端を切り詰めるスライス、逆向きのスライスは正しい。 | `ch7/test_queue_slice_bounds_clip_and_empty` |
| 7.10.5 | 満杯の`int bq[$:2]`への`insert(1, 9)`は、添字2を超えて押し出される要素を捨てず（`0 9 1`）、4要素に増やす（`0 9 1 2`）。push_back、push_front、および[$+1]への書込みでは、境界が正しく扱われる。 | `ch7/test_bounded_queue_methods_discard_beyond_bound` |
| 7.10.5 | 5要素の上限なしのキューを`int bq[$:2]`へ代入すると、3要素`20 21 22`ではなく2要素`20 21`になる。連結の代入では、上限が正しく働く。 | `ch7/test_bounded_queue_assign_discards_beyond_bound` |
| 7.12.1, 7.8.4 | `int dn [4:1] = '{7,0,9,5}`では、find_first/find_first_indexが0で5、find_last/find_last_indexが3で7になる。期待値は、4で7、1で5である。`up [1:4]`の添字は0と3となる（期待値は1と4）。キー-5、0、3、10を持つ`int aa[int]`で、find_first/find_lastがfirst()/last()の順序（-5で6、10で4）ではなく、符号なしのキー順（3で8、-5で6）に従う。 | `ch7/test_array_locator_first_last_by_range_and_min_tie` |
| 7.12.2 | `int b[$] = '{3, -1, 2}`に対する、with句のない`sort()`と`rsort()`が、符号付きのintの関係演算子による順（`-1 2 3`、`3 2 -1`）ではなく、符号なしの順（`2 3 -1`、`-1 3 2`）に並べる。with句がある場合と、文字列、構造体では、結果は正しい。 | `ch7/test_array_ordering_methods_with_and_iterator` |
| 7.12.3 | リダクションの結果の幅が、要素の型やwith式の幅にならない。`$bits(b.sum(v) with (int'(v)))`は8（期待値は32）、{8'h0f、8'h0e}に対する`lo.sum with (item[3:0])`は29で`$bits`が8（期待値は13と4）、`bit ba[4] = '{1,1,1,0}`に対する`ba.sum()`は3（期待値は1ビットの結果の1）になる。int'()の和の値は正しい。 | `ch7/test_array_reduction_result_type_and_with_width` |
| 8.23 | 独自の非virtualの`f`を宣言した派生クラスで、`base_c::f()`を呼ぶと、base_cのメソッド（和は124）ではなく、派生側の`f`（和は224）が動く。`base_c::pv`、`base_c::pub`、`base_c::ps`は、基底側のメンバを正しく選ぶ。 | `ch8/test_class_scope_base_members_from_derived` |
| 11.4.6 | 異なるオブジェクトを指す2つのハンドル（interface classのハンドルの`i1 !=? i3`。普通のクラスの`b1 !=? b2`も同じ）と、異なる2つのchandle（`c1 !=? c2`）の`!=?`が0になる。クラス、interface class、chandleのオペランドでは、ワイルドカードの演算子は==と!=と同じなので、結果は1になる。 | `ch11/test_equality_class_interface_chandle_handles` |
| 11.4.12.1 | 繰り返し回数が0の複製で、オペランドを評価しない。Z = 0の`{{Z{next()}}, 4'hf}`で、呼出し回数が0のままになる。複製のオペランドは、繰り返し回数が0でも、ちょうど1回評価する。 | `ch11/test_concatenation_pattern_string_operand_and_replication_once` |
| 11.2.1, 20.4.1, 20.5 |localparam内の`$shortrealtobits(0.5)`は00000000を返し、同じ位置の`$bitstoshortreal`は0.0を返す。| `ch20/test_conversion_functions_constant_expressions` |
| 20.2 | `$finish(0)`の後も呼出し元の手続きが続行し、実行終了前に`10: after $finish`を出力する。 | `ch20/test_finish_ends_simulation` |
| 20.2, 24.7 | 最初のprogramからの`$exit()`は、呼出し元の手続きの残りを実行した後（`5: p_first after $exit`）、シミュレーション全体を直ちに終了する（5）。 | `ch20/test_exit_waits_for_programs` |
| 19.5, 19.5.2, 19.7（`ch19/test_cg_at_least`ですでに挙げたもの） | `at_least`が無視され、各ビンは最初のヒットでカバー済みとなる（`value bin after 0, 1, 2: 100`）。 | `ch19/test_cg_bin_hit_counts` |
| 27.5, 23.3.1 | `--top-module`を指定しないと、条件generate内で自分自身からしかインスタンス化されないモジュール`self_only`を、トップレベルのモジュールとしてエラボレーションし、そのinitial手続きを実行する（"self_only elaborated with D=2"）。自身のインスタンスを含むモジュールは、トップレベルモジュールではない。 | `ch27/test_generate_recursive_module` |
| 26.6 | `import xt_base::w;`より前に`export xt_base::*;`を書いたpackageでは、`w`が可視にならない。`xt_early::w`をimportしたモジュールは、`xt_base::w`（2）ではなく、コンパイル単位の`w`（200）を取得する。exportは対応するimportより前に置ける。 | `ch26/test_package_export_transitivity` |
| 26.6 | `export p::*`は、packageが一度も参照していないワイルドカードimportの候補もexportする。コンパイル単位で名前解決すべき箇所（500、700）で、`xw_pkgwild`経由では`xw_base::b`（2）、`xw_list`経由では`xw_other::c`（3）になる。 | `ch26/test_package_export_wildcard_forms` |
| 26.5, 26.3 | `import so_e::*;`に続いて`import so_i::c;`があるモジュールで、非修飾の`c`がワイルドカードの候補`so_e::c`（4）を参照する。明示importを優先しなければならない（7）。 | `ch26/test_package_search_order_cases` |
| 26.3 | 局所の`z`の宣言より前にある`z`への参照が、コンパイル単位の`z`（300）ではなく、後に出てくる局所の宣言（30）を指す。また、ワイルドカードimportより前にある`k`への参照も、`lp::k`（5）を指す。 | `ch26/test_package_lookup_reference_point` |
| 29.5 | 表の行`1 1 : 0 : 1`と`1 1 : 1 : 0`が現在の状態に応じて次の状態を選ぶ、レベルセンシティブな逐次UDPで、状態0のままsが立ち上がって入力が1 1になると、1ではなく0になる。現在の状態の欄を使っていない。 | `ch29/test_udp_level_sequential_next_state_by_current` |
| 29.8 | UDPのインスタンスの遅延（`u_and2 #3`、`u_buf #(2, 4)`）を無視し、出力がすぐに変わる（逐次UDPについては上に挙げた。ここでは組合せUDPでも同じである）。 | `ch29/test_udp_instance_delay_name_and_terminal_forms` |
| 36.10.1, 38.36.2 | 時刻の型がvpiSuppressTimeのcbAfterDelayの登録を受理する。38.36.2はこれをエラーとしているが、vpi_chk_errorは0を返し、cbPLIErrorのコールバックも起きない。 | `ch36/test_vpi_chk_error_pli_error_callback` |
| 38.36.2 | cbNextSimTimeのコールバックのcb_data-\>timeに、現在のシミュレーション時刻（30）ではなく、登録したときの時刻のフィールド（2）が入る。 | `ch38/test_vpi_time_callbacks_without_events` |
| 38.21, 38.36.2 | vpi_handle_by_nameが、空のmoduleのインスタンス（u_sub）に対してNULLを返す。また、vpi_register_cbが、vpiScaledRealTimeを無視する（highとlowを遅延として読む）。 | `ch38/test_vpi_time_callback_scaled_real` |
| 38.4, 20.2 | vpi_control(vpiFinish, 0)が、ルーチンの実行中に'- :0: Verilog $finish'を出力する（ファイル名が空なので、ランナーが取り除くバナーに当てはまらない）。$finish(0)は何も出力しない。 | `ch38/test_vpi_control_finish_on_return` |
| 38.11 | vpi_get_str(vpiName)の返すポインタが指す文字列が、後で別のオブジェクトにvpi_get_strを呼んでも変わらない。すべての呼出しで共有する1つの一時バッファにはなっていない。 | `ch38/test_vpi_string_buffers` |
| 38.34 | vpi_put_valueが、どの遅延モードでも遅延を無視して、すぐに値を設定する。最後に設定した値が残る。 | `ch38/test_vpi_put_value_delay_modes_queue` |
| 38.34 | 連続代入が駆動するnetへのvpi_put_valueの効果が、観測できない（netはドライバの値10のままになる）。 | `ch38/test_vpi_put_value_net_deposit` |
| 38.34 | 名前付きイベントへのvpi_put_valueが、そのイベントをトリガしない。 | `ch38/test_vpi_put_value_event_vector_scaled` |

<a id="verilator-5052-illegal-designs-that-it-accepts"></a>

### Verilator 5.052：受理してしまう規格違反の設計

| 条項 | 動作 | テスト |
| --- | --- | --- |
| 6.5 | モジュール変数の宣言より前の行で、その変数への手続き的な書込みを受理する。 | `ch6/test_illegal_variable_used_before_declaration` |
| 6.5, 23.3.3 | 変数を、インスタンスのinoutポートへ接続しても受理する。 | `ch6/test_illegal_variable_actual_on_inout_port` |
| 6.5, 23.2.2.3 | `inout var logic p`を受理する。 | `ch6/test_illegal_inout_port_declared_as_variable` |
| 6.5, 11.5.3 | `assign v[0] = ...`と`initial v[i] = ...`を同時に受理する（iは変数）。 | `ch6/test_illegal_variable_index_prefix_mixed_writers` |
| 6.6.2 | uwireベクトルのbit 1を共有する2つの連続代入を受理する。 | `ch6/test_illegal_uwire_overlapping_bit_drivers` |
| 6.12, 11.3.1 | 実数の`r`を伴う`r & 1`と`r << 1`を受理する（警告のみ）。 | `ch6/test_illegal_real_operand_bitwise_and`, `ch6/test_illegal_real_operand_shift` |
| 6.19 | 階層名（インスタンスのlocalparamを指す`A = u.BASE`）を使うenumの値を受理し、Aを4にする。enumの値に階層名は使えない。 | `ch6/test_illegal_enum_value_hierarchical_name` |
| 6.19 | `enum logic signed [3:0] {LO = -7, HI = 8}`を受理し、HIを-8に切り詰める。8は符号付き4ビットの基底型の範囲を外れる（捨てるビットの0が、符号ビットの1と異なる）ので、エラーである。 | `ch6/test_illegal_enum_signed_value_out_of_range` |
| 6.21 | 宣言`int count;`より前の行にある`initial count = 5;`を受理する。変数宣言は、その変数への単純名による参照より前になければならない。 | `ch6/test_illegal_variable_referenced_before_declaration` |
| 6.21 | static task内とinitialブロック内で、初期化式を持ちながらstaticキーワードを付けていないstatic変数宣言を受理する。 | `ch6/test_illegal_static_task_variable_initializer_no_keyword`, `ch6/test_illegal_initial_block_variable_initializer_no_keyword` |
| 6.21 | 手続きブロックの外でクラスのオブジェクトのメンバを読む`assign w = h.value;`を受理する。 | `ch6/test_illegal_continuous_assign_reads_class_member` |
| 6.21 | automaticなtaskの変数への`force av = 1;`を受理する。 | `ch6/test_illegal_force_automatic_variable` |
| 7.12.3, 11.4.8 | int配列への`a.and with (real'(item))`を受理する。with式の型はrealであり、ビット単位のANDは定義されていない。 | `ch7/test_illegal_reduction_and_with_real_expression` |
| 8.19 | コンストラクタでインスタンス定数（`k` または `size`）への2回目の代入を受理する。 | `ch8/test_illegal_instance_constant_assigned_twice`, `ch8/test_illegal_const_property_assigned_twice` |
| 8.19 | コンストラクタの中で代入する`const static int limit;`（staticとして宣言したインスタンス定数）を受理する。 | `ch8/test_illegal_const_static_instance_constant` |
| 11.5.1 | `logic [7:0] v`に対する`v[0:3]`を受理し、設計を実行する。添字付きでない部分選択では、最初の式が2番目の式より上位のビットを指さなければならないので、この設計は規格に違反する。 | `ch11/test_illegal_part_select_reversed_bounds` |
| 19.5.2 | `bins others[] = default sequence;`を受理する。 | `ch19/test_illegal_cg_default_sequence_array` |
| 19.8.1 | `w`が、オーバーライドしたsampleメソッドの仮引数であるとき、`option.weight = w;`を受理する。 | `ch19/test_illegal_cg_sample_arg_in_option` |
| 28.3.5 | 同じ名前のゲートインスタンス配列を2つの範囲で2回宣言しても（`t_nand[0:1] (...), t_nand[2:3] (...)`）、エラーなしで受理する。1つのインスタンス名が持てる範囲は1つだけである。 | `ch28/test_illegal_gate_array_split_range` |
| 26.3 | 同じソースファイルの後のほうで宣言したパッケージをimportするmoduleを受理する。パッケージは、importするスコープより先にコンパイルしなければならない。 | `ch26/test_illegal_package_imported_before_compiled` |
| 26.3 | 1つのスコープで、2つの異なるパッケージから`width`を明示importしても受理する。 | `ch26/test_illegal_package_explicit_import_two_packages` |
| 26.3 | `width`を自分で宣言しているスコープへの、`width`の明示importを受理する。 | `ch26/test_illegal_package_explicit_import_local_name` |
| 24.3, 3.14.2.2 | programの中の、最初のものと一致しない後のtimeunitと、繰り返しではないのに項目の間に置いたtimeprecisionを受理する。 | `ch24/test_illegal_program_timeunit_mismatch`, `ch24/test_illegal_program_timeprecision_after_item` |
| 29.3.6 | 29.3.6が逐次UDPの出力欄だけに許可する`-`を、組合せUDPの表でも受理する。Icarus Verilog 13.0 は内部アサーションで停止する。 | `ch29/test_illegal_udp_hyphen_combinational` |
| 29.7 | 2つの代入を持つbegin-endブロックを、UDPのinitial文として受理する。 | `ch29/test_illegal_udp_initial_block` |
| 35.5.4 | ref仮引数を持つimport宣言を受理する（C関数がないため、リンクの段階だけが失敗する）。 | `ch35/test_illegal_dpi_import_ref_formal` |
| 35.5.4（脚注25） | moduleの中の`import "DPI-C" function :initial int c_f();`を受理する。 | `ch35/test_illegal_dpi_import_override_specifier` |
| 35.5.2 | output引数を持つpureのimport関数を受理する。 | `ch35/test_illegal_dpi_pure_function_output` |

<a id="both-releases-results"></a>

### 両方のリリース：結果

| 条項 | 動作 | テスト |
| --- | --- | --- |
| 3.13 | specifyブロックの`specparam`がモジュール項目と同名だと、再定義として拒否します。3.13 f)はspecifyブロックも独自の名前空間を持つとしており、素直に読めば許されます。slangも拒否するので、スイートはどちらの読みも許容し、これに依存するテストはありません。 | なし（`ch3/test_element_and_block_name_spaces`のコメントを参照） |
| 26.3 | `import lv::y;`より前にある`y`への参照が、コンパイル単位の`y`（400）ではなく、`lv::y`（7）になる。明示importした名前が局所的に見えるのは、そのimportより後だけである。Verilatorは、`w_first`も、後に出てくる局所の`w`を指すものとする（300ではなく30）。 | `ch26/test_package_local_visibility` |

<a id="both-releases-illegal-designs-that-it-accepts"></a>

### 両方のリリース：受理してしまう規格違反の設計

| 条項 | 動作 | テスト |
| --- | --- | --- |
| 6.12, 11.3.1 | 実数の`r`を伴う`r % 2.0`を受理する（Verilatorでは警告のみ）。 | `ch6/test_illegal_real_operand_modulus` |
| 6.20.5 | 両方とも、宣言より前の行での、モジュール本体のspecparamへの参照（initialブロックの中の`$display("%0d", tHold)`）を受理し、5を出力する。specifyブロックの外で宣言するspecparamは、参照する前に宣言しなければならない。 | `ch6/test_illegal_specparam_used_before_declaration` |
| 6.21 | 両方とも、動的配列の要素を読む連続代入`assign w = da[0];`を受理する。このような参照は、手続きブロックの中に限られる。 | `ch6/test_illegal_continuous_assign_reads_dynamic_element` |
| 27.4, 27.6 | 両方とも、名前のないループgenerateブロックの中への、moduleからの階層参照`genblk1[1].x`を受理する。その中の宣言を参照できるのは、そのブロックの階層の中からだけである。genblk\<n\>という名前は、外部インタフェースのためだけのものである。 | `ch27/test_illegal_generate_unnamed_loop_block_reference` |
| 29.3.4 | 入力がすべてx、出力がx以外の組合せUDPエントリ`x x : 1;`を受理する（29.3.4はxを要求する）。 | `ch29/test_illegal_udp_all_x_entry_not_x` |
| 29.3.6 | 逐次UDPのエントリで、現在の状態の欄に値の変化(01)を書いても受理する。表29-1では、(vw)は入力の欄だけに書ける。 | `ch29/test_illegal_udp_value_change_in_state_field` |
| 29.7, 29.3 | UDP内の`initial q = 2;`を受理する。init_valは、1'b0、1'b1、1'bx（およびそれらの大文字表記）、1、0だけを許す。 | `ch29/test_illegal_udp_initial_value_two` |
| 30.4.1 | `input var logic a`と宣言した入力ポート（変数）を始点とするモジュールパスを受理する。30.4.1では、始点はnetでなければならない。 | `ch30/test_illegal_specify_path_source_variable_port` |
| 33.4.1.1 | 両方とも、design文に別のconfigの名前を書いたconfigを受理する（Icarusは、config宣言を読み飛ばす）。 | `ch33/test_illegal_config_design_is_config` |

<a id="cases-added-by-the-2026-10-24-gap-tests-second-run"></a>

## 2026-10-24の不足を補うテストで追加したケース（2回目）

テストのなかった要求のためのテストの2回目の実行（[結果報告](gap-tests-2-20261024.md)）は、次の差異を示します。これらも、作成者のメモから取り出し、独立したレビュー担当者が確かめたものです。テストのほとんどは規格違反の設計なので、ほとんどの行は、リリースが受理してしまう設計です。上と同じように、リリースが拒否する構文や対応していない構文、別の理由による拒否、内部エラー、ヘッダにない定数、Verilatorの2状態の値は載せていません。

<a id="icarus-verilog-130-results-second-run"></a>

### Icarus Verilog 13.0：結果（2回目）

| 条項 | 動作 | テスト |
| --- | --- | --- |
| 6.16 | k = 32'h0000_4142の`String'(k)`に、値0の2バイトが残る（ABの前に空白を2つ出力する）。6.16では"\0"の文字を取り除くので、"AB"になる。 | `ch6/test_illegal_string_assigned_int_without_cast` |
| 8.14, 8.20 | 派生オブジェクトを指す基底クラスのハンドルを通してvirtualメソッドを呼ぶと、基底側が動く（b.virt_get()が54ではなく12になる）。test_typed_constructor_into_base_handleですでに挙げた差異と同じ種類のものである。 | `ch8/test_base_handle_redeclared_members_and_virtual_dispatch` |
| 16.3 | 即時`cover`文を読み飛ばす。式を評価せず、式の中の関数も呼び出さず、式が真でも成功文を実行しない。 | `ch16/test_immediate_cover_pass_statement` |
| 24.2, 4.4 | moduleと同じ時刻に起床するprogramのinitialを、moduleのActive領域の文より前、NBAの更新より前に実行する（b = 0を先に出力する）。 | `ch24/test_program_reactive_region_after_nba` |
| 28.5, 6.7.1 |入力が定数1'bzまたは未駆動ネットであるbufやnotの出力が、zになる。表28-4ではxであり、ネットはドライバの値をとる（6.7.1）。zを保持する変数を入力にするとxになる。| `ch28/test_buf_not_constant_z_and_undriven_input` |
| 38.37 | vpi_user.hは、t_vpi_systf_dataのtfnameフィールドをPLI_BYTE8*ではなくconst char*として宣言する。 | `ch38/test_vpi_systf_data_structure` |

<a id="icarus-verilog-130-illegal-designs-that-it-accepts-second-run"></a>

### Icarus Verilog 13.0：受理してしまう規格違反の設計（2回目）

| 条項 | 動作 | テスト |
| --- | --- | --- |
| 3.12.1 | `import $unit::*;`を受理し、設計を実行する。コンパイル単位のスコープには名前がなく、importできない。 | `ch3/test_illegal_unit_scope_import` |
| 5.9.1 | "\x4z"を受理する（\x4を読み、その後にzを読む）。zは、エスケープの数字にも、1桁の\xエスケープの直後の文字にもなれない。 | `ch5/test_illegal_string_hex_escape_z_digit` |
| 5.12 | 値の式`1 + (* inner *) 2`の中に属性インスタンスを含む属性を受理する。 | `ch5/test_illegal_attribute_value_contains_attribute` |
| 6.9.1 | xのビットを含むベクトル範囲の境界を受理する。 | `ch6/test_illegal_vector_range_x_bound` |
| 6.9.1 | zビットを含むベクトル範囲の境界を受理する。 | `ch6/test_illegal_vector_range_z_bound` |
| 6.9.1 | 実数のパラメータを、ベクトルの範囲の境界として受理する。 | `ch6/test_illegal_vector_range_real_bound` |
| 6.20.2, 6.22.3 | enum型のパラメータの値として、代入互換でないintのリテラルを受理する。 | `ch6/test_illegal_enum_parameter_assigned_int` |
| 6.20.2, 6.22.3 | enum型パラメータを上書きするintリテラルを受理する。 | `ch6/test_illegal_enum_parameter_overridden_with_int` |
| 7.4.2 | xのビットを含むunpacked次元の境界を受理する。 | `ch7/test_illegal_unpacked_range_x_bound` |
| 7.4.2 | zのビットを含むunpacked次元の境界を受理する。 | `ch7/test_illegal_unpacked_range_z_bound` |
| 8.4 | 無関係なクラスのハンドル同士の==と、クラスのハンドルのインクリメントb++を受理する。 | `ch8/test_illegal_class_handle_equality_unrelated_classes`, `ch8/test_illegal_class_handle_increment` |
| 8.7 | `static function new()`と宣言したコンストラクタを受理する（規格に合う対照の呼出しを取り除いて確認した）。 | `ch8/test_illegal_static_constructor` |
| 8.7 | `virtual function new()`と宣言したコンストラクタを受理する。 | `ch8/test_illegal_virtual_constructor` |
| 12.5 | 1つのcase文の中の2つのdefault項目を受理する。 | `ch12/test_illegal_case_two_default_items` |
| 13.4.3 | generateブロックの中で宣言した関数を、定数式の中で呼び出しても受理する。 | `ch13/test_illegal_constant_function_in_generate_block` |
| 22.2、22.7 | 精度を次の行に書いた`` `timescale ``指示子を受理する。 | `ch22/test_illegal_directive_split_across_lines` |
| 22.14 | `` `begin_keywords ``の版の指定が認識できないものでも、警告だけで受理する。 | `ch22/test_illegal_begin_keywords_unknown_version` |
| 23.3.2.4 | 1つのポートリストに.*を2回記述しても受理する。 | `ch23/test_illegal_wildcard_port_connection_twice` |
| 23.10.2.2 | 1つのパラメータ値の指定で、同じパラメータへの名前付き代入を2回記述しても受理する。 | `ch23/test_illegal_named_parameter_assigned_twice` |
| 26.4 | programのヘッダでも、同じものを受理する。 | `ch26/test_illegal_program_header_import_without_port_list` |
| 26.6 | exportするパッケージがimportしていないパッケージからの、名前を指定したexportを受理する。 | `ch26/test_illegal_export_named_from_package_not_imported` |
| 30.4.4.3 | 終点を部分選択とビット選択で参照する、エッジセンシティブなパスを受理する。 | `ch30/test_illegal_specify_edge_path_part_and_bit_select` |
| 30.4.4.4 | エッジセンシティブなifnoneパスを受理する。 | `ch30/test_illegal_ifnone_edge_sensitive_path` |

<a id="verilator-5052-results-second-run"></a>

### Verilator 5.052：結果（2回目）

| 条項 | 動作 | テスト |
| --- | --- | --- |
| 3.3, 30.4.1, 30.5.1 | specifyブロックのモジュールパス遅延を無視するため、バッファの出力が、立上り遅延3と立下り遅延5の後ではなく、すぐに入力へ追従する。 | `ch3/test_module_contains_specify_block` |
| 3.14, 3.14.1 | 遅延を、モジュールの時間精度へ丸めない。1ns／1nsでの#1.26は1.26 ns待つ（期待値は1 ns）。10ns／1nsでは12.6 nsになる（期待値は13 ns）。1us／10nsでの#0.0237と#0.0251は、それぞれ23.7 nsと25.1 nsになる（期待値は20 nsと30 ns）。 | `ch3/test_delay_scaled_by_unit_rounded_by_precision` |
| 3.14.3, 37.10（詳細7）, 38.6 | vpi_get(vpiTimeUnit, NULL)が、シミュレーションの時間単位（-13、-14、-15）ではなく、最上位のmoduleの精度である-9を返す。NULLに対するvpiTimePrecisionは正しい。 | `ch3/test_global_precision_from_timeprecision`, `ch3/test_global_precision_from_timescale`, `ch3/test_global_precision_from_timeunit_slash` |
| H.9.3 | svGetScopeFromNameが、DPIのimportとexportを宣言しているgenerateブロックのスコープの名前（gb[0]。if-generateのgbも同じ）に対してNULLを返す。 | `ch35/test_dpi_context_scope_of_declaration` |
| H.9.3 | svPutUserDataは、NULLのユーザーデータポインタおよびNULLスコープについて、-1ではなく0を返す。 | `ch35/test_dpi_put_user_data_error_result` |
| H.12.3, H.12.4, H.12.5 | 4次元のオープン配列に4つの添字を渡したsvGetArrElemPtrとsvPutBitArrElemVecValが、どの要素にも届かない（NULLを返し、警告を出し、書き込まない）。添字が1〜3個のときは働く。 | `ch35/test_dpi_open_array_variadic_indexing` |
| 12.4.2 | 2つの条件が真のとき、関数の中のunique ifがどの分岐も実行しない（f_if(1,1)が0になる）。 | `ch12/test_unique_violation_in_function_comb_callers` |
| 12.5.4, 12.5, 12.5.3 | case insideの項目の式を、複数回、一致した項目より後まで評価する（トレースがEabではなくEabcabになる。unique caseでは、項目を2〜3回評価する）。 | `ch12/test_case_inside_evaluation_order_by_qualifier` |
| 16.5, 16.12 | a_disのdisable条件から、tickと同じ時刻にノンブロッキング代入で設定したdが見えない。更新はNBA領域、すなわちObserved領域より前に行われるので、時刻10の試行は無効になるはずだが、失敗する。サンプル値、クロックのゲート、即時アサーションと並行アサーションの違いは、規格と一致する。 | `ch16/test_assertion_observed_region_values` |
| 16.9.2, 16.7 | cover sequenceの`start ##1 a[*] ##1 b`と`a[*0:$]`で、0回の繰返しのマッチ（時刻25）を見落とす。`start ##[*] b`と`##[0:$] b`では、マッチをまったく報告しない（期待値は15 25 45）。`[+]`、`[*2]`、`##[+]`は規格と一致する。 | `ch16/test_sequence_repetition_and_delay_shorthands` |
| 16.9.3, 16.14.6, 16.14.1 | clk2のdefault clockingがあると、always @(posedge clk)の中の$past(v)が、手続きから推定したクロックではなく、default clockingを使う（1、3、5ではなく2、4、6を出力する）。また、アクションブロックの出力が、同じ時刻のalways手続きの表示より前に出る。 | `ch16/test_sampled_function_clock_inference` |
| 16.12 | tickとtickの間でだけ真になるdisable iffの条件（時刻225から245までの試行の途中、238と239でrstが1になる）が、試行を無効にせず、試行は245で失敗する。Verilatorは、この条件をtickでしか調べない。 | `ch16/test_disable_iff_attempt_interval` |
| 24.2, 4.4 | programの文を、moduleの文と同じように実行する（programから、NBAの更新より前のb = 0が見える）。 | `ch24/test_program_reactive_region_after_nba` |
| 25.3.2, 6.6.3 | 2つのmoduleがインタフェースのポートを通した連続代入で駆動する、インタフェースのworのnetが、1つのドライバの値だけになる。時刻31でd1 = 0、d0 = 1のとき、w = 0になる（期待値は1）。 | `ch25/test_interface_port_default_ref_and_inout_access` |
| 33.2, 33.4.1.3 | top.m2.u_leafに対するinstance規則を、同じ親モジュールのすべてのインスタンスに適用する（m1.u_leafにも適用される）。 | `ch33/test_config_binding_descends_through_children` |
| 35.5.3, H.9.2 | 階層名で呼び出したcontextのimport（最上位のmoduleからのu2.c_where()。interfaceやgenerateブロックの中のimportも同じ）が、宣言したスコープではなく、呼び出した側のスコープで動く。そのため、svSetScopeを使わないと、宣言したスコープのexportが見つからない。 | `ch35/test_dpi_context_scope_of_declaration` |
| 38.36.2 | vpi_register_cbが、時刻の型がvpiSuppressTimeのcbAfterDelayのコールバックと、時刻のポインタがNULLのコールバックに対して、ハンドルを返す（'failed registrations: 0 of 2'）。どちらもエラーであり、コールバックは作られないはずである。 | `ch38/test_vpi_pli_error_callback_counts_failed_calls` |

<a id="verilator-5052-illegal-designs-that-it-accepts-second-run"></a>

### Verilator 5.052：受理してしまう規格違反の設計（2回目）

| 条項 | 動作 | テスト |
| --- | --- | --- |
| 3.11, 29.3 | ユーザ定義プリミティブの本体の中のゲートインスタンスを受理する。 | `ch3/test_illegal_udp_contains_gate_instance` |
| 3.12.1 | 参照するmoduleより後で宣言したコンパイル単位の変数を、単純名で参照しても受理する。 | `ch3/test_illegal_unit_scope_forward_reference` |
| 3.14 | `timeunit 10ps; timeprecision 100ps;`（精度が単位より粗い）を受理し、設計を実行する。 | `ch3/test_illegal_timeprecision_coarser_than_timeunit` |
| 5.13, 13.4.1 | `s.toupper[0]`を受理する。組込みメソッドを括弧なしで呼び出し、その結果を暗黙の変数として使うものである。 | `ch5/test_illegal_method_implicit_variable_without_parentheses` |
| 6.3.2 | 連続代入のないネット宣言に書いた、駆動強度の指定を受理する。 | `ch6/test_illegal_drive_strength_without_assignment` |
| 6.7 | packed次元なしのwire scalaredを受理する。 | `ch6/test_illegal_scalared_net_without_packed_dimension` |
| 6.7 | packed次元なしのwire vectoredを受理する。 | `ch6/test_illegal_vectored_net_without_packed_dimension` |
| 6.16 | 文字列の複製の乗数に、実数の変数を使っても受理する。乗数は整数型でなければならない。 | `ch6/test_illegal_string_replication_real_multiplier` |
| 6.18 | box_cが、未完成の前方宣言の型である間に、box_c::item_tを使って宣言した変数を受理する。 | `ch6/test_illegal_forward_type_scope_prefix_in_variable` |
| 6.19.2 | 個数が正でなければならないenumの名前範囲dead[0]を受理する。 | `ch6/test_illegal_enum_name_range_zero_count` |
| 6.20.3 | 型パラメータCを通して選んだC::item_tで宣言した、クラスのプロパティを受理する。 | `ch6/test_illegal_type_parameter_scope_prefix_in_variable` |
| 6.20.7 | $を値とするパラメータを、キュー選択q[P]とP + 1のオペランドとして受理する。 | `ch6/test_illegal_dollar_parameter_in_ordinary_expression`, `ch6/test_illegal_dollar_parameter_in_queue_select` |
| 6.24.1 | real変数のサイズキャスト4'(r)を受理する。サイズキャストの式は、整数型でなければならない。 | `ch6/test_illegal_size_cast_of_real` |
| 7.2, 6.8 | packedの付かないstructの後に書いたpacked次元を受理する。 | `ch7/test_illegal_unpacked_struct_packed_dimension` |
| 7.2, 6.8 | packedもsoftも付かないunionの後に書いたpacked次元を受理する。 | `ch7/test_illegal_union_packed_dimension_without_qualifier` |
| 7.2 | packed構造体とunpacked共用体のメンバにrand修飾子を付けることを受理する。 | `ch7/test_illegal_rand_member_in_packed_struct`, `ch7/test_illegal_rand_member_in_union` |
| 7.2.2 | 共用体のメンバを持つunpacked構造体の、メンバの既定値を受理する。 | `ch7/test_illegal_union_holding_struct_member_default` |
| 7.3 | タグなしの共用体の、string型のメンバを受理する。 | `ch7/test_illegal_string_in_untagged_union` |
| 7.4.6 | +のオペランドに書いたunpacked配列を受理する。 | `ch7/test_illegal_unpacked_array_in_integer_expression` |
| 7.8, 7.8.2, 7.8.4 | stringを添字とする配列へのintの添字、intを添字とする配列へのrealとshortrealの添字、およびenumまたはpacked構造体をその場で宣言する添字型を受理する。 | `ch7/test_illegal_string_index_with_int` |
| 7.10 | キューの上限-1を受理する。 | `ch7/test_illegal_queue_bound_negative` |
| 7.12.2 | unpacked構造体の配列に対する、with句のないsort()と、with式のitemがunpacked構造体型であるsort()を受理する。 | `ch7/test_illegal_sort_with_struct_expression`, `ch7/test_illegal_sort_without_with` |
| 8.3 | virtual virtual、pure virtualメソッドの:final、interface classのメソッドの:initial、クラスの外の関数の:finalを受理する。 | `ch8/test_illegal_class_method_virtual_twice`, `ch8/test_illegal_override_specifier_in_interface_class`, `ch8/test_illegal_override_specifier_outside_class`, `ch8/test_illegal_pure_virtual_method_final`, `ch9/test_illegal_override_specifier_in_interface_class` |
| 8.4 | クラスのハンドルとintを==で比べること、ハンドル同士を\<で比べること、chandleのインクリメントを受理する。 | `ch8/test_illegal_chandle_increment`, `ch8/test_illegal_class_handle_equality_with_int`, `ch8/test_illegal_class_handle_relational_operator` |
| 8.23 | 型パラメータTを通して選んだ型T::nib_tで宣言した、クラスのプロパティを受理する。 | `ch8/test_illegal_type_parameter_scope_prefix_in_variable_declaration` |
| 8.24 | ブロック外の定義のヘッダで追加した、引数の既定値を受理する。 | `ch8/test_illegal_extern_default_not_in_prototype` |
| 8.24 | クラスの中で宣言した型を、クラスのスコープ修飾子を付けずに、ブロック外の定義の戻り値の型に使っても受理する。 | `ch8/test_illegal_extern_return_type_without_class_scope` |
| 8.26 | interface classの中で宣言したクラスを受理する。 | `ch8/test_illegal_interface_class_nested_class` |
| 8.26.2 | `interface class bad_if implements a_if;`を受理する。 | `ch8/test_illegal_interface_class_implements_interface` |
| 8.26.2 | interfaceではないクラスをextendsするinterface classを受理する。 | `ch8/test_illegal_interface_class_extends_class` |
| 8.26.6.1 | 戻り値の型が異なる2つの同名interfaceメソッドを、1つのメソッドで実装することを受理する。 | `ch8/test_illegal_interface_method_conflict_return_types` |
| 8.26.6.1, 8.20 | 継承した同じ名前のvirtualメソッドの有効なオーバーライドではない、インタフェースメソッドの実装を受理する。 | `ch8/test_illegal_interface_method_conflict_with_inherited` |
| 8.26.7 | interface classをimplementsし、そのメソッドの1つを実装も再宣言もしないvirtualクラスを受理する。 | `ch8/test_illegal_virtual_class_leaves_interface_method_undeclared` |
| 8.26.8 | interface classのメソッドの引数の既定値に、定数でないもの（コンパイル単位の変数）を使っても受理する。 | `ch8/test_illegal_interface_method_default_not_constant` |
| 9.7 | 組込みクラスprocessをextendsするクラスを受理する。 | `ch9/test_illegal_class_extends_process` |
| 9.7 | 組込みクラスprocessの変数に対するnewを受理する。 | `ch9/test_illegal_new_process_object` |
| 10.2 | 変数添字によるnetのビット選択への連続代入を受理する。 | `ch10/test_illegal_continuous_assign_nonconstant_bit_select` |
| 10.3.2 | 連続代入より後に宣言される変数への連続代入を受理する。 | `ch10/test_illegal_continuous_assign_variable_declared_after` |
| 10.3.2, 6.5 | 同じ変数に対する2つの連続代入を受理する。 | `ch10/test_illegal_variable_two_continuous_assignments` |
| 10.6.2 | 変数のビット選択に対するforceを受理する。 | `ch10/test_illegal_force_variable_bit_select` |
| 10.10.3, 10.8 | 代入パターンのdefault項目として、unpacked配列の連結{a1, b}を受理する。 | `ch10/test_illegal_unpacked_concat_in_default_pattern_item` |
| 10.11 | wandのnetとworのnetのaliasを受理する。 | `ch10/test_illegal_alias_wand_to_wor` |
| 11.3.6 | イベント式の中と、手続き的連続代入の右辺の中の代入演算子を受理する。 | `ch11/test_illegal_assignment_operator_in_event_expression`, `ch11/test_illegal_assignment_operator_in_procedural_assign` |
| 11.4.12 | 連結の中の、サイズを指定していない定数に対して、警告WIDTHCONCATを出すだけである。 | `ch11/test_illegal_unsized_constant_in_concatenation` |
| 11.4.12.1 | 代入の左辺と、出力ポートの接続に書いた複製を受理する。 | `ch11/test_illegal_replication_on_assignment_lhs`, `ch11/test_illegal_replication_to_output_port` |
| 11.4.13 | inside範囲の境界としてクラスハンドルを受理する。 | `ch11/test_illegal_inside_range_of_class_handles` |
| 11.4.14 | 24ビットのストリームから16ビットのshortintへの代入と、ストリームからrealの変数への代入を受理する。 | `ch11/test_illegal_stream_into_narrower_fixed_target`, `ch11/test_illegal_stream_into_real_target` |
| 11.4.14.3 | アンパックする元の値としてrealの値を受理し、24ビットのアンパック先に対する16ビットの元の値も受理する。 | `ch11/test_illegal_unpack_from_real_source`, `ch11/test_illegal_unpack_source_too_short` |
| 12.4.2 | 修飾子の付いたif-else-ifの連鎖で、elseの後に書いたunique、unique0、priorityを受理する。 | `ch12/test_illegal_priority_if_second_else_unique_if`, `ch12/test_illegal_unique0_if_else_priority_if`, `ch12/test_illegal_unique_if_else_unique0_if` |
| 12.7.1 | 既存の変数に代入してから局所変数を宣言する、forループの初期化を受理する。 | `ch12/test_illegal_for_init_declares_after_existing` |
| 12.7（脚注18）, 6.23 | varを付けずに、型参照で宣言したforループの変数を受理する。 | `ch12/test_illegal_for_type_reference_without_var` |
| 12.7（脚注18）, 6.23 | net型のキーワードもvarも付けず、型参照で書いた、moduleレベルの宣言を受理する。 | `ch12/test_illegal_net_type_reference_without_net_type` |
| 13.3.2 | automatic taskの変数を式で読み取るforceを受理する。 | `ch13/test_illegal_automatic_task_variable_in_force_expression` |
| 13.3.2 | ノンブロッキング代入の代入内イベント制御で、automatic taskの変数を受理する。 | `ch13/test_illegal_automatic_task_variable_in_nonblocking_event` |
| 14.5 | クロッキング出力またはinout信号として、左辺値でない式（a + b、a & b）を受理する。 | `ch14/test_illegal_clocking_inout_expression_not_lvalue`, `ch14/test_illegal_clocking_output_expression_not_lvalue` |
| 14.5, 11.3.6 | クロッキング入力の式の中の代入演算子を受理する（警告ASSIGNEQEXPRを出す）。 | `ch14/test_illegal_clocking_input_expression_with_assignment` |
| 14.16.2 | 出力のclockvarに対応する変数への、手続き的連続代入assignを受理する。 | `ch14/test_illegal_clocking_output_variable_procedural_assign` |
| 14.16.2 | 出力のclockvarに対応する変数への、forceを受理する。 | `ch14/test_illegal_clocking_output_variable_force` |
| 16.8 | 本体で最初のシーケンスをインスタンス化しているシーケンスを実引数に渡すことでできる、循環を受理する。 | `ch16/test_illegal_sequence_cycle_through_instance_actual` |
| 16.9.2 | マッチ項目を付けたブール式に対するgoto繰返しを受理する。 | `ch16/test_illegal_repetition_goto_on_match_item` |
| 16.9.4 | グローバルクロッキングのない設計で$rising_gclkを受理する。 | `ch16/test_illegal_global_clock_future_function_without_global_clocking` |
| 16.12 | プロパティの局所変数を参照するdisable条件を受理する（int v = 0; disable iff (v != 0)）。 | `ch16/test_illegal_property_disable_iff_local_variable` |
| 16.12.2, 16.12.22 | 空のマッチを許すb[*0:2]を、後件のシーケンスプロパティとして受理する。 | `ch16/test_illegal_plain_sequence_property_empty_match` |
| 22.4 | `` `include ``の行で、ファイル名の後に書いた宣言を受理する。 | `ch22/test_illegal_include_line_trailing_code` |
| 22.7 | moduleの中の`` `timescale ``を受理する。 | `ch22/test_illegal_timescale_inside_module` |
| 22.8 | moduleの中の`` `default_nettype ``を受理する。 | `ch22/test_illegal_default_nettype_inside_module` |
| 23.2.2.2 | net型の出力ポートに付けた初期化子を受理する。 | `ch23/test_illegal_ansi_output_net_port_initialized` |
| 23.2.2.2 | 非ANSIとANSIのポート宣言が混ざったポートリストを受理する。 | `ch23/test_illegal_mixed_ansi_and_nonansi_ports` |
| 23.2.2.4 | 非ANSIの入力ポートの宣言に付けた既定値を受理する。 | `ch23/test_illegal_nonansi_input_port_default` |
| 23.2.4 | 最初のものと一致しない、2回目のtimeprecisionを受理する。 | `ch23/test_illegal_interface_timeprecision_repeat_mismatch` |
| 23.2.4 | 最初のものと一致しない、2回目のtimeunitを受理する。 | `ch23/test_illegal_module_timeunit_repeat_mismatch` |
| 23.2.4 | パッケージの最初の項目でないtimeunitを受理する。 | `ch23/test_illegal_package_timeunit_item_without_previous` |
| 23.2.4 | programの最初の項目でないtimeunitを受理する。 | `ch23/test_illegal_program_timeunit_item_without_previous` |
| 23.3.2.3 | moduleの中で後から宣言する変数への.name接続を受理する。 | `ch23/test_illegal_implicit_name_port_declared_later` |
| 23.3.3.2 | 変数の出力ポートに接続した変数への、手続き的代入を受理する。 | `ch23/test_illegal_output_port_variable_procedural_write` |
| 23.3.3.2 | 変数の出力ポートに接続した連結の中の変数への、連続代入を受理する。 | `ch23/test_illegal_output_port_concat_continuous_write` |
| 23.9 | 出力のnetと同じ名前のbufインスタンスを受理する。 | `ch23/test_illegal_scope_gate_named_as_output_net` |
| 23.10.2.2 | 名前指定と位置指定のパラメータ代入を混在させた#(.A(5), 6)を受理する。 | `ch23/test_illegal_parameter_assignment_named_then_ordered` |
| 23.10.2.2 | 括弧を付けない、名前によるパラメータの指定.Dを受理する。 | `ch23/test_illegal_named_parameter_without_parentheses` |
| 23.11 | インタフェースへのmoduleのbindを受理する（許されるのは、インタフェースとcheckerのインスタンスだけである）。 | `ch23/test_illegal_bind_module_into_interface` |
| 23.11 | bindのスコープとbind先とで、型の名前が異なる型を指す、型パラメータの上書きを受理する。 | `ch23/test_illegal_bind_type_override_not_matching` |
| 25.3 | 階層名を使ったインタフェースポートの実引数で、インスタンス配列の要素やgenerateブロックを通るものを受理する。 | `ch25/test_illegal_interface_port_actual_through_instance_array` |
| 25.7 | taskを名前だけでimportしているmodportを通した、引数の既定値に頼る呼出しを受理する（完全なプロトタイプが必要である）。 | `ch25/test_illegal_modport_import_default_argument_without_prototype` |
| 25.7 | taskを名前だけでimportしているmodportを通した、名前で引数を渡す呼出しを受理する（完全なプロトタイプが必要である）。 | `ch25/test_illegal_modport_import_named_binding_without_prototype` |
| 25.7, 6.22.1 | 宣言より引数が1つ少ないmodportのimportプロトタイプと、引数の型bit signed [0:31]がintと合致しないプロトタイプを受理する。 | `ch25/test_illegal_modport_prototype_argument_count` |
| 25.9 | 自分の本体の外への階層参照を持つインタフェースや、インタフェースポートを持つインタフェースに対する、virtual interfaceを受理する。 | `ch25/test_illegal_virtual_interface_with_outside_reference` |
| 25.9 | virtual interfaceを通して構成要素を読む連続代入と、virtual interfaceを通した、インタフェースのnetへの手続き的代入を受理する。 | `ch25/test_illegal_virtual_interface_component_in_continuous_assign` |
| 26.2 | パッケージの中の、代入を伴うネット宣言を受理する。 | `ch26/test_illegal_package_net_declaration_assignment` |
| 26.5, 26.6 | 表26-1のimportの衝突（別のパッケージからimport済みの名前や、局所で宣言済みの名前の明示import、ワイルドカードで参照した後の局所の宣言や明示import）と、名前を指定したexportが名前をimportした後の、局所の宣言を受理する。 | `ch26/test_illegal_export_named_imports_candidate`, `ch26/test_illegal_search_order_explicit_import_from_second_package` |
| 27.3 | インタフェースのgenerateブロックの中のbufゲートインスタンスを受理する。 | `ch27/test_illegal_generate_interface_block_gate` |
| 30.4.3, 30.4.4.4 | ベクタや部分選択を終点とする、並列のエッジセンシティブなパスと、エッジセンシティブなifnoneのパスを受理する。 | `ch30/test_illegal_edge_parallel_path_vector_destination`, `ch30/test_illegal_ifnone_edge_sensitive_path` |
| 30.4.4.3 | 同じエッジと条件を持つエッジセンシティブなパスの重複と、終点を部分選択とビット選択で参照するパスを受理する。 | `ch30/test_illegal_specify_edge_path_part_and_bit_select`, `ch30/test_illegal_specify_edge_path_same_edge_and_condition` |
| 31.2 | specifyブロックの中の$displayの呼出しを受理する。 | `ch31/test_illegal_system_task_in_specify_block` |

<a id="both-releases-results-second-run"></a>

### 両方のリリース：結果（2回目）

| 条項 | 動作 | テスト |
| --- | --- | --- |
| 38.36.3, 20.10 | vlog_startup_routinesから登録したcbErrorのコールバックが、$errorの出す実行時エラーに対して一度も呼び出されない（'cbError calls: 0'）。どちらも、登録は受け付ける。 | `ch38/test_vpi_error_callback_runtime_errors` |

<a id="both-releases-illegal-designs-that-it-accepts-second-run"></a>

### 両方のリリース：受理してしまう規格違反の設計（2回目）

| 条項 | 動作 | テスト |
| --- | --- | --- |
| 3.12.1 | 両方とも、参照より後で宣言したコンパイル単位の変数に対する`$unit::name`を受理する。`$unit::`を付けても、前方の参照はできるようにならない。 | `ch3/test_illegal_unit_prefix_forward_reference` |
| 3.14.2.3 | あるmoduleがtimeunitまたはtimeprecisionを宣言し、別のmoduleの時間単位がどこからも決まらないときに、警告しか出さない。3.14.2.3では、これはエラーである。 | `ch3/test_illegal_time_unit_specified_only_in_some_elements` |
| 5.9.1 | "\1z"を受理する（\1を読み、その後にzを読む）。zは、8進エスケープの数字にも、桁数の少ない8進エスケープの直後の文字にもなれない。 | `ch5/test_illegal_string_octal_escape_z_digit` |
| 6.16 | キャストなしでint変数をstring変数へ代入しても受理する。 | `ch6/test_illegal_string_assigned_int_without_cast` |
| 6.16 |文字列複製{2{s, k}}内のintオペランドを受理する。2026-11-08からスイートはどちらの読み方も認め、これに依存するテストはありません。[読み方が分かれる文字列の複製の演算子](#string-replication-int-operand)を参照してください。| なし |
| 6.18 | 最終的な定義が構造体である前方宣言のenum typedef、generateブロックの中でしか定義されない前方宣言のtypedef、最後まで定義されない前方宣言のtypedefを受理する。 | `ch6/test_illegal_forward_enum_defined_as_struct`, `ch6/test_illegal_forward_typedef_defined_in_generate_block`, `ch6/test_illegal_forward_typedef_never_defined` |
| 7.10 | 両方とも、正ではないキューの上限0を受理する。 | `ch7/test_illegal_queue_bound_zero` |
| 8.3 | 1つのプロパティ宣言内のprotected local、rand randc、static staticを受理する。 | `ch8/test_illegal_class_property_protected_and_local`, `ch8/test_illegal_class_property_rand_and_randc`, `ch8/test_illegal_class_property_static_twice` |
| 10.6.2 | 両方とも、連続代入と手続き代入がビット単位で混在して駆動する変数へのforceを受理する。 | `ch10/test_illegal_force_mixed_driven_variable` |
| 13.3.2 | automaticなtaskの変数に対する$dumpvarsを受理する。 | `ch13/test_illegal_automatic_task_variable_dumped` |
| 13.4.3 | ローカル宣言の範囲指定内で定数関数を呼び出す定数関数を受理する。 | `ch13/test_illegal_constant_function_call_in_constant_context` |
| 13.4.3 | 呼出しより後で宣言したパラメータを使って評価する定数関数呼出しを受理する。 | `ch13/test_illegal_constant_function_parameter_after_call` |
| 13.4.3 | localparamの初期値内で、空のfork-join_noneを含む関数の呼出しを受理する。 | `ch13/test_illegal_constant_function_contains_fork` |
| 13.5 | output引数の実引数に、a + bを渡しても受理する（Icarusは"I give up on task port"を出力するが、最後まで動く）。 | `ch13/test_illegal_output_argument_not_lvalue` |
| 22.12 | `` `line ``と同じ行の行コメントを受理する。 | `ch22/test_illegal_line_directive_trailing_comment` |
| 22.14 | 対応する`` `end_keywords ``のない`` `begin_keywords ``を受理する。 | `ch22/test_illegal_begin_keywords_without_end` |
| 22.14 | 対応する`` `begin_keywords ``のない`` `end_keywords ``を受理する（Icarus Verilogでは警告のみ）。 | `ch22/test_illegal_end_keywords_without_begin` |
| 22.14 | moduleの項目の間の`` `begin_keywords ``を受理する。 | `ch22/test_illegal_begin_keywords_inside_module` |
| 23.3.2.3, 23.3.3.7 | worのnetとwandのポートの間の.name接続を受理する。表23-1で警告になる組合せであり、.nameではエラーである。 | `ch23/test_illegal_implicit_name_port_dissimilar_net_types` |
| 25.3, 26.4 | パッケージのimportの後に、パラメータポートリストもポートリストもないANSIヘッダを受理する。 | `ch25/test_illegal_interface_header_import_without_port_list`, `ch26/test_illegal_module_header_import_without_port_list` |
| 26.2 | 階層名によるモジュール変数の読取り、またはコンパイル単位スコープの項目の読取りを行うpackage関数を受理する。 | `ch26/test_illegal_package_hierarchical_reference_to_module`, `ch26/test_illegal_package_refers_to_unit_scope_item` |
| 30.4.4.4 | 同じモジュールパスに対する、ifnoneのパスと条件のない単純なパスを受理する。 | `ch30/test_illegal_specify_ifnone_with_unconditional_path` |
| 30.7.4.1 | パスの宣言にすでに現れた出力に対する、パルスの扱いの宣言（pulsestyle）を受理する。 | `ch30/test_illegal_pulsestyle_ondetect_after_path`, `ch30/test_illegal_pulsestyle_onevent_after_path` |
| 31.7 | specifyブロックの中で、2つの条件信号を組み合わせたタイミングチェックの条件を受理する。 | `ch31/test_illegal_timing_condition_two_signals` |

<a id="a-test-whose-expected-output-followed-both-releases-rather-than-the-standard"></a>

## 規格ではなく両方のリリースに合わせていた期待出力

nvcとLyraとの比較（2026-10-24）で、期待出力を両方のリリースで記録していたものの、引用した条項にも、オラクルではないシミュレータにも合わないテストが1本見つかりました。期待出力は、いまは規格に従っています。`:oracle:`は`spec`だけです。読込みが警告を出し、メモリを変えないという規格のケースは、テストに残しています。

| 条項 | テストが期待する内容と規格の規定 | 出力 | テスト |
| --- | --- | --- | --- |
| 21.4, 21.4.3 | `logic [7:0] m[0:1][0:2]`に対する`$readmemh(file, m, 2, 5)`が、警告を出し、すべてのワードを`ee`のままにすることを期待する。21.4は、start_addrとfinish_addrを、unpacked配列の最上位の次元のアドレスとしている。21.4.3は、アドレスの項目が、最上位の次元のワードだけを指すとしている。そのため、2と5は`[0:1]`の範囲の外にある。 | Icarus Verilog 13.0と14.0、およびVerilator 5.052：`m[0][2]=11 ... m[1][2]=44`。これは以前の期待出力である。kirimasim : 範囲のアドレス 2 がメモリ外にあることを警告し、すべてのワードを `ee` に残す。Lyra 7e2c604b9ab2: `m[0][2]=ee`。nvcはテストを解析しません。 | `ch21/test_readmemh_address_range` |

`:oracle: spec`を持ち、Lyraの結果が一致しなかった194本を、後から見直しました（2026-10-25）。期待出力の誤りは、ほかに見つかりませんでした。ただし、Icarus VerilogとVerilatorの形式を前提にした診断の正規表現が2本にあり、修正済みです。[レビュー](lyra-disagreement-review-20261025.md)を参照してください。

<a id="icarus-stimulus-extraction-observation-2026-10-26"></a>

## Icarusで刺激だけを取り出したときの観測（2026-10-26）

SVA参照モデルのM0の実験で、Icarus Verilog 13.0安定版は、並行アサーションの指令とそのアクションをすべて取り除いても、`ch16/test_sequence_first_match`のコンパイル中に異常終了しました。残っていた`function automatic string times(int q[$])`のキューの引数が、`draw_eval_function_argument`（`draw_ufunc.c`）の内部アサーションに達したためです。そのため、報告用のコードをそのまま使い、刺激だけをIcarusで実行する方法は使えません。これは、並行アサーションを評価した結果ではありません。テストも期待出力も変えていません。実験の内容と範囲は、[`tools/sva_reference/README.md`](../tools/sva_reference/README.ja.md)に書いています。

M3の期待値と説明の修正2件をユーザーが承認した後、`ch16/test_property_implication_operator_forms`と`ch16/test_zero_repetition_no_sample`を、Icarus Verilog 13.0安定版とVerilator 5.052（シード1と73）で再び実行しました。Icarusは、アサーションの構文を拒否しました。Verilatorは、それぞれ、followed-byの前件に置いたシーケンスと`[*0]`を拒否しました。6件の結果はすべて`known`で、出力を確認したものではありません。それぞれの実行は`coverage/results/sva-m3-corrections-20261026-*.json`として保存しています。条項に基づく修正とその根拠は、[`tools/sva_reference/M3_REVIEW.md`](../tools/sva_reference/M3_REVIEW.ja.md)に書いています。

<a id="cases-added-by-the-2026-10-25-imported-tests"></a>

## 2026-10-25に取り込んだテストで追加したケース

<a id="icarus-verilog-130-results-imported-tests"></a>

### Icarus Verilog 13.0：結果（取り込んだテスト）

| 条項 | 動作 | テスト |
| --- | --- | --- |
| 23.3.3.7（表23-1）, 28.12.4 | wandまたはworとsupplyのnetをポートでつなぐと、強度が異なっていても、wand／worのwired論理を適用する。また、supply0とsupply1をつなぐと、両方のsupplyが残ってxになる。表23-1では、外側のnetの種類の1つのnetになる。テストで1つのnetにまとめる組のうち、6組が一致しない。 | `imported/ch23/test_net_port_merge_kinds` |

<a id="generate-default-disable-20261102"></a>

<a id="generate-and-default-disable-iff-2026-11-02"></a>

## generateとdefault disable iff（2026-11-02）

`generate_default_disable@1`の18選択ケースを固定版で実行しました。
[設計と確認範囲](interaction-verification.md#generate-default-disable-scopes)、
[Verilator seed 1](../coverage/interaction-results/cross66-gendisable-verilator5052-seed1.json)、
[seed 73](../coverage/interaction-results/cross66-gendisable-verilator5052-seed73.json)、
[Icarus 13.0](../coverage/interaction-results/cross66-gendisable-icarus13.json)に記録しています。

- Verilator 5.052：両seedで5件が一致し、13件が出力不一致です。クロック間だけの条件パルス6件と終了クロックのNBA6件では、module直下の対照のアクション回数から規格由来の期待値と異なります。局所defaultを使う開始前条件の1件では、一方の実体の局所条件を立てたとき、他方の実体の回数が異なります。実装内部の原因は未確認です。
- Icarus Verilog 13.0：全18件が並行アサーションなどの構文をビルド時に拒否し、出力の確認には至りません。

一致した5件だけに固定Verilatorのoracleを追加しました。残る13件は規格から決めた期待値を保持しています。
開始前条件の正常対照4件とSV故障注入6件の成功は、これらの13件を確認済みとする根拠ではありません。
固定版の差異としてこの資料に記録し、上流へのIssue投稿は行っていません。

<a id="distribution-precedence-20261103"></a>

<a id="distribution-and-operator-precedence-2026-11-03"></a>

## distと演算子の優先順位（2026-11-03）

`distribution_expression_binding@1`の31選択ケースを固定版で確認しました。
[設計と確認範囲](interaction-verification.md#distribution-expression-binding)、
[Verilator seed 1](../coverage/interaction-results/cross67-dist-verilator5052-seed1.json)、
[seed 73](../coverage/interaction-results/cross67-dist-verilator5052-seed73.json)、
[Icarus 13.0](../coverage/interaction-results/cross67-dist-icarus13.json)に記録しています。

- Verilator 5.052：両seedで正常系19件が一致し、成功と失敗を交互に行う12件は出力不一致です。全候補の合計重みがゼロでもrandomizeが1を返します。18.5.3は候補の合計重みゼロを禁止条件とするため、この場合の解はなく、期待出力は失敗と値保持です。内部実装の原因は未確認です。
- Icarus Verilog 13.0：全31件をビルド時に拒否し、出力の確認には至りません。

一致した19件だけに固定Verilatorのoracleを追加しました。元の失敗系の期待値と候補集合は変更していません。
独立した矛盾を追加した補助対照での失敗確認を、全重みゼロそのものの確認や初回失敗時の確認へ読み替えません。
単一値範囲と一意な解を使っており、多値範囲の確率比や分布の統計的な適合は未検証です。
固定版の差異としてこの資料に記録し、上流へのIssue投稿は行っていません。

<a id="aggregate-event-lifetime-2026-11-03"></a>

<a id="2026-11-03-aggregate-events-and-automatic-task-lifetime"></a>

## 2026-11-03：構造体内イベントと自動タスクの寿命

`aggregate_event_lifetime@1`の18件は、構造体の全体コピーと自動スコープの寿命を、別名解除・遅延した待機登録・複数呼出しで組み合わせます。
固定Verilator 5.052は両seedともイベント代入が未対応で全件ビルド拒否、固定Icarus 13.0も全件ビルド拒否でした。固定版oracleは追加していません。
kirimasim `50f1f77b8c94`は全件解析成功・イベント値操作未対応です。
独立モデルで全432行を検算していますが、シミュレータ上での正常対照・故障検出は未確認です。
[設計・生の証跡・限界](interaction-verification.md#aggregate-event-lifetime)を参照してください。商用シミュレータとの照合や外部Issueへの投稿は行っていません。

<a id="sv-dpi-array-queries-2026-11-03"></a>

<a id="2026-11-03-sv-and-dpi-c-array-queries"></a>

## 2026-11-03：SVとDPI-Cの配列問い合わせ

`sv_dpi_array_queries@1`の固定Verilator 5.052実行は両seedとも11 pass・8 knownです。
サイズ固定・正規化済みpackedの11件は一致します。オフセット付きpackedの2件では、Cの次元0が正規化範囲と異なります。
実引数`[4:7]`に対して期待値`[3:0]`と異なる端点・方向が出力されました。内部実装の原因は未確認です。
open packedの6件と固定Icarus 13.0の全19件はビルド拒否です。期待値を維持し、一致した11件だけにoracleを登録しました。
モデルのversion 2（2026-11-12）は16件を選びます。両seedとも6 pass・10 knownです。オフセット付きpackedの4件はCの次元0が異なり、open packedの6件はビルド拒否です。固定Icarus Verilog 13.0は全16件をビルド時に拒否します。一致した6件だけにoracleがあります。
kirimasim `50f1f77b8c94`の解析は全件成功しますが、ランナーがCコード付きテストを実行前に未対応へ分類します。
[設計・対照・生の証跡](interaction-verification.md#sv-dpi-array-queries)を参照してください。

<a id="sdf-conditional-paths-2026-11-03"></a>

<a id="2026-11-03-conditional-specify-paths-and-sdf-annotation"></a>

## 2026-11-03：条件付きspecifyパスとSDF注釈

`sdf_conditional_paths@1`の固定Icarus 13.0実行は3 pass・15 knownです。
通常パス・ABSOLUTEは一致し、COND／CONDELSE／INCREMENTを含む行は、値・変化回数・時刻の出力が一致しません。
固定Verilator 5.052は両seedとも全18件が出力不一致です。通常パスで一致したIcarusの3件だけにoracleを追加しました。
元の正常対照3件とSV/SDFの6故障は固定Icarusで実行していますが、条件付き注釈と加算の実行確認ではありません。
kirimasim `2ffb5dddca04`では全18件が解析成功、実行で最初に報告される未対応は条件付きパス12件・$sdf_annotate 6件です。
[設計・対照・生の証跡](interaction-verification.md#sdf-conditional-paths)を参照してください。

<a id="checker-assertion-sampling-2026-11-03"></a>

<a id="2026-11-03-checker-and-module-reference-sampling"></a>

## 2026-11-03：checkerとmodule参照のサンプリング

`checker_assertion_sampling@1`の固定Verilator 5.052実行は両seedとも25 pass・2 knownです。
残る2件は、1ビットベクタ・同時刻NBA・明示クロックです。最初の周期ではPreponedで0をサンプルし、NBA更新後の生値は1の期待ですが、
checkerとmodule参照の両方が生値0を記録し、時刻16の最終データは1でした。内部実装の原因は未確認です。
二つの実装が一致するだけでは合格とせず、独立した仕様モデルと比較し、期待値を維持します。一致した25件だけにoracleを追加しました。
固定Icarus 13.0は全27件をビルド時に拒否します。kirimasim `2ffb5dddca04`は解析成功・checkerインスタンス未対応です。
[設計・正常対照・全出力の再現記録](interaction-verification.md#checker-assertion-sampling)を参照してください。

<a id="deferred-disable-reports-2026-11-03"></a>

<a id="2026-11-03-deferred-reports-and-disable-scopes"></a>

## 2026-11-03：遅延報告とdisableのスコープ

固定Verilator 5.052は`deferred_disable_reports@1`で両seedとも13 pass・18 knownです。
ラベル/最外取消し12件と、それ以外のpayload変更6件が不一致で、一致した13件だけにoracleを登録します。
元のpayload保持none/内側/taskの正常対照6件とSV故障7件は終了コード0で実行し、既知差3件は別に再現しました。
この対照だけではラベル取消し・最外キュー消去・Reactive実行時点を確認できません。
固定Icarus 13.0は23件ビルド拒否・8件出力不一致で、後者ではcoverアクションの回数・入力評価などが異なりました。

kirimasim `786c94bbeafb`は26 pass・新規5 failで、5件はすべて待機報告があるアサーションラベル取消しです。
全出力の再実行では、対象以外の出力と対象の引数評価回数は一致し、取消すべき対象報告だけが残りました。
正常対照4件はPASS、追加の対象報告なしcover対照は取消し成功の証拠には数えません。内部原因は未確認です。
期待値は保持します。[設計と実行出力](interaction-verification.md#deferred-disable-reports)を参照してください。

## 2026-11-03：clocking入力と名前付きイベントの通知

第14×15章の選択24件は既知値と通知前から待機しているプロセスを使います。固定Verilator 5.052（seed 1/73）はブロッキング通知12件に一致します。`->>`の12件ではbridge回数と採取値は一致しますが、待機者が起床しません。元のSVと規格由来の期待値は保持し、固定oracleを登録しない既知の出力差として扱います。固定Icarus 13.0は24件ともビルド拒否です。最新kirimasim `f3ea0379a7e5`は`#1step`の12件がPASS、`#0`の12件は入力skew未対応です。部分的成功だけでモデル全体の検証完了とはしません。[範囲・対照・全出力の再実行](interaction-verification.md#clocking-named-event)を参照してください。

<a id="deferred-argument-capture-2026-11-03"></a>

## 2026-11-03：遅延報告の値渡しと静的参照

第13×16章の`deferred_argument_capture@1`は29件です。固定Verilator 5.052のseed 1/73は各29 known・0 passで、
共通期待値を変更せず、固定oracleを登録していません。function/task×observed/finalの原ケース4件の
[全出力再実行](../coverage/interaction-qualification/deferarg-fixed-replays.json)では、引数評価の副作用は発生していますが、
ready=0と更新前の生値を報告しています。producerとNBAの更新後に報告する規格由来の期待値との差です。
内部実装の原因は未確認です。この刺激ではReactiveとPostponedの相対順序は識別しません。
既知差の再実行を正常対照・故障検出として数えません。
固定Icarus 13.0は29件ともコンパイル拒否です。
kirimasim `7654825d`＋保持中の未コミット修正は追加29件すべてPASSで、本体の追加変更はありません。
[設計・独立検算・実行記録](interaction-verification.md#deferred-argument-capture)を参照してください。

<a id="generated-enum-navigation-2026-11-03"></a>

## 2026-11-03：生成スコープの列挙型とメソッド

第6×27章の`generated_enum_navigation@1`は36件です。固定Verilator 5.052のseed 1/73は各18 pass・18 knownです。
基底幅1/32/33で一致した18件だけに固定oracleを登録し、登録後の最終入力も再実行しました。
基底幅64/65/129の18件は、生成要素の実際の型幅が64を超える列挙値のビルド診断を保存しています。
幅・符号・規格由来の共通期待値を保持します。
固定Icarus 13.0は36件ともビルド時の既知差で、原ケース2件の再実行ではコンパイラがBus error（終了コード138）でした。
内部原因は未確認です。Verilatorの原ケース2件と合わせて[全診断を保存](../coverage/interaction-qualification/genenum-fixed-replays.json)し、
既知差の再現を正常対照や故障検出へ加算していません。ローカルパスの伏字と元バイト列のハッシュを明示しています。
kirimasim `7554bb47`は36件とも解析成功・PASSで、本体の変更はありません。
[設計・独立検算・実行記録](interaction-verification.md#generated-enum-navigation)を参照してください。

<a id="package-nba-capture-2026-11-03"></a>

## 2026-11-03：package変数へのNBAと参照方法

`package_nba_capture@1`の固定Verilator 5.052（seed 1/73）は各12 pass・24 knownです。
既知値の12件だけに固定oracleを登録し、X/Zの入力ログを必要とする24件へは登録しません。
原ケース2件では最初の既知値の入力ログにも差がありました。X/Zのsource代入だけを既知の0へ置き換えた
[診断対照2件](../coverage/interaction-qualification/pkgnba-known-input-controls.json)は、kirimasimと固定Verilatorで一致しました。
元の入力・期待値を保持し、2値実行とこの対照だけから元の差の内部原因や4値動作の正しさを断定しません。
診断対照は固定スイートやモデル件数、正常対照4件へ加算しません。
固定Icarus 13.0は36件ともビルド時の既知差で、代表2件の構文診断を保存しています。
[全出力・診断](../coverage/interaction-qualification/pkgnba-fixed-replays.json)ではローカルパスを伏せ、元バイト列のハッシュを保持します。
kirimasim `7554bb47`は追加36件すべて解析成功・PASSで、本体の変更はありません。
[設計・独立検算・制限](interaction-verification.md#package-nba-capture)を参照してください。

## package変数の変更通知（2026-11-03）

[package変更のクロス](interaction-verification.md#package-change-observers)は共有変数のイベント待機・waitの通知先と関数経由のalways_comb感度を36件で確認します。固定Verilator 5.052のseed 1/73はX/Zを使わない12件に一致し、残る24件はknownのままで4状態oracleへ登録しません。固定Icarus 13.0は全36件をコンパイル段階で拒否します。[元のSVの再実行](../coverage/interaction-qualification/pkgwatch-fixed-replays.json)にVerilatorの全出力2件とIcarusの診断2件を保存しました。元のVerilator 2件は先行する既知値の入力表示から差があり、[X/Z入力だけをゼロへ置き換えた別の診断用対照](../coverage/interaction-qualification/pkgwatch-known-input-controls.json)は独立した期待値でkirimasimと固定Verilatorの両方に一致しました。内部原因、言語機能全体の制限、以後の開発版の結果を断定するものではありません。元の期待値とknown分類は維持しています。

## ストリーミングと混在型の連結代入のランダム対照（2026-11-03）

[新しいランダムプロファイルの対照](random-cross-verification.md#nine-profile-validation)は、同じ保存刺激と規格由来の期待値5件を使います。固定Icarus 13.0はストリーミング3入力をコンパイル段階で拒否し、bit/logicが混在する連結左辺へのNBAの1件でbit項にZを残します。同じ既知値の連結対照はPASSです。固定Verilator 5.052はpackと既知値の連結対照がPASS、部分ブロックのunpackは逆置換1001ではなくpackと同じ0110を返し、X/Z対照2件は2値で判定しません。固定ビルドの観測に限定し、内部原因や新しい開発版の結果は断定しません。元の入力・期待値は維持し、[検証記録](../coverage/interaction-qualification/random-cross-nine-profiles.json)に実際の対照manifestと版・実行ハッシュを保存しています。

<a id="generated-subroutine-copyout"></a>

## 生成スコープの符号付きtask出力のcopy-out（2026-11-05）

[生成サブルーチンのモデル](interaction-verification.md#generated-subroutine-binding)の36件は、固定Icarus 13.0と最新取得・ビルドのkirimasim `162222153c57`で全て一致します。
固定Verilator 5.052のseed 1/73は各11 pass・25 knownです。既知値の1件で、33ビットの符号付きtask出力を36ビットの変数へ渡すとき、
符号拡張されるべき上位3ビットが0になります。配列・隣接要素の値は一致し、差異は保持した結果だけです。
functionへの置換対照は期待値のバイト列が同じで、IcarusとVerilatorの両seedに一致します。
[全出力の記録](../coverage/interaction-qualification/gensub-known-replays.json)と[対照のSV・期待値](../coverage/interaction-qualification/gensub-function-control/)を保持しています。
観測上の差をtaskのcopy-out経路へ絞るもので、内部原因や新しいビルドの動作を確定するものではありません。
残るknownの24件はX/Z入力が必要で、2値出力では確認できません。元の期待値とknown分類は維持します。

<a id="class-selection-fixed-limits"></a>

## 固定版のクラス条件選択の観測（2026-11-05）

[クラス条件選択モデル](interaction-verification.md#class-conditional-return)は、nativeで36件がPASSし、合法1,296行の独立検算も一致しています。
固定Verilator 5.052のseed 1/73は各12 pass・24 knownです。既知値のケースは一致し、
X入力は2値の未知値処理で出力が異なり、Z入力はクラスメンバへのトライステート代入をビルド時に拒否します。
固定Icarus 13.0は、クラスハンドルの比較が未実装という診断で全36件を拒否します。
[代表例の全出力再実行](../coverage/interaction-qualification/classsel-known-replays.json)に元の期待値・出力・診断を保持します。
2値の結果でX/Zの動作を確認済みとはしません。この入力の外部4値比較は未確認で、
knownの分類は維持します。観測から内部原因や後続ビルドの動作を断定しません。

<a id="generated-repeat-one-transfer"></a>

## 生成スコープのrepeat回数1の制御移動（2026-11-05）

[生成ループモデル](interaction-verification.md#generated-process-loop-transfer)はnativeで36件がPASSし、6,912行の独立検算も一致します。
固定Icarus 13.0はX/Zの19入力を含む31件に一致し、合法なrepeat回数1の5件ではbreak/continueをビルド時に拒否します。
[全診断と別の回数3対照](../coverage/interaction-qualification/genloop-known-replays.json)を保持し、対照は両方とも独立に解釈した期待値に一致します。
内部原因や後続版の動作を断定せず、元のテストと期待値は保持します。
固定Verilatorのseed 1/73は各12 pass・24 knownで、残るX/Zの5入力は2値観測だけでは確認済みにしません。

<a id="interface-query-two-state-match"></a>

## interface配列問い合わせのbit/X入力と2値の偶然の一致（2026-11-05）

[interface配列問い合わせモデル](interaction-verification.md#interface-array-query-walk)は、nativeと固定Icarus 13.0で全36件に一致します。
固定Verilator 5.052のseed 1は12 pass・24 known、73は13 pass・23 knownです。[実行を区別した記録](../coverage/interaction-qualification/ifquery-fixed-replays.json)を保存しています。
両seedで一致する既知値12件にだけVerilatorのoracleを登録します。追加一致した`33_bit_x_up_negative_one_explicit_function_ab_down`は
Xをbitへ格納する入力で、2値の乱数化結果の一度の一致を4値動作の確認には使いません。既存の分類処理・期待値・seedは変更しません。

<a id="formatted-scan-partial-write-differences"></a>

## 書式付き読取りの実行時書式・部分選択・2値変換（2026-11-05）

[走査モデル](interaction-verification.md#formatted-scan-partial-write)はnativeで36件に一致します。固定Icarus 13.0は17 pass・19 knownです。
差はruntime書式12件とliteralのbit/X/Z 7件で、[全出力・診断](../coverage/interaction-qualification/scansel-known-replays.json)を保存しました。
再実行で17件は正常終了、2件はreturncode -10/-11でした。保存入力と期待値を保持した別のliteral対照12件は7件が一致し、5件にbit/X/Zの差が残ります。
Verilator両seedは各3 pass・33 knownで、既知値2件だけにoracleを登録します。runtime書式の構文拒否、literalの64ビット選択の生成C++ビルド失敗、129ビット選択の出力差を全診断で記録しています。
元の失敗や期待値を対照の成功で置き換えず、2値の追加一致をlogicの4値検証へ流用しません。実装ソースを読んで内部原因や後続版の動作を断定しません。

<a id="program-task-frame-differences"></a>

## program内のautomatic taskと途中終了（2026-11-06）

固定Icarus 13.0は自然終了6件が一致し、$exitを含む30件はコンパイル後に実行を拒否します。
固定Verilator 5.052は両seedとも36件のmodule内program宣言を未対応として拒否します。
最新kirimasimは全36件で規格期待値と一致しました。[モデルの範囲](interaction-verification.md#program-task-frame-lifetime)と
[保存済みの全Icarus診断・代表Verilator再現](../coverage/interaction-qualification/progframe-known-replays.json)を参照してください。
未対応やknownをPASSへ読み替えず、期待値は維持しています。

<a id="simulation-end-differences"></a>

## 終了を呼ぶ場所とシミュレーションの終わり方（2026-11-14）

[終了を呼ぶ場所のモデル](interaction-verification.md#simulation-end-sources)では、記録済みの差異だけが出ました。
固定Icarus 13.0は、上の節と同じく`$exit`の4件を実行できず、38件が一致します。全288行では`$exit`の36行以外が一致します。
固定Verilator 5.052は、上の節と同じく入れ子のprogramを拒否し、[`$fatal`でfinal手続きを実行しません](#verilator-5052)。両seedとも20件が一致します。
kirimasim `afc7733c8167`は全42件と全288行が一致しました。期待値は変えていません。

<a id="program-interface-differences"></a>

## programとinterfaceの間の書込みと反応の領域（2026-11-14）

[programとinterfaceの領域のモデル](interaction-verification.md#program-interface-regions)では、記録済みの差異と、コンパイルで止まる未対応だけが出ました。
固定Icarus 13.0は6件が一致し、全480行では57行が一致します。interfaceのポートとmodportのimportをコンパイルできません。functionの中のNBAも拒否しますが、13.4.4はこれを認めています。
コンパイルできる行では、[上の表](#icarus-verilog-130)の24.5・24.3.1の行と同じく、programのblocking代入をReactive領域で実行しません。
固定Verilator 5.052は両seedとも20件が一致し、全480行（seed 1）では372行が一致します。
[上の表](#verilator-5052)の24.3.1の行と同じくprogramをmoduleと同じ領域で実行し、9.2.2.2・4.4.2.3の行と同じく`#0`の直後のblocking書込みにalways・always_comb・連続代入が反応しないことがあります。
後者はinterfaceのtaskを使わない、moduleの中の`#5; #0; x = 8'h5a;`だけでも再現しました。
kirimasim `77c27531437c`は全30件と全480行が一致しました。期待値は変えていません。

<a id="program-hierarchy-differences"></a>

## programのインスタンスを階層に置く方法（2026-11-14）

[programのインスタンスを階層に置く方法のモデル](interaction-verification.md#program-hierarchy-instances)では、固定Icarus 13.0は24件とも一致しません。入れ子のprogramのインスタンスを作れず（未対応）、残りの置き方では、すべてのprogramが終わった後も時刻50のmoduleの表示を実行します（[上の表](#icarus-verilog-130)の24.3の行）。
Verilator 5.054は両seedとも24件が一致しません。入れ子のprogramを未対応とし、残りの置き方ではIcarusと同じく実行を続けます。全66行の1回実行（Verilator 5.052）でも同じでした。
kirimasim `77c27531437c`は、パラメータを持ちポートのない入れ子のprogramを暗黙にインスタンス化せず、その4件が一致しません。残りの20件と、全66行のうち58行は一致しました。期待値は変えていません。

<a id="package-query-differences"></a>

## package配列の問い合わせと修飾名付き書込み（2026-11-06）

固定Icarus 13.0は36件をビルド時に拒否し、package配列への修飾名付き書込み位置でsyntax errorを観測しました。
内部原因や問い合わせ機能全般の可否は、この診断だけでは断定しません。
固定Verilator 5.052はseed 1が12 pass・24 known、seed 73が13 pass・23 knownです。
両seedで一致した既知入力12件だけにoracleを登録し、seed 73だけのbit/Xの一致は4状態の確認に使いません。
最新kirimasimは全36件で規格期待値と一致しました。[モデルの範囲](interaction-verification.md#package-array-query-scope)と
[全Icarus診断・両seedの代表出力](../coverage/interaction-qualification/pkgquery-known-replays.json)を参照してください。

<a id="named-event-loop-differences"></a>

## 名前付きイベントの受信ループ（2026-11-06）

固定Icarus 13.0は36件をビルド時に拒否します。固定Verilator 5.052は両seedとも8 pass・28 knownで、既知入力のNBA発火4件にも受信数の差があります。
[元の全Icarus診断とVerilator出力](../coverage/interaction-qualification/eventflow-known-replays.json)を保存しました。
元の`->>`だけを`->`へ変え、変更後の期待値を独立解釈した別対照4件は、Verilator両seedで一致します。
この補助結果を元のNBAケースの成功へ加算せず、内部原因やNBA機能全般の可否は断定しません。
kirimasimの実測版`6f5c69841228`は元の全36件で規格期待値と一致しました。[範囲と具体例](interaction-verification.md#named-event-loop-transfer)を参照してください。

<a id="time-literal-gate-differences"></a>

## 時間スコープ・リテラル・ゲート配列（2026-11-07）

- **Icarus 13.0の入れ子：** 入れ子のmoduleは定義を解決できず、入れ子のinterfaceはinterface内のインスタンス化の制限で拒否します。`time_scope_delay`の全行で計1,152行です。
- **Icarus 13.0のゲート配列の遅延：** 2値か3値の遅延で語の中に異なる遷移が混ざると、ビットごとの遅延になりません。`gate_array_connection`の全行で計1,440行です。
- **Icarus 13.0の`$timeunit`：** `$timeunit`と`$timeprecision`を定義なしとし、プログラムが実行できません。このモデルでは使いません。
- **Verilator 5.052の時間スコープ：** `time_scope_delay`の48件はすべてknownです。代表例では、`$unit`のtimeunitが後の`` `timescale ``より優先される、遅延がスコープの精度へ丸められない、`%t`の桁が規格の期待と異なるという差があります。入れ子は未対応です。
- **Verilator 5.052のリテラル：** サイズより長い桁をエラーにする形があります（9件）。規格は左からの切り捨てを定めています。zを含む加算の2件は三状態の未対応です。
- **Verilator 5.052のゲート配列：** 遅延付きの三状態の構文を未対応とします（12件）。既知入力の1件（`not`の配列、スカラ入力、2値の遅延）は出力がseedで変わります。

[全Icarusの差と代表出力](../coverage/interaction-qualification/timelitgate-known-replays.json)を保存しました。kirimasim `60c26d7c8113`は3モデルの全19,080行で規格の期待値と一致しました。
[範囲](interaction-verification.md#time-scope-delay)を参照してください。

<a id="macro-force-sense-differences"></a>

## マクロ展開・force/release・暗黙の感度（2026-11-07）

- **Icarus 13.0のマクロ：** 再定義したマクロの仮引数と既定値を取り直しません。古い定義に引数があると、新しい定義の引数なしの使用を拒否し、新しい既定値を無視します（全行で27行が異なる値）。既定値の波括弧の中のカンマで区切り、拒否します。後ろの引数の既定値を再定義すると`iverilog`自体が停止します。
- **Icarus 13.0の未対応：** 非パックド構造体と、クラスの静的メソッドを`クラス名::`で呼ぶ式を受理しません。
- **Icarus 13.0のforce：** 連結へ式をforceすると`iverilog`自体が停止します。網の部分選択へ式をforceできません。`$monitor`は値が変わらない書込みやreleaseでも表示します。`assign`のある変数はreleaseで値が戻りません。連結を`$strobe`と`$monitor`に渡せません。forceした連結への`$countones`と`$isunknown`は値が異なります。
- **Icarus 13.0の感度：** 部分選択や連結を読む`always_comb`と`always_latch`は読まない部分への書込みでも起きます。引数のない関数を読む連続代入は、関数が読む変数の更新後の値を使いません（`3c`ではなく`16`）。
- **Verilator 5.052のforce：** X/Zを含む定数の多くを三状態の未対応とします（20件）。残りは二状態のためXを表せません。`wor`への式のforceは時刻0の値を変えます。
- **Verilator 5.052の感度：** `always_comb`と`always_latch`の本体の`$display`が時刻0より後に一度も表示しません。出力の値は正しいです。`always @*`は変化を待たずに時刻0に動きます。引数以外を読む関数の連続代入は、関数が読む変数の変更で再評価します。

[全Icarusの差と代表出力](../coverage/interaction-qualification/macroforcesense-known-replays.json)を保存しました。kirimasim `97d5b0001e7c`は3モデルの全10,469行で規格の期待値と一致しました。
[範囲](interaction-verification.md#macro-expansion-context)を参照してください。

<a id="interface-loop-literal-differences"></a>

## インタフェースの式・ループの制御・リテラルの表示（2026-11-07）

- **Icarus 13.0のインタフェース：** モジュールのポートにインタフェースを書くと構文エラーになり、modportの`import`も未対応です。インタフェースのモデルの全2,940行を解析で拒否するので、比較相手はVerilatorです。
- **Icarus 13.0の幅を指定した16進：** `%8h`は、自動の桁数で表した値を空白で左に詰めます（`000000c8`ではなく`      c8`）。規格は16進を0で詰めます（21.2.1.2の例では`%3h`の`32'h5`が`005`）。全行で195行です。
- **Icarus 13.0の文字列：** 文字列リテラルを`%o`で表示すると、`vvp`が内部のassertで停止します（20行）。
  文字列で初期化した型のない`localparam`と、文字列リテラルの連結を書式なしで渡すと、数ではなく文字`AA`を表示します（8行）。パラメータはlogicベクタで（6.20.2）、連結は式です。
- **Verilator 5.052の`$strobe`：** 同じタイムスロットにループの中から何度呼んでも、1行しか表示しません。
- **Verilator 5.052の`$monitor`：** タイムスロットの途中の値でも表示し、同じ時刻に何行も出します。規格はPostponed領域で一度表示します（21.2.3）。ループのモデルの全行で、この2つにより70行が異なります。

[全Icarusの差とVerilatorの代表出力](../coverage/interaction-qualification/ifexprloopfmt-known-replays.json)を保存しました。kirimasim `6e32b04ed6ec`は3モデルの全4,883行で規格の期待値と一致しました。
[範囲](interaction-verification.md#interface-member-expression)を参照してください。

<a id="param-assert-literal-differences"></a>

## パラメータの上書き・アサーションのビットベクタ関数・リテラルの引数（2026-11-07）

- **Icarus 13.0のパラメータ：** パック構造体のパラメータのメンバを参照すると、メンバの名前を持てないというエラーになります（全行で36行）。
  パラメータの値の`8'd25 + 8'sd10`を9ビットとします（12行）。8ビット同士の加算の幅は8ビットです（11.6.1）。
- **Icarus 13.0の遅延アサーション：** `assert #0`と`assert final`を未対応とし、全行で300行を拒否します。即時アサーションの150行はすべて一致します。
- **Icarus 13.0の既定の引数：** unbased unsizedの`'1`と`'x`の既定値を1ビットとして扱います（20行）。実数の既定値では`iverilog`自体が内部のassertで停止します（30行）。
- **Verilator 5.052のパラメータ：** 同じインスタンスに`#()`と`defparam`を与えると、接続の重複として拒否します（42行）。規格では`defparam`が優先します（23.10）。
- **Verilator 5.052の`'x`：** `'x`を渡すと、二値の仮引数でも0ではなく乱数になります。全行で`'x`の40行が異なり、そのうち24行が二値の仮引数です。
- **Verilator 5.052のアサーション：** xとzを乱数にするほか、`always_comb`を規格より多く評価して報告が増えます（選択の13件）。

[全Icarusの差とVerilatorの代表出力](../coverage/interaction-qualification/paramassertlit-known-replays.json)を保存しました。
kirimasim `eee8cd16ba1d`は、アサーションとリテラルの引数の全922行で規格の期待値と一致しました。パラメータの24行の差は[範囲](interaction-verification.md#parameter-override-type)に記録しています。

<a id="hier-array-differences"></a>

## 階層名によるプロセスの制御・%mの階層名・配列の問い合わせ関数とループ（2026-11-08）

- **Icarus 13.0の`$root`：** `$root`で始まる階層名を構文エラーとします（プロセスの制御の36行、`%m`の24行）。`$root`は設計の最上位を指す名前です（23.6）。
- **Icarus 13.0の文のラベル：** beginとfork以外の文のラベルと、`for`のラベルを構文エラーとします（`%m`の28行）。ラベルはどの手続き文にも付けられます（9.3.5）。
- **Icarus 13.0の配列の問い合わせ：** 型の名前を引数にできず（85行）、2次元のアンパック配列の要素の選択`w[1]`を受け付けません（68行）。
  パックの2次元の要素の選択ではコンパイラ自体が異常終了し（17行）、パックの2次元の`foreach (w[m, j])`を定数でないとして拒否します（1行）。動的配列とキューの配列は未対応です（50行）。
- **Icarus 13.0の動的配列とキュー：** 動的配列の`$increment`を3、キューの`$right`と`$increment`を0とし、動的配列・キュー・空の動的配列の`$dimensions`と`$unpacked_dimensions`を0とします（49行）。
  規格ではどれも`$increment`が-1、`$dimensions`が2、`$unpacked_dimensions`が1です（20.7）。誤った`$increment`のため、動的配列の`do`-`while`の1行はループが終わりません。
- **Verilator 5.052の`disable`：** インスタンス配列の要素と生成ブロックを通る名前の`disable`を未対応とします（12行）。
- **Verilator 5.052の`%m`：** 変数を宣言する`for`のラベルの中で、`%m`に`.unnamedblk1`を足します（14行）。ラベルはループの暗黙のブロックの名前です（9.3.5）。
- **Verilator 5.052の`foreach`：** 2番目の次元が動的配列かキューの`foreach (w[m, j])`を一度も繰り返しません（2行）。各`w[m]`の要素の数だけ繰り返します（12.7.3）。
- **Verilator 5.052の空の配列：** ない要素を読むと、xではなく乱数になります（6行）。二値のシミュレータなのでxを表せません。

[全Icarusの差とVerilatorの代表出力](../coverage/interaction-qualification/hierloop-known-replays.json)を保存しました。
kirimasim `28c6c1a1cb83`は、3モデルの全869行で規格の期待値と一致しました。

<a id="delay-package-escape-differences"></a>

## 遅延の値の書き方・packageの名前の探索・エスケープした識別子（2026-11-08）

- **Verilator 5.052の遅延の値：** `(1'bz)`の遅延を、未対応のtristateの構文として拒否します（12行）。
  xかzのビットを含む遅延を0ではなく二値の値として読み、待つ時間が変わります（37行）。規格ではxかzのビットを含む遅延は0です（9.4.1）。
- packageの名前の探索とエスケープした識別子では、固定Icarus 13.0・固定Verilator 5.052とも全行で一致しました。

[固定版比較の記録](../coverage/interaction-qualification/delaypkgesc-fixed-replays.json)と[Verilatorの代表出力](../coverage/interaction-qualification/delaypkgesc-known-replays.json)を保存しました。
kirimasim `28c6c1a1cb83`は、3モデルの全496行で規格の期待値と一致しました。

<a id="scope-case-literal-differences"></a>

## 生成ブロックのクラス・case項目のリテラル・構造体リテラル（2026-11-08）

- **Icarus 13.0のクラス：** 生成ブロックの中のクラス宣言で、コンパイラの内部の検査（`pform.cc`の`!pform_cur_generate`）に失敗して止まります（180行）。
  moduleで宣言したクラスの静的メソッドを`C::get()`で呼ぶ文は構文エラーです（12行）。
- **Icarus 13.0の`case inside`：** 構文エラーで受け付けません（78行）。
- **Icarus 13.0の構造体リテラル：** 非パックの構造体を未実装とし、全192行を拒否します。
- **Verilator 5.052のcase：** zを含む値をタスクの引数に渡すところを、未対応のtristateの構文として拒否します（全312行）。
- **Verilator 5.052の構造体リテラル：** defaultを入れ子の構造体と配列のメンバーへ降ろしません（60行）。
  typedefの名前を型キーとして受け付けません（48行）。`'x`を二値の値として読みます。規格ではdefaultは入れ子へ降り、型キーには型の名前を書けます（10.9.2）。
- moduleとgenerateブロックで宣言したクラスでは、固定Verilator 5.052が全240行で一致しました。

[固定版比較の記録](../coverage/interaction-qualification/scopecaselit-fixed-replays.json)と[Icarusの全拒否とVerilatorの代表出力](../coverage/interaction-qualification/scopecaselit-known-replays.json)を保存しました。
kirimasim `f029ddd0eee1`は、case項目の全312行で一致しました。クラスの30行は内部エラーで、構造体のlocalparamの48行は未実装です。

<a id="string-replication-int-operand"></a>

## 読み方が分かれる文字列の複製の演算子（2026-11-08）

6.16の表6-9は、文字列の連結と複製の演算子を、文字列リテラルとstring型の式に限ります。そのため、int変数`k`を含む`{2{s, k}}`はエラーです。
一方、11.4.12.2は、文字列の連結のほかの演算子を文字列に変換すると読むこともでき、その読み方では合法になります。
Icarus 13.0・Verilator 5.052・kirimasimはこれを受理し、kirimasimは`8ed1c0d5`からこの読み方を採っています。slangは既定でエラーにします。
一つのテストでコンパイルエラーと合格の両方を認めることはできないので、この規則だけのためにあった`ch6/test_illegal_string_replication_int_operand`を削除しました。
その要求`SV2023-6.16-EXTRACT-REPLICATION-OPERANDS`は唯一の根拠を失ったので、対応付けを取り下げました。
対照として使っていた合法な形は、たとえば変数の乗数を`ch11/test_string_replication_variable_multiplier`が引き続き確かめます。
キャストなしでint変数をstring変数に代入するのは、どちらの読み方でもエラーのままです（`ch6/test_illegal_string_assigned_int_without_cast`）。

<a id="slang-program-subroutine-call"></a>

## kirimasim：moduleからprogramのタスクを呼ぶ（2026-11-08）

24.5は、設計のmoduleからprogramのサブルーチンを呼ぶことをエラーとします。
slang `d02b7cda`を使うkirimasim `33b93822`以前は、`ch24/test_illegal_module_calls_program_task`の呼出しでslangのエラー（"cannot reference program item from outside of a program"）を出します。
slangを`6fbb158f`に更新した`f029ddd0`からは、kirimasimが設計を実行して`v=5`を表示します。このコミットのほかの変更は、総称クラスの特殊化に関するslangのインタフェースへの対応だけです。
規格の読み方が分かれる点ではなくslangの退行なので、テストの期待はそのままにします。[2026-11-08のNightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/42422374691)の前夜比較で見つかりました。
Icarus 13.0とVerilator 5.052もこの設計を受理します。

<a id="dimensions-of-string-type"></a>

## データ型stringの`$dimensions`（2026-11-09）

20.7は、string型に対する`$dimensions`を1とする一方で、配列問い合わせ関数を動的な大きさの型の識別子に直接使うことをエラーとしています。6.16は文字列を動的と呼びます。
slangと、それを使うkirimasim・Lyraは、`$dimensions(string)`を後者と読んでエラーを報告します。
一つのテストでコンパイルエラーと合格の両方を認めることはできないので、`ch20/test_array_query_types_and_invalid`は文字列変数に対して`$dimensions`を問い合わせるようにしました。どちらの読み方でも1です。
要求との対応付けは、根拠を失いません。
同じテストは、範囲外の定数の次元に`'x`を返すことを引き続き期待します。これは20.7が明記しており、slangはここでもエラーを報告します。

<a id="config-use-parameter-form"></a>

## configのuse節でのパラメータの指定（2026-11-09）

Syntax 33-4とA.1.5は、use節のパラメータの指定をセル名の直後に`use lib.cell .W(8)`と書きます。一方、33.4.3の例はすべて`use #(.W(8))`と書きます。
slangと、それを使うkirimasim・Lyraは、`#`のある形だけを受理します。
一つのテストでコンパイルエラーと合格の両方を認めることはできないので、`ch33/test_config_declaration_grammar_forms`はuse節でパラメータを指定せず、既定値を期待するようにしました。
`tests/gen/ch33/`の生成されたconfigのテストは、例と同じ`#`のある形を使います。

<a id="tests-added-20261109"></a>

## 2026-11-09に追加したテスト

2026-11-09に4・14・15・24・25・33・40章と、テストの少なかったIEEE 1800-2023の追加機能に加えたテストと、同じ日に直した14章のテスト1件は、Verilator 5.052で次の差を示します。
シード1と73の結果は同じです。保存した実行は、[章のテスト](../coverage/results/weak-chapters-20261109-verilator5.052-seed1.json)（[シード73](../coverage/results/weak-chapters-20261109-verilator5.052-seed73.json)）と[2023年の追加機能](../coverage/results/additions2023-20261109-verilator5.052-seed1.json)（[シード73](../coverage/results/additions2023-20261109-verilator5.052-seed73.json)）です。

<a id="verilator-5052-results-20261109"></a>

### Verilator 5.052：結果（2026-11-09）

| 条項 | 動作 | テスト |
| --- | --- | --- |
| 14.4 | 時間単位1ns・精度1psのスコープで、入力スキュー3は、時刻150のクロックイベントに対し147.3でのdの変化の後にサンプルするので、0ではなく1を得ます。サンプルは147で取る必要があります。 | `ch14/test_clocking_input_skew_fractional` |
| 14.14 | プロパティの中の`$global_clock`を、プロパティを宣言したモジュールから探し、別のモジュールでそれを使うアサーションからは探しません。アサーションは、自分のモジュールのglobal clockingで40までに4回成功する代わりに、宣言したモジュールのglobal clockingで20回成功します。 | `ch14/test_global_clocking_lookup_at_assertion` |
| 24.3.1, 14.13 | クロックのエッジの後のprogramの書込み`d = 2`が、同じエッジの非ブロッキング更新`d <= 1`より前に実行されるので、dは2ではなく1で終わります（上のVerilator 5.052の結果の24.3.1の行を参照）。スキュー#0の入力cb.dは正しい1ですが、dが1なので、再びサンプルされるかどうかはこのテストでは分かりません。 | `ch14/test_clocking_zero_skew_input_not_resampled` |
| 15.3.2, 15.3.3, 15.3.4 | キーの数が-1のput()・get()・try_get()でエラーになりません。try_get(-1)は0ではなく1を返します。 | `ch15/test_semaphore_put_negative_count_error`, `ch15/test_semaphore_get_negative_count_error`, `ch15/test_semaphore_try_get_negative_count_error` |
| 22.5.1, 5.9.1 | `` `""" ``の中の逆斜線と改行が空白になります。`` `BS(path) ``は、path・逆斜線・改行・endではなく`path\ end`になります。22.5.1の例MACRO4のとおり、逆斜線を除いて改行を残す必要があります。 | `ch22/test_macro_grave_triple_quote_expansion_steps` |
| 22.5.1, 5.9 | `` `""" ``の後の`"`がその行で閉じていないとき、その行のエラーではなく、ファイルの終わりで閉じていない`"""`の文字列を報告します。`` `""" ``のテキストを、マクロのテキストを終えるはずの普通の改行を越えて読み続けます（下の違法デザインを参照）。 | `ch22/test_illegal_macro_grave_triple_quote_plain_quote_unclosed` |
| 24.3.1, 24.3 | package・コンパイル単位・interface・moduleの変数の変化を待つprogramが、その時間ステップの非ブロッキング更新より前に再開し、7ではなく0を写します（同じ24.3.1の行を参照）。 | `ch24/test_program_design_signals_in_package_unit_and_interface` |
| 25.7 | 完全なプロトタイプで関数とタスクをimportするmodportを通した呼出しで、プロトタイプではなく宣言の引数の既定値を使います。`scale(4)`は40ではなく12になり、`add()`は100ではなく1を足します。 | `ch25/test_modport_prototype_default_overrides_declaration` |

<a id="verilator-5052-illegal-designs-20261109"></a>

### Verilator 5.052：受理してしまう規格違反の設計（2026-11-09）

| 条項 | 動作 | テスト |
| --- | --- | --- |
| 16.4, 4.4.2.9 | `->>`でイベントを起こす関数をアクションで呼ぶfinalの遅延アサーションを受理し、そのイベントで待っているプロセスが起きます。finalの遅延アサーションのサブルーチンはPostponed領域で呼べるものでなければならず、そこでそれより前の領域にイベントを予約するのは違法です。 | `ch4/test_illegal_final_deferred_action_schedules_event` |
| 6.20.3 | `type interface class`と宣言した型パラメータに、interface classを実装するクラスを与えることを受理します。適合するのはinterface classだけです。 | `ch6/test_illegal_interface_class_restricted_type_parameter_given_class` |
| 14.3, 6.21 | 動的配列の要素`da[0]`に結び付けたclockingの入力を受理します。動的配列の要素の参照は手続きブロックの中に限られます。 | `ch14/test_illegal_clocking_signal_dynamic_array_element` |
| 14.14 | 生成ブロックの中のglobal clockingの宣言を受理します。 | `ch14/test_illegal_global_clocking_in_generate` |
| 14.16 | clockvarの連結への同期駆動`{cb.a, cb.b} <= 5'h1f`を受理します。 | `ch14/test_illegal_clocking_drive_concatenation` |
| 22.5.1 | 普通の改行でマクロのテキストが終わる`` `""" ``の次の行に残った`` `""" ``を受理します。改行を越えてテキストを読み続けます。 | `ch22/test_illegal_macro_grave_triple_quote_newline_ends_text` |
| 25.3 | interfaceの中のmoduleのインスタンスを受理します。 | `ch25/test_illegal_interface_contains_module_instance` |
| 25.9 | 仮想インタフェースの型を持つmoduleのポート（`input virtual vap_if v`）を受理します。 | `ch25/test_illegal_virtual_interface_as_port` |

挙げないもの：7章のmap()を使った規格違反の設計2件は、Verilatorが生成したC++のコードのコンパイルで初めてエラーになり、テストの行を示すメッセージはありません。25章のnullの仮想インタフェースの致命的エラーは標準出力に出ます。
どちらもエラーを報告しており、規格は報告する場所も形も定めていません。

<a id="icarus-increment-dynamic-20261112"></a>

## Icarus Verilog 13.0：1要素の動的配列・キューの`$increment`（2026-11-12）

20.7は、キューと動的配列の次元の`$increment`を常に-1とします。`$left`と`$right`を比べる規則は、固定長の次元だけのものです。
スイート外の確認用デザインで`int d[]`と`int q[$]`を宣言しました。1要素のとき、Icarus 13.0は`$increment(d)`と`$increment(q)`に0を出し、3要素のとき`$increment(d)`に2を出します。Verilator 5.052とkirimasim `7de185f776a1`は、どの場合も-1を出します。
これは、4要素について[上](#hier-array-differences)に記録した差異と同じものです。`gen/ch20/test_gen_cross_arrayloop_dynamic_var_for_lowhigh`が、値3でこの差異を示します。SystemVerilogのコードで1要素の動的配列の`$increment`を問い合わせるテストは、スイートにありません。
この確認は、モデル`dpi_openarray_shape`を直したときに行いました。1要素の動的配列・キューに対する`svIncrement`の期待値が1でしたが、H.12.2は20.7に従うので-1です。この種類の選択済み4件は、固定版のどのリリースでも実行できません。

<a id="verilator-function-cycle-20261112"></a>

## Verilator 5.052：関数引数による順序の循環をエラーにしない（2026-11-12）

18.5.11は、変数の暗黙の順序による循環依存をエラーとします。`ch18/test_constraint_function_cycle_runtime_error`では、制約`x <= f(y)`が`y`を`x`より先に、制約`y <= f(x)`が`x`を`y`より先に順序付けます。
Verilator 5.052は、2回目の`randomize()`の前の2行を表示し、エラーを報告しません。このテストは以前は不正な設計のテストで、このリリースはそれも受け入れていました。

<a id="negative-new-size-20261112"></a>

## Verilator 5.052：負のサイズの`new[n]`をエラーにしない（2026-11-12）

7.5.1は、`new[]`のサイズのオペランドが負の値であることをエラーとします。`ch7/test_dynamic_array_new_negative_size_runtime_error`では、オペランドは変数`n`で、1回目の呼び出しでは3、2回目では-1です。
Verilator 5.052は、2回目の呼び出しの前の2行を表示し、終了ステータス0で実行を終えます。seed 1でもseed 73でも、エラーを報告しません。
kirimasim `7de185f776a1`は呼び出しの行でエラーを報告し、テストは一致します。

<a id="icarus-negative-new-size-20261112"></a>

## Icarus Verilog 13.0：負のサイズの`new[n]`で実行が異常終了する（2026-11-12）

同じテスト`ch7/test_dynamic_array_new_negative_size_runtime_error`で、Icarus Verilog 13.0は2回目の呼び出しの前の2行を表示し、そのあと実行がシグナルで終わります（macOS arm64ではシグナル6）。
シミュレータ自身は、負のサイズについてエラーメッセージを出しません。出るのは、捕捉されなかった例外についてのC++ランタイムライブラリのメッセージだけです。
ランナーは、シグナルで終わった実行を、表示した内容にかかわらず失敗と数えます。

<a id="icarus-bitstream-size-stop-20261112"></a>

## Icarus Verilog 13.0：ビットストリームキャストの大きさの不一致のあとで実行が止まる（2026-11-12）

6.24.3は、動的な大きさの型を含むビットストリームキャストで大きさが違うことを、コンパイル時または実行時のエラーとします。`ch6/test_bitstream_cast_dynamic_array_size_mismatch_runtime_error`では、5バイトの動的配列を`int`にキャストします。
Icarus Verilog 13.0は、期待する2行を表示し、エラーを報告します。メッセージは`VVP error: size mismatch when casting dynamic array to vector.`です。
このエラーは規格が求めるものです。しかし実行は、そのあと`$stop`のときと同じように止まって入力を待ち、終わりません。ランナーでは60秒の制限時間が実行を終わらせ、結果は「timed out」になります。
標準入力を閉じるか、`vvp`のオプション`-n`を付けると、実行はメッセージのあと終了ステータス0で終わります。ランナーはどちらも使わないので、このテストにIcarusのoracleはありません。

<a id="observations-20261112"></a>

## 2026-11-12の観察（リリースの差異ではないもの）

この節の項目は、リリースが規格と異なる箇所ではありません。
ここに挙げるテストはすべて`:oracle:`に`iverilog@13.0`を持ち、期待出力はそのリリースで正しいものです。
テスト名はコードブロックに書いています。`tools/differences_status.py`はコードブロックを読みません。本文に名前を書くと、差異一覧のレポートが、リリースの差異を示すテストか、古くなった可能性のある項目として数えてしまいます。

<a id="icarus-development-version-20261112"></a>

### 開発版：リリースで一致し、masterで失敗するテスト

NightlyはIcarus Verilogの最新の`master`を実行します。[2026-11-11のNightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/42928672063)（`s20260301-948-gbd5af291`）では、13.0のリリースで一致するテストのうち7本が失敗しました。
これらはNightlyの実行の観察です。ローカルでは再現しておらず、報告もしていません。

次の1本は、この実行で一致しなくなりました。

```
ch23/test_vpi_ansi_port_inheritance
```

VPIは、ポート`input var logic [3:0] p`をネットとして報告します。出力の行は`u4.p: input logic net, 4 bits`です。
23.2.2.3では、`var`を付けて宣言したポートは変数です。
13.0のリリースは変数と報告します（ローカルの20回の実行すべて）。masterも、`s20260301-918`までの6回のNightlyでは変数と報告していました。

ほかの6本は、masterでだけ失敗します。2026-11-10のNightlyでも失敗していました。原因は調べていません。

```
ch23/test_defparam_block_task_function_parameters     出力なし
ch27/test_generate_instances_param                    出力なし
ch9/test_disable_automatic_task_all_executions        コンパイル失敗
ch6/test_illegal_cast_to_unnamed_packed_array_type    違法な設計を受理
ch6/test_illegal_drive_strength_without_assignment    違法な設計を受理
ch23/test_illegal_ansi_output_net_port_initialized    別の行でエラー
```

<a id="icarus-13-crash-after-error-20261112"></a>

### 13.0のリリース：正しいエラーのあとでコンパイラがクラッシュする

規格違反テスト8本では、13.0のコンパイラが指定行で正しいエラーを報告し、そのあとでバックエンドのプロセスがクラッシュします。
UDPテーブルのテスト6本では、セグメンテーション違反で終わります。ほかの2本では、内部アサーションの失敗で止まります。
`iverilog`ドライバ自体はシグナルで終わらず、終了ステータス139または134で終わります。そのためランナーは拒否と判定し、テストは一致します。
指定行のメッセージが正しいので、トークンは残します。2026-11-12に、各テストをランナーと同じオプションでこのリリース（macOS arm64）で再実行して確かめました。

```
ch29/test_illegal_udp_b_symbol_output                             セグメンテーション違反
ch29/test_illegal_udp_question_mark_output                        セグメンテーション違反
ch29/test_illegal_udp_sequential_entry_without_state              セグメンテーション違反
ch29/test_illegal_udp_table_entry_without_semicolon               セグメンテーション違反
ch29/test_illegal_udp_z_in_state_field                            セグメンテーション違反
ch29/test_illegal_udp_z_in_table                                  セグメンテーション違反
ch13/test_illegal_constant_function_calls_nonconstant_function    アサーション失敗
ch30/test_illegal_specify_path_to_input                           アサーション失敗
```

<a id="verilator-5054-interim"></a>

## 固定版をVerilator 5.054へ移す間（2026-11-14から）

2026-11-23にGhostを再実行した後も、CheckではVerilator 5.052と5.054のジョブを分けています。従来のテストを5.054へ移すには、その版で期待値を再確認します。oracleを書き換えるとテストの入力ハッシュが変わるため、変更したテストの実行証跡を取り直す必要があります。
それまで、`verilator@5.052`があるテストはそのままで、Checkもこれまでどおり5.052で実行します。
2026-11-14から追加するテストは、Verilator 5.054のseed 1と73で実行し、両方が一致してIcarus Verilog 13.0が一致しなければ`verilator@5.054`を付けます。Checkのジョブ`verilator-5054`が5.054で実行し、JSONで一致しなかったテストをステップのサマリーに表示します。ジョブの成功表示の読み方は[Checkの説明](../README.ja.md#workflows)を参照してください。
`tools/lint_metadata.py`は、`:oracle:`にVerilatorのリリースを1つまで認めます。実行カバレッジでは、違反テストをVerilatorの実行で数えるのは、`:oracle:`に書いたリリースの実行の場合だけです。
5.054のseed 1での最初の実行では、その時点で5.052を記録していた3,060本のうち3,047本が一致しました。残る13本は、移行で全件を5.054で実行し直すときに、条項から判断します。

§10.3.4 の `ch10/test_scalar_drive_strength_from_supply_sources` では、電源ネットと代入先のスカラー線の強度を区別します。Verilator 5.054 は seed 1 と 73 の両方で、最初の行に `Su0` と `We0` の代わりにどちらも `St0` と表示しました。Icarus Verilog 13.0 は両方の強度を期待どおりに表示しました。

2026-11-29に追加した生成テストでは次の動作を観測しました。

- `$fgets` のパック型の代入先が8の倍数でない幅の場合、完全なバイトの容量を1バイト超えて読み込むことがあります（21.3.4.2）。65ビットの変数でLFまでに9バイトある例では、最初の読み込みが9を返します。規格上は8です。`gen/ch21/test_gen_fgets_window_65_crossing_crlf_start`

- 符号付き33・65ビットの連想配列で、最小キーが負にもかかわらず `first()` がゼロを返します（7.8.4、7.9.4）。文字列または符号なしキーでは、開始キーが存在しないと、前後にキーがあっても `next()` や `prev()` が0を返す場合があります（7.9.6、7.9.7）。たとえば `aZ` と `z` がある連想配列では、`aa` を挿入して初めて `aa` の前後を取得できました。`gen/ch7/test_gen_assoc_walk_s33_present_add`、`gen/ch7/test_gen_assoc_walk_text_gap_add`
- 65ビットのキュー要素への参照を保持したタスクは、別の要素を削除し、移動後の要素に書き込んでも、更新前の値を読む場合があります。上限なしキューの削除例では、タスクからの書き込みもキューに反映されません（7.10.3、13.5.2）。`gen/ch7/test_gen_queue_hold_65_unbounded_delete_1_known`

2026-11-28に追加した生成テストでは次の動作を観測しました。

- 連結を代入先とする非ブロッキング代入で、添字付き部分選択が一部だけ範囲外になると、範囲内のビットも変わらない場合があります（10.4.2、11.5.1）。右辺が `8'hd6` の例では左の値が `a54` のままで、右は期待どおり `8da` になります。Icarus Verilog 13.0では左が `a57` になり、両方が期待値と一致しました。`gen/ch10/test_gen_concat_slice_nba_descending_first_packed_low_clip`
- `$readmemh` のファイルで指定範囲の外にあるアドレスを指定すると（21.4）、Verilatorの既定の実行はエラーを報告して停止します。Icarus Verilog 13.0ではエラー後のメモリの内容まで観測できます。`gen/ch21/test_gen_memory_window_hex_up_down_inline_below`
- `$fread` で9バイトを65ビットのメモリ要素に読み込むと（21.3.4.4）、Verilator 5.054では宣言幅を越えるビットが残る場合があります。降順の配列では要素が `fc6fd346ba2d91047` と表示され、期待値 `65'h1c6fd346ba2d91047` と比較すると不一致になります。ビット64と63:0を個別に読むと期待値に一致します。Icarus Verilog 13.0、Ghost、kirimasimはテストの期待出力に一致しました。`gen/ch21/test_gen_fread_memory_65_down_default`
- 1要素のキューでは `source[1:$]` の境界が1と0になり、空キューを返します（7.10.1）。Verilator 5.054では元の要素が残り、スライスを非パック連結に使った場合も同じ結果になります。`gen/ch7/test_gen_queue_slice_1_copy_tail`、`gen/ch7/test_gen_queue_slice_1_self_tail`
- Verilator 5.054の `sort()` は符号付き33ビットのキーを符号なしとして扱い、負のキーを正のキーの後ろに並べます（7.12.2）。期待される昇順では負の2件が先頭です。また、符号なしキーを使う降順宣言の固定配列では、数値として最小の添字から順に並べます。宣言順は最大の添字から始まります。`gen/ch7/test_gen_array_order_key_33_fixed_up_signed`、`gen/ch7/test_gen_array_order_key_33_fixed_down_unsigned`
- 個別要素を列挙したストリームの対照では、パック後の短い末尾ブロックを含む並べ替えの逆変換が一致しません（11.4.14.2、11.4.14.3）。33ビットの要素を1個選んだ例では両方向のパック結果は一致します。独立に用意した41ビットの入力をVerilator 5.054で復元すると先頭と末尾のタグは `00000/111` になり、期待値は `10110/011` です。`gen/ch11/test_gen_stream_window_33_fixed_up_explicit_one`

2026-11-14にテストのない要求のために追加したテストは、Verilator 5.054が規格と次の点で異なることを示します（未対応の構文は、この一覧のほかの節と同じく載せません）。

- 12.4.2.1：unique・unique0・priorityのifの違反を、Observed領域で確定させずに文の実行時に報告するので、flush点で捨てるべき違反も報告する。一致のないpriority ifを報告せず、条件が重なるunique ifではどの分岐も実行しない。`ch12/test_unique_if_report_flush_on_event_or_wait_resume`、`ch12/test_unique_if_report_flush_on_comb_latch_retrigger`
- 13.4（構文13-3の脚注）：functionの中の`var`のない型参照の変数宣言、クラスの外とinterface classのfunctionの上書き指定子、inoutの仮引数を持つfunctionの`force`での呼出し（副作用の警告だけ）を受け付ける。`ch13/test_illegal_function_local_type_reference_without_var`、`ch13/test_illegal_function_override_specifier_outside_class`、`ch13/test_illegal_function_override_specifier_interface_class`、`ch13/test_illegal_function_inout_arg_in_force`
- 3.13：定義の名前空間とpackageの名前空間の名前の再使用を、警告MODDUPとするだけで設計をビルドする。`ch3/test_illegal_definition_name_interface_reused_by_program`、`ch3/test_illegal_definition_name_module_reused_in_other_file`、`ch3/test_illegal_definition_name_primitive_reused_by_module`、`ch3/test_illegal_definition_name_program_reused_by_primitive`、`ch3/test_illegal_package_name_reused_in_other_file`
- 25.9：virtual interfaceを通して届く要素を、alwaysとalways_ffの先頭のイベント制御に置いた設計を受け付ける。`ch25/test_illegal_virtual_interface_component_in_always_event_control`、`ch25/test_illegal_virtual_interface_component_in_always_ff`
- 24.3（同じ日のクロスモデル`program_hierarchy_instances`）：すべてのprogramのinitial手続きが終わった後も、時刻50の表示のようなmoduleの後の事象を実行し続ける。`gen/ch24/test_gen_cross_progmod_{top_inst,child_inst,implicit_top}_*`のケース

同じ日の後の6・7・8・9・11章のテストは、さらに次の差異を示します（未対応の構文は載せません）。

- Icarus Verilog 13.0は、パック次元のx・z・realの境界、パック次元の単一サイズ、アンパックのrealのサイズという、規格に違反する境界とサイズを受け付ける（7.4.1、7.4.2）。`ch7/test_illegal_packed_array_range_x_bound`、`ch7/test_illegal_packed_array_range_z_bound`、`ch7/test_illegal_packed_array_range_real_bound`、`ch7/test_illegal_packed_array_range_inner_single_size`、`ch7/test_illegal_unpacked_size_real`
- Icarus Verilog 13.0は、時間制御のないalways手続きをエラボレーションで拒否する。9.2.2.1はデッドロックになると述べるだけで、規格違反とはしていない。`ch9/test_always_without_timing_control_never_advances_time`
- Icarus Verilog 13.0は、longintとして負のサイズをnew[]に与えると、7.5.1のエラーではなく、捕まえられないC++の例外で止まる。`ch7/test_dynamic_array_new_size_longint_negative_error`
- Verilator 5.054は、同じ呼出しをエラーなしで実行する（サイズの下位32ビットを使っているとみられる）。`ch7/test_dynamic_array_new_size_longint_negative_error`
- Verilator 5.054は、昇順のベクタで第1の境界が下位のビットを指す部分選択を、警告だけで受け付ける（11.5.1）。`ch11/test_illegal_part_select_reversed_bounds_ascending`
- Verilator 5.054は、automatic変数やキューの要素を読む連続代入を受け付ける（6.21）。`ch6/test_illegal_continuous_assign_reads_automatic_variable`、`ch6/test_illegal_continuous_assign_reads_queue_element`
- Verilator 5.054は、いくつかの静的なプロセスに同じ`process::self()`のハンドルを返し、always_combには再実行のたびに別のハンドルを返す（9.5）。`ch9/test_process_thread_kinds_and_final_process`
- Verilator 5.054は、always_combから呼ぶtaskの中身を感度に含めてDIDNOTCONVERGEで止まる（9.2.2.2.1では含めない）。時間制御のないalways手続きの中の`$finish`の後には、final手続きを実行しない。`ch11/test_static_prefix_of_field_selects`、`ch9/test_always_without_timing_control_never_advances_time`

2026-11-14の、違反する設計でしか示せなかった台帳の行のテスト（6・7・8・13章）は、さらに次の差異を示します（未対応の構文は載せません）。

- Icarus Verilog 13.0は、基底型へのcastで値が変わっても範囲を外れないenumの名前`U12_A`と`S8_A`を拒否する（6.19）。`ch6/test_enum_encoding_value_changed_by_cast`
- Icarus Verilog 13.0は、specparamを名指しする名前によるパラメータ値の指定を受け付ける（6.20.5、23.10.2.2）。`ch6/test_illegal_named_parameter_value_for_specparam`
- Icarus Verilog 13.0は、クラスの外からハンドルを通してprotectedのプロパティを読むことを受け付ける（8.18）。`ch8/test_illegal_protected_member_outside`
- Verilator 5.054は、enumの基底型が`bit [11:0]`のとき、符号付きの`byte`の値の式をゼロ拡張して4040ではなく200にする。同じ値の代入や12ビット型へのcastでは符号拡張する（6.19、6.24.1）。`ch6/test_enum_encoding_value_changed_by_cast`
- Verilator 5.054は、どこからもインスタンス化されず既定値の無いパラメータを持つモジュールをトップレベルのインスタンスとして展開し、パラメータに値が無いとして止まる（6.20.1）。`ch6/test_param_without_default_module_not_top_level`
- Verilator 5.054は、voidのキューのメソッドの呼び出しを値として使う`n = q.delete(0)`を受け付けて実行する（7.10.2.3、13.4.1）。配列のほかのvoidのメソッドの呼び出しを値として使うものは、フロントエンドを通り、生成したC++のコンパイルで初めて失敗する。`ch7/test_illegal_queue_delete_index_result_as_value`、`ch7/test_illegal_queue_delete_all_result_as_value`、`ch7/test_illegal_queue_insert_result_as_value`、`ch7/test_illegal_queue_push_front_result_as_value`、`ch7/test_illegal_queue_push_back_result_as_value`、`ch7/test_illegal_dynamic_array_delete_result_as_value`、`ch7/test_illegal_assoc_delete_index_result_as_value`、`ch7/test_illegal_assoc_delete_all_result_as_value`、`ch7/test_illegal_{reverse,sort,rsort,shuffle}_result_as_value`
- Verilator 5.054は、packed共用体のrandcメンバーを受け付ける（7.3の脚注20）。`ch7/test_illegal_randc_member_in_packed_union`
- Verilator 5.054は、`super`、クラスのハンドル、インタフェースクラスのハンドルを通して読んだ値パラメータを、packed次元の境界として受け付ける（8.15、8.5、8.26.3）。`ch8/test_illegal_super_parameter_in_packed_dimension`、`ch8/test_illegal_handle_parameter_in_packed_dimension`、`ch8/test_illegal_interface_handle_parameter_in_packed_dimension`
- Verilator 5.054は、virtualな実装を継承せずvirtualなしで実装したインタフェースクラスのメソッドを受け付ける（8.26）。インタフェースクラスの間の解決されないパラメータ名の衝突も、2つが別の特殊化から来る場合を含めて受け付ける（8.26.6.2、8.26.6.3）。`ch8/test_illegal_interface_method_implemented_without_virtual`、`ch8/test_illegal_interface_class_parameter_conflict`、`ch8/test_illegal_interface_specializations_parameter_conflict`
- Verilator 5.054は、output仮引数を持つ関数をforceの式で、inout仮引数を持つ関数を連続代入で呼ぶことを受け付ける（13.4）。`ch13/test_illegal_writable_formal_function_in_force`、`ch13/test_illegal_writable_formal_function_in_continuous_assign`

2026-11-14に35・37・38章と附属書Hのために追加したVPIとDPIのテストは、さらに次の差異を示します（ヘッダに無いVPIの定数など、未対応のものは載せません）。

- Icarus Verilog 13.0は、min:typ:maxの値を持つPATHPULSE$を構文エラーにし、`vpi_get_delays`は`mtm_flag`と`pulsere_flag`を無視して`no_of_delays`個の値だけを書く（30.7、38.10）。`ch38/test_vpi_get_delays_flag_layouts`
- Icarus Verilog 13.0は、UDPの表の記号`b`を拒否する（29.3.6）。`ch38/test_vpi_udp_entry_vector_storage`
- Icarus Verilog 13.0は、`vpi_mcd_printf`の書式を`PLI_BYTE8 *`ではなく`const char *`で宣言している（38.28）。`ch38/test_vpi_mcd_printf_signature_format`
- Icarus Verilog 13.0は、`vpiTimeVal`と`vpiStrengthVal`の`cbValueChange`を拒否し、integerとvectorのオブジェクトで`vpiObjTypeVal`を変換せず、その後シグナルで止まる（38.36.1）。`ch38/test_vpi_value_change_callback_every_format`
- Verilator 5.054は、exportしたtaskのCの結果を0か1ではなく不定の値にし、export内のdisableは呼び出し元のブロックを止めず`svIsDisabledState`も設定しない（35.9、H.8.2）。`ch35/test_dpi_export_task_c_result`
- Verilator 5.054は、voidのimportとinout引数を持つimportの`pure`、`int`のopen arrayへの`shortint`の配列の実引数を受け付ける（35.5.2、35.5.6.1）。`ch35/test_illegal_dpi_pure_void_function`、`ch35/test_illegal_dpi_pure_inout_argument`、`ch35/test_illegal_dpi_open_array_element_type`
- Verilator 5.054は、`vpiUserAllocFlag`付きの`vpi_get_value_array`で止まり、`vpiForceFlag`付きの`vpi_put_value`をforceできない信号として止め、`vpi_put_value_array`の`vpiTimeVal`と`vpiPropagateOff`を拒否し、配列のメンバーのcallbackでindexと時刻を0にする（38.16、38.34、38.35、38.36.1）。`ch38/test_vpi_get_value_array_user_buffers`、`ch38/test_vpi_force_release_driver_kinds`、`ch38/test_vpi_force_release_net_part_select`、`ch38/test_vpi_put_value_array_every_format`、`ch38/test_vpi_value_change_array_member_index`

2026-11-14に3〜5・8〜13・16〜22・30・31・33章のために追加したテストは、さらに次の差異を示します（未対応の構文は載せません）。

- Icarus Verilog 13.0は、VPIアプリケーションが登録したシステム関数`$size`で、動的配列とキューの組込みメソッド`size()`を置き換えてしまう（5.13）。`ch5/test_builtin_methods_unaffected_by_pli_systf`
- Icarus Verilog 13.0は、関数の中で関数名と同じ名前の局所変数を宣言することを受け付ける（13.4.1）。`ch13/test_illegal_function_name_redeclared_inside_function`
- Icarus Verilog 13.0は、モジュールパスの`vpi_get_delays`で`mtm_flag`を無視する（38.10）。`ch30/test_specify_path_delay_mintypmax_vpi`
- Verilator 5.054は、actionがモジュールの変数に書くfinalの遅延アサーションを受け付ける（4.4.2.9、16.4）。`ch4/test_illegal_final_deferred_action_writes_variable`
- Verilator 5.054は、手続き的連続代入の`assign`を一度だけの代入として扱い、変数が右辺に従わない（10.6.1）。`ch10/test_equals_token_assignment_contexts`
- Verilator 5.054は、ネット型と大きさが同じ`wire [3:0]`と`wire signed [3:0]`のaliasを拒否する（10.11）。`ch10/test_alias_names_keep_own_declarations`
- Verilator 5.054は、モジュールのtaskとインタフェースクラスのメソッドに付けたdynamic override specifierの`:initial`と、明示的にimportした関数と同じ名前の変数の宣言を受け付ける（13.3、13.4.1）。`ch13/test_illegal_dynamic_override_specifier_on_module_task`、`ch13/test_illegal_dynamic_override_specifier_in_interface_class`、`ch13/test_illegal_function_name_redeclared_in_importing_scope`
- Verilator 5.054は、19.5が許すクラスの定数をbinの値に使うことを拒否する。`ch19/test_illegal_cg_constant_of_other_class`、`ch19/test_illegal_cg_constant_set_after_new`、`ch19/test_illegal_cg_constant_set_with_new_in_loop`、`ch19/test_illegal_cg_constant_set_with_new_in_fork`
- Verilator 5.054は、表示のタスクの`%z`で21.2.1.1と違うバイトを書き、`$dumpports;`と`$dumpports();`を構文エラーにする（21.7.3.1）。`ch21/test_unformatted_u_z_in_display_and_scan_tasks`、`ch21/test_evcd_dumpports_bare_call_defaults`、`ch21/test_evcd_dumpports_empty_parentheses_defaults`

2026-11-15に、同じ日に書き直した台帳の行（3〜5・8〜10・13・16〜22・30・35章）のために追加したテストは、さらに次の差異を示します（未対応の構文は載せません）。

- Icarus Verilog 13.0とVerilator 5.054は、always_combが直接または呼んだ関数の中で書く変数を、initialの手続きが書くことを受け付ける（9.2.2.2）。`ch9/test_illegal_always_comb_target_written_by_initial`、`ch9/test_illegal_always_comb_function_target_written_by_initial`
- Icarus Verilog 13.0とVerilator 5.054は、単位が-15より小さいか2より大きい`$timeformat`と、seedがreal型の変数の`$random`を受け付ける（20.4.3、20.14.1）。Icarus Verilog 13.0は、リテラルのseedを実行中にしか報告しない。`ch20/test_illegal_timeformat_unit_below_range`、`ch20/test_illegal_timeformat_unit_above_range`、`ch20/test_illegal_random_seed_real_variable`、`ch20/test_illegal_random_seed_literal`
- Icarus Verilog 13.0は、マクロの仮引数の並びを既定値の中の`)`で終えてしまう（括弧が対になっていれば22.5.1は許す）。また、マクロの再帰的な使用を報告せずにメモリを使い切る。`ch22/test_macro_self_use_in_actual_and_default`、`ch22/test_illegal_macro_recursion_direct`、`ch22/test_illegal_macro_recursion_indirect`
- Icarus Verilog 13.0は、ベクタの1ビットに宣言したモジュールパスをベクタ全体に当てはめるので、ほかのビットもそのパスの遅延になる（30.4.5）。`ch30/test_specify_parallel_path_bit_to_bit`
- Icarus Verilog 13.0は、変数を宣言する名前のないbeginやforkに、名前のない`vpiBegin`や`vpiFork`ではなく、`vpiNamedBegin`や`vpiNamedFork`の型と生成した名前を与える（9.3.4、37.12）。`ch9/test_unnamed_block_scope_needs_declaration_vpi`
- Verilator 5.054は、モジュールの最初と違う後からの`timeprecision`、サイズ0の基底リテラル、パッケージがコンパイルされる前のその項目への参照（importと`pkg::name`）を受け付ける（3.14.2.2、5.7.1、3.12、26.3）。`ch3/test_illegal_timeprecision_mismatch`、`ch5/test_illegal_based_literal_zero_size`、`ch3/test_illegal_package_import_precedes_package`、`ch3/test_illegal_package_scoped_name_precedes_package`
- Verilator 5.054は、always_latchの中のイベント制御とfork-join、finalの手続きの中のタスクの起動を受け付ける。finalの手続きの中のイベント制御は報告せず、書き出したC++のコードがコンパイルできない（9.2.2.3、9.2.3）。`ch9/test_illegal_always_latch_event_control`、`ch9/test_illegal_always_latch_fork_join`、`ch9/test_illegal_final_procedure_task_enable`、`ch9/test_illegal_final_procedure_event_control`
- Verilator 5.054は、always_combが呼ぶタスクだけが書く変数をほかのプロセスが書いた後に、always_combの入力が変わっていないのにalways_combをもう一度実行する（9.2.2.2.1）。`ch9/test_always_comb_task_target_also_written_elsewhere`
- Verilator 5.054は、`static`の無い`ref`の仮引数への非ブロッキング代入と`force`を受け付ける（13.5.2）。`ch13/test_illegal_ref_formal_nonblocking_target`、`ch13/test_illegal_ref_formal_force_target`
- Verilator 5.054は、randsequenceのコードブロックで初期値付きで宣言した変数で内部エラーになって止まる（18.17）。`ch18/test_randsequence_code_block_scopes`
- Verilator 5.054は、19.7がcovergroupの定義の中でしか許さないoption（`per_instance`、`get_inst_coverage`、`auto_bin_max`、`detect_overlap`、`cross_retain_auto_bins`）への、生成後の手続きの代入を受け付ける。`ch19/test_illegal_cg_per_instance_after_new`、`ch19/test_illegal_cg_get_inst_coverage_procedural`、`ch19/test_illegal_cg_auto_bin_max_procedural`、`ch19/test_illegal_cg_detect_overlap_procedural`、`ch19/test_illegal_cg_cross_retain_auto_bins_procedural`
- Verilator 5.054は、アンパック配列・アンパック構造体・キューの`$countbits`を拒否し（20.9）、動的配列の要素の`$typename`をエラボレーション時の定数として受け付ける（20.6.1）。`ch20/test_countbits_unpacked_aggregates`、`ch20/test_illegal_typename_dynamic_element_constant`

2026-11-15に追加したカバレッジオプションとインスタンス名の20本では、Verilator 5.054のseed 1と73の両方で次の差異を確認しました。

- 定義で名前を指定したインスタンスの`option.name`を空文字列として読み、`set_inst_name`を呼んだ後も空のままです（19.7の表19-1、19.8の表19-5）。`ch19/test_cg_set_inst_name_option_name`
- 表19-2・19-4がその階層で許さず、19.10の暗黙の構造体にも存在しない17個のoption・type_optionメンバーへの代入を、coverpoint・crossの本体で受理します。合法なオプションにも使うCOVERIGN警告を出しますが、意図した違反を拒否した証拠ではありません。テストのoracleは`spec`のみとしています。`gen/ch19/test_gen_cglevel_*`

2026-11-15に追加したゲート強度のテストでは、Verilator 5.054のseed 1と73の両方で次の差異を再現しました。

- nand・or・xnor・xorの非対称な`(weak0, pull1)`と`(supply1, pull0)`の指定が、指定した強度ではなくstrongとして表示されます（28.3.2）。`gen/ch28/test_gen_gate_strength_{nand,or,xnor,xor}_asymmetric`
- `%v`の`St0`などの略号の後ろに余分な空白が出ます。21.2.1.4は3文字の形式を定めています。既定強度のテストは、strongの略号自体が正しい通常ゲートでもこの差を検出します。`gen/ch28/test_gen_gate_default_strengths_all_types`

2026-11-15に追加した継承予約語のテストでは、Verilator 5.054のseed 1と73の両方で次の差異を再現しました。

- `` `begin_keywords "1800-2012" ``の下で`reg global;`を受理します。22.14.8は22.14.7からこの予約語を継承し、5.6はエスケープなしの識別子としての使用を禁止しています。新規テストは`gen/ch22/test_gen_kw_inherited_1800_2012_global`です。同じ保存実行で既存の`gen/ch22/test_gen_kw_1800_2009_global`の受理も再現しました。どちらにもVerilator 5.054のoracleは登録しません。

2026-11-15に追加したゲート配列の出力幅20本では、Verilator 5.054のseed 1と73の両方で次の差異を再現しました。

- `and`・`xnor`・`not`・`bufif1`・`nmos`の4要素配列に、2ビットまたは5ビットの出力を接続することを、負の添字の両方向で受理します。ランナーの`-Wno-fatal`設定では幅の警告を出して続行します。IEEE 1800-2023 28.3.6は、単一端子の幅（1ビット）でも全要素を満たす幅（4ビット）でもない接続をエラーとします。対象は`gen/ch28/test_gen_primarray_bad_{and,xnor,not,bufif1,nmos}_y_w{2,5}_negative_{up,down}`です。Verilatorのoracleは登録しません。入力・制御端子の同様の幅不一致は拒否します。

2026-11-15に追加した配列要素の参照では、Verilator 5.054のseed 1と73の両方で次の差異を再現しました。

- 動的配列の65 bitの符号付き・符号なし要素について、タスク内の最初の参照経由の書込みが、呼出し側の`live`表示に反映されません。IEEE 1800-2023の13.5.2は即時の反映を要求します。別要素を更新する対照を含め、動的配列の5操作の計10本で発生します。例：`gen/ch13/test_gen_array_ref_dynamic_write_other_w65_signed`、`gen/ch13/test_gen_array_ref_dynamic_write_other_w65_unsigned`。
- 幅1/8/32/33について、拡張コピー・縮小コピー・同値の全体代入で古くなった参照への後続の書込みが、新しい配列を変更します。IEEE 1800-2023の13.5.2は、取り除かれた要素を呼出し先のために存続させ、その後の書込みを呼出し側の新しい格納先へ反映しないよう要求します。これら24本は、上記の動的配列の差異を拡充するものです。例：`gen/ch13/test_gen_array_ref_dynamic_grow_copy_w8_unsigned`、`gen/ch13/test_gen_array_ref_dynamic_shrink_copy_w32_unsigned`、`gen/ch13/test_gen_array_ref_dynamic_equal_assignment_w33_signed`。

2026-11-20に2・7・14・15・23〜29・32・39・40章と附属書A・I・L・M・Nのために追加したテストは、さらに次の差異を示します（未対応の構文は載せません）。

- Verilator 5.054は、平均・自由度・段数が0か負の`$dist_exponential`・`$dist_poisson`・`$dist_chi_square`・`$dist_t`・`$dist_erlang`で、0を返してseedを変えないものの、附属書N.2の各関数が出す警告を出さない。`ch20/test_dist_nonpositive_shape_argument_warns_keeps_seed`
- Verilator 5.054は、トリガの直後に始めた`wait (!e.triggered || go)`を、関係のない変数だけが変わる時刻に解放する。`triggered`が時間の区切りで1から0に戻ったことで、待ちの式を評価し直しているとみられる（15.5.3）。eventの代入は未対応なので、それを除いた写しで確かめました。`ch15/test_named_event_alias_queue_and_triggered_wait`
- Verilator 5.054は、clockingの入力スキューに、時間の単位がなく値が整数でない`#1.5`を受け付ける（14.3）。`ch14/test_illegal_clocking_skew_real_constant`
- Verilator 5.054は、`mailbox #(string)`の`put`と`try_put`にint型の変数を渡すことを受け付ける（15.4.9）。`get`・`try_get`・`peek`・`try_peek`の型の不一致は拒否する。`ch15/test_illegal_mailbox_param_put_int_into_string`、`ch15/test_illegal_mailbox_param_try_put_int_into_string`
- Verilator 5.054は、bindの対象の名前がインスタンス名にもモジュール名にも当たるとき、インスタンスではなくそのモジュールのインスタンスに束縛する（23.11）。`ch23/test_bind_instance_name_over_module_name_and_placements`
- Verilator 5.054は、modportの識別子だけの`export`を、一致するprototypeがないとして拒否する（25.7）。書き換えた写しでは、接続先のモジュールで定義したtaskの本体の名前を、モジュールではなくinterfaceのスコープで探して止まる（25.7.2）。`ch25/test_modport_import_export_prototypes_clocking_and_named_port`
- Verilator 5.054は、2つのwildcard importがどちらも宣言する名前への、修飾のない参照を受け付ける（26.5、表26-1）。`ch26/test_illegal_two_wildcard_imports_ambiguous_reference`
- Verilator 5.054は、範囲のないspecparamを64ビットとして扱い、1ビットの値を`%b`で64桁に表示する（6.20.5）。`ch6/test_specparam_select_in_specparam_constant`
- Icarus Verilog 13.0は、ループと条件のgenerateブロックの中に直接書いた`generate`〜`endgenerate`を受け付ける（27.3）。packageの中の領域は拒否する。`ch27/test_illegal_generate_region_in_loop_block`、`ch27/test_illegal_generate_region_in_conditional_block`
- Icarus Verilog 13.0は、`$dist_*`の警告を標準出力に書く。規格は警告の文言も出力先も決めないので、`ch20/test_dist_nonpositive_shape_argument_warns_keeps_seed`は、警告の行を含むIcarus用の期待出力（`:expected_stdout_icarus:`）を持ちます。値・seed・警告の数は規格どおりです。

<a id="bitvector-queries-20261119"></a>

## 広幅のビット集計関数（2026-11-19）

IEEE 1800-2023の20.9は引数のビット列全体を集計し、13.4.1は関数呼出しの値に宣言した返り値型を与えます。`test_gen_bitquery_function_w33`・`_w65`・`_w129`で、Icarus Verilog 13.0は、初期化済みの2値の関数結果を直接渡すと個数を誤ったり、ゼロを返す関数結果に未知ビットがあると判定したりします。同じ値をパック変数へ格納してから数える対照は期待値に一致します。反転後の1の個数は28・59・121で、ゼロを返す関数は1の個数も未知ビットもゼロです。差が出る項目や値は実行ごとに変わることがあります。

Verilator 5.054はseed 1と73、kirimasim 0.1.1 `441dddbd0fcd`は、3本すべての期待出力に一致しました。この3本のoracleは`verilator@5.054`で、`iverilog@13.0`は付けていません。この生成器の残り45本はIcarus 13.0で一致します。4値の30本は2値のVerilatorでは`known`となり、Verilatorのoracleは登録していません。[保存記録](../coverage/README.md)と[生成器](../generators/bitvector_queries.py)を参照してください。

<a id="array-shape-queries-20261119"></a>

## 配列形状の照会（2026-11-19）

IEEE 1800-2023の20.7は実行時の次元式を許し、typedef展開後のアンパック次元をパック次元より先に数え、範囲外の次元には32ビット全体が未知の整数を返すよう定めます。`test_gen_array_shape_*`の60本は、正常な次元、省略した次元、生きているデータの対照を含みます。参照値は宣言の境界対と明示したコンテナ操作から求め、独立した担当が規格と照合しました。シミュレータ出力から期待値を決めていません。

- Icarus Verilog 13.0は60本とも一致しません。`typedef`と`constant`の型名への照会を拒否します。可変の次元式を含むプログラムはコンパイルできますが、最初の観測より前に実行時の配列照会の引数診断で停止します。分離した`dynamic_bits`・`queue_bits`は実行でき、空のコンテナのビット数を1と表示しますが、20.6.2の期待値は0です。[代表例のコンパイル・実行診断](../coverage/qualification/array-shape-20261119-icarus-diagnostics.json)には入力指紋と私有パスを除いた抜粋を保存しています。
- Verilator 5.054は、`packed`・`mixed`・`typedef`・`singleton`・`constant`の30本がseed1と73で一致し、この30本だけに`verilator@5.054`を登録しています。`dynamic`・`queue`の12本は、空の状態の次元2に対してパック要素の境界`[-3:W-4]`ではなく外側のコンテナの境界を返します。`invalid`の6本は次元0の照会に未知の整数ではなく既知のゼロを返し、4値の観測が必要です。実行時のコンテナ全体への`$bits`12本は明示的な未対応診断で拒否されます。各理由は保存記録に残し、これら30本へVerilatorのoracleを登録していません。

20.6.2は現在の式のビット列の長さを測り、6.24.3はビット列型の要素からなる動的配列・キューを含めます。このため分離した動的配列の各段階は0・3W・5W・W・0ビット、キューは0・W・2W・W・0ビットです。動的サイズの型名は引数にしていません。実装が未対応でも参照値は変更しません。[証跡](../coverage/README.md)と[生成器](../generators/array_shape_queries.py)を参照してください。要求対応を増やさない回帰の追加です。

<a id="stream-boundaries-20261119a"></a>

## ストリーミング代入の境界（2026-11-19）

`test_gen_stream_boundary_*`の96本は63/64/65・127/128/129ビットと両方向を組み合わせます。IEEE 1800-2023の11.4.14は幅の広いパック先へ右側のゼロを補い、11.4.14.3は展開をパックの逆変換とし、入力が長ければ最上位側の必要部分を消費するよう定めます。型で指定する区画幅、省略時の1ビット、入れ子、集約型の順は11.4.14.1～11.4.14.2と6.24.3に従います。期待値は規格から独立に導出し、シミュレータから写していません。

- Icarus Verilog 13.0は96本ともストリーミング構文を拒否し、oracleを登録していません。
- Verilator 5.054はseed 1と73で61本が一致します。2値のパディング・配列・入れ子・型指定、右向きの展開の全件、および左向きの`unpack_split_w127`が該当し、この集合だけへ`verilator@5.054`を登録しています。
- 左向き`unpack_split`の残る5本は5ビットの区画に端数があり、逆置換の参照と異なります。左向き`unpack_drop`も、9ビット長い入力から最上位側だけを消費する6本すべてで代入先の値が異なります。余る入力ビットとすべての代入先を観測し、差を受け入れるために期待値を変えていません。
- `pad_logic`・`record`の24本はX/Zを観測し、2値のVerilatorではknownとして記録します。Verilatorのoracleは登録せず、各4値プログラム内に既知値の段階も残しています。

kirimasim 0.1.1 `441dddbd0fcd`は保存した4回とも全96本が成功しました。[実行記録](../coverage/README.md)、[有限の観測検査](../coverage/qualification/stream-boundaries-20261119a.json)、[生成器](../generators/stream_boundaries.py)に範囲と観測点を残しています。新しい要求対応を加えない回帰で、照合のmetadataはAIのままです。

<a id="packed-lanes-20261119b"></a>

## 入れ子のパック配列の添字（2026-11-19）

192本の`test_gen_packed_lane_*`は、内側の範囲`[-5:W-6]`・`[W-6:-5]`を、0始まりの`[0:W-1]`・`[W-1:0]`と対にしています。6種類の幅と外側の両方向`[-1:1]`・`[1:-1]`を組み合わせます。IEEE 1800-2023 7.4.1・7.4.5では、選択後のパック語も残りの次元の宣言範囲を持ちます。11.5.1の部分書き込みはその語の範囲で切られ、隣の語のビットは書き込み先になりません。10.4.1ではブロッキング代入前に右辺値を求めます。11.7・11.8は符号付きの配列全体と、符号なしの選択語・部分選択を区別します。期待する全体値は宣言した座標から求め、処理系の出力を使っていません。

- Icarus Verilog 13.0はこれらに一致しません。実行時の`row`を使う読み出しなど、入れ子の選択で外側のパック添字に定数式を要求する診断が出ます。Icarusのoracleは登録していません。
- Verilator 5.054はseed 1と73で2値の`bits`・`window`・`signatures`全144本が一致しました。この144本だけに`verilator@5.054`を付けています。`boundary`48本はX/Zを観測するため、2値の実行ではknownとし、Verilatorのoracleを付けていません。
- kirimasim 0.1.1 `441dddbd0fcd`は保存した4回とも50 pass・142件の出力不一致でした。内側の添字をずらした元の組は2 pass・94 fail、同じ処理の0始まり対照は48 pass・48 failです。対照は内側降順で全件一致し、昇順で全件差が出ます。添字範囲と方向への依存を絞り込めますが、本体の実装原因や版間の退行が確定したとは述べていません。

全体値と選択語を観測し、隣接データ、重なるコピーの順序、符号の対照、一部が範囲外の書き込み、無効添字の後の復帰を残しています。規格から求めた期待値は変更していません。[保存証跡](../coverage/README.md)と[生成器](../generators/packed_lanes.py)にはケースごとの理由とhashがあります。[有限の変異検査](../coverage/qualification/packed-lanes-20261119b.json)の範囲は、成功する0始まり・内側降順・65ビットの対照8本だけです。AIによる照合で、新しい要求対応は加えていません。

<a id="division-boundaries-20261119c"></a>

## 実行時の広い除算と剰余（2026-11-19）

72本の`test_gen_division_boundary_*`は、63～257ビットの9種類の幅で、幅と符号が同じオペランドを使います。IEEE 1800-2023 11.4.3では整数の商を0方向へ切り捨て、0でない剰余は被除数の符号を持ちます。幅と型の規則に従い、符号付き最小値を−1で割る場合も宣言幅の結果ビットを残します。11.4.1では複合代入の左辺式を一度だけ評価します。作成側の参照は数学的な符号付き・符号なし整数を使い、独立したソース評価でも全出力を照合しています。保存した`+nonce=1`は実行時の依存を与える引数で、同じ実行の再現に必要です。

- Icarus Verilog 13.0は63本が一致します。符号付き`compound`9本では、正の被除数と負の除数の組で、配列要素へ複合代入した商が符号付きの直接計算と異なります。保存した最初の差はphase 3です。他の形式と符号なしの複合代入は一致し、この63本に`iverilog@13.0`を登録しています。
- Verilator 5.054はseed 1と73で71本が一致しました。符号付き複合代入9本も一致し、この9本へ`verilator@5.054`を登録しています。`extreme_signed_w64`だけは最小値÷−1の商が、保持すべき64ビットの最小値パターンではなく0になります。このケースはIcarusとkirimasimが一致し、Verilatorのoracleを付けていません。
- kirimasim 0.1.1 `441dddbd0fcd`は保存した4回とも全72本が一致しました。各複合代入は添字関数の評価1回、隣の要素の不変、直接計算との一致を観測しています。

性能を主張する測定ではなく、要求対応を増やさない正しさの回帰テストです。[保存証跡](../coverage/README.md)、[有限の変異検査](../coverage/qualification/division-boundaries-20261119c.json)、[生成器](../generators/division_boundaries.py)に範囲を残しています。実装差に合わせて期待値は変えておらず、規格の照合はAIです。

<a id="fourstate-boundaries-20261119d"></a>

## 4値と格納語の境界（2026-11-19）

54本の`test_gen_fourstate_boundary_*`は、63～257ビットの9種類の幅で、格納語の境界周辺にX/Zを置きます。11.4.5～11.4.11の文字単位の真理値表から期待値を求め、独立レビューは作成側の計算関数を取り込まずに実ソースを評価しています。全入力、既知データの対照、演算前と演算後の2値変換を観測します。シフト量は自己決定の65ビットで、bit 32が既知の1なら幅を超えるシフト、どこか1ビットでも未知なら結果全体がXになります。算術右シフトは符号付きオペランドの最上位ビットを使い、X/Zの符号埋めも残します。

- Icarus Verilog 13.0は`truth`・`bitwise`・`reduction`・`compare`・`shift`の45本が一致し、この45本だけに`iverilog@13.0`を登録しています。
- `merge`9本は、曖昧なベクトル条件と、同じ位置にZを持つ両分岐を含みます。Table 11-20はZ/ZをXへ併合しますが、保存したIcarusの実行ではZが残ります。各ケースに偽の条件、未知ビットと既知の1を持つ真の条件、既知の分岐値、最後の2値変換の対照もあります。期待値は規格のXを保ち、この9本はspecのみです。
- Verilator 5.054はseed 1と73で4値の全54本をknownと記録します。いずれのoracleにも使っていません。X/Zの処理を省略した2値の実行では、同じ観測内容を照合できません。
- kirimasim 0.1.1 `441dddbd0fcd`は保存した4回とも全54本が一致しました。Z/Z併合の参照値と、シフト量の全ビットを調べる対照も含みます。

[保存証跡](../coverage/README.md)、[生成器](../generators/fourstate_boundaries.py)、[有限の検査](../coverage/qualification/fourstate-boundaries-20261119d.json)に正確な範囲とhashがあります。規格の照合はAIのままで、新しい要求対応は加えていません。

<a id="arithmetic-context-20261119e"></a>

## 実行時の広い演算と計算幅（2026-11-19）

90本の`test_gen_arithmetic_context_*`は、演算時の幅と保存後の型変換を区別します。11.6・11.8.2に従い、倍幅の変数へ直接代入する式は、文脈依存のオペランドにもその幅を伝えます。狭い語へ一度保存して失った上位ビットは、後の拡張では戻りません。型変換はまず自身の幅を与え、1要素の連結は中の式が自己決定の狭い幅で、結果は符号なしです。11.8.1ではオペランドから符号を求め、代入先の符号は式の符号を変えません。明示した`$signed`・`$unsigned`の対照は、ビットを保ちながら解釈を変えます（11.7）。

例えば符号なしの`0 - 1`を2Wビットへ直接代入すると、2Wビット全体が1になります。一度Wビットの符号なし語へ保存してから拡張すると、上位Wビットは0です。符号が異なるオペランドの乗算は、直接の倍幅演算前に両方を符号なしとして扱います。後の符号付き語への保存は別の処理です。全観測は完全な2進値を使い、ホスト整数幅の10進変換に依存していません。

Icarus Verilog 13.0、seed 1と73のVerilator 5.054、4回のkirimasim 0.1.1 `441dddbd0fcd`は全ケースに一致しました。固定版oracleにはIcarusの一致90本だけを登録しています。この有限の一致から、未実行の範囲に差がないとは推定していません。独立AIレビューは作成側の整数演算とは別に、文脈の伝播と型変換・連結の境界を明示した式の構文木を使っています。[保存証跡](../coverage/README.md)、[有限の検査](../coverage/qualification/arithmetic-context-20261119e.json)、[生成器](../generators/arithmetic_context.py)に範囲を残し、要求対応は追加していません。

<a id="power-boundaries-20261119f"></a>

## 実行時の整数べき乗の境界（2026-11-19）

72本の`test_gen_power_boundary_*`は11.4.3・Table 11-4に従います。整数の指数が負の場合、底が0・1・符号付きの−1以外なら0です。底が0ならX、1なら1で、符号付きの−1なら指数の奇偶で決まります。指数は独立した65ビットで、bit 32・63・64が1の入力を含みます。指数の幅と符号は底の符号を変えず、倍幅の代入先から幅を受け取りません。2Wビットでの直接計算と、Wビットへ保存した値の後の拡張を、上位語も含めて別々に観測します。

- Icarus Verilog 13.0は`positive`・`wide_exp`・`unknown`の54本が一致し、この54本だけに`iverilog@13.0`を登録しています。`negative`18本の最初の差は0の−1乗で、11.4.3が要求する全Xではなく0が狭い結果に残ります。全入力と明示した符号付き指数を観測し、符号なしの巨大な正の指数とは区別しています。差に合わせて期待値を変えていません。
- Verilator 5.054はseed 1と73で、2値の正の指数・広い指数36本が一致しました。4値の負の指数・未知値36本はknownとし、Verilatorのoracleを付けていません。
- kirimasim 0.1.1 `441dddbd0fcd`は保存した4回とも全件が一致しました。実行時引数は既知の最下位ビットだけを変え、他のX/Zは保ちます。未知の底を使う組は、正の指数または明示した未知の指数だけとし、未知の底の0乗という別の論点は含めていません。

[保存証跡](../coverage/README.md)、[有限の検査](../coverage/qualification/power-boundaries-20261119f.json)、[生成器](../generators/power_boundaries.py)に範囲とhashを残しています。独立したAIレビューで、新しい要求対応はありません。人のレビューや性能測定ではありません。

<a id="wide-scan-20261119g"></a>

## 広い数値文字列と同等な文字列更新（2026-11-19）

180本の`test_gen_wide_scan_*`は21.3.4.3、21.2.1の整形、6.16.1/2の文字列添字、6.11.2の2値変換に従います。元の`putc`90本と添字代入90本は、`+digit=1`で同じ末尾文字を変えます。数値の入力文字列は整形の出力と独立して用意します。入力、読取値、別のbit代入先、整形文字列、往復、不正入力時の保持値、戻り値を全て観測します。`%16h:%h`では2代入の成功と最初の代入後の書式不一致を分け、フィールド幅が代入先の幅とは独立に消費文字数を制限することを確認します。

- Icarus Verilog 13.0は36 pass・144 knownです。元の90本は全て`putc`未実装の診断で止まります。添字代入の10進とフィールド幅の対照36本は一致し、2進・16進・8進の対照54本はX/Zをbitへ読み取る結果が異なります。必要な変換を期待値に維持し、一致36本だけに`iverilog@13.0`を登録します。
- Verilator 5.054はseed 1と73で各20 pass・160 knownです。各更新方法で一致するのは、符号付き・符号なしの32/33ビット10進と32/33/64ビットのフィールド幅の対照です。残る組には4値の差、64ビットを超えた不正入力時の保持値の変化、符号付き64ビットの長い10進数の差があります。保存した出力の差であり、共通の根本原因を特定したものではありません。一致した元の2値10本にoracleを登録し、添字代入の一致組にはIcarusを登録しています。4値にはVerilatorを登録しません。
- kirimasim 0.1.1 `441dddbd0fcd`は4回とも180本が一致します。指紋は実際のソース・期待ファイル・引数・アダプターの版を識別します。未検査の書式や任意の数値文字列まで保証するものではありません。

独立AIレビューは別々に封印した二組の5,688期待行を確認しています。追加した添字代入の導出前には元のモデルを既に見ていますが、処理系の出力値から導出していません。[有限の検査](../coverage/qualification/wide-scan-20261119g.json)は符号付き65/257ビットの成功対照20本と、コンパイル・正常終了した破壊例40本です。全入力の証明や人によるレビューではありません。処理系の差を隠す期待値変更と要求対応の追加はありません。

<a id="nba-boundaries-20261119h"></a>

## 広いNBAの値・添字の保存と書込み順（2026-11-19）

192本の`test_gen_nba_boundary_*`は10.4.2、4.6、4.4.2.2/4のActive/NBA領域、9.4.5の代入内遅延、部分選択・配列・変換の関連規定に従います。1つの逐次initial処理がmoduleの静的な固定サイズの代入先を更新し、自動変数の代入先、並行する書込み、評価順の競合を含みません。更新を予約し、入力と位置を変えてから、保持した旧値と更新後の値を観測します。`<= #1`では次の時刻のActiveでもその時刻のNBA更新前で、即時・遅延の両方がさらに1時刻後には完了します。

語全体と固定配列は、符号付きWビットをW+5へ拡張してから最後にbit/logicへ変換します。第2段階では同じ語へ順序の明らかな2回の書込みがあります。部分選択と重なりは3Wビットの領域でW・2Wの境界をまたぎ、17ビット中12ビットの重なりから予約順を確認し、選択外の全ビットを保ちます。配列では未更新の要素と予約時点の要素添字を観測します。`+nonce=1`は既知の最下位ビットを変え、他のX/Zを消しません。入力全体、変換のブロッキング対照、代入先全体を表示します。

- Icarus Verilog 13.0は192本全てが一致し、全件に固定版oracleを登録します。
- Verilator 5.054はseed 1と73で各192 knownです。代入先がbitでも第2段階でX/Zの入力を観測します。2値だけのプログラムとして比較できず、Verilatorのoracleは登録しません。この記録から2値の非ブロッキング代入全般が未対応とは判断しません。
- kirimasim 0.1.1 `441dddbd0fcd`は4回とも192本が一致します。記載した有限の予約と代入先の検査であり、任意の並行実行や動的な参照の寿命まで検査するものではありません。

独立AIレビューは期待ファイルや作成モデルを見る前に5,280期待行を導出しました。[有限の検査](../coverage/qualification/nba-boundaries-20261119h.json)は65/513ビットの成功対照32本と、コンパイル・正常終了した予約時機・値の破壊例64本です。全入力の証明や人による独立レビューではありません。従来の期待値・要求対応・保留・baselineは不変です。

<a id="memory-file-boundaries-20261119k"></a>

## 256/512ビット境界をまたぐ型付きメモリファイル（2026-11-19）

138本の`test_gen_memory_file_boundary_*`は、既存の型付きメモリファイルの作成・参照処理を6つの大きな幅と、明示して固定した23通りの構成へ展開します。元の有限モデルと要求対応は増やしません。添字2:6の書出し元から明示した部分を、異なる添字のガード付き配列へ両方向で読み込みます。書出し後に元の全語を変え、処理系が書いたファイルと、独立したリテラルの正規入力の両方を読みます。入力、格納後の値、読込先、未更新領域、アドレス指定子の数を全て観測します。書出しファイルの整形・コメント配置・英字の大小は固定しません。enumの静的キャストは6.19.4に従い値の列挙範囲を動的に検査せず、bitへの格納時にX/Zを変換します。主な根拠は21.5と21.4で、21.5.3は非パック配列の書出しにアドレス指定子を禁止します。

独立したソース検査で、私有の旧v2のアドレス検査器に、ブロックコメントを開く`*`と本文先頭の`/`を重ねて終了記号として扱う問題が見つかりました。合法な`/*/ @ inside a valid block comment */`の`@`はコメント内です。新しい拡張側だけに、開始直後を区別する状態を加え、正規入力の全段階にこの合法な形式を入れています。独立した解釈と別のコメント検査を合法な2,870例で照合しました。138期待ファイルは不変で、従来の共通作成処理と公開済みテストも変更していません。元の作成処理全体を修正済みとするものではありません。

- Icarus Verilog 13.0は通常語90本が一致します。enumの48本は、明示キャストを使っていてもコンパイルで止まり、保存した診断には明示キャストを要求するものがあります。この48本はspecのみで、Icarusのoracleを付けません。
- Verilator 5.054は両seedで各138 knownです。Zを含む42本は配列要素へのtristateの未対応診断でビルドが止まり、他の96本は実行に進んで`canonical.mem`の構文エラーが最初の差になります。255ビットの通常語で、本文先頭がスラッシュの合法なコメントだけを通常の合法なコメントに変える対照では、通常形は一致し、スラッシュ先頭形は拒否されます。入力形式による差を切り分けたもので、内部の実装原因を特定したものではありません。合法な入力と期待値を維持し、Verilatorのoracleは付けません。
- kirimasim 0.1.1 `a6222f0656d4`は4回とも138本が一致し、合法なコメントと正規・書出し両方の入力を確認しています。動的配列・連想配列、多次元の順序、任意のファイル文字列、読込み時の幅変更まで検査する構成ではありません。

独立AIレビューは修正したv3の12,654行を期待ファイルや作成モデルを見る前に導出し、旧v2の封印前の問題と修正履歴を保持しています。[有限の検査](../coverage/qualification/memory-file-boundaries-20261119k.json)は257/513ビットの全23構成で、成功対照46本と、コメントの重なり・読込語の消失を起こす、コンパイル・正常終了した変異92本です。各実行のメモリファイルは別の作業フォルダに作ります。全入力の証明や人による独立レビューではなく、処理系を通すための期待値変更はありません。

<a id="negative-power-controls-20261119l"></a>

## 整数の負乗の短い対照（2026-11-19）

16本の`test_gen_negative_power_*`は、自作のランダム入力で見つかった条件を短い固定テストに残します。11.4.3の表11-4により、負の整数指数に対して底ゼロはX、一は一、符号付きマイナス一は指数の奇偶に従い、その他の整数の底はゼロです。指数は独立した符号付き3/8/32/65ビットで、マイナス一・二・三、符号付きの下限と隣の値を使い、小幅で重なる値を除きます。実行時の`+nonce=1`から底を作り、指数の1ビットを変えます。入力全体、自然幅の結果、直接2W+1ビットへ計算した結果、保存後の拡張、bitへの変換、式の幅を表示します。この構成では各形式の数値が一致することが多く、広い文脈の区別を検査したとは主張しません。

Icarus Verilog 13.0は16本とも実行に進み、最初の差が`p0_narrow`です。底が一・マイナス一では規定の単位値に対してゼロ、符号なし三では`00`に対して`11`、ゼロではXに対して既知のゼロになります。これは観測した差で、内部原因の特定ではありません。Icarusのoracleは付けません。Verilator 5.054はseed 1・73で既知値12本が一致し、ゼロの4本はXを要する箇所で最初に異なるためspecのみです。kirimasim 0.1.1 `a6222f0656d4`は4回とも16本が一致します。処理系の出力に合わせて期待値を変えていません。

独立AIは、以前の広いべき乗モデルを知っていたことを記録したうえで、期待ファイルや作成ヘルパーを見る前にソースから564行を導出しました。[有限の検査](../coverage/qualification/negative-power-controls-20261119l.json)は成功対照16本と、直接の結果・bitへの保存を壊す、コンパイル・正常終了する変異32本です。私有の初回の検査呼出しは必要な引数を落として対照に失敗しており、その記録を保管しています。呼出しを実際のメタデータの引数に直し、ソース・期待値は変えていません。有限の検査とAIレビューであり、全入力の証明や人のレビューではありません。有限モデルの行・要求対応・保留・baselineは不変です。

<a id="wide-values-20261119m"></a>

## 256/512ビット境界の条件演算と比較の値（2026-11-19）

312本の`test_gen_wide_conditional_*`・`test_gen_wide_comparison_*`は既存の規格モデルを6つの幅へ広げます。条件演算は両分岐の全入力、共同の符号、W-1/W/W+1の格納先、bit/logicへの変換を観測します。既知の条件は分岐を選び、X/Zの条件は切り詰めの前に表11-20で拡張済みの分岐をマージします。比較は関係・論理等価・ケース等価・ワイルドカードの全10演算子について既知と未知の構成を1通りずつ使い、4組の入力、幅・符号の違い、符号なし1ビットの直接結果、7ビットへの拡張、bitへの変換、式の自然幅を表示します。ワイルドカードの未知入力は右辺のZで、左辺が未知の場合や全ての相互作用を網羅したとは主張しません。従来の有限モデルと行・要求対応は固定したままです。

Icarus Verilog 13.0は300本が一致します。他の12本は、曖昧なX/Zの条件と同じZを含む両分岐をlogicへ格納する条件演算で、表11-20のXに対してZを保持します。期待値は変えていません。Verilator 5.054は両seedで各120 pass・192 knownです。ワイルドカード24本は4値型で宣言した変数を右辺に使うためビルドで止まり、実際の入力が既知値だけの12本も含みます。残る168 knownは、X/Zの入力・結果の表示が必要な箇所で異なります。一致120本のうち96本が既知値の指定、24本は保守的に4値の指定を維持しており、偶然の一致から4値のoracleは付けません。一致300本は既にIcarusのoracleを持つため、Verilatorのトークンは追加しません。kirimasim 0.1.1 `a6222f0656d4`は4回とも312本が一致します。観測した入力・出力の差で、内部の実装原因の特定ではありません。

独立AIは、従来の規格モデルを知っていたことを記録し、期待ファイルや作成ヘルパーを見る前に入力全体と格納時の変換を含む1,344行を導出しました。[有限の検査](../coverage/qualification/wide-values-20261119m.json)は257/513ビットの全52構成で、成功対照104本と、条件演算の上位・下位結果ビット、比較の直接結果・bitへの保存を壊す、コンパイル・正常終了する変異208本です。この有限の観測検査は全ての意味的な誤りの検出の証明ではなく、AIレビューは人によるレビューではありません。要求対応・分母・保留・baselineは不変です。

<a id="constant-power-20261119n"></a>

## 型付き定数と実行時の整数の負乗（2026-11-19）

16本の`test_gen_constant_negative_power_*`は、従来の短い実行時のテストと、型を明示した`localparam`の底・指数、自然幅・直接・保存後・bit変換の結果を対にします。IEEE 1800-2023の11.2.1と6.20.2/4が定数式を許し、表11-4・11.4.3と11.6/11.8は両方の経路に適用されます。それぞれを数学的な期待値で検査してから、入力と結果の6項目をXも含むケース等価で照合するため、両者が同じ誤答である場合にも一致だけで通りません。底ゼロ・一・符号付きマイナス一・符号なし三、符号付き3/8/32/65ビットの指数の境界という短い範囲に限ります。EW65の実行時リテラルは等価な64+1ビットの連結へ整形するため、従来の実行時のソースと全バイトが同じとは主張しません。公開済みの全テストは変更していません。

Icarus Verilog 13.0はテスト全体では16 knownです。追加の全出力の観測では、型付き定数の結果304箇所は規格と一致し、実行時の結果247箇所は異なり57箇所は一致し、対にしたケース等価の76行はすべて異なります。底・指数・幅の表示は全て一致します。同等の入力で定数と実行時の経路に差が出ることを示し、内部の実装原因を特定したものではありません。一部の観測が一致しても、失敗するプログラムにIcarusのoracleは付けません。Verilator 5.054は両初期化seedで既知値12本が一致し、ゼロの4本は実行時のXが必要な出力で最初に異なります。既知値12本だけにそのトークンを付けます。kirimasim 0.1.1 `a6222f0656d4`は4回とも16本が一致します。

独立AIは従来のべき乗モデルを知っていたことを記録し、新しい期待値や作成処理を見る前に実際の定数宣言と実行時の文から1,172行を導出しました。等価の照合より前に、両方の値を別々に計算しています。[有限の検査](../coverage/qualification/constant-power-20261119n.json)は成功対照16本と、定数・実行時の直接の結果を別々に壊す、コンパイル・正常終了する変異32本です。Icarusの追加の観測も実際のソース・期待値・バイナリ・出力・各観測のハッシュを保管します。有限の検査と独立AIレビューであり、人のレビュー、全ての文脈の区別、実数の指数の検査ではありません。処理系に合わせて期待値を変えず、有限モデルの行・要求対応も不変です。

<a id="wide-shifts-20261119p"></a>

## 256/512ビット境界の実行時のシフト入力（2026-11-19）

192本の`test_gen_wide_shift_*`は、既存の位置によるシフトの参照処理を、固定した32構成と6つの幅へ展開します。各幅で`<<`・`>>`・`<<<`・`>>>`のそれぞれが0・1・W-1・W・W+1・X・Zのシフト量を持ちます。選んだ符号、W-1/W/W+1の格納先、bit/logic変換で、シフト前の拡張・切り詰め・最終格納を確認します。算術右シフトの補充は符号付き入力のX/Zの符号ビットを保ちます。符号なし32ビットのシフト量は自己決定され、結果の符号を変えません。`+nonce=1`は最初にゼロにした既知の中央入力ビットを一へ変え、入力・結果の全体と`$bits`でその依存を観測します。処理系内部の評価方法は指定しません。従来の有限モデルの行・要求対応を広げず、全ての相互作用の網羅ともしていません。

Icarus Verilog 13.0は192本すべてが一致し、そのoracleを登録します。Verilator 5.054は初期化seed1/73で既知値120本が一致し、4値の72本はX/Zの入力・結果を全て表示する箇所で差が残ります。Verilatorのトークンは付けません。kirimasim 0.1.1 `a6222f0656d4`は4回とも192本が一致します。処理系に合わせた期待値の変更はありません。

独立AIは期待ファイルや新しい作成処理を見る前に、実際の文と一次資料11.4.10・11.6・11.8・6.11.2・20.6.2・21.6から768行を導出しました。別のビット列による検査でも、実行時の中央ビットの依存と文脈の幅でのシフト192件、格納前に全Xとなる未知シフト量48件、算術右シフトでX/Zを補充する12件を確認しています。その後の作成処理の構成一覧の整形でも、192組のSV・期待値は全バイト不変です。[有限の検査](../coverage/qualification/wide-shifts-20261119p.json)は257/513ビットの全32構成で、実際のメタデータの引数を使う成功対照64本と、結果ビットを壊すコンパイル・正常終了する変異128本です。有限の観測検査とAIレビューであり、全ての意味的な誤りの検出や人のレビューではありません。負の符号付きシフト量、異なるシフト量の幅、任意の入力模様、全ての文脈の組合せはこの拡張の範囲外です。

<a id="wide-casts-20261119q"></a>

## 算術と格納の前の広い明示的な型変換（2026-11-19）

180本の`test_gen_wide_cast_*`は既存の6.24.1の作成・参照処理を、固定した30構成と6つの幅へ展開します。幅の変換は元の符号を、符号の変換は幅を維持し、型付きの符号なしbit/logicへの変換は先に指定した型の途中結果を作ります。typed bitは後続の符号付き2ビットの正の一の加算より前にX/Zをゼロへ変え、最終のbitへの格納は加算の後で変換します。W-1/W/W+1の途中とW+2の格納先について、入力・途中・最終の全ビットと`$bits`を別々に表示します。実行時引数で最初にゼロにした既知の中央入力ビットを一へ戻します。元の有限モデル・選択行・要求対応は不変で、選んだ構成で全ての文脈を証明したとはしません。

Icarus Verilog 13.0は180本が一致し、そのoracleを付けます。Verilator 5.054は初期化seed1/73で既知値60本が一致します。4値の120本はX/Zの入力全体を表示する箇所で差が残り、後のtyped bit変換で結果が既知となる場合も4値の指定を維持します。最終変換の一致からVerilatorのトークンを付けません。kirimasim 0.1.1 `a6222f0656d4`は4回とも180本が一致し、期待値は全て規格から導いたままです。

独立AIは期待ファイル・新しい作成処理・元の型変換のヘルパーを見る前に、実際の文から900行を導出して封印しました。別のソースだけを使うビット列・桁上がりの計算でも、型変換180件、加算90件、加算なし90件、narrow36・same108・wide36、早い段階のX/Zの変換と外側の符号を照合しています。30構成は明示した有限の組合せ74通りを含みますが、要求対応を増やしていません。[有限の検査](../coverage/qualification/wide-casts-20261119q.json)は257/513ビットの全構成で、成功対照60本とコンパイル・正常終了する変異120本です。一方は入力の表示と最終値の計算の後、途中の型変換を表示する前に中央の既知ビットを変え、その独立した観測を確かめます。他方は最終の結果ビットを変えます。有限の観測検査とAIレビューであり、人のレビューや全ての意味的な誤りの検出ではありません。実数・enum・動的・ストリームの型変換、任意の入れ子の式はこの拡張の範囲外です。

<a id="wide-forces-20261119r"></a>

## 広い値に対するforceとrelease（2026-11-19）

108本の`test_gen_wide_force_*`は既存のforceの実行順序と時刻ごとの参照処理を6つの幅へ展開します。各幅18構成で、変数・継続代入される変数・手続き的な継続代入・ネット・ガード付きネット部分・wired-orを扱います。定数・信号に追従する式・X/Zの強制を、ドライバや信号の変更とreleaseの前後で観測します。blocking/nonblockingの更新と、直接・task・階層参照の呼出しを含みます。4ビットの模様は右揃えでWビットまで繰り返し、W+4ビットの部分ネットはWビットの強制範囲の両端に2ビットずつガードを残します。問合せでは個数・未知値の有無・幅だけでなく全ビットも表示し、個数が同じでも強制位置の違いを見落とさないようにします。従来の有限の行・要求対応は変えません。

Icarus Verilog 13.0は96本が一致し、knownの12本は全てコンパイル時の失敗です。内訳は、継続代入される変数へのtask経由の強制6本が変数の継続ドライバとして拒否され、ネット部分への信号に追従する強制6本がバックエンドの部分選択へのforceの制限で拒否されます。実行結果のreleaseの差や内部原因を断定した記録ではなく、実際のビルド失敗の観測です。Verilator 5.054はseed1/73で既知値72本が一致し、4値36本は各seedでknown（ビルド失敗24本・実行後の出力差12本）です。kirimasim 0.1.1 `a6222f0656d4`は4回とも108本が一致します。oracleはIcarusが96本、既知値のネット部分6本がVerilator、4値の継続代入変数/task6本はspecだけです。規格から導いた期待値は変更しません。

独立AIは期待ファイルと作成・参照処理を見る前に、Active/NBAの解釈と別のビット単位の計算で816行を導出しました。この実行順序ではActive領域の待ち行列をFIFO/LIFOどちらで処理しても観測は同じです。全値624行と個数・未知値・幅192行で6種類の対象を扱い、ガード付き部分18本も含みます。[有限の検査](../coverage/qualification/wide-forces-20261119r.json)は257/513ビットの全構成を実行し、成功対照36本とコンパイル・正常終了する変異72本を確認します。一方は強制する値をゼロにし、他方はrelease後の最後のドライバ更新の値をゼロにします。有限の観測検査とAIレビューであり、人のレビューや全ての誤りの検出ではありません。変数の部分選択・強度・ユーザー定義nettype・forceの重なりはこの拡張の範囲外です。

<a id="wide-constant-calls-20261119s"></a>

## 広い定数関数と実行時の入力のコピー（2026-11-19）

36本の`test_gen_wide_constant_call_*`は、既存の仮引数の作成・参照処理を、6つの幅・2通りの符号・module/package/staticなclassへ拡張します。定数として評価する入れ子の関数は宣言済みの`FIXED_ARG` parameterだけを実引数とし、外側の定数呼出しはリテラルを使います。実行時のラッパーと直接の関数には、中央のビットが実行時引数に依存する変数全体を渡します。関数は入力の自分のコピーを変更し、宣言された符号で算術右シフトし、宣言された幅の値を返します。入力の呼出し前後・直接の関数の全値と十進数・定数／実行時のラッパーそれぞれの期待値・直接の定数対照2つ・宣言された幅3つを観測します。入れ子の定数呼出しに実行時のローカル変数を渡しません。

Icarus Verilog 13.0はmodule/packageの24本が一致し、class形式の12本は構文の診断でコンパイル時に拒否します。実行出力の差や内部原因の推測ではなく、ビルド失敗として記録します。Verilator 5.054はseed1/73で36本、kirimasim 0.1.1 `a6222f0656d4`は4回とも36本が一致します。oracleはIcarus24本・class形式のVerilator12本です。全て既知値で、4値の関数の動作を確認したとはしません。

独立AIは実際の文から720行を導出し、期待値・新しい作成処理・元のヘルパーを見る前に封印しました。別の整数による解釈でも、型付きlocalparam252個・関数の戻り値の計算792件・ローカルな入力コピーの変更504件・実行時入力の依存と呼出し元の値の保持144件・十進数360個・宣言された幅108件を照合します。[有限の検査](../coverage/qualification/wide-constant-calls-20261119s.json)は257/513ビットの6つのscope/符号を実行し、成功対照12本とコンパイル・正常終了する変異48本です。定数parameter・実行時のラッパーの戻り値・直接の関数の戻り値・呼出し後の元の入力を別々に壊します。有限の観測検査とAIレビューであり、全ての意味的な誤りの検出や人のレビューではありません。入力以外の定数仮引数・任意の再帰・4値の関数は範囲外です。過去のヘルパー・テストは不変です。

<a id="wide-runtime-aliases-20261119u"></a>

## 広い値での即時の別名参照と復帰時のコピー（2026-11-19）

36本の`test_gen_wide_runtime_alias_*`は、通常の実行時の関数で型が完全に同じ自動変数を使います。output/inout/refの変更可能な仮引数と、別のrefの観測用仮引数に同じ変数を渡します。変更可能な側を書き換え、復帰する前に別のrefから読むと、output/inoutの変更はコピーで戻るまでローカルにとどまり、refの変更は即座に別名参照にも見えます。inputの対照は自分のコピーだけを変更します。観測用refはconst指定せず、その仮引数自体への代入も行いません。既知値4組を`+nonce=1`に依存させ、before/inside/after/戻り値の全ビット・inputの対照・外側の呼出し元の保持・語／4語のpackedな型／フィールドの幅・符号付き十進数を確認します。入力以外の仮引数を持つ関数は定数呼出しに使いません。従来のヘルパー・テストは不変です。

Icarus Verilog 13.0は36本全てコンパイル時に拒否します。Verilator 5.054はseed1/73で36本、kirimasim 0.1.1 `a6222f0656d4`は4回とも36本が一致します。採用するoracleは全て修正後に実行したVerilatorの一致から付けます。既知値のケースであり、4値の別名参照を確認したとはしません。

レビューの記録には却下した非公開の草案も残します。補助引用の11.4.7は、実行時引数の有無の表示で使う比較の11.4.5へ直しました。さらに、仮引数名`inside`は附属書Bの予約語であり、元のv1/v2の36本は全て不正でした。最初のAIによる合法性の判定を明示的に取り下げ、不正なソースのコンパイル結果をシミュレータの不具合や機能の非対応の証拠として扱いません。現行v3は仮引数の宣言と代入先を`during_call`へ変えるだけで、期待値の全バイトを維持します。独立した2通りの計算を修正後の実際のソースへ適用して648行を再計算しましたが、以前の期待値・モデルを知った後の確認であり、新たなソース先行の導出とはしません。最初の数値の導出・誤った草案・不正な試行は非公開で保全し、固定スイートには合法なソースと修正後の新しい実行結果だけを入れます。修正後の確認は復帰前のコピー側96件・即時のref側48件・inputのコピーの保持144件・実行時の依存144件・packedな幅を含みます。独立AIによる確認であり、人のレビューではありません。

[有限の検査](../coverage/qualification/wide-runtime-aliases-20261119u.json)は257/513ビットの6つの渡し方と符号を実行し、成功対照12本と、コンパイル・正常終了する意味的な変異36本を確認します。変更可能な仮引数をrefと復帰時のコピーの間で切り替える、inputの対照をinoutにする、補数の代わりに編集した値を返す、の3種類です。合法な実行可能ソースのまま全て不一致となります。有限の変更で別名参照や実行順序全体を証明したとはしません。staticな寿命・古くなった動的配列の参照・異なる型の実引数・4値・任意の入れ子の呼出しは範囲外です。

<a id="wide-format-roundtrips-20261119v"></a>

## 広い数値の文字列と読み取りの観測（2026-11-19）

36本の`test_gen_wide_format_roundtrip_*`は、実行時に依存する既知値4組を`%0b`・`%0h`・`%0d`で文字列にし、同じ幅の符号あり／なしの値へ読み取ります。入力全ビット・最小幅の文字列と長さ・読み取った全ビット・代入個数・元の入力の保持を別々の期待値で確認します。読み取り先は最初に全ビットを一にし、ゼロの読み取りでも書き残しを見つけます。16進は明示的に`tolower()`を使い、英字の大文字／小文字そのものは範囲外とします。往復の両端が同じだけで合格とせず、途中も検証します。ファイル入出力と4値は含みません。

最初の合法な非公開の版は全ての書式を小文字化したため、Icarus 13.0は数値変換に到達する前にメソッドを拒否しました。採用する版は16進のソースを全て維持し、数字と任意の負号だけの2進・10進で恒等変換となる小文字化と未使用の引用だけを外します。504行の期待値は不変です。最初のソース先行の導出と合法な試行も非公開で保持します。独立した両方法で修正後も再計算しましたが、以前の期待値・モデルを知った後の確認であり、新たなソース先行の導出とはしません。

修正後の新しい実行ではIcarusは2進・10進24本が一致し、16進12本は`tolower`が使えずビルドに失敗します。Verilator 5.054はseed1/73で2進・16進24本が一致し、10進12本は実行後の読み取り値に出力差が残ります。この差を非対応の除外に置き換えたり、Verilatorのoracleを付けたりしません。kirimasim 0.1.1 `a6222f0656d4`は4回とも36本が一致します。oracleはIcarus24本・16進のVerilator12本で、処理系へ合わせた期待値の変更はありません。

独立AIは以前の十進数・scanfの知識を明記したうえで、元の期待値・新しい作成処理・元のヘルパーを見る前にソースだけの2通りの方法で504行を導出しました。別の桁計算でも負の十進文字列16件・最小幅のゼロ36件・実行時の依存144件と、文字列／長さ／変換個数／入力の保持を確認します。[有限の検査](../coverage/qualification/wide-format-roundtrips-20261119v.json)は257/513ビットの6つの符号と基数を実行し、成功対照12本とコンパイル・正常終了する変異36本です。書式化へ渡す値だけを補数にする、読み取り先の中央ビットを反転する、変換個数をゼロにする、の3種類を検出します。有限の検査とAIレビューであり、人のレビューや全ての書式・入力の証明ではありません。

<a id="packed-read-controls-20261119w"></a>

## パック配列の読み取りとリテラル・実行時・平坦な対照（2026-11-19）

96本の`test_gen_packed_read_control_*`は、既存のパック配列の書込みの回帰から読み取りだけを分けます。実行時に依存する平坦な値を3行の符号付き2次元パック配列へコピーし、全ての読み取りの前後で平坦な値と配列の全値を表示します。宣言した各行を、リテラルの座標・実行時の座標・別計算の固定／実行時の平坦な座標で観測します。行だけのプログラムでは2つ目の添字を使わず、別のビットのプログラムでは異なる行の左・中央・右の位置を確認します。実行時の添字も確認済みの`+nonce=1`に依存します。2次元それぞれの向きと内側の起点-5/0を扱い、全て既知値で意図した添字は範囲内です。初期化後の要素への書込みはありません。

Icarus Verilog 13.0は行だけの48本が一致し、ビットの48本はコンパイル時に拒否します。Verilator 5.054はseed1/73で全96本が一致します。kirimasim 0.1.1 `a6222f0656d4`は行48本と、内側の起点ゼロかつ降順のビット12本が一致し、他のビット36本は4回とも出力差が残ります。要素を書かないプログラムでの差を失敗として残し、非対応の除外へ置き換えません。oracleはIcarusの行48本・Verilatorのビット48本です。読取り専用の対照は観測される条件を絞りますが、内部実装の原因を断定するものではありません。

独立AIは以前のBのヘルパーと概念の知識を明記したうえで、期待値・新しい作成処理・Bankヘルパーを見る前に、実際のSVから1,728行を導出し封印しました。物理オフセットと整数の方法、宣言順のビット列の方法の2通りで全期待値が一致します。値の依存96件・実行時の添字の依存720件・読み取り1,152件・全値の前後384件・幅の問合せ288件を確認し、従来のBankヘルパーとテストは不変です。[有限の検査](../coverage/qualification/packed-read-controls-20261119w.json)は257/513ビットの16構成全てにVerilatorを使い、成功対照32本と、リテラル／実行時の別々の読み取りの観測を補数にする、コンパイル・正常終了する変更64本を確認します。既存アダプターの実際のコンパイラ・実行・正規化を別々に記録し、全て終了値ゼロを要求します。入力と期待値・実行ファイル・実行処理・実際の`+nonce=1`も確認します。作成処理への合成の故障注入は実際の観測とは別に扱います。有限の検査とAIレビューであり、人のレビューや全ての入力の証明ではありません。本体の失敗は7件のスイート記録に全て残します。

### 既存のパック配列の別組での再確認

[補足の入力組](../coverage/qualification/packed-lanes-a622-recheck-20261119w.json)は、既存192本の`test_gen_packed_lane_*`を`a6222f0656d4`で4回実行した記録を、そのまま保存したものです。各50pass・実行後の出力差142件で、384個のソース／期待値の全ファイルは元のBの証明と一致し、合格する集合も以前の`441dddbd`の4回と同じです。不変な入力には元の導出3,456行と封印した証明を再利用し、新しい入力／実行処理の768件の照合と現行の実行ファイルを独立に確認しました。新しいテスト・判定・要求対応はゼロで、新規96本とその記録7件とは分けます。生のパスとログは非公開とし、4件の現行の記録は全ての不合格を維持します。修正済みや内部原因を確認したという記録ではありません。

<a id="wide-format-fields-20261119y"></a>

## 正の数値表示幅（2026-11-19）

72本の`test_gen_wide_format_field_*`は、既知値の往復の作成処理をそのまま使い、255/256/257・511/512/513ビット・符号2種類・2進／16進／10進を扱います。モジュールの名前・正の表示幅3またはW+2・明示するメタデータ・規格の埋めの期待値だけを変えます。正の幅は最小幅なので、大きな数値を切り捨てず拡張し、小さい10進の文字列は空白、2進・16進はゼロで左を埋めます。nonce=1に依存する実行時の入力・入力と読み取り値の全ビット・変換個数・元の入力の保持・両変数の幅を表示します。正確な文字列と長さを別に観測し、読み取れたことだけで書式化を合格としません。小文字化は16進だけで、X/Z・ファイル・浮動小数点は範囲外です。

Icarus Verilog 13.0は10進24本が一致し、2進24本の実行後の出力差と、`tolower()`が使えない16進24本のビルド失敗を残します。Verilator 5.054は初期化seed1・73で各2進／16進48本が一致し、10進24本は各回、読み取りの実行後の差としてknownに残ります。kirimasim 0.1.1 `a6222f0656d4`は4回とも72本全て一致します。oracleはIcarus24本・Verilator48本です。不一致の段階と理由を残し、処理系へ合わせた期待値や本体の動作の変更はありません。

独立AIは2通りの実際のソースの計算を、それぞれ現在の期待値・新しい作成処理を読む前に封印しました。以前のVの作成処理・構文解析の知識は明記します。1,008行の期待値は全て一致します。埋めを行う186件（10進の空白66件、2進・16進のゼロ120件）・最小幅3を超える拡張102件・正確にW+2文字になる144件を観測します。宣言位置576件を予約語248語と照合しました。AIレビューであり、人のレビューや全書式の網羅ではありません。

[有限の検査](../coverage/qualification/wide-format-fields-20261119y.json)は257/513ビット・符号・基数・表示幅を扱う成功対照24本です。小さい表示幅では書式化する引数を変え、広い表示幅では幅を一つ増やす変更と、読み取った中央のビットの反転・変換個数のゼロ化で、コンパイル・正常終了する変異72本を検出します。有限の確認で全ての意味的な誤りを証明したとはしません。過去の入力・保護した台帳6件・以前の履歴・baseline・保留・分母は不変で、要求対応の追加はありません。

<a id="wide-bitvector-queries-20261119z"></a>

## 256・512ビット付近のビット問い合わせ（2026-11-19）

48本の`test_gen_wide_bitquery_*`は、従来の`bitvector_queries.make_case`の8形式をそのまま255/256/257・511/512/513ビットで使います。既知値18本・4値が必要な30本です。昇順のパック値・個数が異なるX/Z・上位／中央／下位の連続書き込み・onehotと未知値の判定とbitへの変換・符号付き関数の全結果・タグを含む構造体全体・重複した広い可変制御値・定数の問い合わせで決まる型の幅を扱い、全形式で戻り値の幅も別に確認します。既知値の入力は下位の一の集まり・最上位の一・間のゼロの区画を持ち、全区画に一があるとか全入力を網羅するとはしません。従来の作成処理・ヘルパー・過去の期待値は不変です。

Icarus Verilog 13.0は48本全て一致します。kirimasim 0.1.1 `a6222f0656d4`は4回とも48本全て一致します。Verilator 5.054は初期化seed1/73で各18本の既知値が一致し、known30本は可変制御値6本のビルド失敗・24本の実行後の出力差です。今回の明示した標準アダプターは4値も含む48本全てのコンパイルを試みます。ランダム比較器が行うコンパイル前のX/Z除外とは区別し、失敗したビルドを実行の成功としません。oracleは全48本Icarusで、処理系の出力から期待値を作りません。

2通りの独立したソースの計算を、現在の期待値・新しい作成処理を読む前に封印し、276行を導出しました。文字列のビット列の解釈と、別々の一・X・Zの整数の面の解釈を使います。問い合わせ564件・評価しない幅の問い合わせ252件・選択したビットへの書き込み144件・自動関数66回・パック構造体への書き込み30件と、宣言位置264件の予約語248語との照合を確認します。以前の問い合わせの処理・構文解析の知識は明記します。引き継いだ説明6件は新しい幅で全区画に一があると言い過ぎていたため、元の試作・導出・指摘を非公開で保管し、本文だけ直しました。全てのモジュール本体と期待値は不変です。修正後の同一性の確認は以前の期待値・処理を知った後で、新たなソース先行の導出とはしません。AIレビューであり、人のレビューではありません。

[有限の検査](../coverage/qualification/wide-bitvector-queries-20261119z.json)は257/513ビットの8形式で成功対照16本と、コンパイル・正常終了する変異32本です。個数・制御・判定・定数の問い合わせ値を変える変更と、別に表示する個数の問い合わせの戻り値の幅の変更を検出します。有限の観測で全ての意味的な誤りを証明したとはしません。過去の入力・保護した台帳・以前の履歴・baseline・保留・分母は不変で、要求対応を追加しません。

<a id="wide-array-shapes-20261119ab"></a>

## 広い配列の次元と動的な要素数（2026-11-19）

60本の`test_gen_wide_array_shape_*`は従来の`array_shape_queries`の10形式を255/256/257・511/512/513ビットでそのまま使い、モジュールの名前だけ変えます。パック／混在配列・入れ子のtypedef・単一要素の境界・定数の問い合わせで決める幅・合法な範囲外の次元の問い合わせと、動的配列／キューの要素数や形状の変化を扱います。実行時の`$bits`は別の12本です。固定の問い合わせは型を調べ、要素の値を評価しません。動的な格納先では生成・拡縮・push・pop後の先頭要素と次元・要素数を観測します。拡張先の既定ゼロの末尾やpopの戻り値はモデルで扱いますが表示しないため、一般の要素内容・既定の末尾・全ての次元数や形状を網羅したとはしません。

Icarus Verilog 13.0はこの組に一致がありません。[別の診断](../coverage/qualification/wide-array-shapes-diagnostics-20261119ab.json)で、**ビルド失敗12件・vvpの実行失敗36件（終了コード1、ERROR診断、期待出力なし）・実行時の`$bits`の出力不一致12件（終了コード0）**を分けました。呼び出した正規化48回は全て終了コード0です。標準の記録は元のknownの理由を維持し、「最初の行がない」という説明だけを正常な実行の値の差と解釈しません。ソースと期待値は不変です。

Verilator 5.054は初期化seed1/73で各30本の固定形状が一致します。実行時bits12本のビルド失敗と、範囲外の次元で必要なXの6本・動的な要素のパック形状12本の実行後の差を残します。今回は4値の問い合わせも明示的に試み、ランダム比較器のコンパイル前のX/Z除外とは区別します。kirimasim 0.1.1 `a6222f0656d4`は4回とも48本が一致し、実行時`$bits`の12本を明示的な非対応と返します。別の診断12コマンドで、本体の非対応エラーと終了コード2を確認しました。これは呼び出したコマンドであり、成功したシミュレーションではありません。標準KI CLIは全60本を扱って各回終了コード1となり、非対応の入力も維持します。oracleは**Verilator30本・specだけ30本・Icarus0本**です。未実装の操作も規格からの期待値を維持し、失敗や非対応をoracleの成功にしません。

独立した2通りの実際のソースの計算で、現在の期待値・新しい作成処理・元のヘルパーを読む前に**714行**を封印しました。以前の配列の問い合わせの知識は明記します。宣言と文の解釈、別の入れ子の型・要素数・整数の格納先の解釈が全て一致します。形状の問い合わせ2,466件・ループ120回・評価しない戻り値の幅144件・実行時bits60件・生成36回・push24回・pop12回・delete24回・先頭の読み取り72件・完全な32ビットXの結果108件を確認し、宣言位置348件を予約語248語と照合しました。空の動的配列／キューのincrementは-1です。AIレビューであり、人のレビューではありません。

[有限の検査](../coverage/qualification/wide-array-shapes-20261119ab.json)は**成功対照16本・コンパイルして正常終了する変異32本**です。257/513ビットで固定の6形式と動的配列／キューの形状を扱い、固定では要素数の観測か別に表示する戻り値の幅、動的な格納先では空の要素数か先頭要素の表示を壊します。明示的な非対応の実行時bits12本は全ての正式な記録に残し、この成功対照の範囲とは分けます。有限の検査で全ての意味的な誤りを証明したとはしません。過去の入力・保護した台帳6件・以前の履歴・baseline・保留・分母は不変で、要求対応を追加しません。

[別の既存入力の再確認](../coverage/qualification/early-fixed-a622-recheck-20261119ab.json)では、以前のストリーム・除算・4値演算・算術・べき乗・読み取り・NBAの756本を、同じ固定Releaseの`a6222f0656d4`で実行し、**4回とも756本全てpass**でした。ソースと期待値1,512ファイルは不変です。以前の`441dddbd0fcd`の記録と元の規格に基づくAI導出の記録を保管し、新しい導出・判定・本数・要求対応を増やすとはしません。入力のハッシュと版だけを現在の組として照合します。パック配列192本は[以前の読み取りの範囲](#packed-read-controls-20261119w)で別に再確認済みです。追加の3,024件は、**新しい60本の正式な420件**とは別です。診断でコンパイラの生成した実装ソースは読んでいません。

Checkの文書ジョブは、既存のunittestの探索コマンドへ`-v`を加えます。停止した簡素なログには個別の検査の進捗がなく、別の1,602件のCIは従来の任意FSTの9件を除いて1,720.717秒で完了しました。完了した検査名を記録して、次に停止した場合の場所を絞れるようにします。検査・判定・除外の規則・固定のランナー・引き継いだ60分の上限・他のジョブは変えず、以前の停止の機材側の原因を特定したとはしません。

<a id="typed-lhs-pattern-conditions-20261120"></a>

## 型付き左辺assignment patternの条件（Verilator 5.054）

5.054は、10.9が禁じる4設計を受け付けます。bit-stream型でない`real`メンバー、位置指定でないキー、代入互換だが幅が違うintegralメンバー、代入互換だが幅が違うintegral右辺です。対象は`ch10/test_illegal_typed_lhs_pattern_real_member_not_bitstream`、`ch10/test_illegal_typed_lhs_pattern_integral_pair_keys`、`ch10/test_illegal_typed_lhs_pattern_integral_member_width_only`、`ch10/test_illegal_typed_lhs_pattern_rhs_width_only`です。seed 1・73の両方で受理するため、oracleは`spec`のままです。合法化した対照と独立の規格導出で、違反する条件を分離しました。型なしの左辺構文はこの版では未対応で、意味上の比較には使いません。

<a id="covergroup-distribute-first-20261120"></a>

## covergroupのfilterと分配順序（Verilator 5.054）

`ch19/test_cg_with_construction_freezes_filter`は、`ceiling=5`で2つのcovergroupを構築し、その後2へ変えます。19.5.1.1 B011では、filterは構築時に評価されます。0〜5を2個のbinへ分けるとき、filterを先に適用すると`{0,1}`と`{2,3,4}`に、`distribute_first`では`{0,1,2}`と`{3,4}`になります。そのため2、1の順に採取した後の期待値は`filter=100 distribute=50`です。Verilator 5.054はseed 1・73とも`filter=100 distribute=100`を出します。期待値50と`:oracle: spec`を維持します。この観測は分配順序の差を示すもので、内部実装の原因や、構築時の値の捕捉にも別の誤りがあることを確定するものではありません。

<a id="sv2023-thin-features-20261121"></a>

## 1800-2023で加わった機能（Verilator 5.054）

2026-11-21に1800-2023で加わった機能のために追加したテスト（[1800-2023で加わった機能のテスト](sv2023-features.md)を参照。保存した実行は[seed 1](../coverage/results/sv2023-thin-20261121-verilator5.054-seed1.json)と[seed 73](../coverage/results/sv2023-thin-20261121-verilator5.054-seed73.json)）は、次の差異を示します（未対応の構文は載せません）。

- `$timeunit`と`$timeprecision`の引数にインタフェースのインスタンスを与えると、呼び出すモジュールの値を返す（20.4.1）。引数のない`$timeprecision`がシミュレーションの精度を返す差異（20.4.1の行）も残る。`ch20/test_timeunit_package_interface_program_nested`、`ch20/test_timeunit_timescale_precedence`
- `type enum`で制限した型パラメータの既定値に`int`を書いた設計を受け付ける（6.20.3）。`ch6/test_illegal_enum_restricted_type_parameter_default_int`
- 中間のクラスで`:extends :final`にした制約を、さらに下のクラスで置き換える設計を受け付ける（18.5.2）。`ch18/test_illegal_constraint_final_replacement_replaced`

<a id="requirement-gaps-20261121"></a>

## テストのない要求の補充（2026-11-21）

2026-11-21にテストのない要求のために追加したテスト（保存した実行は[Icarus Verilog 13.0](../coverage/results/reqgap7-20261121-icarus13.json)と、Verilator 5.054の[seed 1](../coverage/results/reqgap7-20261121-verilator5.054-seed1.json)・[seed 73](../coverage/results/reqgap7-20261121-verilator5.054-seed73.json)）は、次の差異を示します（未対応の構文は載せません）。

- Icarus Verilog 13.0は、変数への手続き的assignとforceの右辺を一度しか評価せず、後でオペランドが変わっても代入先を更新しない（4.9.2）。`ch4/test_procedural_continuous_assign_force_track_operands`
- Icarus Verilog 13.0は、動的な型を返す関数の呼出しを囲む`$bits`と、動的配列の`$bits`をlocalparamの値にする設計を受け付ける（20.6.2）。`ch20/test_illegal_bits_encloses_queue_returning_call`、`ch20/test_illegal_bits_dynamic_array_in_localparam`
- Verilator 5.054は、`$changing_gclk`で、式の値が変わる刻みの変化を1つ見落とす（16.9.4）。`ch16/test_changing_gclk_sampled_expression_value`
- Verilator 5.054は、3つのファイルに同時に有効にした`$fmonitor`のうち、最後に呼んだものの行しか書かない（21.3.2）。`ch21/test_fmonitor_radix_variants_simultaneous`

<a id="singleton-product-constraint"></a>

## 制約内の符号付き1要素配列の積（Verilator 5.054）

seed 1・73の両方で、`ch18/test_product_constraint_signed_singleton`の最初の`randomize()`は0を返し、動的配列は空のままです。サイズ制約は1で、符号付き4ビットの要素は−8を取れます。1要素の積はその要素に`int'(item) - 1`を適用した値なので、目標値の−9を満たす解があります（18.5.7.2、7.12.3）。[テスト](../tests/ch18/test_product_constraint_signed_singleton.sv) · [期待出力](../tests/ch18/test_product_constraint_signed_singleton.expected)

<a id="package-imports-across-functions"></a>

## 兄弟関数からのパッケージ import（Verilator 5.054）

最初の関数はモジュールのワイルドカード import から `token` を取り込み、局所宣言した `spare` を読みます。兄弟関数が読む値は同じ `token`（11）と明示的に import した `spare`（23）です。Verilator は seed 1・73 の両方で `first=1103 sibling=1113` を表示し、兄弟関数で最初のパッケージの `spare`（13）を読みました。また、関数内で参照済みの `token` と衝突する明示的な import を受理しました。Icarus Verilog 13.0 は `first=1103 sibling=1123` を表示し、衝突も診断しました。[正常系](../tests/ch26/test_package_wildcard_binding_across_functions.sv)・[衝突する import](../tests/ch26/test_illegal_package_explicit_import_after_nested_reference.sv)

<a id="waveforms-read-with-wellen-2026-12-01"></a>

## wellen で読み戻す波形（2026-12-01）

[波形のテスト](wave-tests-20261201.ja.md)は、VCD と FST のダンプを wellen で読み戻します。その[Icarus Verilog 13.0](../coverage/wave/wave-20261201-icarus13.json)と[Verilator 5.054](../coverage/wave/wave-20261201-verilator5.054.json)での実行は、次の差異を示します（Icarus Verilog 13.0 の `alias` のような未対応の構文は載せません）。

- Icarus Verilog 13.0は、すべてのネットを`wire`と書く。21.7.2.1にはネットの種類ごとにvar typeがあり、21.7.2.3で`wire`と書くのは`uwire`だけである。また、`tri0`と`tri1`のネットをまったくダンプしない。`ch21/test_wave_vcd_var_types_of_net_kinds`
- Icarus Verilog 13.0は、`time`の変数を`time`ではなく大きさ64の`reg`と書く（21.7.2.1）。`ch21/test_wave_vcd_var_type_of_time_variable`

- Verilator 5.054は、VCDのダンプですべての変数を`wire`と書く。21.7.5では`reg`と`integer`になる。また、21.7.5がダンプしない非パック配列を書く（VCDでは1本のベクタ、FSTでは要素を並べたスコープ）。`ch21/test_wave_hierarchy_and_variable_count`、`ch21/test_wave_values_four_state_and_real`、`ch21/test_wave_viewer_sensitive_names`、`ch21/test_wave_alias_nets_share_values`、`ch21/test_wave_vcd_var_types_of_net_kinds`、`ch21/test_wave_vcd_var_type_of_time_variable`
- Verilator 5.054は`$dumpoff`を無視する。xのチェックポイントを書かず、`$dumpon`まで変化をダンプし続ける（21.7.1.3）。`ch21/test_wave_dump_off_on_all_flush_timing`
- Verilator 5.054は`$dumplimit`を無視し、ファイルが上限を超えた後も変化をダンプする（21.7.1.5）。`ch21/test_wave_dump_limit_stops_changes`

<a id="real-negative-zero-20261201"></a>

## realの負のゼロ（2026-12-01）

`ch6/test_real_unary_minus_zero_keeps_sign`で、Icarus Verilog 13.0は、実行時の`-zero`と、real変数の初期化子`-0.0`を正のゼロにします。§6.12はrealにCのdoubleの表現を与え、§11.4.3は単項マイナスがオペランドの符号を反転するとしています。realのパラメータ`-0.0`は符号を保ちます。Verilator 5.054は、seed 1・73の両方で期待どおりの出力でした。[保存した実行](../coverage/results/real-negative-zero-20261201-icarus13.json)

<a id="narrow-function-argument-priority-20261202"></a>

## 制約での狭い関数引数の優先度（Verilator 5.054）

`ch18/test_constraint_function_argument_priority_holds_for_narrow_arguments`で、Verilator 5.054は、seed 1・73の両方で、1・2・4ビットの引数のどの呼び出しも失敗させません。下位の制約を見て`y == 0`を選んでいます。§18.5.11は関数の乱数引数を先に、「下位の制約をまったく考えずに」解くので、`y`は値域全体から引かれ（§18.4.1）、0以外を引いた呼び出しは失敗します。テストは128回のうち32・64・96回以上の失敗を期待します。[テスト](../tests/ch18/test_constraint_function_argument_priority_holds_for_narrow_arguments.sv)

<a id="string-element-methods-20261202"></a>

## 配列の要素と構造体のメンバーへの文字列メソッド（2026-12-02）

`ch6/test_string_methods_on_array_elements_and_structure_members`で、Icarus Verilog 13.0は文字列の配列の要素に対する`putc`を未知のtaskの呼出しとして拒み、Verilator 5.054は同じ呼出しで内部エラー（`AstNode is not of expected type, but instead has type 'ARRAYSEL'`）を出して止まります。§6.16は文字列のメソッドをドット記法で任意の文字列の式に適用でき、§6.16.2の`putc`は受け手の1文字を置き換えます。Icarus Verilog 13.0はアンパック構造体にも未対応です。[テスト](../tests/ch6/test_string_methods_on_array_elements_and_structure_members.sv)

<a id="string-conditional-method-result-20261205"></a>

## 文字列メソッドの結果を取る条件演算子（2026-12-05）

`ch21/test_vcd_vector_net_bits_keep_declared_indices`を書く途中で、Icarus Verilog 13.0は、条件演算子の片方のオペランドが文字列メソッドの結果のとき、内部の表明（`draw_eval_vec4`、`eval_vec4.c`の1360行）で止まりました。例は、`reference`と`name`が`string`型の`name = open < 0 ? reference : reference.substr(0, open - 1);`です。両方のオペランドが`string`なので、演算子はその型の値を返します（§11.4.11、§6.16.8）。テストは代わりに`if`–`else`を使っており、この失敗を示すテストはスイートにありません。差異として数えない観察です。kirimasim 402f217bは同じ文を実行します。

<a id="assertion-control-differences"></a>

## アサーション制御と並行アサーション（2026-12-05）

[アサーション制御のクロス](interaction-verification.md#assertion-control)と、並行アサーションを加えた[アサーションの中のビットベクタ関数](interaction-verification.md#assertion-vector-query)で見つかった差です。
- **Verilator 5.054のKill：** `$assertkill`と`$assertcontrol(5, …)`が、同じタイムスロットで待ち行列に入った`assert #0`と`assert final`の報告を消さず、Offと同じく時刻1の報告を出します。20.11では、Killは待ち行列にある遅延アサーションの報告を消し、それらは成熟しません。選択では[`#0`の1件](../tests/gen/ch20/test_gen_cross_assertctl_kill_task_observed_top_name_queued_fail.sv)と[`final`の1件](../tests/gen/ch20/test_gen_cross_assertctl_kill_all_types_final_child_scope0_queued_pass.sv)です。
- **Verilator 5.054のlevels：** トップのスコープとlevels=1を指定した制御が、子インスタンスのアサーションにも効きます。levelsは21.7.1.2のとおりで、1はそのスコープだけを指します。選択では[PassOffの1件](../tests/gen/ch20/test_gen_cross_assertctl_passoff_task_simple_child_scope1_before_pass.sv)です。
- **全合法行：** `assertion_control@1`の全1,984行では、Verilator 5.054（seed 1）は1,786行が一致します。異なる198行は、因子ごとの行数が、上の2つ（levels=1の制御を子インスタンスに掛ける114行と、Killが報告を消さない84行）から求めた数と一致します。`assertion_vector_query@2`の全510行では253行が一致し、異なる257行のうち180行が`always_comb`の行です。
- **Icarus 13.0：** アサーション制御のシステムタスクを定義せず（`$assertoff() is not defined by any module`）、並行アサーションは`sorry: concurrent_assertion_item not supported`で拒否します。

<a id="verilator-development-specparam-20261205"></a>

## 開発版：specparamを使うパラメータの値を受け付ける（Verilator、2026-12-05）

この節の項目はリリースの差異ではありません。テスト名は、差異一覧のレポートが数えないように、コードブロックに書いています。
[2026-12-05の手動のNightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/47454250154)で、Verilatorの最新の`master`（`5.055 devel rev v5.054-531-gd246a9d5`）は、次の1本で規格違反の設計を受け付けました。前日のNightlyの`v5.054-511-g53f7e427`は拒否していました。

```
ch6/test_illegal_parameter_from_specparam
```

`parameter int P = tDelay + 1;`の`tDelay`はspecparamです。6.20.5では、パラメータにspecparamを含む定数式を代入できません。
`:oracle:`のVerilator 5.052はこの行で拒否します。Nightlyの実行の観察で、ローカルでは再現しておらず、報告もしていません。

<a id="lyra-nightly-20261220"></a>

## Lyra の開発版で新たに不一致になった 7 本

[Lyra の結果が前回そろった実行](https://github.com/kurochan001/kirimasim-tests/actions/runs/50177507455)（`269630710ebb`）と [Nightly 50546960610](https://github.com/kurochan001/kirimasim-tests/actions/runs/50546960610)（`e6606db171b9`）を比べました。以下の 7 本は、ランナーと各テストの入力のハッシュが前回と同じです。手元の x86-64 Linux で同じ版の Lyra をビルドし、GCC 13.3 とスイートのランナーで再実行しました。7 本とも入力のハッシュ、判定、理由が Nightly の成果物と一致し、`lyra check` は通りました。以下の比較にはテストのコピーを使いました。

次の 2 本は前回一致していました。

```
ch13/test_constant_function_call_constant_argument_forms
ch16/test_nonvacuous_if_nonoverlap_instance_disable
```

**定数関数（13.4.3）**　`lyra build` は成功しますが、生成されたプログラムはインスタンス `u5` の行を表示する前に `SIGSEGV` で停止します。`lyra run` の終了コードは 139 です。`cf_util::twice(N + 1)` だけを `2 * (N + 1)` に替えると、期待した 2 行が出ます。次の 1 モジュールでも異常終了します。

```systemverilog
module u #(parameter int N = 5);
  class C; static function int f(int x); return x*2; endfunction endclass
  localparam int K = C::f(N);
  initial $display("%0d", K);
endmodule
```

`C::f(N)` を `C::f(5)` または `2 * N` に替えると、どちらも `10` を表示します。

**空虚でない成功（16.12.18、16.14.8）**　プロパティ `p_gate_q(a, property q)` の本体は `a |-> q` です。`p_gate_q(go, g2 |-> x)` を呼ぶと、シーケンスにプロパティの演算子があるとして、Lyra が `LowerSequenceExpr` の内部エラーを報告します。`go |-> (g2 |-> x)` と直接書くと全行が期待値と一致します。アサーションを 1 つに絞ると、`q` に真偽値を渡す場合は通り、含意式または否定したプロパティを渡すと同じエラーになります。

次の 5 本は前回未対応で、今回は出力が期待値と異なりました。

```
ch16/test_abort_nested_sync_forms
ch16/test_assertion_default_strength_at_end_of_trace
ch16/test_assume_property_defaults_to_weak_at_end_of_trace
ch16/test_cover_property_defaults_to_strong_under_property_negation
ch16/test_cover_property_negated_explicit_strong_runs_no_pass_at_end_of_trace
```

**中止条件の入れ子（16.12.14）**　最初のフェーズのティック 1 で、両方の条件が真としてサンプリングされます。外側の `sync_reject_on` が内側の `accept_on` に優先するため、`n4` の失敗回数は期待値が 1 回ですが、Lyra は 0 回と表示します。全フェーズを通して差はこの 1 か所だけです。両方を同期にしても両方を非同期にしても、このフェーズでは 1 回になります。Lyra の[中止条件の検査](https://github.com/hankhsu1996/lyra/blob/e6606db171b9b569a0adf7780e798944fd8a7863/src/lyra/runtime/attempt_evaluation.cpp#L1328-L1344)はティックの合間に同期条件を読み飛ばすため、内側の条件だけで中止が決まることがあります。

**未完了の試行（16.12.2、16.12.21、F.5.3.2）**　残りの 4 本では、時刻 5 に `start ##[1:$] done` の試行が始まり、次のティックより前の時刻 7 に実行が終わります。スイートは弱い場合の Holds と強い場合の Pending をともに未完了と扱い、`end of run at 7` だけを期待します。Lyra は終了時点までの履歴に対する真偽値（F.5.3.1）で[未完了の試行ごとにアクションを選びます](https://github.com/hankhsu1996/lyra/blob/e6606db171b9b569a0adf7780e798944fd8a7863/src/lyra/runtime/evaluation_attempts.cpp#L348-L364)。遅延を `##1` に固定しても同じ行が加わります。

| テスト（上記の順） | `end of run at 7` の後に出る行 |
|---|---|
| アサーション | `weak completed`、`strong failed` |
| 仮定 | `implicit completed`、`strong assumption failed` |
| 既定の強さのプロパティを否定した cover | `implicit cover matched` |
| strong を明示したプロパティを否定した cover | `strong cover matched` |

<a id="nested-default-162"></a>

## 二次元配列の入れ子の default（10.9、10.9.1）

[#162](https://github.com/kurochan001/kirimasim-tests/issues/162) の[テスト](../tests/ch10/test_nested_default_assignment_pattern.sv)では、`int a[4][4] = '{default: '{default: 7}};` と書きます。外側の default が各 `int` まで再帰し、各ビットに 7 の最下位ビットが入るので、期待値は `a: -1 -1 -1` です。`typedef int row_t[4];` と宣言して内側を `row_t'{default: 7}` と書くと、外側の default が各行に対応し、`a: 7 7 7` になります。

最下位ビットの効果を確かめるため、初期値を 6 に替えて同じ比較をしました。表の各欄には 7 を使った結果と 6 を使った結果を順に示します。いずれも 16 要素すべてが同じ値でした。

| シミュレータ | 型指定なし | 行型を明示 |
|---|---|---|
| kirimasim `ff40ec38f617`、Lyra `e6606db171b9` | −1、0 | 7、6 |
| Verilator 5.052・5.054、Ghost、Icarus Verilog 14.0 devel `eb2f75a2`、Xezim 0.11.8 `5b13f04931ea` | 7、6 | 7、6 |

テスト全体では kirimasim と Lyra が 3 行とも一致しました。Xezim 0.11.8 は `a: 7 7 7` と表示し、`b` と `data` の行は一致しました。
Icarus の欄は配列 `a` だけを切り出した結果です。この版では、`b` のスカラー値の default と、固定長の行を持つ動的配列 `data` が未対応です。Icarus 14.0 devel `ca6b8d376` は `a` と `b` の宣言で構文エラーになりました。

<a id="composition-20261222"></a>

## 2026-12-22 — 除算、行列の既定値、DPI のトークン

[符号なし除算の 2 例](composition.ja.md#division)は元のシードのオペランドをそのまま使います。Icarus Verilog 13.0 では [test_unsigned_divmod_seed_20261221040](../tests/ch11/test_unsigned_divmod_seed_20261221040.sv) の vvp が制限時間の 60 秒を超えました。[test_unsigned_divmod_seed_20261221054](../tests/ch11/test_unsigned_divmod_seed_20261221054.sv) の商の末尾は期待値 `0751d59f503c7766` に対して `0787878787878787` でした。剰余は一致しました。Icarus 14.0 devel `eb2f75a2` と Verilator 5.054 は 2 例の商と剰余がともに一致しました。

次の Verilator 5.054 の結果はシード 1 と 73 の両方で確認しました。

- [test_structure_matrix_member_defaults](../tests/ch7/test_structure_matrix_member_defaults.sv) の 3 セルは、既定値 11、22、23 に対して 0、0、0 でした。[test_associative_matrix_member_missing_update](../tests/ch7/test_associative_matrix_member_missing_update.sv) の最初の増加後は、期待値 12、23、23 に対して 0、1、0 でした。タグはどちらも 7 です（§7.2.2、§7.8.7）。
- [test_pattern_associative_records_array_members](../tests/ch21/test_pattern_associative_records_array_members.sv) と [test_pattern_associative_records_matrix_members](../tests/ch21/test_pattern_associative_records_matrix_members.sv) は `%p` でフィールド名を確認できました。§21.2.1.6 に基づいて調べた有効な列挙名はどちらの組もそろいませんでした。空白と短縮書式 `%0p` の表記は固定していません。
- [test_svdpi_h_mask_expansion_only](../tests/ch35/test_svdpi_h_mask_expansion_only.sv) は `SV_MASK` のトークンの差を検出します。ヘッダーは符号なしの 16 進定数を使っています（H.10.1.2、I.3）。独立した[数値テスト](../tests/ch35/test_svdpi_h_mask_numeric_boundaries.sv)は検査した境界で一致しました。

<a id="target-capture-20261222"></a>

## 2026-12-22 — 入力の変換と書き込み先の確定

ローカル比較で見つかったシード 20300002522 と 20300003545 を、2 値型の入力を取る関数の呼び出しに縮小しました（§6.11.2、§13.5.1）。Icarus Verilog 13.0 と 14.0 devel `eb2f75a2` の [test_byte_formal_after_division](../tests/ch6/test_byte_formal_after_division.sv) では、除数が X/Z を含む場合とゼロの場合に連続代入内の呼び出しで全ビットが X のままです。手続き内で同じ呼び出しをするとゼロになり、商を運ぶワイヤを手続き内の呼び出しに渡したときもゼロです。[test_bit_formal_after_modulus](../tests/ch6/test_bit_formal_after_modulus.sv) でもゼロによる剰余演算で同じ差が出ます。連続代入では X、`always_comb` と手続き内ではゼロになります。前後に既知の入力を与えて出力の固定と区別しています。

Verilator 5.054 は初期化シード 1 と 73 で次の結果になりました。

- [test_nba_instance_part_rebind](../tests/ch10/test_nba_instance_part_rebind.sv) は 2 番目のオブジェクトのビット 66 から 62 を変更しました。予約時に選んだ対象は最初のオブジェクトです（§10.4.2）。
- [test_nba_virtual_interface_concat_rebind](../tests/ch10/test_nba_virtual_interface_concat_rebind.sv) と [test_nba_virtual_interface_fixed_parts_rebind](../tests/ch10/test_nba_virtual_interface_fixed_parts_rebind.sv) はともに `after 01 80 a2 3d` と表示しました。予約時のハンドルに従うと `after a1 8d 12 34` になります（§10.4.2、§25.9）。
- スコープ乱数化の引数に[配列要素](../tests/ch18/test_illegal_scope_randomize_array_element.sv)と[クラスのプロパティ](../tests/ch18/test_illegal_scope_randomize_instance_property.sv)を直接渡すと受理し、[構造体メンバー](../tests/ch18/test_illegal_scope_randomize_record_member.sv)は拒否しました。§18.12 の文法でこのリストに指定できるのは変数識別子です。

<a id="queue-row-20261222"></a>

## 2026-12-22 — キューから別の要素を削除した後の行参照

[test_queue_record_matrix_row_ref_move](../tests/ch7/test_queue_record_matrix_row_ref_move.sv) ではタスクが末尾の構造体の行を参照します。呼び出し側が先頭にガードを挿入し、対象の直前にある別の構造体を削除します。対象が存続するので、どちらの操作でも参照が有効です（§7.10.3）。タスクの待機中に呼び出し側が 81 を書き、タスクが 81 を読み、削除後に 99 を書きます。最後に読む値は 99 です。

対象の前に 1 要素置いたとき、Verilator 5.054 はローカルの macOS で 99 を返し、[Ubuntu 24.04 の実行](https://github.com/kurochan001/kirimasim-tests/actions/runs/50912629774/job/157160938948)では 81 が残りました。前に 2、3、4 要素置いた個別の試験では macOS でもシード 1、73 の両方で 81 が残りました。回帰テストでは前に 1 要素と 2 要素を置く場合を調べます。どちらも規格を根拠に期待値 99 を維持し、[比較表](composition.ja.md#focused)から参照できるローカルの実行記録に不一致を残します。

<a id="selected-one"></a>

## 2026-12-22 — 連続代入での 1 による除算

[test_continuous_division_by_selected_one](../tests/ch11/test_continuous_division_by_selected_one.sv) で、Icarus 13.0 と 14.0 devel `eb2f75a2` は連続代入で求めた 65 ビットと 70 ビットの商を 0 としました。手続き内で同じ式を評価すると、どちらの版でも被除数 `157f5d4825faa4570` と `2424e17f6e425fcbee` がそのまま得られました。64 ビットの対照例、3 で割った商、両方の剰余は一致しました。kirimasim 0.7.1、Verilator 5.054（シード 1 と 73）、Ghost、Xezim 0.11.8 は全出力が一致しました。

<a id="external-regressions-20261225"></a>

## 2026-12-25 に追加したテスト

2026-12-25 に追加した 43 本（[Icarus Verilog 13.0](../coverage/results/external-regressions-20261225-icarus13.json) の記録と、Verilator 5.054 の[シード 1](../coverage/results/external-regressions-20261225-verilator5.054-seed1.json)・[シード 73](../coverage/results/external-regressions-20261225-verilator5.054-seed73.json) の記録）で、次の差が見つかりました。固定版が対応していない構文は省いています。

- Icarus Verilog 13.0 では、`supply0` の配列の要素に対する継続代入が supply の値に勝ちます（28.15.3）。`ch28/test_supply_net_arrays_resolve_each_element`
- Icarus Verilog 13.0 は、システムタスクの呼び出しに書いた幅付きの十進と十六進のリテラルの `vpiConstType` として `vpiBinaryConst` を返します（37.59）。`ch37/test_vpi_literal_argument_constant_types`
- Icarus Verilog 13.0 は、generate ブロックで宣言したクラスを処理すると、内部の検査に失敗して終わります（27.3）。`ch27/test_same_class_name_in_generate_blocks`
- Verilator 5.054 は、符号付きの値がそれより幅の広い符号なしの値の集合に入るかを `inside` で調べると 0 を返します。同じ 2 つの値の `==` は 1 です（11.4.13、11.8.1）。`ch18/test_constraint_inside_mixed_signedness`
- Verilator 5.054 は、`inside` の集合に書いた連想配列を受け付けません。11.4.13 はアンパック配列をその要素の集まりとして扱い、例外を挙げていません。`ch11/test_inside_associative_array_values`
- Verilator 5.054 は、クラスのタスクの中でのプロパティへのノンブロッキング代入を、自動変数への代入とみなして拒否します（6.21、10.4.2）。`ch10/test_nonblocking_assignment_copies_class_handle`
- Verilator 5.054 は、シーケンスの条件が偽のクロックでも、シーケンスに付けた `$display` を実行します（16.11）。`ch16/test_sequence_match_item_sampled_arguments`
- Verilator 5.054 は、重みのビット 79 だけが 1 の `randcase` の項目を選びません（18.16）。`ch18/test_randcase_weights_wider_than_64_bits`
- Verilator 5.054 では、大きさに制約を付けた動的配列とキューの `std::randomize` が 0 を返し、大きさも変わりません（18.12、18.4）。`ch18/test_scope_randomize_array_variables`
- Verilator 5.054 は、`sample` の引数の既定値でモジュールの関数を呼ぶと、内部エラーで止まります（19.8.1、13.5.3）。`ch19/test_sample_default_argument_calls_function`
