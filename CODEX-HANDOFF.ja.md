# Codex への引き継ぎ

[English](CODEX-HANDOFF.md) / [日本語](CODEX-HANDOFF.ja.md)

## 作業の再開

このリポジトリのルートを Codex で開き、「`CODEX-HANDOFF.ja.md` を読んで、テストの追加と Ghost の修正確認を続けてください」と伝えます。

- 2026-12-02 JST の引き継ぎ時点で、`main` は `origin/main` と一致し、直近のコミットは `c87530f5f` です。この push の [Check](https://github.com/kurochan001/kirimasim-tests/actions/runs/46830936636) は全ジョブ成功でした。作業前に `git status --short --branch` と `git log -1 --oneline` で再確認してください。未追跡の `coverage.dat` はコミットしません。
- 継続方針は、仕様の境界や組み合わせを狙った回帰テストを、通常系の対照と一緒に追加することです。再現したシミュレータの不具合はシミュレータ側へ、テスト・期待値・ランナーの問題は kirimasim-tests へ報告します。 [前回の引き継ぎ](CLAUDE-HANDOFF.ja.md)

## 現在の状態

- テストは 23,000 件余りで、IEEE 1800-2023 の要件 12,332 件すべてにテストが対応しています。最新の数値は [README](README.ja.md) と [要求カバレッジ](docs/behavior-coverage-summary.md) にあります。
- Ghost は、2026-12-02 朝のビルドで全テストを流し、失敗した 104 件を 1 件ずつ仕分けました。シミュレータの不具合 7 件（非公開 Issue #4093〜#4098）は、Ghost 側が同日中に直しました。後のビルドで、関係するテスト 10 件がすべて一致しています。残る 97 件は、テスト側の問題、実行設定の問題、規格の読みが分かれるもののどれかです（[未決の判断](#未決の判断)）。
- 同日午後に、さらに非公開 Issue #4099〜#4104 を起票しました。どれも未修正です。
- kirimasim の未解決は [#149](https://github.com/kurochan001/kirimasim/issues/149)（仮想インターフェース経由のサブルーチン呼出しがインスタンスに書かない）と [#147](https://github.com/kurochan001/kirimasim/issues/147)（FST のエスケープ名に空白が残る）です。kirimasim の main（`7881392117fa`）で全テストを流すと、2026-12-02 の Nightly（`5ae30099`）から状態の変わったテストはありませんでした。
- 次の Nightly（2026-12-03 04:23 JST）は、2026-12-01 に更新した Ghost の実行プロファイルを使う最初の回です。Ghost の出力から Location 行と Statistics 行を除くので、#106 の残りの不一致が消えるはずです。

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

## 次に行うこと

1. **2026-12-03 の Nightly を確かめる。** Ghost の #106 が一致に変わったか、今日足したテストの各シミュレータの結果、Verilator のジョブが 360 分の制限に収まったかを見ます。
2. **Ghost の修正を確かめる。** 非公開 Issue #4099〜#4104 が閉じたら、最新ビルドで関係するテストを流します。
   - #4099: `ch26/test_package_variable_initializers_of_containers_and_structures`
   - #4100: `ch8/test_class_property_initializers_of_containers_and_structures`
   - #4101: `ch6/test_static_locals_of_automatic_functions_keep_containers_between_calls`
   - #4102: `ch25/test_interface_variable_methods_through_instance_names_and_ports`、`ch25/test_interface_subroutines_change_and_query_interface_queues`、`ch25/test_interface_variable_array_and_string_methods`
   - #4103: `ch26/test_package_structures_with_dynamic_members_take_their_initializers`
   - #4104: `ch8/test_class_property_string_containers_hold_full_strings`、`ch8/test_class_property_queue_initializers_keep_element_types`
3. **kirimasim の新しいビルドを確かめる。** ビルドが出るたびに、[実装待ちの一覧](docs/cross-verification-followup.md#models-waiting-for-kirimasim)のプローブを流します。`not implemented yet` が出なくなったら、モデルか観測を加えます。#149 が直ったら、`program_interface_regions` の 8 件が一致に変わるはずです。
4. **テストを足し続ける。** 今日実りが多かったのは、次の 2 つの軸を変えて境界を探す方法です。
   - **宣言の場所:** パッケージ、$unit、クラス（static とインスタンス）、インターフェース、program
   - **値の種類:** キュー、動的配列、連想配列、構造体、文字列、real

## 未決の判断

- **テスト側の誤り（まだ Issue なし）:** 直すと既存の証拠を取り直す必要があるので、手を付けていません。
  - 強度テスト 34 件: ベクタや supply のネットに駆動強度を付けていて、§10.3.4 に反します。
  - `ch20/test_system_isunbounded`: `$isunbounded(100)` は §20.6.2 の構文で違法です。
  - `ch35/test_dpi_export_task_result` と `ch35/test_dpi_export_task_and_result`: インポートした関数からエクスポートしたタスクを呼んでいます（§35.8 で違法）。
  - `ch37/test_vpi_size_callbacks_precede_value_callbacks_and_report_new_size`: string は §38.36.1 で cbValueChange の対象外です。
  - `ch14/test_illegal_clocking_cycle_delay_negative_integer`: 正規表現が位置とメッセージの順番を決めつけています（#112 と同じ種類）。
- **既存のテスト側 Issue:** #93〜#105（#92 を除く）は判断待ちです。#98・#99・#102 は、規格違反テストの規則（必須の診断）と衝突します。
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

- `out/ghost-full-20261202/`: Ghost の全体実行の結果と、そのビルドの写し
- `out/kirimasim-full-20261202/`: kirimasim の main での全体実行の結果
- `../kirimasim-tests-work/ghost-triage-20261202/TRIAGE.md`: 104 件の判定と再現例（非公開）
- `../kirimasim-tests-work/tools-20261202/`: 補助スクリプト
  - `missing_translations.py`: 足りない訳を一覧にする
  - `add_translation.py`: 訳を辞書に足す
  - `all_rows.py`: クロスモデルの全合法行を流す
- `../kirimasim-tests-work/new-tests-20261202/`: 今日のテストの下書き
- `../kirimasim-tests-work/kirimasim-main-20261202/`: kirimasim の main のビルド
- `../kirimasim-tests-work/slang-issue-subnormal-20261201/`: slang の Issue の下書きとパッチ

Ghost で一部のテストを流し直すコマンドの例です。パスは手元のものに置き換えてください。

```sh
python3 tools/run_ghost.py --simulator /path/to/simulator \
  --include /path/to/simulator/include --profile /path/to/profile.json -j 4 \
  --json out/ghost-recheck.json \
  tests/ch25/test_interface_variable_methods_through_instance_names_and_ports.sv \
  tests/ch8/test_class_property_queue_initializers_keep_element_types.sv
```
