# kirimasim-tests

本プロジェクトの開発に AI を利用しています。人が仕様と変更の採否を判断します。[AI 開発方針](AI_POLICY.ja.md)

[English](README.md)

[1本試す](#quick-start) · [テスト一覧](docs/tests/README.ja.md) · [Nightly](#nightly-results) · [実行リファレンス](docs/suite-reference.ja.md) · [資料一覧](docs/README.ja.md) · [履歴](docs/history.ja.md)

[![Check](https://github.com/kurochan001/kirimasim-tests/actions/workflows/check.yml/badge.svg)](https://github.com/kurochan001/kirimasim-tests/actions/workflows/check.yml)
[![Nightly](https://github.com/kurochan001/kirimasim-tests/actions/workflows/nightly.yml/badge.svg)](https://github.com/kurochan001/kirimasim-tests/actions/workflows/nightly.yml)
[![Speed benchmarks](https://github.com/kurochan001/kirimasim-tests/actions/workflows/benchmark.yml/badge.svg)](https://github.com/kurochan001/kirimasim-tests/actions/workflows/benchmark.yml)
[![License: Apache-2.0 WITH LLVM-exception](https://img.shields.io/badge/license-Apache--2.0%20WITH%20LLVM--exception-blue)](LICENSE)

### 商用シミュレータおよびその他の商用EDAツールの取り扱い

商用製品のライセンス契約では、リバースエンジニアリング、競合製品の開発を目的とした利用、比較・評価結果の公開などが制限されている場合があります。

本プロジェクトでは、ライセンス契約への抵触を防ぎ、開発の独立性と検証の再現性を確保するため、個々の製品のライセンス条件にかかわらず、以下の行為を禁止します。

- 本プロジェクトの開発・調査・比較・検証を目的として、商用シミュレータやその他の商用EDAツールを実行すること
- これらの製品との動作・性能・実行結果の比較
- リバースエンジニアリングや内部動作の調査
- 上記の行為を第三者に依頼すること
- これらの製品の出力や診断情報を利用・投稿すること

第三者が取得した結果や、匿名化した抜粋・要約も禁止の対象です。ファイルの添付や外部リンクによる共有も禁止します。

実装や検証の根拠には、公開された規格・仕様、自作の最小再現例、解析解、独立した参照モデル、[プロジェクトが認めたオープンソースツール](docs/OPEN_SOURCE_TOOLS.ja.md)を使用してください。

## プロジェクトの概要

**IEEE 1800-2023 SystemVerilog** のシミュレーション動作を検証するテストスイートです。各テストに根拠となる条項と、期待する出力・診断・拒否条件を記載しています。[kirimasim](https://github.com/kurochan001/kirimasim) を含む5つのシミュレータで同じテストを比較できます。

<a id="test-progress"></a>

## テストの進捗

38章に **23,224本** を収録しています。内訳は[シミュレーション22,952本と形式検証272本](#contents)です。[要求台帳](coverage/README.md)の12,332件のうち、テストの観測内容をレビューして対応付けた要求は **12,327件（99.96%）** です。

| 測定範囲 | 実行確認率（全環境） | うち公開3ツールでの確認率 |
| --- | ---: | ---: |
| [2026-12-30の再測定](docs/nightly-results.md#latest-verified-checkpoint) | 10,149件（82.30%） | 5,782件（46.89%） |
| [有効な保存記録の累積](docs/behavior-coverage-summary.md) | **11,173件（90.60%）** | **6,810件（55.22%）** |

再測定では、スイート `eea292de2` の[Nightly（5シミュレータ）](https://github.com/kurochan001/kirimasim-tests/actions/runs/52703142780)と[SymbiYosys v0.68（272本すべて合格）](coverage/results/formal-recheck-20261230-sby.json)の結果を使いました。公開3ツールは Icarus Verilog、Verilator、SymbiYosys です。どちらの列も合格を確認した要求を重複なく数え、出所を確認できない結果は除外しています。

割合は全12,332件を分母とする暫定値です。解釈を保留している[同名セルの扱い1件](docs/portable-fixtures-20261216.md#bindings)と[program とインターフェースのVPI上の関係4件](docs/vpi-program-interface-port-interpretation.md#program-interface-port-ownership)も含めています。規格との照合はAIが行い、[人による独立レビュー](docs/review-sample.md)は未実施です。

下の図は[公開済みの最新Nightly](https://github.com/kurochan001/kirimasim-tests/blob/results/README.ja.md)のシミュレーション結果です。形式検証と過去の実行は含みません。

[![Nightlyの要求カバレッジ、5シミュレータの結果と規格適合テスト一致率](https://raw.githubusercontent.com/kurochan001/kirimasim-tests/results/charts/suite-progress.ja.svg)](https://github.com/kurochan001/kirimasim-tests/blob/results/README.ja.md)

<a id="quick-start"></a>

## 1本試す

Python 3.12 以降と Icarus Verilog 13.0 を用意し、`iverilog` と `vvp` にパスを通します。リポジトリのルートで次のコマンドを実行します。

```sh
python3 tools/run_icarus.py tests/ch10/test_declaration_initialization_is_not_driver.sv
```

成功すると `1/1 tests match` と表示されます。[このテスト](tests/ch10/test_declaration_initialization_is_not_driver.sv)では、初期化に使った値を後から変更しても、初期化した変数の値は [2回とも7](tests/ch10/test_declaration_initialization_is_not_driver.expected) のままです。[テストの読み解き](docs/faq.md#q49-read-a-real-test)・[ほかのランナーでの実行](#running-the-suite)も参照してください。

<a id="how-the-suite-fits-together"></a>

## スイートの全体像

![IEEE 1800-2023の条項から、テストと要求の台帳を作る。シミュレータごとのランナーが同じテストを同じ期待結果と照合し、結果をCheck・Nightly・保存した実行記録の三つに使う。](docs/diagrams/suite-overview.ja.svg)

このスイートでは、数種類の検査を組み合わせています。検査ごとに、期待結果の出どころと、結果を何に数えるかが違います。

| 検査の種類 | 答える問い | 期待結果の出どころ | 何に数えるか |
| --- | --- | --- | --- |
| [合法な設計](#how-a-test-is-judged)（`tests/chNN/`） | 出力が引用条項に従うか | 条項。可能なら固定版で確認 | テスト数・一致率・要求カバレッジ |
| [不正な設計](#how-a-test-is-judged)（`:should_fail_because:`） | 意図した理由で拒否するか | 条項とエラーの位置 | 同上 |
| [生成したテスト](#generated-tests)（`tests/gen/`） | 一つの規則が、多数の小さな変形や機能の組合せでも成り立つか | 条項から書いたPythonの参照モデル | 同上。機能の交差には[専用の報告](docs/interaction-verification.md)もある |
| [フォーマルテスト](#symbiyosys)（`:type: formal`） | SVAの規則を別々に書いた二つのモデルが、対象範囲の全入力で一致するか | もう一方のモデル | テスト数と要求カバレッジ。シミュレータの一致率には数えない |
| [ランダム比較](docs/random-cross-verification.md) | ほかの値や操作順でも一致するか | Pythonの参照モデル | 数えない。kirimasimで有効な合格でないケースがあると、そのNightlyジョブが失敗する |
| [メタモルフィック検査](docs/metamorphic.md) | 意味を変えない変換をしても出力が同じか | なし。2回の実行どうしを比べる | 数えない |
| [抽き取りレビュー](docs/review-sample.md) | 誤った期待結果がどれだけあり得るか | 規格を読む人 | 数えない。誤り率の上限を求める |

テストや資料を変えるときは、[スイートの変更手順](docs/changing-the-suite.ja.md)に従ってください。変更の種類ごとに、更新するものと実行する検査をまとめています。

<a id="contents"></a>

## 収録内容

`:oracle:` の列は、期待結果を確認した固定版ごとの本数です。両方で確認済みの場合は Icarus に1回だけ数えます。**「規格のみ」8,936本** には、形式検証専用272本と、`:oracle:` に固定版の記載がないシミュレーション8,664本が含まれます。

[12月30日のNightly](docs/nightly-results.md#latest-verified-checkpoint)では、この8,664本のうち **8,599本** が少なくとも1つの開発版で一致しました。開発版での一致は固定版の確認数に含めていません。

<details>
<summary>章別・固定版別の収録本数を表示</summary>

<!-- suite-stats:begin -->
スイートには38章にわたり**23224本のテスト**があります。 うち15289本は自動生成です。生成器ごとの本数と対象は[生成器カタログ](docs/generators.ja.md)で確認できます。

| 期待結果の確認元 | テスト数 |
| --- | ---: |
| Icarus Verilog 13.0（`:oracle:`に`iverilog@13.0`） | 10585 |
| Verilator 5.052か5.054（Icarus Verilog 13.0のoracle登録なし） | 3702 |
| 規格のみ（固定リリースのシミュレータのoracle登録なし） | 8937 |

6175本はx/z値に依存します（`:fourstate: yes`）。1318本がCコードを含みます。DPIを使うのは501本（`:dpi_c:`）、VPIを使うのは822本（`:vpi_c:`）で、両方を使うテストもあります。3158本はシミュレータが拒否すべき不正な設計です（`:should_fail_because:`）。187本はシミュレーションの終了コードを確認します（`:expected_exit:`）。実行条件の指定は、追加ソース・インクルードファイル指定127本（`:files:`）、マクロ定義5本（`:defines:`）、インクルードディレクトリ指定9本（`:incdirs:`）、トップレベルのモジュールまたは構成指定249本（`:top_module:`）、実行時引数1318本（`:args:`）です。すべてのテストをAIモデルが規格と照合しました（`:spec_check: ai`）。人による照合はまだありません。

| 章 | 題名 | テスト数 | Icarus | Verilator | 規格のみ |
| ---: | --- | ---: | ---: | ---: | ---: |
| 3 | 設計と検証の構成要素 | 166 | 124 | 15 | 27 |
| 4 | スケジューリングの意味論 | 487 | 446 | 8 | 33 |
| 5 | 字句規則 | 533 | 448 | 31 | 54 |
| 6 | データ型 | 1883 | 749 | 304 | 830 |
| 7 | 集合データ型 | 2575 | 419 | 698 | 1458 |
| 8 | クラス | 648 | 79 | 294 | 275 |
| 9 | プロセス | 777 | 635 | 59 | 83 |
| 10 | 代入文 | 1360 | 648 | 123 | 589 |
| 11 | 演算子と式 | 3774 | 2340 | 262 | 1172 |
| 12 | 手続き型プログラミング文 | 441 | 216 | 83 | 142 |
| 13 | タスクと関数（サブルーチン） | 813 | 335 | 300 | 178 |
| 14 | クロッキングブロック | 206 |  | 135 | 71 |
| 15 | プロセス間の同期と通信 | 218 | 3 | 69 | 146 |
| 16 | アサーション | 902 | 32 | 141 | 729 |
| 17 | チェッカー | 145 |  | 49 | 96 |
| 18 | 制約付き乱数値の生成 | 318 | 4 | 152 | 162 |
| 19 | 機能カバレッジ | 263 |  | 81 | 182 |
| 20 | ユーティリティ用システムタスク・関数 | 1092 | 554 | 163 | 375 |
| 21 | 入出力用システムタスク・関数 | 1298 | 803 | 153 | 342 |
| 22 | コンパイラ指令 | 1332 | 1245 | 42 | 45 |
| 23 | モジュールと階層 | 625 | 371 | 59 | 195 |
| 24 | プログラム | 236 | 38 | 44 | 154 |
| 25 | インターフェース | 289 | 91 | 130 | 68 |
| 26 | パッケージ | 273 | 98 | 73 | 102 |
| 27 | generate構文 | 296 | 238 | 22 | 36 |
| 28 | ゲートレベル・スイッチレベルのモデリング | 424 | 329 | 3 | 92 |
| 29 | ユーザー定義プリミティブ | 148 | 97 | 14 | 37 |
| 30 | specifyブロック | 74 | 38 | 1 | 35 |
| 31 | タイミング検査 | 94 | 21 | 1 | 72 |
| 32 | 標準遅延形式によるバックアノテーション | 83 | 19 |  | 64 |
| 33 | 設計内容の構成指定 | 112 | 7 | 9 | 96 |
| 34 | 保護エンベロープ | 59 | 31 | 2 | 26 |
| 35 | 直接プログラミングインターフェース（DPI） | 492 |  | 145 | 347 |
| 36 | プログラミング言語インターフェース（PLI/VPI）の概要 | 105 | 36 | 22 | 47 |
| 37 | VPIオブジェクトモデル図 | 307 | 20 | 1 | 286 |
| 38 | VPIルーチンの定義 | 279 | 70 | 10 | 199 |
| 39 | アサーションAPI | 51 |  | 1 | 50 |
| 40 | コードカバレッジの制御とAPI | 46 | 1 | 3 | 42 |
<!-- suite-stats:end -->

</details>

- [条項別の集計](docs/coverage-depth.ja.md)では、対象の末端条項1,095件すべてを各2本以上のテストが直接引用しています。除外理由は[条項一覧](docs/tests/clauses.ja.md)にあります。
- [要求との照合一覧](docs/test-requirement-matching.md)には、観測内容をレビューして対応付けたテストが7,530本あります。複数のテストで1件の要求を確認するときは、同じ実行で全件の合格が必要です。
- [テスト別の解釈台帳](docs/interpretation-splits.md)とは別に、[要求台帳](docs/behavior-coverage-summary.md)では [VPIの所有関係](docs/vpi-program-interface-port-interpretation.md)の4件と[同名セルの重複定義](docs/portable-fixtures-20261216.md#bindings)の1件を保留しています。
- [IEEE 1800-2023で加わった機能](docs/sv2023-features.md)から、機能ごとのテストと要求を確認できます。

<a id="interaction-comparison"></a>

<a id="feature-interactions"></a>

### 機能間クロス検証

[章間マトリクス](docs/chapter-cross-matrix.md)では、**197通りの章の組み合わせ** を扱います。12月30日のNightlyでは、[kirimasim `117423ec16d3`](coverage/results/nightly-52703142780-kirimasim.json) で**115モデルの選択テスト4,583本すべてが一致**しました。[選択計画](coverage/interaction-summary/plan.json)は2因子の組み合わせに、重点的に調べる高次の組み合わせと境界条件を加えています。1モデルが複数のセルに載る場合があります。

[モデルの設計](docs/interaction-verification.md) · [実行結果](docs/interaction-coverage.md) · [モデルのない章対](docs/chapter-cross-triage.md) · [モデルの追加手順](docs/interaction-verification-method.md)

<a id="nightly-results"></a>

## Nightlyの結果

[Nightly](.github/workflows/nightly.yml)は毎日19:23 UTC（翌日04:23 JST）に開始予定です。各開発版でシミュレーションを実行し、[`results` ブランチ](https://github.com/kurochan001/kirimasim-tests/blob/results/README.ja.md)に公開します。形式検証は別に実行します。[Nightlyの要求集計](https://github.com/kurochan001/kirimasim-tests/blob/results/behavior-coverage-summary.md)は、その回の結果だけを使います。

冒頭の進捗図では欠測を明示します。章別の図と公開レポートの結果表では、シミュレータごとに最新の保存結果を使うため、実行日が異なる場合があります。規格適合テスト一致率は、解釈保留の2本を独立したVPIプローブ2本に置き換え、他ツール専用のテストを除いて計算します。規格機能の未対応は分母に残します。

![期待結果に一致するテスト数](https://raw.githubusercontent.com/kurochan001/kirimasim-tests/results/charts/overview.ja.svg)

<a id="by-chapter"></a>

### 章別の結果

各セルには、一致数をその章の記録本数で割った割合を示します。既知の差異と未対応も分母に含みます。[結果の読み方](docs/nightly-results.md)

[![章別の一致テスト数](https://raw.githubusercontent.com/kurochan001/kirimasim-tests/results/charts/chapters.ja.svg)](https://raw.githubusercontent.com/kurochan001/kirimasim-tests/results/charts/chapters.ja.svg)

<a id="result-statuses"></a>

### 結果の分類

| JSON | 意味 |
| --- | --- |
| `pass`（一致） | 出力と指定の検査が一致したか、不正な設計を期待どおり拒否した。 |
| `fail`（不一致） | 結果の相違、必要な診断の欠落、下の区分に該当しないビルド・実行の失敗。 |
| `known`（既知の差異） | Icarus で `iverilog@13.0` がない場合、Verilator で `verilator@5.052` がない場合の不一致。kirimasim では他のシミュレータ専用の期待値しかない場合も含む。 |
| `unsupported`（未対応） | 機能や必要な実行環境を利用できない。Lyra の VPI など、実行前に除外したテストも含む。 |

[個別テストの確認手順](docs/faq.md#q9-what-do-match-differ-known-difference-and-unsupported-mean) · [Nightlyが成功しても不一致が残る理由](docs/faq.md#q11-why-can-nightly-be-green-with-differ-results)

<a id="simulation-speed"></a>

## シミュレーション速度

日次グラフは、25種類の設計で測った所要時間比（kirimasim ÷ Icarus Verilog 14 devel）の幾何平均です。小さいほど高速で、1種類でも比較できない日は欠測になります。週次の大規模テストと調整に使わない検証用の測定は別集計です。

[![日次25種類の総合所要時間比：小さいほど高速](https://raw.githubusercontent.com/kurochan001/kirimasim-tests/benchmark-results/charts/daily-icarus14.svg)](https://github.com/kurochan001/kirimasim-tests/blob/benchmark-results/README.ja.md)

[測定方法](docs/daily-benchmark.ja.md) · [ベンチマークの定義](bench/daily.json) · [シミュレータ本体のベンチマーク](https://github.com/kurochan001/kirimasim/tree/main/bench)

<a id="layout"></a>

## ディレクトリ構成

[`tests/`](tests/) に設計と期待結果、[`generators/`](generators/) に生成器、[`tools/`](tools/) にランナーと検査ツール、[`coverage/`](coverage/README.md) に台帳と実行記録があります。[ファイル別の案内](docs/suite-reference.ja.md#layout)

<a id="test-format"></a>

## テストの形式

各テストはSystemVerilogのソースと期待する観測結果の組です。[リファレンス](docs/suite-reference.ja.md#test-format)に各フィールドと比較方法をまとめています。

<a id="metadata"></a>

### メタデータ

`:lrm:` は引用条項、`:oracle:` は期待結果の根拠、`:spec_check:` は規格との照合を担当した人またはAIを示します。[全フィールド](docs/suite-reference.ja.md#metadata)

<a id="how-a-test-is-judged"></a>

### 合否の判定方法

ランナーは正規化した出力、終了コード、指定された診断を照合します。不正な設計では、指定した位置で意図した理由により拒否される必要があります。[比較ルール](docs/suite-reference.ja.md#how-a-test-is-judged)

<a id="tests-with-c-code"></a>

### Cコードを伴うテスト

DPI は501本、VPI は821本で、両方を使う5本を重複なく数えるとCコード付きのテストは1,317本です。[Cコードの記述方法](docs/suite-reference.ja.md#tests-with-c-code)

<a id="where-the-expected-outputs-come-from"></a>

### 期待出力の決め方

引用条項から期待結果を決め、Icarus Verilog 13.0 や対象の Verilator 5.052 または 5.054 で確認します。Verilator は2種類のシードを使います。一致した場合も、固定版の登録前に内容をレビューします。[登録基準](docs/suite-reference.ja.md#where-the-expected-outputs-come-from)

<a id="independent-sva-checks-and-formal-models"></a>

### SVAの独立確認とフォーマルモデル

[SVA参照評価器](tools/sva_reference/README.ja.md)はサンプルした入力を評価します。[フォーマルモデル](docs/sva-reference-formal-verification.md)では、同じ規則を独立に記述した二つの実装をモデルの入力範囲で比較します。

<a id="generated-tests"></a>

### 自動生成テスト

[生成器カタログ](docs/generators.ja.md)から対象を探し、生成器を変更して再生成した後、`python3 generators/generate.py --check` で照合します。[再生成の手順](docs/suite-reference.ja.md#generated-tests)

<a id="running-the-suite"></a>

## スイートの実行

リポジトリのルートで実行します。対象を絞るにはテストのパス、シミュレーションを並列実行するには `-j N`、結果を保存するには `--json FILE` を指定します。[ランナー別のオプションと制限](docs/suite-reference.ja.md#running-the-suite)

### Icarus Verilog

```sh
python3 tools/run_icarus.py -j 8
```

シミュレーション全件を実行します。使用する版は `--iverilog-bin DIR` で指定できます。[設定と実行条件](docs/suite-reference.ja.md#icarus-verilog)

### Verilator

```sh
python3 tools/run_verilator.py -j 8
```

既定の対象は `verilator@5.052` のあるテストです。全件は `--all`、`verilator@5.054` の確認には対応する版を使います。[設定と実行条件](docs/suite-reference.ja.md#verilator)

### kirimasim

```sh
python3 tools/run_kirimasim.py --kirimasim /path/to/kirimasim -j 8
```

DPI・VPI のライブラリをビルドして読み込みます。レビュー済みの `$system` 2本は既定で実行せず、`unsupported` として記録します。実行する場合は、信頼できる隔離環境でのみ `--allow-system` を指定してください。[設定と実行条件](docs/suite-reference.ja.md#kirimasim)

### Lyra

```sh
python3 tools/run_lyra.py --lyra /path/to/lyra --commit SHA --cxx c++ -j 8
```

ビルドしたコミットを指定します。DPI は実行し、VPI は未対応に分類します。[設定と実行条件](docs/suite-reference.ja.md#lyra)

### Xezim

```sh
python3 tools/run_xezim.py --xezim /path/to/xezim --include /path/to/xezim/include --commit SHA -j 8
```

実行ファイルと同じビルドのヘッダーを指定します。[設定と実行条件](docs/suite-reference.ja.md#xezim)

### SymbiYosys

```sh
python3 tools/run_sby.py --timeout 300 --json out/formal.json
```

`:type: formal` のテストだけを実行します。全件測定では各ジョブの制限時間を300秒にします。シミュレーションのランナーはこの種別を除外します。[設定と実行条件](docs/suite-reference.ja.md#symbiyosys)

<a id="other-simulators"></a>

### 他のシミュレータ

ランナーを追加する場合は、[実装上の注意](docs/suite-reference.ja.md#other-simulators)と[JSONの形式](tools/suite_results.py)を確認してください。

<a id="recording-and-drawing-results-locally"></a>

### ローカルでの結果記録とグラフ生成

シミュレーションの結果を `--json` で保存し、`tools/results_history.py` でローカル専用のレポートを生成できます。[コマンドと取り込み方法](docs/suite-reference.ja.md#recording-and-drawing-results-locally)

<a id="workflows"></a>

## ワークフロー

- [Check](.github/workflows/check.yml) は固定版での一致、生成物、カバレッジ、日英文書、ツールの単体テストを検査します。Icarus ジョブでは [VCD読み取り](tools/test_vcd_scope_reader.py)の正常3例と異常9例も検査します。
- [Nightly](.github/workflows/nightly.yml) は各シミュレータの結果を公開します。kirimasim では前回の `pass` が `fail` または `unsupported` に変わるとジョブが失敗します。既定の13プロファイルを使う[ランダム比較](docs/random-cross-verification.md)96件も全件合格が必要です。
- [速度ベンチマーク](.github/workflows/benchmark.yml) は独立した測定結果を [`benchmark-results`](https://github.com/kurochan001/kirimasim-tests/blob/benchmark-results/README.ja.md) に公開します。

[各ジョブの詳細](docs/suite-reference.ja.md#workflows) · [結果の読み方](docs/nightly-results.md)

<a id="contributing"></a>

## 変更への参加

Issueとコメントには、商用シミュレータの出力・診断を含めないでください。
添付ファイル・画像・波形・外部リンク・匿名化した抜粋・要約も対象です。
期待する動作はIEEE 1800-2023の条項番号と自作の再現例を使って説明してください。
[投稿方針](docs/faq.md#q45-may-i-post-commercial-simulator-output-or-diagnostics-in-an-issue)を確認し、
投稿前にも方針を表示する[Issueフォーム](.github/ISSUE_TEMPLATE/report.yml)を使ってください。

既存の期待結果を変更・削除・緩和するときは、理由とIEEE 1800-2023の条項を示してください。
規格の本文・図・サンプルコードはコピーせず、自分たちの言葉で動作を説明し、条項番号を引用します。

[変更時のルール](docs/suite-reference.ja.md#contributing) · [更新と検査の手順](docs/changing-the-suite.ja.md) · [FAQ](docs/faq.md) · [用語集](docs/glossary.md) · [引き継ぎ](CODEX-HANDOFF.ja.md)

READMEには現状を、日付付きの実行記録は[履歴](docs/history.ja.md)に記載します。以前の比較表とモデル別の検証メモは[旧READMEの記録](docs/readme-records-20261230.ja.md)にあります。

<a id="the-kirimasim-series"></a>

## kirimasim シリーズ

[kirima-meta](https://github.com/kurochan001/kirima-meta) で[管理対象](https://github.com/kurochan001/kirima-meta/blob/main/manifest.toml)と[固定した版](https://github.com/kurochan001/kirima-meta/blob/main/manifest.lock.json)を確認できます。実際に組み合わせて検証した版は[互換表](https://github.com/kurochan001/kirimasim/blob/main/docs/COMPATIBILITY.ja.md)を参照してください。

| 分野 | リポジトリ |
| --- | --- |
| シミュレーションと言語処理 | [kirimasim](https://github.com/kurochan001/kirimasim) · [slang](https://github.com/kurochan001/slang) · [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) · [kirimasim-bench](https://github.com/kurochan001/kirimasim-bench) |
| 回帰・カバレッジ・結果管理 | [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress) · [kirima-db](https://github.com/kurochan001/kirima-db) · [kirimasim-unr](https://github.com/kurochan001/kirimasim-unr) · [kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode) |
| 形式検証 | [kirimasim-formal](https://github.com/kurochan001/kirimasim-formal) · [kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native) · [kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests) |
| UVM | [kirima-uvm](https://github.com/kurochan001/kirima-uvm) · [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) · [kirimasim-uvm-template](https://github.com/kurochan001/kirimasim-uvm-template) · [kirimasim-uvm-builder](https://github.com/kurochan001/kirimasim-uvm-builder) · [kirimasim-uvm-ddr](https://github.com/kurochan001/kirimasim-uvm-ddr) |
| 混合信号と連成シミュレーション | [kirimaspice](https://github.com/kurochan001/kirimaspice) · [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams) · [kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi) |
| 検証手法 | [lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook) |

<a id="license"></a>

## ライセンス

Apache License 2.0 with LLVM Exceptions（`Apache-2.0 WITH LLVM-exception`）。
[LICENSE](LICENSE)を参照してください。
