# SystemVerilog の機能を組み合わせた検証

[English](composition.md) / [日本語](composition.ja.md)

[組み合わせ試験の提案](https://github.com/kurochan001/kirimasim/blob/e7a1e0c8ec14/docs/notes/composition-proposal.ja.md)を受けて、シミュレータの公開コマンドから動作を確かめます。提案の 9,750 通りの組み合わせ、コンパイラの診断、ビルド検査と性能計測は本体側で扱います。テスト側では観測できる値を調べ、未対応の構文と出力の不一致を区別します。

<a id="enum"></a>

## 4 値の列挙型に対する所属判定

[#163](https://github.com/kurochan001/kirimasim-tests/issues/163) では[生成器](../generators/enum_runtime_casts.py)の期待値を維持します。入力と代入先の幅と符号が同じ場合、X と Z を含め全ビットが宣言済みの列挙子に一致すれば、その値は列挙型に属すると判断します。X と Z は区別し、どちらもワイルドカードとして扱いません。

IEEE 1800-2023 の 6.19 は 4 値の列挙型でこのような値に名前を付けることを認めています。6.19.4 は基底型への変換と値の妥当性の検査を区別しています。6.24.2 は列挙型への所属判定を手書きの case による検査と関連付けています。比較演算子の指定まではないため、この読み方を通常の `case`（12.5）で確かめます。幅や符号が異なる場合と、代入先が 2 値の場合は判断の対象外です。

[比較ツール](../tools/compare_enum_casts.py)は原本と、各キャストを通常の case に置き換えた一時コピーを実行します。各分岐では列挙子を名前で代入し、不一致なら代入せずに 0 を返します。隣の要素と入力を返す関数の呼び出し回数も含めて、どちらも同じ 6 行の期待値と比較します。

```sh
python3 tools/compare_enum_casts.py --kirimasim "$KIRIMASIM" --json enum-check.json
```

差が 1 件でもあれば終了コードは 1 です。[2026 年 12 月 22 日の記録](../coverage/qualification/enum-runtime-20261222.json)には kirimasim 0.7.1 `e7a1e0c8ec14` の各入力のハッシュと結果があります。VM、ネイティブ指定、保存 SIR の再実行の各方式で次の結果になりました。ネイティブ指定でも一部の処理は VM で動くことがあります。

| 入力の区分 | 本数 | キャストで一致 | 通常の case で一致 |
|---|---:|---:|---:|
| 既知値 | 72 | 72 | 72 |
| 宣言済みの X/Z と 1 ビット違いの入力 | 72 | 0 | 72 |

4 行目でキャストが完全一致する値を拒否して `HIGH` が残り、次の不一致でもその値を維持します。比較ツールは、それ以外の項目がすべて一致した場合だけこの差に分類します。原本 144 本は Ghost と Xezim 0.11.8 ですべて一致しました。Icarus 14.0 devel `eb2f75a2` は 96 本で列挙型へのキャスト、残る 48 本でアンパック構造体を受け付けませんでした。[kirimasim #335](https://github.com/kurochan001/kirimasim/issues/335) で、値の仕様が X/Z を一律に拒否する点の再検討を依頼しました。

<a id="focused"></a>

## 個別の再現例と対照試験

2026-12-22 にシミュレーションを 18 本追加しました。各実行記録には既存の対照試験も 7 本含まれます。表は新規 18 本について、ランナーが記録した判定を集計したものです。`known` にはコンパイル失敗、時間切れ、その処理系で期待値を確認していないテストの差も含まれます。不一致欄が 0 でも、対応範囲を判断するには他の欄の確認が必要です。

| 実行記録 | 一致 | 不一致 | 未対応 | 既知差分 |
|---|---:|---:|---:|---:|
| [kirimasim 0.7.1](../coverage/results/composition-20261222-kirimasim-e7a1e0c8.json) | 6 | 4 | 8 | 0 |
| [Icarus 13.0](../coverage/results/composition-20261222-icarus13.json) | 2 | 0 | 0 | 16 |
| [Icarus 14.0 devel](../coverage/results/composition-20261222-icarus14-eb2f75a2.json) | 4 | 0 | 0 | 14 |
| Verilator 5.054 ([1](../coverage/results/composition-20261222-verilator5.054-seed1.json), [73](../coverage/results/composition-20261222-verilator5.054-seed73.json)) | 11 | 0 | 0 | 7 |
| [Xezim 0.11.8](../coverage/results/composition-20261222-xezim-5b13f049.json) | 8 | 10 | 0 | 0 |
| [Ghost](../coverage/results/composition-20261222-ghost.json) | 10 | 8 | 0 | 0 |

kirimasim `e7a1e0c8ec14` での不一致 4 本と未対応 8 本を次のように切り分けました。

- [1 ビット変数](../tests/ch11/test_constant_function_scalar_one_bit_update.sv)を後置演算で更新した後の値は 2 と 3 でした。前置演算と[ビット選択](../tests/ch11/test_constant_function_selected_one_bit_update.sv)では 0 と 1 です。[#336](https://github.com/kurochan001/kirimasim/issues/336) で追跡します。
- [シーケンス](../tests/ch16/test_sequence_formal_cast_sum_width.sv)と[プロパティ](../tests/ch16/test_property_formal_cast_sum_width.sv)の両方で、2 ビット仮引数では桁上がりが消え、1 ビット仮引数では比較側の幅が加算まで伝わります。型指定なしと明示的キャストの対照例は通ります。[#337](https://github.com/kurochan001/kirimasim/issues/337) で追跡します。
- [構造体単体の行列](../tests/ch7/test_structure_matrix_member_defaults.sv)は既定値を取り、コピー後も元の値を保ちます。コンテナの 7 本は未対応で停止します。多次元メンバーが 4 本、1 次元メンバーの参照渡しが 2 本、連想配列全体の書式が 1 本です。参照渡しではタスクの待機中に別の要素を変更します。`%p` はフィールド名と有効な列挙名を調べます。`%0p` は表記が処理系依存なので前後の目印と元データを確認します。[#338](https://github.com/kurochan001/kirimasim/issues/338) で追跡します。
- 2 つのインポートには添字が 3 から −1 の同じ配列を渡します。[オープン配列](../tests/ch35/test_dpi_open_formal_descending_negative_index.sv)は両端の添字を保ち、35、45 の順に返します。[固定長の仮引数](../tests/ch35/test_dpi_fixed_formal_descending_negative_index.sv)は未対応です。[#339](https://github.com/kurochan001/kirimasim/issues/339) で追跡します。
- [SV_MASK のトークン](../tests/ch35/test_svdpi_h_mask_expansion_only.c)と既存の[符号付きマクロの展開](../tests/ch35/test_svdpi_h_signed_bits_macro_tokens.c)には差があります。[数値の確認](../tests/ch35/test_svdpi_h_mask_numeric_boundaries.c)は通ります。マスクは 0、1、30、31、ビット N の両値は 0、1、30、語全体の取り出しは符号の有無とも 32 を調べました。C で 32 の直接のマスクと、符号ビットへの符号付きシフトを避けています。[#271](https://github.com/kurochan001/kirimasim/issues/271) で追跡します。

対照試験 7 本のうち 2 本は、定数でないメンバー初期値と型の合わないキュー引数の拒否を調べます。各要求について正常・不正の両方を同じ実行で確認します。残り 5 本は DPI のマクロ、固定長インポートと添字の対応を調べます。次のコマンドで 25 本を再実行できます。変数には実行ファイルとヘッダーのディレクトリを指定します。不一致があると終了コードは 1 です。

```sh
python3 tools/run_kirimasim.py --kirimasim "$KIRIMASIM" \
  --include "$KIRIMASIM_INCLUDE" --json recheck.json -j 3 \
  $(python3 -c 'import json
p = "coverage/results/composition-20261222-kirimasim-e7a1e0c8.json"
for name in json.load(open(p))["tests"]:
    print("tests/" + name + ".sv")')
```

<a id="division"></a>

## 広幅の除算

[シード 20261221040](../tests/ch11/test_unsigned_divmod_seed_20261221040.sv) は被除数が 192 ビット、除数が 65 ビットです。[シード 20261221054](../tests/ch11/test_unsigned_divmod_seed_20261221054.sv) は両方とも 128 ビットです。[単体テスト](../tools/test_composition_division.py)では実際のリテラルを読み、Python の `divmod` で商と剰余を求めます。元の値を復元できることと剰余の範囲を検査し、桁をそろえた 16 進表示を両方とも比較します。

```sh
python3 -m unittest discover -s tools -p 'test_composition_division.py'
```

kirimasim は縮小例 2 本とも一致しました。Icarus 14.0 devel `eb2f75a2` とも、20261221000 からの元の RTL 300 本がすべて一致しました。オブジェクトの 300 本もすべて Python モデルと一致しました。[13.0 での観測結果](simulator-differences.ja.md#composition-20261222)は別に記録しています。
