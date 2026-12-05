# Codex への引き継ぎ

[English](CODEX-HANDOFF.md) / [日本語](CODEX-HANDOFF.ja.md)

## 作業の再開

このリポジトリのルートを Codex で開き、`CODEX-HANDOFF.ja.md` の「次に行うこと」から再開します。

- 12月5日時点の基点は、並行アサーションとアサーション制御のクロスモデルを加えたコミットです。再開時は `git status --short --branch` と `git log -1 --oneline` で現在のコミットを確認します。未追跡の `coverage.dat` はコミット対象から外します。
- 継続方針は、仕様の境界や組み合わせを狙った回帰テストを、通常系の対照と一緒に追加することです。再現したシミュレータの不具合はシミュレータ側へ、テスト・期待値・ランナーの問題は kirimasim-tests へ報告します。[前回の引き継ぎ](CLAUDE-HANDOFF.ja.md)

## 現在の状態

- スイート全体は 23,099 本で、そのうち 15,258 本が生成したテストです。IEEE 1800-2023 の 12,332 要求のすべて（100.00%）にテストが対応しています。保存済みの実行で確認できた要求は 11,310 件（91.71%）、うち公開ツールで再現できるのは 6,460 件（52.38%）です。[README](README.ja.md)・[要求カバレッジ](docs/behavior-coverage-summary.md)
- 開いているスイートの Issue:
  - #130 は kirimasim の Surfer 連携（P13 M2・M4）を待っています。
  - #131 は、Surfer の WCP の greeting にある名前のうち3つを Surfer 自身のパーサが受け付けないことを、上流に報告するかどうかです。
  - #132〜#134 は12月5日に所有者が推奨案で決め、閉じました。下の「行ったこと」を参照してください。
- kirimasim `c738e43d910d`（main、0.4.1、Z3 有効）で、`473402c9d` の固定シミュレーションテスト 22,793 本を実行しました。18,631 本が一致、3,948 本が未対応、213 本が不一致、1 本が既知の差です。一致から不一致に変わったテストはありません。[クロスの記録](docs/cross-verification-followup.md#assertion-models-20261205)
- クロス選択は 114 モデル・4,552 件になりました。`c738e43d910d` では 4,306 件が一致、238 件が未対応、8 件が不一致です。
  - 不一致 8 件は、config のリセットの4件（kirimasim #188）と、パラメータ付き program の暗黙のインスタンスの4件（kirimasim #132）です。
  - 分布式の 15 件（#180、#187）、連想配列の照会の 18 件（#151）、virtual interface を通した呼び出しの 8 件（#149）は一致するようになりました。#149 は GitHub ではまだ開いています。
- `c738e43d910d` で、固定テストのうち 29 本が未対応から不一致に変わりました。
  - kirimasim の不具合 9 本は kirimasim #190〜#194 として起票しました。同じ時点で終わるシーケンスの一致がまとめられる、`.triggered` から局所変数が流れ出ない、無視・不正な遷移で遷移ビンが刈り込まれない、`default sequence` の `illegal_bins` が何も報告しない、動作の制御が実行中の試行に効く、の5件です。
  - slang（したがって kirimasim）が受け付ける不正なテスト 14 本は、「(slang)」を付けて kirimasim #195 に記録しました。
  - テスト側を疑う 5 本（#132、#133）と、解釈が分かれる 1 本（#134）です。
- ほかに見ておく kirimasim の Issue: #186（`always_comb` と `always_latch` が virtual interface の要素を受け付ける）、#147（FST のエスケープした名前）、#196（評価で生じた x や z のビンの値、#134 から）は開いています。
- 監査対象のシミュレータ（Nightly の非公開ビルド `932d5087f19e`）は、22,793 本のうち 22,763 本が一致、27 本が未対応、3 本が不一致でした。不一致は VCD の範囲のテスト（非公開 Issue #4131）と、記録済みの program の VPI 構造の解釈の差の2本です。ローカルでは、変わったか新しいクロスの 63 件のうち 62 件が一致します。並行アサーションの中の `$countbits` を未対応として `test_gen_cross_assertquery_countzero_two_concurrent_clocked_settled` で `fail` を出します。非公開 Issue #4134 として起票しました。
- 単体テスト 1,929 件はローカルで成功しました。うち 89 件は、その実行で外部のシミュレータを設定していなかったためスキップされました。前回の Check では、Icarus Verilog 13.0 で比較対象の 10,574 本がすべて一致しました。アサーションのモデルの選択が変わったので、`iverilog@13.0` を持つテストは 10,569 本になりました。
- 12月5日の `473402c9d` の Nightly は、手動の [47454250154](https://github.com/kurochan001/kirimasim-tests/actions/runs/47454250154) と定期の [47464320001](https://github.com/kurochan001/kirimasim-tests/actions/runs/47464320001) のどちらも全ジョブ成功しました。手動の実行で、Verilator の master（`v5.054-531-gd246a9d5`）が不正な `ch6/test_illegal_parameter_from_specparam` を新たに受け付けました。[差異](docs/simulator-differences.ja.md#verilator-development-specparam-20261205)に記録し、報告はしていません。

## 2026-12-05 に行ったこと

- **12月5日の Nightly（前回の手順 1）:** 12月4日に更新したプロファイルで、負のタイミング検査の 19 本はすべて監査対象のシミュレータで一致し、SDF の設定ファイルのテストも一致しました。ライブラリマップの 18 本と別コンパイルの 2 本は、汎用ランナーでは設計どおり未対応のままなので、Nightly では非公開 Issue #4126・#4128 の修正を判定できません。
- **#129（`2d59b9de8`）:** テストがなくなった4要求を対応付け直しました。
- **#110（`473402c9d`）:** 波形のテストを再確認して閉じ、WCP の部分を #130 に、Surfer の命令名の問題を #131 に移しました。
- **kirimasim `c738e43d910d`（前回の手順 3）:** 新しく clone して `../kirimasim-tests-work/kirimasim-main-c738e43d-20261205` にビルドし、kirimasim の固定版の slang `1340a98f4` を `../kirimasim-tests-work/slang-1340a98f-20261205` にビルドしました。全件とクロス選択を流し、新しい不一致 29 本を仕分けて、kirimasim #190〜#195 と kirimasim-tests #132〜#134 を起票しました。
- **2つのクロスモデル:** 実装待ちの一覧のアサーション制御と並行アサーションのプローブが kirimasim で動いたので、`assertion_vector_query@2` に並行アサーションを加え（合法 510 行から 32 件）、新しい `assertion_control@1` で Off・Kill・FailOff・PassOff・Lock を、形・選び方・4種類のアサーションと交差しました（合法 1,984 行から 31 件）。独立の確認は両モデルの全行で一致します。全合法行を1回ずつ実行し、kirimasimは並行アサーションの`$countones`・`$countbits`の24行を除いて一致しました。 Verilator 5.054 は、Kill で待ち行列の遅延アサーションの報告を消さず、levels=1 の制御を子インスタンスにも掛けます。どちらも[差異](docs/simulator-differences.ja.md#assertion-control-differences)に記録しました。[設計](docs/interaction-verification.md#assertion-control)
- **#132〜#134（所有者が推奨案を選択）:**
  - #133: `test_concurrent_assertion_names_and_control` のエラーの正規表現は、同じ行に `error` と `file:59:` があれば順序を問いません。`test_default_sequence_catches_first_unmatched_transition` はエラーが出ることだけを確かめます（§20.10、§19.5.6）。
  - #134: `test_coverpoint_distinguishes_literal_unknowns_from_evaluated_unknowns` の期待値は変えていません。ビンの定義に x や z を書いた値は §19.5.4（`===`）、評価して初めて x や z になる値は §19.5.7 b) 3)（警告して除く）に従います。式の値の x は `4'd1 / 4'd0` から作るようにしたので、式の文字に x はありません。Issue が引いた §19.5.1 は誤りで、規則は §19.5.4 にあります。
  - #132: ch16 の終了時の4本は、実行の終わりにまだ評価中の試行がアクション文を実行しないことを求めます（§16.12.21、§16.14.1〜§16.14.3、附属書 F.5.3.2）。4本目は `test_cover_property_negated_explicit_strong_runs_no_pass_at_end_of_trace` に改名しました。有限の実行では §16.12.2 の既定の強さを観測できないので、その要求は証拠の3本を失い（要求カバレッジ 99.99%）、4本は §16.14.1〜§16.14.3 のアクションの規則の証拠になりました。
  - kirimasim `c738e43d910d` は7本のうち5本が一致します（#193 のエラーと §19.5.7 b) 3) の警告がまだ出ません）。監査対象のシミュレータは、実行の終わりにアクション文を実行するので #132 の4本で不一致です。実行結果は、チェックグループを共有する3本と合わせて `coverage/results/issues-132-134-20261205-*.json` に保存しました。
- **非公開 Issue #4134・#4135 と ch9 の回帰テスト:** #4134 は上の `$countbits` の件です。kirimasim #194 の再現を確かめる中で、監査対象のシミュレータが、イベント制御や `wait` が成立した時刻にブロックの次の文を実行し、制御される文自身のタイミング制御を待たないこと、そのような形の1つで異常終了することが分かりました（#4135）。新しいテスト `tests/ch9/test_statement_after_event_or_wait_control_finishes_before_the_next.sv` がこれらの形を確かめ、遅延制御を対照に置きます。Icarus 13.0、Verilator 5.054、kirimasim `c738e43d910d` は一致します。

- **#132・#134 の後続（所有者の依頼）:**
  - kirimasim #196: 評価して初めて x や z になるビンの値（`4'b1000 | UNKNOWN_BIT`）を `1x00` のまま残して `===` で比べ、§19.5.7 b) 3) の警告も出さない件です。
  - 非公開 Issue #4136: 監査対象のシミュレータが、`$finish` の後に、評価中の strong のアサーションと仮定の fail 文と、否定した cover の pass 文を実行する件です。実行中に有限の遅延が尽きる件だった閉じた #723 との違いを書いています。
  - `tools/sva_reference/formal_cases.py` の formal ケース `f531_implicit_assert`・`f531_implicit_assume`・`f531_implicit_cover` の3つは、`strong` も `weak` も付けない `a ##[1:$] b` を3ティックの全64語で評価します。`a` があって `b` がない語は、assert と assume では保持（`3f`）、cover の試行では保留（`4f`）です。SymbiYosys 0.68 で3つとも BMC と cover が通り、cover の参照を `3f` に変えると BMC が失敗します。`tests/ch16/test_formal_f531_implicit_*.sv` を1つの確認グループとして §16.12.2 に対応付け直したので、要求カバレッジ（テスト設計）は 100.00%（12,332/12,332）、実行確認率は 91.71%（11,310/12,332）に戻りました。結果は `coverage/results/implicit-strength-20261205-sby.json` に保存しています。

それより前の作業は[履歴](docs/history.ja.md)と、このファイルの Git の履歴にあります。

## 次に行うこと

1. **次の Nightly を確かめる。** 2つのアサーションのモデル（変わったか新しいクロスの 63 本）を含む最初の Nightly です。kirimasim の Nightly のビルドは、`c738e43d910d` と同じく、未実装と報告する並行アサーションの `$countones`・`$countbits` の2件を除いて一致するはずです。監査対象のシミュレータは、上の `$countbits` の1件（#4134）、新しい ch9 のテスト（#4135）、#132 の4本（#4136）で不一致になる見込みです。kirimasim は #132〜#134 のテストのうち5本が新たに一致するはずです。
2. **kirimasim の次の `main` で確かめる。**
   - 12月5日と同じく別の場所にビルドし、全件とクロス選択を流します。
   - kirimasim #190〜#196 は各 Issue のテストで、#149、#186、#188、#132、#147 は修正されたら対応するテストで確かめます。
   - [実装待ちの一覧](docs/cross-verification-followup.md#models-waiting-for-kirimasim)に残る5件のプローブを再実行します。
3. **回帰テストの追加を続ける。** 確認が足りない境界と、それに合う正常対照を選びます。12月2日は次の2つの軸で境界を探しました。
   - **宣言の場所:** パッケージ、$unit、クラス（static とインスタンス）、インターフェース、program
   - **値の種類:** キュー、動的配列、連想配列、構造体、文字列、real

## 未決の判断

- **#130:** kirimasim の P13 M2/M4 を待っています。12月5日の波形テスト13本は、kirimasim `402f217b` で12本（#147）、監査対象のシミュレータで13本、Icarus 13.0 で8本が一致しました。[波形の再検証](docs/wave-tests-20261201.ja.md#results-2026-12-05)
- **slang の Issue の下書き:** 非正規化数のリテラルに誤った警告が出て、Debug ビルドでは内部エラーになります。利用者の slang の Issue（#2159）と、順番待ちのストリーミングの Issue が片づくまで保留です。

## 作業の手順と注意

- **テストを足す手順:**
  1. テストとメタデータ、`.expected` を書き、`tools/lint_metadata.py` を通します。`:lrm:` の最初の節はテストを置く章のものにし、対応付ける節はすべて `:lrm:` に挙げます。
  2. 各ランナーを `--json` 付きで流し、結果を `coverage/results/<題材>-<日付>-<シミュレータ>.json` に保存します。kirimasim、Icarus 13.0、Verilator 5.054（seed 1 と 73、`--all` 付き）、Ghost（非公開の実行プロファイル）の 4 つです。`--all` を付けないと、Verilator のランナーは `verilator@5.052` を挙げたテストしか数えません。
  3. `coverage/behaviors.json` で要件に対応付けます。根拠にはテストの `.sv` の行を必ず入れます。`check_groups` を持つ要件は、グループに入れない限り対応付けられません。
  4. 訳を足します。テストの説明は `tools/doc_locales/ja.json`、観察の文は `tools/doc_locales/en.json` です。
  5. README に並ぶ `--update` を全部流し、`tools/documentation_languages.py --record` と `--check` を通します。単体テスト（約 10 分）を通してから、コミットして push します。
- **単体テストの最中は触らない:** 単体テストが `coverage/` と `tests/` を読んでいる最中に、そこを編集したり `git stash` したりしないでください。
- **push は Check を 1 回通してから重ねる:** push すると、前の Check の長いジョブ（icarus、readme）が取り消されます。完全な Check を 1 回通してから次の push を重ねてください。
- **ランナーを変えたら証跡を流し直す:** ランナーのハッシュが変わると、保存済みの実行記録は古い扱いになり、`readme` ジョブが失敗します。12月3日夜には、kirimasim と Ghost のクロス検査 4,519 本と専用チェッカーの記録を流し直しました。
- **パッケージから $unit を参照しない:** パッケージから $unit の項目は参照できません（§26.3）。構造体の型はパッケージの中で宣言します。
- **波形テスト:** `tools/run_wave.py` には pywellen が要ります。記録は `coverage/wave/` に置き、要件には対応付けません。
- **クロスモデルを変えるとき:** 次の順で進めます。
  1. 生成器を直して `generators/generate.py` を流します。
  2. Icarus と Verilator の結果から `generators/record_oracles.py` で oracle を記録します。
  3. `tools/interaction_coverage.py --update` を流します。
  4. 検算器を `tools/qualify_<モデル>.py --kirimasim BIN --output ...` で流します。
  5. 全合法行を 1 回流します。
  6. kirimasim で選択の全件を 1 回流します（`-j 8` で 1 分弱）。
- **非公開の情報:** Ghost の名前、実行プロファイル、生のログは公開物に書きません。非公開 Issue は番号だけで示します。
- **規格違反テストの規則:** 規格違反のテストの `file:line:` の条件と、kirimasim ランナーの終了コードは緩めません。
- **kirimasim のビルド:** 手元の kirimasim の release ビルドは、作業ブランチのものであることがあります。Issue や全件実行には、main を別の場所にビルドして使います。

## ローカルの資料

次はリポジトリの外か、Git の管理外にあります。

- `out/kirimasim-c738e43d-20261205/`: kirimasim `c738e43d910d` での12月5日の実行記録です。
  - `full.json`、`interactions.json`: 全件実行と、新しいモデルを加える前の 4,519 件のクロス実行
  - `TRIAGE.md`: 未対応から不一致に変わった 29 本の仕分け
  - `models/`: 2つのアサーションのモデルの実行と、選択が変わった後に再実行した `pipeline.sh`
- `../kirimasim-tests-work/kirimasim-main-c738e43d-20261205/build/release/src/driver/kirimasim` は12月5日の実行のバイナリ、`../kirimasim-tests-work/slang-1340a98f-20261205/bin/slang` は kirimasim の固定版の slang のドライバです。
- `out/issue-continuation-20261204/`: 12月4日の実行記録です。
  - `kirimasim-d9d-full.json`: kirimasim `d9d771544d55` の全件実行
  - `ghost-latest-full.json`: 監査対象のシミュレータの全件実行（非公開）
  - `icarus-final-suite.log`: Icarus 13.0 の全件実行
  - `candidate-negative-profile.json`: 負のタイミング検査の引数を加えたプロファイル（非公開）。12月4日に `GHOST_PROFILE` シークレットへ登録した内容です。シークレットの変更には所有者の承認が要ります。
  - `surfer-headless/`: Surfer 0.7.0 での WCP の確認
- `out/ghost-differ59-20261204/`: 59 Differ の再実行、対照、最小例（非公開）
- `../kirimasim-tests-work/kirimasim-main-d9d77154-20261204/build/release/src/driver/kirimasim`: 12月4日の全件実行に使ったバイナリです。新しい版で再確認するときは `kirimasim --version` を記録し、別の出力先に保存します。
- `../kirimasim-tests-work/` の `dumpvars-vif-125-126-20261204`、`finish-diagnostic-123-20261204`、`portable-oracles-97-104-20261204` の3つのワークツリーは、内容が `main` に入っています（最後のものは `3954447b3` にまとめて反映）。削除してかまいません。
- `out/codex-suite-continuation-20261202/unit-shards.json`: 外部ツールを有効にした単体テストを8分割で流すときのモジュール一覧です。pywellen が入った Python を使い、`GHOST_SIMULATOR`、`GHOST_INCLUDE`、`SVDPI_INCLUDE`、`VPI_INCLUDE`、`SLANG_EXECUTABLE`、`IVERILOG_BIN`、`KIRIMASIM_EXECUTABLE`、`LIBFST_SRC` を手元に合わせて設定します。
- `../kirimasim-tests-work/tools-20261202/`: 補助スクリプト
  - `missing_translations.py`: 足りない訳を一覧にする
  - `add_translation.py`: 訳を辞書に足す
  - `all_rows.py`: クロスモデルの全合法行を流す（`-j` で各ランナーの並列数を指定、既定は 8）
- `../kirimasim-tests-work/slang-issue-subnormal-20261201/`: slang の Issue の下書きとパッチ

Ghost で一部のテストを流し直すコマンドの例です。パスは手元のものに置き換えてください。

```sh
python3 tools/run_ghost.py --simulator /path/to/simulator \
  --include /path/to/simulator/include --profile /path/to/profile.json -j 4 \
  --json out/ghost-recheck.json \
  tests/ch25/test_interface_variable_methods_through_instance_names_and_ports.sv \
  tests/ch8/test_class_property_queue_initializers_keep_element_types.sv
```
