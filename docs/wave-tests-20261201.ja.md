<a id="waveform-tests-read-with-wellen-2026-12-01"></a>

# wellen で読み戻す波形のテスト（2026-12-01）

[English](wave-tests-20261201.md) / [日本語](wave-tests-20261201.ja.md)

kirimasim の P13 は、波形ビューア Surfer との連携です。Surfer は VCD と FST
を wellen というライブラリで読みます。ここのテストは、そうしたビューアに何が見えるかを確かめます。
各テストを VCD のダンプで1回、FST のダンプで1回実行し、両方のファイルを wellen
で読んで、1つの期待値と比べます（[Issue #110](https://github.com/kurochan001/kirimasim-tests/issues/110)）。
[FST テスト](fst-tests-20261029.ja.md#limits-and-next-tests)が後に回した4項目と、
ビューアで読み違えやすい名前を扱います。

読み手は pywellen 0.25.7（BSD-3-Clause、Python 3.9 以降）を使います。
2026-11-30 に PyPI で確かめ、保守者が承認した版です。下の実行では、macOS（arm64）の
Python 3.14 で使いました。

<a id="the-reader"></a>

## 読み手

`tools/wave_reader.py` は pywellen で VCD か FST のファイルを開き、
同じダンプなら形式によらず同じになるテキストを出します。

```text
timescale=1ns
scope top
scope top.c
var reg 4 top.c.cnt
var real - top.r
t=0 top.c.cnt=0010 top.r=1.5
t=10 top.c.cnt=1001
```

- `timescale` は、ファイルの中の時刻の単位です（21.7.2.3）。
- `scope` の行は、ダンプした変数を持つスコープの名前です。型は出しません。FST
  には独自の型（generate、interface、package）があり、ツールによって使い方が違います。
  VCD のスコープの型は、設計の中で VCD を読み戻すテストが確かめています。
- `var` の行は、型、大きさ、名前です。wellen では real に大きさがありません（`-`）。
  パラメータは出しません。`$dumpvars` がダンプするのは変数で（21.7.1.2）、
  パラメータも並べるかはツールの選択です。
- `t=` の行は、値が変わった時刻ごとに、前に示した値と違う変数を並べます。ベクタは全幅で、
  x と z は小文字で書きます。real は `%.16g` の形です（21.7.2.1）。
- 名前は、スコープの名前と変数の名前をドットでつないだ道筋です。エスケープした識別子の
  バックスラッシュは含めません（5.6.1）。名前の中のドットとスコープの区切りは、
  `scope` の行で見分けられます。

読んでみて分かった wellen の制約は次のとおりです。テストはこれらを避けています。

- 前と同じ値を繰り返す記録は残りません。そのため、`$dumpall` の区間のほとんどは見えません。
- `\c[0]` のように `[n]` で終わる名前は、ビット選択として読まれ、変数は `c` になります。
- real に大きさがありません。
- event には値がありません（幅は 0）。そのため、テキストには宣言は出ますが、起きた時刻は出ません。
  時刻0の `$dumpvars` の区間で event に何を書くかもツールごとに違う（1、0、何も書かない）ので、
  event をダンプするテストは置いていません。
- 存在しないファイルを渡すと pywellen が panic で止まるので、読み手が先にパスを確かめます。

`tools/test_wave_reader.py` は、シミュレータなしで読み手を確かめます。libfst のハーネスの
FST フィクスチャ（`tools/fixtures/fst/simple.fst`）と、同じダンプの VCD テキストを読み、
同じテキストになることを確かめます。libfst のソースツリーも見つかれば、フィクスチャを
`tools/fst_reader.py` でも読み、その出力を読み手の形（`fstapi.h` の型コードを名前に、
名前の前にスコープを付ける）に書き換えて、同じテキストになることを求めます。
pywellen か libfst がなければ、これらのテストは skip します。Check ワークフローには、
どちらも入れていません。

<a id="the-runner"></a>

## ランナー

`tools/run_wave.py` は、`:wave_expected:` を持つテストをすべて実行します。

```text
:wave_expected: @test_x.wave.expected   # tools/wave_reader.py のテキスト
:wave_file: wave.vcd                    # 省略可：$dumpfile のファイル
:wave_formats: vcd                      # 省略可：vcd、fst または両方
```

形式の選び方はシミュレータごとに違います。ファイルの名前は設計が `$dumpfile` で決めます。

| シミュレータ | VCD | FST |
| --- | --- | --- |
| kirimasim | 設計自身のダンプ | `--wave=<file>.fst`。時刻0からすべてをダンプし、設計の `$dumpfile` と `$dumpvars` を無視する |
| Icarus Verilog | `vvp` | `vvp ... -fst`。名前は `$dumpfile` のもの |
| Verilator | `--trace` でビルド | `--trace-fst` でビルド。名前は `$dumpfile` のもの |
| Ghost | 設計自身のダンプ | `--fst <file>.fst` |

kirimasim の `--wave` があるので、FST も確かめるテストは、時刻0に引数なしで `$dumpfile`
と `$dumpvars` を呼びます。これは `--wave` と同じものを選びます。Verilator の FST の書き手は
liblz4 を使います。Homebrew の macOS では `CPATH=/opt/homebrew/include` と
`LIBRARY_PATH=/opt/homebrew/lib` を設定します。Ghost は、`tools/run_ghost.py` と同じく
非公開のプロファイルの引数と環境変数で動かします。記録に残すのは実行ファイルとプロファイルの
ハッシュだけで、不一致の理由も、テキストのどの行が違うかだけを書き、中身は書きません。

ファイルは求めた形式でなければならず、実行は終了コード 0（または `:expected_exit:` の値）
で終わらなければなりません。標準出力は、いつもどおりこれらのテストを実行するシミュレーションの
ランナーに任せます。`--json` は、ほかのランナーと同じく、各テストの入力の指紋とランナーの
ダイジェストを記録します。入力の指紋が含まない `:wave_expected:` のファイルのダイジェストも
テストごとに記録し、読み手のダイジェストと pywellen の版は `configuration` に入れます。
記録は `coverage/results/` ではなく [`coverage/wave/`](../coverage/wave/) に置きます。
網羅率の報告は `coverage/results/` のファイルをすべて読むからです。

```sh
python3 tools/run_wave.py --simulator kirimasim --exe /path/to/kirimasim
python3 tools/run_wave.py --simulator icarus --exe /path/to/iverilog
python3 tools/run_wave.py --simulator verilator --exe /path/to/verilator
python3 tools/run_wave.py --simulator ghost --exe /path/to/simulator \
  --profile /path/to/profile.json
```

`tools/test_wave_runner.py` は、代わりのシミュレータでランナーを確かめます。

<a id="tests"></a>

## テスト

13本は `tests/ch21/` に手で書きました。この本数なら `generators/` の生成器は要りませんでした。
同じ日の後から加えた6本は、設計の中で VCD を読む既存のテストが確かめていない境界を見ます。
既存のテストが求めるのは、var type が 21.7.2.1 の一覧のどれかであることだけで、`$dumpvars` の
段数も 0 と 1 しか使っていません。
各テストのコメントに、規格が決める部分と、ツールに任された部分を書いています。

| テスト | 確かめること | 形式 |
| --- | --- | --- |
| [`test_wave_hierarchy_and_variable_count`](../tests/ch21/test_wave_hierarchy_and_variable_count.sv) | トップの下のモジュールインスタンスと名前付きブロック、21.7.5 の VCD の型を持つ7個の変数、ダンプしない非パック配列 | VCD、FST |
| [`test_wave_values_four_state_and_real`](../tests/ch21/test_wave_values_four_state_and_real.sv) | x と z を含む1ビットとベクタの値、real、`$dumpvars` のタイムステップの終わりの値 | VCD、FST |
| [`test_wave_dump_off_on_all_flush_timing`](../tests/ch21/test_wave_dump_off_on_all_flush_timing.sv) | `$dumpoff` からの x、`$dumpon` までは変化なし、`$dumpon` の時刻の値、`$dumpall` と `$dumpflush` では変化なし | VCD、FST |
| [`test_wave_dump_limit_stops_changes`](../tests/ch21/test_wave_dump_limit_stops_changes.sv) | ファイルが `$dumplimit` を超えた後は変化なし | VCD |
| [`test_wave_viewer_sensitive_names`](../tests/ch21/test_wave_viewer_sensitive_names.sv) | ドットやドル記号を含むエスケープした名前、エスケープしたインスタンス名、ループと if の generate ブロック、interface と program のインスタンス、2次元のパック配列 | VCD、FST |
| [`test_wave_alias_nets_share_values`](../tests/ch21/test_wave_alias_nets_share_values.sv) | `alias` で結んだネットの両方の名前と、1つのネットの値 | VCD、FST |
| [`test_wave_vcd_var_types_of_net_kinds`](../tests/ch21/test_wave_vcd_var_types_of_net_kinds.sv) | ネットの種類ごとの var type と、`wire` になる `uwire`。wired、pull、supply のネットの解決後の値 | VCD、FST |
| [`test_wave_vcd_var_type_of_time_variable`](../tests/ch21/test_wave_vcd_var_type_of_time_variable.sv) | `time` 64 になる `time` の変数と、比べる `integer` と `real` | VCD、FST |
| [`test_wave_dumpvars_level_two_and_added_variable`](../tests/ch21/test_wave_dumpvars_level_two_and_added_variable.sv) | 段数 2 の `$dumpvars` が孫の手前で止まり、同じ時刻の2つめの呼び出しがより深い変数を1つ加える | VCD |
| [`test_wave_hierarchical_write_changes_one_instance`](../tests/ch21/test_wave_hierarchical_write_changes_one_instance.sv) | 階層名による代入は1つのインスタンスの変数だけを変え、別のインスタンスの同じ変数は変えない | VCD、FST |
| [`test_wave_interface_port_is_not_a_dumped_variable`](../tests/ch21/test_wave_interface_port_is_not_a_dumped_variable.sv) | インターフェースのポートはダンプせず、ポートを通した書き込みはインターフェースの変数の変化としてダンプする | VCD、FST |
| [`test_wave_automatic_block_variables_are_not_dumped`](../tests/ch21/test_wave_automatic_block_variables_are_not_dumped.sv) | static な手続きのブロックで `automatic` と宣言した変数（クラスハンドルを含む）はダンプせず、`static` の変数はダンプする | VCD、FST |
| [`test_wave_dumpon_dumps_values_written_through_hierarchical_names`](../tests/ch21/test_wave_dumpon_dumps_values_written_through_hierarchical_names.sv) | ダンプを止めている間に、階層名や階層名でのタスク呼び出しで別のインスタンスから書いた値も、インスタンスの中で書いた値も、`$dumpon` がダンプする（2026-12-02 追加） | VCD、FST |

FST のノートの4項目めの、同じ設計の VCD と FST が、一方の形式にしかない部分を除いて
同じになることは、すべてのテストで確かめています。1つの期待値が両方のファイルに一致しなければならないからです。

ファイルの大きさが決まっているのは VCD のテキストだけなので、`$dumplimit` は VCD だけで
確かめます。`$dumpfile` そのものは FST では確かめません。kirimasim の `--wave` が無視するからです。

<a id="results-2026-12-01"></a>

## 結果（2026-12-01）

| テスト | kirimasim `9d87e712` | Icarus Verilog 13.0 | Verilator 5.054 | Ghost | Ghost（後のビルド） |
| --- | --- | --- | --- | --- | --- |
| `test_wave_hierarchy_and_variable_count` | 合格 | 合格 | 不合格 | 不合格（FST） | 合格 |
| `test_wave_values_four_state_and_real` | 合格 | 合格 | 不合格 | 不合格（FST） | 合格 |
| `test_wave_dump_off_on_all_flush_timing` | 合格 | 合格 | 不合格 | 不合格（FST） | 合格 |
| `test_wave_dump_limit_stops_changes` | 合格 | 合格 | 不合格 | 合格 | 合格 |
| `test_wave_viewer_sensitive_names` | 不合格（FST） | 合格 | 不合格 | 不合格 | 不合格（FST） |
| `test_wave_alias_nets_share_values` | 合格 | 不合格（`alias` なし） | 不合格 | 不合格（FST） | 合格 |
| `test_wave_vcd_var_types_of_net_kinds` | 合格 | 不合格 | 不合格 | 不合格（FST） | 不合格（FST） |
| `test_wave_vcd_var_type_of_time_variable` | 合格 | 不合格 | 不合格 | 不合格（FST） | 不合格（FST） |
| `test_wave_dumpvars_level_two_and_added_variable` | 合格 | 合格 | 不合格 | 不合格 | 合格 |
| `test_wave_hierarchical_write_changes_one_instance` | 合格 | 合格 | 不合格 | 不合格 | 合格 |
| `test_wave_interface_port_is_not_a_dumped_variable` | 合格 | 不合格（インターフェースのポートなし） | 不合格 | 不合格 | 合格 |
| `test_wave_automatic_block_variables_are_not_dumped` | 合格 | 不合格（static なブロックの `automatic` なし） | 不合格 | 不合格 | 合格 |

記録：[kirimasim](../coverage/wave/wave-20261201-kirimasim-9d87e712.json)（最初の `6703a5b0` での6本の実行は[こちら](../coverage/wave/wave-20261201-kirimasim-6703a5b0.json)）、
[Icarus Verilog 13.0](../coverage/wave/wave-20261201-icarus13.json)、
[Verilator 5.054](../coverage/wave/wave-20261201-verilator5.054.json)、
[Ghost](../coverage/wave/wave-20261201-ghost.json)、
[Ghost（後のビルド）](../coverage/wave/wave-20261201-ghost-59b6819e.json)、
[Ghost（2026-12-02 のビルド）](../coverage/wave/wave-20261202-ghost-a6bccd89.json)。

- **kirimasim:** FST では、エスケープしたインスタンス名 `\u.x` を、バックスラッシュと
  名前を終える空白ごと（`\u.x `）書きます。そのため、ビューアには `u.x `（空白付き）という
  スコープが見えます。空白は名前に含まれません（5.6.1）。VCD のファイルは正しいです。
- **Icarus Verilog 13.0** は `alias` に対応していません。すべてのネットを `wire` と書き、
  `tri0` と `tri1` のネットを書かず、`time` の変数を大きさ64の `reg` と書きます
  （[差異](simulator-differences.ja.md#waveforms-read-with-wellen-2026-12-01)）。`$dumplimit` に達すると標準出力にも
  警告を出すので、ダンプは正しいものの、シミュレーションのランナーではそのテストが一致しません。
  FST のファイルには変数のない `$unit` のスコープが加わり、パラメータも並びます。
  読み手はどちらも出しません。
- **Verilator 5.054** は、VCD ですべての変数を `wire` と書き、非パック配列も書き、
  `$dumpoff` と `$dumplimit` を無視します
  （[差異](simulator-differences.ja.md#waveforms-read-with-wellen-2026-12-01)）。
  FST では SystemVerilog の型（`logic`、`int`、`bit`）を書きます。FST ではこれも許されますが、
  テストは FST でも 21.7.5 の VCD の型を期待します。Verilator は2値のシミュレータです。
- **Ghost** は、設計自身のダンプの VCD では7本が期待どおりでした。階層名で1つのインスタンスの
  変数に代入すると、シミュレーションでは別のインスタンスの値は変わらないのに、ダンプには同じモジュールの
  すべてのインスタンスの同じ変数の変化として書きます。インターフェースのポートを通した書き込みは
  まったくダンプせず、ポートそのものを値が x の wire としてダンプします。static なブロックで
  `automatic` と宣言した変数をダンプし、クラスハンドルを1ビットの reg としてダンプします。VCD では、ドットを含む
  エスケープしたインスタンス名を入れ子のスコープに分け、パラメータを `reg` の変数として書きます。
  `--fst` のダンプでは、名前付きブロックのスコープを省き、非パック配列を書き、設計自身の
  `$dumpvars` と一緒に使うとすべてのスコープと変数を2重に宣言します。非公開 Issue #4077〜#4084
  として報告しました（#4082 は波形以外の Issue です）。
- **Ghost の後のビルド**（#4077〜#4084 の修正後）は、9本で両方の形式が一致しました。FST では
  まだ、`supply0`、`supply1`、`tri`、`tri0`、`tri1`、`triand`、`trior` のネットと `time` の変数を
  `wire` と宣言し、generate ブロックとその中のインスタンスを `gen[0].u` という1つのスコープに
  まとめます。どちらも VCD は正しいです。非公開 Issue #4086 と #4087 として報告しました。
- **Ghost の 2026-12-02 のビルド**（#4086 と #4087 の修正後）は、12本すべてで両方の形式が
  一致しました。

シミュレーションのランナーでは、kirimasim と Ghost が12本すべて、Icarus Verilog 13.0 が8本の
標準出力に一致しました。そのうち6本は、Icarus Verilog 13.0 が期待どおりの VCD と FST も書いたので、
`:oracle:` に `iverilog@13.0` を挙げています。残りの6本は `spec` だけです。

<a id="results-2026-12-02"></a>

## 結果（2026-12-02）

13本目のテストを 2026-12-02 に加え、13本すべてをその日のビルドで流し直しました。

| テスト | kirimasim `4133d0df` | Icarus Verilog 13.0 | Verilator 5.054 | Ghost（2026-12-02 のビルド） |
| --- | --- | --- | --- | --- |
| `test_wave_hierarchy_and_variable_count` | 合格 | 合格 | 不合格 | 合格 |
| `test_wave_values_four_state_and_real` | 合格 | 合格 | 不合格 | 合格 |
| `test_wave_dump_off_on_all_flush_timing` | 合格 | 合格 | 不合格 | 合格 |
| `test_wave_dump_limit_stops_changes` | 合格 | 合格 | 不合格（VCD） | 合格 |
| `test_wave_viewer_sensitive_names` | 不合格（FST） | 合格 | 不合格 | 合格 |
| `test_wave_alias_nets_share_values` | 合格 | 不合格（コンパイル） | 不合格 | 合格 |
| `test_wave_vcd_var_types_of_net_kinds` | 合格 | 不合格 | 不合格 | 合格 |
| `test_wave_vcd_var_type_of_time_variable` | 合格 | 不合格 | 不合格（VCD） | 合格 |
| `test_wave_dumpvars_level_two_and_added_variable` | 合格 | 合格 | 不合格（VCD） | 合格 |
| `test_wave_hierarchical_write_changes_one_instance` | 合格 | 合格 | 不合格 | 合格 |
| `test_wave_interface_port_is_not_a_dumped_variable` | 合格 | 不合格（コンパイル） | 不合格 | 合格 |
| `test_wave_automatic_block_variables_are_not_dumped` | 合格 | 不合格（コンパイル） | 不合格 | 合格 |
| `test_wave_dumpon_dumps_values_written_through_hierarchical_names` | 合格 | 合格 | 不合格 | 不合格（VCD） |
記録：[kirimasim](../coverage/wave/wave-20261202-kirimasim-4133d0df.json)、
[Icarus Verilog 13.0](../coverage/wave/wave-20261202-icarus13.json)、
[Verilator 5.054](../coverage/wave/wave-20261202-verilator5.054.json)、
[Ghost](../coverage/wave/wave-20261202-ghost-a6bccd89.json)。

- **kirimasim `4133d0df`** は、FST でまだエスケープしたインスタンス名 `\u.x` を名前を終える空白ごと書きます
  （kirimasim #147）。
- **Icarus Verilog 13.0** と **Verilator 5.054** の結果は 2026-12-01 と同じです。Icarus Verilog は新しいテストに
  一致したので、`iverilog@13.0` を挙げています。
- **Ghost** は新しいテストの FST を正しく書きますが、VCD では `$dumpon` の後も `first.v` に `$dumpoff` の前の値を
  書きます。ダンプを止めている間に階層名で書いた値が VCD の書き手に届かず、シミュレーションの値は新しいままです。
  階層名の書き込みの Issue を直した時に入ったもので、非公開 Issue #4093 として報告しました。

<a id="results-2026-12-03"></a>

## 結果（2026-12-03）

- kirimasim `e8812898f6c5` は13本中12本が一致しました。FST のエスケープされたスコープ名に末尾の空白が残る問題は再現しました。[実行証跡](../coverage/wave/wave-20261203-kirimasim-e8812898.json)・[kirimasim #147](https://github.com/kurochan001/kirimasim/issues/147)
- Ghost は13本すべて、Icarus Verilog 13.0 は13本中8本が一致しました。リーダーとランナーの単体テストは、libfst との突き合わせを含む17件すべてが成功しました。[Ghost の結果](../coverage/wave/wave-20261203-ghost.json)・[Icarus の結果](../coverage/wave/wave-20261203-icarus.json)

<a id="results-2026-12-05"></a>

## 結果（2026-12-05）

- kirimasim `402f217b5605`（0.4.1）は13本中12本が一致しました。FST のエスケープされたスコープ名に末尾の空白が残る問題は、まだ再現します（kirimasim #147）。[実行証跡](../coverage/wave/wave-20261205-kirimasim-402f217b.json)
- Ghost のビルド `bab5ba40edd9` は13本すべて、Icarus Verilog 13.0 は前回と同じ8本が一致しました。リーダーとランナーの単体テストは、pywellen 0.25.7 で、libfst との突き合わせを含む20件すべてが成功しました。[Ghost の結果](../coverage/wave/wave-20261205-ghost.json)・[Icarus の結果](../coverage/wave/wave-20261205-icarus.json)

<a id="surfer-wcp-2026-12-05"></a>

## Surfer と WCP（2026-12-05）

実物の Surfer に対する WCP のスモークテストに何が要るかを確かめました。Surfer 0.7.0 は、macOS arm64 の Homebrew のビルドと、リリースの Linux x86-64 版（Ubuntu 24.04 のコンテナでエミュレーション）で動かしました。相手は、この確認のために書いた小さな TCP の待ち受けで、入力は Icarus Verilog 13.0 の VCD です。Surfer の WCP の定義は読みましたが、コードは写していません。読んだのは、タグ `v0.7.0` の `surfer-wcp/src/proto.rs` と `libsurfer/src/wcp/wcp_handler.rs` です。

- `surfer --wcp-initiate PORT` で、Surfer は PORT で待ち受けているクライアントにつなぎます。メッセージは、NUL バイトで終わる JSON のオブジェクトです。クライアントが先に、扱うイベントを挙げた greeting を送り、Surfer が自分の greeting を返します。
- 次の命令が両方のプラットフォームで動きました。`load` は `ack` を返し、続けてイベント `waveforms_loaded` を送ります。`add_variables`、`get_item_list`、`get_item_info`、`set_cursor`、`add_markers`、`set_viewport_range`、`add_scope`、`remove_items` も動きました。`shutdown` は返事をせずに Surfer を終わらせます。項目の ID は1から振られ、`get_item_info` はベクタを `count [3:0]` のように宣言した範囲付きの名前で返します。
- Surfer の greeting が挙げる名前のうち3つは、Surfer 自身の読み取りが受け付けません。`cursor_set`、`clear_item`、`set_viewport_range_to` です。受け付ける名前は `set_cursor`、`remove_items`、`set_viewport_range` です。読めないメッセージを受け取ると、エラーを返さずに接続を切ります。`shutdown` は受け付けますが、一覧にはありません。クライアントは greeting の一覧ではなく、受け付ける名前を使う必要があります。
- 画面がないと、Surfer は起動の時点で止まります。`DISPLAY` も `WAYLAND_DISPLAY` もない Linux では、終了コード101で panic します（`neither WAYLAND_DISPLAY nor WAYLAND_SOCKET nor DISPLAY is set.`）。`surfer server` は、波形ファイルを別のマシンの Surfer に配るもので、画面なしで WCP を受ける仕組みではありません。Xvfb の下では、Mesa のソフトウェア描画で、上の一連の操作が macOS と同じく動きました。したがって、画面のない Linux のマシンでも、先に Xvfb を起動すればスモークテストを動かせます。

<a id="not-covered"></a>

## まだ扱っていないこと

- Check ワークフローも Nightly も `tools/run_wave.py` を実行しません。どちらにも pywellen
  を入れていないからです。
- 後の段階は kirimasim 側を待つもので、[#130](https://github.com/kurochan001/kirimasim-tests/issues/130)
  に移しました。1つは、実物の Surfer に対する WCP のスモークテスト（P13 M2）で、Xvfb の下で
  動かせます（[上記](#surfer-wcp-2026-12-05)）。もう1つは、CDSP ブリッジの `query_interval` の値を、
  同じ実行の FST を wellen で読んだ値と比べるテスト（P13 M4）です。
