<a id="extracting-requirements-from-the-pdf-of-ieee-1800-2023-and-verifying-them-with-tests"></a>

# IEEE 1800-2023のPDFから要求を抽出し、テストで検証する手順

[English](requirements-to-tests-method.en.md) / [日本語](requirements-to-tests-method.md)

この文書は、規格のPDFを出発点に、要求台帳を作り、既存テストとの照合と新規テストの作成で検証を積み上げ、網羅率を計測するまでの手順をまとめたものです。 2026-10-22〜24の作業（要求の全抽出、20%→52.2%までの照合・テスト追加、台帳の見直し）で使った方法を、別の担当者が同じ結果を再現できる形で書いています。 作業はまだ途中で、未完了の部分は「既知の限界」に書いています。

関連資料: [要求抽出の結果](requirement-extraction.md) / [解釈・再検討記録](requirement-extraction-notes.md) / [計測規則と更新手順](../coverage/README.md) / [テストの書式](../README.ja.md#test-format) / [半導体の仕様書への一般化](spec-to-verification-method.md) / [SVA参照評価器とフォーマル検証](sva-reference-formal-verification.md)

<a id="1-premises-and-principles"></a>

## 1. 前提と原則

- **規格の本文を複製しない。** PDFと抽出テキストはリポジトリの外に置きます。台帳・テスト・コメントには、要求を自分の言葉で書き、節番号と出典ブロックIDを引用します。ヘッダの定数名と値、予約語のように、インターフェースそのものである事実は扱えます。
- **期待値は規格から先に決める。** シミュレータの出力を期待値に写しません。シミュレータは、期待値を確かめるためと、`:oracle:`を記録するためだけに使います。
- **作成担当とレビュー担当を分ける。** 照合案と新規テストは、作成者とは別のレビュー担当者が仕様上の反例や見落としがないかを確認し、合格したものだけを台帳へ取り込みます。不確かなものは却下します。
- **AIのレビューは人の承認ではない。** 台帳の`reviewer`欄と資料に、その旨を必ず書きます。
- **数値を守るより正しい集計を優先する。** 誤りが分かった対応は取り下げ、基準値は理由を付けて書き直します。

<a id="2-the-whole-flow"></a>

## 2. 全体の流れ

![出典を索引化して要求を抽出する（A・B）。台帳を見直し（C）、既存テストとの照合（D）、新規作成（E）、表のテスト生成（E′）で対応する。独立レビュー（F）を経て統合・計測・記録（G）へ進む。](diagrams/requirements-flow.ja.svg)

各段階の成果物は`coverage/`の台帳と`docs/`の資料で、Gの統合時にまとめて検査します。
出典索引には位置とハッシュを記録し、抽出結果と出典監査はそれぞれ `coverage/behaviors.json` と `coverage/requirement-audit.json` に保存します。

<a id="3-preparation"></a>

## 3. 準備

<a id="31-data"></a>

### 3.1 資料

- 規格のPDFと、`pdftotext -layout`で抽出したテキスト（`out/lrm_pdftotext_layout.txt`）を、1つの資料ディレクトリに置きます。ツールの既定の場所は`tools/requirement_source.py`の`DEFAULT_SOURCE`です。
- PDFと抽出テキストのSHA-256は、`coverage/standard-sections.json`と`coverage/requirement-source-index.json`に固定されています。 `python3 tools/behavior_coverage.py --check --verify-source <資料dir>`で、手元の資料が同じ版であることを確かめます。

<a id="32-simulators"></a>

### 3.2 シミュレータ

保存済みの実行証跡と同じ版を使います。版が違う結果は、別の実行回として扱われます。

| シミュレータ | 版 | 用途 |
| --- | --- | --- |
| Icarus Verilog | 13.0（保存済みの結果の版の表示は、2026-11-07以降は`Icarus Verilog version 13.0 (stable) (v13_0)`、それより前の多くは下のmacOS向けの修正を入れた`(v13_0-dirty)`） | 第一の確認先。`iverilog@13.0` |
| Verilator | 5.052（2026-11-14から固定版を移すまでに追加するテストは5.054） | Icarusが規格に従わない、またはコンパイルできない場合。seed 1と73の両方で一致したら`verilator@5.052`（5.054で確かめたテストは`verilator@5.054`。[移行中の固定版](simulator-differences.ja.md#verilator-5054-interim)） |

Icarus 13.0は、`v13_0`タグからビルドします。macOSでは、次の2点が必要です。

- Homebrewのbison（`PATH=/opt/homebrew/opt/bison/bin:$PATH`）を使う。
- `driver/main.c`の`#include "ivl_alloc.h"`の後に、`#if defined(__APPLE__)` `#include <mach-o/dyld.h>` `#endif`を足す。

ビルドしたものは、実行ファイルの位置からライブラリを探すので、場所を移しても動きます。 `run_icarus.py --iverilog-bin <dir>/bin`で指定します。Verilatorは`OBJCACHE=ccache`を付けるとビルドが速くなります。

<a id="33-repository-tools"></a>

### 3.3 リポジトリのツール

| ツール | 役割 |
| --- | --- |
| `tools/requirement_source.py --show <節>` | 節の本文をブロックID付きで表示（本文はリポジトリに出力しない） |
| `tools/import_standard_sections.py` | 節台帳の取り込みと検査 |
| `tools/behavior_coverage.py` | 台帳の検査、計測、基準値、履歴、生成レポート |
| `tools/requirement_audit.py` | 出典監査と台帳の双方向の照合（`behavior_coverage`から呼ばれる） |
| `tools/requirement_matching.py` | 全テストの引用節・対応・保留判断の台帳（`coverage/test-matching/`） |
| `tools/run_icarus.py`、`tools/run_verilator.py` | 実行と判定。`--json`で入力ハッシュとランナーのハッシュ付きの結果を書く |
| `tools/run_sby.py` | `:type: formal`の`:formal_case:`をSymbiYosysで検査。シミュレーションランナーの対象からは除外する |
| `tools/new_test.py` | 新規テストの雛形 |
| `tools/lint_metadata.py` | メタデータと書式の検査 |
| `tools/suite_stats.py`、`suite_catalog.py`、`coverage_depth.py` | READMEの表、カタログ、深さの集計 |
| `tools/review_sample.py` | 固定版のoracleがないテストを層ごとに無作為に選び、人の判定を`coverage/human-review.json`に記録して、層ごとの誤り率の上限を出す（[人による抽き取りレビュー](review-sample.md)） |
| `tools/interpretation_splits.py` | 規格の読み方が割れるテストの台帳`coverage/interpretation-splits.json`と、その報告（[読み方が割れるテスト](interpretation-splits.md)） |
| `tools/sv2023_features.py` | 1800-2023で加わった機能とそれを使うテストの台帳`coverage/sv2023-features.json`と、その報告（[1800-2023で加わった機能のテスト](sv2023-features.md)） |
| `tools/metamorphic.py` | 意味を変えない変換の前後で、同じシミュレータの正規化した出力を比べる。期待出力は使わない（[メタモルフィック検査](metamorphic.md)） |
| `generators/` | 表形式の要求を網羅する生成テスト |

<a id="34-reference-kit-toolsmatching_kit"></a>

### 3.4 照合キット（`tools/matching_kit/`）

照合案の受付、レビュー担当者の判定、統合を機械化した補助スクリプトです。使い方は[キットのREADME](../tools/matching_kit/README.ja.md)にあります。 照合案・判定・メモは、リポジトリ外の作業ディレクトリに追記型のJSONLとして置きます。リポジトリを変えるのは`merge.py`だけです。

| スクリプト | 役割 |
| --- | --- |
| `partition.py` | 未対応の要求を、節を分けずに担当範囲のファイルへ区切る。引用テストのある要求は`p..`（先に照合）、候補のない要求は`g..`／`a..`／`h..`（既存テストの追加調査、必要なら新規作成）。候補がないことだけでは、既存テストがないとは判断しない。 |
| `propose.py` | `req`（要求・出典・候補テスト・既存の保留）、`test`（テストのヘッダ・入力ファイル・リンク）、`scope`（担当範囲の進捗）、`add`／`group`／`hold`（照合案の追記）、`verdict`／`testverdict`（レビュー担当者の判定）。追記の時点で`behavior_coverage.validate()`と同じ条件を検査する。条件は、節の引用、正常系テストと規格違反テストの一致、anchorの実在、入力ファイル、既存の保留、取り下げ済みの組（`withdrawn-20261023.json`）、利用禁止のテスト。 |
| `merge.py` | 最新の判定が`accept`の案だけを、統合直前の台帳に対して再検査してから`behaviors.json`と`test-matching-reviews.json`へ統合する。入力digestは統合の時点で計算する。統合済みの案は飛ばす。担当者名と日付は引数で渡す。 |
| `runsim.py` | Icarus 13.0とVerilator 5.052（seed 1/73）で実行し、どれが一致するかを表示する。固定版を5.054へ移す間は、新しいテストに`--verilator`で5.054のビルドを渡す。 |
| `workflows/*.js` | Claude CodeのWorkflowで、区間ごとに作成担当とレビュー担当を流すスクリプト（10章）。指示文に判断基準が入っている。どのスクリプトも`runsim.py`に`--verilator`を渡さず、`gap.js`の指示文は新しいテストに`verilator@5.052`を付けるよう書いているので、固定版を移す間は7.1の5.054の扱いに読み替える。 |

`tools/test_matching_kit.py`が、検査の主な条件をCIで確かめます。

<a id="4-stages-a-and-b-extraction-of-the-requirement-and-source-verification"></a>

## 4. 段階A・B：要求の抽出と出典監査

[要求抽出の結果](requirement-extraction.md)と[計測規則](../coverage/README.md)に詳しい規則があります。要点は次のとおりです。

1. **出典索引**：全1,740節について、PDFのページと行の位置、出典ブロックの境界、各ブロックのSHA-256を記録します（`requirement-source-index.json`、本文は含めない）。
2. **節台帳**：各節の規定と参考の別、状態（`unreviewed`→`in_progress`→`complete`／`no_behavior`）、確認メモを記録します（`standard-sections.json`）。
3. **要求の行**（`behaviors.json`）：1行は「1つの条件または観測の単位」です。
   - `id`、`clause`、`kind`（`normal`／`error`／`boundary`）、`modality`、`behavior`、`acceptance`、`source_note`、`source_spans`（節とブロックID）、`checks`を持たせます。
   - `checks: []`は未対応の意味です。
4. **出典監査**（`requirement-audit.json`）：全ブロックを`requirements`／`heading`／`informative`／`example`／`reference`のどれかに分類します。`requirements`の場合は、どの要求に対応するかを書きます。`source_spans`と双方向で照合されます。
5. **解釈保留**：規格の中で整合しない記述は、`interpretation_issue`を付けて行に残し、節を`in_progress`にします。この行にはテストを対応付けられません。
6. **分母**：登録行の全体が暫定値の分母です。`denominator_review.state`は、意味上の重複整理と保留の解決を経て承認されるまで`pending`のままにします（このスイートでは2026-10-28に`approved`になりました）。

抽出のときに守ること（見直しで分かったこと）：

- **観測できる形で書く。** 「予約されている」ことは、識別子に使うと拒否されることでしか観測できません。このような行は、最初から`kind: error`で書きます。
- **正常系テストと規格違反テストを1行に混ぜない。** 「Xは受理され、Yは拒否される」は2行に分けます。照合のツールが、正常系の行に規格違反テストを対応付けることを拒むためです。
- **実装依存の前提を受入条件で固定する。** 例：`begin_keywords`を書かないときのキーワード集合は実装依存なので、版を明示した範囲で書く。
- **使い方の規則（アプリケーション側の義務）や値の意味づけは、ヘッダの宣言を述べる行と分ける。** 例：「各値形式に対応するメンバー」「ユーザーは直接インクルードしないこと」。宣言は宣言の行に、使い方は使い方の行にします。
- **既存の行と意味が重なる行を増やさない。** 分母が膨らみ、確定値の承認が難しくなります。

<a id="5-stage-c-re-examination-of-the-register"></a>

## 5. 段階C：台帳の見直し

<a id="51-transformation-to-observable-form"></a>

### 5.1 観測可能な形への組み替え

要求IDと`source_spans`を保ったまま、`kind`、`behavior`、`acceptance`を書き直し、`source_note`に変更の日付と理由を追記します。 要求の内容が変わるので、基準値を理由付きで書き直します。

```sh
python3 tools/behavior_coverage.py --write-baseline --update --require-source-reviewed \
  --history coverage/behavior-history --reason '具体的な理由'
```

分母のSHA-256は変わります。変更前後の割合を比べるときは、分母を明記します。

<a id="52-resolving-pending-interpretations"></a>

### 5.2 解釈保留の解消

規格の公式な正誤表がないことを前提に、次の基準で判断します。

- **解消する**：規格の内部に決定的な根拠がある場合。
  - 本文の綴りが、規範的なヘッダ（附属書I/K/M）やAPI・構文・表の定義と食い違い、定義側が一貫している場合。
  - 式の誤りが、同じ概念を定める本文や他の式から一意に復元できる場合。
- **保留を続ける**：規範どうしが実質的に衝突し、どちらを採っても他方を捨てる場合。根拠が推測にとどまる場合。

2026-10-28の分母レビューでは、本文から一意に決まる解釈に加え、規範の衝突に対する 明示的な方針選択も記録して、残る19論点・21行を解決しました。当時の台帳にあった解釈保留を解消しました。 方針選択をIEEE公式の訂正とは扱いません。[採用した解釈と限界](denominator-review-20261028.md)を参照し、 新たな衝突を見つけた場合も根拠と選択を明記してください。

手順：

1. 論点ごとに、分析担当が判断・根拠（節とブロックID）・書き直した要求文・節の確認メモを作る。
2. 別のレビュー担当が仕様上の反例や見落としがないかを確認する。
3. 採用された論点の行から`interpretation_issue`を外し、`source_note`に採用した解釈を追記する。
4. 節に他の保留が残らなければ、`standard-sections.json`と`requirement-audit.json`の両方で`complete`にする。
5. 保留を続ける論点には、[解釈・再検討記録](requirement-extraction-notes.md)に「決め手として欠けているもの」を書く。

書き直した要求文が、正常系テストと規格違反テストの混在を新たに作っていないかも確認します（4章）。

<a id="6-step-d-comparison-with-existing-tests"></a>

## 6. 段階D：既存テストとの照合

<a id="61-candidates-and-constraints"></a>

### 6.1 候補と制約

- 候補は、要求の節を`:lrm:`で引用しているテストに限られます（`behavior_coverage.validate()`の制約）。
- 規格違反の検出を求める要求（`kind: error`）には、`:should_fail_because:`付きの規格違反テストだけを対応付けられます。
- 解釈保留の行、既存の保留判断がある組、取り下げ済みの組、利用禁止のテストは使えません。

<a id="62-criteria-for-registering-mappings"></a>

### 6.2 対応を登録する基準

1. 要求の`behavior`・`acceptance`・`source_spans`と、該当節の本文・図表を読む。
2. テストの`.sv`、C helper（`:vpi_c:`／`:dpi_c:`）、include、期待出力まで読む。
3. 「この動作を誤実装したら期待出力が変わるか」を、具体的な値・時刻・型・対象で答えられる場合だけ登録する。
4. 次のものは、要求全体の証拠にしません。
   - 引用節・テスト名・説明文・APIが呼ばれた事実だけ
   - 非NULLだけの確認、常に0でも通る検査、真になる入力しかない比較
   - 別の型へ代入して元の型が見えない確認
   - count／typeだけで対象の同一性を見ない検査
   - 規格が順序を決めない評価（同じ式の中の関数呼び出しの順など）に依存する観測
5. 独立した複数条件の一部しか見ていなければ登録しません。全条件を複数のテストで分担できるなら、`check_groups`（グループ内はAND、グループ間はOR）にします。
6. `checks`には、テスト、日本語の観測内容と誤実装との区別、日付、担当、入力digest、`evidence`（テスト刺激（スティミュラス）の行と期待出力の行の文字列anchor）を残します。

<a id="63-decisions-to-hold-mappings"></a>

### 6.3 保留判断

対応を見送った理由が後の作業に役立つ場合は、`test-matching-reviews.json`に記録します。

- 区分は`partial_observation`／`oracle_issue`／`citation_refinement`／`compound_requirement`です。
- 説明文の先頭に、通し番号（M01、M02…）を付けます。
- 期待値が規格と矛盾するテストや、正常系なのに規格違反を含む構文を含むテストは`oracle_issue`です。テスト自体はこの作業では直しません。

<a id="64-results"></a>

### 6.4 実績

照合だけでは、区間あたり8〜35要求（未対応要求の約6〜15%）しか採用されませんでした。 主な理由は、要求の条件を刺激する既存テストがそもそも無いことです。まず既存テストとの対応を確認し、不足分は新規テストで埋めます。

<a id="7-step-e-creating-a-new-test"></a>

## 7. 段階E：新規テストの作成

<a id="71-common-rules"></a>

### 7.1 共通の規則

README の「テストフォーマット」「メタデータ」「テストの判断方法」「Cコードでのテスト」「期待される出力の出所」「貢献」に従います。要点は次のとおりです。

- `tools/new_test.py chNN test_<内容> --lrm "節 ..."`で雛形を作ります。置き場所は、先頭の引用節の章のディレクトリです。対応付ける要求の節は、必ず`:lrm:`に含めます。
- 期待出力の表示形式がシミュレータごとに異なる場合は、`:expected_stdout_icarus:`・`:expected_stdout_verilator:`・`:expected_stdout_kirimasim:`・`:expected_stdout_lyra:`を追加し、共通の`:expected_stdout:`は残します。シミュレータ別のフィールドが優先されます。追加してよいのは、`%p`の空白など、規格がツールに委ねた表示形式だけが異なり、両方の出力が規格に適合する場合です。両方の出力を実際に記録し、差分の理由をテストのコメントと作業ノートに書きます。規格が実行順序を定めない場合は、その順序をシミュレータ別の期待値として固定せず、順序に依存しない結果を観測します。参照する全期待値ファイルは入力ハッシュに含まれ、どれを変えても実行証跡は無効になります。
- 1本で、密接に関連する1〜数個の要求を完全に検証します。誤実装なら出力が変わるよう、対照となるケースを入れます（真と偽、境界の両側、x/zを扱う要求ではxとzの両方）。出力は規格が決める値だけにし、実際の値を表示します。
- 期待値を先に書き、`runsim`で確かめます。一致しなければ、まず自分の期待値を規格で確かめ直します。シミュレータ側の誤りなら、`docs/simulator-differences.md`とテストのコメントに書きます（未対応の構文は記録しない）。
- `:oracle:`の付け方：
  - Icarus 13.0が一致すれば`iverilog@13.0`を付ける。
  - Verilatorのseed 1と73の両方が一致すれば`verilator@5.052`を付ける。2026-11-14から固定版を5.054へ移すまでに追加するテストは、5.054で確かめて`verilator@5.054`を付ける（[移行中の固定版](simulator-differences.ja.md#verilator-5054-interim)）。
  - どちらも一致しなければ`spec`だけにする。
  - kirimasim、Lyra、Ghostの結果は`:oracle:`に記録しない。これらは、期待値の裏付けを増やすための比較用です（nightlyで実行）。
  - `:fourstate:`と`` `timescale ``は実態に合わせる。
- 規格違反テストは、`kind: error`の要求にだけ使います。意図した違反を1つだけ含め、`:expected_stderr_regex:`で妥当な診断位置と必要な診断内容を指定します。複数の報告位置が妥当なら、それらを許容します。未対応構文のエラーを、規格違反の検出と取り違えないようにします。
- 規格が不正入力の結果を定めず、診断も任意としている場合は、対象の要求を明記した実行プロファイルで検証します。合法な対照の出力と不正入力を渡す直前まで到達したことを照合し、その後の診断や戻り値は観測として記録します。
- コメント行を「Verilator」という語で始めないでください（BADVLTPRAGMAになる）。実行に数秒以上かかるテストや、巨大なメモリを使うテストは避けます。

<a id="tests-of-72-vpi-dpi"></a>

### 7.2 VPI・DPIのテスト

- CとC++の両方でコンパイルできるように書きます。C++でコンパイルする場合だけ、`#ifdef __cplusplus`で囲んだ`extern "C" {`と対応する`}`を有効にします（VerilatorはC++としてコンパイルします）。
- Verilatorは、`vpi_register_systf`で登録したシステムタスクを呼べません。Verilatorでも動かしたい出力は、`cbStartOfSimulation`などのコールバックか、`vlog_startup_routines`から出します。
- 標準ヘッダだけをインクルードします（`vpi_user.h`、`sv_vpi_user.h`、`svdpi.h`、Cライブラリ）。
- どちらのシミュレータでも動かない`:oracle: spec`のテストは、1800-2023版の標準ヘッダ（Verilator同梱の`vltstd`）に対して、CとC++の両方でコンパイルできることを確かめます。

<a id="73-technique-for-verifying-the-specification-of-headers"></a>

### 7.3 ヘッダの規定を検証する技法

附属書I/K/L/Mのような、ヘッダの定数・宣言の要求に使った技法です。

- **定数**：`#ifdef`で囲み、未定義なら行が欠けるようにします。値は`enum`の初期化子に使い、整数定数式でなければコンパイルを止めます。さらに`1 / (INT_MIN <= c && c <= INT_MAX)`でint範囲外も止めたうえで、数値を出力します。
- **型と宣言**：`SAME_TYPE(e, T)`で、評価されない式の型を完全一致で比べます。Cでは`_Generic`、C++では`decltype`と自作の`same<A,B>`テンプレートを使います（`<type_traits>`は使えない）。関数はリンクされないので、シミュレータが実装していない関数でも宣言だけを検査できます。
- **構造体**：フィールドの順序は`offsetof`の大小で確かめます。共用体であることは、全メンバーの`offsetof`が等しいことで確かめます。typedef名は、ポインタ型の一致で確かめます。
- **ガード**：アプリケーション側で先にガードマクロと別の型を定義し、ヘッダが型定義を省くことを確かめます（省かなければ二重定義でコンパイルが止まる）。2つのヘッダを順に読み込む方法でも確かめます。二重インクルードの検査では、マクロを別の値に定義し直してから読み込み、値が保たれることを見ます。
- **マクロの値**：`#if`は未定義の名前を0として扱うので、`defined()`も確かめるか、Cの定数式へ退避して比べます。式そのものが規定されている場合は、展開結果を文字列化して比較します。
- **自己確認**：規格本文のソースから復元した参照ヘッダに対して、テストをネイティブでコンパイル・実行し、期待出力と一致することを確かめます。

<a id="74-table-format-requirements-are-generated-by-the-generator"></a>

### 7.4 表形式の要求は生成器で作る

1行が「表の1セル」に当たる要求（予約語、定数など）は、`generators/`に生成器を書きます。

- 参照モデルは規格の表から作ります。表どうしの一致（例：版ごとの追加分の和が附属書Bと一致すること）を、生成器の中で検査します。
- 規格違反テストのケースは`Case(should_fail_because=...)`とし、本文のエラー行を「`// illegal`」で終えます。`common.render`が、その行番号から`:expected_stderr_regex:`を作ります。
- 実行結果から`generators/oracles.txt`に`:oracle:`を記録し、`generate.py`で書き直します。`record_oracles.py`は、渡した結果にあるテストの、渡したシミュレータの印だけを付け外しします（2026-11-21から）。
- 生成器のコメントを直すと、エラーの行番号が変わることがあります。照合案のanchorも合わせて直します。

<a id="8-stage-f-independent-review"></a>

## 8. 段階F：独立レビュー

レビュー担当者は、作成者の説明を鵜呑みにせず、規格本文とテストを自分で読んで仕様上の反例や見落としがないかを確認します。

- **テストの判定**（`testverdict`）：期待出力の全行を規格から自分で導いて照合します。規格適合性、決定性、メタデータ、lint、`:oracle:`の記載と実際の一致も確かめます。期待値が規格から導けないテストは`defective`です。
- **照合案の判定**（`verdict`）：刺激が要求の全条件を起こし、期待出力が誤実装と区別できる場合だけ`accept`にします。テストが`defective`なら`reject`、不確かなら`reject`です。
- **故障注入による検出確認**：規格どおりのヘッダや入力を1か所ずつ誤らせ、出力が変わるかビルドが止まることを確かめます（ミューテーションテスト）。
- **大量の機械的な案**：独立に抽出した値（例：PDFの表から別の方法で取り出した一覧）との照合結果に基づいて、スクリプトで一括判定してよいことにします。
- **横展開**：レビュー担当者がある種類の欠陥を見つけたら、採用済みの全件を同じ観点で点検します。 2026-10-24には、`input int`で欠陥とされた3本をもとに点検し、採用済みの1本と既存テスト7本に同じ形が見つかりました。
- **実績**：2026-10-24の13区間では、新規テスト624本のうち30本（約5%）が欠陥、照合案2,215件のうち166件（約7%）が却下でした。 欠陥30本のうち、期待値そのものの誤りは4本でした。残りは、規格が決めない値の出力（7本）、設計の規格適合性（7本）、規格違反テストのエラー行（6本）、メタデータ（5本）、書きかけ（1本）です。

これまでの検証で見つかった穴（同じ種類の誤りを最初から避けるためのチェックリスト）：

| 指摘 | 対策 |
| --- | --- |
| `(int)`キャストで、浮動小数の定義を区別できない | `enum`の初期化子に使う |
| int範囲外の値が切り詰められて一致する | 範囲検査で0除算させる |
| 共用体であることを確かめていない | 全メンバーの`offsetof`が等しいことを見る |
| ガードは定義の有無しか見ていない | 先にガードを定義して、ヘッダが省くことを確かめる |
| `#if`は未定義の名前を0として扱う | `defined()`を併用するか、Cの定数式へ退避する |
| 未定義動作に依存する検査（例：32ビットのシフト） | 対応付けを見送る |
| 複合要求の一部（z側だけ、縮む場合がない、片方の向きだけ）しか観測していない | 対照のケースを足すか、AND集合にする |
| 個数だけで、同一性を見ていない | 対象の名前・値で照合する |
| 同じ`$display`の中の評価順に依存する | 規格が順序を決めない観測をしない |
| 規格違反テストの`:expected_stderr_regex:`が、違反の前後にある規格上正しい行を指す | 「`// illegal`」の行と照らし、正しい実装がその行で報告することを確かめる |
| 規格違反テストに、意図した違反とは別の違反が重なる（例：automaticタスクの項目への階層参照） | 違反を1つにし、それを除いた設計にエラーがないことを確かめる |
| ANSI形式で種類を省いた入力ポートで、ネットに使えない型（`input int`などの2値型、仮想インターフェース）を使う | `input var int`のように`var`を付ける（23.2.2.3、6.7.1） |
| 違反の行に付けた説明のコメントが、それ自体で違反になる（`` `line ``と同じ行のコメントは22.12で禁止） | 指令の行にはコメントを置かない |
| 強度やtri-stateを出力するのに`:fourstate: no`になっている | 強度の構文を使うテストは`:fourstate: yes`にする |
| 未サイズの値の`$bits`、同時刻の事象の順序、VPIの反復順や要素名のように、規格が決めない値を出力する | 出力しないか、規格が決める形に変える |
| マクロの展開文字列から空白を消すと、`< <`と`<<`を同一視し、別マクロ経由の定義も見分けられない | トークン境界を保つ。定義そのものの一致を求める行では元のreplacement listを調べ、展開結果だけを完全な証拠にしない（[有限の反例](../coverage/qualification/signed-macro-token-audit-20261120.json)） |

<a id="9-stage-g-integration-measurement-and-recording"></a>

## 9. 段階G：統合・計測・記録

1. `defective`のテストと、判定のないテストを取り除きます（または、リポジトリ外へ退避します）。生成物は`tests/`を全件走査するので、未検証のテストを作業ツリーに残したまま再生成しないでください。
2. 残ったテストのlintを通し、事前実行で`:oracle:`の記載と実際の結果が食い違わないことを確かめます。 新しいテストが、ほかに引用するテストのない節を1本だけで引用していないかも、ここで`coverage_depth.py --check --minimum-tests 2`で確かめます。引用した節には2本以上のテストが必要です。背景として引いただけの節なら、`:lrm:`から外します。
3. 記録用に本実行し、`coverage/results/<名前>-<日付>-icarus13.json`、`-verilator5.052-seed1.json`、`-verilator5.052-seed73.json`として保存します（名前にVerilatorの版を入れます。2026-10-31までの結果は`-verilator-seed1.json`の形です。固定版を移す間に5.054で実行した結果は`-verilator5.054-seed1.json`のようにします）。比較用にkirimasimで実行した結果は`-kirimasim-<コミット>.json`のように保存します。全件の結果は上書きしません。部分実行の結果も合成しません。
4. 採用された案を統合します。統合は「未対応の要求」だけを受け付けます。入力digestは統合の時点で計算するので、テストを確定させてから行います。

   ```sh
   python3 tools/matching_kit/merge.py <work>/proposals/<wave> \
     --reviewer '<モデル名> (AI); not an independent human review' --date YYYY-MM-DD
   ```

5. 生成物を更新します。

   ```sh
   python3 tools/behavior_coverage.py --update --require-source-reviewed --history coverage/behavior-history
   python3 tools/requirement_matching.py --update
   python3 tools/suite_stats.py --update
   python3 tools/suite_catalog.py --update
   python3 tools/coverage_depth.py --update
   python3 tools/interpretation_splits.py --update
   python3 tools/sv2023_features.py --update
   ```

   `sv2023_features.py`の報告は、台帳に載るテストの入力の指紋と`coverage/results/`の保存結果を読むので、テストや保存結果を変えたときも作り直します。`interpretation_splits.py`の報告は台帳から作ります。

   統合した後でテストを直した場合は、次のようにします。
   - 直したテストを再実行し、`coverage/results/<名前>-refinement-<日付>-*.json`のように別名で保存します。
   - 台帳の`inputs_sha256`を新しい入力で計算し直します。
   - ベースラインとの差分になるので、`behavior_coverage.py --update --require-source-reviewed --write-baseline --reason '<理由>'`で理由を残します。
   - `--history`は、作業の最後に1回だけ付けます。付けるたびに、履歴が1件増えます。

6. 文書を更新します：結果報告（新規）と[履歴](history.ja.md)からのリンク、READMEの今の数値（READMEには今の情報だけを書き、日付の入った経過は履歴に置く）、`coverage/README.md`の結果ファイル一覧、累積の指摘資料、`docs/simulator-differences.md`。
7. 全検査を通してからコミットします。Checkのreadmeジョブ（`.github/workflows/check.yml`）は、このうち`--verify-source`と`git diff --check`以外を実行します。

   ```sh
   python3 -m unittest discover -s tools -p 'test_*.py'
   python3 tools/behavior_coverage.py --check --require-source-reviewed --verify-source <資料dir>
   python3 tools/requirement_matching.py --check
   python3 tools/review_sample.py check
   python3 tools/interpretation_splits.py --check
   python3 tools/sv2023_features.py --check
   python3 tools/suite_stats.py --check
   python3 tools/suite_catalog.py --check
   python3 tools/coverage_depth.py --check --minimum-tests 2
   python3 generators/generate.py --check
   python3 tools/generator_catalog.py --check
   python3 tools/interaction_coverage.py --check
   python3 tools/chapter_cross_matrix.py --check
   python3 tools/chapter_cross_triage.py --check
   python3 tools/combination_gaps.py --check
   python3 tools/documentation_languages.py --check
   python3 tools/lint_metadata.py
   git diff --check
   ```

8. push した後、最初のnightly（または手動実行）で、すべてのシミュレータのジョブ（Lyraは`lyra-build`、4つの`lyra-shards`、統合の`lyra`）が最後まで走ったことを確かめます。 新しいテストが、シミュレータを暴走させることがあるためです。2026-10-24には、規格違反を含むシーケンスの循環でVerilatorが再帰を止めず、ランナーのメモリを使い切ってジョブが止まりました。いまはVerilator、Lyraの各分割、Ghostのジョブで、プロセスごとのアドレス空間を6GBに制限しています。

<a id="reading-measurements"></a>

### 計測の読み方

- **暫定値**：全登録行を同じ重みで数えます。附属書の定数や予約語は、1個が1行です。このため、それらの行で値が大きく動きます。全体の値と並べて、本文（1〜40章）だけの値と章別の内訳を必ず載せます。
- **実行確認**：入力とランナーのハッシュが一致する`pass`だけを数えます。`known`、`unsupported`、`fail`、古い入力は数えません。 規格違反の検出を求める要求は、`:oracle:`に固定バージョンのトークンがあるシミュレータの結果だけを数えます。 AND集合は、同じシミュレータの同じ実行回でグループ内の全テストが成功した場合だけ数えます。
- **確定値**：分母の承認（意味上の重複整理と解釈保留の解決）までは出しません。このスイートの分母は2026-10-28にAIレビューで承認したので、いまの集計は確定値です（`behavior-summary.json`の`whole_standard_status`が`confirmed`）。

<a id="10-parallelization-and-cost"></a>

## 10. 並列化と費用

規模の大きい照合とテスト作成は、要求を節の順に約220要求ずつの担当範囲に分けて、並列に進めました。

| 構成 | 内容 | 実績 |
| --- | --- | --- |
| 照合担当＋レビュー担当 | 引用テストのある要求を照合する | 1組で約50万〜65万トークン。採用は8〜35要求 |
| テスト作成担当＋レビュー担当 | 照合で埋まらない要求に新規テストを書く | 作成担当1体で10〜76本のテストと、数十〜200件超の対応案 |
| 照合とテスト作成を1体で | 既存テストで足りればそれを使い、足りなければ書く | 引用テストのない範囲では、実質テスト作成 |
| 検証だけ | 作成済みの案とテストを検証する | 1体で約15万〜40万トークン |

- 同時に動かす担当は、マシンの負荷（シミュレータのビルド）を見て決めます。今回は18コアで、load average 6〜9程度でした。
- **中断と再開**：照合案・判定・テストの一覧は、すべて追記型のファイルに残します。中断時は、未検証のテストをリポジトリ外へ退避します。再開時は、まず検証だけを行い、足りなければ作成を再開します。
- **費用の目安**：附属書ヘッダの検証は3回で約130万トークン、解釈保留46件の見直しは約110万、予約語の生成テストの検証は約15万でした。 13区間の検証だけ（照合案2,215件、新規テスト624本、2026-10-24）は約560万トークンで、1区間あたり約43万でした。

<a id="11-fixed-for-reproducibility"></a>

## 11. 再現性のために固定するもの

- 資料：PDFと抽出テキストのSHA-256、出典索引のSHA-256。
- 台帳：分母のSHA-256（`behavior-summary.json`）、基準値（`behavior-baseline.json`の理由）、履歴（`behavior-history/`）、計測規則の版（`metric_policy_version`）。
- テスト：入力digest（テスト本体、期待値、C、include、`:files:`）、ランナーのSHA-256、シミュレータの版とseed。
- 判断：照合案と判定のJSONL、レビュー担当者の識別子、日付、担当、使った指示文（Workflowスクリプト）。
- 生成テスト：生成器の`VERSION`と`oracles.txt`。

履歴の各スナップショットの`executed`一覧は、同じ内容を最初の出現時にだけ保存します。
以後は`{"same_as_sha256": "<SHA-256>"}`で参照します。ハッシュは一覧を
`ensure_ascii=False`・区切り文字`(",", ":")`のJSONにしたUTF-8バイト列から計算します。
`tools/behavior_coverage.py`の`expand_history_lists(data)`で、各スナップショットを
独立した一覧へ復元できます。不明な参照はエラーにし、履歴を上書きしません。
この形式はmainと、この変更を含むコミットで実行したNightlyのresults側の履歴に共通です。
形式だけを変えるときは、圧縮・復元の往復で全内容の一致を確認し、件数・割合・分母を変えません。
過去のgitコミットも書き換えません。

<a id="12-known-limits-and-incompleteness"></a>

## 12. 既知の限界と未完了

- 2026-12-06時点の要求カバレッジ（テスト設計）は100.00%（12,332/12,332）です。実行確認率は、誰でも再現できるIcarus Verilog・Verilator・SymbiYosysの証跡で52.38%（6,460/12,332）、Ghostとkirimasimの結果を加えると91.71%（11,310/12,332）です。値は変わっていくので、今の値、パスの記録がまだない1,022要求、証跡は[集計概要](behavior-coverage-summary.md)を参照してください。以前の追加候補の一覧は[ギャップ調査](coverage-gap-recommendations-20261029.md)（2026-10-29）と[テストのない要求の仕分け](unmapped-requirements-20261120.md)（2026-11-20）です。
- 附属書Fは全253要求に対応とパス結果の記録があります。これは登録したモデル・条件の範囲での結果で、任意のSVAやシミュレータの実装全体を証明したものではありません。
- 34章、40章、VPI、DPI、タイミング検査には、利用可能なツールで観測できない要求が残ります。[保護エンベロープの境界](protected-envelope-boundary.md)と[ギャップ調査](coverage-gap-recommendations-20261029.md#8-追加しない方がよい領域)に範囲と理由を記録しています。これらも分母に残しています。
- 台帳の12,332件には、11月14日と15日の分割で加わった34件を含みます。program とインターフェースの所有関係を扱う4要件と、[同名セルの重複定義](portable-fixtures-20261216.md#bindings)を扱う1要件が解釈保留です。[program とインターフェースの解釈](vpi-program-interface-port-interpretation.md)を参照してください。人による独立したレビュー・承認は未実施です。節単位の出典しか持たない3行など、[分母レビューの限界](denominator-review-20261028.md#6-限界)も残ります。
- `:oracle: spec`だけのテストは、固定バージョンシミュレータでの期待結果の再現を登録していません。開発版や別ツールで一致する場合もあるため、「どのシミュレータでも動かない」とは限りません。期待値の規格照合はAIによるもので、人による確認は未実施です。
- 比較用のLyra（2026-10-24追加）は、独立した裏付けとしては限られます。Lyraとkirimasimはフロントエンドにslangを共有しているので、構文解析や展開に関する両者の一致は、独立した裏付けになりません。同時に加えたnvcは、SystemVerilogへの対応が少なく（合格は6,009本中1,611本）、DPI・VPIのテストも実行できないため、2026-10-25に外しました。
- 比較で見つかった`test_readmemh_address_range`の期待値は、規格に合わせて修正し、`:oracle:`を`spec`だけにしました。テストは保持しています。[修正内容と各ツールの結果](simulator-differences.ja.md#a-test-whose-expected-output-followed-both-releases-rather-than-the-standard)を参照してください。
- 照合キットのWorkflowスクリプトは、Claude CodeのWorkflowツールを前提にしています。ほかの環境では、指示文を同じ基準で使う必要があります。
- 附属書ヘッダのテスト24本を作った生成スクリプトは、使い捨てとしてリポジトリに入れていません。コミット済みのテストと、7.3節の技法が基準です。
