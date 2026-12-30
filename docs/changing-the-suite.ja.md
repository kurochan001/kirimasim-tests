<a id="changing-the-suite"></a>

# スイートの変更手順

[English](changing-the-suite.md) / [README](../README.ja.md) / [資料一覧](README.ja.md)

テスト・生成器・ランナー・資料を変えた後に、何を更新し、どの検査を実行するかをまとめた案内です。テスト自体の決まりは[変更への参加](suite-reference.ja.md#contributing)、期待結果の決め方は[期待出力の決め方](suite-reference.ja.md#where-the-expected-outputs-come-from)にあります。

![テストか生成器を変えたら、固定版で実行し、要求との対応付けをレビューする。資料を変えたら日英の両方を更新する。その後、報告を再生成し、検査を実行してからpushする。](diagrams/change-flow.ja.svg)

<a id="start-from-what-you-changed"></a>

## 変えたものから探す

| 変えたもの | 最初にすること | 続けてすること |
| --- | --- | --- |
| 新しい手書きのテスト | [手順に沿って追加する](#add-a-handwritten-test) | [更新](#regenerate-the-reports)をすべて実行 |
| 既存の手書きのテスト（コメントだけでも） | 要求が使っているテストなら、[対応付けをもう一度レビューする](#change-a-mapped-test) | 更新をすべて実行 |
| 生成したテスト | `tests/gen/`のファイルは直さず、生成器を直す。`python3 generators/generate.py`を実行する。新しいケースや変わったケースは固定版で実行し、一致したリリースを[`record_oracles.py`](../generators/record_oracles.py)で記録して、もう一度生成する。その後、変わったテストの[対応付けをレビューする](#change-a-mapped-test) | 更新をすべて実行 |
| ランナー（`tools/run_*.py`）、`tools/suite_results.py`、`tools/normalize_output.py` | 再実行に見合う変更かを先に判断する。そのシミュレータの保存結果がすべて無効になる。共通の2ファイルでは全シミュレータの分が無効になる | 影響するテストを再実行して結果を保存し、更新をすべて実行 |
| 手書きの資料 | 日英の両方を直し、見出しの構成と順番をそろえる | `documentation_languages.py`を`--update`、`--record`、`--check`の順に実行 |
| 新しい資料 | 両言語のページを書き、[`docs/languages.json`](languages.json)に登録する（[書式](../tools/doc_locales/README.ja.md#手書き文書の更新)） | 同じ三つのコマンドを実行 |
| `docs/diagrams/`の図 | [`draw_diagrams.py`](../tools/draw_diagrams.py)で描く図は、スクリプトを直して`--update`で実行する（`--png DIR`を付けるとプレビューも出る）。それ以外は`<名前>.en.svg`と`<名前>.ja.svg`を一緒に直す。どちらも両言語の図を目で確かめる | ページも変えた場合だけ、資料と同じ手順。図が古いままなら単体テストが気付く。`test-anatomy`は実際のテストを載せているので、そのテストを変えたときも`--update`が要る |
| 生成された報告・カタログ・READMEの表 | 手では直さず、元のデータを直してツールを実行する | その資料を書き出すツールを実行 |

<a id="add-a-handwritten-test"></a>

## 手書きのテストを追加する

1. **既存のテストを探します。** [カタログ](tests/README.ja.md)と、条項ごとの候補を見ます：`python3 tools/behavior_coverage.py --candidates 10.4.1`。
2. **ひな型を作り**、条項に基づいて設計・コメント・期待出力を書きます。

   ```sh
   python3 tools/new_test.py ch10 test_my_rule --lrm "10.4.1"
   python3 tools/lint_metadata.py tests/ch10/test_my_rule.sv   # テストを書いた後
   ```

3. **固定版で実行します。** Verilatorではシードを2種類使います。パスを指定すれば、`:oracle:`の内容にかかわらずそのテストを実行します。

   ```sh
   T=tests/ch10/test_my_rule.sv
   python3 tools/run_icarus.py --iverilog-bin "$IVERILOG13_BIN" --json /tmp/icarus.json $T
   python3 tools/run_verilator.py --verilator "$VERILATOR" --seed 1 --json /tmp/seed1.json $T
   python3 tools/run_verilator.py --verilator "$VERILATOR" --seed 73 --json /tmp/seed73.json $T
   grep -E '"(status|reason)"' /tmp/icarus.json /tmp/seed1.json /tmp/seed73.json
   ```

   状態はJSONで確かめます。`:oracle:`にそのリリースがない間は、一致しても要約の行は`0/0 tests match`になります。

4. **結果を`:oracle:`に記録します。** 期待結果どおりになったリリースだけを加えます。値は`iverilog@13.0`と、固定版を5.052から[移す間](simulator-differences.ja.md#verilator-5054-interim)は`verilator@5.054`です。Verilatorは両方のシードで一致した場合だけ加え、`:fourstate: yes`のテストには加えません。条項と違う結果になったリリースがあれば、期待結果は変えずに、コメントに事情を書き、[差異一覧](simulator-differences.ja.md)に加えます。
5. **説明を翻訳します。** 日本語のカタログには`:description:`の訳が必要です。`tools/doc_locales/ja.json`の`translations`に加えます。キーは、末尾の「(IEEE 1800-2023 Section …)」を除いた説明文です。訳がないと`suite_catalog.py`が`missing ja documentation translation`で止まります。
6. **確かめた要求に対応付けます。** [`coverage/behaviors.json`](../coverage/behaviors.json)に、観測・証拠の文字列・レビューした人・日付・次のダイジェストを書きます。対応付けのないテストも有効ですが、どの要求の件数にも入りません。

   ```sh
   python3 tools/behavior_coverage.py --test-digest tests/ch10/test_my_rule.sv
   ```

7. **実行結果を保存します。** 対応付けたテストを`--json`付きで実行し、シミュレータとシードごとに1ファイルにします。決まりは[実行結果を保存する](#save-the-results)にあります。
8. **更新と検査をします。** [報告を再生成](#regenerate-the-reports)してから、[検査を実行](#run-the-checks)します。

<a id="change-a-mapped-test"></a>

## 対応付けたテストを変える

`coverage/behaviors.json`の対応付けは、レビューしたファイルのダイジェストを持ちます。ダイジェストは、テストと、テストが指定するファイル（期待出力・Cコード・ソース・インクルードファイル）の全バイトから計算します。コメントを直しただけでも変わります。対応付けをレビューし直すまで、`behavior_coverage.py`と`requirement_matching.py`は、`--update`を付けても`stale reviewed mapping`で止まります。

1. 変更が正しい理由を書き、条項を示します。シミュレータに合わせるために期待結果を変えることはしません。
2. テストを読み直し、記録済みの観測と証拠の文字列が今も成り立つかを確かめます。
3. `inputs_sha256`を新しいダイジェストに置き換え、レビューした人と日付を更新します。そのテストを使うすべての要求で行います。
4. テストを再実行して結果を保存します。以前のダイジェストの結果は、もう数えません。

<a id="save-the-results"></a>

## 実行結果を保存する

`main`の実行確認率は、`coverage/results/`のJSONから計算します。

| 決まり | 理由 |
| --- | --- |
| `:oracle:`も含めて編集をすべて終えてから実行する | テストのダイジェストが同じ間だけ、結果を数えるため |
| ファイル名は`<題目>-<日付>-<シミュレータ>.json`とし、必要なら版・コミット・シードも入れる | 報告が、使った実行の名前を示すため |
| 不一致や未対応も含め、実行ごとに新しいファイルに保存する | 以前の実行と比べられるようにするため |
| 保存した結果のダイジェストや区分を書き換えない | 実際に実行したものを示す記録だから |
| AND集合のテストは、すべて同じ実行に含める | 別々の実行の成功は[合成しない](faq.md#q19-can-partial-successes-from-different-simulators-satisfy-an-and-group)ため |

<a id="regenerate-the-reports"></a>

## 報告を再生成する

テスト・生成器・対応付け・保存結果を変えたら、次の順ですべて実行します。

```sh
python3 tools/suite_stats.py --update
python3 tools/suite_catalog.py --update
python3 tools/coverage_depth.py --update
python3 tools/behavior_coverage.py --update
python3 tools/requirement_matching.py --update
python3 tools/interpretation_splits.py --update
python3 tools/sv2023_features.py --update
python3 tools/interaction_coverage.py --update
python3 tools/chapter_cross_matrix.py --update
python3 tools/chapter_cross_triage.py --update
python3 tools/combination_gaps.py --update
python3 tools/generator_catalog.py --update
python3 tools/documentation_languages.py --update
python3 tools/documentation_languages.py --record
```

資料のダイジェストを記録する前に、日英のREADME本文の数値を[要求カバレッジ](../coverage/behavior-summary.json)と[章間表](chapter-cross-matrix.md)に照らして確認します。`suite_stats.py` が更新するのはマーカーに囲まれた表の部分です。日付ごとの測定記録は[履歴](history.ja.md)に残します。

順番を変えないでください。少なくとも2か所は順番に依存します。`interaction_coverage.py`は、その集計を読む二つの章間ツールより先に実行します。`--record`は最後です。`suite_stats.py`がREADMEの表を書き換え、READMEもダイジェストを記録する資料だからです。

| ツール | 書き出すもの |
| --- | --- |
| `suite_stats.py` | 両言語のREADMEの表 |
| `suite_catalog.py` | [カタログ](tests/README.ja.md)と[引用条項](tests/clauses.ja.md) |
| `coverage_depth.py` | [深さの報告](coverage-depth.ja.md) |
| `behavior_coverage.py` | [要求の集計](behavior-coverage-summary.md)、詳細な報告、それらのJSON |
| `requirement_matching.py` | [照合の一覧](test-requirement-matching.md)と`coverage/test-matching/` |
| `interpretation_splits.py` | [解釈が分かれるテスト](interpretation-splits.md) |
| `sv2023_features.py` | [2023年版で加わった機能](sv2023-features.md) |
| `interaction_coverage.py` | 機能交差の報告とそのJSON |
| `chapter_cross_matrix.py`、`chapter_cross_triage.py` | [章間マトリクス](chapter-cross-matrix.md)、[仕分け](chapter-cross-triage.md)、それらのCSV |
| `combination_gaps.py` | [Issue #21の報告](p1-combination-regressions-20261030.md) |
| `generator_catalog.py` | [生成器の一覧](generators.ja.md) |
| `documentation_languages.py` | `--update`は[資料一覧](README.ja.md)、`--record`は`docs/languages.json`のダイジェスト |

<a id="run-the-checks"></a>

## 検査を実行する

[Checkワークフロー](../.github/workflows/check.yml)の`readme`ジョブが、次の検査を実行します。表は、各検査が何を見つけ、どう直すかを示します。

| 検査 | 失敗する条件 | 直し方 |
| --- | --- | --- |
| `suite_stats.py --check` | READMEの表が古い | `--update`、続けて`documentation_languages.py --record` |
| `generators/generate.py --check` | `tests/gen/`が生成器の出力と違う | `python3 generators/generate.py` |
| `suite_catalog.py --check` | カタログが古い、または説明の訳がない | 訳を加えて`--update` |
| `coverage_depth.py --check --minimum-tests 2` | 報告が古い、または直接のテストが2本に満たない節がある | `--update`、またはテストの追加 |
| `behavior_coverage.py --check --require-source-reviewed` | 対応付けが古い、対応付けが失われた、または報告が古い | [レビュー](#change-a-mapped-test)してから`--update` |
| `requirement_matching.py --check` | 対応付けか一覧が古い | 同上 |
| `interaction_coverage.py --check` | モデル・選んだテスト・報告のどれかが古い | `--update`。テストが変わったら再実行 |
| `chapter_cross_matrix.py --check`、`chapter_cross_triage.py --check` | CSVか機能交差の集計が古い | 先に`interaction_coverage.py --update`、次に各ツールの`--update` |
| `combination_gaps.py --check` | 結び付けたテストか報告が古い | 結び付けをレビューしてから`--update` |
| `interpretation_splits.py --check`、`sv2023_features.py --check` | 台帳か報告が古い | `--update` |
| `generator_catalog.py --check` | 生成器の一覧が古い | `--update` |
| `documentation_languages.py --check` | 片方の言語だけが変わった、見出しの構成が違う、または未登録のページがある | 両方のページを直し、`--update`と`--record` |
| `review_sample.py check` | 人によるレビューの台帳が正しくない | 台帳の項目 |
| `file_sizes.py --check` | 管理対象のファイルが40 MiBを超える | ファイルの分割 |
| `lint_metadata.py` | テストがメタデータか形式の決まりに反する | テスト |
| `run_random_cross.py --generate-only` | 同じシードや再生で違うファイルができる | ランダム比較の生成器 |
| `python3 -m unittest discover -s tools -p 'test_*.py'` | ツールが単体テストの求める動作をしない | ツールかその単体テスト |

表に別のディレクトリを書いていないスクリプトは`tools/`にあります。検査はリポジトリを読むだけで、互いに独立しているので、同時に実行できます。最も長いのは`interaction_coverage.py`で、数分かかります。単体テストはテストと報告も読みます。実行中はファイルを編集しないでください。

`icarus`・`verilator`・`verilator-5054`の各ジョブは、固定版でもテストを実行します。`:oracle:`にそのリリースがあるテストは、すべて一致する必要があります。

<a id="which-checks-a-change-makes-fail"></a>

### 種類別に失敗する検査

2026年12月23日に試した結果です。新しい複製に変更を一つだけ入れ、上の表の最後の2行を除く全検査を実行しました。更新する前に、どの検査が変更に気付くかを示します。

| 複製に入れた変更 | 失敗した検査 |
| --- | --- |
| 新しい手書きのテスト（訳も対応付けもなし） | `suite_stats.py`、`suite_catalog.py`、`coverage_depth.py`、`behavior_coverage.py`、`requirement_matching.py` |
| 対応付け済みのテストの`.expected`に1行追加 | `behavior_coverage.py`、`requirement_matching.py` |
| 対応付け済みのテストにコメントを追加 | `behavior_coverage.py`、`requirement_matching.py` |
| `tests/gen/`の`.expected`に1行追加 | `generate.py`、`requirement_matching.py` |
| 機能交差のモデルを使う生成器にコメントを追加 | `interaction_coverage.py`、`chapter_cross_matrix.py`、`chapter_cross_triage.py` |
| そのモデルを使わない生成器にコメントを追加 | なし |
| `tools/run_icarus.py`にコメントを追加 | `behavior_coverage.py`、`combination_gaps.py`、`interaction_coverage.py`、`sv2023_features.py` |
| 案内の片方の言語に1文追加 | `documentation_languages.py` |
| 登録していない新しいページの組 | `documentation_languages.py` |

<a id="before-you-push"></a>

## pushの前に確認する

- [ ] 期待結果を条項で説明できる。合格させるためにシミュレータの出力を写していない。
- [ ] 商用シミュレータの出力や診断を、ファイル・コミットメッセージ・Issueに書いていない（[方針](faq.md#q45-may-i-post-commercial-simulator-output-or-diagnostics-in-an-issue)）。
- [ ] 規格の本文・図・サンプルコードを写していない。
- [ ] 変えた資料の内容が、日英で同じである。
- [ ] 更新を順番どおりに実行し、すべての検査に合格した。
- [ ] 日付付きの作業と測定は、READMEではなく[履歴](history.ja.md)に書いた。
