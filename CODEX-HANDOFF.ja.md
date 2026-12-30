# Codex への引き継ぎ

[English](CODEX-HANDOFF.md) / [日本語](CODEX-HANDOFF.ja.md)

## 現在の引き継ぎ（2026-12-30）

[README](README.ja.md)、[実行・変更のリファレンス](docs/suite-reference.ja.md)、[12月30日の履歴](docs/history.ja.md#2026-12-30)から再開してください。以下の古い引き継ぎの実行状況と作業一覧は各時点の記録です。[所有者の決まりごと](#所有者の決まりごと)は引き続き適用します。

- `main` の [0adf0549b](https://github.com/kurochan001/kirimasim-tests/commit/0adf0549b9af596b8d394f77253c6059410346a5) には23,223本を収録しています。VCDの読み取りとPLAの入力を強化し、6本に Icarus 13.0 の実行記録を追加しました。対応付けたテストを再実行した後の[要求集計](docs/behavior-coverage-summary.md)では12,332件のうち11,349件に合格の記録があります。
- [章間表](docs/chapter-cross-matrix.md#execution-policy)は kirimasim `b6266ce0efea` の選択全件の実行を使い、4,583件すべてが一致しました。全件実行を比べるときは [results ブランチ](https://github.com/kurochan001/kirimasim-tests/tree/results)のスイートの版を確認してください。
- [#130](https://github.com/kurochan001/kirimasim-tests/issues/130) は WCP と CDSP の連携が対象です。[#131](https://github.com/kurochan001/kirimasim-tests/issues/131) は Surfer への報告前に所有者のレビューが必要です。[#137](https://github.com/kurochan001/kirimasim-tests/issues/137) は将来の規格確認用として残し、外部への問い合わせは行いません。

## 2026-12-19〜20 — C コードのテスト、Nightly の Lyra、Ghost の差

Claude Code が `b199412ec` の後から main の `dd3aacc44` まで作業しました。コミットはすべて push 済みで、Check はどれも成功しています。この節と英語版は、書いた時点では未コミットです。公開できない情報（非公開 Issue の一覧、Ghost のビルドと実行方法、ローカルパス）は、リポジトリの外の `../kirimasim-tests-work/handoff-20261220/HANDOFF-PRIVATE.md` にあります。**作業の前に必ず読んでください。**

### 行ったこと

- **kirimasim で C コードを実行**（`073df3790`）: ランナーが、C コードを伴う 1,306 本をビルドして実行するようになりました。以前は実行せずに未対応と数えていました。保存済みの記録は kirimasim `9559fb63b20e` で取り直しました。足りないヘッダの名前は kirimasim [#283](https://github.com/kurochan001/kirimasim/issues/283) です。
- **63 本の原因調査**（`c4e6f66d7`）: C コードをビルドできるのに結果が合わない 63 本を調べました。57 本は、開いている Issue の未実装機能です。新しい原因は kirimasim [#286](https://github.com/kurochan001/kirimasim/issues/286)、[#287](https://github.com/kurochan001/kirimasim/issues/287)、[#288](https://github.com/kurochan001/kirimasim/issues/288) として起票しました。ch35 の 2 本は、読み方が割れるため[台帳](docs/interpretation-splits.md)に加えました。
- **Nightly [50405477718](https://github.com/kurochan001/kirimasim-tests/actions/runs/50405477718)**（12月19日、`c4e6f66d7`）: `lyra-build` だけが失敗しました。ランナーに届いた `uvm-1.2.tar.gz` のチェックサムが違っていたためで、12月16日も同じ原因でした。kirimasim は一致 19,698・不一致 733・未対応 2,431・既知の差 1 で、ローカルの実行と全テストで同じです。
- **Lyra の取得の取り直し**（`dd3aacc44`）: `lyra-build` は、`bazelisk build --nobuild` でソースを先に取得し、5 回まで試してから 1 回だけビルドします。小さな Bazel プロジェクトでは確かめましたが、**実際の Lyra ではまだ動いていません。**
- **Ghost の差**: 非公開リポジトリに 4 件を起票しました（#4212、#4213、#4441、#4442）。前の 2 件は修正済みです。

### 現在の状態（2026-12-20 09:35 JST）

- 実行中の Nightly は [50546960610](https://github.com/kurochan001/kirimasim-tests/actions/runs/50546960610)（`dd3aacc44`）です。icarus・verilator・ghost は終わり、kirimasim・lyra-build・xezim-build は順番待ちです。
  - Icarus と Verilator は、前回と全テストで同じ結果です。
  - Ghost は不一致が 7 本から 11 本に増えました。下の「次に行うこと」の 2 を見てください。
- 日次ベンチマーク [50551174471](https://github.com/kurochan001/kirimasim-tests/actions/runs/50551174471) は計測中です。前回の [50412417997](https://github.com/kurochan001/kirimasim-tests/actions/runs/50412417997) は 25 件中 19 件目で取り消され、`infrastructure_failed` と記録されました。誰が取り消したかは分かっていません。
- kirimasim の `main` は `18b858aad742` です。#286 と #287 はクローズ、#283 と #288 は開いています。
- このリポジトリで開いている Issue は #130、#131、#137 です。どれも外部の動きか所有者の判断を待っています。

### 次に行うこと

1. **Nightly 50546960610 の結果を確かめる。**
   - **Lyra:** `lyra-build` の「Download the sources of Lyra」と「Build Lyra」が通り、4 つの分割と統合の結果がそろうか。取り直しが起きると、ログに `Bazel could not prepare Lyra; trying again` と出ます。
   - **kirimasim:** 前回の 19,698／733／2,431 と比べます。#286 と #287 の修正で、関係するテストが通るようになるか（配列要素への `force`、ハンドルの `==?`）。
   - **publish と日次ベンチマーク:** 最後まで終わるか。
2. **Ghost の後退 4 件を報告する準備をする。** テストは 11 月 14 日から変わっておらず、Ghost の古いビルドでは 4 本とも通り、新しいビルドでは 4 本とも落ちることをローカルで確かめました。最小の再現例と下書きを作り、**所有者に見せてから**非公開リポジトリに起票します。
   - `ch18/test_disable_soft_size_inline_queue`: `disable soft` の後の `q.size()` が、期待の 2・3 ではなく 5・4 になる。
   - `ch6/test_nettype_unpacked_union_struct_array_data`: 共用体の配列の解決結果が、期待の 0.75・4.00 ではなく 0.25・1.00 になる。
   - `ch6/test_user_nettype_resolution_forms`: shortreal の配列の行が `0.75 3.00` ではなく 0 の配列で表示される。
   - `ch9/test_process_control_wait_disable_parentage`: 最後の `20 p2 child done` が出ない。
3. **完了：Ghost の記録の取り直しを待っていたテストの修正。** 編集すると、Ghost の合格を根拠にした要求の証拠が古くなります。そのため、直したテストだけの記録を同時に取り、失われた証拠はありません。
   - `ch35/test_dpi_open_array_pointer_and_size_distinguish_native_and_packed`、`ch37/test_vpi_property_instance_links` と ch38 の 3 本は、12 月 26 日に直しました（[履歴](docs/history.ja.md)、[記録](coverage/results/test-fixes-20261226-ghost.json)）。
   - `ch37/test_vpi_variable_driver_load_arrays` は、12 月 23 日に直しました（[記録](coverage/results/test-fix-20261223-ghost.json)）。`../kirimasim-tests-work/` にある以前のパッチは、もう当てないでください。
   - 同じ機会を待っているほかの項目（条文の引用の追加など）は、[履歴](docs/history.ja.md)と過去の引き継ぎで確かめます。
4. **kirimasim の修正を追う。** #283、#288 と #265〜#274 が直ったら、`main` をビルドして C コードのテストを流し直します。保存済みの記録を取り直す時期は、所有者に確認します。
5. **12 月 23 日に追加したテスト 4 本は、非公開の Issue #4513 が直るまで Ghost で落ちます。** `ch16/test_inferred_disable_property_operand` と `ch17/test_checker_inferred_{clock_in_procedure,disable_in_procedure,disable_operand}` です。Nightly には Ghost の不一致として出ます。直ったら流し直し、記録を新しいファイルに保存します。

### 所有者の決まりごと

- コミットと push は、頼まれたときだけ行います。承認は 1 回分の変更にだけ有効です。push の前に fetch し、必要なら rebase します。
- Issue は、本文を所有者に見せて承認を得てから発行します。発行した後の追加コメントも、頼まれたときだけです。
- Ghost の本当の名前と、市販シミュレータの出力は、公開のファイル・コミット・Issue に書きません。
- Icarus、Verilator、Xezim、Lyra、slang の上流には起票せず、[差の記録](docs/simulator-differences.ja.md)に書きます。IEEE と Accellera にも連絡しません（#137）。
- 保存済みの証拠を古くするテストの修正は、所有者が決めます。規格違反のテストの `file:line:` の規則は緩めません。
- ランナーを変えると、保存済みの記録がすべて古くなります。`tools/suite_results.py` は編集しません。`tools/run_kirimasim.py` を変えたら、要求に対応付けたテストとクロスのテストを流し直します。
- 変更の種類ごとの更新の順番と検査は、[スイートの変更手順](docs/changing-the-suite.ja.md)にあります。
- 日付のある記録は README ではなく `docs/history.md` と `docs/history.ja.md` に書きます。文書は日英の両方を直し、`tools/documentation_languages.py --record` と `--update` を流します。
- 未追跡の 63 ファイル（`coverage.dat`、`tests/*.sdf` など）は、以前からあるものです。コミットも削除もしません。

### 得た注意点

- **新しい不一致を見たら、まずテストの変更を疑う:** `git diff <前回のスイート> <今回のスイート> -- tests` を見ます。12月19日の Ghost の ch19 と ch38 は、`b199412ec` でテストが厳しくなって見つかった差でした。
- **Ghost をビルドするとき:** 構文解析器の版が足りなくても、警告だけでビルドが通ります。必要な版を先に確かめます。
- **VPI の再現例:** 起動ルーチン（`vlog_startup_routines`）から登録できるコールバックは、36.10.2 にある種類だけです。時刻のコールバックは `cbStartOfSimulation` の中で登録します。
- **テストや coverage の編集と単体テスト:** 同時に行いません。

## 2026-12-12〜13 — Xezim、kirimasim の準備の除外、負のタイミングチェック

Claude Code が main の `875355f57` から `ddb90754d` まで作業し、そのあとにこの引き継ぎを書きました。コミットはすべて push 済みで、`9732ccaf4` 以降の Check はすべて成功しています。12月11日の #135・#136 の作業は進めていません。下の12月11日の節の「次に行うこと」は今も有効です。

### 行ったこと

- **Xezim**（`ec1a98d14`）: Rust で書かれ、独自のフロントエンドを持つオープンソースのシミュレータ [Xezim](https://github.com/aionhw/xezim) を比較対象に加えました（`tools/run_xezim.py`）。Lyra と同じく要求カバレッジと機能間クロスに数え、Nightly は実行ごとに最新の `main` をビルドします。Xezim の上流には何も起票しません。
- **進捗図**（`9732ccaf4`）: 各シミュレータの行に版・コミット・結果の時刻を出し、行の間に区切り線を入れました。`d7299b087` では、レビュー用ツールの `--results` が `latest/` ディレクトリそのものであることを説明に書きました。
- **Nightly [48961672846](https://github.com/kurochan001/kirimasim-tests/actions/runs/48961672846)**（12月12日、`d7299b087`）: publish を含む全ジョブが成功しました。一致したテストの数は次のとおりです。
  - Icarus 12,494、Verilator 11,803、Lyra 19,687、Ghost 22,853
  - kirimasim 0.6.1 `29098508a262` は 18,906 です（不一致 238。下の2つの変更より前のランナーで実行）。
  - Xezim 0.11.7 `22a8ad2f6ca8` は初回で 16,835 です（不一致 5,994、未対応 29）。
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
- **証跡:**
  - **ランナーを変えるたびに:** 要求に対応付けたテスト 7,179 本と機能間クロスのテスト 4,583 本を、`683c3126d60d` で実行し直しました（[対応付けたテスト](coverage/results/kirimasim-mapped-witnesses-683c3126-20261212-negative-timing.json)、[クロスのテスト](coverage/interaction-results/full-20261212-kirimasim-683c3126-negative-timing.json)）。
  - **負のタイミングの記録:** [Ghost](coverage/results/ghost-negative-timing-qualified-20261213.json) は 20 本すべてに一致します。[kirimasim の記録](coverage/results/kirimasim-negative-timing-883908ce-20261213.json)は、上の `883908cef85f` の結果です。
  - **カバレッジ:** 要求カバレッジは変わっていません。設計で 100.00%、実行で確認できたものが 91.71%、Ghost を除くと 52.38% です。
  - **単体テスト:** ローカルで 1,979 件すべて成功しました（うち 89 件はスキップ）。

### 次に行うこと

1. **次の Nightly を確かめる。** 準備の除外と負のタイミングのオプションを含む最初の Nightly です。
   - **kirimasim:** 21 本が不一致から未対応に移るはずです。ビルドが確認を通れば、負のタイミングのテストは `883908cef85f` と同じく、一致 13・未対応 4・不一致 2（#234、#235）になるはずです。
   - **Ghost:** 20 本すべての一致が続くはずです。
   - **Xezim:** 2回目の結果を見ます。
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
- `out/issue-continuation-20261204/candidate-simulator` と `candidate-negative-profile.json`: 負のタイミングの記録に使った Ghost のビルド（`d6a13b60`）とプロファイルです（非公開）。

## 2026-12-11 — program/interface の VPI 検証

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
