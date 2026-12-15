# 2026年12月16日のテスト見直し

[English](portable-fixtures-20261216.en.md)

[修正前の入力](https://github.com/kurochan001/kirimasim-tests/tree/9d07415b3987136736da33df8aab504ce2529c6a/tests)と[テストの変更](https://github.com/kurochan001/kirimasim-tests/commit/2ad2d548f45a5c773cfde85fa11649c47e692b0c)を比較しました。以下の節番号は IEEE 1800-2023 のものです。

## 識別子、パス条件、接続

- [#143](https://github.com/kurochan001/kirimasim-tests/issues/143) の[指示子名のテスト](../tests/ch22/test_ifdef_directive_names_not_defined.sv)では、予約語の `include` を `celldefine` に変更しました。22.6 に従い、第3分岐を選びます。定義したマクロ A を外すと、最後の式だけが偽になります。
- [#145](https://github.com/kurochan001/kirimasim-tests/issues/145) の[状態依存パス](../tests/ch30/test_A_extra_module_path.sv)では、30.4.4.1 と A.8.4 の両方に合う反復連結を使います。設計内の関数呼び出しの可否や、遅延値の選択は判定しません。
- [#146](https://github.com/kurochan001/kirimasim-tests/issues/146) の[接続テスト](../tests/ch6/test_interconnect_declaration_generic_forms.sv)では、6.7.1 に従って `interconnect` 自体の符号指定を外しました。入出力ポートに符号があるため、受信側で読む値は引き続き −3 です。kirimasim は構文解析に成功しますが、実行は未対応です。

<a id="bindings"></a>

## 同名のセルと明示的な構成

[#144](https://github.com/kurochan001/kirimasim-tests/issues/144) の旧テストでは、同じファイルの中で同名のモジュールを再定義し、33.3.1.1 に基づいて後の定義の採用と警告を求めていました。3.13 a) の名前に関する制約との関係は未解決です。[新しい構成](../tests/ch33/test_config_swaps_cell_bindings_in_work.sv)では、異なる名前のセルをインスタンスごとに入れ替えます。構成を適用すると `left=2b right=1a`、外すと `left=1a right=2b` です。同名定義の要件は解釈保留とし、このテストで検証済みには数えません。

## 駆動強度

[#147](https://github.com/kurochan001/kirimasim-tests/issues/147) では、10.3.4 からベクタ全体や電源ネットへの強度指定に対する必須のエラーを導けません。[プル駆動との競合](../tests/ch10/test_scalar_continuous_drive_strength_resolves_against_pull_driver.sv)、[ビットごとの強度](../tests/ch10/test_continuous_strength_on_individual_net_bits.sv)、[電源を入力に使った代入](../tests/ch10/test_scalar_drive_strength_from_supply_sources.sv)の3件が同じ実行で合格したときだけ、この要件の実行を確認済みとします。Ghost は各ビットの論理値を正しく表示しますが、個別の駆動強度を区別しません。

<a id="limits"></a>

## 負の制限値の和

[#148](https://github.com/kurochan001/kirimasim-tests/issues/148) の `$setuphold` について、31.3.3 は負の制限値がある場合に和が精度1単位を超えるという条件を示します。これを静的な制約と読む処理系もありますが、拒否や特定の診断文は明記されていません。31.9.1 は精度2単位より短い窓では違反が生じないとし、両立しない制限値の扱いも定めています。単独の検査で警告が必須かどうかは保留します。

[和が −3 の例](../tests/ch31/test_setuphold_negative_sum_below_precision.sv)と[和が 1 の例](../tests/ch31/test_setuphold_negative_sum_at_one_precision_unit.sv)では、警告を許し、シミュレーションが表示まで進むことを求めます。Ghost は両方を拒否します。この差は解釈の相違として記録します。負の制限値を有効にした[和が 2 の例](../tests/ch31/test_setuphold_negative_sum_two_precision_units.sv)だけを要件に対応付けます。時刻20のクロックに対し、時刻15、16、17のデータ変化のうち、窓の内部にある16だけで通知が反転します。

実行記録は [kirimasim](../coverage/results/portable-fixtures-20261216-kirimasim.json)、[Ghost](../coverage/results/portable-fixtures-20261216-ghost.json)、[Icarus Verilog](../coverage/results/portable-fixtures-20261216-icarus.json)、[Verilator](../coverage/results/portable-fixtures-20261216-verilator.json) にあります。22章のインクルード検索ディレクトリが変わったため、同じディレクトリを使う11件も再実行しました。

<a id="recrem"></a>

## recovery と removal の順序

[#149](https://github.com/kurochan001/kirimasim-tests/issues/149) では、31.3.6 と 31.9.1 に基づいて `$recrem` の検査も分けました。和が1の例は、[負の recovery](../tests/ch31/test_recrem_negative_recovery_sum_at_one_precision_unit.sv) と[負の removal](../tests/ch31/test_recrem_negative_removal_sum_at_one_precision_unit.sv) のどちらも警告を許し、実行開始を確認します。Ghost は両方を拒否します。この差は解釈記録に残します。

和が2の場合は負の制限値を有効にします。[負の recovery](../tests/ch31/test_recrem_negative_recovery_two_tick_window.sv) ではクロックの後にリセットを解除し、[負の removal](../tests/ch31/test_recrem_negative_removal_two_tick_window.sv) ではリセット解除の後にクロックを変化させます。イベント間隔が3、4、5のうち4のときだけ違反が生じます。両方が同じ実行で合格した場合だけ、要件の実行を確認済みとします。

[テストの変更](https://github.com/kurochan001/kirimasim-tests/commit/d15eb955d3ae7e0072a5f0147dd0b634bbb62081)・[kirimasim](../coverage/results/recrem-boundary-20261216-kirimasim.json)・[Ghost](../coverage/results/recrem-boundary-20261216-ghost.json)・[Icarus Verilog](../coverage/results/recrem-boundary-20261216-icarus.json)・[Verilator](../coverage/results/recrem-boundary-20261216-verilator.json)
