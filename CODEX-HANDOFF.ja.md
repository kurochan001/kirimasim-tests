# Codex への引き継ぎ

[English](CODEX-HANDOFF.md) / [日本語](CODEX-HANDOFF.ja.md)

## 2026-12-11 — program/interface の VPI 検証（最優先でここから再開）

所有者の指示により [#135](https://github.com/kurochan001/kirimasim-tests/issues/135) と [#136](https://github.com/kurochan001/kirimasim-tests/issues/136) を実装し、[#137](https://github.com/kurochan001/kirimasim-tests/issues/137) の規格団体への正式提出は将来課題として保留します。新たな指示なしに IEEE／Accellera への連絡や Mantis への起票を行わないでください。実装は main に push 済みの [`7850faa3`](https://github.com/kurochan001/kirimasim-tests/commit/7850faa37f7562281d2752f1292a1e0cf730fb5a) です。この引き継ぎの記録時点では [Check](https://github.com/kurochan001/kirimasim-tests/actions/runs/48734891334) が実行中です。新規プローブの実機結果と新 Nightly の結果はまだ確認していません。

### 実装内容

- 元の scalar/array 関係図テスト2本と期待値を維持します。未解決の解釈台帳に解釈専用の集計方針と独立した対照プローブを追加しました。D は関係図に沿った完全一致の観測、O は実体の所有関係に沿った完全一致の観測です。どちらも規格上の合格とはしません。誤った HDL 値・所有関係・クラッシュ・時間切れ・その他の予期しない出力は異常として残し、未対応を合格にしません。
- [`tests/ch37/program_vpi/scalar.sv`](tests/ch37/program_vpi/scalar.sv)、[`array.sv`](tests/ch37/program_vpi/array.sv)、期待値と[共有Cプローブ](tests/ch37/program_vpi/probe.c)を追加しました。program の名前付き Port／IODecl、interface-port の型、LowConn／Expr → RefObj → Actual、`vpi_compare_objects` による同一性、共有実体と別実体の区別、実体の module 所有、配列要素を独立に確認します。HDL 値で実体とデコイを区別し、program の最後の initial が終了する前に観測します。既存の直接インスタンス化の拒否テストと実体所有のテストは変更していません。
- [`tools/run_program_vpi.py`](tools/run_program_vpi.py) が各 Nightly ジョブの同一ビルドで4件の専用プローブを検証します。証跡は `results/program-vpi/<simulator>.json` に分け、従来の JSON の glob には混ぜません。元の JSON、スイートのコミット、チェッカーと入力の指紋を照合し、Ghost では非公開バイナリとプロファイルのハッシュも確認します。生の非公開診断、パス、識別情報は公開しません。現行の kirimasim／Lyra ランナーは C VPI を明示的に実行対象外とするため、同じ実行の元の2件のスキップ記録から対応可否を判定し、実行したとは報告しません。
- [`tools/program_vpi_scope.py`](tools/program_vpi_scope.py)、`results_history.py`、`suite_progress.py` で、従来の履歴・一致率と別に適用可能な規格適合テストの一致率を日英レポートと README SVG に出します。新しい分母は指定の解釈専用2件と他ツール固有の Icarus `$simtime()` を適用対象外とし、独立プローブ2件を含めます。規格機能の未対応は分母に残し、欠測があれば率は表示しません。要求カバレッジとは別の指標です。他の未解決の解釈と §37.9 の4要求は変更しません。
- 独立プローブは現時点で `test_*.sv` の自動収集対象外に置き、Nightly の専用チェッカーから明示的に実行します。既存のカタログ・汎用ランナーのハッシュ・保存済みの証跡を壊さず、未レビューの要求対応付けを追加しないためです。従来のスイート総数は 23,130 本のままです。自動収集対象への昇格は所有者の集計方針に沿い、必要な生成物と指紋をすべて更新したうえで行います。未実行のテストを要求確認済みにしないでください。

### 次に行うこと（#135／#136 をクローズする前に必要）

1. main の現在のコミットと最新 Check を確認します。`python3 -m unittest discover -s tools -p 'test_program_vpi_scope.py' -v` と全 Check を実行し、VPI のセレクターを IEEE 1800-2023 の公開規格の定義と照合します。特定ツールの挙動だけを規範とはしません。
2. 固定した同じビルドと主実行 JSON で専用チェッカーを動かします。Icarus の例: `python3 tools/run_program_vpi.py --simulator icarus --bin /path/to/iverilog/bin --primary results/icarus.json --output results/program-vpi/icarus.json --suite-commit "$(git rev-parse HEAD)"`。Verilator は `--simulator verilator --exe /path/to/verilator --seed 1`、Ghost は `--simulator ghost --exe <private executable> --profile <private profile> --include <private include directory>` を指定します。主実行 JSON は同じチェックアウト・ビルド・プロファイルのものを使います。匿名化済み判定と実際の指紋を保存し、未対応・不一致・時間切れを調査します。スコア改善だけを理由に期待値を変更しません。
3. 次の全 Nightly でシミュレータ別証跡、D/O/異常/未対応/欠測、独立した規格適合検証、従来の件数と新しい日英の一致率を確かめます。SVG の妥当性と視認性、欠測の維持、古い履歴の不変も確認します。対応するシミュレータでは失敗したチェック名を確認し、共有／別実体・配列要素の正常／異常対照を実測してください。別ビルドの証跡や古い実行結果を混ぜません。
4. 独立プローブが確認する正確な要求 ID をレビューした後に対応付けます。§37.9 の4要求は未解決のままです。#135／#136 に実測記録・CI/Nightly リンクを追加し、受入条件を満たしてからクローズします。シミュレータの不具合 Issue は、独立した規格上の違反を固定ビルドで再現できた場合に限り発行します。program 内の列挙が空であることだけでは起票しません。商用シミュレータとの比較は任意で、ここでは未実測です。
5. #137 は保留を維持します。公開の資料や Issue に Ghost の非公開識別情報を新たに記載しないでください。

以下は12月6日時点の既存の引き継ぎを履歴として保持したものです。

## 作業の再開

このリポジトリのルートを Codex で開き、`CODEX-HANDOFF.ja.md` の「次に行うこと」から再開します。

- 12月6日時点の基点は、サイクル遅延と同期ドライブのクロスモデルを加え、kirimasim のランナーで負のタイミングのテストを未対応とし、2本のテストを直したコミットです。再開時は `git status --short --branch` と `git log -1 --oneline` で現在のコミットを確認します。未追跡の `coverage.dat` はコミット対象から外します。
- 継続方針は、仕様の境界や組み合わせを狙った回帰テストを、通常系の対照と一緒に追加することです。再現したシミュレータの不具合はシミュレータ側へ、テスト・期待値・ランナーの問題は kirimasim-tests へ報告します。[前回の引き継ぎ](CLAUDE-HANDOFF.ja.md)

## 現在の状態

- スイート全体は 23,130 本で、そのうち 15,289 本が生成したテストです。IEEE 1800-2023 の 12,332 要求のすべて（100.00%）にテストが対応しています。保存済みの実行で確認できた要求は 11,310 件（91.71%）、うち公開ツールで再現できるのは 6,460 件（52.38%）です。[README](README.ja.md)・[要求カバレッジ](docs/behavior-coverage-summary.md)
- 開いているスイートの Issue:
  - #130 は kirimasim の Surfer 連携（P13 M2・M4）を待っています。
  - #131 は、Surfer の WCP の greeting にある名前のうち3つを Surfer 自身のパーサが受け付けないことを、上流に報告するかどうかです。
- kirimasim `683c3126d60d`（main、0.5.0、Z3 有効）で、`9bf0dd389` の固定シミュレーションテスト 22,826 本を、下のランナーの変更の前に実行しました。18,767 本が一致、3,824 本が未対応、235 本が不一致、1 本が既知の差です。一致から不一致に変わったテストはありません。[クロスの記録](docs/cross-verification-followup.md#cycle-delay-drive-20261206)
- クロス選択は 115 モデル・4,583 件になりました。`683c3126d60d` では 4,343 件が一致、232 件が未対応、8 件が不一致です。
  - 不一致 8 件は、config のリセットの4件（kirimasim #188）と、パラメータ付き program の暗黙のインスタンスの4件（kirimasim #132）です。
  - virtual interface を通した clocking の 6 件が一致するようになり、新しいサイクル遅延のモデルの 31 件もすべて一致します。
- `683c3126d60d` で、固定テストのうち 27 本が未対応から不一致に変わりました。
  - `:negative_timing: enabled` のテスト 15 本。kirimasim には負のタイミングチェックのオプション（§31.9）がなく、負の制限値を 0 として使うので、kirimasim のランナーはこれらを実行せずに未対応と報告するようにしました。
  - kirimasim の不具合 1 本は kirimasim #201 として起票しました。interface のネットが、あるモジュールのモジュールパスの終点で、別のモジュールのモジュールパスの始点でもあると内部エラーになります。
  - slang も受け付ける不正な specify とタイミングチェックのテスト 9 本は、「(slang)」を付けて kirimasim #200 にしました。
  - 所有者の承認を得てテスト側で直した 2 本です。負のサイクル遅延のテストは `below zero` と `less than zero` も受け入れ、エッジ記述子のテストは時刻 0 の notifier の変化を無視します。
- ほかに見ておく kirimasim の Issue: #190〜#196（12月5日に起票）、#186、#147、#149 は開いています。
- 監査対象のシミュレータ（Nightly 47537912140 の非公開ビルド `4761beb63148`）は、22,827 本のうち 22,796 本が一致、27 本が未対応、4 本が不一致でした。不一致は、再開時のスレッドの識別を見る VPI のテスト（非公開 Issue #4137、#4135 の修正による回帰）、CI でだけ時間切れになった ch18 のランダム化のクロスケース（ローカルでは 17 秒）、記録済みの program の VPI 構造の解釈の差の2本です。非公開 Issue #4131、#4134、#4135、#4136 はそこで直っています。
- 監査対象のシミュレータはローカルで、新しいサイクル遅延の 31 件のうち 4 件（合法 240 行のうち 32 行）で不一致です。同期ドライブの右辺の `##(k)` で自動変数を拒否することと、fork-join の中のエッジの間の `##0` が待たないことです。12月6日に非公開 Issue #4138・#4139 として起票しました。#4139 には、`##N` の1文だけの枝を `join` が待たないこと（スイートはまだ確かめていません）も含めました。
- 単体テスト 1,942 件はローカルで成功しました。うち 89 件は、その実行で外部のシミュレータを設定していなかったためスキップされました。`tools/test_nightly_diagnostics.py` は、負のサイクル遅延のエラーを 28 行目に求め、新しい文言も確かめるようにしました。前回の Check では、Icarus Verilog 13.0 で比較対象の 10,574 本がすべて一致しました。新しいクロスの 31 件が持つのは `verilator@5.054` だけです。
- 12月6日に `9bf0dd389` で手動実行した Nightly [47537912140](https://github.com/kurochan001/kirimasim-tests/actions/runs/47537912140) は、全ジョブ成功しました。

## 2026-12-06 に行ったこと

- **Nightly 47537912140（所有者の依頼で手動実行）:** 全ジョブ成功しました。監査対象のシミュレータの新しい不一致は #4135 の修正まで二分探索で絞り、所有者の承認を得て非公開 Issue #4137 にしました。ランダム化の時間切れは、次の定期 Nightly で確かめ直します。
- **kirimasim `683c3126d60d`:** `../kirimasim-tests-work/kirimasim-main-683c3126-20261206` に新しく clone してビルドしました（slang のピン `1340a98f4` は変わらず）。全件とクロス選択を流し、未対応から不一致に変わった 27 本を `out/kirimasim-683c3126-20261206/TRIAGE.md` で仕分けました。所有者は4つの提案をすべて承認しました。kirimasim #200・#201 の起票、ランナーでの負のタイミングのテストの除外、2本のテストの推奨案での修正、サイクル遅延のモデルの追加です。
- **ランナー:** `tools/run_kirimasim.py` は、`:negative_timing: enabled` のテストを実行する前に未対応と返します（単体テストは `tools/test_runner_selection.py`）。ランナーのハッシュが変わったので、要求に対応付けたテストのうちランナーが選ぶ 7,179 本を実行し直しました。[`kirimasim-mapped-witnesses-683c3126-20261206.json`](coverage/results/kirimasim-mapped-witnesses-683c3126-20261206.json)（一致 5,441、未対応 1,587、不一致 150、既知 1）です。変更前の実行と比べて違うのは、対応付けのある負のタイミングのテスト 14 本（不一致から未対応）と、直した 2 本（不一致から一致）だけです。クロス選択も実行し直しました。
- **2本のテストの修正:** `tests/ch14/test_illegal_clocking_cycle_delay_negative_integer.sv`（正規表現の文言。`file:line:` は保持）と `tests/ch31/test_timing_edge_descriptors_all.sv`（時刻 0 の notifier の変化を無視。期待出力は不変）です。監査対象のシミュレータは両方とも一致し、Icarus と Verilator は既知の差のままです（[記録](coverage/results/test-side-fixes-20261206-ghost.json)）。2本の要求への対応付け 10 件は、ハッシュ、レビュー者、日付を新しくし、ch14 の対応付けの正規表現の証拠は新しい行に合わせました。
- **クロスモデル `cycle_delay_drive@1`:** `generators/interaction_cycledrive.py`、`tools/qualify_cycledrive.py`、`tools/test_interaction_cycledrive.py` です。合法 240 行から `tests/gen/ch14/` の 31 件を選びます。期待値は §14.11、§14.16、§14.16.2 に従います。kirimasim、Verilator 5.054、監査対象のシミュレータは、イベントの間で実行したドライブの右辺の `##1` や `##(k)` を実行時刻から数えます。§14.16 では、そのドライブを次のイベントで実行したものとして扱います。これに依存する 60 行は、両方の読みを受け入れます（両方が成熟した後に `$strobe` で表示）。kirimasim と Verilator 5.054（seed 1 と 73）は 240 行すべてで一致します。[設計](docs/interaction-verification.md#cycle-delay-drive)
- **文書の見直し:** README の進捗図を12月6日の Nightly（各シミュレータ 22,827 本）と要求カバレッジ 100.00%／91.71% に更新し、formal テストの本数を 272 にしました。Nightly の説明、章間表の説明、FAQ、手法の文書も今の数値にし、古い2つの引き継ぎからここへ案内しました。slang の参照を kirimasim の固定版 `1340a98f` で実行し直しました（[記録](coverage/slang/slang-1340a98f-20261206.json)、[概要](docs/slang-reference.md#results-of-2026-12-06)）。新しい結果はまだ仕分けていません。

それより前の作業は[履歴](docs/history.ja.md)と、このファイルの Git の履歴にあります。

## 次に行うこと

1. **次の Nightly を確かめる。** サイクル遅延のモデル（新しいクロスの 31 本）、ランナーの変更、2本のテストの修正を含む最初の Nightly です。kirimasim の Nightly のビルドは 31 件が一致し、負のタイミングのテスト 15 本を未対応と報告するはずです。監査対象のシミュレータは、31 件のうち 4 件（#4138、#4139）と #4137 のテストで不一致になる見込みです。ランダム化のクロスケースがまだ時間切れになるかも確かめます。
2. **kirimasim の次の `main` で確かめる。**
   - 12月6日と同じく別の場所にビルドし、全件とクロス選択を流します。
   - kirimasim #190〜#196、#200、#201 は各 Issue のテストで、#149、#186、#188、#132、#147 は修正されたら対応するテストで確かめます。
   - [実装待ちの一覧](docs/cross-verification-followup.md#models-waiting-for-kirimasim)に残る4件のプローブを再実行します。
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

- `out/kirimasim-683c3126-20261206/`: kirimasim `683c3126d60d` での12月6日の実行記録です。`full.json`（ランナーの変更前の全件実行）、`new-fails.txt`、`TRIAGE.md`（27 本の仕分け）があります。バイナリは `../kirimasim-tests-work/kirimasim-main-683c3126-20261206/build/release/src/driver/kirimasim` です。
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
