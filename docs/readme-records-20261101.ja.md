<a id="archived-readme-records-2026-10-25-to-2026-11-01"></a>

# READMEから移した記録：2026-10-25〜2026-11-01

[English](readme-records-20261101.md)

以下の生成器表は、整理前にREADMEで手動管理していた表の保存です。
現在の全生成器と件数は[自動生成カタログ](generators.ja.md)を参照してください。

2026-11-01にREADMEから移した記録です。本数・版・観測結果は各実行時点の値です。
現在のスイートは[README](../README.ja.md)を参照してください。

<a id="simulation-speed"></a>

## シミュレーション速度

| 設計 | `+n=` | kirimasim | Icarus Verilog 14.0 devel | Verilator 5.053 devel | Lyra（LLVMバックエンド） |
| --- | :---: | :---: | :---: | :---: | :---: |
| `comb_chain` | 3,000,000 | 9.249 s | 9.796 s | 0.223 s | 2.878 s |
| `nba_shift` | 1,000,000 | 25.486 s | 26.585 s | 0.196 s | 5.900 s |
| `proc_wait` | 1,000,000 | 6.786 s | 5.688 s | 2.283 s | 6.164 s |
| `fork_join` | 4,000,000 | 4.837 s | 5.023 s | 1.190 s | 4.860 s |
| `wide_arith` | 1,500,000 | 4.944 s | 2.036 s | 0.086 s | 0.380 s |
| `mem_rw` | 4,000,000 | 4.937 s | 3.645 s | 0.696 s | 2.705 s |
| `func_call` | 1,500,000 | 4.917 s | 7.511 s | 0.005 s | 0.395 s |
| `string_fmt` | 500,000 | 5.003 s | 8.080 s | 0.135 s | 0.279 s |
| `dyn_queue` | 4,000,000 | 4.112 s | 6.686 s | 0.083 s | 0.412 s |
| `gate_udp` | 400,000 | 5.378 s | 3.517 s | 0.046 s | 未対応 |
| `casez_struct` | 5,000,000 | 3.976 s | 4.117 s | 0.018 s | 0.466 s |

`*` `wide_arith` はフルカウント、それ以外は縮小カウントからの外挿値です。

- kirimasimは`b66834254c65`、Icarus Verilogは14.0 develの`2b8d42dc088f`、
  Verilatorは5.053 develの`1838b6ed035c`、Lyraは`63922502ff0a`です。
  Lyraは`bazel build -c opt`でビルドしました。ベンチマークはこれらのコミットでの測定で、
  Nightlyは毎回上流の最新コミットを取得します。Lyra列はLLVMバックエンド、`-O 0`での測定です。
  当該測定では`--backend`省略時にC++バックエンドを使用し、この設計群ではLLVMより3.3〜67倍遅くなりました。
  その時間も下記のベンチマーク詳細にあります。測定できたすべての実行で結果は期待どおりでした。
  LyraはゲートとUDPが未対応なので、`gate_udp`の実行プログラムは生成していません。
  時間には設計のビルド（VerilatorのC++、Lyraのプログラム）は含めません。
- 最初の4設計は、`always_comb`の連鎖、ノンブロッキング代入、待機プロセス、`fork`/`join`を使います。
  残り7設計は、256ビット演算（`wide_arith`）、1024ワードメモリ（`mem_rw`）、
  タスク・再帰関数呼び出し（`func_call`）、`$sformatf`（`string_fmt`）、
  キュー・動的配列（`dyn_queue`）、ゲート・UDP（`gate_udp`）、
  パック構造体への`casez`（`casez_struct`）です。
- kirimasimはIcarus Verilogに比べ、`proc_wait`、`wide_arith`（2.4倍）、`mem_rw`、`gate_udp`で遅く、
  `func_call`、`string_fmt`、`dyn_queue`で明確に速く、残り4設計では約6%以内でした。
  `dyn_queue`ではピークメモリが回数とともに増えます（4,000,000回で547 MiB）。
  以前の測定との比較は[履歴](history.ja.md)にあります。
- 1台のマシンの小さな設計は、実際の設計の速度を代表しません。ビルド時間、起動時間、メモリ、
  再現コマンドは[kirimasimのベンチマーク詳細](https://github.com/kurochan001/kirimasim/blob/main/docs/BENCHMARKS.md#development-versions-on-linux-wsl2-2026-10-25)を参照してください。

<a id="nightly-snapshot-2026-10-31"></a>

## Nightlyの保存結果：2026-10-31

**確認済みのNightly（2026-10-31）：** [Nightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/41141958886)は
5環境すべての実行と`publish`が成功しました。
[この回の公開結果](https://github.com/kurochan001/kirimasim-tests/blob/a587ba92e91e4fe2217710c7408614c6649d84e7/README.md)の生成時刻は11:16 JST（02:16 UTC）です。
対象はスイート[`73af6e95`](https://github.com/kurochan001/kirimasim-tests/commit/73af6e954828221c3c7447dd13cd3a271ae5bb55)（**9,203本**）、
Lyraは[`e13a017966a5`](https://github.com/hankhsu1996/lyra/commit/e13a017966a5)からビルドしました。
現在のスイートへの追加前の記録です。その後の公開実行は
[随時更新のレポート](https://github.com/kurochan001/kirimasim-tests/tree/results#readme)を確認してください。
期待結果に一致したテスト数／結果が記録されたテスト数は次のとおりです。

- Icarus Verilog：**5,701 / 8,935**
- Verilator：**5,265 / 8,935**
- kirimasim：**6,468 / 8,935**
- Lyra：**6,933 / 8,935**

不一致・既知の差異・未対応も分母に含みます。この回は5ランナーともformalの268本を除きます。
ワークフローの成功は全テストの一致を意味しません。SymbiYosysの検証結果は上記の別集計です。

<a id="cross-model-additions-and-handoff-records"></a>

## クロスモデルの追加と引き継ぎの記録

今回追加したイベント再結合のモデル（第6章×第15章）は、合法648通りから27件を選び、
全因子対138組・重点3因子69組・必須6件を保持します。タスクのinput/ref、待機登録の前後、
別名と複数待機者、起床するイベント領域を組み合わせます。全27件の構文・意味解析は通過しますが、
kirimasimはイベント値の操作が未対応です。固定Icarus 13.0とVerilator 5.052もビルド時に拒否し、
このモデルの実行で確認済みの合格は0件です。
[設計・確認範囲・証跡](interaction-verification.md#イベント変数の再結合と登録済み待機の保持)を参照してください。

mailboxとclassハンドルのモデルは、3,456通りの合法な組合せから36件を選び、
全因子対245組・重点3因子92組・必須9件を保持します。FIFO・peek/get・容量・nullと、
送受信ハンドルを通じた双方向の更新を確認します。kirimasimでは全36件がmailbox型未対応です。
固定Verilator 5.052は既知値12件中11件がseed 1・73の両方で一致し、合法なtypelessの1件を
ビルド時に拒否しました。4状態の24件は比較対象外です。
[設計・確認範囲・証跡](interaction-verification.md#mailboxのclassハンドルと別名経由の更新)を参照してください。

作業を引き継ぐ場合は、まず[2026-10-31のハンドオフ資料](codex-handoff-20261031.md)を
参照してください。リポジトリの状態、未着手のIssue、再開コマンドをまとめています。
クロスのモデル追加手順と検証済みの版は
[2026-10-30のハンドオフ資料](claude-code-handoff-20261030-cross-verification.md)にあります。
[Issue #40〜#44の照合記録](issues-40-44-review-20261031.md)には、引き継ぎ後の
テスト修正、固定版での実行結果、実装側に残る制限をまとめています。

[Issue #21の回帰取り込みレポート](p1-combination-regressions-20261030.md)と
[確認済みの照合台帳](../coverage/combination-gaps.json)には、既存テストの再利用と、
新規74件（イベント9件、NBA16件、複合型18件、I/O13件、ファイル監視18件）を記載しています。
このうち有限のクロスモデルへ登録するのはファイル監視の18件です。残る56件は機構の境界条件を
確認する回帰テストとして扱い、t-wayの達成率へ混ぜません。規格解釈の保留、
別のネイティブAPI試験で確認する範囲、保存した実行ごとの結果もレポートから確認できます。
`python3 tools/combination_gaps.py --check`で台帳とレポートの整合性を、
`python3 tools/combination_gaps.py --list-tests`で再利用分を含む回帰対象の全パスを確認します。
この整合性検査は、シミュレータの全件合格を要求するものではありません。

<a id="sva-verification-record-2026-10-29"></a>

## SVA検証記録：2026-10-29

参照評価器は45本のテスト出力を再現しました。フォーマル検証の再実行では、
全267ケースについて267件のBMC、44件の無制限PDR証明、267件のcoverが成功し、
意図的に誤らせたモデル5件で想定どおり反例を生成しました。

別の境界値検査では、111ケースすべてでBMCとPDRが成功しました。
対応付けの対象は28本のテストの91指令に含まれる127個のシーケンス部分式です。
二つのモデル集合には重複があり、異なるモデル数として足し合わせません。
これらのモデル数をスイート総数へ加算したり、oracleの分類を変更したりはしません。

両セットの保存済み証跡は2026-10-29に再生成し、現行ソースとの一致と必要ジョブの
整合性検査も成功しました。証跡と手順は[SVAガイド](sva-reference-formal-verification.md)と
[境界値検査の報告](sva-formal-expansion-20261026.md)を参照してください。

<a id="generator-descriptions-formerly-listed-in-the-readme"></a>

## READMEに掲載していた生成器の説明

以前の部分的な一覧を記録として残しています。現在の全件は[生成器カタログ](generators.ja.md)を参照してください。

| 生成器 | 章 | 変えるもの |
| --- | ---: | --- |
| `scheduling` | 4 | 書き込み（ブロッキング・ノンブロッキング・代入内遅延付きノンブロッキング・継続代入経由・`force`）、読み取り（同一プロセス・待機中の別プロセス・`$strobe`・`$monitor`）、場所（initial・always・タスク・関数・fork分岐・インターフェース・generateブロック）、遅延（なし・`#0`・`#1`）。規格が結果を決める組合せだけ |
| `interaction_nba` | 10 | 幅（1・32・33・64・65・129）、bit/logic、既知値/X/Z、スカラ/固定長アンパック配列、添字方向、initial/automaticタスク、遅延なし/遅延付きNBAの制約付き2因子網羅。指定した3因子群と境界ケースも保持し、値・添字の変更とタスク復帰前にNBAの値と代入先が確定することを確認 |
| `interaction_expr` | 11 | 両オペランドの幅と符号、代入先の幅、加減乗算。選択した51件で各4組の入力を使い、コンテキストによる拡張・桁上がり・切り捨てを確認 |
| `interaction_select` | 11 | パックベクタの幅と添字方向、`+:`/`-:`、選択幅と位置、bit/logic、既知値/X/Z。選択した36件で読み書きと非選択ビットの保持を確認 |
| `interaction_cond` | 11 | 両分岐の符号、条件0/1/X/Z、既知値・X/Zの分岐パターン、代入先の幅とbit/logic。選択した32件で分岐選択・ビットごとの結合・変換を確認 |
| `interaction_shift` | 11 | 演算子・シフト量・符号、元の幅と代入先幅、既知値/X/Z、bit/logic。選択した56件で幅の拡張、境界シフト、X/Z符号の複製、未知のシフト量を確認 |
| `interaction_compound` | 11 | 幅・状態型・符号、スカラ/配列要素/部分選択、3種の複合シフト、signedな8/65ビットのシフト量をクロス。40件で左辺の1回評価、全格納先と非選択ビット、読出し時の拡張を確認 |
| `interaction_inside` | 11 | 集合要素と左辺の幅・符号、集合要素のbit/logic、個別列挙/固定配列/動的配列/キュー、要素数とX/Zをクロス。46件で比較後の4状態OR、空集合、逆順リスト、結果の型変換を確認 |
| `interaction_range` | 11 | 端点と左辺の幅・符号、端点のbit/logic、閉区間/逆順/`$`端点/絶対・相対許容差、X/Z、値との混在をクロス。46件で比較時の型での端点の拡張、空の範囲、許容差の端点の入れ替えと切り捨て、範囲と値でのX/Zの違いを確認 |
| `interaction_case_inside` | 12 | ケース式と項目の幅・符号、項目のbit/logic、先頭項目（値/範囲/固定配列/リスト）、X/Z、修飾子なし/`unique0`、3番目の項目（変数/数える関数）をクロス。34件でXの比較を不一致として後続へ進むこと、項目の拡張、ケース式の1回評価、一致後の項目の評価を確認 |
| `interaction_cast` | 6 | 元の符号と値、サイズ・符号・型のキャスト、キャスト幅、後続加算、代入先の状態。選択した32件で中間変換と最終変換の違いを確認 |
| `interaction_task` | 13 | 幅・状態・値、input/output/inout/ref、スカラ/配列要素の実引数、遅延なし/遅延付き復帰。選択した36件でコピーイン・コピーアウト・参照先の即時更新・隣接要素の保持を確認 |
| `interaction_binding` | 13 | 幅・状態型・値、input/ref/const ref、固定配列/動的配列/キュー、呼出し後の添字変更。36件で元の要素への結合、inputの値コピー、参照のライブな読取り、双方向の更新、隣接要素の保持を確認 |
| `interaction_clocking` | 14 | 幅・状態型・値、local/interface/virtual modport、入力スキュー#1step/#0、エッジ方向、blocking/NBAをクロス。36件でエッジ前とObservedの値、状態変換、ライブ値、cb起床回数を確認 |
| `interaction_assertion` | 16 | 幅・状態型・値、式、エッジ、blocking/NBA、エッジ前/同時/後の更新、module/interface。36件でサンプルした式・値、pass/fail回数、Reactiveのライブ値と最終値を確認 |
| `interaction_wait` | 9 | 幅・状態型・値、動的配列/キュー、作成/拡大/縮小/削除/同サイズ置換、サイズ/要素/両条件、待機前の条件成立。36件で起床時刻・回数、無関係な変更、捕捉内容を確認 |
| `interaction_class_method` | 8 | 幅・状態型・値、派生ハンドル直呼び/基底ハンドル経由のvirtual/非virtual、関数/タスク、input/ref/const ref、再帰の深さ。36件でフレーム別コピー・プロパティ参照・A/B/Aの実体切替えを確認 |
| `interaction_return` | 13 | 幅・状態型・値、for/while/repeat、先頭/中間/末尾/該当なし、インスタンス内/package内の関数。36件で早期return・走査の副作用・到達しない文・共有状態の更新先を確認 |
| `interaction_loop_nba` | 10 | 幅・状態型・値、for/while/repeat、反復2/3/5回、スカラ/同一要素/巡回する要素、blocking/NBA、module/interface。36件で値の依存・予約順序・インスタンス別の状態を確認 |
| `interaction_process` | 9 | 幅・状態型・値、comb/latch、直接読取り/関数、module/interface、0/1/X/Zのイネーブル、無効時の既定値/保持。36件で暗黙の感度・時刻0の起動・保持・無関係な変更と各インスタンスの独立性を確認 |
| `interaction_generate` | 27 | 幅・状態型・値、ワイルドカードimport/明示修飾、局所の同名型・定数、入れ子、if/case generate。36件で階層パス・型幅・genvar定数・生成要素ごとの連続代入を確認 |
| `interaction_default` | 13 | 幅・状態型・値、module/interface、変数/関数の既定値、省略・空・名前付き・明示指定の5形式。36件で宣言元のスコープ・呼出し時の値・仮引数の結合・既定値の評価回数を確認 |
| `interaction_event_task` | 15 | module/interface/packageのイベント、input/ref、直接/タスク経由の通常/NBAトリガ、待機者1/2/3、起床順・早い/遅い待機。13件で同期対象・全待機者の起床・再待機・Active/NBAの値を確認 |
| `interaction_delay` | 10 | スカラ・2/32/33/64/65/129ビットのベクタ、bit/logic、既知値/X/Z、1/2/3遅延、短い/長いパルス、直接/反転。63件で遅延選択・予約取消し・値・遷移時刻と回数を確認 |
| `interaction_import` | 23 | 幅・サンプル型・値、wildcard/明示import、局所の同名宣言、.*・.name・名前付き・修飾名・定数の接続。39件で接続先・既定値・ライブ値への追従・スコープの独立性を確認 |
| `interaction_memfile` | 21 | 幅・元/読込み先のbit/logic、通常/列挙型、既知値/X/Z、bin/hex、全/部分/単一範囲、宣言方向・読込み方向。36件で保存値・独立入力・範囲外保持・上書き・コメント中の@の扱いを確認 |
| `interaction_program` | 24 | 自然終了/直接・タスク内の$exit、initial数、遅延/イベント/条件待ち、子/孫、待機前の進捗、join_none/join_any、別programの寿命。18件で取消し・対照の起床・暗黙終了を確認 |
| `interaction_nettype` | 22 | 既定net型6種類、1〜129ビット、ANSI/非ANSI、vectorの暗黙型/明示wire、2値/4値の入力、指示の戻し方2種類。40件で解決後の値・scalar/vectorの幅・定義時の適用範囲を確認 |
| `interaction_ifgenerate` | 27 | 生成要素ごとのinterface幅、要素数1/2/3、if/caseの分岐、whole/modport接続、bit/logic・既知値/X/Z。36件で選択側・対照側の識別、変換順、幅、readerの接続先を確認 |
| `interaction_reactive` | 24 | 幅・bit/logic・入力値、moduleのNBA段数、sourceのblocking/NBA更新、programの連続/blocking/NBA出力と反転。36件で完了前後の値・予約回数・採取文脈・NBA予約直後の旧値を確認 |
| `interaction_struct` | 7 | メンバ順序、全体とメンバの符号、幅・状態・値、メンバ/全体の書き込み、ブロッキング/NBA。選択した36件でタグの保持、配置、独立した符号拡張を確認 |
| `interaction_case` | 12 | セレクタと項目の幅・符号、case/casez/casex、X/Zと項目パターン。選択した36件で完全一致・ワイルドカード・重複項目の優先・フォールバック分岐を確認 |
| `interaction_port` | 23 | 元の幅・符号・値、input/output、接続先幅、名前/位置指定、ANSI/非ANSI、サンプル型。選択した36件で階層を通過する値と最終サンプル変換を確認 |
| `interaction_array` | 7 | 同じ要素型の配列について、幅・符号・状態型、コピー元/先の添字方向、値、全体/スライス代入をクロス。36件で宣言順の対応、コピー後の独立性、非選択要素の保持を確認 |
| `interaction_query` | 20 | 幅・状態型・引数の形・値と位置・countbitsの制御集合をクロス。60件でビット集計、one-hot/未知値の判定、制御ビットの重複除去を確認 |
| `interaction_stream` | 11 | 幅・方向・スライス幅・タグ・pack/unpack・格納先の状態型・値をクロス。36件で端数ブロックとunpackの逆変換を確認 |
| `interaction_compare` | 11 | 両オペランドの幅・符号、10種の比較演算子、既知値/X/Zをクロス。100件で拡張、右辺だけのワイルドカード、1ビットの比較結果を広いlogic/bitへ代入する変換を確認 |
| `interaction_method` | 7 | 要素の幅・状態型・符号、固定長配列/動的配列/キュー、5種の集計、変換方法4種をクロス。72件で集計前の型変換、オーバーフロー、戻り値の拡張を確認 |
| `interaction_index` | 11 | 幅、添字範囲の始点・向き、bit/logic、インデックスの符号と値、書き込み値をクロス。44件で可変ビット選択の読み書き、無効アクセスの既定値、非選択ビットの保持を確認 |
| `interaction_queue` | 7 | 要素の幅・状態型・符号、容量、初期サイズ、6種の操作、値をクロス。48件で要素順、容量超過時の警告と破棄、空キューの既定値、コピー後の独立性を確認 |
| `interaction_queue_ref` | 7 | 幅・状態型・容量・保持する位置・10種の操作・既知値/X/Zの書込みをクロス。60件で移動後の要素の同一性、削除・全体代入後の参照の分離、2回の書込み、値コピーの独立性を確認 |
| `interaction_divide` | 11 | 両オペランドの幅・符号、代入先の幅・状態型、除算/剰余、ゼロ/X/Zをクロス。72件で商の0方向への丸め、剰余の符号、演算前の拡張と演算後の変換を確認 |
| `interaction_resize` | 7 | 要素の幅・状態型・符号・値、変更前後のサイズ、別配列コピー/自己リサイズ/初期化式なしの再生成をクロス。38件で先頭要素の保持、型別既定値、切り詰め、コピーの独立性を確認 |
| `interaction_concat` | 11 | 連結全体と分割位置・右辺の幅、右辺と各項の符号、bit/logicの混在、ブロッキング/NBA、既知値/X/Zをクロス。72件で分割前の幅変換、各項の状態変換、値の確定、各項と連結の符号の違いを確認 |
| `interaction_logic` | 11 | 幅、入力と結果の状態型、式の形、値と位置をクロス。70件それぞれで6種のリダクションと論理否定を実行し、支配値、状態変換の順序、unsignedの1ビット結果の拡張を確認 |
| `interaction_shortcircuit` | 11 | 左右の幅・状態型・真偽値の分類、結果の状態型をクロス。92件それぞれで4種の二項論理演算を実行し、呼出し回数、独立した副作用、X/Zの真偽変換、状態変換の順序を確認 |
| `interaction_edge` | 9 | 幅・状態型、イベント式、変更位置、遷移前後の値、ブロッキング/NBAをクロス。64件それぞれで背景0/1を使い、初期設定が収束した後の3種のイベント回数を確認 |
| `interaction_iff` | 9 | イベントORの表記、信号/名前付き/混在の発火元、エッジ、条件を付ける項、既知値/X/Z/混在条件、ブロッキング/NBA。27件で項ごとの条件判定、条件だけの変化による起床の抑止、名前付きイベントの再発火を確認 |
| `combination_events` | 6, 9, 15 | 境界条件9件。自動変数のeventの寿命、戻り値・条件式で選択したevent、計算したイベント制御、`iff`、遅延トリガ、名前付きforkの終了処理を確認 |
| `combination_nba` | 10, 13 | 境界条件16件。`ref static`経由の遅延・イベント制御付きNBA、値と添字の確定、文字列の文字要素、配列スライスのコピーアウトを確認 |
| `combination_aggregates` | 6, 11, 13 | 境界条件18件。アンパック構造体の参照渡しと寿命、配列のinputコピー、ネストしたパック選択、文字列やネストした代入先へのストリーミングを確認 |
| `combination_io` | 9, 10, 21 | 境界条件13件。`$fread`の格納先とバイト順、キュー・動的配列の暗黙感度、SV内で読み戻したVCDの内容を確認 |
| `combination_monitors` | 21 | `heap_file_monitor_context@1`の18件。登録元の記述位置×キュー/動的配列×MCD/FDをクロスし、ファイルの読み戻しでPostponedの最終値、選択添字、サイズ、コンテナ置換、`$monitoroff`との非干渉、close後の出力停止を確認 |
| `width_sign` | 11 | 63〜1000ビットの符号付き・符号なしのオペランドと代入先。11.6〜11.8が結果の幅と符号を決める演算子 |
| `xz_propagation` | 11 | 11.4でx/zの規則が定まる各演算子について、x/zを含むオペランド |
| `strength` | 28 | 異なる強度と値を持つ二つのドライバ。wire・tri・wand・triand・wor・trior・tri0・tri1とbufifゲートを通し、`%v`で表示 |
| `wide_paths` | 6, 7, 11, 13 | 63・64・65・127・128・129・200ビット、2値・4値、64ビットより上のx/z、符号の有無。広い・狭い・2値の代入先、パック配列の部分選択・スライスと書き込み、連結・反復連結、幅を超えるシフト、比較、x条件の`?:`、`$bits`、関数結果、タスク入力、output・ref引数。`%h`・`%b`・`%0d`で表示 |
| `keywords` | 5, 22 | 不正な設計。附属書Bの各予約語を``begin_keywords "1800-2023"``の下で変数名として宣言し、22.14で各版が追加する予約語もその版の``begin_keywords``の下で宣言する。ツールは拒否する必要がある |

<a id="lyra-runtime-records"></a>

## Lyraの所要時間の記録

過去のホストランナーでは、LLVMを含む未キャッシュのBazelビルドが42〜89分、テストの実行が35〜70分でした。2026-11-01のREADME整理時に移した過去の測定値であり、現在の所要時間を保証する値ではありません。現在の実行方法とキャッシュの動作は[README](../README.ja.md#workflows)を参照してください。
