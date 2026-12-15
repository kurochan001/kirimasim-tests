# 注釈テストが使う SDF の文法

[English](sdf-annotation-grammar.en.md)

注釈ファイルの文法は [IEEE 1497-2001](https://standards.ieee.org/ieee/1497/2235/) の5.3、5.6、附属書 A.1.3–A.1.4に従います。IEEE 1800-2023 の32.5の例では `ABSOLUTE` 内に `PATHPULSE` が置かれています。IEEE 1497 では `PATHPULSE` と `PATHPULSEPERCENT` は `ABSOLUTE`、`INCREMENT` と同じ階層の遅延種別で、`DELAY` の直下に置きます。入れ子の形式は別の異常系テストで検査します。

IEEE 1800-2023 の32.4.3の例では `LABEL` の値に括弧がありません。IEEE 1497 の文法では `(LABEL (ABSOLUTE (D (5))))` のように遅延値を括弧で囲みます。四つの `LABEL` テストは文法を修正した後も従来の挙動を検査します。[パラメータ上書き](../tests/ch6/test_param_override_three_ways_module_interface_program.sv)、[パス遅延](../tests/ch32/test_sdf_iopath_absolute.sv)、[接続遅延](../tests/ch32/test_sdf_interconnect.sv)、[タイミング検査](../tests/ch32/test_sdf_tchk_edge_condition_match.sv) は `LABEL` 注釈に対応していない処理系でも個別に検査できます。

[明示引数の対照](../tests/ch32/test_sdf_explicit_arguments_without_config.sv) は設定ファイルを省略します。[空ファイルのテスト](../tests/ch32/test_sdf_empty_config_file_annotates_like_an_omitted_one.sv) は空ファイルを受け付ける処理系が対象です。[ネット間の PORT 対照](../tests/ch32/test_sdf_port_delay_net_to_net.sv) と[変数で駆動する PORT テスト](../tests/ch32/test_sdf_port_delay.sv) は同じ遅延を期待し、異なる接続を検査します。[テストのレビュー](https://github.com/kurochan001/kirimasim-tests/issues/138)
