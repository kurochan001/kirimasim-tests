# 注釈テストが使う SDF の文法

[English](sdf-annotation-grammar.en.md)

注釈ファイルの文法は [IEEE 1497-2001](https://standards.ieee.org/ieee/1497/2235/) の5.3、5.6、附属書 A.1.3–A.1.4に従います。IEEE 1800-2023 の32.5の例では `ABSOLUTE` 内に `PATHPULSE` が置かれています。IEEE 1497 では `PATHPULSE` と `PATHPULSEPERCENT` は `ABSOLUTE`、`INCREMENT` と同じ階層の遅延種別で、`DELAY` の直下に置きます。[正規の配置](../tests/ch32/test_sdf_pathpulse_delay_placement.sv)では、幅 1、2、3 のパルスについて、消失、X、通過を波形で確かめます。

入れ子の形式に対する終了コードや診断の書式は、共通の合格条件に含めません。[kirimasim 用の検査](../tools/run_kirimasim_pathpulse.py)は、正規の配置で波形と正常終了を確かめてから、同じ設計に `+nested_pathpulse` を付けて実行します。注釈から戻る前に対象の入力エラーで終了することを確認し、クラッシュ、タイムアウト、別のエラーは不合格とします。

```sh
python3 tools/run_kirimasim_pathpulse.py --kirimasim /path/to/kirimasim
```

IEEE 1800-2023 の32.4.3の例では `LABEL` の値に括弧がありません。IEEE 1497 の文法では `(LABEL (ABSOLUTE (D (5))))` のように遅延値を括弧で囲みます。四つの `LABEL` テストは文法を修正した後も従来の挙動を検査します。[パラメータ上書き](../tests/ch6/test_param_override_three_ways_module_interface_program.sv)、[パス遅延](../tests/ch32/test_sdf_iopath_absolute.sv)、[接続遅延](../tests/ch32/test_sdf_interconnect.sv)、[タイミング検査](../tests/ch32/test_sdf_tchk_edge_condition_match.sv) は `LABEL` 注釈に対応していない処理系でも個別に検査できます。

[倍率のテスト](../tests/ch32/test_sdf_scale_type_members.sv)は設定ファイル名を指定せずに 15 点の遅延を比較します。w13 はログファイルと `FROM_MAXIMUM` を指定し、遅延 20 を確認します。空ファイルのテストでは同じ倍率で w10 と w11 を比較し、w11 で七つの引数をすべて指定します。

[明示引数の対照](../tests/ch32/test_sdf_explicit_arguments_without_config.sv) は設定ファイルを省略します。[空ファイルのテスト](../tests/ch32/test_sdf_empty_config_file_annotates_like_an_omitted_one.sv) は空ファイルを受け付ける処理系が対象です。[ネット間の PORT 対照](../tests/ch32/test_sdf_port_delay_net_to_net.sv) と[変数で駆動する PORT テスト](../tests/ch32/test_sdf_port_delay.sv) は同じ遅延を期待し、異なる接続を検査します。[テストのレビュー](https://github.com/kurochan001/kirimasim-tests/issues/138)
