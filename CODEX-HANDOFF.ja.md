# Codex への引き継ぎ

[English](CODEX-HANDOFF.md) / [日本語](CODEX-HANDOFF.ja.md)

## 作業の再開

このリポジトリのルートを Codex で開き、`CODEX-HANDOFF.ja.md` の「次に行うこと」から再開します。

- 12月4日時点の基点は `231f8cec4` です。同じコミットで再実行した Check は全4ジョブ成功しました。再開時は `git status --short --branch` と `git log -1 --oneline` で現在のコミットを確認します。未追跡の `coverage.dat` はコミット対象から外します。[Check](https://github.com/kurochan001/kirimasim-tests/actions/runs/47244967502)
- 継続方針は、仕様の境界や組み合わせを狙った回帰テストを、通常系の対照と一緒に追加することです。再現したシミュレータの不具合はシミュレータ側へ、テスト・期待値・ランナーの問題は kirimasim-tests へ報告します。[前回の引き継ぎ](CLAUDE-HANDOFF.ja.md)

## 現在の状態

- スイート全体は 23,062 本です。IEEE 1800-2023 の 12,332 要求のすべて（100.00%）にテストが対応しています。12月4日の修正で対応付けが外れた4要求は、12月5日に対応付け直しました（[次に行うこと](#次に行うこと)の2）。保存済みの実行で確認できた要求は 11,310 件（91.71%）、うち公開ツールで再現できるのは 6,459 件（52.38%）です。[README](README.ja.md)・[要求カバレッジ](docs/behavior-coverage-summary.md)
- テスト側の Open Issue は #130 だけです。kirimasim の Surfer 連携（P13 M2/M4）を待っています。#110 は、前半の2つが終わったので12月5日に閉じ、残りを #130 に移しました。[#130](https://github.com/kurochan001/kirimasim-tests/issues/130)
- Z3 を有効にした kirimasim `d9d771544d55` で固定シミュレーションテスト 22,791 本を流しました。18,162 一致、4,392 未対応、236 Fail、既知の差異1本です。選択クロステスト 4,519 本はこの内数で、4,103 一致、367 未対応、49 Fail です。[クロスの記録](docs/cross-verification-followup.md)
- クロスの 49 Fail の内訳は次のとおりです。
  - 分布式 15 本: kirimasim #180 と #187 はクローズ済みです。修正後のビルドで再確認します。
  - 連想配列の照会 18 本: kirimasim #151 は、この実行に使ったビルドの後にクローズされました。修正後のビルドで再確認します。
  - Open のまま: config のリセット 4 本（#188、slang 側）、virtual interface 経由の呼び出し 8 本（#149）、パラメータ付き program の暗黙展開 4 本（#132、slang 側）
- kirimasim の Issue のうち、ほかに確認しておくものは次のとおりです。
  - `always_comb`・`always_latch` が virtual interface の要素を受理する問題（#186）は Open です。
  - FST のエスケープ名の問題（#147）は Open です。波形テスト 13 本のうち、これに当たる1本だけが一致しません。
  - 型付き mailbox の #150 はクローズ済みで、関連するクロステスト 27 本が一致しました。
- 監査対象のシミュレータ（非公開ビルド `bab5ba40edd9`）では 22,791 本中 22,762 一致、27 未対応、2 Fail でした。2本は program の VPI 構造についての解釈差で、記録済みです。非公開 Issue #4125〜#4128 と #4130 はクローズ済みです。修正後のローカルビルドで、関連テストの一致を確認しました。
- Icarus Verilog 13.0 では、比較対象の 10,574 本がすべて一致しました。単体テスト 1,913 件も、スキップなしで成功しました。
- 12月4日 JST の Nightly（`79f38ec40`）は全ジョブ成功でした。ただし、下の12月4日の変更より前のコミットで動いています。12月5日の Nightly が、`231f8cec4` を流す最初の回です。[Nightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/47193526969)

## 2026-12-03 夜〜12-04 に行ったこと

- **監査対象の Nightly の 59 Differ:** 現行版で再実行すると、4本一致、23本は汎用ランナーで実行条件をそろえられず、32本が不一致でした。本体の不具合として、非公開 Issue #4125〜#4128 を起票しました。内容は、負のタイミング検査を有効にする起動オプション、ライブラリマップ、`$sdf_annotate` の設定ファイル、別コンパイルしたセルの再利用です。DPI ライブラリの読み込み順の問題（#4130）も起票しました。5件ともクローズ済みです。
- **#125・#126（`6a2c2eff1`）:** VCD は、対象ビットを名前付きのスカラーに取り出してから `$dumpvars` に渡す形に変えました。仮想インターフェースは、実クロックでの読み取りと、暗黙の感度リストに入る場合の拒否を別のテストに分けました。kirimasim がこの拒否テスト2本を受理する問題は、kirimasim #186 として起票しました。
- **#123（`a0b15ac3a`、`87c4ba782`）:** `$finish(2)` のリソース診断を `$finish(1)` の対照と比べます。シミュレータ全体の終了統計だけでは合格しません。
- **#97〜#99、#101〜#104、#128（`3954447b3`）:**
  - 特定のシミュレータ専用の参照ケースを、移植可能なテストから分けました。
  - 任意機能は、実行条件を確認してから判定します。
  - `$recrem` の引数の順序を直しました（#128）。
  - Ghost ランナーは、`:negative_timing: enabled` のテストに、非公開プロファイルの `negative_timing_arguments` を使います。`vectored` ネットの選択を制限する診断が出たテストは、未対応と記録します（§6.9.2）。
  - SDF の設定ファイルの上書きは、専用チェッカー `tools/run_sdf_config_override.py` で確かめます。
- **証跡の更新（`f7619b0e3`、`ffc5ebe39`、`231f8cec4`）:** ランナーの変更で古くなった専用チェッカーとクロス検査の記録を、両シミュレータで流し直しました。kirimasim `d9d771544d55` のクロス検査の結果から、kirimasim #187（Z3 が重み0の値を選ぶ）と #188（config のリセット後に `defparam` が残る）を起票しました。
- **README の進捗図（`fc03ef00b`）:** 日英の README の冒頭に、要求カバレッジと各シミュレータの Nightly 結果の図（`docs/diagrams/suite-progress.*.svg`）を置きました。
- **#130 の前提:** Surfer 0.7.0 の `surfer server` は波形ファイルを配るだけで、WCP は話しません。12月5日に、macOS の Surfer のウィンドウと、Linux の Xvfb の下で、WCP の命令が動くことを確かめました。画面がないと、Surfer は起動の時点で panic します。Surfer の greeting にある名前のうち3つは、Surfer 自身が受け付けません。WCP の統合テストには、Xvfb か画面と、kirimasim の P13 M2 が要ります。[Surfer と WCP](docs/wave-tests-20261201.ja.md#surfer-wcp-2026-12-05)

それ以前の作業は [変更履歴](docs/history.ja.md) と、このファイルの Git の履歴にあります。

## 次に行うこと

1. **12月5日の Nightly を確かめる。** 12月4日の変更を含む最初の Nightly です。
   - 監査対象のシミュレータで、ライブラリマップ 16 本、別コンパイル 2 本、SDF の設定ファイルの判定を見ます。非公開 Issue #4126〜#4128 の修正が Nightly のビルドで効いているかを確かめます。
   - 負のタイミング検査の 19 本と無効時の対照を見ます。12月4日 23:24 JST に、所有者の承認を得て `GHOST_PROFILE` シークレットに `negative_timing_arguments` を加えました。対照を通って判定されるかを確かめます。
   - kirimasim の結果を、ローカルの `d9d771544d55` の全件実行と比べます。
2. **12月5日に完了: 対応付けが外れた4要求を対応付け直した**（[#129](https://github.com/kurochan001/kirimasim-tests/issues/129)）。
   - `SV2023-21.7.2.3-EXTRACT-INDIVIDUAL-NET-BITS` と `-VAR-COMMAND` には `tests/ch21/test_vcd_vector_net_bits_keep_declared_indices.sv` を対応付けました。Icarus Verilog 13.0 と kirimasim `402f217b` は合格です。監査対象のシミュレータは、すべてのベクタの範囲を `[N-1:0]` と書くため不合格です（非公開 Issue #4131）。修正が入ったら確かめます。
   - `SV2023-32.9-EXTRACT-SDF-CONFIG-FILE` には、新しい `tests/ch32/test_sdf_empty_config_file_annotates_like_an_omitted_one.sv` を対応付けました。監査対象のシミュレータは合格です。`-SDF-SCALE-FACTORS` と `-SDF-SCALE-TYPE` には、`test_sdf_scale_type_members.sv`、`test_sdf_mtm_spec.sv`（倍率のみ）と新しいテストを対応付け直しました。§32.9 は設定ファイルの書式を定めていないため、設定ファイル自身の指定を引数が上書きする部分は移植可能な形では確かめていないことを、観察文に明記しています。その部分は `tools/run_sdf_config_override.py` が検査します。
3. **kirimasim の新しい `main` で確かめる。**
   - kirimasim では P5 の作業が `main` に入る予定です（v0.4.1）。入ったら、別の場所にビルドして全件とクロス選択を流します。
   - #151 の修正（`d1659190`）は、`tests/gen/ch20/test_gen_cross_assocquery_*.sv` の 18 本と `tests/ch20/test_associative_array_query_functions.sv` で確かめます。
   - #180・#187 は、分布式のクロス 15 本で確かめます。
   - Open の #149、#186、#188、#132、#147 は、修正されたら対応するテストで確認します。
   - 実装待ちのプローブも再実行します。[実装待ちの一覧](docs/cross-verification-followup.md#models-waiting-for-kirimasim)
4. **回帰テストの追加を続ける。** 確認が足りない境界と、それに合う正常対照を選びます。12月2日は次の2つの軸で境界を探しました。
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
  - `all_rows.py`: クロスモデルの全合法行を流す
- `../kirimasim-tests-work/slang-issue-subnormal-20261201/`: slang の Issue の下書きとパッチ

Ghost で一部のテストを流し直すコマンドの例です。パスは手元のものに置き換えてください。

```sh
python3 tools/run_ghost.py --simulator /path/to/simulator \
  --include /path/to/simulator/include --profile /path/to/profile.json -j 4 \
  --json out/ghost-recheck.json \
  tests/ch25/test_interface_variable_methods_through_instance_names_and_ports.sv \
  tests/ch8/test_class_property_queue_initializers_keep_element_types.sv
```
