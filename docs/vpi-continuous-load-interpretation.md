# 変数ビットを読む連続代入のVPIハンドル

[English](vpi-continuous-load-interpretation.en.md) / [#191](https://github.com/kurochan001/kirimasim-tests/issues/191) / [解釈台帳](interpretation-splits.md)

<a id="scalar-load"></a>

## 幅1の負荷の判定

IEEE 1800-2023 §37.21 の変数の負荷には連続代入と連続代入ビットの両方が含まれます。
§37.47 ではビットから親の代入をたどれ、ビットの位置を最下位から数えます。
附属書Kは `vpiContAssignBit` をベクトルの連続代入のビットとして説明しています。
右辺がビット選択であることだけから、幅1の代入を必ずビットで返すとは判断できません。
[本体の判断](https://github.com/kurochan001/kirimasim/issues/422)とも照合しました。この解釈はテストスイート内の判断です。

[幅1のテスト](../tests/ch37/test_vpi_scalar_continuous_load.sv)は `assign ov = v[2];` を使います。
`v[2]` の負荷が1件であり、代入全体ならそのオブジェクトが、ビットならその親が、独立に取得した `ov` への代入と一致することを求めます。
`vpiOffset` はビットのときだけ読み、直後に `vpi_chk_error` でエラーがないことを確かめてから0と比較します。
代入全体への問い合わせが失敗して返した0は位置の証拠になりません。
どちらの表現を選ぶべきかは台帳で未解決とし、このテスト単独ではビットの関係を確認済みにしません。

## ビット位置の対照

[複数ビットのテスト](../tests/ch37/test_vpi_variable_driver_load_arrays.sv)は幅2の `ov` に `v[2:1]` を代入します。
`v[2]` の駆動側は位置2、負荷側は位置1で、`v[1]` の負荷は位置0です。各関係で
`vpiContAssignBit` を1件要求します。元の添字をそのまま返す実装も、常に0を返す実装も不一致になります。
この対照で §37.21 の連続代入ビットの負荷を検査します。
