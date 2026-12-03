# Codex への引き継ぎ

[English](CODEX-HANDOFF.md) / [日本語](CODEX-HANDOFF.ja.md)

## 作業の再開

このリポジトリのルートを Codex で開き、`CODEX-HANDOFF.ja.md` の「次に行うこと」から再開します。

- 12月3日夜に確認したコード・テストの基点は `0612af826` です。Check の全4ジョブが成功しました。再開時は `git status --short --branch` と `git log -1 --oneline` で現在のコミットを確認します。未追跡の `coverage.dat` はコミット対象から外します。[Check](https://github.com/kurochan001/kirimasim-tests/actions/runs/47109774398)
- 継続方針は、仕様の境界や組み合わせを狙った回帰テストを、通常系の対照と一緒に追加することです。再現したシミュレータの不具合はシミュレータ側へ、テスト・期待値・ランナーの問題は kirimasim-tests へ報告します。 [前回の引き継ぎ](CLAUDE-HANDOFF.ja.md)

## 現在の状態

- スイート全体は 23,066 本です。IEEE 1800-2023 の 12,332 要求すべてにテストが対応し、保存済みの実行で確認できた要求は 11,285 件（91.51%）です。[README](README.ja.md)・[要求カバレッジ](docs/behavior-coverage-summary.md)
- 12月3日のテスト修正前に kirimasim の `main`（`27b94932bf48`）で固定シミュレーションテスト 22,797 本を再実行しました。18,026 一致、4,507 未対応、264 Fail で、12月2日のローカル実行（`d40251c0b3d3`）および Nightly（`5ff8a0ed5f29`）と判定が一致しました。選択クロステスト 4,519 本はこの内数で、4,047 一致、411 未対応、61 Fail です。[ローカルの資料](#ローカルの資料)
- 新規の kirimasim Bug Issue は2件とも Open です。型付き mailbox をタスクから呼ぶと内部エラーになる問題は、関連するクロステスト 27 本で失敗しました。整数型キーの連想配列で `$right`、`$low`、`$high` が誤った境界値を返す問題は、クロステスト 18 本と単独テスト 1 本で再現しました。両 Issue に最小再現コードがあります。[mailbox #150](https://github.com/kurochan001/kirimasim/issues/150)・[連想配列 #151](https://github.com/kurochan001/kirimasim/issues/151)
- 仮想インターフェース経由の書き込みの不具合は、同じビルドでクロステスト 8 本と単独テスト 1 本に再現しました。暗黙にインスタンス化される program のクロステスト 4 本と、config のクロステスト 4 本では slang 側の問題を確認済みです。FST のエスケープ名の Issue も Open です。[仮想インターフェース #149](https://github.com/kurochan001/kirimasim/issues/149)・[program #132](https://github.com/kurochan001/kirimasim/issues/132)・[config の切り分け](docs/cross-verification-followup.md#triage-of-the-eleven-failures)・[FST #147](https://github.com/kurochan001/kirimasim/issues/147)
- 監査対象のシミュレータは、12月2日朝の全件実行で失敗 104 件を仕分けました。非公開 Issue #4093〜#4098 の修正後に関連テスト 10 本が一致しました。後続の非公開 Issue #4099〜#4109 はクローズ済みです。12月3日の最新ローカルビルドで対応する12本を再検証し、すべて一致しました。#4105 は専用チェッカー、#4106 はこちらの警告判定を修正したテストで確認しました。[再実行するテスト](#次に行うこと)
- 12月3日 JST の Nightly は suite の `240091193` で全ジョブ成功しました。監査対象のシミュレータで #106 の `$finish(2)` テストが一致し、Verilator ジョブは約185分で完了しました。Nightly で Fail だった VPI とカバーポイントのテストを修正し、ローカルで一致を確認しました。[Nightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/46917455636)・[変更履歴](docs/history.ja.md#2026-12-03)
- 264本の Fail を切り分け、kirimasim に本体と固定版 slang の不具合26件を起票しました。テスト・実行条件の49本は、既存の9件と新規の #113〜#120 に対応付けました。個別の根拠はローカルの `out/kirimasim-triage-20261203/` にあります。[kirimasim #152](https://github.com/kurochan001/kirimasim/issues/152)〜[#177](https://github.com/kurochan001/kirimasim/issues/177)
- テスト側の #113〜#120 を修正しました。kirimasim `27b94932bf48` の全件再実行は18,045一致、4,509未対応、243 Fail でした。対象21本のうち19本が一致、2本が未対応に変わり、監査対象のシミュレータでは21本とも一致しました。実行結果は `out/test-issue-fixes-20261203/` にあります。[#113](https://github.com/kurochan001/kirimasim-tests/issues/113)〜[#120](https://github.com/kurochan001/kirimasim-tests/issues/120)
- Ghost ランナー修正後の全件実行と、先行コミットで変更した入力17本の再実行を合わせると、22,727一致、20未対応、50 Fail です。`$stacktrace` の2本が一致し、ライブラリ系20本では不足している実行条件を記録しました。[全件実行から保存した証跡](coverage/results/ghost-runner-revalidation-20261203.json)・[変更入力17本の再実行](coverage/results/ghost-runner-rebased-inputs-20261203.json)
- kirimasim ランナーも同じ `$stacktrace` の観測項目とフレームの順序を照合します。`27b94932bf48` で22,797本を再実行し、判定が変わったのは対象の2本でした。18,047一致、4,509未対応、241 Fail です。[#96](https://github.com/kurochan001/kirimasim-tests/issues/96)・[実行証跡](coverage/results/kirimasim-stacktrace-revalidation-20261203.json)
- Ghost の汎用ランナーで、専用の準備が必要な4本と Icarus 固有の `$simtime` の1本を未対応にしました。Icarus の対話再開とキーワードの検証、Slang のインクルードの対照4条件、Icarus の拡張機能テストが一致しました。[#93](https://github.com/kurochan001/kirimasim-tests/issues/93)・[#94](https://github.com/kurochan001/kirimasim-tests/issues/94)・[#100](https://github.com/kurochan001/kirimasim-tests/issues/100)・[Ghost の実行証跡](coverage/results/ghost-specialized-setup-20261203.json)
- Z3 を含まない kirimasim `e8812898f6c5` で、ソルバーを必要とする合法な44本を未対応と記録します。不正な `solve (x)` のテストは Fail です。全件の結果は18,097一致、4,438未対応、261 Fail、既知の差異1本でした。同じビルドで再現した本体の不具合7件を起票しました。[テスト側 #121](https://github.com/kurochan001/kirimasim-tests/issues/121)・[実行証跡](coverage/results/kirimasim-solver-setup-e8812898-20261203.json)・[kirimasim #178](https://github.com/kurochan001/kirimasim/issues/178)〜[#184](https://github.com/kurochan001/kirimasim/issues/184)

## 2026-12-03 夜に行ったこと

- 単体テストの91件のスキップのうち、89件はオプションの実行環境が必要で、2件は照合台帳が全件対応済みになるとテスト入力を作れないことが原因でした。後者は未照合の要求をテスト内で用意するように直しました。リベース後に更新が漏れていた照合インデックスも再生成し、`0612af826` を `main` にプッシュしました。[kirimasim-tests #122](https://github.com/kurochan001/kirimasim-tests/issues/122)
- 外部ツールを有効にした1,908件の実行では、1,891件成功、16件失敗、1件スキップでした。これは監査対象の修正前の結果です。唯一のスキップは `test_load_cumulative_values_of_both_covergroup_types` で、保存元の実行が指定されたDBを作れなかったためです。
- 非公開 Issue #4112 の終了時保存修正は `main` に反映済みです。その修正版で、kirimasim-tests の保存先チェックと読み込みチェックの両方が通過しました。クロスと複数インスタンスの復元を扱う #4123 も、その後 `main` に反映されました。
- 12月3日夜の最終確認では、非公開 Issue #4110〜#4123 は14件すべてクローズ済みです。本体側の S495 では、専用回帰14件と kirimasim-tests の関連29件が通過しました。macOS arm64 のC++単体は1,475件通過し、広範なCTestでは修正前後で同じ1件が失敗し、同じ6件がスキップされました。統合後のビルドでの1,908件全体の再実行は次回の作業です。
- `$finish(2)` の汎用テストが、タスクの出力に統計がなくてもシミュレータ全体の終了統計で合格する問題を再現しました。テスト側の Issue は Open です。[kirimasim-tests #123](https://github.com/kurochan001/kirimasim-tests/issues/123)
- kirimasim の `main` は最終確認時に `9a7a8f6d` でした。継承したランダム化コールバックの #181 はクローズ済みです。上記の全件実行の数値はそれぞれ記載した旧版での測定です。[kirimasim #181](https://github.com/kurochan001/kirimasim/issues/181)

## 2026-12-01〜02 に行ったこと

- **波形の読み戻し（#110）:** `tools/run_wave.py` が VCD と FST を wellen で読み戻します。波形テストは 13 本です。[波形テストのノート](docs/wave-tests-20261201.ja.md) に、2026-12-02 の結果の節があります。
- **クロスモデル:** `program_interface_regions` に仮想インターフェースの経路を加えました（版 2、合法 640 行から 40 件）。kirimasim の main で全 4,519 件を流し、一致 4,019、未対応 484、不一致 16 でした。新しい不一致 8 件は kirimasim#149 です。実装待ちの一覧は 7 件に減りました。 [追跡記録](docs/cross-verification-followup.md#program-interface-virtual-route-20261202)
- **回帰テスト 13 本:** Ghost か kirimasim が誤った境界を確かめます。Verilator 5.054 が 10 本、Icarus Verilog 13.0 が 1 本を再現します。 [履歴](docs/history.ja.md)
  - ch18 狭い関数引数の優先度
  - ch39 スコープを与えたアサーション制御
  - ch25 仮想インターフェース経由のサブルーチン呼出し、インターフェースの変数への組込みメソッド（3 本）
  - ch26 パッケージと $unit の初期化子、動的メンバーを持つパッケージの構造体
  - ch8 クラスのプロパティの初期化子、文字列コンテナ、キューの要素の型
  - ch6 automatic サブルーチンの static コンテナ、配列要素への文字列メソッド
- **ほかに記録したこと:** Verilator 5.054 と Icarus 13.0 の差異を [simulator-differences](docs/simulator-differences.ja.md) に記録しました。
- `750f6ef49` で4本のテストを修正しました。対象は負のクロッキングサイクル遅延の診断、`$isunbounded` の引数、DPI タスクを呼び出す2本です。`240091193` で強度付きの駆動を使う34本を合法な形に直し、UDP クロスモデルの選択25本も再生成・再検証しました。[変更履歴](docs/history.ja.md#2026-12-02)

## 次に行うこと

1. **監査対象の修正版で単体テストを再実行する。** 非公開側の現在の `main` をビルドし、そのコミットとバイナリを記録します。まず `tools/` で `GHOST_SIMULATOR` を指定して `python3 -m unittest -v test_ghost_covergroup_report` を実行します。次に [ローカルの資料](#ローカルの資料) の8分割で1,908件を流し、修正前の16失敗と1スキップを個別に確認します。pywellen が入った Python を使い、`GHOST_INCLUDE`、`SVDPI_INCLUDE`、`VPI_INCLUDE`、`SLANG_EXECUTABLE`、`IVERILOG_BIN`、`KIRIMASIM_EXECUTABLE`、`LIBFST_SRC` を実行環境に合わせて設定します。
2. **テスト側の #123 を対応する。** `$finish(1)` と `$finish(2)` の対照、またはタスクの診断を単独で観測できる実行方法を使って、シミュレータ全体の終了統計で合格しないことを確かめます。終了統計の有無だけを変えた入力が判定をすり抜ける実例は Issue にあります。[kirimasim-tests #123](https://github.com/kurochan001/kirimasim-tests/issues/123)
3. **次回の Nightly を確かめる。** VPI、カバーポイント、#113〜#120 をローカル実行と比較します。Ghost と kirimasim で `$stacktrace` の2本、Ghost でライブラリ系20本の判定も確認します。
4. **監査対象の以前の回帰を確認する。** 非公開 Issue #4099〜#4109 に対応する次のテストは、12月3日のローカル再実行で一致しました。
   - #4099: `ch26/test_package_variable_initializers_of_containers_and_structures`
   - #4100: `ch8/test_class_property_initializers_of_containers_and_structures`
   - #4101: `ch6/test_static_locals_of_automatic_functions_keep_containers_between_calls`
   - #4102: `ch25/test_interface_variable_methods_through_instance_names_and_ports`、`ch25/test_interface_subroutines_change_and_query_interface_queues`、`ch25/test_interface_variable_array_and_string_methods`
   - #4103: `ch26/test_package_structures_with_dynamic_members_take_their_initializers`
   - #4104: `ch8/test_class_property_string_containers_hold_full_strings`、`ch8/test_class_property_queue_initializers_keep_element_types`
   - #4105: `ch20/test_stacktrace_resumed_task_context` を `tools/run_stacktrace.py` で再検証します。
   - #4106: `ch19/test_coverpoint_distinguishes_literal_unknowns_from_evaluated_unknowns`
   - #4107: `gen/ch24/test_gen_cross_progif_module_virtual_direct_blocking_comb_module`
   - #4108: `ch25/test_interface_subroutines_change_and_query_interface_queues`
   - #4109: `ch25/test_interface_variable_array_and_string_methods`
5. **kirimasim の修正を確認する。** 最新 `main` で #181 の最小再現と関連テストを先に確認します。#150 と #151 は Issue の最小再現から始め、`tests/gen/ch15/test_gen_cross_mailbox_*.sv`、`tests/gen/ch20/test_gen_cross_assocquery_*.sv`、`tests/ch20/test_associative_array_query_functions.sv` で回帰を確認します。#149 は `program_interface_regions` の 8 本と `ch25/test_virtual_interface_subroutine_calls_reach_the_assigned_instance`、#147 は波形ランナーで確認します。新しいビルドでは実装待ちのプローブも再実行できます。[実装待ちの一覧](docs/cross-verification-followup.md#models-waiting-for-kirimasim)
6. **テスト側の残件を切り分ける。** 回帰テストを追加する場合は、確認が足りない境界と正常対照を選びます。12月2日は次の 2 つの軸で境界を探しました。
   - **宣言の場所:** パッケージ、$unit、クラス（static とインスタンス）、インターフェース、program
   - **値の種類:** キュー、動的配列、連想配列、構造体、文字列、real

## 未決の判断

- テスト側の Open Issue は #97〜#99、#101〜#104、#110、#123 です。#98・#99・#102 は規格違反時に求める診断が論点です。波形の #110 は P13 M2 と M4 の後続作業を追跡します。[波形の再検証](docs/wave-tests-20261201.ja.md#results-2026-12-03)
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

- `out/skip-followup-20261203/configured-summary.json` に、修正前の1,908件の成功・失敗・スキップ内訳があります。同じディレクトリの `configured-shard-*.log` は非公開です。再実行するモジュールの8分割は `out/codex-suite-continuation-20261202/unit-shards.json` を参照します。
- 非公開リポジトリの `docs/bug_sessions/S494.md` と `S495.md` に、DB保存・読み込みと、関連14件の修正・検証記録があります。
- `out/nightly-followup-20261203/` に 12月3日分の Nightly アーティファクト、kirimasim `27b94932bf48` の全件実行、FST の再確認、ローカルの再検証があります。
- `out/kirimasim-failures-d40251c0-20261202/` に 12月2日分の `full.json`、`full.log`、#150 の `mailbox_task.sv`、#151 の `assoc_right.sv` があります。
- `../kirimasim-tests-work/kirimasim-main-27b94932-20261203/build/release/src/driver/kirimasim` が12月3日の全件実行に使ったバイナリです。新しい版で再確認するときは `kirimasim --version` を記録し、別の出力先に保存します。
- `out/ghost-full-20261202/` と `out/ghost-bug-triage-20261202/` に、監査対象の全件実行と再現資料があります（非公開）。
- `out/kirimasim-full-20261202/` は旧版 `7881392117fa` の実行結果で、`../kirimasim-tests-work/kirimasim-main-20261202/` が対応するビルドです。
- `../kirimasim-tests-work/ghost-triage-20261202/TRIAGE.md`: 104 件の判定と再現例（非公開）
- `../kirimasim-tests-work/tools-20261202/`: 補助スクリプト
  - `missing_translations.py`: 足りない訳を一覧にする
  - `add_translation.py`: 訳を辞書に足す
  - `all_rows.py`: クロスモデルの全合法行を流す
- `../kirimasim-tests-work/new-tests-20261202/`: 今日のテストの下書き
- `../kirimasim-tests-work/slang-issue-subnormal-20261201/`: slang の Issue の下書きとパッチ

Ghost で一部のテストを流し直すコマンドの例です。パスは手元のものに置き換えてください。

```sh
python3 tools/run_ghost.py --simulator /path/to/simulator \
  --include /path/to/simulator/include --profile /path/to/profile.json -j 4 \
  --json out/ghost-recheck.json \
  tests/ch25/test_interface_variable_methods_through_instance_names_and_ports.sv \
  tests/ch8/test_class_property_queue_initializers_keep_element_types.sv
```
