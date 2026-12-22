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

`e7a1e0c8ec14` では 4 行目でキャストが完全一致する値を拒否して `HIGH` が残り、次の不一致でもその値を維持します。比較ツールは、それ以外の項目がすべて一致した場合だけこの差に分類します。原本 144 本は Ghost と Xezim 0.11.8 ですべて一致しました。Icarus 14.0 devel `eb2f75a2` は 96 本で列挙型へのキャスト、残る 48 本でアンパック構造体を受け付けませんでした。

[kirimasim #335 での決定](https://github.com/kurochan001/kirimasim/issues/335)と[改訂後の値の仕様](https://github.com/kurochan001/kirimasim/blob/76cc86356/docs/spec/VALUE_SEMANTICS.ja.md)では、4 値の全ビットを照合して列挙型への所属を判定します。[`76cc86356` での再検証](../coverage/qualification/enum-runtime-20261222-76cc86356.json)では、比較ツールと 144 本の入力のハッシュが前回と同じことを確認しました。2 つの入力区分の双方でキャストと通常の case が 3 方式すべてで一致しました（合計 864 回）。生成済みテストと期待値はすべて維持しました。

<a id="focused"></a>

## 個別の再現例と対照試験

2026-12-22 にシミュレーションを 18 本追加しました。各実行記録には既存の対照試験も 7 本含まれます。表は新規 18 本について、ランナーが記録した判定を集計したものです。`known` にはコンパイル失敗、時間切れ、その処理系で期待値を確認していないテストの差も含まれます。不一致欄が 0 でも、対応範囲を判断するには他の欄の確認が必要です。

| 実行記録 | 一致 | 不一致 | 未対応 | 既知差分 |
|---|---:|---:|---:|---:|
| [kirimasim 0.7.1](../coverage/results/composition-20261222-kirimasim-e7a1e0c8.json) | 6 | 4 | 8 | 0 |
| [Icarus 13.0](../coverage/results/composition-20261222-icarus13.json) | 2 | 0 | 0 | 16 |
| [Icarus 14.0 devel](../coverage/results/composition-20261222-icarus14-eb2f75a2.json) | 4 | 0 | 0 | 14 |
| Verilator 5.054 ([1](../coverage/results/composition-20261222-verilator5.054-seed1.json), [73](../coverage/results/composition-20261222-verilator5.054-seed73.json)) | 10 | 0 | 0 | 8 |
| [Xezim 0.11.8](../coverage/results/composition-20261222-xezim-5b13f049.json) | 8 | 10 | 0 | 0 |
| [Ghost](../coverage/results/composition-20261222-ghost.json) | 10 | 8 | 0 | 0 |

Verilator の既知差分には[キュー内の行参照](simulator-differences.ja.md#queue-row-20261222)も含みます。期待値には規格を使い、2 通りの配置を比較しました。

kirimasim `e7a1e0c8ec14` での不一致 4 本と未対応 8 本を次のように切り分けました。

- [1 ビット変数](../tests/ch11/test_constant_function_scalar_one_bit_update.sv)を後置演算で更新した後の値は 2 と 3 でした。前置演算と[ビット選択](../tests/ch11/test_constant_function_selected_one_bit_update.sv)では 0 と 1 です。[#336](https://github.com/kurochan001/kirimasim/issues/336) で追跡します。
- [シーケンス](../tests/ch16/test_sequence_formal_cast_sum_width.sv)と[プロパティ](../tests/ch16/test_property_formal_cast_sum_width.sv)の両方で、2 ビット仮引数では桁上がりが消え、1 ビット仮引数では比較側の幅が加算まで伝わります。型指定なしと明示的キャストの対照例は通ります。[#337](https://github.com/kurochan001/kirimasim/issues/337) で追跡します。
- [構造体単体の行列](../tests/ch7/test_structure_matrix_member_defaults.sv)は既定値を取り、コピー後も元の値を保ちます。コンテナの 7 本は未対応で停止します。多次元メンバーが 4 本、1 次元メンバーの参照渡しが 2 本、連想配列全体の書式が 1 本です。参照渡しではタスクの待機中に別の要素を変更します。`%p` はフィールド名と有効な列挙名を調べます。`%0p` は表記が処理系依存なので前後の目印と元データを確認します。[#338](https://github.com/kurochan001/kirimasim/issues/338) で追跡します。
- 2 つのインポートには添字が 3 から −1 の同じ配列を渡します。[オープン配列](../tests/ch35/test_dpi_open_formal_descending_negative_index.sv)は両端の添字を保ち、35、45 の順に返します。[固定長の仮引数](../tests/ch35/test_dpi_fixed_formal_descending_negative_index.sv)は未対応です。[#339](https://github.com/kurochan001/kirimasim/issues/339) で追跡します。
- [SV_MASK のトークン](../tests/ch35/test_svdpi_h_mask_expansion_only.c)と既存の[符号付きマクロの展開](../tests/ch35/test_svdpi_h_signed_bits_macro_tokens.c)には差があります。[数値の確認](../tests/ch35/test_svdpi_h_mask_numeric_boundaries.c)は通ります。マスクは 0、1、30、31、ビット N の両値は 0、1、30、語全体の取り出しは符号の有無とも 32 を調べました。C で 32 の直接のマスクと、符号ビットへの符号付きシフトを避けています。[#271](https://github.com/kurochan001/kirimasim/issues/271) で追跡します。

対照試験 7 本のうち 2 本は、定数でないメンバー初期値と当初のキュー引数の拒否を調べました。キューについては[不正とする条件を訂正](#arguments)しました。当時の入力を再現するには、テスト側の `4c95b1ca5` を使います。残り 5 本は DPI のマクロ、固定長インポートと添字の対応を調べます。次のコマンドで 25 本を再実行できます。変数には実行ファイルとヘッダーのディレクトリを指定します。不一致があると終了コードは 1 です。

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

[選択した 1 で割る試験](../tests/ch11/test_continuous_division_by_selected_one.sv)は、シード 20300009788 と 20300009857 の縮小例です。1 時間単位待ってから、連続代入の結果と手続き内で評価した同じ除算を比較します。どちらも被除数の全桁を保つのが期待値です。64 ビットの被除数と 3 で割る場合を対照にしました。単体テストは 3 個のリテラルを読み、選択したビット、桁数をそろえた商と剰余を Python の整数演算で確認します。[Icarus の結果](simulator-differences.ja.md#selected-one)も記録しました。

<a id="widths"></a>

## フロントエンド更新後の幅の再確認

[幅の検査ツール](../tools/check_composition_widths.py)は小さなモジュールを 88 個生成し、ソースのハッシュと不一致の観測名・値を保存します。`--list` でケース名を調べ、`--case` で一つに絞れます。不一致または未完了の場合は終了コード 1 を返します。

```sh
python3 tools/check_composition_widths.py --kirimasim "$KIRIMASIM" --json widths.json
python3 tools/check_composition_widths.py --case sequence_logic_128_forward --print
```

アサーションは宣言 2 種 × オペランドの型 2 種（`bit`、`logic`）× 幅 7 種（1、7、31、32、63、64、128）× 引数の経路 3 種（名前付き、既定、同じ仮引数型を介した転送）× 式 3 種（加算、減算、左シフト）× 文脈 6 種です。広い仮引数は最大 129 ビットです。独自に選んだ 1,512 項目で、提案書の元の試験とは項目数が同じでも入力が異なるため、不一致数の差から改善率は求められません。

各式で元の幅を超える値を作ります。型付きの 2 項目は連結内の広い仮引数と、広い比較の中の同じ幅の仮引数を調べます。型指定なしの 2 項目はどちらの文脈でも式自身の幅を使います（§16.8、F.4.1.1）。残る 2 項目は明示的キャストの対照例です。更新の検査は初期値 2 種、演算子 2 種、前置・後置、スカラー・選択ビット、型 2 種を組み合わせ、定数評価と手続き内の呼び出しで 1 回ずつ観測します。

| 2026-12-22 の実行 | アサーション一致 | 不一致 | 観測なし | 更新一致 | 不一致 |
|---|---:|---:|---:|---:|---:|
| [kirimasim 0.7.1](../coverage/qualification/composition-widths-20261222.json) | 1,008 | 504 | 0 | 60 | 4 |
| [kirimasim `c0d876873`](../coverage/qualification/composition-widths-20261222-c0d876873.json) | 1,512 | 0 | 0 | 64 | 0 |
| Ghost | 1,260 | 252 | 0 | 60 | 4 |
| Xezim 0.11.8 | 840 | 672 | 0 | 56 | 8 |
| Verilator 5.054 | 840 | 96 | 576 | 64 | 0 |

kirimasim `e7a1e0c8ec14` は 4 値 VM、2 値 VM、native 指定、保存した SIR の再実行で、全 88 モジュールの個別結果が同じでした。広い仮引数 252 項目と狭い仮引数 252 項目はすべて不一致で、型指定なしと明示的キャストの対照例はすべて一致しました。更新の不一致 4 件はスカラーの定数評価で、各型の 1 からの後置増加と 0 からの後置減少でした。選択ビットと手続き内の呼び出しは一致しました。他の処理系も同じ生成ソースで別途確認しました。Verilator は既定引数を含む 28 モジュールと 1 ビットのプロパティを含む 4 モジュールをビルドできず、それぞれ 18 項目を観測できませんでした。

[#336](https://github.com/kurochan001/kirimasim/issues/336) と [#337](https://github.com/kurochan001/kirimasim/issues/337) の修正後、全 88 モジュールのソースのハッシュが同じことを確認しました。`c0d876873`（slang `56f69139b`）では、4 方式それぞれで 1,576 項目のすべてが一致しました。

<a id="targets"></a>

## 書き込み先と変換

配列の例に続く 11 本です。[クラスのプロパティへの部分代入](../tests/ch10/test_nba_instance_part_rebind.sv)では遅延中にハンドルを変更し、予約時のオブジェクトと位置が使われることを確認します。[プロパティの参照渡し](../tests/ch13/test_ref_class_property_rebind_wait.sv)ではタスク実行中の双方向の更新を確認します。[キュー内の構造体](../tests/ch6/test_cast_queue_record_integral_slice.sv)には整数キャストと添字付き部分書き込みを組み合わせました。[スコープ乱数化の正常例](../tests/ch18/test_scope_randomize_identifier_then_array_write.sv)では添字を決めてから別の代入で使います。不正例 3 本はメンバー、要素、プロパティを直接渡します。この文法制限に固有のエラー要求が台帳にないため、3 本はレビュー済みの対応付けに含めていません。Icarus は正常例の構文も拒否するので、不正例 3 本の診断位置の一致だけでは機能の対応を判断できません。

kirimasim は 10 本が一致しました。未対応の 1 本は[仮想インターフェース経由での動的な部分選択](../tests/ch10/test_nba_virtual_interface_concat_rebind.sv)です。[位置固定の対照例](../tests/ch10/test_nba_virtual_interface_fixed_parts_rebind.sv)は通ります。[#340](https://github.com/kurochan001/kirimasim/issues/340) で追跡します。算術結果の変換 2 本はシード 20300002522 と 20300003545 の縮小例です。どちらも関数の仮引数を読む前に 2 値型にコピーします。[比較結果](simulator-differences.ja.md#target-capture-20261222)も参照してください。

この 11 本の各実行記録を掲載しています。
[kirimasim](../coverage/results/composition-targets-20261222-kirimasim-e7a1e0c8.json),
[Ghost](../coverage/results/composition-targets-20261222-ghost.json),
[Xezim](../coverage/results/composition-targets-20261222-xezim-5b13f049.json),
[Icarus 13.0](../coverage/results/composition-targets-20261222-icarus13.json),
[Icarus 14.0 devel](../coverage/results/composition-targets-20261222-icarus14-eb2f75a2.json),
[Verilator 5.054 (1)](../coverage/results/composition-targets-20261222-verilator5.054-seed1.json),
[Verilator 5.054 (73)](../coverage/results/composition-targets-20261222-verilator5.054-seed73.json).

<a id="macro-values"></a>

## ヘッダー単体の検査

[任意実行のヘッダー検査](../tools/test_svdpi_header_preprocessing.py)では C プリプロセッサで有効なマクロ定義を取得します。仮引数名を正規化し、シフト演算子と分離したトークンを区別します。別の C++20 プログラムでは N を 0 から 32 まで変え、数値を Python と照合します。各 N で 1 ビットずつ立てた値と落とした値、交互の 2 パターン、全 0、全 1 の計 68 語を調べます。32 では取り出し用の 2 マクロだけを調べ、31 では移植用の DPI 試験で省いた符号付きの取り出しも C++20 で確認します。

```sh
cd tools
export SVDPI_INCLUDE="$KIRIMASIM_INCLUDE"
python3 -m unittest test_svdpi_header_preprocessing.SvdpiHeaderPreprocessing.test_numeric_boundaries
python3 -m unittest test_svdpi_header_preprocessing.SvdpiHeaderPreprocessing
```

[ヘッダー別の結果](../coverage/qualification/svdpi-header-preprocessing-20261222.json)では kirimasim、Verilator 5.054、Ghost のすべてで N と入力の全 2,244 組の数値が一致しました。kirimasim では両版で 2 つのマクロの定義に差がありました。インポート・エクスポートの `XXTERN` 宣言は `e7a1e0c8e` で差があり、`c4081323f` で一致しました。Verilator の差は `SV_MASK` の定義です。数値がすべて一致しても、これらの差は失敗として記録します。

<a id="recheck"></a>

## 同じ入力での再検証

各版でシミュレーション 22,893 本を実行し、ランナー、設定、入力ハッシュの一致を確認しました。リンク先は全件の実行記録から抽出した 37 本です。最初の 18 本、書き込み先と型変換の 11 本、1 で割る試験 1 本に、既存の対照 7 本を加えました。件数の最初の 3 列は追加 30 本、後の 4 列は対照も含む全件です。

| kirimasim | 追加の一致 | 追加の不一致 | 追加の未対応 | 全体の一致 | 全体の不一致 | 全体の未対応 | 全体の既知差分 |
|---|---:|---:|---:|---:|---:|---:|---:|
| [`e7a1e0c8e`](../coverage/results/composition-recheck-20261222-kirimasim-e7a1e0c8e.json) | 17 | 4 | 9 | 21,251 | 640 | 1,001 | 1 |
| [`c0d876873`](../coverage/results/composition-recheck-20261222-kirimasim-c0d876873.json) | 20 | 1 | 9 | 21,326 | 565 | 1,001 | 1 |

`c0d876873` で変わったのは既存の列挙型 72 本、定数関数でのスカラー更新 1 本、型付きアサーション 2 本の計 75 本で、すべて不一致から一致に変わりました。追加分で唯一残った不一致は [`SV_MASK` の展開](#macro-values)です。この 37 本の再実行には、テスト側の `4c95b1ca5` と、同じビルドの実行ファイルとヘッダーを使います。[更新後の実行](#arguments)には訂正したキューの試験が含まれます。

```sh
python3 tools/run_kirimasim.py --kirimasim "$KIRIMASIM" \
  --include "$KIRIMASIM_INCLUDE" --json recheck.json -j 3 \
  $(python3 -c 'import json
p = "coverage/results/composition-recheck-20261222-kirimasim-e7a1e0c8e.json"
for name in json.load(open(p))["tests"]:
    print("tests/" + name + ".sv")')
```

<a id="arguments"></a>

## 型付き引数とキューのサンプリング

キュー実引数の拒否を求めた試験を訂正しました。`int` キューはビットストリーム型で、要素が 1 個なら `int` と同じ 32 ビットです。IEEE 1800-2023 の 6.22.4 と 6.24.3 で定義される変換は、シーケンスとプロパティの引数の型を検査する際にも考慮します（16.8.1、16.12.18）。空のキューや複数要素の場合は変換時のサイズが別の問題になります。元の試験はクロックの立ち上がりがなく、型だけからサイズの不一致を確定できませんでした。

- [拒否を確認する試験](../tests/ch16/test_illegal_typed_formal_queue_actual.sv)では、ビットストリームを作れない `real` のキューを使います。ほかに 2 要素の固定長整数配列（64 ビット）と `event` をそれぞれシーケンスとプロパティに渡します。5 本ともリテラルを渡す正常な呼び出しを併記し、不正な呼び出しの行で診断を求めます。
- [明示的キャスト](../tests/ch6/test_integer_queue_single_element_bitstream.sv)では 1 要素のキューから 37、−2 の順に読みます。[シーケンス](../tests/ch16/test_sequence_int_formal_one_element_queue.sv)と[プロパティ](../tests/ch16/test_property_int_formal_one_element_queue.sv)では同じ値を 2 回のクロックで読み、最初は成功、次は失敗のアクションを実行します。各エッジの後で両方の回数を確認します。

[直前の 37 本](#recheck)から 1 本を訂正し、7 本を追加しました。[kirimasim `efc4dcdb1`](../coverage/results/composition-arguments-20261222-kirimasim-efc4dcdb1.json) は 44 本中 39 本が一致しました。不正な呼び出し 5 本と明示的キャストはすべて通りました。キューのサンプリング 2 本は未対応（[#341](https://github.com/kurochan001/kirimasim/issues/341)）で、[DPI マクロの字句検査](#macro-values) 3 本が不一致です。先に追加した 30 本では `SV_MASK` の字句検査を除く 29 本が一致し、コンテナ内の行、固定長 DPI インポート、仮想インターフェース経由の更新も通りました。

```sh
python3 tools/run_kirimasim.py --kirimasim "$KIRIMASIM" \
  --include "$KIRIMASIM_INCLUDE" --json recheck.json -j 3 \
  $(python3 -c 'import json
p = "coverage/results/composition-arguments-20261222-kirimasim-efc4dcdb1.json"
for name in json.load(open(p))["tests"]:
    print("tests/" + name + ".sv")')
```

以下の 6 回は引数に関する 8 本だけを比較しました。Verilator は両シードとも固定長配列と実数キューを呼び出し位置で拒否し、イベントを渡す 2 本を受理しました。正常例 3 本は実行できませんでした。Icarus は不正な呼び出しに達する前に停止するか、キューの変換に対応していません。`known` という判定だけでは意図した型エラーを確認できません。

[Verilator 5.054 (1)](../coverage/results/composition-arguments-20261222-verilator5.054-seed1.json) · [Verilator 5.054 (73)](../coverage/results/composition-arguments-20261222-verilator5.054-seed73.json) · [Icarus 13.0](../coverage/results/composition-arguments-20261222-icarus13.json) · [Icarus 14.0 devel](../coverage/results/composition-arguments-20261222-icarus14-eb2f75a2.json) · [Ghost](../coverage/results/composition-arguments-20261222-ghost.json) · [Xezim](../coverage/results/composition-arguments-20261222-xezim-5b13f049.json)

<a id="open-output"></a>

## サイズ未指定の DPI 出力

[元の拒否テスト](https://github.com/kurochan001/kirimasim-tests/blob/483b61270/tests/ch7/test_illegal_dynamic_array_to_dpi_open_output.sv)には C 実装がありませんでした。動的配列の入力に対応すると、最初の正常な呼び出しでシンボルを解決できず、その後の不正な呼び出しの受理を見落とす可能性がありました。そこで次の 3 本で[同じ C 関数](../tests/ch7/dpi_open_output_controls.c)を使います。

- [正常例](../tests/ch7/test_dpi_open_output_fixed_controls.sv)は動的配列とキューをオープン配列の入力に渡します。戻り値の 301 と 207 で長さと先頭要素を確かめます。出力では、C から**固定長**の配列 4 要素に 40 から 43 を書き戻します。
- 不正例 2 本では正常な呼び出しの後、`output int a[]` に[動的配列](../tests/ch7/test_illegal_dynamic_array_to_dpi_open_output.sv)または[キュー](../tests/ch7/test_illegal_queue_to_dpi_open_output.sv)を渡し、最後の呼び出し位置に診断を求めます。7.7 はサイズ未指定の次元を持つ DPI 仮引数が `output` の場合にこの制約を課します。`inout` と固定長仮引数はこの試験の対象外です。

[kirimasim `112ca85b5`](../coverage/results/composition-open-output-20261222-kirimasim-112ca85b5.json) では [#341](https://github.com/kurochan001/kirimasim/issues/341) のキューのサンプリング 2 本と新しい正常例が通り、47 本中 42 本が一致しました。DPI の字句検査 3 本に差があり、不正な呼び出し 2 本が受理されました（[#342](https://github.com/kurochan001/kirimasim/issues/342)）。47 本を再実行するには、[44 本のコマンド](#arguments)の `p` にこの 47 本の結果ファイルを指定します。

ほかの処理系ではこの DPI の 3 本を実行しました。Verilator の両シードと Ghost はすべて一致しました。Xezim は不正な呼び出しを両方とも受理し、Icarus はそれらの呼び出しに到達しませんでした。

[Verilator 5.054 (1)](../coverage/results/composition-open-output-20261222-verilator5.054-seed1.json) · [Verilator 5.054 (73)](../coverage/results/composition-open-output-20261222-verilator5.054-seed73.json) · [Icarus 13.0](../coverage/results/composition-open-output-20261222-icarus13.json) · [Icarus 14.0 devel](../coverage/results/composition-open-output-20261222-icarus14-eb2f75a2.json) · [Ghost](../coverage/results/composition-open-output-20261222-ghost.json) · [Xezim](../coverage/results/composition-open-output-20261222-xezim-5b13f049.json)

<a id="fixed-revisions"></a>

## DPI 修正後の比較

[テスト側の `46859c371`](https://github.com/kurochan001/kirimasim-tests/tree/46859c371) のシミュレーション 22,902 本を固定し、各版の Release ビルドとそのヘッダーで実行しました。[比較記録](../coverage/qualification/composition-revisions-20261222.json)には判定が変わった全件を掲載しています。追加 39 本と、そこに既存の対照 8 本を加えた対象 47 本は、全体の内数です。

| kirimasim | 追加 39 本中の一致 | 対象 47 本中の一致 | 全体の一致 | 全体の不一致 | 未対応 | 既知差分 |
|---|---:|---:|---:|---:|---:|---:|
| `e7a1e0c8e` | 22 | 25 | 21,257 | 640 | 1,004 | 1 |
| [`112ca85b5`](../coverage/results/composition-open-output-20261222-kirimasim-112ca85b5.json) | 37 | 42 | 21,371 | 563 | 967 | 1 |
| [`cd76fe861`](../coverage/results/composition-recheck-20261222-kirimasim-cd76fe861.json) | 38 | 44 | 21,388 | 546 | 967 | 1 |
| [`c4081323f`](../coverage/results/composition-recheck-20261222-kirimasim-c4081323f.json) | 38 | 44 | 21,416 | 518 | 967 | 1 |

[#342](https://github.com/kurochan001/kirimasim/issues/342) の修正後、不正な呼び出し 2 本は該当行で拒否され、正常例も引き続き通りました。`e7a1e0c8e` から `c4081323f` までに一致に変わった 159 本は、以前の不一致 122 本と未対応 37 本です。以前の一致からの後退はありません。この数字には今回の提案以外の本体変更も含みます。対象 47 本で不一致の 3 本は、`SV_MASK` の字句を調べる 2 本と `SV_GET_SIGNED_BITS` の字句を調べる 1 本です。`c4081323f` での[ヘッダー単体の検査](#macro-values)でも数値 2,244 通りはすべて一致しました。

同じ版で本体の組み合わせ試験も実行しました。正常例 8,485 件と不正例 1,979 件はすべて想定どおりでした。DPI は固定長 48 件とオープン配列 66 件が通り、サイズ未指定の出力に対する不正例 45 件は拒否されました。アサーション仮引数 6,240 件、列挙型への所属 792 件、構造体の形状 96 通りも通りました。

全件を再比較するには、出力ファイルを分けて次のコマンドを各版で実行します。入力全体のハッシュは、ID 順に並べた `test_id inputs_sha256` の各行を空白 1 個で区切り、各行末に LF を付けて UTF-8 で計算します。

```sh
python3 tools/run_kirimasim.py --kirimasim "$KIRIMASIM" \
  --include "$KIRIMASIM_INCLUDE" --json full.json -j 3
```

<a id="random-checkpoint"></a>

## 2026 年 12 月 22 日 20 時 19 分（日本時間）までのランダム比較

[完了した 622 バッチ](../coverage/qualification/composition-random-20261222.json)は、[kirimasim `e7a1e0c8e`](https://github.com/kurochan001/kirimasim/blob/e7a1e0c8e/tools/random_programs.py) と[テスト側の `f56cbf556`](https://github.com/kurochan001/kirimasim-tests/blob/f56cbf556/tools/run_random_cross.py) を固定して実行しました。バッチ 0 は 20261222000 から 300 シード、バッチ 1〜621 は各 180 シードで 20300000000〜20300111779 を順に使いました。

- RTL は 112,080 本すべてで VM、native 指定、保存 SIR、VM での等価な別表記が一致しました。オブジェクトのプログラムは 112,080 本すべてが 3 方式で独立した Python モデルと一致しました。
- 各バッチの先頭シードを使い、テスト側の 22 モデルで各 6 ケース、各 8 ベクトルを別に比較しました。82,104 ケースすべてが一致しました。
- バッチ 0 から 615 まで 5 バッチおきに Icarus 13.0 とも比較しました。RTL 22,440 本のうち一致 22,382 本、不一致 39 本、`vvp` の内部アサーション停止 11 本、120 秒での時間切れ 8 本でした。

この 58 本を Icarus 14.0 devel `eb2f75a2` で再実行すると、26 本が一致しました。残る 32 本はすべて、最初に差の出たフィールドが除算または剰余を含む連続代入でした。同じ時点で同じ右辺を手続き内から同じ型の変数に代入すると、そのフィールドは Icarus の両版で kirimasim と一致しました。この対照で調べたのは最初の差だけです。kirimasim を `c4081323f` に替えて 58 本を再実行しても、同じ内訳でした。比較記録には各シード、ソースのハッシュ、判定を残しています。

バッチ 0 を再実行するには `KIRIMASIM_SOURCE` に本体のソースディレクトリ、`IVERILOG` にコンパイラの実行ファイルを指定します。差のある 1 本を調べるには `--first` にそのシード、`--count` に 1 を指定します。Icarus と比較しないバッチは `--iverilog` を省きます。

```sh
python3 "$KIRIMASIM_SOURCE/tools/random_programs.py" \
  --kirimasim "$KIRIMASIM" --first 20261222000 --count 300 --jobs 3 \
  --iverilog "$IVERILOG" --out differences

python3 tools/run_random_cross.py --seed 20261222000 --output cross-check \
  --cases 132 --vectors 8 --jobs 3 --kirimasim "$KIRIMASIM" \
  --commit e7a1e0c8ec14e071816d09c5d89eeeda22cd0157 \
  --models $(PYTHONPATH=tools python3 -c 'from random_cross_models import SUPPORTED_PROFILES; print(*SUPPORTED_PROFILES)') \
  --time-budget 180
```
