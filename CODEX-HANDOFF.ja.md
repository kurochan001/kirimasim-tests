# Codex への引き継ぎ

[English](CODEX-HANDOFF.md) / [日本語](CODEX-HANDOFF.ja.md)

## 現在の引き継ぎ（2026-12-30）

[README](README.ja.md)、[実行・変更のリファレンス](docs/suite-reference.ja.md)、[12月30日の履歴](docs/history.ja.md#2026-12-30)から再開してください。以下の古い引き継ぎの実行状況と作業一覧は各時点の記録です。[所有者の決まりごと](#所有者の決まりごと)は引き続き適用します。

- 収録テストは23,224本です。12月30日の再実行と Nightly の記録、[2027年1月2日に直したテスト](docs/history.ja.md#2027-01-02)の記録を加えた[要求集計](docs/behavior-coverage-summary.md)では、12,332件中11,173件に合格記録があり、うち6,810件を Icarus Verilog・Verilator・SymbiYosys のいずれかで確認しました。
- [章間表](docs/chapter-cross-matrix.md#execution-policy)は kirimasim `b6266ce0efea` の選択全件の実行を使い、4,583件すべてが一致しました。全件実行を比べるときは [results ブランチ](https://github.com/kurochan001/kirimasim-tests/tree/results)のスイートの版を確認してください。
- 出所が未確認の実行結果は保存・集計・再掲載しません。以前の比較結果を根拠とする作業は、規格と独立した対照から再検証します。
- [#130](https://github.com/kurochan001/kirimasim-tests/issues/130) は WCP と CDSP の連携が対象です。[#131](https://github.com/kurochan001/kirimasim-tests/issues/131) は Surfer への報告前に所有者のレビューが必要です。[#137](https://github.com/kurochan001/kirimasim-tests/issues/137) は将来の規格確認用として残し、外部への問い合わせは行いません。

## 2026-12-12〜13 — Xezim、kirimasim の準備の除外、負のタイミングチェック

Claude Code が main の `875355f57` から `ddb90754d` まで作業し、そのあとにこの引き継ぎを書きました。コミットはすべて push 済みで、`9732ccaf4` 以降の Check はすべて成功しています。12月11日の #135・#136 の作業は進めていません。下の12月11日の節の「次に行うこと」は今も有効です。

### 行ったこと

- **Xezim**（`ec1a98d14`）: Rust で書かれ、独自のフロントエンドを持つオープンソースのシミュレータ [Xezim](https://github.com/aionhw/xezim) を比較対象に加えました（`tools/run_xezim.py`）。Lyra と同じく要求カバレッジと機能間クロスに数え、Nightly は実行ごとに最新の `main` をビルドします。Xezim の上流には何も起票しません。
- **進捗図**（`9732ccaf4`）: 各シミュレータの行に版・コミット・結果の時刻を出し、行の間に区切り線を入れました。`d7299b087` では、レビュー用ツールの `--results` が `latest/` ディレクトリそのものであることを説明に書きました。
- **準備の除外**（`7b14dedcd`）: `tools/run_kirimasim.py` は、21 本を実行せずに未対応と報告します（`DEDICATED_SETUP`）。内訳は、ライブラリマップのテストが 17 本、別々にコンパイルしたセルのテストが 2 本、`$stop` 後の再開、標準インクルードの場所、既定のキーワード集合の選択のテストが 1 本ずつです。kirimasim の不一致 238 本のうちの 21 本でした。必要なオプションは kirimasim の [#231](https://github.com/kurochan001/kirimasim/issues/231)、[#232](https://github.com/kurochan001/kirimasim/issues/232)、[#233](https://github.com/kurochan001/kirimasim/issues/233) で要望しました。
- **負のタイミングチェック**（`59e06cdf1`）: kirimasim 0.6.0 に `--negative-timing-checks=on`（§31.9）が加わりました。
  - **確認用の設計:** ランナーはまず、端子をネットにした確認用の設計（`NEGATIVE_TIMING_PROBE`）を流します。オプションなしでは2つの遅延がどちらも 10 のままであること、オプションありでは setup の遅延が 10 より大きく recovery の遅延より小さいことを確かめます。
  - **実行:** 確かめられたビルドでは、`:negative_timing: enabled` の 19 本をこのオプション付きで実行します。オプションのないビルドでは未対応と報告します。
  - **遅延の2つの読み方:** kirimasim は、制限値の大きさに精度の 1 単位を足して遅らせます（31.9.2 の図 31-6、kirimasim の O14）。テストは、制限値の大きさだけ遅らせる 31.9.1 の例に従っていました。所有者は両方の読みを受け入れることを選びました。そこで ch31 の 8 本を `timescale 1ns/100ps` にし、両方の文を挙げたコメントを付けました。
  - **`883908cef85f` での結果:** 13 本が一致し、4 本はタイミングチェックの端子が変数なので未対応です（「not implemented yet」）。不一致は 2 本です。
    - `test_negative_timing_adjusts_all_check_categories` は、端子のポートを親のネットにつなぐと内部エラーで止まります。kirimasim [#234](https://github.com/kurochan001/kirimasim/issues/234) です。
    - `test_specify_output_waits_for_longer_negative_timing_delay` では、モデルが遅延信号を読まない限り、出力が長い遅延信号を待ちません。kirimasim の P6 の提案は 31.9.1 をそのように読んでいます。所有者はテストをそのままにし、kirimasim [#235](https://github.com/kurochan001/kirimasim/issues/235) で報告しました。
- **解除の順**（`484d4b36b`）: 31.9.1 は「最も小さい負の制限値」を 0 にして計算し直すと書いています。
  - `test_inconsistent_negative_timing_recalculates_after_each_relaxation` は、まだ矛盾しているチェックの中で最も小さいものを選んでいました。kirimasim は、すべてのチェックの中で最も小さいものを選びます。
  - 所有者の承認を得て、制限値を -7、-2 / -5、-3 にしました。どちらの読み方でも -7、次に -5 を解除するので、`y_rise=23` になります。
- **警告の正規表現**（`ddb90754d`）: 矛盾する制限値を扱う 2 本の `:expected_stderr_regex:` は、どの警告に出てくるモジュール名 `test_inconsistent_...` にも合っていました。語を単語として照合するようにし、kirimasim の言い方（「have no delays that meet them」）も受け付けるようにしました。

### 次に行うこと

2. **kirimasim の次の `main` で確かめる。** #231〜#235 と、#206〜#216 などの以前から開いている Issue を確かめ直します。
   - **変数の端子:** kirimasim がタイミングチェックの端子に変数を受け付けるようになると、未対応の負のタイミングのテスト 4 本が実行されます。そのとき、矛盾する制限値の 2 本は警告も確かめます。
   - **準備のオプション:** #231〜#233 のオプションが入ったら、そのテストを `DEDICATED_SETUP` から外し、ランナーでオプションを渡します。
3. **#135 と #136:** 下の12月11日の節の「次に行うこと」に従います。12月12日の Nightly は各ジョブで専用チェッカーを実行しましたが、その証跡（Nightly の成果物）はまだ誰も見ていません。
4. **#138**（SDF のテスト用ファイル）はまだ開いています。

### 得た注意点

- **精度の 1 単位だけ違う読み方:** テストの精度を時間単位より細かくして `$time` を表示し、両方の文をコメントに挙げます。それぞれの読み方のシミュレータで流して確かめます。
- **テストを変えるとき:** 次をすべて行います。
  - そのテストを含む日付付きの記録を、実行した日付の名前の新しいファイルとして取り直します。
  - 対応付けを見直します。日付、レビュー者、`inputs_sha256`、根拠の行です。
  - 集合としての証拠が変わったら `tools/behavior_coverage.py --update --write-baseline --reason "..."` を流します。
  - `tools/requirement_matching.py --update` を流します。
- **stderr の正規表現:** 実際の実行のメッセージ全体で、テストに要るオプションの有無の両方を試します。語がテスト名やモジュール名に合ってしまうことがあります。

### ローカルの資料

- `../kirimasim-tests-work/kirimasim-main-883908ce-20261212/build/release/src/driver/kirimasim`: kirimasim 0.6.1 `883908cef85f` です。`--negative-timing-checks=on` で初めて流したビルドです。
- `../kirimasim-tests-work/kirimasim-683c3126-rebuild-20261212/build/release/src/driver/kirimasim`: ランナーの変更の後に流し直すのに使った `683c3126d60d` の再ビルドです。

## 2026-12-11 — program/interface の VPI 検証

所有者の指示により [#135](https://github.com/kurochan001/kirimasim-tests/issues/135) と [#136](https://github.com/kurochan001/kirimasim-tests/issues/136) を実装し、[#137](https://github.com/kurochan001/kirimasim-tests/issues/137) の規格団体への正式提出は将来課題として保留します。新たな指示なしに IEEE／Accellera への連絡や Mantis への起票を行わないでください。実装は main に push 済みの [`7850faa3`](https://github.com/kurochan001/kirimasim-tests/commit/7850faa37f7562281d2752f1292a1e0cf730fb5a) です。この引き継ぎの記録時点では [Check](https://github.com/kurochan001/kirimasim-tests/actions/runs/48734891334) が実行中です。新規プローブの実機結果と新 Nightly の結果はまだ確認していません。

### 実装内容

- 元の scalar/array 関係図テスト2本と期待値を維持します。未解決の解釈台帳に解釈専用の集計方針と独立した対照プローブを追加しました。D は関係図に沿った完全一致の観測、O は実体の所有関係に沿った完全一致の観測です。どちらも規格上の合格とはしません。誤った HDL 値・所有関係・クラッシュ・時間切れ・その他の予期しない出力は異常として残し、未対応を合格にしません。
- [`tests/ch37/program_vpi/scalar.sv`](tests/ch37/program_vpi/scalar.sv)、[`array.sv`](tests/ch37/program_vpi/array.sv)、期待値と[共有Cプローブ](tests/ch37/program_vpi/probe.c)を追加しました。program の名前付き Port／IODecl、interface-port の型、LowConn／Expr → RefObj → Actual、`vpi_compare_objects` による同一性、共有実体と別実体の区別、実体の module 所有、配列要素を独立に確認します。HDL 値で実体とデコイを区別し、program の最後の initial が終了する前に観測します。既存の直接インスタンス化の拒否テストと実体所有のテストは変更していません。
- [`tools/program_vpi_scope.py`](tools/program_vpi_scope.py)、`results_history.py`、`suite_progress.py` で、従来の履歴・一致率と別に適用可能な規格適合テストの一致率を日英レポートと README SVG に出します。新しい分母は指定の解釈専用2件と他ツール固有の Icarus `$simtime()` を適用対象外とし、独立プローブ2件を含めます。規格機能の未対応は分母に残し、欠測があれば率は表示しません。要求カバレッジとは別の指標です。他の未解決の解釈と §37.9 の4要求は変更しません。
- 独立プローブは現時点で `test_*.sv` の自動収集対象外に置き、Nightly の専用チェッカーから明示的に実行します。既存のカタログ・汎用ランナーのハッシュ・保存済みの証跡を壊さず、未レビューの要求対応付けを追加しないためです。従来のスイート総数は 23,130 本のままです。自動収集対象への昇格は所有者の集計方針に沿い、必要な生成物と指紋をすべて更新したうえで行います。未実行のテストを要求確認済みにしないでください。

### 次に行うこと（#135／#136 をクローズする前に必要）

1. main の現在のコミットと最新 Check を確認します。`python3 -m unittest discover -s tools -p 'test_program_vpi_scope.py' -v` と全 Check を実行し、VPI のセレクターを IEEE 1800-2023 の公開規格の定義と照合します。特定ツールの挙動だけを規範とはしません。
3. 次の全 Nightly でシミュレータ別証跡、D/O/異常/未対応/欠測、独立した規格適合検証、従来の件数と新しい日英の一致率を確かめます。SVG の妥当性と視認性、欠測の維持、古い履歴の不変も確認します。対応するシミュレータでは失敗したチェック名を確認し、共有／別実体・配列要素の正常／異常対照を実測してください。別ビルドの証跡や古い実行結果を混ぜません。
4. 独立プローブが確認する正確な要求 ID をレビューした後に対応付けます。§37.9 の4要求は未解決のままです。#135／#136 に実測記録・CI/Nightly リンクを追加し、受入条件を満たしてからクローズします。シミュレータの不具合 Issue は、独立した規格上の違反を固定ビルドで再現できた場合に限り発行します。program 内の列挙が空であることだけでは起票しません。商用シミュレータとの比較は任意で、ここでは未実測です。

以下は12月6日時点の既存の引き継ぎを履歴として保持したものです。

## 作業の再開

このリポジトリのルートを Codex で開き、`CODEX-HANDOFF.ja.md` の「次に行うこと」から再開します。

- 12月6日時点の基点は、サイクル遅延と同期ドライブのクロスモデルを加え、kirimasim のランナーで負のタイミングのテストを未対応とし、2本のテストを直したコミットです。再開時は `git status --short --branch` と `git log -1 --oneline` で現在のコミットを確認します。未追跡の `coverage.dat` はコミット対象から外します。
- 継続方針は、仕様の境界や組み合わせを狙った回帰テストを、通常系の対照と一緒に追加することです。再現したシミュレータの不具合はシミュレータ側へ、テスト・期待値・ランナーの問題は kirimasim-tests へ報告します。[前回の引き継ぎ](CLAUDE-HANDOFF.ja.md)

## 現在の状態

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
- 単体テスト 1,942 件はローカルで成功しました。うち 89 件は、その実行で外部のシミュレータを設定していなかったためスキップされました。`tools/test_nightly_diagnostics.py` は、負のサイクル遅延のエラーを 28 行目に求め、新しい文言も確かめるようにしました。前回の Check では、Icarus Verilog 13.0 で比較対象の 10,574 本がすべて一致しました。新しいクロスの 31 件が持つのは `verilator@5.054` だけです。
- 12月6日に `9bf0dd389` で手動実行した Nightly [47537912140](https://github.com/kurochan001/kirimasim-tests/actions/runs/47537912140) は、全ジョブ成功しました。

## 2026-12-06 に行ったこと

- **kirimasim `683c3126d60d`:** `../kirimasim-tests-work/kirimasim-main-683c3126-20261206` に新しく clone してビルドしました（slang のピン `1340a98f4` は変わらず）。全件とクロス選択を流し、未対応から不一致に変わった 27 本を `out/kirimasim-683c3126-20261206/TRIAGE.md` で仕分けました。所有者は4つの提案をすべて承認しました。kirimasim #200・#201 の起票、ランナーでの負のタイミングのテストの除外、2本のテストの推奨案での修正、サイクル遅延のモデルの追加です。
- **ランナー:** `tools/run_kirimasim.py` は、`:negative_timing: enabled` のテストを実行する前に未対応と返します（単体テストは `tools/test_runner_selection.py`）。ランナーのハッシュが変わったので、要求に対応付けたテストのうちランナーが選ぶ 7,179 本を実行し直しました。[`kirimasim-mapped-witnesses-683c3126-20261206.json`](coverage/results/kirimasim-mapped-witnesses-683c3126-20261206.json)（一致 5,441、未対応 1,587、不一致 150、既知 1）です。変更前の実行と比べて違うのは、対応付けのある負のタイミングのテスト 14 本（不一致から未対応）と、直した 2 本（不一致から一致）だけです。クロス選択も実行し直しました。
- **文書の見直し:** README の進捗図を12月6日の Nightly（各シミュレータ 22,827 本）と要求カバレッジ 100.00%／91.71% に更新し、formal テストの本数を 272 にしました。Nightly の説明、章間表の説明、FAQ、手法の文書も今の数値にし、古い2つの引き継ぎからここへ案内しました。slang の参照を kirimasim の固定版 `1340a98f` で実行し直しました（[記録](coverage/slang/slang-1340a98f-20261206.json)、[概要](docs/slang-reference.md#results-of-2026-12-06)）。新しい結果はまだ仕分けていません。

それより前の作業は[履歴](docs/history.ja.md)と、このファイルの Git の履歴にあります。

## 次に行うこと

2. **kirimasim の次の `main` で確かめる。**
   - 12月6日と同じく別の場所にビルドし、全件とクロス選択を流します。
   - kirimasim #190〜#196、#200、#201 は各 Issue のテストで、#149、#186、#188、#132、#147 は修正されたら対応するテストで確かめます。
   - [実装待ちの一覧](docs/cross-verification-followup.md#models-waiting-for-kirimasim)に残る4件のプローブを再実行します。
3. **回帰テストの追加を続ける。** 確認が足りない境界と、それに合う正常対照を選びます。12月2日は次の2つの軸で境界を探しました。
   - **宣言の場所:** パッケージ、$unit、クラス（static とインスタンス）、インターフェース、program
   - **値の種類:** キュー、動的配列、連想配列、構造体、文字列、real

## 未決の判断

- **slang の Issue の下書き:** 非正規化数のリテラルに誤った警告が出て、Debug ビルドでは内部エラーになります。利用者の slang の Issue（#2159）と、順番待ちのストリーミングの Issue が片づくまで保留です。

## 作業の手順と注意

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
- `../kirimasim-tests-work/kirimasim-main-d9d77154-20261204/build/release/src/driver/kirimasim`: 12月4日の全件実行に使ったバイナリです。新しい版で再確認するときは `kirimasim --version` を記録し、別の出力先に保存します。
- `../kirimasim-tests-work/` の `dumpvars-vif-125-126-20261204`、`finish-diagnostic-123-20261204`、`portable-oracles-97-104-20261204` の3つのワークツリーは、内容が `main` に入っています（最後のものは `3954447b3` にまとめて反映）。削除してかまいません。
- `../kirimasim-tests-work/tools-20261202/`: 補助スクリプト
  - `missing_translations.py`: 足りない訳を一覧にする
  - `add_translation.py`: 訳を辞書に足す
  - `all_rows.py`: クロスモデルの全合法行を流す（`-j` で各ランナーの並列数を指定、既定は 8）
- `../kirimasim-tests-work/slang-issue-subnormal-20261201/`: slang の Issue の下書きとパッチ
