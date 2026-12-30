# テスト形式・実行方法・変更のルール

[English](suite-reference.md) · [README](../README.ja.md) · [資料一覧](README.ja.md)

コマンドはリポジトリのルートで実行します。[1本だけ試す](../README.ja.md#quick-start)・[メタデータ](#metadata)・[ランナー](#running-the-suite)・[CIのジョブ](#workflows)・[変更時のルール](#contributing)から目的に合う箇所へ進めます。

<a id="layout"></a>

## ディレクトリ構成

```text
tests/chNN/<name>.sv            メタデータ付きのテスト
tests/chNN/<name>.expected      期待する標準出力
tests/chNN/<name>.c             DPIまたはVPIテストのCコード
tests/chNN/<other>.sv, .svh     :files:で指定するソース・インクルードファイル
tests/chNN/<dir>/               :incdirs:で指定するインクルードディレクトリ
tests/gen/chNN/<name>.sv        自動生成テスト（直接編集しない）
generators/<generator>.py       テスト生成器と参照モデル
generators/generate.py          tests/gen/の生成、--checkによる検査
generators/oracles.txt          各生成テストの期待出力を再現したリリース
docs/simulator-differences.ja.md   Icarus Verilog 13.0・Verilator 5.052（と5.054）と規格との差
docs/slang-reference.md         固定版slangによる参考判定の実行方法と判定の意味
docs/review-candidates.md       見直す期待結果の一覧の作り方と読み方
docs/changing-the-suite.ja.md   テストや資料を変えた後の更新と検査
docs/diagrams/                  資料に使う図（日英）
docs/suite-reference.ja.md      構成・テスト形式・実行方法・変更のルール
docs/history.ja.md              以前の作業の記録・測定・確認結果
docs/README.ja.md               日英の全資料への入口
docs/generators.ja.md           全生成器の件数と観測対象
docs/tests/                     章ごとのテストカタログ
docs/tests/clauses.ja.md           テストが引用する規格の条項
docs/glossary.md               このスイートの用語・略語
docs/faq.md                    期待値・結果・網羅率・検証のFAQ
docs/coverage-depth.ja.md          条項ごとの本数と優先して補う不足
docs/behavior-coverage-summary.md 章別・シミュレータ別の要求カバレッジの集計
docs/interaction-verification.md 機能間クロスのモデル・短時間実行・証跡の扱い
docs/interaction-coverage.md     登録したクロスモデルの計画と実行確認
docs/p1-combination-regressions-20261030.md Issue #21の境界条件と実行証跡
coverage/combination-gaps.json   Issue #21の候補と回帰テストの確認済み対応
docs/requirements-to-tests-method.md 規格PDFから要求・テスト・網羅率に至る方法
coverage/behavior-summary.json  現在の要求カバレッジの集計結果と分母の識別情報
coverage/behavior-history/      分母の識別情報を含む測定履歴（1日1ファイル）
coverage/slang/                 slangによる参考判定の日付付きの記録（どこにも数えない）
coverage/human-review.json      抽き取りレビューで人が記録した判定
coverage/interpretation-splits.json 読み方が割れるテストの台帳
coverage/sv2023-features.json   1800-2023で加わった機能とそのテストの台帳
tools/run_icarus.py             Icarus Verilogでの実行
tools/run_verilator.py          Verilatorでの実行
tools/run_kirimasim.py          kirimasimでの実行
tools/run_lyra.py               Lyraでの実行
tools/run_xezim.py              Xezimでの実行
tools/run_ghost.py              公開前のゲストを仮名で実行
tools/run_ghost_nightly.py      NightlyでのGhostの実行（特別な準備が要るテストを含む）
tools/run_program_vpi.py        Nightlyのprogram/interfaceのVPIプローブの結果を未対応も含めて記録
tools/suite_progress.py         公開したNightlyからREADMEのテスト進捗図を描く
tools/run_slang.py              固定版slangでの参考判定（どこにも数えない）
tools/normalize_output.py       比較前の出力正規化
tools/suite_results.py          実行結果のJSON形式（--json）
tools/results_history.py        Nightlyの履歴とグラフ生成
tools/results_ratchet.py        前回一致して今回不一致のテストの一覧
tools/file_sizes.py             追跡するファイルが40 MiBを超えないことの検査（Check）
tools/differences_status.py     差異一覧のテストの最新masterでの結果
tools/review_candidates.py      人が見直す期待結果のテストと条項の一覧
tools/review_sample.py          抽き取りレビューの標本・判定の取込み・誤り率の上限
tools/interpretation_splits.py  読み方が割れるテストの台帳の検査と資料の生成
tools/sv2023_features.py        1800-2023で加わった機能の台帳の検査と資料の生成
tools/metamorphic.py            意味を変えない変換をしたテストと元のテストの出力の比較
tools/draw_diagrams.py          docs/diagrams/の図のうちスクリプトで描くものの生成
tools/suite_stats.py            テスト集計と両言語のREADMEの表の更新
tools/suite_catalog.py          docs/tests/のカタログ生成
tools/coverage_depth.py         docs/coverage-depth.mdの生成
tools/interaction_coverage.py   クロス検証の実行対象選択と充足の集計
tools/combination_gaps.py       Issue #21の回帰対象一覧と台帳・レポートの整合性検査
tools/clauses.txt               docs/tests/clauses.md用の条項番号
tools/lint_metadata.py          メタデータとテストの形式の検査
tools/lint_baseline.txt         既存テストの既知の問題
tools/new_test.py               新規テストのひな型生成
tools/matching_kit/             要求とテストの対応の提案・検査・判定・統合
.github/workflows/check.yml     固定リリースでの期待結果の検査
.github/workflows/nightly.yml   Nightly実行
```

`results`ブランチには、`history.json`（1実行1エントリ）、
`latest/<simulator>.json`（各シミュレータの最新の保存実行のテスト別結果）、`charts/*.svg`、
レポートの`README.md`（英語）と`README.ja.md`（日本語）があります。
グラフにも`.ja.svg`の日本語版を生成します。グラフとレポートには`tools/`に実行スクリプトがある
シミュレータだけを表示します。実行スクリプトがないシミュレータのうち、履歴に以前の結果を残すのは
`tools/results_history.py`の`RETIRED`に挙げたものだけで、これは描画しません。ほかのものの結果は履歴から除きます。
publishジョブは、その実行の要求カバレッジとして`behavior-coverage-summary.md`、
`behavior-coverage.md`、`behavior-summary.json`、`behavior-coverage.json`、`behavior-history/`（1日1ファイル）も
書き出します。機能間クロスのシミュレータ別の実行確認は`interaction-coverage.md`と
`interaction-coverage.json`に書き出します。レビュー候補の`review-candidates.md`（英語）、
`review-candidates.ja.md`（日本語）、`review-candidates.json`も書き出します。3種類のカバレッジMarkdownは日本語の`.md`に
英語の`.en.md`を併設し、相互リンクで切り替えます。両言語は同じ実行データを使います。
`main`の保存済み証跡との違いは
[Nightlyの説明](nightly-results.md)を参照してください。
通常はNightlyのpublishジョブが更新します。ローカル結果を取り込む場合も、
実行日時・スイートのコミットと`--source local`を指定して履歴へ追加します。

## 実行記録の読み方

メタデータは [sv-tests](https://github.com/chipsalliance/sv-tests) の形式に従います。`:lrm:` の先頭の条項で配置先の章を決めます。実装依存の書式を調べるときは前提を明示します。規格が定めないプロセスの順序、乱数の値、既定の時間単位、診断の正確な言い回しに依存する判定は避けます。

### 波形

2本の[FSTヘッダーテスト](fst-tests-20261029.ja.md)は、設計内で`$dumpfile("wave.fst")`を呼びます。kirimasim用ランナーは`:fst_file: wave.fst`を読み、`--wave=wave.fst`を渡してFST出力を選びます。
13本の[波形のテスト](wave-tests-20261201.ja.md)は、ビューアと同じ方法でも読み戻します。`tools/run_wave.py`が各設計をVCDとFSTでダンプし、両方のファイルをwellen（波形ビューアSurferの読み込みライブラリ）で読んで、1つの期待値と比べます。

### 条項と要求の対応

[条項別テスト数](coverage-depth.ja.md)の対象は、第3〜40章のうち `tools/clauses.txt` が選んだ末端条項です。各条項に必要な直接引用2本には、親条項だけを引用したテストを数えません。一般的な説明、第34章、ツールに委ねた動作の一部、VCDの一部は対象外です。[VCDの読み戻し](../tests/ch21/test_vcd_dump_readback.sv)で扱う21.7.2.1〜21.7.2.3と21.7.5は対象に含めます。

[要求台帳](../coverage/README.md)は第1〜41章と附属書A〜Qの導入部や、条項別テスト数の対象外の部分も扱います。原文レビューは1,740節が対象です。[要求集計](behavior-coverage-summary.md)では各要求を1回だけ数えます。[照合一覧](test-requirement-matching.md)には、レビューした入力と期待する観測結果を要求に対応付けて記録します。実行の合格を数えるには、テストの入力とランナーが記録時と一致する必要があります。複数テストを一組とする場合は同じシミュレータの同じ実行で全件の合格が必要です。

要求の単位、後の分割と解釈の保留については、[分母レビュー](denominator-review-20261028.md)・[詳細な証拠](behavior-coverage.md)・[履歴](history.ja.md)を参照してください。

[規格PDFからテストに至る方法](requirements-to-tests-method.md)は、要求の抽出、
既存テストとの照合と追加テストの作成、独立したレビュー、統合と測定までを順に説明します。
作業には[照合キット](../tools/matching_kit/README.ja.md)を使います。

### 追加の検査

[ランダム比較](random-cross-verification.md)は既定の13プロファイルに加え、`--models` で9種類を追加指定できます。Nightlyは刺激とシードを再現用に保存します。[メタモルフィック検査](metamorphic.md)は、振る舞いが変わらないはずの変換の前後で同じ設計の出力を比べます。どちらも収録数や要求の分母には加えません。

<a id="test-format"></a>

## テストの形式

一つのテストは一つのSystemVerilogファイルです。一部は隣にCコード、別のソース、
インクルードファイルも持ちます（`:dpi_c:`、`:vpi_c:`、`:files:`、`:incdirs:`）。
冒頭のメタデータコメント、何を確認するかの説明コメント、設計本体の順に書きます。
初めて読む際は、[実在する短いテスト](../tests/ch10/test_declaration_initialization_is_not_driver.sv)を開き、[入力・観測・期待値・合格条件の読み解き](faq.md#q49-read-a-real-test)と照合してください。コードにPASS表示がなくても、ランナーが期待出力と比較して判定することが分かります。

<a id="metadata"></a>

### メタデータ

メタデータコメントはsv-testsと互換で、sv-testsが知らないフィールドは無視されます。

| フィールド | 意味 |
| --- | --- |
| `:name:` | スイート内で一意のテスト名。ファイル名と同じ |
| `:description:` | テストが確認すること |
| `:tags:` | ディレクトリの`chNN`。`:lrm:`の先頭条項の章 |
| `:type:` | シミュレーションは`simulation`、拒否すべき不正な設計は`elaboration`、SymbiYosysによるモデル検査は`formal` |
| `:formal_case:` | `:type: formal`の検証対象。`tools/sva_reference/formal_cases.py`のケース名を指定し、`tools/run_sby.py`で検査する。期待する標準出力は不要 |
| `:lrm:` | 確認対象のIEEE 1800-2023の条項。例：`1800-2023 11.4.3` |
| `:oracle:` | 期待出力の根拠。`spec`は引用条項と照合済み（担当は`:spec_check:`）、`iverilog@13.0`はIcarus Verilog 13.0で再現、`verilator@5.052`はVerilator 5.052で再現、`verilator@5.054`はVerilator 5.054で再現（固定版を5.054へ移す間に追加したテストだけ。[移行中の固定版](simulator-differences.ja.md#verilator-5054-interim)） |
| `:spec_check:` | `spec`の期待値を規格と照合した担当。`ai`はAIモデル（人による照合はまだなし）、`human`は人 |
| `:fourstate:` | 結果がx/zに依存するか（`yes` / `no`）。x/zリテラル、三状態・強度構文、期待出力のx/zがあれば、ふつうは依存します。`$isunknown`や`casex`/`casez`を既知の値にだけ使うテストは`no`でかまいません。lintが検査するのはx/zリテラルだけです |
| `:nondeterministic:` | 規格が決めていない実行順に結果が依存し得るか |
| `:expected_stdout:` | 期待する標準出力、または隣のファイルを示す`@<file>`。シミュレータ別のフィールドがない場合の共通の期待値。標準出力が空で、空文字には一致しない診断を要求する場合は、空のファイルを指定できる |
| `:expected_stdout_<simulator>:` | シミュレータ別の期待する標準出力。`<simulator>`は`icarus`、`verilator`、`kirimasim`、`lyra`。`:expected_stdout:`より優先し、`:expected_stdout:`は他のシミュレータ用の共通値として残せる。差分が規格に由来する場合（規格がツールに委ねた表示形式など）だけ追加し、理由をテストのコメントに書く。参照する全期待値ファイルは入力ハッシュに含めるので、どれを変えても保存済みの実行証跡は無効になる |
| `:dpi_c:` | 隣のCコード`@<file>`。DPIインポートを実装し、エクスポートを呼び出す（35章） |
| `:vpi_c:` | 隣のVPIアプリケーション`@<file>`。`vlog_startup_routines`からシステムタスク・関数とコールバックを登録する（36〜40章） |
| `:should_fail_because:` | 不正な設計である理由。シミュレータは拒否する必要がある。`:type: elaboration`とし、期待出力（`:expected_stdout:`またはシミュレータ別フィールド）は置かず、`:expected_stderr_regex:`でエラー箇所を指定する |
| `:expected_exit:` | 終了コード。`0`、`nonzero`（0より大きい）、または数値。規格は`$fatal`がエラーコードで終了することだけを定めるので、`nonzero`を使う（20.10） |
| `:expected_stderr_regex:` | 実行スクリプトが渡す診断テキストに対するPython正規表現（後述の「合否の判定方法」）。不正な設計では、レビューした位置（例：`test_x\.sv:12:`）と必要な診断の概念をエラー行が満たす必要がある。妥当な別位置も許容できるが、未対応構文の診断は意図した違反の証拠にしない。他のテストでは実行時のメッセージがパターンを満たすことを確認する。診断全文の言い回しは固定しない |
| `:args:` | 空白区切りの実行時引数。例：`+count=3` |
| `:generator:` | `<generator>@<version>`。`generators/<generator>.py`が生成したテスト |
| `:interaction_model:` | `<model>@<version>`。生成したクロステストが属するモデル |
| `:interaction_values:` | モデルの`因子=値`の組。集計時は生成器と実行結果の入力ハッシュも検査する |
| `:issue:` | 生成テストを求めた、このリポジトリのIssue。番号またはURL。Issue #21の組合せ回帰テストに付く |
| `:combination_gap:` | 生成テストが対象とするIssue #21の候補。`coverage/combination-gaps.json`での識別子（例：`U01`）。識別子またはテストが台帳に未登録だと`tools/combination_gaps.py --check`が失敗する |
| `:files:` | 隣の追加ソース（`.sv`、`.v`。指定順にテストより先にコンパイル）とインクルードファイル（そのディレクトリを検索先に追加）。名前は`test_`で始めない。コンパイル単位が一つか複数かはツールに委ね、`:compilation_unit:`のあるテストを除き、テストは依存しない（3.12.1） |
| `:compilation_unit:` | `single`：テストは3.12.1のa)の使い方（1つのコマンドラインの全ファイルが1つのコンパイル単位）を必要とする。ツールはこの使い方と、各ファイルが1単位になるb)の使い方の両方を用意する必要があり、既定はどちらでもよい。ほかの値は使えない。このフィールドのないテストは、その選択に依存しない |
| `:fst_file:` | FST 出力のファイル名。kirimasim ランナーは `--wave=` でこのファイルへの FST 出力を選ぶ。 |
| `:defines:` | 最初のソースより前に定義するマクロ。空白区切りの`NAME`または`NAME=VALUE`。ツールの`-D`や`+define+`を使い、`` `ifdef ``やマクロ参照から`` `define ``と同様に見えるようにする（22.5.1）。オプション自体は規格の範囲外 |
| `:incdirs:` | テストのディレクトリを基準としたインクルードディレクトリ。空白区切り。`` `include "<file>" ``が作業ディレクトリの後に探す場所（22.4）。`:files:`のインクルードファイルのディレクトリより後に渡す |
| `:top_module:` | エラボレーション対象のトップレベルモジュールまたは構成。未指定なら、他からインスタンス化されないすべてのモジュールがトップレベル（23.3.1）。モジュールはその階層、構成は宣言した設計とバインド規則を選ぶ（33.4、33.5.3） |

<a id="how-a-test-is-judged"></a>

### 合否の判定方法

![合法な設計では正規化した出力と指定された終了コード・診断を照合する。不正な設計では指定されたエラーによる拒否を確認する。](diagrams/test-verdict.ja.svg)

X/Z・bit/logic・幅と符号で観測が変わる理由は[SVの小さな具体例](faq.md#q50-sv-values-change-observations)、`:lrm:`と`:oracle:`の役割は[Q4](faq.md#q4-are-expected-outputs-copied-from-a-simulator)を参照してください。

標準出力から空行、空白文字だけの行、シミュレータ自身のバナーを取り除き、期待出力と完全一致すれば合格です
（`tools/normalize_output.py`と各実行スクリプト）。文字を含む行の空白は保持します。
`$info`・`$warning`・`$error`・`$fatal`のメッセージは、形式がツールに委ねられ（20.10）、
Icarus VerilogとVerilatorが標準出力に出すため、取り除きます。
終了コードや実行時のメッセージは、`:expected_exit:`や`:expected_stderr_regex:`で
要求された場合だけ確認します。実行時診断の正規表現は、Icarus・Verilator・Lyra・Ghost・Xezimでは
除去前の標準出力と標準エラーの両方、kirimasimでは標準エラーだけを対象にします。
連想配列の診断テストは、正規化後の出力が一致していても、警告の欠落や余計な警告を検出できます。
警告の重大度を示す印を使い、全文の言い回しやソース位置を固定しません。
[追加報告](associative-gap-tests-20261023.md)を参照してください。

不正な設計（`:should_fail_because:`）は、指定した箇所のエラーで拒否されれば合格し、
受理されたり別の箇所でエラーが出たりすると不合格です。kirimasimで未対応の構文などに
よるエラーの場合は、他のテストと同じく未対応に分類します。

シグナルで終わった実行（クラッシュ）は、期待出力を出した後でも不合格です。
シグナルで終わったコンパイラも不合格です。不正な設計を拒否したことにはなりません。
各段階には制限時間があります。Icarus VerilogはコンパイルとVPIのビルドが300秒、実行が60秒、
Verilatorはビルドが900秒、実行が60秒、kirimasimはCのビルドが60秒、実行が120秒、Lyraは300秒、XezimはVPIのビルドと実行がそれぞれ120秒です。
Ghostの上限はCのビルドが60秒、実行が通常90秒で、[33ビット符号なし動的配列の積制約テスト](../tests/gen/ch18/test_gen_cross_randreduce_33_unsigned_dynamic_product_wide_3_fail_sat_fail.sv)は180秒です。
Nightlyでは並列実行中に繰り返し時間切れになったため、[制約ブロックの全形式](../tests/ch18/test_constraint_block_all_forms.sv)と
[8ビット符号付き動的配列の和制約](../tests/gen/ch18/test_gen_cross_randreduce_8_signed_dynamic_sum_wide_2_fail_sat_fail.sv)の2件も暫定的に180秒としています。
超えた段階は「timed out」として不合格です。Icarus・Verilator・kirimasim・Lyra・Xezimは、テスト処理中の予期しない例外をそのテストの失敗として記録し、次へ進みます。Ghostでは予期しない例外が起きると実行全体が止まることがあります。実行スクリプトが記録する理由には、
実行した機械のディレクトリ名を残しません。リポジトリのファイルは相対パスで示し、
一時ディレクトリ、シミュレータのディレクトリ、ホームディレクトリは`<tmp>`、
`<icarus>`（または`<verilator>`、`<kirimasim>`、`<lyra>`、`<xezim>`）、`<home>`と表します。
シミュレータがメッセージの中で途中まで切ったディレクトリ名は`<path>`と表します。

時間単位や精度に結果が依存するテスト（`%t`の非ゼロ時刻、`$timeformat`、`$printtimescale`、
小数の遅延、単位付き遅延）は、最初の設計要素より前に`` `timescale ``を置きます。
既定の時間単位・精度は実装依存です（IEEE 1800-2023 3.14.2.3）。

ファイル入出力（21.3〜21.5）と、読み込むSDFファイルを自分で書くSDFアノテーション（32章）の
テストは、作業ディレクトリにテスト名由来のファイルを作ります。`$coverage_save`（40.3.2.5）も
同じ場所にデータを保存できます。各実行スクリプトは、テストごとに一時ディレクトリで実行します。

<a id="tests-with-c-code"></a>

### Cコードを伴うテスト

`:dpi_c:`や`:vpi_c:`を持つテストは、SystemVerilogと同名のCファイルが一組です。
Cコードがインクルードするのは標準の`svdpi.h`（附属書I）、`vpi_user.h`（附属書K）、
`sv_vpi_user.h`（附属書M）とCライブラリのヘッダーだけです。定義を`extern "C"`で囲み、
CとしてもC++としてもコンパイルできるようにします（VerilatorはC++としてコンパイルします）。
`extern "C"`の開始・終了は`#ifdef __cplusplus`で囲み、C++の場合だけ有効にします。
可能なら結果をSystemVerilogに返して`$display`で出力します。C側から出力するときは
`vpi_printf`、または`printf`の後に`fflush(stdout)`を使います。
VPIが登録するシステムタスク・関数は、組み込みの上書きテストを除き、`$vt_...`という名前にします。
sv-testsの実行スクリプトはこれらのフィールドを知らず、SystemVerilogだけをコンパイルするため、
こうしたテストはsv-testsでは失敗します。

<a id="where-the-expected-outputs-come-from"></a>

### 期待出力の決め方

![条項から期待出力を決める。固定版のIcarus Verilog、次に固定版のVerilatorを2種類のシードで実行して確認する。どちらも再現しなければspecだけとする。](diagrams/oracle-decision.ja.svg)

まず引用条項から期待出力を決め、その後にIcarus Verilog 13.0で実行します。

1. Icarus Verilogが期待出力を再現すれば、`:oracle:`の`spec`に`iverilog@13.0`を加えます。
2. コンパイルできない、または規格どおりでない場合は、Verilator 5.052で初期値用の乱数シードを
   2種類変えて実行します。両方で再現すれば`verilator@5.052`を記録します。
   Verilatorは2値シミュレータなので、そのテストは`:fourstate: no`です。
   両リリースで実行し、両方で再現できた場合は両方を記録します。
   2026-11-14から固定版を5.054へ移すまでに追加したテストは、5.054で実行して`verilator@5.054`を記録します
   （[移行中の固定版](simulator-differences.ja.md#verilator-5054-interim)）。
3. どちらも規格どおりに動かない場合は`:oracle: spec`だけとし、規格の要求をコメントに書きます。

1本のテストは、`:expected_stdout_icarus:`・`:expected_stdout_verilator:`・
`:expected_stdout_kirimasim:`・`:expected_stdout_lyra:`でシミュレータ別の期待出力を持てます。
シミュレータ別のキーは`:expected_stdout:`より優先し、共通キーは残りのシミュレータの
期待値になります。追加してよいのは、両方の出力が規格に適合し、`%p`の空白のように
規格がツールに委ねた形式だけが異なる場合です。理由はテストのコメントに書きます。
これらのキーが参照する全期待値ファイルは入力ハッシュに含まれ、別のシミュレータが使う
ファイルを変えた場合も保存済みの実行結果は無効になります。

不正な設計では、指定箇所のエラーで拒否されることが期待結果です。
`:oracle:`の`iverilog@13.0`、`verilator@5.052`、`verilator@5.054`は、そのリリースがそこで拒否したことを表します。
未対応構文など別の理由で拒否するツールは数えません。そのエラーが指定行に出る場合は
実行スクリプトでは区別できないので、テストのコメントにその事情を記載します。
`tools/run_icarus.py`が`NOW MATCHES`と表示しても、`iverilog@13.0`を登録しているとは限りません。

シミュレータと期待出力が異なる場合に、出力をコピーして解決することはしません。判断基準は条項です。
見つかったIcarus Verilog 13.0・Verilator 5.052と規格との差と、固定版を移す間に追加したテストで見つかったVerilator 5.054と規格との差は
[差異一覧](simulator-differences.ja.md)に記録しています。

<a id="independent-sva-checks-and-formal-models"></a>

### SVAの独立確認とフォーマルモデル

[SVA参照評価器](../tools/sva_reference/README.ja.md)は、サンプルした入力から結果を計算します。[SymbiYosys](#symbiyosys)では、形式検証用の272ケースについて、参照モデルと独立に記述したRTLを比較します。[境界値の検査](sva-formal-expansion-20261026.md)111ケースは0と1のシーケンス計算を対象とし、カタログと重複するため収録本数に加算しません。

範囲と実行方法は[検証ガイド](sva-reference-formal-verification.md)、保存した証跡は[技術報告](../tools/sva_reference/FORMAL_REVIEW.ja.md)、以前の対象と結果は[旧READMEの記録](readme-records-20261230.ja.md)を参照してください。

<a id="generated-tests"></a>

### 自動生成テスト

`tests/gen/`は`generators/`の生成器が作ります。各生成器には、シミュレータを使わず
規格からPythonで書いた参照モデルがあり、期待出力を計算して、一つの種類の小さな変形を多数作ります。

![Pythonの生成器がテストと期待出力を作る。固定版のシミュレータで照合し、一致した版を再生成後のメタデータに記録する。](diagrams/generated-test-flow.ja.svg)

[生成器カタログ](generators.ja.md)に、現在の全生成器、テスト本数、章、観測範囲をまとめています。本数と両言語の資料は、現在のメタデータから生成します。

各生成器のdocstringに、従う規則と、規格が結果を定めないため除いた組合せを記載しています。
変更するのは生成器であり、生成済みファイルを直接編集しません。

```sh
python3 generators/generate.py            # tests/gen/を生成
python3 generators/generate.py --check    # 生成内容が最新か検査
```

ランナーの結果 JSON は、参照モデルの出力と一致した版を示します。
`generators/record_oracles.py` は、一致した Icarus 13.0 と Verilator 5.052 または 5.054 を
`generators/oracles.txt` に記録します。更新対象は、渡したシミュレータとテストだけです。
Verilator は同じテストを seed 1 と 73 で実行し、
両方で成功したものを確認します。X/Z に依存するケースには Verilator の印を付けません。
`:oracle: spec` は、規格に基づくモデルが期待値の根拠であることを示します。
モデルとシミュレータが異なる場合は、該当する条項で判断します。

1件で記録内容を確認するには、Icarus 13.0 の実行ファイルがあるディレクトリを
`IVERILOG_BIN`、Verilator 5.054 の実行ファイルを `VERILATOR_TOOL` に設定し、
リポジトリのルートで次のコマンドを実行します。

```sh
test_file=tests/gen/ch20/test_gen_clog2_limits_w65_signed_variable_top.sv
python3 tools/run_icarus.py --iverilog-bin "$IVERILOG_BIN" --json out/oracle-icarus.json "$test_file"
for seed in 1 73; do
  python3 tools/run_verilator.py --verilator "$VERILATOR_TOOL" --seed "$seed" \
    --json "out/oracle-verilator-$seed.json" "$test_file"
done
python3 generators/record_oracles.py --icarus out/oracle-icarus.json \
  --verilator out/oracle-verilator-1.json out/oracle-verilator-73.json --dry-run
```

Verilator の合否は結果 JSON のケース別 `status` で確認します。
端末の集計は 5.052 の印が付いたテストを数えるため、この 5.054 の例では JSON が `pass` でも
`0/0` と表示されることがあります。

内容を確認したら `--dry-run` を外して記録し、テストを再生成して README の表とカタログを更新します。
最終版の実行証跡を保存する場合は、再生成後のファイルをもう一度実行します。
`:oracle:` のメタデータだけが変わった場合も、入力の指紋は変わります。
[変更への参加](#contributing) · [修正前後の実行の比較](nightly-results.md#compare-run-snapshots)

<a id="running-the-suite"></a>

## スイートの実行

シミュレーションランナーにはPython 3.10以降が必要です。共通のオプションは次のとおりです。

| オプション | 意味 |
| --- | --- |
| `TEST ...` | 指定したテストだけを実行。どのシミュレーションランナーも明示指定でも`:type: formal`を除外する。Verilatorの既定は`verilator@5.052`があるテスト、`--all`はformal以外の全テスト。Icarus・kirimasim・Lyra・Ghost・Xezimの既定もformal以外の全テスト |
| `-j N`、`--jobs N` | 同時にN本を実行（既定：1） |
| `--json FILE` | 各テストの結果をFILEにも保存（`tools/suite_results.py`） |

ランナーによって、選ぶテスト、使えるCインターフェース、一致しないテストの分類が違います。時間はテスト1本ごとの上限（秒）です。

| シミュレータ | ランナー | 既定で実行するテスト | DPI | VPI | 時間の上限 | `fail`にしない不一致 |
| --- | --- | --- | --- | --- | --- | --- |
| [Icarus Verilog](#icarus-verilog) | `run_icarus.py` | formal以外の全テスト | なし | あり | VPIのビルド300、コンパイル300、実行60 | `:oracle:`に`iverilog@13.0`がなければ`known` |
| [Verilator](#verilator) | `run_verilator.py` | `verilator@5.052`があるテスト。`--all`でformal以外の全テスト | あり | ユーザー定義システムタスクを除く | ビルド900、実行60 | `:oracle:`に`verilator@5.052`がなければ`known` |
| [kirimasim](#kirimasim) | `run_kirimasim.py` | formal以外の全テスト | あり | あり | Cのビルド60、実行120 | 未対応の構文・実行条件は`unsupported`。他のシミュレータ専用の期待出力しかなければ`known` |
| [Lyra](#lyra) | `run_lyra.py` | formal以外の全テスト | あり | なし | 300 | 未対応の構文と、`:vpi_c:`のある全テストは`unsupported` |
| [Xezim](#xezim) | `run_xezim.py` | formal以外の全テスト | あり | あり | VPIのビルド120、実行120 | 未対応の構文・実行条件は`unsupported` |
| [Ghost](#ghost) | `run_ghost.py` | formal以外の全テスト | あり | あり | Cのビルド60、実行90 | 未対応の実行条件は`unsupported` |
| [SymbiYosys](#symbiyosys) | `run_sby.py` | `:type: formal`だけ | – | – | フォーマルジョブごとに`--timeout`（既定30） | なし |

上限を長くした少数のテストは[合否の判定方法](#how-a-test-is-judged)に示します。

以下の5つのランナーは、実行条件のメタデータを表の形式で渡します。[Ghostランナー](#ghost)は非公開の実行プロファイルも読み込みます。

| フィールド | Icarus Verilog | Verilator | kirimasim | Lyra | Xezim |
| --- | --- | --- | --- | --- | --- |
| `:files:`（ソース） | テストより先 | テストより先 | テストより先 | テストより先 | テストより先 |
| `:files:`（インクルード）と`:incdirs:` | `-I` | `-I` | `+incdir+` | `-I` | `-I` |
| `:defines:` | `-D` | `-D` | `+define+` | `-D` | `-D` |
| `:top_module:` | `-s` | `--top-module` | `--top=` | `--top` | `-s` |
| `:compilation_unit: single` | 既定 | 既定 | `--single-unit` | 選択しない | 既定 |
| `:args:` | `vvp`へ | 実行モデルへ | テストの後 | `--`の後 | テストの後 |

Icarus VerilogとVerilatorは既定で3.12.1のa)の使い方をとるので、そのランナーはオプションなしで
`:compilation_unit: single`に従います。kirimasim ランナーは `:args:` の
`--compilation-unit=single` と `--compilation-unit=per-file` も解釈し、
それぞれ `--single-unit` と既定のファイル別コンパイル単位を選びます。

不一致のテストごとに1行（`FAIL`、既知の差異は`KNOWN`、kirimasim・Lyra・Xezimの未対応は
`UNSUPPORTED`）を表示します。`tools/run_icarus.py`は、一致するようになった既知の差異も
`NOW MATCHES`と表示します。最後に要約を出し、集計対象に不一致があれば終了コード1になります。

端末の要約に数えるのは、Icarusでは`iverilog@13.0`、Verilatorでは`verilator@5.052`が付いたテストです。
JSONには、oracleなしでも一致したテストを`pass`として記録します。
Nightlyは記録された全結果を読むので、端末の要約とは分母や一致数が異なることがあります。
oracleメタデータは自動では変わりません。

### Icarus Verilog

```sh
python3 tools/run_icarus.py -j 8
python3 tools/run_icarus.py --iverilog-bin /path/to/icarus-13.0/bin
```

`iverilog -g2012 -gspecify -ginterconnect`でコンパイルします。`-gspecify`なしでは
specifyブロックを無視し、`-ginterconnect`はSDFの相互接続遅延のアノテーションを有効にします。
`:vpi_c:`は`iverilog-vpi`でビルドして`vvp -m`で実行時に読み込みます。
Icarus Verilogはユーザー定義システム関数の戻り値の型をコンパイル時に`.sft`から読みますが、
この実行スクリプトはそれを渡しません。手続き内の呼び出しは32ビットの結果になり、
継続代入での呼び出しはコンパイルできません。DPIはなく、`:dpi_c:`は既知の差異です。
期待出力は13.0で確認しているため、`PATH`上が別の版なら`--iverilog-bin`で13.0のディレクトリを指定します。

13.0が規格に従わない箇所でも期待出力は規格に従い、`:oracle:`に`iverilog@13.0`を付けません。
そのテストは既知の差異として報告し、失敗に数えません（一致すれば`NOW MATCHES`）。
コンパイルできないテストも同様で、Verilator 5.052で確認できたものは`verilator@5.052`
（固定版を移す間に追加したテストは`verilator@5.054`）、
どちらの固定リリースも未登録なら`spec`だけを記録します。

### Verilator

```sh
python3 tools/run_verilator.py -j 8
python3 tools/run_verilator.py --seed 7
python3 tools/run_verilator.py --all -j 8
```

既定では`:oracle:`に`verilator@5.052`があるテストだけを実行します。
`verilator@5.054`があるテストは5.054のビルドに対象パスと`--json FILE`を指定して実行し、JSONの`tests`内の全件が`"status": "pass"`かを確認します。
`--all`はformal以外の全件を実行し、`verilator@5.052`がないテストの不一致を既知の差異に数えます。`verilator@5.054`だけのテストもこの扱いです。
`verilator --binary --timing --coverage-user`でビルドし、乱数初期値で実行します
（`--seed`で指定）。`--coverage-user`なしではcover文が動きません。
比較前に、標準出力に出るバナーや実行時の`%Warning-...`などを除去します。
例えば`randomize()`の制約を満たせない場合の警告も対象です。
上限付きキューの超過警告（7.10.5）は、Verilator の警告書式に行全体が一致した場合だけ
出力比較から除きます。診断の照合には元のメッセージを使い、ほかの`%Warning:`行は出力比較に残します。
モデルは`+verilator+error+limit+1000000`で実行します。既定では最初の`$error`で止まりますが、
規格はエラーを報告して続けることを求めます（20.10）。
乱数を使うテストでも、すべての制約を満たしたかなど、規格が定めることだけを出力します。
`:dpi_c:`のCコードはモデルに組み込みます。`:vpi_c:`では`--vpi`と`--public-flat-rw`も
付けますが、VPIテストが使うユーザー定義システムタスクはVerilatorが未対応です。
`randomize()`の制約にはSMTソルバー（既定は`z3`）が必要で、`PATH`になければ乱数テストは一致しません。

時間の多くは、各テストで共通のVerilatorランタイムライブラリのコンパイルに使います。
環境変数`OBJCACHE=ccache`で各モデルのmakefileが[ccache](https://ccache.dev)を使い、
ライブラリのコンパイルを一度にできます。後の実行では、変更のないテストのC++も再利用します。
両ワークフローでこれを使います。

### kirimasim

```sh
python3 tools/run_kirimasim.py --kirimasim /path/to/kirimasim -j 8
```

一時ディレクトリで`kirimasim <test>.sv`を実行します。標準出力には設計の出力だけが出るので、
シミュレータ自身の行を除去する必要はありません。未対応の構文など
（終了コード2と`error: unsupported:`メッセージ）は未対応として報告します。
`:type: formal`を除くテストが対象です。kirimasimの結果を根拠とするoracleはありません。

**Cコードを伴うテスト**　[このスイートのランナー](../tools/run_kirimasim.py)は、`:dpi_c:`と`:vpi_c:`のCコードを共有ライブラリにビルドし、`-sv_lib`または`--vpi=`で読み込みます。ヘッダにはkirimasim自身の`svdpi.h`、`vpi_user.h`、`sv_vpi_user.h`を使います。場所は、インストール先でもソースからのビルドでも実行ファイルの位置から探し、`--include DIR`で別のディレクトリを指定できます。Cコードをビルドできないテストは、ほかのランナーと同じく不一致とします。テストが使う名前をこれらのヘッダが宣言していない場合が、これに当たります。

合法なテストの実行で `kirima-randomize-no-solver` が出た場合は、そのビルドで未対応と記録します。
`:negative_timing: enabled` のテストは、`--negative-timing-checks=on`（§31.9）を付けて実行します。その前に、
ビルドにこのオプションがあり、オプションを付けたときだけ負の制限値の基準が遅れることを、確認用の設計で調べます。
0.6.0より前のkirimasimにはこのオプションがなく、負の制限値を0として使うので、そのビルドではテストを実行せずに未対応とします。
`:requires_vectored_select: yes`のテストで、vectored netの選択を禁止する診断だけが出た場合も未対応です。SDFの専用テストでは、LABELによるspecparamの更新、変数駆動の負荷へのPORT遅延、設定ファイル名の指定について、ランナーが識別する特定の診断だけを未対応として扱います。

ランナーは利用できるオプションを確認し、必要なテストだけに指定します。VPIの遅延書き込みには
`--vpi-delays`、アサーションとFSMの計測にはそれぞれ `--code-coverage=assertion` と
`--code-coverage=fsm` を使います。対話処理の2本は `--stop=suspend` で停止と再開の時刻を調べ、
引数を省略したときと明示したときの診断を比較します。インクルードのテストは作業ディレクトリ、
`+incdir+`、`--isystem` を分け、キーワードのテストは `--keywords=1364-2005` で実行し、
`1800-2023` では拒否されることも確認します。必要なオプションがない場合と、
ライブラリマップや別途コンパイルしたセルが必要な `DEDICATED_SETUP` の18本は未対応とします。

`$system` の2本は既定では未対応です。信頼できる隔離環境でのみ、`tools/run_kirimasim.py` に
`--allow-system` を指定して実行できます。ランナーはソースのハッシュを確認し、レビュー済みの入力を
一時ディレクトリにコピーして、その2本だけに実行を許可します。入力を変更した場合は再レビューの上で
ハッシュを更新してください。Nightlyでは `main` だけで有効にします。

使える共通・kirimasim専用の期待出力がなく、他ツール専用の期待出力だけがある場合は、
`known`として端末の一致率の分母から除きます。JSONにはその結果も記録します。
`$stacktrace` の2本は、ソースのパスや行番号を除いてフレーム名の順序を照合します。

### Lyra

```sh
python3 tools/run_lyra.py --lyra /path/to/lyra --commit SHA --cxx c++ -j 8
```

[Lyra](https://github.com/hankhsu1996/lyra)はslangとLLVMを通して設計を実行プログラムに変換します。
x86-64 Linuxだけでビルドでき、リリースがないため、`--commit`でビルドしたコミットを指定し、
結果に版として記録します。一時ディレクトリで`lyra run`を実行します。
`:top_module:`がなければ、slangが他からインスタンス化されない全モジュールを選びます。
`:dpi_c:`は`--dpi-link`、`:args:`は`--`の後に渡します。
ビルド結果は共通のキャッシュディレクトリ（`--cache-dir`、または一時ディレクトリ）に保存し、
各テストを`-j 1`でビルドします。
Lyraは設計をC++コンパイラでビルドします。`PATH`で最初に見つかる`clang++`か`c++`、または`--cxx`で指定したものを使います。
そのlibstdc++は13.2以上が必要で、コンパイラがLyraのランタイムの使うC++23の部分（`std::expected`など）を扱える必要があります。
clang 18とlibstdc++ 13の組合せでは扱えません。Nightlyのジョブは`--cxx c++`でランナーのGCCを指定し、結果にコンパイラとその版を記録します。
Lyraが生成したコードをコンパイルできなかったときは、失敗の理由にC++コンパイラの最初のエラーも示します。
Lyraは標準エラーに診断を出し、未対応の機能を"is not yet supported"と示すので、未対応に分類します。
標準出力のうち、Lyra自身が出す位置情報で始まる行（cover文の回数など）を除去し、
テストが出した行を残して比較します。不正な設計は`lyra check`で確認します。
VPIがないため`:vpi_c:`は未対応です。Lyraを根拠に記録した期待出力はなく、formal以外の全テストを集計対象にします。

### Xezim

```sh
python3 tools/run_xezim.py --xezim /path/to/xezim --include /path/to/xezim/include \
  --commit SHA -j 8 --json out/xezim.json
```

[Xezim](https://github.com/aionhw/xezim)はRustで書かれたオープンソースのSystemVerilogシミュレータで、
slangを使わない独自のフロントエンドを持ちます。前処理・エラボレーション・シミュレーションを1回のコマンドで行います。
結果には`xezim -V`の1行目と、ビルドしたコミット（`--commit`、なければ`xezim -V`が示すもの）を記録します。
各テストは一時ディレクトリで実行し、そこをXezimのキャッシュディレクトリにもします。
Xezimは上限を指定しないとシミュレーション時刻100 msで止まるため、Xezim自身の`run -all`と同じ上限を渡します。
`$dumpfile`や`$dumpvars`を呼ぶ設計には`--wave`を付けます。付けないとXezimは波形出力の機能を組み込みません。
`:dpi_c:`のCファイルはXezimが自分でビルドします。`:vpi_c:`のCファイルはランナーが
Xezimのソースの`include`ディレクトリ（`--include`）のヘッダでビルドし、`--vpi-lib`で読み込みます。
`:args:`のうちkirimasimのオプションは、`--logfile FILE`を`--tee FILE`に置き換え、`--compilation-unit=single`は外します。
ファイルごとのコンパイル単位が要るテスト、他のシミュレータ専用の期待出力しかないテスト、
`:negative_timing: enabled`のテストは未対応です。
Xezimがシミュレーションの最初に出す2行と最後に出す1行、`[xezim]`で始まるXezim自身のメッセージ、
severityメッセージは、比較の前に標準出力から除きます。
構文などが"is not supported"というエラーは未対応に分類します。
Xezimを根拠に記録した期待出力はなく、formal以外の全テストを集計対象にします。

### Ghost

Ghost のテストは、1件だけの再現実行も含め、毎回 LRM の厳格モードを有効にした非公開プロファイルで実行します。
Nightly の `GHOST_PROFILE` にも同じ設定を使います。

```sh
python3 tools/run_ghost.py --simulator /path/to/simulator \
  --profile /path/to/private-strict-profile.json --include /path/to/include -j 8 \
  --json out/ghost.json
```

Ghost は、設定したシミュレータをランナーで表示する名前です。このリポジトリの記録では、
実行に使った非公開ビルドを指します。非公開の実行プロファイルに
`arguments`、`environment`、`include_subdirs`、`trailer`、`banner_pattern`、
`severity_pattern`を指定し、このリポジトリの外に置きます。
共通の`:expected_stdout:`を使い、終了コードと必要な診断も確認します。
DPI/VPIのCコードは共有ライブラリにビルドします。formal以外の全テストを集計対象とし、既知の差異として除外しません。
プロファイルに従ってツール自身のバナーとseverityメッセージを除き、テストの出力は残します。
`$stacktrace` の2本はフレームの順序と各テストが記録する値を照合します。
[ライブラリマップ](../tools/run_verilator_libmap.py)と
[事前コンパイル済みセル](../tools/run_config_precompiled_cells.py)は専用チェッカーで検証できます。
汎用の Ghost ランナーでは、これらの実行条件を未対応として記録します。
対話的な再開、キーワード集合の選択、標準インクルード専用の検索パスが必要なテストも、
汎用ランナーでは未対応として記録します。
[Icarus の実行制御](../tools/run_icarus_control.py)、
[言語の既定値](../tools/run_language_defaults.py)、
[Slang のソース検査](../tools/run_slang_source_checks.py)の専用チェッカーで検証します。
他のシミュレータ専用の期待出力を持つテストも未対応と記録します。
`:negative_timing: enabled` のテストでは、非公開プロファイルの
`negative_timing_arguments` を使います。対照実行で `$setuphold` と `$recrem` の両方について
既定時のエッジのコピーと有効時の遅延を確認できた場合に限り、その引数を適用します。
確認できない実行条件は未対応と記録します。また、`:requires_vectored_select: yes` のテストで
vectored ネットのビット選択や部分選択を制限する診断が出た場合は、未対応と記録します（§6.9.2）。
[SDF 設定の専用チェッカー](../tools/run_sdf_config_override.py)は、参考の設定ファイルで実際に遅延が
変わることを確認してから、明示引数による上書きを検査します。
[ch32 のスケーリングテスト](../tests/ch32/test_sdf_scale_type_members.sv)は共通のタスク引数を検査します。
公開結果に含めるのは、一般化した不一致理由と、実行ファイルを識別するハッシュです。
実行ファイルの版表示と内部の診断は公開しません。実行中に実行ファイルやプロファイルが変わった場合、結果は破棄します。
再実行時は、シミュレータのコミットと実行ファイルのハッシュでビルドを特定します。
[修正前後の実行の比較](nightly-results.md#compare-run-snapshots)

NightlyはリポジトリのSecretsから`GHOST_REPOSITORY`、`GHOST_DEPLOY_KEY`、
`GHOST_PARSER_REPOSITORY`、`GHOST_PARSER_REF`、`GHOST_PARSER_PATH`、
`GHOST_BUILD_TARGET`、`GHOST_EXECUTABLE`（非公開チェックアウト内の相対パス）、
`GHOST_PROFILE`を読みます。このジョブは本リポジトリだけで動き、forkでは公開シミュレータを実行できます。
ゲスト参加を終えるときは、ジョブと`publish.needs`の項目、実行スクリプトを外します。
過去の履歴は、他の比較対象を外した場合と同じ仕組みで残ります。

### SymbiYosys

[BMC・証明・coverのPASSと予定したFAILの違い](faq.md#q21-do-bmc-and-pdr-pass-mean-the-same-thing)を確認してから、モデル名と検証範囲を選んでください。

スイートには`:type: formal`のテストが272本あります。`:formal_case:`に検証ケース名を
指定し、`tools/run_sby.py`が参照評価器と独立したRTLモデルを比較します。
Icarus・Verilator・kirimasim・Lyra・Ghost・Xezimのランナーはこれらを除外します。

```sh
python3 tools/run_sby.py --sby "$SBY_BIN" --json /tmp/sby.json
```

Python 3.10以上と、動作するSymbiYosys・Yosys・ソルバーの環境が必要です。
ケースは逐次実行します。`--no-prove`はPDR証明を省略する指定で、BMCに加え、
登録されたcoverと意図的な誤りの検出も実行します。`--timeout N`は各フォーマルジョブへ渡す制限時間です。
[ランナーの選択規則](runner-selection-20261028.md)と
[フォーマル検証のガイド](sva-reference-formal-verification.md)も参照してください。

<a id="other-simulators"></a>

### 他のシミュレータ

別のシミュレータの実行スクリプトは、テストごとに次を行います。
空の一時ディレクトリを用意し、メタデータのソース、マクロ、検索先、トップレベル、引数を渡して実行し、
シミュレータ自身の標準出力の行を除去し、残りを`tools/normalize_output.py`で正規化して期待出力と比較します。
既存の短い実行スクリプトをひな型にできます。`--json`と`tools/suite_results.py`を使えば、
新しい実行スクリプトの結果もNightly履歴に追加できます。

<a id="recording-and-drawing-results-locally"></a>

### ローカルでの結果記録とグラフ生成

Nightlyと同じ履歴をローカル実行からも作れます。例えば`my-results/`に保存する場合です。

```sh
python3 tools/run_icarus.py -j 8 --json out/icarus.json
python3 tools/run_kirimasim.py --kirimasim /path/to/kirimasim -j 8 --json out/kirimasim.json
python3 tools/results_history.py update --history my-results --source local out/*.json
```

`update`は同じ履歴内の各シミュレータの前回と比較して`my-results/history.json`に追加し、
日英の`my-results/charts/*.svg`と`my-results/README.md`・`my-results/README.ja.md`を生成します。
実行例の保存先`my-results/`はGitの管理対象外です。
既定では実行日時に現在時刻、スイートのコミットに`HEAD`を使います。過去の結果を取り込む場合は、
`--time`、`--suite-commit`、`--run-url`で実際の実行日時・コミット・結果の参照先を指定します。
履歴は実行日時の順に保持し、最新の実行と各シミュレータの最新結果は、日時が最も新しいものです。
あるシミュレータの記録済みの最新実行より前の日時の実行は、履歴の日時順の位置に入ります。
その実行はほかの実行と比較せず、`latest/<simulator>.json`は最も新しい実行のままです。
UTCオフセットのない`--time`はUTCとして扱います。
`tools/`に実行スクリプトがないシミュレータの結果は履歴から除きます。
`tools/results_history.py`の`RETIRED`に挙げたものだけは結果を残しますが、描画しません。
`python3 tools/results_history.py render --history my-results`で履歴だけから再生成できます。

<a id="workflows"></a>

## ワークフロー

`.github/workflows/check.yml`は、`tests/`、`tools/`、`generators/`、`docs/`、
英語版または日本語版README、`coverage/`、`bench/`、速度ベンチマーク・Nightly・パーサ取得診断の各ワークフロー、
またはワークフロー自身を変更するmainへのpushとプルリクエストで動きます。
Actionsタブから手動実行もできます（`workflow_dispatch`）。

- **icarus**：Icarus Verilog 13.0を`v13_0`タグからビルドし、Actionsのキャッシュに保存します。このビルドで[VCD読み取りの正常・異常例](../tools/test_vcd_scope_reader.py)を確認した後、formal以外の全件を実行します。
  `:oracle:`に`iverilog@13.0`があるテストはすべて一致する必要があります。このタグがないテストは、不一致なら`known`、一致ならJSON出力を指定した場合に`pass`と記録します。
- **verilator**：Verilator 5.052を`v5.052`タグからビルドしてキャッシュし、`randomize()`用の`z3`と
  ccacheを導入します。ccacheも次回用に保存します。`verilator@5.052`があるテストを実行し、すべての一致を求めます。
- **verilator-5054**：Verilator 5.054を`v5.054`タグから同じ方法でビルドし、`verilator@5.054`があるテストを実行してJSONの各判定を照合します。`pass`以外の判定が1件でもあればジョブは失敗します。ステップのサマリーには一致数と、不一致だった各テスト名と理由を表示します。
  固定版を5.052から5.054へ移す間だけのジョブです（[移行中の固定版](simulator-differences.ja.md#verilator-5054-interim)）。
- **readme**：両言語のREADMEの表（`tools/suite_stats.py --check`）、生成テスト
  （`generators/generate.py --check`）、カタログ（`tools/suite_catalog.py --check`）、
  条項別テスト数レポートと対象の末端条項の直接テスト2本以上
  （`tools/coverage_depth.py --check --minimum-tests 2`）を確認します。
  `tools/lint_metadata.py`が確認できるメタデータ・参加ルール違反が、
  `tools/lint_baseline.txt`の既知の問題以外にないことも検査します。
  ツールの単体テスト、原文レビュー必須での要求カバレッジとベースラインの検査、
  要求照合一覧の更新状況の確認も行います。抽き取りレビューの台帳（`tools/review_sample.py check`）、
  読み方が割れるテストと1800-2023で加わった機能の台帳とその生成資料
  （`tools/interpretation_splits.py --check`、`tools/sv2023_features.py --check`）も検査します。
  クロスのモデル・選択ケース・保存済み実行集計は`tools/interaction_coverage.py --check`、
  章間表と0セルの仕分けは`tools/chapter_cross_matrix.py --check`と`tools/chapter_cross_triage.py --check`、
  Issue #21の組合せの台帳は`tools/combination_gaps.py --check`で検査します。
  全生成器のカタログと日英の全資料も検査し、手書き資料の更新漏れをハッシュで検出し、
  自動生成資料の両言語版が最新の状態であることを確認します。
  ランダム比較の刺激生成とmanifestからの再現も検査し、SVと期待値のバイト一致を確認します。

`.github/workflows/nightly.yml`は毎日19:23 UTC（翌日の04:23 JST）に予定され、手動実行もできます。
最新のスイートと設定で再実行するときは、
[`main`を指定して新しい実行を起動](nightly-results.md#starting-a-new-run-on-current-main)します。
GitHubが混雑していると数時間遅れることがあります。実行は重複せず、実行中に始まったものは待機し、
さらに新しいものが来ると待機中の古いものを置き換えます。固定スイートの結果報告に加え、kirimasimのratchetと件数制限付きランダム比較を成功条件にします。
次のジョブがあります。

- **icarus**：最新の`master`をビルドし、コミット別にキャッシュしてformal以外の全件を実行します。
- **verilator**：最新の`master`をビルドしてコミット別にキャッシュし、`z3`とccacheを使って
  `--all`でformal以外の全件を実行します。各プロセスのアドレス空間を最大6 GBに制限します（`ulimit -v`）。
  Verilatorが無限再帰する設計でランナーのメモリを使い尽くし、ジョブが止まるのを防ぐためです。
- **kirimasim**：最新の`main`を`release`プリセットでビルドしてformal以外の全件を実行します。
  `tools/results_ratchet.py`で、`results`ブランチの`latest/kirimasim.json`にある前夜の結果と比較し、
  前回一致したテストが今回不一致か未対応なら失敗にします。新規・既知の差分や前回結果がない場合は数えません。
  結果は先にアップロードするので、ジョブの成否によらずその晩の履歴に含められます。
  固定スイートの後に上流mainを再取得・ビルドしてランダム比較を実行し、非PASSがあれば失敗させます。
  再現資料は専用の`random-cross-kirimasim` artifactに保存し、固定結果の公開集計には加算しません。
- **lyra-build**：実行ごとにLyraの`main`の最新コミットを取得し、そのSHAをlyra-shardsジョブへ渡します。
  ソースの取得・ビルドキャッシュ・結果に記録するコミットには、同じSHAを使います。
  未キャッシュのコミットはBazelでLLVMを含めてビルドします。
  実行ファイルとrunfilesをBazelのツリーからコピーし、場所に依存するrunfilesマニフェストを除いてキャッシュに保存します。
- **lyra-shards**：lyra-buildが保存したビルドを4つの並列ジョブで復元します。
  同じ`LYRA_COMMIT`を使い、チェックアウト先に依存しないテストIDのSHA-256でformal以外のテストを分け、重複なく実行します。
  各テストステップは345分で失敗として止まり、途中までのログを保存します。
  分割のartifactは、公開するシミュレータ結果と別の名前にします。
  過去の所要時間は[Lyraの実行記録](readme-records-20261101.ja.md#lyra-runtime-records)を参照してください。
- **lyra**：4つの分割がすべて成功してから統合します。担当テストの過不足と入力・ランナーの指紋を照合し、版とコンパイラ設定の一致を求めます。
  分割の欠落・重複・途中の結果・古い証跡は統合結果を書く前に拒否します。
  公開側へ渡すのは、全テストを含む1つの`lyra.json`です。
- **xezim-build**：実行ごとにXezimの`main`の最新コミットを取得し、そのSHAをxezimジョブへ渡します。
  Xezimの`Cargo.toml`が依存先`xezim-core`のコミットを固定しているので、このSHAでソース全体が決まります。
  未キャッシュのコミットはClang、LLVMのアーカイブツール、Rustのstableツールチェーンで`cargo build --release`し、
  実行ファイルと`include/`のCヘッダをキャッシュに保存します。
- **xezim**：そのビルドを復元してformal以外の全テストを実行します。Verilatorのジョブと同じく、
  各プロセスのアドレス空間を最大6 GBに制限します。テストのステップはジョブの制限時間の15分前に止まり、途中までのログを残します。
- **ghost**：公開前のゲストを非公開でビルドし、`tools/run_ghost_nightly.py`でformal以外の全テストを実行します。
  通常のテストは汎用ランナーに任せ、特別な準備が要るテスト（ライブラリマップ、事前コンパイル済みセル、
  対話的な再開、標準インクルード専用の検索パス、既定のキーワード集合の選択）は自分で実行します。
  第37章のprogramのVPIテストのうち解釈が分かれるものは、確認済みの別解釈の出力と一致すれば既知の差異とし、
  他のシミュレータ専用の期待出力しかないテストは適用対象外（件数では未対応）とします。
  取得先と実行プロファイルはSecretsから読みます。公開するのは仮名・ビルドのハッシュ・テスト結果で、
  ソースや取得・ビルドの出力はランナー内に留めます。
- **publish**：完了したジョブの`--json`結果を集め、`tools/results_history.py update`で
  `results`ブランチの履歴に追加し、その実行の結果ファイルだけで要求カバレッジを測定し、
  [差異一覧](simulator-differences.ja.md)が挙げる各テストの最新`master`での結果を
  `differences-on-master.ja.md`に書き（`tools/differences_status.py`）、[レビュー候補](review-candidates.md)を
  `review-candidates.md`・`review-candidates.ja.md`・`review-candidates.json`に書いて
  （`tools/review_candidates.py`）、pushします。
  実行の要約には、各シミュレータの件数、結果が変わったテスト、要求カバレッジを載せます。
  失敗したものも含めて6シミュレータすべての完了を待ち、publish成功時にグラフとレポートが更新されます。
  公開するのは`main`の実行だけです。別ブランチでの手動実行は、シミュレータを動かして結果を
  アップロードしますが、公開はしません。

各ジョブは[program/interfaceのVPI検査](../tools/run_program_vpi.py)で、[解釈が分かれる2本](../coverage/interpretation-splits.json)の観測と、スイートの収録数に含めない[独立したプローブ2本](../tests/ch37/program_vpi/)を別に記録します。Lyraでは、通常のランナーが元の2本をVPI非対応として実行前に除外したことを確認し、追加プローブも実行せず未対応と記録します。
`results`ブランチのレポートと進捗図は、従来の件数とは別に**規格適合テスト一致率**を示します。
適用できるテストとプローブ2本が分母で、解釈が分かれるテストと他ツール固有の期待出力を除きます。
規格機能の未対応は分母に残し、結果が欠けていれば率を示しません。

結果を作る前にNightlyジョブが失敗したシミュレータは、その晩の履歴から除きます。
次の実行では最後に保存できた結果と比較します。
固定テストの不一致は原則として記録だけに留めます。kirimasimの前回一致からの後退、ランダム比較の非PASS、ランナーが結果を書き出さずに終了した場合はジョブが失敗します。

<a id="contributing"></a>

## 変更への参加

Issueとコメントには、商用シミュレータの出力・診断を含めないでください。
添付ファイル・画像・波形・外部リンク・匿名化した抜粋・要約も対象です。
期待する動作はIEEE 1800-2023の条項番号と自作の再現例を使って説明してください。
[投稿方針](faq.md#q45-may-i-post-commercial-simulator-output-or-diagnostics-in-an-issue)を確認し、
投稿前にも方針を表示する[Issueフォーム](../.github/ISSUE_TEMPLATE/report.yml)を使ってください。

既存の期待結果を変更・削除・緩和するときは、理由とIEEE 1800-2023の条項を示してください。
規格の本文・図・サンプルコードはコピーせず、自分たちの言葉で動作を説明し、条項番号を引用します。

`tools/new_test.py`は、メタデータと空の`.expected`を持つひな型を作ります。
説明、コメント、設計、期待出力が必要な箇所にはTODOが残ります。

```sh
python3 tools/new_test.py ch16 test_sequence_and --lrm "16.9.5"
python3 tools/new_test.py ch9 test_illegal_always_comb_delay --lrm "9.2.2.2" --illegal
```

新しいテストは、次を満たすようにします。

- 名前は`test_<確認内容>.sv`とし、`:lrm:`の先頭条項の章に対応する`tests/chNN/`に置きます。
- メタデータコメントと、引用条項の要求とその観測方法を説明するコメントで始めます。
  コメントは1行80桁、コードは100桁までです。コメント行の先頭を`Verilator`にしません。
  Verilatorが指令と解釈し、BADVLTPRAGMAで止まるためです。
- 規格が定める結果だけを出力し、`$finish`かイベントの終了で終わります。
  信号と、その信号から計算した値（継続代入の出力など）の両方を待つイベント制御は、
  同じ時間ステップに1回または2回起動し得るので、そのような値は固定時刻に出力します。
- 不正な設計の意図した一つの誤りを除き、規格上正しいコードにします。特にANSI形式の入力ポートで、
  2値型や仮想インターフェースなどネットにできない型を使うなら、`var`を付けます（`input var bit d`）。
  ポート種別を省略した入力はネットであり、ネットの型は4値の整数型か、その配列・構造体です（23.2.2.3、6.7.1）。
- 不正な設計は`:should_fail_because:`に理由、`:expected_stderr_regex:`にエラーのファイルと行を
  指定します。ライブラリマップがソースファイル全体を対象とするエラーを出す場合は、宣言済みの
  ソースファイル名と固有の診断内容を指定します。妥当な報告位置をすべて許容し、他の誤りを含めません。
  リリースが未対応の構文を理由に拒否する場合は、テストのコメントに明記します。
- 「期待出力の決め方」に従って規格から期待値を決め、可能ならIcarus Verilog 13.0かVerilator
  （固定版を5.052から移すまでは5.054。[移行中の固定版](simulator-differences.ja.md#verilator-5054-interim)）で
  確認します。規格と異なる箇所は[差異一覧](simulator-differences.ja.md)とテストのコメントに記録します。

新しくレビューした要求ごとに、境界値・不正ケースも含め、要求と観測を
[`coverage/behaviors.json`](../coverage/behaviors.json)に記録します。
条項の引用から要求カバレッジを推測せず、未レビューの要求は未レビューのまま見えるようにします。

テストを追加・変更した後は、決まった順番で[報告を再生成](changing-the-suite.ja.md#regenerate-the-reports)し、
チェック用ワークフローと同じ[検査を実行](changing-the-suite.ja.md#run-the-checks)します。
[スイートの変更手順](changing-the-suite.ja.md)では、要求に対応付けたテスト、保存する実行結果、
生成器、ランナー、資料の扱いも説明しています。

手書き資料は日英の両方を更新してから、
`python3 tools/documentation_languages.py --record`と`--check`を実行してください。
[翻訳の保守手順](../tools/doc_locales/README.ja.md)と[資料一覧](README.ja.md)を参照してください。
現在の状態は[README](../README.ja.md)に記載し、日付付きの作業・測定記録は[履歴](history.ja.md)に残します。

`tools/lint_metadata.py`は、上のルールのうちスクリプトで確認できるものを報告します。
フィールドと値、値のないフィールド、2回書いたフィールド、ほかのテストと重複する`:name:`、コンパイルできない`:expected_stderr_regex:`、
`:lrm:`とその節が規格にあるかとディレクトリ、`:fourstate: no`でのx/zリテラル、期待出力、
不正な設計のフィールドとその`:expected_stderr_regex:`がファイルと行を指すか、指定ファイル、行長、`Verilator`で始まるコメント、
時刻を出力する場合の`` `timescale ``、ひな型のTODO残りなどです。ルールの一覧はdocstringにあります。
`tools/lint_baseline.txt`には、テストとルールの組ごとに既知の問題の件数を記録します。
あるルールの問題がその件数より多いテストは、そのルールが既に記録されていても報告します。

このリポジトリの資料の多くはAI（Claude Code、Codex、OpenCode）の支援で作りました。
期待結果を規格と照合する責任は人にあります。
