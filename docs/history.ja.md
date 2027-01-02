<a id="history"></a>

# 履歴

[English](history.md) / [README](../README.ja.md)

[README](../README.ja.md)には現時点の情報だけを載せます。以前の作業の記録、以前の測定、
当時の確認結果はここへ移しました。ここにある数値はそれぞれの日付の時点の値で、現在の値ではありません。
現在の値はREADMEと、生成した集計（[要求カバレッジ集計](behavior-coverage-summary.md)、
[条項別テスト数レポート](coverage-depth.ja.md)、[テストカタログ](tests/README.ja.md)）を参照してください。

[旧READMEと章間表の記録](readme-records-20261230.ja.md)に、12月17日と19日の比較、過去の章間表、SVAの検証結果と当時の関連リポジトリ一覧を移しました。現行の手順は[リファレンス](suite-reference.ja.md)にあります。

## 2026-10-21

- [拡充前の棚卸し](inventory-20261021.ja.md)に、2026-10-21の拡充作業の前の内容・計画と、
  報告後に追加したテストを記録しています。
- kirimasimでの[監査](https://github.com/kurochan001/kirimasim/blob/main/docs/review/oracle_audit.md)は、
  このリポジトリの`c983cf7`から選んだP1対象1,466本を両リリースで実行しました。
  Verilatorでは初期値用に4種類のシードを使っています。リリース名が登録された期待出力は
  すべてそのリリースで再現でき、リリースの規格違反を期待値として記録したものは見つかりませんでした。
  実行で見つかった差異も同資料にあります。

## 2026-10-22

- [拡充](coverage-strengthening-20261022.md)では、それまでテストが1本だった187条項すべてに
  異なるケースを追加しました。

## 2026-10-23

[照合の進捗と指摘](existing-test-matching-review-20261022.md)、
[暫定の要求カバレッジ（テスト設計）20%超の照合結果](existing-test-matching-20percent-20261023.md)、
[VPIレビューと10.08%到達時の記録](existing-test-matching-vpi-20261023.md)、
[コンパイラ指令のレビュー](existing-test-matching-preprocessor-20261023.md)、
[式の不足を補う11テスト](expression-gap-tests-20261023.md)、
[連想配列の不足を補う15テスト](associative-gap-tests-20261023.md)、
[ヘッダー・VPIモデルのテストと追加照合](header-vpi-tests-and-matching-20261023.md)に
記録しています。最後の更新では、附属書I・K・L・MのCヘッダーの24テストと、37章のVPIの24テストを追加しました。

## 2026-10-24

- [要求抽出](requirement-extraction.md)では、予約キーワードの要求を
  エラーケースとして整理し直し、27件の解釈上の問題を解決しました。
- [生成キーワードテスト](keyword-tests-20261024.md)では、予約語を名前に使う不正な設計496本を追加しました。
- その後の[不足を補うテスト](gap-tests-20261024.md)では、テスト未対応の要求に
  独立検証済みの594本を追加し、[第2回](gap-tests-2-20261024.md)では933本を追加しました。
- シミュレーション速度：Icarus Verilog 13.0、Verilator 5.050、nvc 1.23.0で測定しました。
  この測定はkirimasimの生データに残っています。nvcは設計を解析できず、現在は比較から外れています。

## 2026-10-25

- [台帳未登録テストの初回照合](existing-test-matching-unregistered-20261025.md)では、
  45本を99要求に対応付けました。既存テストにないテスト刺激（スティミュラス）を補う新規6本と、
  シミュレータリポジトリのCTestスイートから取り込んだ23本を含みます。
- シミュレーション速度：[保存した2026-10-25の測定](readme-records-20261101.ja.md#シミュレーション速度)では、kirimasimは最初の4設計で、
  同日の先の測定の`8a8607690aa6`より1.08〜1.14倍の時間がかかりました。
  kirimasim側では`b17234e420b6`による変化としています。

<a id="2026-10-25-and-2026-10-26"></a>

## 2026-10-25〜26

- 照合作業の残りの範囲
  （p01・p05・p07・p09・p10・p12・p13・p15、附属書と不足分、附属書Aの文法テスト）を
  検証して統合しました。K.2・I.3・N.2のヘッダーとアルゴリズム、アサーション制御、
  カバレッジ、チェッカー、1364 VPI互換性のテストも追加しました。
  規格のみの277本についてIcarus Verilog 13.0で再現できたことを記録し、
  さらに既存テストの12範囲の照合で341要求を対応付けました。

## 2026-10-26

- SVAフォーマル検証の基本セットは40モデルでした。現在の267ケースのカタログに含まれています。

## 2026-10-27

- [Nightlyのテスト修正とoracleレビュー](nightly-suite-corrections-20261027.md)に、
  それまでのテストの修正を記録しています。

## 2026-10-28

- 要求台帳を分母としてレビューし、重複21行を統合した12,298要求を
  [分母レビュー](denominator-review-20261028.md)で承認しました。
  レビューしたのはAIで、人による独立したレビュー・承認ではありません。

## 2026-10-31

- [READMEから移した記録](readme-records-20261101.ja.md)に、この日の確認済みNightly、
  日付付きの速度測定、その後のmailbox・イベント再結合の追加と引き継ぎへの参照を残しています。

- テストの修正（Issue #22〜#28、#36〜#39）の前の要求カバレッジ（2026-10-30時点）は、
  Icarus Verilog・Verilator・SymbiYosysだけで51.00%（6,272/12,298）、
  1〜40章のテスト設計が87.40%（8,272/9,465）でした。

## 2026-11-01

- 生成レポート、テストカタログ、過去の引き継ぎ資料を含むリポジトリ内のMarkdown資料を
  日英の対で管理するようにしました。[資料一覧](README.ja.md)から両言語へ移動でき、
  章間クロスのCSVにも英語版を追加しています。
- READMEの日付付きの実行記録と手書きの生成器一覧を、現在の範囲の説明と
  [過去の記録](readme-records-20261101.ja.md)・[全生成器のカタログ](generators.ja.md)への
  参照へ整理しました。
- オフラインの翻訳辞書を追加し、両言語の生成、言語切替リンク、技術的なリテラル、
  未翻訳箇所を検査するようにしました。更新手順と翻訳の来歴は
  [保守ガイド](../tools/doc_locales/README.ja.md)を参照してください。
  テスト入力・期待値・保存済みのシミュレータ実行結果は維持しています。
- Nightlyの公開処理にも、同じ保存済み実行データから日英の結果レポート・
  カバレッジ資料・グラフを生成する経路を追加しました。

- 第10章×第35章のP1、DPI/NBAモデルを追加しました。合法144通りから18件を選び、全因子対81組・重点3因子48組・必須4件を保持します。全144行とC ABIの独立照合、4故障の検出を確認しました。固定Verilatorは両seedとも14 pass・4 knownです。最新kirimasim `1144b2acab1e`の全2,373件は2,170 pass・197 unsupported・既存6 failで、従来2,355件の結果と指紋は同じです。[モデルと保存証跡](interaction-verification.md#dpi-copyback-and-nba-capture)を参照してください。

- 第8章×第18章のP1、継承制約モデルを追加しました。合法96通りから13件を選び、全因子対70組・重点3因子40組・必須4件を保持します。全96行の独立検算、2正常対照と5故障の検出を確認しました。固定Verilatorは両seedとも全13件がPASSです。最新kirimasim `1144b2acab1e`の全2,386件は2,170 pass・210 unsupported・既存6 failで、従来2,373件の結果と指紋は同じです。[モデルと証跡](interaction-verification.md#constraint-inheritance-and-failure-retention)を参照してください。

- 第14章×第16章のP1、clocking/assertionモデルを追加しました。合法288通りから18件を選び、全因子対109組・重点3因子50組・必須4件を保持します。全288行の独立検算、2正常対照と5故障の検出を確認しました。固定Verilatorは両seedとも全18件がPASSです。最新kirimasim `1144b2acab1e`の全2,404件は2,170 pass・228 unsupported・既存6 failで、従来2,386件の結果と指紋は同じです。[モデルと証跡](interaction-verification.md#clocking-inputs-and-assertion-clocks)を参照してください。

- 第7章×第35章のP1、DPI open arrayモデルを追加しました。合法168通りから30件を選び、全因子対100組・重点3因子72組・必須4件を保持します。全168行の独立検算と、実Cヘルパーとテスト専用ABIで2種類のoutput初期値を使った照合、正常対照1件・5故障の検出を確認しました。固定Verilatorは両seedとも固定配列18件がPASS、動的配列・キュー12件は既知のビルド失敗です。最新kirimasim `f2d9a1136576`の全2,434件は2,170 pass・258 unsupported・既存6 failで、従来2,404件の記録は同じです。別途の解析では新規24件が成功し、キュー6件が型照合で拒否されました。登録済みP1候補はすべて有限モデルへ移りましたが、未精査の章対は残ります。[モデルと証跡](interaction-verification.md#dpi-open-array-shape-and-copyback)を参照してください。

- 第7章×第8章のP2、クラス配列モデルを追加しました。合法240通りから18件を選び、全因子対108組・重点3因子60組・必須4件を保持します。全240行の独立したオブジェクトグラフとの照合、正常対照2件・6故障の検出を確認しました。固定Verilatorは両seedとも全18件がPASSです。最新kirimasim `f2d9a1136576`の全2,452件は2,176 pass・270 unsupported・既存6 failで、従来2,434件の記録は同じです。新規18件の解析は成功し、固定配列6件がPASS、動的配列・キュー12件が未対応です。[モデルと証跡](interaction-verification.md#class-array-storage-and-shared-elements)を参照してください。

- 第21章×第28章のP2、強度表示モデルを追加しました。合法180通りから31件を選び、全因子対87組・重点3因子78組・必須4件を保持します。全180行の独立した駆動解決表との照合、3種類のAPIの正常対照・5故障の検出を確認しました。固定Icarus Verilog 13.0は全31件がPASSです。最新kirimasim `f2d9a1136576`の全2,483件は2,176 pass・301 unsupported・既存6 failで、従来2,452件の記録は同じです。新規31件の解析は成功し、実行は`%v`未対応です。[モデルと証跡](interaction-verification.md#resolved-strength-formatting)を参照してください。

- 第8章×第25章のP2、クラスvirtual interfaceモデルを追加しました。合法192通りから13件を選び、全因子対96組・重点3因子48組・必須4件を保持します。全192行の独立した結合グラフとの照合、正常対照3件・6故障の検出を確認しました。固定Verilatorは両seedとも全13件がPASSです。最新kirimasim `80859f34f0aa`の全2,496件は2,207 pass・283 unsupported・既存6 failです。従来2,483件の入力は同じで、強度表示31件が未対応からPASSへ改善し、ほかの2,452件の結果は同じです。新規13件の解析は成功し、実行はクラス内のvirtual interface型が未対応です。章対は93対、全選択ケースPASSは47モデルです。[モデルと証跡](interaction-verification.md#class-virtual-interface-rebinding)を参照してください。

- 第9章×第14章のP2、clocking iffモデルを追加しました。合法288通りから12件を選び、全因子対109組・重点3因子44組・必須4件を保持します。全288行の独立イベントキューとの照合、正常対照3件・6故障の検出を確認しました。固定Verilatorは両seedともスカラ条件4件がPASS、元のベクタ条件8件は内部ビルドエラーです。補助対照2件だけは明示的なリダクションORを使い、元のケースの結果と区別します。最新kirimasim `80859f34f0aa`の全2,508件は2,207 pass・295 unsupported・既存6 failで、従来2,496件の記録は同じです。新規12件の解析は成功し、実行はガード付きclocking event未対応です。[モデルと証跡](interaction-verification.md#clocking-event-guards-and-held-samples)を参照してください。

## 2026-11-02

- 第7章×第20章のP2、連想配列問い合わせモデルを18件追加しました。合法216通りから全因子対93組・重点3因子54組・必須4件を保持します。全216行の独立計算と6種類のPython仕様モデル変異の識別を確認しました。これはSVへの故障注入実行ではありません。固定Verilatorは両seedとも全18件が出力不一致、固定Icarusはビルド時に拒否し、全件をspecのまま保持します。最新kirimasim `80859f34f0aa`の全2,526件は2,207 pass・313 unsupported・既存6 failで、従来2,508件の記録は同じです。新規18件は解析成功・型付き連想配列変数未対応です。章対は95対、全選択ケースPASSは47モデルです。[モデルと証跡](interaction-verification.md#associative-array-domains-and-allocation)を参照してください。

- 第7章×第18章のP2、配列リダクション制約モデルを13件追加しました。合法192通りから全因子対96組・重点3因子40組・必須4件を保持します。全192行を独立計算し、固定配列だけの補助対照4件・7故障の出力差を確認しました。補助対照は観測用の代入だけに要素型キャストを追加し、元のケースの合格や動的配列のサイズ保持の確認へ加算しません。固定Verilatorは両seedとも元の全13件が出力不一致、固定Icarusはビルド時の拒否です。最新kirimasim `80859f34f0aa`は2,207 pass・326 unsupported・既存6 failで、従来2,526件の記録は同じです。新規13件の解析は成功し、固定8件はrandomize、動的5件はクラス内配列操作が未対応です。全65モデル・2,539件・96章対、全選択ケースPASSは47モデルです。[設計と証跡](interaction-verification.md#array-reduction-constraints-and-retention)を参照してください。

- Checkの固定回帰を維持し、Nightlyへ3プロファイル・既定96ケースのモデルベースのランダム比較を追加しました。seedと実際の刺激、SV・期待値・出力、コミット・コード指紋を専用artifactへ保存し、1ケースから再現できます。最新照合ビルド`866abf4d86d1`で448サンプルと保存刺激の1ケース再現がPASSし、正常終了する誤演算子を出力差で検出しました。固定Icarus 13.0の12サンプルも一致しました。これらを固定スイートの本数・章間合格数・要求カバレッジへ加算せず、CI上での実行成功とも分けて記録します。[使い方と確認範囲](random-cross-verification.md)を参照してください。

## 2026-11-03

- 固定suiteは10,672件、うち88生成器による生成ケースは4,235件になりました。有限クロスは79モデル・2,922選択ケース・114章対です。
  仕分けはM114 / E3 / C2 / N117 / R584です。[不一致対応](cross-verification-followup.md)に、insideと承認済みラベル取消しの修正、
  変更していない期待値、当初の11→9→4 failの履歴を保持します。上流`a682e19e`では2,389 pass・529 unsupported・
  configのパラメータリセットの4 failで、全選択ケースPASSは52モデルです。
- 件数制限付きのランダム比較を13プロファイルへ拡張し、旧プロファイルの明示選択時の再現性と、既定の合計96件を維持しました。
  保存証跡を保持するreplay、任意の同一完了ジョブの投入管理、参照変更の差分記録、同じ刺激の他シミュレータ比較も維持します。
  [ランダム検証ガイド](random-cross-verification.md)に、範囲・保存manifest・コードとビルドの識別・固定回帰への引継ぎをまとめています。
  配列リダクションの参照モデルの確認で単一要素のZの扱いを修正し、元の試行で失敗した5件と別途のreplayを保持しました。
- プロファイル追加を区切り、4プロファイルを各3シード・各32ベクトル／操作で深く探索しました。
  [ローカル1,152 PASS](../coverage/interaction-qualification/random-stabilization-20261103.json)のうち、配列・packageの864件を独立解釈しています。
  残るパック書込み288件は既存の実行・参照比較です。ローカルのツール回帰901件と整合性13項目は全PASSでした。
  新しい差異は見つからず、固定回帰の追加はありません。
- suite `e8d991a9`の[Check 41649940180](https://github.com/kurochan001/kirimasim-tests/actions/runs/41649940180)と
  [Nightly 41650010801](https://github.com/kurochan001/kirimasim-tests/actions/runs/41650010801)が成功し、Nightlyの5シミュレータと公開処理も成功しました。
  結果は日本時間2026-11-04に照合しました。正式kirimasim `d73d8922dfa2`で有限クロス全2,922件の入力・状態分類が一致し、
  別枠のランダム比較もseed `41650010801`で96件すべて有効なPASSです。
  固定suite全体の結果、ビルドのハッシュ、変更されない公開スナップショットは[日時付きの確認記録](nightly-results.md#previous-verified-checkpoint)を参照してください。
  ランダム結果は固定件数・カバレッジへ加算しません。

## 2026-11-04

- suite `9926160a`の[Check 41718590448](https://github.com/kurochan001/kirimasim-tests/actions/runs/41718590448)と
  [Nightly 41743702063](https://github.com/kurochan001/kirimasim-tests/actions/runs/41743702063)が成功し、Nightlyの5シミュレータと公開処理も成功しました。
  レポートの生成は03:25 UTC（日本時間12:25）です。
- kirimasim `9113955914d8`の固定suiteは7,868 pass・2,403 unsupported・133 failです。
  第30章の通常のspecify条件テスト5件がunsupportedからPASSへ改善し、その他の状態分類と全10,404件の入力ハッシュは不変です。
  この5件は有限クロスの選択外で、選択2,922件の入力・状態分類は2,389 pass・529 unsupported・4 failのままです。
  対応付けは79モデル・114章対、全選択ケースPASSは52モデルで、章間CSVの出典も保存済みcross79のままです。
- 13プロファイルのランダム比較は新しいseed／run ID `41743702063`で96件すべて実際に実行し、別途再ビルドした本体
  `9113955914d878437074f0e3b86a8dca38438080`で有効なPASSでした。この実行の保存SVから配列14件・package 8件を独立検算しています。
  [新しい確認記録](../coverage/interaction-qualification/formal-ci-9926160a-20261104.json)にartifact・ビルドのハッシュと固定状態の観測を保持し、前回の記録は変更していません。
  文書更新時の照合は保存証跡の読取りであり、シミュレータの再実行やカバレッジの追加ではありません。

- 未精査だった第8章×第26章へ[クラスメソッド×package参照モデル](interaction-verification.md#class-method-package-lookup)を追加しました。
  合法3,264通りから全因子対244組・重点3因子110組・必須6件を保持する34件を選択しています。
  全行の独立解釈が一致し、ネイティブの正常対照4件・実際のSVへの8故障は正常終了し、全故障を出力差で検出しました。
  最新mainのkirimasim `9113955914d8`による全2,956件の単一実行で追加34件は全PASS、従来2,922件の入力・状態分類は不変です。
  合計80モデル・115章対・全選択ケースPASS 53モデル、仕分けはM115 / E3 / C2 / N117 / R583です。
  固定Verilatorのseed 1/73は各18 pass・16 known、固定Icarusは全34件のビルドを拒否します。
  4値を必要とせずVerilatorの両seedに一致した18件だけに、そのoracleを登録しています。
  suiteは10,706件、うち89生成器による生成テストは4,269件です。新規の重点確認15件を含むツール回帰916件が全PASSでした。
  本体は変更せず、新しいケースを正式CI・ランダムプロファイル・要求の対応付けとは分けて扱います。

## 2026-11-05

- 未精査の第13章×第27章・第7章×第27章へ[生成サブルーチンと配列のモデル](interaction-verification.md#generated-subroutine-binding)を追加し、第7章×第13章も補強しました。
  全2,304通りが合法で、全因子対228組・重点3因子112組・必須6件を保持する36件を選びました。
  全行の独立な展開・解釈が一致し、正常対照4件・実際のSVへの9故障は正常終了し、全故障を出力差で検出しました。
- 最新mainを取得・構成・ビルドしたkirimasim `162222153c57`で、全2,992件の単一クロス実行中、追加36件は全PASSです。
  従来2,956件の入力ハッシュ・状態分類は不変でした。81モデル・117章対・全選択ケースPASS 54モデル、
  2,459 pass・529 unsupported・既存configの4 failです。仕分けはM117 / E3 / C2 / N117 / R581です。
- 固定Icarus 13.0は全36件に一致し、oracleを登録しました。固定Verilatorのseed 1/73は各11 pass・25 knownで、
  符号付きtaskのcopy-outの既知値の差異1件を含みます。元のケースとfunction対照の全出力を同じ期待値で保持し、
  両ツールはfunction対照に一致しました。シミュレータのソース解析や期待値の緩和は行っていません。
- suiteは10,742件、うち90生成器からの生成ケースは4,305件です。新規重点16件を含むツール回帰932件は全PASSでした。
  基点`fd140002`のCheckは追加前に成功しており、新しいケースの正式Check・Nightlyは未実行です。
  ランダムプロファイル・要求の対応付け・本体コードは不変です。

- 未精査だった第8章×第11章・第8章×第12章へ[クラスの条件選択とreturnのモデル](interaction-verification.md#class-conditional-return)を追加しました。
  全1,296行が合法で、因子対183組・重点3因子135組・必須6件を保持する36件を選びました。全行の独立なSV解釈が一致し、
  正常対照5件・実際のソースへの9故障で観測を検算しました。第8章×第12章はif/caseの24件だけに対応します。
- 最新上流`162222153c57`のビルドによる全3,028件の単一実行で追加36件は全PASS、従来2,992件の入力・状態分類は不変です。
  82モデル・119章対・全選択ケースPASSは55モデル、2,495 pass・529 unsupported・既存configの4 failです。
  仕分けはM119 / E3 / C2 / N117 / R579、suiteは10,778件、91生成器の生成ケースは4,341件です。
- 固定Verilatorのseed 1/73は各12 pass・24 knownで、既知値で一致したものだけにoracleを登録します。Icarusは全36件のクラスハンドル比較を拒否します。
  代表X入力の全出力・Z診断・変更していない期待値を保持しました。X/Zの外部4値検証は未確認です。
  ランダムプロファイル・要求の対応付け・既存テスト・本体コードは不変で、新しいケースの正式Check・Nightlyは未実行です。

- 未精査の第12章×第27章・第9章×第27章へ生成プロセスのループ制御を追加し、第7章×第27章も補強しました。
  合法6,912行から因子対293組・重点3因子160組・必須6件を保持する36件を選び、全行の実際のSVの独立解釈が一致しました。
  正常対照5件・SVへの9故障は全て正常終了し、全故障を出力差で検出しました。
- 直前にmainを取得・ビルドした50a897dee62aの全3,064件の単一実行は2,531 pass・529 unsupported・既存configの4 failです。
  追加36件はparse成功・全PASSで、従来3,028件の入力・分類は不変です。83モデル・121章対・全選択ケースPASS 56モデル、
  M121 / E3 / C2 / N117 / R577です。suiteは10,814件、92生成器の生成テストは4,377件です。
- 固定IcarusはX/Zの19件を含む31件が一致し、repeat回数1の5件の拒否は保持しました。独立に解釈した回数3対照は両方一致します。
  Verilatorのseed 1/73は各12 pass・24 knownで、31件にIcarusのoracle、既知値12件にはVerilatorのoracleも保持します。
- 基点19cd790aの正式Check・Nightly・publishの成功を確認し、固定は7,975 pass・2,402 unsupported・133 fail、従来の有限3,028件はcross82と一致しました。
  別途最新取得した50a897dee62aのランダム96件も有効なPASSです。新しいループの正式CIは未実行です。
  本体ソース・既存テストと期待値・要求対応・13ランダムプロファイルは変更しません。
  新規重点16件を含むツール回帰964件は全PASSでした。

- 未精査の第7×25・20×25・13×20章へ、[interface配列問い合わせモデル](interaction-verification.md#interface-array-query-walk)を追加しました。
  全4,608行が合法で、36件が因子対274組・重点3因子96組・必須6件を保持します。全行を独立解釈し、正常対照5件と実際のSV故障9件は全て正常終了し、全故障を出力差で検出しました。
- 実行直前にmainを取得・構成・ビルドした`50a897dee62a`の全3,100件の単一実行は、2,567 pass・529 unsupported・既存configの4 failです。
  追加36件はparse成功・全PASS、従来3,064件の入力・分類は不変です。84モデル・124章対・全選択ケースPASSは57モデル、仕分けはM124・E3・C2・N117・R574です。
- 固定IcarusはX/Zを含む全36件に一致し、全件にoracleを登録しました。固定Verilatorの既知値12件はseed 1/73の両方で一致します。
  全体はseed 1が12 pass・24 known、73が13 pass・23 knownです。追加一致したbit/X入力は4値の確認やVerilator oracle登録には使いません。
- 固定suiteは10,850件、うち4,413件は93生成器による自動生成です。既存回帰・期待値・要求対応付け・本体コード・ランダム13プロファイルは不変です。
  正式Check・Nightlyの確認済み基点は19cd790aで、生成ループとinterface配列問い合わせの計72件は正式CIでは未実行です。
  ツール回帰980件は全PASSで、新規の重点テスト16件を含みます。

- 未精査の第11×27章・第20×27章に[定数式とgenerateのモデル](interaction-verification.md#generated-constant-expression-shape)を追加しました。
  全6,912行が合法で、36件が因子対297組・重点3因子132組・必須6件を保持します。全行の独立解釈が一致し、正常対照5件・実際のSV故障9件は全て正常終了して全故障を出力差で検出しました。
- 直前にmainを取得・構成・ビルドした`92001039e896`の単一実行は、全3,136件で2,603 pass・529 unsupported・既存configの4 failです。
  追加36件はparse成功・全PASS、従来3,100件の入力・分類は不変です。85モデル・126章対・全選択ケースPASSは58モデル、仕分けはM126・E3・C2・N117・R572です。
- 固定IcarusはX/Zを含む全36件に一致し、全件にoracleを登録しました。固定Verilatorのseed 1/73は各12 pass・24 knownで、既知値12件だけにoracleを登録します。
- 固定suiteは10,886件、うち4,449件は94生成器による自動生成です。既存入力・期待値・要求対応付け・本体コード・ランダム13プロファイルは不変です。
  基点8df0dde9のCheck成功を確認しました。確認済み正式Nightlyは19cd790aのままで、今回の36件はCheck・Nightlyで未実行です。
  ツール回帰997件は全PASSで、新規の重点テスト17件を含みます。

- [書式付き読取りと部分書込み](interaction-verification.md#formatted-scan-partial-write)を第11×21章・第20×21章へ追加しました。
  代表化後の合法5,760行から36件を選び、因子対292組・重点3因子142組・必須6件を保持します。独立解釈と正常対照6件・実際の9故障を確認しました。
- 最新取得・ビルドの`6f5c69841228`による全3,172件の単一実行は、2,639 pass・529 unsupported・既存configの4 failです。
  追加36件はparse成功・全PASS、従来3,136件の入力・分類は不変です。86モデル・128章対・全選択ケースPASSは59モデル、M128・E3・C2・N117・R570です。
- 固定Icarusは17 pass・19 known、Verilator両seedは各3 pass・33 knownです。元の差と同一刺激のliteral対照を別に保持し、期待値・分類を弱めません。
  第11×21章の対応は部分選択24件、第20×21章は実行時書式12件で、モデル全体は全36件の同時成功を要求します。
- 固定suiteは10,922件、うち4,485件は95生成器による自動生成です。要求対応付け・既存回帰・本体コード・ランダム13プロファイルは不変です。
  今回の36件は正式Check・Nightlyでは未実行です。
  ツール回帰1,014件は全PASSで、新規の重点テスト17件を含みます。
  基点d98d6e4cのCheck成功も確認しました。追加36件はその確認範囲外です。

### 2026-11-06

- program終了×automatic taskの36件を追加しました。全3,456行の独立SV解釈、正常対照6件と実行できる誤り9件も確認しました。
- 最新取得・ビルドの`6f5c69841228`による単一の全3,208件は2,675 pass・529 unsupported・既存configの4 failです。
  従来3,172件の入力・状態分類は不変です。87モデル・130章対・全選択ケースPASSは60モデル、仕分けはM130/E3/C2/N117/R568です。
- 固定Icarusは6 pass・30 known、Verilatorは両seedとも36 knownです。一致したIcarusの6件だけをoracleへ登録しました。
  以前の証跡・期待値・要求への対応・13ランダムプロファイルは維持しました。suiteは10,958件、生成4,521件・96生成器です。
- 基点9c39d865のCheck成功を確認しました。これは追加前の86モデルの固定版比較・静的検査です。
  今回の36件は正式Check・Nightlyで未実行です。[設計と証跡](interaction-verification.md#program-task-frame-lifetime)を参照してください。

### 2026-11-06（package問い合わせの追加）

- 第20章×第26章に36件を追加しました。合法3,456行の独立SV解釈、正常対照6件と実行できる誤り9件を確認しました。
- 最新取得・ビルドの`6f5c69841228`による単一の全3,244件は2,711 pass・529 unsupported・既存configの4 failです。
  従来3,208件の入力・状態分類は不変で、88モデル・131章対・全選択ケースPASSは61モデル、仕分けはM131/E3/C2/N117/R567です。
- 固定Icarusは36 known、Verilator seed 1は12 pass・24 known、seed 73は13 pass・23 knownです。
  両seedで一致した既知入力12件だけにoracleを登録し、bit/Xの偶然の一致は4状態の確認へ流用しません。
- suiteは10,994件、生成4,557件・97生成器です。既存の入力・期待値・証跡・要求対応と13ランダムプロファイルは維持しました。
  今回の36件は正式Check・Nightlyでは未実行です。[設計と証跡](interaction-verification.md#package-array-query-scope)を参照してください。

### 2026-11-06（イベント受信ループの追加）

- 第12章×第15章を追加しました。代表化後の合法2,016行から36件を選び、独立SV解釈・正常対照6件・誤ったSVの9件を確認しました。
- `6f5c69841228`の単一の全3,280件は2,747 pass・529 unsupported・既存configの4 failです。追加36件は全PASS、従来3,244件の入力・分類は不変です。
- 全体は89モデル・132章対・全選択ケースPASSは62モデル、仕分けはM132/E3/C2/N117/R566です。
  固定Icarusは36 known、Verilatorは両seedとも8 pass・28 knownです。別のblocking発火対照の成功は元のNBAケースへ加算しません。
- suiteは11,030件、生成4,593件・98生成器です。要求カバレッジと13ランダムプロファイルを維持し、ツール回帰1,068件がPASSしました。
  今回の追加は正式Check・Nightlyでは未実行です。[設計・証跡](interaction-verification.md#named-event-loop-transfer)を参照してください。

### 2026-11-07（時間スコープ・リテラル・ゲート配列の追加）

- 第3章と第5章を主題とする初めてのモデルと、第28章のゲート配列のモデルを追加しました。合法19,080行から165件を選び、19章対をRからMへ移しました。
- 最新のmainをビルドした`60c26d7c8113`の単一の全3,445件は2,912 pass・529 unsupported・既存configの4 failです。追加165件は全PASS、従来3,280件の入力・分類は不変です。
- 全体は92モデル・151章対・全選択ケースPASSは65モデル、仕分けはM151/E3/C2/N117/R547です。
  固定Icarusは144 pass・21 known、Verilatorは両seedとも38 pass・127 knownです。
- リテラルの期待値を一度誤り、全合法行の実行で気づいて条文から直しました。全行の実行を手順に加えました。
- suiteは11,193件、生成4,758件・101生成器です。要求カバレッジと13ランダムプロファイルを維持しました。
  今回の追加は正式Check・Nightlyでは未実行です。[設計・証跡](interaction-verification.md#time-scope-delay)を参照してください。

### 2026-11-07（Issue #48〜#57）

- 10件のうち5件はテスト側の誤りで修正し、5件はテストを変えませんでした。機械的な検索で、#56と同じ誤りを不正設計のテスト7本でも見つけて直しました。

### 2026-11-07（マクロ展開・force/release・暗黙の感度の追加）

- マクロ展開、force/release、暗黙の感度のモデルを追加しました。合法10,469行から247件を選び、17章対をRからMへ移しました。
- 最新のmainをビルドした`97d5b0001e7c`の単一の全3,692件は3,159 pass・529 unsupported・既存configの4 failです。追加247件は全PASS、従来3,445件の入力・分類は不変です。
- 全体は95モデル・168章対・全選択ケースPASSは68モデル、仕分けはM168/E3/C2/N117/R530です。
  固定Icarusは192 pass・55 known、Verilatorは両seedとも179 pass・68 knownです。
- suiteは11,440件、生成5,005件・104生成器です。要求カバレッジと13ランダムプロファイルを維持しました。
  今回の追加は正式Check・Nightlyでは未実行です。[設計・証跡](interaction-verification.md#macro-expansion-context)を参照してください。

### 2026-11-07（インタフェースの式・ループの制御・リテラルの表示の追加）

- インタフェースのメンバ、ループの制御とスケジューリング領域、リテラルと表示の書式のモデルを追加しました。合法4,883行から195件を選び、5章対をRからMへ移しました。
- 最新のmainをビルドした`6e32b04ed6ec`の単一の全3,887件は3,404 pass・479 unsupported・既存configの4 failです。追加195件は全PASS、従来3,692件の入力は不変で、50件がunsupportedからPASSになりました。
- 全体は98モデル・173章対・全選択ケースPASSは74モデル、仕分けはM173/E3/C2/N117/R525です。
  固定Icarusは134 pass・61 known、Verilatorは両seedとも188 pass・7 knownです。
- suiteは11,635件、生成5,200件・107生成器です。要求カバレッジと13ランダムプロファイルを維持しました。
  今回の追加は正式Check・Nightlyでは未実行です。[設計・証跡](interaction-verification.md#interface-member-expression)を参照してください。

### 2026-11-07（パラメータの上書き・アサーションのビットベクタ関数・リテラルの引数の追加）

- パラメータの上書きと型、アサーションの中のビットベクタ関数、リテラルの引数と変換のモデルを追加しました。合法1,174行から136件を選び、4章対をRからMへ移しました。
- 最新のmainをビルドした`eee8cd16ba1d`の単一の全4,023件は3,536 pass・479 unsupported・8 failです。追加136件のうち`defparam`の型と範囲を取り違える4件がfailで、従来3,887件の入力と状態は不変です。
- 全体は101モデル・177章対・全選択ケースPASSは76モデル、仕分けはM177/E3/C2/N117/R521です。
  固定Icarusは111 pass・25 known、Verilatorは両seedとも111 pass・25 knownです。
- suiteは11,771件、生成5,336件・110生成器です。要求カバレッジと13ランダムプロファイルを維持しました。
  並行アサーションを[kirimasimの実装を待つ候補](cross-verification-followup.md#models-waiting-for-kirimasim)に加えました。今回の追加は正式Check・Nightlyでは未実行です。[設計・証跡](interaction-verification.md#parameter-override-type)を参照してください。

### 2026-11-08（階層名によるプロセスの制御・%mの階層名・配列の問い合わせ関数とループの追加）

- 階層名によるプロセスの制御、%mの階層名、配列の問い合わせ関数とループのモデルを追加しました。合法869行から147件を選び、4章対をRからMへ移しました。
- 最新のmainをビルドした`28c6c1a1cb83`の単一の全4,170件は3,683 pass・479 unsupported・8 failです。追加147件は全PASSで、従来4,023件の入力と状態は不変です。
- 全体は104モデル・181章対・全選択ケースPASSは79モデル、仕分けはM181/E3/C2/N117/R517です。
  固定Icarusは95 pass・52 known、Verilatorは両seedとも136 pass・11 knownです。
- suiteは11,920件、生成5,483件・113生成器です。要求カバレッジと13ランダムプロファイルを維持しました。
  [kirimasimの実装を待つ候補](cross-verification-followup.md#models-waiting-for-kirimasim)の4件はまだ未実装です。今回の追加は正式Check・Nightlyでは未実行です。[設計・証跡](interaction-verification.md#hierarchical-process-control)を参照してください。

### 2026-11-08（遅延の値の書き方・packageの名前の探索・エスケープした識別子の追加）

- 遅延の値の書き方、packageの名前の探索、エスケープした識別子の結合のモデルを追加しました。合法496行から126件を選び、4章対をRからMへ移しました。
- `28c6c1a1cb83`の単一の全4,296件は3,809 pass・479 unsupported・8 failです。追加126件は全PASSで、従来4,170件の入力と状態は不変です。
- 全体は107モデル・185章対・全選択ケースPASSは82モデル、仕分けはM185/E3/C2/N117/R513です。
  固定Icarusは126 pass、Verilatorはseed 1で112 pass・14 known、seed 73で109 pass・17 knownです。
- suiteは12,046件、生成5,609件・116生成器です。要求カバレッジと13ランダムプロファイルを維持しました。
  今回の追加は正式Check・Nightlyでは未実行です。[設計・証跡](interaction-verification.md#delay-value-form)を参照してください。

### 2026-11-08（moduleとgenerateブロックのクラス・case項目のリテラル・構造体リテラルの追加）

- moduleとgenerateブロックで宣言したクラス、case項目のリテラルの桁、構造体リテラルのキーのモデルを追加しました。合法744行から120件を選び、4章対をRからMへ移しました。
- 最新のmainをビルドした`f029ddd0eee1`の単一の全4,416件は3,915 pass・487 unsupported・14 failです。追加120件のうち106件がPASS、6件がkirimasimの内部エラーによるfail、8件がunsupportedです。従来4,296件の入力と状態は不変です。
- 全体は110モデル・189章対・全選択ケースPASSは83モデル、仕分けはM189/E3/C2/N117/R509です。
  固定Icarusは29 pass・91 known、Verilatorはseed 1・73とも63 pass・57 knownです。
- suiteは12,166件、生成5,729件・119生成器です。要求カバレッジと13ランダムプロファイルを維持しました。
  サイクル遅延と同期駆動、式に結び付けたclockingの入力を、kirimasimの実装を待つ候補に加えました。
  今回の追加は正式Check・Nightlyでは未実行です。[設計・証跡](interaction-verification.md#scoped-class-declaration)を参照してください。

<a id="2026-11-08-lyra-host-compiler"></a>

### 2026-11-08（LyraのC++コンパイラ）

- [2026-11-07](https://github.com/kurochan001/kirimasim-tests/actions/runs/42313961551)と[2026-11-08](https://github.com/kurochan001/kirimasim-tests/actions/runs/42422374691)のNightlyで、Lyraのジョブが6時間の上限に達しました。Lyra `4872d420`から、ほぼ全テストが「compiling 'sv_esc_std.cpp' failed」で失敗し、テストごとにstdパッケージを作り直していました。Lyra自身のCIはこれらのコミットで成功しており、2026-11-06の`3ee7454c`による実行にはこの失敗はありませんでした。
- キャッシュ済みのビルドを使った[1回目の診断](https://github.com/kurochan001/kirimasim-tests/actions/runs/42461858263)で、C++コンパイラのエラーが分かりました。Lyraのランタイムが使う`std::expected`を、ランナーのclang 18はlibstdc++ 13の中に見つけられません。ジョブの6 GBのアドレス空間の上限は無関係でした（最大メモリーは約380 MB）。
- [2回目の診断](https://github.com/kurochan001/kirimasim-tests/actions/runs/42462621481)では、`b9c9a061`でch10の200件を、ランナーのGCC 13.3と、Lyra自身のCIが入れるclang 20で実行しました。どちらも185件一致・fail 6件・unsupported 9件で、該当するテストも2026-11-06と同じでした。
- Nightlyのジョブは`tools/run_lyra.py`に`--cxx c++`を渡すようにしました。`run_lyra.py`はそれを`lyra run`に渡し、コンパイラとその版を結果に記録します。Lyraが生成したコードをコンパイルできなかったときは、失敗の理由にC++コンパイラの最初のエラーも示します。診断用のワークフローは削除しました。

### 2026-11-08（文字列の複製の演算子）

- kirimasim `8ed1c0d5`は、11.4.12.2を文字列の複製のint演算子を文字列に変換すると読み、`{2{s, k}}`を受理します。6.16の表6-9ではエラーです。Icarus 13.0とVerilator 5.052も受理します。
  一つのテストでコンパイルエラーと合格の両方は認められないので、この規則だけを確かめていた`ch6/test_illegal_string_replication_int_operand`を削除し、読み方の対立を[シミュレータの差異](simulator-differences.ja.md#string-replication-int-operand)に記録しました。
- スイートは12,165本、規格違反の設計は1,929本です。

### 2026-11-08（programのサブルーチン呼出しでのslangの退行）

- kirimasim `f029ddd0`はslangを`d02b7cda`から`6fbb158f`へ更新し、それ以降、24.5ではエラーとなるmoduleからのprogramのタスクの呼出しを受理します。`33b93822`はまだエラーを出します。`ch24/test_illegal_module_calls_program_task`は期待をそのままにし、退行を[シミュレータの差異](simulator-differences.ja.md#slang-program-subroutine-call)に記録しました。

### 2026-11-08（Lyraの修正後のNightly）

- `36ba5dd1`で[Nightlyを手動実行](https://github.com/kurochan001/kirimasim-tests/actions/runs/42477954992)しました。GCC 13.3でビルドしたkirimasim `33cee3fa2f0d`は11,897件中9,417件が一致します。スコープ付きクラスの6件は、macOSと同じくここでも終了コード3で失敗します（[詳細](interaction-verification.md#scoped-class-declaration)）。
- Lyraのジョブの1回目は、Lyra `ed6c62dc`のビルドがキャッシュになく、BazelがGitHubから`bazel-lib`をダウンロードする途中でタイムアウトして止まりました。このジョブを再実行すると、Lyraのビルドに85分、GCC 13.3でのスイートの実行に4時間20分かかり、ジョブの6時間の上限のうち5時間47分を使いました。
- Lyraは11,897件中9,674件が一致し、unsupportedは1,600件、failは623件です。2026-11-06（`3ee7454c`）にも実行した10,723件では、そのとき一致したテストはすべて今も一致し、さらに143件（以前はunsupported 135件・fail 8件）が一致するようになりました。
- Lyraのジョブを再実行したのでpublishのジョブが2回動き、結果の履歴にはこの実行が2行あります。2行目がLyraを含みます。

### 2026-11-09（期待値のレビュー候補）

- Nightlyの`publish`ジョブが一覧をresultsブランチに書きます。読み方、見直しの順番、記録の仕方は[レビュー候補](review-candidates.md)にあります。2026-11-08の結果では5種類の件数は30・21・92・41・196でした（Lyraの再実行の結果では30・15・92・75・196）。

### 2026-11-09（ランナーのないシミュレータの結果）

- resultsブランチに、比較対象から外れ、結果を公開しないシミュレータの結果が残っていました。`latest/`の1ファイル、`history.json`の6回分の項目、`behavior-history.json`の2つの実行記録です。
- `tools/results_history.py`は、ランナーのあるシミュレータと`RETIRED`にあるもの（nvc）の結果だけを残すようにしました。`update`と`render`は、ほかのシミュレータの結果を`history.json`と`latest/`から取り除きます。`tools/behavior_coverage.py`は、その実行記録を要求カバレッジの履歴から取り除き、取り除いた数をその回の`dropped_snapshots`に記録します。その回の件数は測ったときのままです。
- 残っていた記録は、resultsブランチへのコミットで取り除きました。ブランチのこれまでのコミットは書き換えていません。

### 2026-11-09（「規格のみ」のテストの見直し）

- これらのテストを根拠にする28件の要求の対応で、引用の文字列・観測・入力のハッシュを付け直しました。要求カバレッジの値は変わりません。

### 2026-11-09（4・14・24・25・33・40章の要求の対応付け）

- 外部レビューで、UVMの土台になる4・14・24・25章（スケジューリング、クロッキングブロック、プログラム、インタフェース）の既存テストの対応付けを終え、残る要求にテストを足し、33章と40章を整理するよう求められました。
- 書き手とは別のAIのレビューで、新しいテストのうち1本が誤り、7本が読み方の割れるもの、1本が疑わしいものと分かりました。誤りの1本と読み方の割れる3本は直し、残る5本は外しました。新しいテストと直したテストは、Icarus Verilog 13.0、Verilator 5.052（seed 1と73）、kirimasim `33cee3fa`で実行しました（`coverage/results/weak-chapters-20261109-*.json`）。
- 14章の既存のテストを6本直しました。クロッキングブロックを置く場所の規格違反テスト4本は`clk`を宣言しておらず、未宣言の識別子のエラーが期待する行に出ていました。`test_clocking_input_skew_fractional`は14.3が認めない実数2.5をスキューに使っていたので、`2.5ns`にしました。`test_clocking_input_step_skew`は1stepをObserved領域でのサンプリングと説明し、両者を区別できていませんでした。1stepは前のタイムステップの終わりの値を取るので、エッジと同じタイムステップでも`d`を変えるようにしました。
- 4章の領域の順序の新しいテスト3本は、SVA参照評価器の単一クロックの静的なモデルの外で`$sampled`を使うので、そのM4の一覧で理由を付けて保留にしました。
- [33章と40章の記録](clauses-33-40-testability-20261109.md)に、規格が決める範囲とツールに任せる範囲、このスイートの書式でテストできる要求をまとめました。
- kirimasim `33cee3fa`は、新しいテストのうち2本で規格と異なります。slangが入れ子のモジュールに外側のモジュールの既定のクロッキングを与えないこと（14.12）と、modportのimportを通した呼出しでプロトタイプでなく定義の既定値を使うこと（25.7）です。

### 2026-11-09（IEEE 1800-2023で追加された機能のテスト）

- 外部レビューで、IEEE 1800-2023で追加された機能の一部はテストが少ないと指摘されました。合法な設計23本と規格違反の設計24本の、計47本を足しました。内訳は、マクロの三重引用符の文字列（合法2本・違反2本）、`$stacktrace`（2本・1本）、型を制限した型パラメータ（2本・2本）、`map()`（2本・2本）、`ref static`（4本・4本）、配列の大きさを使う`solve ... before`（2本・3本）、配列の大きさを使う`disable soft`（2本・2本）、`rand real`（2本・2本）、許容差の範囲（3本・3本）、`covergroup extends`（2本・3本）です。これらの機能は、どれも合法なテストが3本以上、規格違反のテストが2本以上になりました。
- 期待値は規格から決め、書き手とは別のAIのレビューで47本とも正しいと確かめました。Verilator 5.052はseed 1と73でこのうち7本を再現するので、`:oracle:`に`verilator@5.052`を足しました。実行結果は`coverage/results/additions2023-20261109-*.json`です。
- kirimasim `33cee3fa`は29本が一致し、15本が未対応、3本が失敗します。`void'($stacktrace)`でスタックを表示すること、静的な非パック構造体のメンバーを`ref static`の実引数として拒むこと、`unique`の並びの範囲で内部エラー（終了コード3）になることです。

<a id="2026-11-09-lyra-build-job"></a>

### 2026-11-09（Lyraのビルド用ジョブ）

- ビルドを別のジョブ（`lyra-build`）に分けました。`lyra-build`はLyraの`main`の先端を取得し、キャッシュにないコミットをビルドしてキャッシュに保存します。`lyra`ジョブはそのビルドを復元し、同じSHAでテストを実行するので、テストに6時間の上限をすべて使えます。結果の集め方と記録の仕方は変わりません。

### 2026-11-09（新しいテストでのVerilatorとの差）

- 2026-11-09に足したテストを、Verilator 5.052のシード1と73で確かめました。18本で規格との差があり、[シミュレータ間の差異](simulator-differences.ja.md#tests-added-20261109)に載せました。結果が異なるものが10本、受理する規格違反の設計が8本です。
- ほかの4本は載せていません。7章の`map()`の規格違反の設計2本と25章のnullの仮想インタフェースは、エラーを報告する場所や形が規格でツールに任されているためで、`ch14/test_illegal_clocking_clockvar_continuous_assign`は合格するためです。

### 2026-11-09（差異一覧の報告）

- `tools/differences_status.py`はバッククォートを1つずつ組にしていたため、`` `define ``のようなコードの後にあるテスト名を、同じ行では拾えませんでした。Markdownと同じ読み方に直し、一覧にあるテストのうち12本（`ch22/test_undefineall`、22章のコンパイラ指令のテスト9本、6章の暗黙のネットのテスト2本）が[masterでの報告](https://github.com/kurochan001/kirimasim-tests/blob/results/differences-on-master.ja.md)に入るようになりました。外れたテストはありません。

### 2026-11-09（実行時エラーの要求）

- 設計の実行中に報告するエラーの要求5件が「エラー」の種類で、`:should_fail_because:`を持つ規格違反の設計にしか対応付けられませんでした。semaphoreのput・get・try_getに負の鍵数を渡すこと（15.3.2、15.3.3、15.3.4）、定義のないextern forkjoinタスクの呼び出し（25.7.4）、nullの仮想インタフェースを通じた参照（25.9）です。実行時エラーを`:expected_stderr_regex:`で確かめる6.24.2、8.16、19.5.6と同じく、通常の要求にしました。
- それぞれを、2026-11-09に足してレビューしたテストに対応付けました。種類は各要求の契約に含まれるので、`coverage/behaviors.json`の基準をこの理由で書き直し、分母のハッシュが変わります。12,298行は変わりません。

<a id="2026-11-09-slang-reference"></a>

### 2026-11-09（slangによる参考判定）

- `tools/run_slang.py`で、スイートのテストにslangのドライバーを実行します。ドライバーはkirimasimが固定するコミット（kirimasim `2b05349e`では`6fbb158f`）からビルドします。判定は原因の切り分けに使い、どこにも数えません。kirimasimとLyraはslangを共有するので、oracleではありません。[slangによる参考判定](slang-reference.md)を参照してください。
- 2026-11-09の記録は`coverage/slang/slang-6fbb158f-20261109.json`です。slangは規格違反のテスト1,976本のうち1,833本を指定行で拒否し、143本を受理します。規格に合うテストでは、`:vpi_c:`なしの9,525本のうち53本、`:vpi_c:`ありの499本のうち351本を拒否します。後者の多くは、Cコードが登録するシステムタスクで止まります。
- 規格違反のテストでは、kirimasim `2b05349e`は、slangが指定行で拒否する2本で終了コード3になり、slangが受理する7本を独自の検査で拒否し、slangが受理する48本を受理します。
- 規格に合う53本を規格と照らしました。テストの誤りは1本で、`ch3/test_compilation_unit_shared_across_files`が3.12.1でツールに任された選択を規則として扱っています。slangが規格より厳しいものが48本、不明が4本です。テストは変えていません。

### 2026-11-11（コンパイル単位のテストの使い方）

- `ch3/test_compilation_unit_shared_across_files`は、「1つのコマンドラインの全ファイルが1つのコンパイル単位になる」ことを規則として扱っていました。3.12.1はこの選択をツールに任せ、両方の使い方を求めます。a)はコマンドラインの全ファイルで1単位、b)はファイルごとに1単位です。テストに`:compilation_unit: single`を書き、a)の使い方を選んだときに成り立つテストにしました。期待出力は変えていません。

### 2026-11-11（リポジトリのレビュー：文書と報告のツール）

- リポジトリのレビューで、その後の変更によって事実と合わなくなった記述が見つかり、日英とも直しました。Nightlyのジョブは7つです。結果の履歴に残すのは、`tools/results_history.py`の`RETIRED`に挙げたものだけです。READMEに`tools/run_slang.py`、`tools/review_candidates.py`、その文書、`coverage/slang/`、メタデータの`:issue:`と`:combination_gap:`を載せました。章間のCSVの出典はcross89ではなくcross110の実行です。
- READMEとNightlyの結果のページの冒頭には現在の情報だけを書くので、日付付きの記述を外しました。外した内容は次のとおりです。2026-11-06に確認した検証状況は`67321079`の[Check](https://github.com/kurochan001/kirimasim-tests/actions/runs/42120289584)と[Nightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/42136599265)で、追加前の88モデルが対象でした。その確認記録`coverage/interaction-qualification/handoff-ci-67321079-20261106.json`は、workflowとジョブの結論だけを扱います。ランダム比較の最新の確認済みNightlyは、kirimasim `50a897dee62a`・seed `41941310616`で96件すべて有効なPASSでした。
- ツール：`tools/differences_status.py`は、`time`ではなく`generated_at`を持つランナーの`--json`ファイルを読めるようになりました。テスト数のグラフの上限はデータに従います（12,268本に対して12,000で固定でした）。二つの生成器が同じテスト名を出すと、生成が失敗します。`tools/lint_metadata.py`は、空の項目、コンパイルできない`:expected_stderr_regex:`、二度使われた`:name:`を報告します。今ある同名の7組は既知として記録しました。テストが一度もなかった期待出力`tests/ch17/test_checker_declaration_scopes.expected`を削除しました。リポジトリの外を指していたリンク2本は、普通の文字にしました。

### 2026-11-11（リポジトリのレビュー：Nightlyのワークフロー）

- Lyraのジョブのテストのステップは345分で止まって失敗するので、途中までのログがアップロードされます。ジョブ自体が360分の上限に達すると取り消され、何もアップロードされません。
- ランナーが1より大きい終了コードで終わるか、結果のファイルを書かずに終わると、そのシミュレータのジョブが失敗します。これまでは`|| true`がこれを隠し、publishジョブがそのシミュレータを黙って外していました。テストの不一致では、今までどおりジョブは失敗しません。
- kirimasimのジョブは、ほかのジョブと同じく`apt-get update`の失敗を警告として扱います。Icarus VerilogとVerilatorのジョブは、取得したコミットを検査します。使っていない変数を削除しました。

### 2026-11-11（重複したテスト）

- `tests/ch8/test_illegal_weak_reference_non_class.sv`を削除し、`test_illegal_weak_reference_scalar_type.sv`を残しました。残したテストは8.30.1の要求に対応付けてあり、`:oracle:`は`spec`です。削除したテストはIcarus Verilog 13.0を挙げていましたが、自身のコメントは、このリリースのエラーは根拠にならないと述べていました。この理由で対応付けを保留した`coverage/test-matching-reviews.json`の記録も、一緒に削除しました。
- `tests/ch16/test_formal_fusion.sv`を削除し、`test_formal_f5_fusion.sv`を残しました。どちらも形式検証のケース`fusion`を実行していました。残したテストはF.5.2の要求に対応付けてあります。
- 生成器`strength`は、同じbufif0ゲートを同じ二つの強度で2回引いていたので、`test_gen_strength_bufif0_05`が`test_gen_strength_bufif0_03`と同じ内容でした。生成器は、繰り返した組を出さなくなりました。なくなったのはこのテストだけで、ほかの生成テストの名前と内容は変わっていません。
- 生成したクロスのテストの6組は残しました。モデル`edge_event_expression`では、幅1のとき式`lsb`と`msb`が同じビットを選びます（5組）。`sv_dpi_array_queries`では、3次元で各次元が1要素のとき、範囲の向き`down`と`mixed`が同じ範囲になります（1組）。12本はすべて選択ケースです。1本を削除するにはモデルの変更が必要で、それにより選択が変わり（edgeのモデルでは64件のうち17件）、選択全体をkirimasimで実行し直す必要があります。
- `tests/ch6/test_illegal_variable_referenced_before_declaration.sv`と`test_illegal_variable_used_before_declaration.sv`はコードが同じですが、引用する節と期待するメッセージが違うので、両方を残しました。

### 2026-11-12（ランナーの修正と証跡の再保存）

- Icarus Verilog・Verilator・kirimasim・Lyraのランナーを修正しました。シグナルで終わった実行は、期待出力を出した後でも不合格です。Icarus VerilogとVerilatorでは、シグナルで終わったコンパイラは不正な設計のテストを不合格にします。以前は拒否として数えていました。エラー出力が空で終了コードが0でない場合に例外を出さなくなり、ランナーのエラーはそれが起きたテストだけを不合格にします。Icarus VerilogのVPIのビルドとコンパイルの制限時間は300秒、Verilatorのビルドは900秒です。
- `coverage/`の追跡しているJSONファイル43本で、文字列の中の絶対パスを置き換えました（5,050行の5,151か所）。`results`が31本、`interaction-results`が3本、`interaction-qualification`が9本です。状態、ハッシュ、版、時刻は変えていません。12本はそのままにしました。ほかの記録がそのSHA-256を持っているためです。Verilatorの`interaction-results/cross25`から`cross29`（10本）と、`interaction-qualification/formal-ci-*.json`（2本）です。これらが含むのは一時ディレクトリかCIのチェックアウト先だけで、ユーザー名は含みません。
- ランナーのハッシュが変わったので、Icarus Verilog・Verilator・kirimasimのそれまでの結果はすべて古い証跡になりました。2026-11-12に保存し直しました。`coverage/results/full-20261112-*.json`（11,998本）、`coverage/interaction-results/full-20261112-*.json`（kirimasim `7de185f776a1`で選択した4,416ケース、Icarus Verilog 13.0とVerilator 5.052のseed 1と73で利用できる4,690ケース）、`coverage/combination-results/issue21-20261112-*.json`（88本）です。それまでのファイルは残しますが、どこにも数えません。章のCSVは、kirimasimの実行`full-20261112-kirimasim-7de185f7.json`から作ります。
- 各テストについて、同じシミュレータでの直前の結果と比べました。passからfailに変わったテストはありません。以前合格していたテストで、シグナルで終わるものはありません。理由「crashed」と「timed out」は、もともと既知の差異だったテストだけに付きました（Icarus Verilogで38本、Verilatorのseed 1で4本）。Icarus Verilogでは、`gen/ch20/test_gen_cross_query_*`の4本がknownからpassに変わりました。Icarus Verilogでの出力が実行ごとに変わるテストで、`:oracle:`にIcarus Verilogはありません。Verilatorでは、`ch18/test_rand_uniform_full_range`がfailからpassに変わりました（以前の記録は5.050のものです）。2本がknownからpassに変わったのは、前回の実行の後にテストが変わったためです。kirimasimでは、40本がunsupportedからpass、4本がfailからpassに変わりました。以前の記録は古いビルドのものです。選択した4,416ケースの状態は、`f029ddd0eee1`での実行と同じです。
- macOSでは、`OBJCACHE=ccache`がVerilatorのビルドを1本失敗させました。キャッシュしたプリコンパイル済みヘッダが、別のビルドの一時ディレクトリを指していました。そのため今回のローカル実行では、Verilator自身のランタイムライブラリだけを、専用のキャッシュのccacheに通しました。196本のサンプルで、結果はccacheなしの実行と同じでした。

### 2026-11-12（不正な設計のテストのoracleトークン）

- 不正な設計のテストが`:oracle:`に`iverilog@13.0`や`verilator@5.052`を書けるのは、そのリリースが、テストの意図した理由で、指定した行で設計を拒否する場合だけです。多くの不正な設計のテストは、Icarus Verilog 13.0が知らない構文で失敗しているだけなのに、Icarus Verilogを書いていました。固定リリースを書いている不正な設計のテストを、すべてそのリリースで実行しました。メッセージだけで決められない場合は、合法な形を試しました。詳細は[記録](oracle-token-review-20261112.md)にあります。
- 259本のテストから、`iverilog@13.0`を254個、`verilator@5.052`を6個取り除きました。レビューしたIcarus Verilogのトークン253個のうち、249個を取り除き、3個を残しました。1本のテストはもう存在しません。レビューした集合の外で、Icarus Verilogのトークンをさらに5個、Verilatorのトークンを6個見つけました。テストのコードと期待結果は変えていません。コメントは12本で直しました。9本は、リリースが何を報告し、なぜ数えないかを述べます。残した3本は、Icarus Verilogが規則を診断していることを述べます。`ch17/test_illegal_checker_in_function`のコメントは、「checkerは手続きコードの中ではインスタンス化できない」と述べなくなりました。この記述は17.3と合っていませんでした。
- `iverilog@13.0`を持つテストは6,397本（変更前6,651本）、`verilator@5.052`を持ち`iverilog@13.0`を持たないテストは2,243本（2,246本）、`spec`だけのテストは3,625本（3,368本）です。
- 273本のテストで入力のダイジェストが変わりました。これらと、同じ検査グループに入っている73本を、Icarus Verilog 13.0、Verilator 5.052（seed 1と73）、kirimasim `7de185f776a1`で再実行しました。結果は`coverage/results/oracle-tokens-20261112-*.json`です。状態が変わったテストはありません。`coverage/behaviors.json`の検査263個と、`coverage/test-matching-reviews.json`の記録31件のダイジェストを更新しました。対象の要求のうち99件に検査グループがあるので、ベースラインを書き直しました。
- まだ確認していないものは、`iverilog@13.0`を持つ不正な設計のテストのうち、指定した行のエラーが構文エラーでない296本と、疑わしいトークン4個（Icarus Verilogでの33章のconfigのテスト3本と、Verilatorでの`ch35/test_35_rest_dpi_class_formal`）です。

### 2026-11-12（同じ内容のケースを選ばないクロスモデル）

- 二つのクロスモデルは、同じ設計になる行を別の行として扱っていたので、同じ内容のテストを選んでいました。`edge_event_expression`で5組、`sv_dpi_array_queries`で1組です（2026-11-11の重複したテストの項）。二つのモデルをversion 2にして、そのような行を不正な行にしました。残った行の期待出力は変えていません。
- `edge_event_expression`：幅1では式`msb`を不正にしました。`source[0]`が最下位ビットでも最上位ビットでもあるためです。合法な行は4,032行（これまで4,096行）、因子対は259組（260組）です。重点3因子の152組は変わりません。選択は64件のままで、17件を削除し、17件を追加しました。
- `sv_dpi_array_queries`：`bounds`の値は、ほかの値と同じ範囲を宣言しない場合だけ合法です。全次元が1要素でpacked範囲が正規化済みなら、`down`だけが合法です。全次元が1要素でpacked範囲がオフセット付きなら`mixed`は不正で、unpacked次元が一つでpacked範囲が正規化済みの場合も`mixed`は不正です。合法な行は832行（これまで1,152行）、因子対は176組（177組）、重点3因子は63組（66組）です。選択は16件（これまで19件）で、10件を削除し、7件を追加しました。必須ケースの1件は、名前が`1_mixed_pos_one_4_open_normal_same_literal`から`1_down_pos_one_4_open_normal_same_literal`に変わりました。設計は同じです。
- suiteは12,262本（これまで12,265本）、うち生成は5,725本（5,728本）です。二つのモデル以外のテストは変わっていません。二つのモデルの80本はすべてヘッダにversion 2と書くので、残した56本も入力のダイジェストが変わりました。本体と期待出力が別の生成テストと同じ生成テストは、もうありません。どちらのモデルにも、同じ設計になる合法な行の組はありません。
- 二つのモデルの合法な行を、suiteの外ですべて1回実行しました。記録は`coverage/interaction-qualification/edgedpiquery-all-rows.json`です。エッジのモデルの4,032行は、kirimasim `7de185f776a1`とIcarus Verilog 13.0がすべて一致します。配列問い合わせのモデルは、kirimasimのランナーがCコードを読み込まず、Icarus Verilog 13.0が全行を拒否するので、832行をVerilator 5.052（seed 1）でも実行しました。176行が一致し、オフセット付きpacked範囲の240行はCの次元0が異なり、open packed仮引数の416行は拒否されました。どちらの差異もversion 1で分かっていたものです。このモデルの独立検算も832行でやり直しました（`coverage/interaction-qualification/dpiquery-v2.json`）。
- 選択ケースを再実行しました。kirimasim `7de185f776a1`は、選択した4,413件すべてを1回で実行しました（`coverage/interaction-results/full-20261112-kirimasim-7de185f7-edgedpiquery.json`）。3,915 pass・484 unsupported・14 failです。4,416件のときは3,915・487・14でした。減った3件は、unsupportedだった配列問い合わせのケースです。ほかのモデルの4,333件の状態は変わっていません。二つのモデルの80件は、Icarus Verilog 13.0とVerilator 5.052のseed 1と73で実行しました（`coverage/interaction-results/edgedpiquery-20261112-*.json`）。エッジのモデルは、kirimasimとIcarus Verilogで64 pass、Verilatorは両seedとも16 pass・48 knownです。配列問い合わせのモデルは、kirimasimで16 unsupported、Icarus Verilogで16 known、Verilatorは両seedとも6 pass・10 knownです。
- `generators/oracles.txt`はこれらの実行に合わせました。エッジの新しい17件は、削除した17件と同じく`iverilog@13.0`を挙げます。配列問い合わせは6件が`verilator@5.052`を挙げます（これまで11件）。suite全体では、`verilator@5.052`を持ち`iverilog@13.0`を持たないテストが2,238本（これまで2,243本）、`spec`だけのテストが3,627本（3,625本）です。
- 合計は110モデル、選択4,413件、189章対、全選択ケースPASSは83モデルです。変わったのは選択ケースの数だけです。章対の分類も変わっていません。登録済み189対、既存検証あり3対、追加検証候補2対、対象外117対、後回し・要精査509対です。
- READMEは、kirimasim `f029ddd0eee1`での実行`cross110-kirimasim-f029ddd0-scopecaselit.json`を最新の全クロス実行として挙げていました（4,416件で3,915 pass・487 unsupported・14 fail。2026-11-08の追加120件のうち106件がPASS）。今はこの項の実行を挙げています。

### 2026-11-12（Icarus Verilogの観察）

- [差異一覧](simulator-differences.ja.md#observations-20261112)に、リリースの差異ではない観察の節を追加しました。テスト名はコードブロックに書いたので、差異一覧のテストのmasterでの結果のレポートは、これらを数えません。
- 開発版：2026-11-11のNightly（`s20260301-948-gbd5af291`）で、`ch23/test_vpi_ansi_port_inheritance`が一致しなくなりました。VPIが、`var`を付けて宣言したポートをネットとして報告します。ほかに6本が、masterでだけ失敗し、Icarus Verilog 13.0では一致します。これらはNightlyの実行の観察で、ローカルでは再現していません。
- Icarus Verilog 13.0：違法テスト8本で、コンパイラが指定行で正しいエラーを報告したあとクラッシュします。6本はセグメンテーション違反、2本は内部アサーションの失敗です。ドライバは通常の失敗のステータスで終わるので、ランナーは拒否と判定します。トークンは残します。
- `gen/ch20/test_gen_cross_query_*`：macOS arm64のIcarus Verilog 13.0で2,250回実行し、出力は変動しませんでした。Icarusのオラクルを持たない21ケースは、そのままにします。保存したUbuntuのログに差が出ているためです。

### 2026-11-12（不正な設計のテストのoracleトークン、2回目）

- 同じ日の1回目の見直しで残したトークンを、2回目の見直しで確認しました。詳細は[記録](oracle-token-review-20261112.md#second-pass)にあります。
- Icarus Verilog 13.0：`iverilog@13.0`を持つ不正な設計のテスト918本を、すべて確認しました。エラーが構文エラーでない299本、構文エラーになる手書きの120本（それぞれ合法な形と合わせて実行）、生成したキーワードのテスト496本すべて、33章のconfigのテスト3本です。configの3本のトークンは正しいものでした。こちらの側に、確認していないものは残っていません。
- Verilator 5.052：エラーが構文エラーでも未対応の表示でもない422個のトークンを確認しました。このうち18本では合法な形を実行しました。残りの404個は、メッセージの文面だけで判断しました。
- 10本のテストから11個のトークンを取り除きました。`iverilog@13.0`が8個、`verilator@5.052`が3個です。どれも、リリースが合法な使い方にも同じ拒否を報告するものです。テストのコードと期待結果は変えていません。8本に短いコメントを追加し、2本のコメントを書き直しました。
- `iverilog@13.0`を持つテストは6,389本（変更前6,397本）、`verilator@5.052`を持ち`iverilog@13.0`を持たないテストは2,241本（2,238本）、`spec`だけのテストは3,632本（3,627本）です。
- この10本と、同じ検査グループに入っている1本を、Icarus Verilog 13.0、Verilator 5.052（seed 1と73）、kirimasim `7de185f776a1`で再実行しました。結果は`coverage/results/oracle-tokens-2-20261112-*.json`です。状態が変わったテストはありません。7件の要求の検査9個のダイジェストを更新しました。このうち2件に検査グループがあるので、ベースラインを書き直しました。

### 2026-11-12（レポートとlintのツール）

- `tools/lint_metadata.py`：ベースラインのキーがテストとルールの組だったので、あるルールの既知の問題を持つテストでは、同じルールの新しい問題が隠れていました。`tools/lint_baseline.txt`は、テストとルールの組ごとに既知の問題の件数を持つようになり、その件数を超えると報告します。ファイルはこの日の件数で移行しました。409項目で、うち179項目は問題が2件以上です。TEST引数を付けた`--update-baseline`は、ほかのテストの項目を落とすので拒否します。
- `tools/results_history.py`：過去の時刻を指定した`update --time`は、実行を末尾に追加していました。そのため、その実行が最新の実行になり、`latest/<simulator>.json`を置き換え、より新しい実行と比較されていました。履歴は時刻順に保持するようになり、このような実行は比較せず、最新にもしません。時刻として読めない`--time`は拒否し、UTCオフセットのないものはUTCとして扱います。resultsブランチの履歴（34回、既に時刻順）からは、以前と同じレポートと図が生成されます。
- ソースが保存済みの証跡に含まれないツールでは、テキストファイルをUTF-8で読み書きします。`LC_ALL=C`でPythonのUTF-8モードを切ると、`behavior_coverage.py --check`、`coverage_depth.py --check`、`requirement_matching.py --check`は以前はデコードエラーで止まり、今は通ります。ランナー、`suite_results.py`、`normalize_output.py`、`interaction_coverage.py`、`run_slang.py`、`run_random_cross.py`、`random_cross_*.py`、`qualify_*.py`、`sva_formal_*.py`、`tools/sva_reference/`は変更していません。保存済みの証跡がこれらのダイジェストを記録しているためです。
- `tools/behavior_coverage.py`：一つの要求の複数の`check_groups`は代替です。FAQ（Q19）と用語集のとおり、全メンバーが成功したグループが一つあれば足ります。コメントと単体テストでこれを明記しました。集計は変えていません。複数のグループを持つ要求は17件です。
- `tools/run_fst.py`：シミュレータが0より大きい終了コードで終わると、`:expected_exit:`が許す場合を除いて失敗にします。正規化処理が失敗した場合もテストを失敗にし、`--json`はフィンガープリントを記録します。このランナーを使うテストはまだなく、その証跡も保存されていません。

### 2026-11-12（不正な設計のテストのoracleトークン、3回目）

- 3回目の見直しで、`verilator@5.052`を残していた不正な設計のテストすべてについて、合法な形を実行しました。詳細は[記録](oracle-token-review-20261112.md#third-pass)にあります。
- 541本すべてを、合法な形と合わせてVerilator 5.052で実行しました。421本では、指定した行を合法な形に書き換えました。111本では、合法な形がファイルに残るので、指定した行を取り除きました。このうち36本は、このスイートの書き方をもとに残したもので、ファイルを1本ずつ読んでいません。2回目の見直しでは404個のトークンをメッセージの文面だけで判断しましたが、その状態は解消しました。
- 9本のテストから、`verilator@5.052`を9個取り除きました。3本では、合法な形にも同じメッセージが出ます。3本では、その構文の合法な形がすべて未対応と報告されます。2本では、合法な形が内部エラーで終わるので、拒否を区別できません。1本では、メッセージが別の規則についてのものです。テストのコードと期待結果は変えていません。8本に短いコメントを追加し、1本のコメントを書き直しました。
- `iverilog@13.0`を持つテストは6,389本のままです。`verilator@5.052`を持ち`iverilog@13.0`を持たないテストは2,234本（変更前2,241本）、`spec`だけのテストは3,639本（3,632本）です。
- この9本と、同じ検査グループに入っている4本を、Icarus Verilog 13.0、Verilator 5.052（seed 1と73）、kirimasim `7de185f776a1`で再実行しました。結果は`coverage/results/oracle-tokens-3-20261112-*.json`です。状態が変わったテストはありません。7件の要求の検査8個のダイジェストを更新しました。このうち3件に検査グループがあるので、ベースラインを書き直しました。

### 2026-11-12（どのシミュレータでも合格しないテスト）

- どのシミュレータでも合格しない148本を、2回のレビューでIEEE 1800-2023と照合しました。判定、修正ごとの節、判断を待つものは[記録](pass-nowhere-review-20261112.md)にあります。判定は、正しい91本、誤り9本、欠陥10本、解釈が分かれる17本、どこでも実行できない21本です。どちらのレビューもAIによるものです。
- 21本を変更しました。誤りまたは欠陥の19本のうちの17本と、148本の外で同じ問題を持つ4本です。期待出力が変わったのは、5本（`ch16/test_ch16_sim_multiclock_init`、`ch17/test_checker_assertion_placement`、`ch19/test_covergroup_bins_and_range_forms`、`ch35/test_a2_5_dpi_open_array_packed_dimension`、`ch37/test_vpi_struct_and_tagged_patterns`）と、生成した4件、`ch38/test_vpi_put_value_udp_array_errors`です。ほかは、デザイン、Cコード、メッセージのパターンのどれかを変更し、期待出力は同じです。
- `ch18/test_illegal_constraint_function_cycle`は、実行時のテスト`ch18/test_constraint_function_cycle_runtime_error`にしました。スイートはこれまでと同じ12,262本で、不正な設計のテストは1,974本（これまで1,975本）です。
- クロスモデル`dpi_openarray_shape`は、1要素の動的配列・キューの`svIncrement`に1を期待していました。20.7とH.12.2では-1です。生成器と独立検算を直しました。合法な168行のうち32行、選択済み30件のうち4件の期待出力が変わりました。行、選択、デザインは変わらないので、モデルはversion 1のままで、ほかの生成テストは変わっていません。
- モデルの合法な行をすべて1回実行しました（`coverage/interaction-qualification/dpi-array-all-rows-20261112.json`）。Verilator 5.052は固定配列の72行が一致し、残りの96行をビルドできません。kirimasimとIcarus Verilog 13.0はどの行も実行できません。独立検算をやり直しました（`coverage/interaction-qualification/dpi-array-20261112.json`）。kirimasim `7de185f776a1`は、選択した4,413件すべてを1回で実行しました（`coverage/interaction-results/full-20261112-kirimasim-7de185f7-dpi-array.json`）。これまでと同じ3,915 pass・484 unsupported・14 failです。モデルの30件は、Icarus Verilog 13.0（30 known）とVerilator 5.052のseed 1・73（どちらも18 pass・12 known）で実行し、結果はこれまでと同じです（`coverage/interaction-results/dpi-array-20261112-*.json`）。`generators/oracles.txt`は変わっていません。
- 21本と、同じ検査グループに入っている1本を、Icarus Verilog 13.0、Verilator 5.052（seed 1と73）、kirimasim `7de185f776a1`で再実行しました。結果は`coverage/results/test-fixes-20261112-*.json`です。状態は変わっていません。固定版はどちらも22 known、kirimasimは22 unsupportedです。21本の`:oracle:`はどれも`spec`だけなので、トークンは変わっていません。`iverilog@13.0`を挙げるテストは6,389本、それを挙げずに`verilator@5.052`を挙げるテストは2,234本、`spec`だけのテストは3,639本です。
- 台帳では、51件の要求の検査の入力ダイジェストを更新しました。そのうち15件と、検査グループ1件は、観測の文を書き直しました。ベースラインを書き直しました。
- 固定版のリリースの差異を二つ、[一覧](simulator-differences.ja.md#icarus-increment-dynamic-20261112)に記録しました。Icarus Verilog 13.0は、1要素の動的配列の`$increment`に0を返します。Verilator 5.052は、18.5.11の循環にエラーを報告しません。
- 変更せず、判断を待っているもの: `ch4/test_illegal_final_deferred_action_schedules_event`、`ch18/test_illegal_randsequence_negative_weight`、解釈が分かれる17本。
- READMEは、最新の全クロス保存実行として`full-20261112-kirimasim-7de185f7-edgedpiquery.json`を挙げていました。この項の実行に変えました。

### 2026-11-12（18.5.11の実行時エラーの要求）

- 関数引数による暗黙の順序の循環依存をエラーとする18.5.11の要求は「エラー」の種類で、`:should_fail_because:`を持つ規格違反の設計にしか対応付けられませんでした。順序は`randomize()`の時点で有効な制約の間にあるので、エラーは設計の実行中に報告されても構いません。所有者の承認を得て、実行時エラーを`:expected_stderr_regex:`で確かめる2026-11-09の要求5件と同じく、通常の要求にしました。
- `ch18/test_constraint_function_cycle_runtime_error`に対応付けました。2026-11-12にAIがレビューしました。取り下げた対応付けの記録は`coverage/test-matching-reviews.json`から除きました。種類は要求の契約に含まれるので、`coverage/behaviors.json`の基準をこの理由で書き直し、分母のハッシュが変わります。12,298行は変わりません。

### 2026-11-12（実行時エラーの要求、2組目）

- 「エラー」の種類で、対応するテストのなかった要求10件を、規格と照らして読み直しました。そのうち7件は、値・大きさ・タグ・メッセージの型が変数から来るため、実行しなければ見つからないエラーです。タスクとして呼んだ無効な`$cast`（6.24.2）、動的な大きさの型を含むビットストリームキャストの大きさの不一致（6.24.3）、`new[]`の負のサイズ（7.5.1）、要素数の違う固定長配列への動的配列・キューの代入（7.6）、現在のタグと合わないtagged unionのメンバーの読み出し・代入（11.9）、型なしmailboxに対する型の違う変数での`get`と`peek`（15.4.5、15.4.7）です。2026-11-09の要求と18.5.11の要求と同じく、通常の要求にし、`:expected_stderr_regex:`で確かめます。動作と合格基準の文は変えていません。
- テストを10本追加しました。実行時のテスト9本と、不正な設計のテスト`ch15/test_illegal_mailbox_get_unpacked_array`です。7.6と11.9の要求は、それぞれ2本の検査グループを持ちます。7.6は代入元の種類（動的配列、キュー）ごとに1本、11.9はアクセス（読み出し、代入）ごとに1本です。`get`の宛先がsingularな左辺式であるという15.4.5の要求は、ソースの文面の規則です。「エラー」の種類のままにして、不正な設計のテストに対応付けました。このテストが確かめるのは、宛先がsingularであることだけです。
- 作成者と独立したレビュー担当が別々に作業しました。どちらもAIです。作成者は、規格からテストと台帳への提案を書きました。レビュー担当は、各期待値を規格から導き直し、10本とも導けることを確かめました。レビュー担当が求めた修正はコメントだけです。3本のテストに、最後の期待行は実行時エラーのあとも実行が続くことを前提にしていて、規格はそれを明文では述べていない（規格が定めるのは、宛先が変わらない、操作を行わないという状態です）ことを書きました。6.24.2のテストには、この節の定義の文はキャスト互換の型について述べているが、節の例は列挙型の範囲外の値を無効なキャストと呼んでおり、テストは例に従うことを書きました。
- 2行はそのままにしました。20.14.2（分布関数の引数は0より大きくなければならない）と7.8.4（xやzを含む添字は無効である）です。規格はどちらにもエラーを定めていません。附属書Nは警告と値0を定め、7.8.6は警告を定めます。これらの行が「エラー」の種類でよいかは分母についての問いで、この変更では扱いません。
- 10本をIcarus Verilog 13.0、Verilator 5.052（seed 1と73）、kirimasim `7de185f776a1`で実行しました（`coverage/results/runtime-errors-20261112-*.json`）。Icarusは10 known、Verilatorはどちらのseedも1 pass・9 known、kirimasimは1 pass・9 unsupportedです。`ch6/test_cast_task_enum_value_runtime_error`はVerilator 5.052で一致し、`verilator@5.052`を持ちます。ほかの9本は`spec`だけです。`ch7/test_dynamic_array_new_negative_size_runtime_error`はkirimasimで一致します。7.6、11.9、15.4.5、15.4.7のテストをエラーの箇所まで実行できるシミュレータはなく、6.24.3のテストに合格するシミュレータもありません。
- 固定版のリリースの差異を三つ、[一覧](simulator-differences.ja.md#negative-new-size-20261112)に記録しました。Verilator 5.052は、負の`n`の`new[n]`にエラーを報告しません。Icarus Verilog 13.0は、その実行を自身のメッセージなしに異常終了します。Icarus Verilog 13.0は、ビットストリームキャストの大きさの不一致を報告したあと、実行を終えません。
- 種類は要求の契約に含まれるので、`coverage/behaviors.json`の基準を書き直し、分母のハッシュが変わります。12,298行は変わりません。スイートのテストは12,272本です。`iverilog@13.0`を持つものが6,389本、それを持たず`verilator@5.052`を持つものが2,235本、`spec`だけのものが3,648本です。

### 2026-11-12（外部レビューの指摘：formalの内訳と文書の修正）

- 外部のレビューが、`5705c9b8`を対象に、自前のスクリプトで件数・構文の種類・裏付けの分布を数え直しました。件数と分類は、こちらで同じNightlyの結果から計算し直して一致しました。
- READMEの`:type: formal`の本数を267に直しました。重複として1本を削除したあとも268のままでした。
- テストの一覧、条項の一覧、条項別テスト数レポートの日本語の定型文を直しました。`tools/doc_locales/ja.json`の131件です。章の題名や注記が、誤訳や機械翻訳の下書きのままでした。各テストの説明（`:description:`）の訳は、この変更の対象ではありません。
- レビューは、16.6と18.5.11の関数の規則が推奨（should）である可能性を挙げました。規格を確かめたところ、どちらも「shall」です。該当の3本と台帳の行は変えていません。

### 2026-11-13（テスト側のIssue #58〜#72の確認）

- 開いていたテスト側のIssue 15件を、現在のテストと照らしました。#58、#59、#61〜#64、#66〜#69、#72の11件は、2026-11-09と2026-11-12の見直しですでに直っていました。
- #60の`ch31/test_31_extra_fullskew_active_flag`を直しました。`clkn`の初期値が0だったので、セルの入力ネットは時刻0でxから0になります。31.5はこの変化をnegedgeとしており、それをデータイベントと数えるかどうかで結果が変わりました。`clkn`の初期値を1にし、時刻10では`clkn`だけを変えます。31.4.3により、5の`clk`の立ち上がりから始まる窓は7で、10の`clkn`の立ち下がりから始まる窓は13で違反になります。31.6の表31-13によりノーティファイアは2回変わるので、期待出力は`t=20 n=00`のままです。以前のコメントは、期待値の理由を固定版がチェックを実行しないことに置いていました。条項からの説明に書き直しました。
- チェックを実行しないシミュレータも`00`を表示します。このテストが確かめるのは、フラグに定数式を書いた設計がビルドでき、実行できることです。
- #65の`ch37/test_vpi_attribute_ports_params`は変えていません。37.28の詳細4は、param assignの`vpiLhs`を上書きされたパラメータとしています。一方、37.83の図で属性を持つオブジェクトにparam assignはありますが、parameterはありません。37.32の詳細3は、明示の値がないパラメータのparam assignにも触れています。インスタンスが上書きしないパラメータにparam assignがあるかどうかは、読み方が割れます。

### 37章の規格レビュー

- 判定は、期待値が正しいもの142本、誤っているもの4本、テストに欠陥があるもの26本、規格の不備に依存するもの4本、読み方が割れるもの17本です。
- 誤りの4本は、ネットまたは変数のビットの型を`vpiBitSelect`と期待しています。37.16と37.17では、net bitとvar bitです。
- 規格の不備は、37.10と37.85が示すタグ`vpiNetTypedef`の定数が、附属書Mのヘッダにないことです。

### 16章の規格レビュー

- 判定は、期待値が正しいもの85本、読み方が割れるもの5本です。誤りと欠陥はありません。
- 割れる5本のうち3本は、マッチのないシーケンスを`cover sequence`に書けるかどうかです（16.12.22と16.14.3）。1本は`first_match`の中に書いた呼出しの回数（16.9.8と16.11）、1本は`local input`の仮引数への代入の書戻し（16.8.1と16.8.2）です。
- テストは変えていません。カバレッジの数字は変わりません。

### VPI の規格レビュー

- 判定は、期待値が正しいもの108本、誤っているもの3本、テストに欠陥があるもの19本、読み方が割れるもの11本です。
- 誤りの1本は、引数付きの`$assertkill`に`cbAssertionKill`を期待しています。20.11の表20-8では`cbAssertionReset`と`cbAssertionDisable`です。残りの2本は、カバレッジの範囲にインスタンスのパスを文字列で渡しています。40.3.2.1の表40-2の注記では、文字列は定義名です。
- 欠陥の19本のうち10本は、起動時の関数から、36.10.2が認めないルーチンやコールバックの理由を使っています。
- テストは変えていません。カバレッジの数字は変わりません。

### その他の章の規格レビュー

- 判定は、期待値が正しいもの289本、テストに欠陥があるもの19本、読み方が割れるもの24本です。期待値が誤っているものはありません。
- 欠陥の19本には、規格に合わない設計が5本、時刻0の変化や同じ時刻の更新の順序で表示が変わるものが3本、統計で判定するものが2本、規格が定めない`$fread`の使い方をする生成テストが2本あります。
- 読み方が割れる24本のうち5本は、既に記録したconfigのuse句の`#( )`の食い違いです。
- テストは変えていません。カバレッジの数字は変わりません。

### 2026-11-13（見直しで見つかった欠陥の型の全体検索）

- `vpi_get_str`の結果を2つ同時に使うテストは6本です。5本は37章の見直しで記録済みで、`ch37/test_vpi_struct_and_tagged_patterns`が新たに見つかりました。37章の記録にある「Cファイル29本」という粗い検索の数は、この6本に置き換わります。
- 起動時の関数で36.10.2が認めないルーチンや理由を使うテストは16本です。10本は記録済みで、6本が新たに見つかりました。そのうち3本は、IcarusかVerilatorでも一致しています。
- 時刻0の変化でタイミングチェックの結果が変わるテストは、記録済みの2本のほかにありません。

### 2026-11-14（終了を呼ぶ場所とシミュレーションの終わり方のクロスモデル）

- 未精査だった第9章×第20章に、クロスモデル`simulation_end_sources`を加えました（[設計と結果](interaction-verification.md#simulation-end-sources)）。`$finish`・`$fatal`・`$exit`を、initial・always・forkした子・task・functionから、トップのmodule・子のインスタンス・入れ子のprogramで呼び、終了時刻、終了の前後に予定した書込み、終了コードを確かめます。合法288行から42件を選び、第20章×第24章もRからMへ移りました。
- moduleのスレッドから呼んだ`$exit`は、20.2では全programの完了を待つ暗黙の`$finish`、24.7では無視となるので、モデルから除きました。
- 期待値は20.2、20.10、24.7、24.3、9.2.3から決めました。独立検算（`tools/qualify_simend.py`）はプロセスの順序と`$finish`の後の扱いを変えた4通りで全288行を解釈し、すべて期待値と一致しました。kirimasimで正常対照6件が一致し、誤り10件をすべて検出しました。
- 最新のmainをビルドしたkirimasim `afc7733c8167`の全4,455件の単一実行は、3,967 pass・484 unsupported・4 failです。追加42件は全PASSで、従来4,413件の入力は不変です。前の版でfailだった`defparam`の型と範囲の4件と、生成ブロックのクラスの6件がPASSになり、failは既存configの4件だけになりました。111モデル・191章対・全選択ケースPASSは86モデルです。
- 固定Icarus 13.0は38件が一致し、`$exit`の4件を実行できません。固定Verilator 5.052は両seedとも20件が一致し、入れ子のprogramを拒否し、`$fatal`ではfinal手続きを実行しません。どちらも記録済みの差異です。38件のoracleを`iverilog@13.0`とし、`$exit`の4件は規格だけです。
- 合法な288行をすべて1回実行しました（`coverage/interaction-qualification/simend-all-rows-20261114.json`）。kirimasimは全行、Icarusは`$exit`以外の252行、Verilatorは90行が一致します。
- kirimasimの実装を待つ6件の候補は、`afc7733c8167`でもまだ未実装です。
- テストは12,314件、生成テストは5,767件になりました。カバレッジの割合は変わりません。

### 2026-11-14（programとinterfaceの間の書込みと反応の領域のクロスモデル）

- 未精査だった第24章×第25章に、クロスモデル`program_interface_regions`を加えました（[設計と結果](interaction-verification.md#program-interface-regions)）。programかmoduleが、直接・interfaceのtask・`#0`の後に書くtask・void function・自身のtaskを経由して、ポート・modport・階層名からinterfaceの変数をblockingかNBAで書き、interfaceか受け側のmoduleで反応するalways・always_comb・連続代入・NBAとの順序を確かめます。合法480行から30件を選びました。
- 期待値は24.3.1、24.3.2、24.5、4.4.2、4.5、4.7から決めました。programのコードと、programから呼んだサブルーチンはReactive領域群で実行され、設計側の反応はその後になります。moduleのblocking書込みには、blockingの反応が`#0`の再開より先に動きます。moduleの書込みの直後のyの読取りは、4.7の割込みで値が定まらないので置きません。
- 独立検算（`tools/qualify_progif.py`）は、同じ領域の事象の順序と、起床したプロセスがその場で割り込むかどうかを変えた4通りで全480行を解釈し、すべて期待値と一致しました。kirimasimで正常対照6件が一致し、誤り9件をすべて検出しました。
- virtual interfaceの経路は、kirimasimが未実装なので外し、[実装待ちの一覧](cross-verification-followup.md#models-waiting-for-kirimasim)の7件目に加えました。
- 最新のmainをビルドしたkirimasim `77c27531437c`の全4,485件の単一実行は、3,997 pass・484 unsupported・4 failです。追加30件は全PASSで、従来4,455件の状態は`afc7733c8167`から変わりません。112モデル・192章対・全選択ケースPASSは87モデルです。
- 固定Icarus 13.0は6件、固定Verilator 5.052は両seedとも20件が一致します。違いはどちらも記録済みの差異か、コンパイルで止まる未対応です。oracleは`iverilog@13.0`が6件、`verilator@5.052`が14件、規格だけが10件です。
- 合法な480行をすべて1回実行しました（`coverage/interaction-qualification/progif-all-rows-20261114.json`）。kirimasimは全行、Icarusは57行、Verilatorは372行が一致します。
- kirimasimの実装を待つ6件の候補は、`77c27531437c`でもまだ未実装です。
- テストは12,344件、生成テストは5,797件になりました。カバレッジの割合は変わりません。

### 2026-11-14（Verilator 5.054を固定版へ移す間の扱い）

- それまでに追加するテストは5.054で確かめ、`verilator@5.054`を付けます。`tools/lint_metadata.py`、`tools/suite_stats.py`、`tools/coverage_depth.py`、`tools/suite_catalog.py`、`tools/behavior_coverage.py`が両方のリリースを扱い、Checkの新しいジョブ`verilator-5054`が`verilator@5.054`のテストを5.054で実行します。違反テストを実行カバレッジで数えるのは、`:oracle:`に書いたリリースの実行の場合だけです。
- 実行スクリプト（`tools/run_verilator.py`ほか）は変えていないので、保存済みの実行結果はそのまま有効です。カバレッジの数字は変わりません。
- 5.054のseed 1で、5.052を記録したテスト（作業中を含む3,060本）を一度実行し、3,047本が一致しました。残る13本は移行のときに条項から判断します。そのうち3本は、7.10.5が要求する有界キューのあふれの警告を5.054が標準出力に出すためで、移行のときに実行スクリプトでVerilatorの実行時の警告行を比較から除きます。

### 2026-11-14（テストのない要求のテスト）

- テストのない要求のうち、12.4.2.1・12.5.3（uniqueとpriorityの違反の報告）、9.7・13.4（processの制御とfunction）、3.13・10.8・20.10.1（名前空間、代入に準じる文脈、エラボレーション時の重大度タスク）の45件を対象に、テストの作成担当3体と、独立した検証担当3体で進めました。期待値は条項から決め、検証担当が全テストを規格から導き直しました。
- テストは41本（正常系23本、違反テスト18本）です。最初の検証で照合案4件が却下され、テストの補強（インラインのenumを返すfunction、inoutとoutputのアンパック配列の型なしパターン）と保留の登録で解消しました。欠陥とされたテストはありません。
- 31件の要求に対応を登録しました。functionの書込み可能な引数を呼べない文脈の要求は、違反テストでは例外の`const ref`が受理されることを確かめられないので、3本について保留にしました。ほかの13件は、ツールの裁量だけを述べる、診断の文面がツール依存、実行時にしか検出できない、読みが分かれるといった理由で対象外です。
- Verilatorは[移行中の固定版](simulator-differences.ja.md#verilator-5054-interim)の扱いで5.054を使い、`verilator@5.054`を17本、`iverilog@13.0`を7本に付けました。21本は規格だけです。kirimasim `77c27531437c`は31本が一致し、10本が未対応、1本（virtual interfaceを使うテスト）が失敗です。実行結果は`coverage/results/reqgap-20261114-*.json`です。
- Icarus Verilog 13.0の差異2件（エラボレーション時の重大度タスクの定数関数、定義名の再使用の受理）と、Verilator 5.054の差異を[差異一覧](simulator-differences.ja.md)に記録しました。

### 2026-11-14（virtual interfaceの要素を感度リストに置く違反テスト）

- 25.9は、virtual interfaceを通して届く要素を感度リストに使うことを禁じます。連続代入の違反テストしかなかったので、alwaysとalways_ffの先頭のイベント制御に置く違反テストを2本追加しました。独立した検証担当が、どちらも正しいと判定しました。
- always_combで要素を読むテストも作りましたが、検証で欠陥と判定し、外しました。always_combの暗黙の感度は読まれる式の最長の静的な接頭辞（9.2.2.2.1、11.5.3）で作られ、virtual interfaceを通るメンバーの選択は静的な接頭辞ではないので、感度に入るのは要素ではなく変数だと読めるからです。
- 要求`SV2023-25.9-EXTRACT-VIRTUAL-SENSITIVITY-TEXT`の受け入れ条件はalways_combの拒否も求めるので、この要求には対応を付けず、2本について保留を記録しました。カバレッジの数字は変わりません。
- Icarus Verilog 13.0はvirtual interfaceの宣言を受け付けず、Verilator 5.054は2本とも設計を受理し、kirimasim `77c27531437c`は未対応です。`:oracle:`は`spec`だけです。

### 2026-11-14（programのインスタンスを階層に置く方法のクロスモデル）

- 未精査だった第23章×第24章に、クロスモデル`program_hierarchy_instances`を加えました（[設計と結果](interaction-verification.md#program-hierarchy-instances)）。programのインスタンスを、入れ子の暗黙のインスタンス・入れ子の明示のインスタンス・トップや子のmoduleでの明示のインスタンス・トップレベルの暗黙のインスタンスとして置き、パラメータの既定値・インスタンスの指定・defparam、階層名と親の名前による書込み、相手のprogramの読取り、ポートを持つ入れ子のprogramが無視されること、最後のprogramの終了による暗黙の`$finish`を確かめます。合法66行から24件を選びました。
- 期待値は24.3、23.4、23.6、23.9、23.10、21.2.1.5から決めました。独立検算（`tools/qualify_progmod.py`）は階層を組み立ててから全66行を解釈し、すべて期待値と一致しました。kirimasimで正常対照5件が一致し、誤り7件をすべて検出しました。
- ref ポートの経路は、kirimasimが未実装なので外し、[実装待ちの一覧](cross-verification-followup.md#models-waiting-for-kirimasim)の8件目に加えました。
- kirimasim `77c27531437c`の全4,509件の単一実行は、4,017 pass・484 unsupported・8 failです。追加24件のうち20件がPASSで、4件は、パラメータを持ちポートのない入れ子のprogramをkirimasimが暗黙にインスタンス化しないものです。従来4,485件の状態は変わりません。113モデル・193章対・全選択ケースPASSは87モデルです。
- 固定Icarus 13.0とVerilator 5.054は24件とも一致しません。入れ子のprogramに未対応で、全programの終了後も実行を続けます。後者は[差異一覧](simulator-differences.ja.md#program-hierarchy-differences)に記録しました。24件のoracleは規格だけです。
- 合法な66行をすべて1回実行しました（`coverage/interaction-qualification/progmod-all-rows-20261114.json`、Verilatorは5.052）。kirimasimは58行が一致し、IcarusとVerilatorはどの行も一致しません。
- テストは12,411件、生成テストは5,821件になりました。

### 2026-11-14（6・7・8・9・11章のテストのない要求のテスト）

- 6・7・8・9・11章のテストのない要求140件を対象に、章ごとにテストの作成担当と独立した検証担当を置いて進めました。期待値は条項から決め、検証担当が全テストを規格から導き直しました。途中でセッションが再起動し作業ディレクトリが消えましたが、担当の記録に残ったコマンドを流し直して、照合案と判定を元どおりに戻しました。
- 60本のテストを追加し、41件の要求に対応を登録しました（6章16件、7章2件、8章3件、9章6件、11章14件）。検証で欠陥とされたテストは、修正して判定し直したもの（11章の書式1本）を除き、外しました。7章の`new[]`のサイズ式の文脈は、規格から一つの読みに決まらないので、テストを外しました。
- 6章の2本（無名の型の同値性、`$`のbinの組）は、修正の途中なので今回は含めず、修正と再判定のあとで加えます。
- 対象外とした要求は、ツールの裁量だけを述べるもの、結果が未定義・未規定のもの、回収の時期のように規格が決めない時点に依存するもの、違反の検出でしか示せないのに通常の要求として登録されているもの、実行時にしか検出できないものです。
- Verilatorは[移行中の固定版](simulator-differences.ja.md#verilator-5054-interim)の扱いで5.054を使いました。kirimasim `d1d8a1782d0a`は36本が一致し、20本が未対応、4本が失敗です。失敗の4本は、always_combの感度の範囲（2本）、型を書いたinterconnectの宣言の拒否、時間制御のないalwaysをデッドロックとしてエラーにすることで、どれもkirimasim（slang）が規格と異なる点です。実行結果は`coverage/results/reqgap2-20261114-*.json`です。
- kirimasimの実装を待つ8件の候補は、`d1d8a1782d0a`でもまだ未実装です。
- テストは12,471件になりました。

### 2026-11-14（拒否される設計でしか示せなかった要求）

- 所有者の承認を得て、2026-11-14の2回のテスト追加で種別が合わずに外した台帳の行を、[段階Cの規則](requirements-to-tests-method.md#51-restating-requirements-in-an-observable-form)に従って観測できる形にしました。要求IDと出典の範囲は変えず、`kind`・`behavior`・`acceptance`を書き直し、`source_note`に日付と理由を書き足しました。基準値もその理由を付けて書き直しました。
- 規格が違反としてしか示さない21行を、normalからerrorに変えました。9つのメソッド（realtoa、putc、キューのinsert・delete・push_front・push_back、動的配列と連想配列のdelete、並べ替えメソッド）の戻り値がvoidであること、7.3の脚注、宣言の初期化子や手続きのassignと連続代入の衝突、コンストラクタの中のタイミング制御、superやインタフェースクラスのハンドルを通したパラメータが定数でないこと、インタフェースのメソッドを実装するときのvirtual、インタフェースクラスの名前の衝突2件、6.20.5のspecparamの規則2件、連想配列全体を式に使うこと、enumの一方向の互換性です。同じ節の別の行がすでに扱う部分はその行に任せ、`source_note`にその行を書きました。
- 受理される形と拒否される形が混ざった7行を、2行ずつに分けました。reverse()とshuffle()とそのwith句、constのクラスハンドルとそれが指すメンバー、オブジェクトハンドルを通した値パラメータとその定数としての使用、localとprotectedのメンバーと外からの参照、書込み可能な引数を持つ関数の呼び出し場所とconst refの例外です。分母は12,298から12,305になりました。
- `SV2023-6.20.1-EXTRACT-NO-IMPLICIT-INSTANTIATION`はerrorからnormalに変えました。設計は合法で、規則は暗黙のトップレベルのインスタンスが無いことでしか示せないためです。`SV2023-6.19-EXTRACT-POST-CAST-ENCODING`は名前の値と次の増分に絞り、一意性の検査は`SV2023-6.19-EXTRACT-UNIQUE-ENCODINGS`に任せました。
- 3行はそのままにしました。6.18の`INCOMPLETE-BEFORE-DEFINITION`と6.3.1の`EVENT-NO-VALUE-STORAGE`は結果を規格が決めておらず、8.20の`VIRTUAL-PROTOTYPE`は引数と戻り値の型を扱う8.20のerrorの行と重なるためです。

### 2026-11-14（同じ日に変えた台帳の行のテスト）

- [同じ日の台帳の見直し](#2026-11-14拒否される設計でしか示せなかった要求)で観測できる形にした6・7・8・13章の41行を対象に、6章、7章、8章と13章の区画ごとにテストの作成担当と独立した検証担当を置いて進めました。
- 48本のテスト（違法系40本、正常系8本。うち2本はVPIのテスト）を追加し、39件の要求に対応を登録しました（6章10件、7章13件、8章と13章16件）。このうち5件は既存のテストだけ、または新しいテストと合わせて使っています。検証で欠陥とされたテストはありません。違法系はどれも違反が1つで、7.3の4つの脚注や13.4の3つの場所のように形が複数ある要求は、形ごとのテストを1組にしました。
- 2行は対応のないまま残りました。6.22.3の`INTEGRAL-COMPATIBILITY`は、受理される部分を別の行がすでに扱い、拒否される部分はerrorの行`DIRECTIONAL-COMPATIBILITY`が扱っているためです。8.26.1の`INTERFACE-BODY-LOCALPARAM`は、インタフェースクラスがVPIでどう見えるかを36〜41章が定めておらず、上書きのエラーはnormalの行に合わないためです。
- Verilatorは[移行中の固定版](simulator-differences.ja.md#verilator-5054-interim)により5.054で実行しました。Icarus Verilog 13.0とVerilator 5.054の差異を記録しました。kirimasim `d1d8a1782d0a`は44本が一致、3本が未対応、1本が不一致です。不一致は、superを通して読んだ値パラメータをpacked次元の境界として受け付けるもので（8.15）、kirimasim（slang）が規格と異なる箇所です。結果は`coverage/results/reqgap3-20261114-*.json`です。
- テストは12,519件になりました。

### 2026-11-14（整数型の代入互換性の行）

- 所有者の承認を得て、`SV2023-6.22.3-EXTRACT-INTEGRAL-COMPATIBILITY`を受理される部分に絞りました。すべての整数型は互いに代入互換で、変換では切り詰めが起こりうるという内容です。enumを宛先とする制約は、errorの行`SV2023-6.22.3-EXTRACT-DIRECTIONAL-COMPATIBILITY`に任せました。基準値もその理由を付けて書き直しました。
- `ch6/test_integral_types_assignment_compatible_without_cast`は、幅・符号・状態数の違う整数型どうしをcastなしで代入し、10.7と6.11.2から導いた変換後の値を確かめます。独立した検証担当が全値を導き直し、この行に対応を登録しました。
- テストは12,520件になりました。

### 2026-11-14（新しい固定版のslangの参考判定）

- kirimasimが2026-11-13にslangの固定版を6fbb158fから8ffdcdd8へ移したので、そのコミットのslangのドライバーをkirimasimのビルドのソースから作り、スイート全体に流しました。記録は`coverage/slang/slang-8ffdcdd8-20261114.json`です。これまでと同じく診断の補助で、どこにも数えません。
- 入力が変わっていないテストで判定が変わったものはありません。規格に合うテストのうちslangが拒否していた2本は、テストが変わったのでエラーなしになりました。2026-11-09より後に追加したテストでは、slangは規格違反の5本を受理し、規格に合う8本を拒否します。kirimasimが規格と異なる箇所と同じです。[slangの参考判定](slang-reference.md#results-of-2026-11-14)に一覧があります。

### 2026-11-14（テストのないVPIとDPIの要求）

- 35・37・38章と附属書Hのテストのない要求を5つの区画に分け、区画ごとにテストの作成担当と独立した検証担当を置いて進めました。同じ日の前半に外した6章のテスト2本も作り直し、検証し直しました。
- 31本のテスト（多くはVPIとDPIのテスト）を追加し、32件の要求に対応を登録しました（6章2件、35章と附属書H 4件、37章6件、38章20件）。VPIのテストの多くは、Icarus Verilog 13.0とVerilator 5.054では実行できません。ヘッダにAnnex Mの定数が無いか、VPIアプリケーションのシステムタスクを登録できないためです。そこで期待値は規格だけから導き、検証担当がすべての行と呼び出しを条項とAnnex K・Annex Mのヘッダから導き直しました。
- 検証で欠陥とされた2本を外しました。38.16が挙げない配列で`vpi_get_value_array`が失敗すると期待した1本と、nullで初期化したvirtual interfaceの式を37.29が決めない読み方で読んだ1本です。照合案は10件を却下しました。そのうち3件（35.7 EXPORT-TYPES、35.5.6.1 OPEN-IMPORT-ONLY、35.5.2 PURE-SIGNATURE）は、要求に違法系のテストでは示せない部分も含まれていたためで、その3本のテストは対応のないままスイートに残します。
- 約210件の要求は対象外にしました。違法な設計では示せない実行時のVPIのエラー、保護されたオブジェクト、Annex Dの`$save`/`$restart`、ツールに任された遅延のモデルや値、Annex Mに無い定数、図と詳細の記述が食い違う箇所です。
- テストは12,551件になりました。

### 2026-11-14（3〜5・8〜13・16〜22・30・31・33章のテストのない要求）

- 3〜5章、8〜13章、16〜18章、19・20章、21・22章、30・31・33章のテストのない要求を6つの区画に分け、区画ごとにテストの作成担当と独立した検証担当を置いて進めました。検証担当が直せる理由で却下したテストと照合案は、作成担当が直し、検証し直しました。
- 79本のテストを追加し、74件の要求に対応を登録しました。ほかに12件は、候補のテストが要求を満たさない理由を保留として記録しました。欠陥とされた2本を外しました。`$recrem`の制限の和が負であることの違法系テスト（31.3.6は負のタイミングチェックのオプションなしではエラーとしない）と、`##`の左結合のテスト（足した`or`がpropertyの`or`とも読め、そう読むとcover propertyが違法になる）です。
- 約330件の要求は対象外にしました。回収の時期や規格が決めない値に依存するもの、負のタイミングチェック・パルスの制限・ライブラリのmapファイルのようなツールのオプションが要るもの、1回の実行では示せないコンパイルの手順、実行時にしか検出できないエラー、唯一の観測の方法と種別が合わない行（Table 19-2と19-4の「No」の欄、合法な場合も含むerrorの行など）です。
- テストは12,630件になりました。

### 2026-11-15（種別が合わずに外した要求）

- 所有者の承認を得て、2026-11-14のテスト追加で、行の種別がその唯一の観測の方法と合わずに外した台帳の82行を、[段階Cの規則](requirements-to-tests-method.md#51-restating-requirements-in-an-observable-form)に従って観測できる形にしました。要求IDと出典の範囲は変えず、`kind`・`behavior`・`acceptance`を書き直し、`source_note`に日付と理由を書き足しました。行ごとの判断はAIの担当が規格の本文から下書きし、Claude Opus 5.5（AI）が確かめました。人による独立したレビューではありません。基準値もその理由を付けて書き直しました。
- 27行の種別を変えました。24行は、規格が違反としてしか示さないので、normalからerrorにしました。そのうち17行は表19-2と表19-4で「No」の欄です。19.10のoptionの構造体にはその階層のメンバーが無いので、そこでの代入は誤りと読みました。3行はerrorからnormalにしました。乱数化した連想配列のサイズとキー、`repeat`のproductionの回数、書式指定のフィールド幅で、違反の側は実行時の値か、別の行がすでに扱っています。
- 26行は、示せる部分に絞りました。もう一方の部分はすでにある行に任せ、`source_note`にその行を書きました。15行では任せた先が別の節の行で、2026-11-14の7.8と6.22.3と同じ扱いです。絞った行のうち3行はerrorからnormalに変わりました。
- 受理される形と拒否される形が混ざった27行を、2行ずつに分けました。分母は12,305から12,332になりました。
- 2行はそのままにしました。3.12の`PRE-SIMULATION-ERROR`はすべてのコンパイル時エラーにかかる規則で、1本の違法系テストでは示せません。8.20の`VIRTUAL-PROTOTYPE`は、引数と戻り値の型を扱う8.20のerrorの行と重なります。
- `SV2023-19.7-EXTRACT-CROSS-RETAIN-SCOPE-TEXT`の受入条件は、coverpointの階層の誤りとして新しいerrorの行を指すようにしました。内容は変えていません。

### 2026-11-15（台帳の変更で理由が消えた保留）

- 所有者の承認を得て、既存テストへの保留32件を外しました。どれも、テストが観測していないと述べていた要求の部分が、同じ日の台帳の変更で行から外れたか、別の行に移ったものです（受理される形に絞った行の、拒否の側など）。変えた行に付いていた保留112件をAIの担当が分類し、Claude Opus 5.5（AI）が確かめました。人による独立したレビューではありません。
- 80件は残しました。理由が書き直した行にもまだ当てはまるもの、テストが行の種別に合わなくなったもの、期待出力やoracleについての保留です。`SV2023-9.2.2.3-EXTRACT-LATCH-COMB-RULES`への1件は、理由に挙げた部分が、任せる先の行を書かずに行から落ちたので残しました。
- 外した保留は、元の説明と外した理由を付けて`tools/matching_kit/lifted-holds-20261115.json`に記録しました。保留を外しても対応付けは増えません。テストは、独立した検証担当が認めた後にだけ対応付けます。

### 2026-11-15（同じ日に変えた台帳の行のテスト）

- 同じ日の台帳の変更で書き直した行と、そこから分けた行を、3〜10章、13・30・35章、16〜18章、19・20章、21・22章の5つに分け、それぞれ作成担当と独立した検証担当で扱いました。表19-2と表19-4の行は生成器で作るので、別に続けます。
- テストを80本追加し、84要求を新たに対応付けました。そのうち28要求は既存のテストだけで対応付けています。ほかに2件、候補のテストが要求を検証しない理由を記録しました。13・30・35章の検証担当は、名前の無い仮引数の違法系テスト2本が、プロトタイプでも名前の無い仮引数を拒否するために規則の診断と区別できないシミュレータを数えていたことを見つけました。`:oracle:`をspecにしてから認めています。
- 4行は対象外にしました。8.20の`INITIAL-EXTENDS-EXCLUSIVE`は、同じ行で8.20の別の規則にも違反せずには破れません。20.6.3の`ISUNBOUNDED`、20.16の`PLA-OUTPUT-VARIABLE`、20.6.2の`BITS-DYNAMIC-RESTRICTIONS`は、候補のテストにoracleについての保留が残っていて、新しいテストでも同じ理由に当たります。
- tests/ch3、tests/ch5、tests/ch22に入った新しいファイルで、ディレクトリ全体を読む既存のテスト13本の入力の指紋が変わりました。Icarus Verilog 13.0、Verilator 5.054、kirimasimで実行し直して対応を更新し、その理由を付けて基準値を書き直しました。
- テストは12,710件になりました。

### 2026-11-15（カバレッジオプションの階層とインスタンス名）

- 20本のテストを追加し、19要求に対応付けました。表19-2・19-4のNoの17欄、`set_inst_name`での名前変更と、covergroupだけに呼べる制限です。生成器は表と19.10の暗黙のoption構造体を照合します。別のAIが作成したテストと照合案をCodexが独立に検証しました。人による独立したレビューではありません。違法系19本は意図した違反が1つだけで、その行を除いた設計がすべてVerilator 5.054のlintに通り、診断の正規表現はその違反行を指します。
- 生成した17本のoracleはspecのみです。Icarusの拒否は意図した規則ではなくcovergroup未対応によるもので、Verilatorは警告だけで受理します。違法な`set_inst_name`の2本だけがVerilatorのseed 1と73で固定版の拒否を再現し、ANDグループとして実行確認が1要求増えます。正常系の名前の読取りは規格から期待値を導いており、kirimasimは未対応です。

### 2026-11-15（要求カバレッジ履歴の重複一覧）

- 所有者の承認を得て、mainとresultsの履歴を同じ参照形式にしました。同一の`executed`一覧は最初の出現時だけ残し、以後は`same_as_sha256`で参照します。既存のmainの59回分は58,393,684バイトから18,669,334バイトになり、圧縮・復元の往復で全内容の一致を確認しました。件数・割合・分母と、過去のgitコミットは変えていません。
- resultsの30回分も28,250,188バイトから22,752,020バイトへの変換と完全な復元を検証しました。resultsの保存ファイルは、この変更を含むコミットでNightlyを実行したときに更新します。不明な参照は書込み前にエラーにし、元のファイルを保持します。重複一覧、最初の一覧のあるスナップショットが除外される場合、不明な参照の3件の回帰テストを加えました。

### 2026-11-15（ゲート強度とイベント配列の添字）

- 6本を追加し、未対応の6要求に対応付けました。新しい生成器は、表28-1の該当する分類と表28-2を照合し、nand・or・xnor・xorの非対称な強度対と、pull源の例外を含む全14種のゲートの既定強度を確認します。別のイベント配列テストでは、待機式の添字だけを変えても発火しないことを観測し、その後の明示的なトリガで両方の待機が働くことを確認します。
- 作成者とは別のCodex検証担当が、期待値の全行を独立に導き、照合案を検証しました。AIによる検証であり、人による独立したレビューではありません。動的配列のサイズ式の案は、longintの幅が中間演算へ伝播する前提を7.5.1・10.8・11.8.2から一意に確定できず、今回は外しました。既存テストと保留は変えず、既存の対応済みテスト5,799本の入力ハッシュも変わっていません。
- 強度の5本はIcarus Verilog 13.0、イベントの1本はVerilator 5.054をoracleに記録しました。Verilatorはseed 1と73の両方で再現しています。`coverage/results/strength-events-20261115-*.json`の結果は、Icarusが5 pass・1 known、Verilatorが両seedとも1 pass・5 known、kirimasim `d1d8a1782d0a`が6 passです。

### 2026-11-15：継承された予約語集合の全語を確認

- 5種類の`begin_keywords`について、継承された予約語と1364-2001-noconfigの全予約語を確認する違法系804本を生成して追加しました。既存の各版の追加語145本は変更せず、合わせて22.14.3・22.14.4・22.14.6〜22.14.8の123・113・221・244・248語を網羅します。5つのAND区画は、単一の保存実行で全メンバーが合格することを求めます。要求の定義と分母は変更していません。
- 作成者とは別のAI検証担当が規格の表から集合を独立に再構成し、全生成ケースを検証して照合案5件をacceptとしました。人による独立したレビューではなく、`:spec_check: ai`は維持します。保留中の単語1個だけの既存テストは含めず、その保留も維持しています。
- [保存証跡](../coverage/README.md)はIcarus Verilog 13.0とkirimasim `d1d8a1782d0a`で各949 pass、Verilator 5.054のseed 1・73で各947 pass・2 knownです。Verilatorは2009・2012モードの`global`を受理します。新規の`include`の3本での未対応診断はoracle登録から除外しました。期待値は規格に基づき、既存のテストやoracleの固定版は変更していません。

### 2026-11-15：ゲート配列の境界と曖昧な強度の和集合

- ゲート配列の端子幅が不正な56本、範囲とスカラ共有が合法な5本、H/Lの強度16組と既知値のまま強度が複数ある範囲4組、計81本を生成して追加しました。強度の20本はX/Z制御、独立した源の観測、単一強度strong0・supply0の対照を含み、1つの完全なAND対応を構成します。残る61本は、要求全体の確認に足りない観測を対応付けへ数えず、回帰テストを拡充します。要求の定義・分母・既存の保留は不変です。
- 別のAI検証担当が規格から全期待行を独立に導出しました。合法25本は入力変異を全て検出し、違法56本は不一致の幅だけを直すと全てコンパイルできました。人による独立レビューではなく、`:spec_check: ai`は維持しています。
- [保存実行](../coverage/README.md)はIcarus Verilog 13.0とkirimasim `d1d8a1782d0a`で各81 pass、Verilator 5.054のseed 1・73で各39 pass・42 knownです。20本は不正な出力幅の受理、残る22本は4値・強度の観測です。既存のテストとoracle固定版は変更していません。

### 2026-11-15：関数結果の添字範囲とVPI配列の同一性

- 非ゼロ・両方向・負・単一要素・65ビットの6範囲、符号の有無、パッケージ関数と非nullのクラス参照の連鎖について、関数呼出し結果を直接選択する24本を追加しました。端点・部分選択、範囲の問い合わせ、呼出し結果の直接の10進表示で、宣言された添字と符号を確認します。Verilator 5.054の両seedとkirimasimで期待値を再現しました。
- gate・switch・UDP配列の5範囲、計15本をVPIで観測するテストを追加しました。実際の両端・個数・整列した添字、親配列と添字検索の同一性、各要素の端子値を観測し、単独primitiveに配列添字が無いことも確認します。要素名と反復順序は固定しません。名前の無い採取ブロックにはローカル宣言を置かず、37.12によりVPIの呼出しスコープをmoduleに保って相対検索します。15本は範囲の要求に対する完全なAND対応です。関数結果の行はnullアクセス制限も含むため、関数24本は回帰追加だけとします。要求の定義・分母・既存テスト・保留は不変です。
- 別のAI検証担当が全384期待行を独立に導出しました。標準ヘッダを使った独立mockグラフはC11/C++17で一致し、664件の故障を検出しました。私有の関数入力変異24本も、実際のVerilatorの出力が変化しました。mockの成功はシミュレータの実行確認やoracleには数えません。固定版はVPIの15本をビルドできず、kirimasimはCコードを読み込めないため、新しいAND対応の実行確認は未達です。[保存証跡](../coverage/README.md)を参照してください。人による独立レビューではなく、`:spec_check: ai`は維持しています。

### 2026-11-15：関数引数の受渡しと定数呼出しの文脈

- 幅1・8・32・33・65、符号の有無について、合法な回帰テスト60本を生成して追加しました。runtimeの30本はoutput・inout・refによる更新と、実引数を変更しないinput呼出しを比較し、呼出し前後の値と独立した返値を表示します。定数呼出しの30本はmodule・package・static class、リテラル・パラメータの実引数、算術シフト、定数評価とruntimeの対照を含みます。nested定数呼出しに関数ローカル変数を渡さず、パラメータだけを使います。合法テストをerror要求へ対応付けることはしていません。
- 別のAI検証担当が全570期待行を独立に導出し、保存実行4件を照合しました。私有のソース変異60件を実際のVerilator実行で全検出。Verilator 5.054のseed 1・73とkirimasim `d1d8a1782d0a`は全60本が一致し、Icarus Verilog 13.0はmodule・packageの定数呼出し20本が一致しました。残る40本は未対応です。[保存証跡](../coverage/README.md)を参照してください。人による独立レビューではなく、`:spec_check: ai`は維持しています。

### 2026-11-15：Nightlyのパーサ取得失敗

- パーサのfetchを最大3回、5秒・10秒の間隔で再試行します。参照先の不在、認証・アクセス権、通信・サービス、未分類の固定ラベルだけを出し、非公開の値やそこから得た情報は表示しません。作業先の準備とcheckoutの失敗は分け、再試行を使い切るとジョブは失敗します。回帰テスト7件がワークフローの実際のステップを偽のGitで動かし、回復・試行上限・不正なパス・既定のref・出力の秘匿を検査します。シミュレータは実行しておらず、Nightlyでの回復は未確認です。

### 2026-11-15：Nightlyの取得処理を分けて診断

- 次のNightly全体を待たずに現在の取得処理を確認する、手動の`Parser checkout diagnostic`ワークフローを追加しました。Nightlyから直接取り出した本体・パーサの取得スクリプトを、同じリポジトリのシークレット、読取り専用権限、runnerイメージで実行します。シミュレータのビルド・実行、生ログのアップロード、resultsブランチの変更は行いません。
- 回帰テストが診断のwrapperを偽のGitで実行し、3回目での回復、失敗継続時の終了コードの伝播、トークンの設定隔離と匿名認証の比較、非公開の値が公開出力に出ないことを確認します。実環境の診断で成功しても、確認できるのは現在取得できることまでで、過去の直接原因や次回Nightly全体の結果を特定したことにはなりません。
- 2026-11-15の通常・トークン隔離・匿名の診断はすべて、パーサのfetchを3回試して「認証またはリポジトリへのアクセス」の分類で失敗しました。実行リンクは[Nightlyの確認状況](nightly-results.md#latest-verified-checkpoint)にあります。再試行では回復せず、取得先の設定とアクセスを引き続き調べる必要があります。シミュレータのビルド・実行はしていません。

### 2026-11-15：パーサの取得先と読み取り認証を修正

- 依存先の設定と、取得だけを行うSSH鍵の照合により、CIのパーサ取得先が現在の依存先と食い違っていることを確認しました。取得先を修正し、パーサにはテスト用リポジトリに限定されたトークンの代わりに、専用の読み取り専用deploy keyを使います。パーサの参照先と取得先ディレクトリの指定は維持しました。
- 鍵が読めるのは依存先1件だけです。固定したGitHubのホスト鍵、対話しない認証、権限0600の鍵ファイルを使い、終了時には成功・失敗にかかわらず鍵ファイルを除去します。回数制限のある再試行と生ログの秘匿は維持します。診断は鍵の認証と取得先への適合だけを報告し、非公開の値を出しません。
- `20114a39`の[修正後の取得診断2回](nightly-results.md#latest-verified-checkpoint)はいずれも成功しました。シミュレータのビルド・実行はしていません。必須14チェックと全体の単体テスト1,483件が合格し、追加した鍵照合のケースは対象10件の実行で合格しました。パーサのshellcheckは合格、ワークフローのlintには新規指摘がありません。Nightly全体の確認は別途必要です。

### 2026-11-15：動的配列・連想配列の要素参照

- 幅1/8/32/33/65、符号の有無、8種類の更新を組み合わせた80本を生成して追加しました。動的配列の拡張・縮小コピー、同値の全体代入、削除・再確保と、連想配列の参照先キーの削除・再挿入、全削除では、古い参照の書込みが新しい格納先へ届かないことを確認します。別の動的要素の更新と別の連想キーの削除は参照を保つ対照です。失効前の書込みと呼出し側の表示で即時の共有も確認します。時刻0/1/2/3/4を分けて更新・参照への書込み・全要素の観測を行い、joinで完了を待つため競合はありません。
- 別のAI検証担当が全1,370期待行を独立に導出し、80本すべてを承認しました。独立したcell・schedulerモデルでは240件の誤動作を検出。成功したbaseline16本を各2種類変異させ、実際のVerilatorで32件すべてをコンパイル・実行し、出力不一致として検出しました。mock・モデルの成功をシミュレータ実行へ数えていません。最終4証跡の320入力指紋とrunnerhashも照合しました。人による独立レビューではなく、`:spec_check: ai`は維持しています。
- [保存証跡](../coverage/README.md)は、Verilator 5.054の両seedで各16 pass・64 known、kirimasimで50 pass・30 unsupported、Icarus Verilog 13.0で80 knownです。Verilatorの値の差異34本は、古い参照の書込みが新しい格納先へ届く24本と、65 bit参照の最初の書込みが呼出し側へ届かない10本です。ほかの30本は連想配列要素のref actualが未対応です。新oracleは一致した16本だけです。

## 2026-11-16

- [Mac での速度比較](simulation-speed-20261116.ja.md)：kirimasim 0.1.0 と作業開始時に取得した Icarus 14.0 devel を、release の既存12本と規格由来の X/Z ベンチ1本で測定しました。13本すべてが5回の出力検査を通過。基線を差し引いた時間の幾何平均比は1.065（kirimasim/Icarus）で、各ベンチの比と全サンプルを保存しています。その後に[WSL2の結果](simulation-speed-wsl2-20261116.ja.md)を受領し、別負荷つきの参考値として保全しました。

- [性能の原因調査](simulation-speed-analysis-20261116.ja.md)で、広幅のbit単位処理とVMの反復型取得を確認しました。別の試作で広幅約74%、ゲート／UDP約19%、メモリ約15%の時間削減を実測。正式採用は未実施で、simulator全体CIとWSL2での検証が残ります。

- [WSL2の追加結果](simulation-speed-wsl2-followup-20261116.ja.md)を `ee544e7f` で受領。再測定286実行と試作176実行を再照合し、全13本の出力・カウンタは正式版/Mac試作と一致しました。Linuxの試作は広幅51.4%、ゲート15.7%、メモリ14.2%、NBA18.6%、待機14.0%短縮。正式版再測定は幾何平均1.220ですが途中で外部ctest/UVMが重なり、2回目の参考記録として保全しています。

### 広幅値の境界回帰テスト

- `wide_paths` に255・256・257・511・512・513ビットを追加し、代入・変換6本、パック選択12本、式12本、サブルーチン12本の計42本を加えました。既存の参照モデルと生成済み12,441ファイルは不変です。スイートは13,842本、うち生成は6,949本になりました。
- 期待値の根拠はIEEE 1800-2023の6.11.2、7.4.1/7.4.5、10.7、11.4/11.5.1、13.3〜13.5.2です。word境界をまたぐ全値、符号とX/Zの拡張、切詰め、周辺ビットを保つ書込み、63/64/65と幅以上のシフト、連結、比較、引数・戻り値の受渡しを観測します。新しい期待値は既存の規格由来モデルで導出し、シミュレータの出力は検証だけに使いました。
- [保存実行](../coverage/README.md)はIcarus Verilog 13.0が30 pass・12 known、Verilator 5.054はseed 1と73で各18 pass・24 knownです。両者の成功を合わせると全42本を確認できます。未変更のkirimasim 0.1.0（`cfa2ccd75989`）では4回とも42本すべて一致しました。各テストについて、上位wordの欠落・符号拡張の誤り・word境界をまたぐ書込みの誤りを入れた私有の変異版も実行し、元の42本は成功、変異42本はすべて出力差で検出しました（[検査記録](../coverage/qualification/wide-boundaries-20261116.json)）。AIによる確認で、人による独立レビューではなく、`:spec_check: ai`を維持しています。

## 2026-11-17

- ランダム検証へ、範囲外・未知添字を含むパック値の読書き列 `packed_bounds_sequence` と、パック構造体のフィールドコピー・更新・全体シフト `packed_field_sequence` を明示指定のモデルとして追加しました。選べるモデルは15種類、既定は13種類・Nightlyは96ケースのままです。以前の既定の3つのmanifestと生成結果はhashを維持しています。[範囲・検証・replay](random-cross-verification.md#opt-in-packed-profiles)に記録しました。
- 新しくビルドしたkirimasim `c152d237ac8d` とIcarus Verilog 13.0で、3つのseedの計288ケース（各8操作）が全件一致しました。公開した96ケースの保存コーパスのreplayも両方で一致し、参照ドリフトはありません。8種類の実ソース変異を両方で検出し、元の対照は成功しました。参照値は別の宣言添字辞書とA/B面の計算でも検算しています。ランダム実行は固定スイート13,842本・要求設計カバレッジ92.67%とは別集計です。

## 2026-11-19

- 32/33・64/65・128/129ビットのビット集計回帰テストを48本追加しました。既知値とX/Zの個数、逐次更新、onehot・未知値の判定、符号付き関数結果、パック構造体、広幅の可変制御引数、定数式による型の幅を確認します。参照値は20.9に従う文字ごとの集計から求め、既存テスト・期待値は変更していません。固定スイートは13,890本、うち生成テストは6,997本です。
- 各48本を実行した4つの[保存記録](../coverage/README.md)は、Icarus Verilog 13.0が45 pass・3 known、Verilator 5.054がseed 1と73で各18 pass・30 known、kirimasim 0.1.1 `441dddbd0fcd`が48 passです。固定版oracleはIcarusの45本とVerilatorのみの3本で全48本を確認し、4値ケースへVerilatorは登録していません。関数返り値を直接渡す3本の差は[差異一覧](simulator-differences.ja.md#bitvector-queries-20261119)へ記録しました。

- 配列形状の照会を32/33・64/65・128/129ビットで確認する60本を追加しました。パックとアンパックの次元順、入れ子のtypedefの展開、負・非ゼロ・単一要素の境界、定数式の型幅、無効な次元、動的配列・キューの変化を対象にします。コンテナ全体の実行時`$bits`は12本へ分離し、その未対応が形状の観測を隠さないようにしました。固定スイートは13,950本、うち生成7,057本で、既存テスト・期待値は変更していません。
- 独立したAI検証担当が、期待値を見る前に実際のソースと規格本文から714行すべてを再計算しました。各60本の保存記録7件は、Icarus13.0が60known、Verilator5.054がseed1と73で各30pass・30known、kirimasim0.1.1 `441dddbd0fcd`が4回とも48pass・12unsupportedです。一致した30本だけにVerilatorの固定版oracleを登録し、残る30本はspecのみです。[差異一覧](simulator-differences.ja.md#array-shape-queries-20261119)と[保存証跡](../coverage/README.md)を参照してください。

- 63/64/65・127/128/129ビットと両方向のストリーミング境界テスト96本を追加しました。幅の広い先への右側ゼロ埋め、通常の符号付き代入との対照、複数フィールドへの逆展開、長い入力の消費、型・省略時の区画幅、入れ子、パック構造体のX/Z、降順の固定配列を確認します。参照値は既存の規格由来の置換へサイズ・集約型の規則を組み合わせています。固定スイートは14,046本、生成は7,153本で、既存テスト・期待値は変えていません。
- 各96本の保存記録7件は、Icarus Verilog 13.0が96 known、Verilator 5.054がseed 1と73で各61 pass・35 known、kirimasim 0.1.1 `441dddbd0fcd`が4回とも96 passです。一致した61本だけにVerilatorのoracleを登録し、残る35本はspecのみです。独立したAI検証担当が期待値・作成側モデルを開く前に540行すべてを再計算しました。[差異一覧](simulator-differences.ja.md#stream-boundaries-20261119a)と[保存証跡](../coverage/README.md)を参照してください。

- 入れ子のパック配列に192本を追加しました。32/33・64/65・128/129ビット、各次元の両方向、内側の添字がずれた範囲と0始まりの対照を組み合わせています。ビット書き込み、重なる17ビット区画のコピー、配列全体と選択語の符号、範囲をはみ出すX/Z書き込み、無効添字からの復帰で、全体と選択値を観測します。参照計算は処理系の格納方法ではなく宣言した添字を使います。固定テストは14,238本、うち生成7,345本です。従来のテストと期待値は変えていません。
- 各192本の[保存記録](../coverage/README.md)7件では、Icarus Verilog 13.0が192 known、Verilator 5.054がseed 1と73で各144 pass・48 known、kirimasim 0.1.1 `441dddbd0fcd`が4回とも50 pass・142 failです。添字をずらした96本は2 pass・94 fail、0始まりの96本は48 pass・48 failです。一致した2値の144本だけにVerilatorのoracleを登録しています。独立AIレビューは3,456期待行を、別々に封印した二組で確認しました。元の96本はその期待値・モデルとの比較前、追加の0始まり96本はその組の期待値・モデルとの比較前に規格とソースから計算しています。後の組を読む時点では元のモデルを確認済みです。[差異一覧](simulator-differences.ja.md#packed-lanes-20261119b)を参照してください。

- 実行時の広い除算・剰余に72本を追加しました。63/64/65・127/128/129・255/256/257ビットと符号の有無を組み合わせ、小さい除数、2の冪、端値、固定幅の桁あふれ、配列への複合代入を確認します。期待値は0方向に切り捨てる整数除算と被除数の符号を持つ剰余です。記録した`+nonce=1`を両オペランドへ反映し、全入力・結果、添字の評価回数、隣の要素、直接計算の対照を観測します。固定テストは14,310本、うち生成7,417本です。従来のテストソースと期待値は変更していません。
- 各72本の[保存記録](../coverage/README.md)7件では、Icarus Verilog 13.0が63 pass・9 known、Verilator 5.054がseed 1と73で各71 pass・1 known、kirimasim 0.1.1 `441dddbd0fcd`が4回とも全72本に一致しました。Icarusの一致63本とVerilatorだけの一致9本により全件を固定版処理系で照合しています。独立AIレビューは期待値と作成側モデルを開く前に、実ソースと規格から1,410期待行を再計算しました。[差異一覧](simulator-differences.ja.md#division-boundaries-20261119c)を参照してください。

- 4値の境界テスト54本を追加しました。63/64/65・127/128/129・255/256/257ビットで、ベクトル全体の真偽、ビット演算、リダクション、等値と右側だけのワイルドカード、条件の併合、符号付きシフトを確認します。格納語の境界周辺にX/Zを置き、既知値の対照と、演算前・結果保存時の2値変換を別々に観測します。シフト量は65ビットすべてを保ち、bit 32が既知の1の場合とbit 32/64が未知の場合も含みます。固定テストは14,364本、うち生成7,471本です。従来のテストと期待値は変更していません。
- 各54本の[保存記録](../coverage/README.md)7件では、Icarus Verilog 13.0が45 pass・9 known、Verilator 5.054がseed 1と73で各54 known、kirimasim 0.1.1 `441dddbd0fcd`が4回とも54本すべてに一致しました。一致したIcarus45本だけにoracleを登録しています。全件が4値で、Verilatorのoracleを付けたものはありません。独立AIレビューは修正済みの実ソースから、期待値や作成側モデルを開く前に14,651行を再計算しました。[差異一覧](simulator-differences.ja.md#fourstate-boundaries-20261119d)を参照してください。

- 実行時の演算と計算幅に90本を追加しました。63/64/65・127/128/129・255/256/257ビットと左オペランドの符号の有無を組み合わせます。乗算、繰上がり、借り、単項マイナス、符号の混在について、直接の倍幅結果、狭い語への保存、型変換、自己決定の連結、明示した符号の対照を比較します。記録した`+nonce=1`を両入力へ反映し、全入力・中間値・上位語・式の幅を観測します。固定テストは14,454本、うち生成7,561本です。従来のテストと期待値は変えていません。
- 各90本の[保存記録](../coverage/README.md)7件では、Icarus Verilog 13.0、seed 1と73のVerilator 5.054、4回のkirimasim 0.1.1 `441dddbd0fcd`がすべて全90本に一致しました。固定版oracleにはIcarusの一致90本を使っています。独立AIレビューは、期待値と作成側の関数を開く前に、別の型付き式評価器で実ソースの7,380出力行を再計算しました。[文脈の対照](simulator-differences.ja.md#arithmetic-context-20261119e)を参照してください。

- 実行時の整数べき乗に72本を追加しました。63/64/65・127/128/129・255/256/257ビットと底の符号の有無を組み合わせ、正と負の指数、65ビット全体の指数値、明示したX/Zを確認します。直接の倍幅結果、狭い語への保存、最後の2値変換を比較します。記録した`+nonce=1`は既知の最下位ビットだけへ反映し、他のX/Zは保ちます。固定テストは14,526本、うち生成7,633本です。従来のテストと期待値は変更していません。
- 各72本の[保存記録](../coverage/README.md)7件では、Icarus Verilog 13.0が54 pass・18 known、Verilator 5.054がseed 1と73で各36 pass・36 known、kirimasim 0.1.1 `441dddbd0fcd`が4回とも全72本に一致しました。一致したIcarus54本だけにoracleを登録しています。負の指数・未知値の36本は4値で、Verilatorのoracleはありません。独立AIレビューは期待値や作成側の関数を開く前に3,924出力行を再計算しました。[差異一覧](simulator-differences.ja.md#power-boundaries-20261119f)を参照してください。

- 32/33・64/65・128/129・255/256/257ビット、符号付き・符号なしの数値文字列180本を追加しました。10進・2進・16進・8進の読取り、整形、往復、フィールド幅の上限、不正入力時の値の保持を、全値と代入数で確認します。文字列の`putc`を使う元の90本と、同じ位置へ添字で代入する対照90本は、ともに`+digit=1`を記録します。入力文字列は処理系の整形とは別に用意します。固定スイートは14,706本、うち生成7,813本となり、従来のソース・期待値は不変です。
- 各180本の[実行記録7件](../coverage/README.md)で、Icarus 13.0は36 pass・144 known、Verilator 5.054はseed 1と73で各20 pass・160 known、kirimasim 0.1.1 `441dddbd0fcd`は4回とも180 passです。固定版oracleはIcarusの添字代入36本とVerilatorの元の2値10本に登録し、残る134本はspecのみです。独立AIレビューは5,688期待行を、元の90本と追加対照90本の別々の封印から確認しました。追加対照の導出前には元のモデルを既に見ていますが、それぞれの期待ファイルとの比較より先に導出しています。[差異](simulator-differences.ja.md#wide-scan-20261119g)も記録しています。

- 63/64/65・127/128/129・255/256/257・511/512/513ビットの、静的な代入先への非ブロッキング代入192本を追加しました。語全体、境界をまたぐ17ビット部分選択、順序のある重なり、固定配列を、bit/logicと即時・代入内遅延で組み合わせます。予約後に入力と実行時の位置を変え、Active、次の時刻のActive、更新完了を区別して観測します。固定スイートは14,898本、うち生成8,005本となり、従来のソース・期待値は不変です。
- 各192本の[実行記録7件](../coverage/README.md)で、Icarus Verilog 13.0は192 pass、Verilator 5.054はseed 1と73で各192 known、kirimasim 0.1.1 `441dddbd0fcd`は4回とも192 passです。代入先がbitでも全ケースでX/Zの入力を観測するため、Verilatorのoracleは登録しません。独立AIレビューは期待ファイルや作成モデルを見る前に、実際のソースと予約・型の規格から5,280期待行を導出しました。[差異と範囲](simulator-differences.ja.md#nba-boundaries-20261119h)を記録しています。

- 固定べき乗の参照式を再利用し、任意の既知値・X/Z、底と指数の符号・幅、代入先の文脈、最後の格納を変える`integral_power_context`を明示指定のランダム探索へ追加しました。計16モデルから選べますが、既定13モデルとNightlyの96ケースは維持します。従来のモデル選択・seedの代表9組で生成バイトのhashを保ち、固定スイートの本数と要求カバレッジには加算しません。
- 3シードの各8ベクトル、計288プログラムを実際のCLIで各4回実行し、別に解決・ビルドした`a6222f0656d4`のkirimasim 1,152実行が全てpassです。Icarus 13.0は240 pass・48 known、Verilator 5.054は2値のみ23本が2つの初期化seedで全てpassで、各seedの4値265本は除外しています。[検査と再現](random-cross-verification.md#opt-in-power-profile)で判定2,016件と実シミュレータ呼出し1,486回を区別し、非PASSの比較の非ゼロ終了と証跡を維持します。
- 独立AIレビューは以前の固定べき乗モデルを知っていることを明示し、別々に封印した三組の18,432期待行を確認しました。新たな単体13件は境界・別の二乗法・入力検証・保存再現と参照式変更の検出、対照16本とコンパイル・正常終了する変異32本は有限の観測の検査です。人によるレビューや全入力の証明ではなく、従来の固定入力・ランダム証跡・要求対応・分母・保留・baselineは不変です。

- 255/256/257・511/512/513ビットの型付きメモリファイル138本を追加しました。既存の作成・参照処理を23通りの固定構成で再利用し、通常語・enum、bit/logic、2進・16進、既知値・X/Z、全体・中間・単一の書出し範囲、宣言方向、順方向・逆方向の読込みと未更新領域を確認します。独立した正規入力も読むため、書出しと読込みの同じ誤りによる往復の一致だけに依存しません。固定スイートは15,036本、うち生成8,143本で、従来のソース・期待値・有限モデルの行と要求対応は不変です。
- 各138本の[記録7件](../coverage/README.md)で、Icarus Verilog 13.0は90 pass・48 known、Verilator 5.054はseed 1と73で各138 known、kirimasim 0.1.1 `a6222f0656d4`は4回とも138 passです。一致したIcarus90本だけにoracleを登録します。独立AIレビューは修正済みv3のソースから、期待ファイルや作成モデルを見る前に12,654行を導出しました。私有の旧v2で見つかった検査器の問題と修正過程を保管し、138本の期待値は変えていません。[差異と検査器の範囲](simulator-differences.ja.md#memory-file-boundaries-20261119k)を記録しています。

- 保存したランダムの整数の負乗の探索結果から、対照16本を追加しました。底ゼロ・一・符号付きマイナス一・符号なし三と、独立した符号付き3/8/32/65ビットの指数、負の下限と隣の値を組み合わせます。実行時の`+nonce=1`から底を作り、指数の既知の1ビットを変えます。ゼロの底でXを要する4本と、既知値だけの12本を分けています。固定スイートは15,052本、生成8,159本です。従来のテスト・補助ファイルの全バイトと要求対応は不変です。

- 255/256/257・511/512/513ビットの条件演算・比較312本を追加しました。各幅で条件演算32通りと比較20通りを固定し、既存の規格に基づく作成・参照処理と広いリテラルの整形を再利用します。従来の有限モデルの行・要求対応は変えません。固定15,364本、生成8,471本となり、従来のテスト・補助ファイルの全バイトを維持します。

- 整数の負乗の定数・実行時を対にする16本を追加しました。型を明示したlocalparamと実行時の値をそれぞれ表11-4で検査し、その後にケース等価で照合します。必須の`+nonce=1`を含む従来の短い実行時の条件を保ち、ゼロの底でXを要する4本と既知値の12本を分けます。固定15,380本、生成8,487本となり、従来のテスト・補助ファイルの全バイトと要求対応は不変です。
- [記録7件](../coverage/README.md)はIcarus 13.0が16 known、Verilator 5.054がseed 1・73で各12 pass・4 known、kirimasim 0.1.1 `a6222f0656d4`が4回とも16 passです。追加のIcarusの観測では、定数の結果304箇所がすべて一致し、実行時の結果は247箇所で異なり57箇所で一致し、対にしたケース等価の76行が異なります。定数・実行時の経路による差を観測したもので、内部原因の特定や、失敗するテスト全体へのoracleの付与ではありません。独立AIは1,172行を導出し、[有限の検査](../coverage/qualification/constant-power-20261119n.json)は成功対照16本と、どちらかの経路を壊すコンパイル・正常終了する変異32本です。[範囲](simulator-differences.ja.md#constant-power-20261119n)も記録しています。設計92.67%・再現可能な実行51.06%を維持し、要求対応・保留・baselineは変えません。

- 明示指定する広い条件演算・比較のランダムモデル2種類を加え、選択可能18種類としました。既定13種類・従来16種類の生成・固定テストは不変です。独立レビューした3組は288プログラム・2,304ベクトル・4,608行で、kirimasim `a6222f0656d4`は1,152回すべてpassです。Icarusは281 pass・7 known、2初期化seedのVerilatorは266 pass・26 known・4値の除外284件です。既知値のワイルドカードのビルド失敗26件も区別して残します。[方法と検証記録](random-cross-verification.md#opt-in-wide-value-profiles)に単体検査14件・有限の成功対照32本とコンパイルする変異64本・保存入力の再生・旧モデルの保全を記録しました。固定テスト・要求対応・baseline・保留・従来の履歴や結果は変えていません。

- 255/256/257・511/512/513ビットのシフト192本を追加しました。各幅32通りを固定し、既存の位置による参照処理を再利用します。各幅で4種類のシフトと0/1/W-1/W/W+1/X/Zのシフト量、符号・格納先の文脈・bit/logic変換を確認します。実行時の`+nonce=1`で既知の中央入力ビットをゼロから一へ戻し、入力・結果の全体と自然幅・シフト量の幅・格納先の幅を表示します。従来のテスト・有限モデルの行・要求対応は不変です。固定15,572本、生成8,679本になりました。
- [記録7件](../coverage/README.md)はIcarus13.0が192pass、Verilator5.054がseed1/73で各120pass・72known、kirimasim0.1.1 `a6222f0656d4`が4回とも192passです。192本すべてにIcarusのoracleを付け、Verilatorのトークンは加えません。独立AIは期待値や作成ヘルパーを見る前に768行を導出し、別のビット列の表現でも照合しました。[有限の検査](../coverage/qualification/wide-shifts-20261119p.json)は成功対照64本と、上位・下位結果ビットを壊すコンパイル・正常終了する変異128本です。[範囲と限界](simulator-differences.ja.md#wide-shifts-20261119p)も記録しています。要求対応・分母・保留・baselineは不変で、設計92.67%・再現可能な実行51.06%を維持します。

- 255/256/257・511/512/513ビットの明示的な型変換180本を追加しました。各幅30通りを固定し、既存の規格の参照処理を再利用します。幅・符号・型付きbit/logicへの変換の途中結果と、符号付きの一の加算・最終格納の順序を確認します。実行時の`+nonce=1`が既知の中央入力ビットを一へ戻し、入力・途中・最終の全ビットと幅を表示します。固定15,752本、生成8,859本となり、従来の入力・有限モデルの行・要求対応は不変です。
- [記録7件](../coverage/README.md)はIcarus13.0が180pass、Verilator5.054がseed1/73で各60pass・120known、kirimasim `a6222f0656d4`が4回とも180passです。180本全てにIcarusだけのトークンを付けます。独立AIによる2通りのソースの解釈で、期待値や作成処理・ヘルパーを見る前に900行を導出しました。[有限の検査](../coverage/qualification/wide-casts-20261119q.json)は257/513ビットの成功対照60本と、途中・最終の観測を別々に壊す、コンパイル・正常終了する変異120本です。[範囲](simulator-differences.ja.md#wide-casts-20261119q)も記録しています。要求対応・分母・保留・baselineは変えず、設計92.67%・再現可能な実行51.06%を維持します。

- 255/256/257・511/512/513ビットのforce/releaseの108本を追加しました。各幅18構成を固定し、既存の決定的な時刻ごとの参照処理を使います。変数・継続代入される変数・手続き的な継続代入・ネット・ガード付きネット部分・wired-orで、release時の違いを確認します。未知値の強制の問合せでは全ビットも表示し、部分ネットの両端には2ビットずつ残します。固定15,860本・生成8,967本となり、過去の入力と有限モデルの行・要求対応は不変です。
- [記録7件](../coverage/README.md)はIcarus 13.0が96pass・12known（全てビルド失敗）、Verilator 5.054がseed1/73で各72pass・36known、kirimasim `a6222f0656d4`が4回とも108passです。oracleはIcarusが96本、Verilatorが6本、specだけが6本です。独立AIは期待値・作成処理・参照処理を見る前に、実際のソースから816行を導出しました。[有限の検査](../coverage/qualification/wide-forces-20261119r.json)は成功対照36本と、強制する値／release後のドライバ更新を壊す、コンパイル・正常終了する変異72本です。[範囲](simulator-differences.ja.md#wide-forces-20261119r)も記録しました。要求対応・分母・保留・baselineは変えず、設計92.67%・再現可能な実行51.06%を維持します。

- 255/256/257・511/512/513ビットの定数／実行時の関数呼出し36本を追加しました。module・package・staticなclassと符号あり／なしを扱います。合法な定数呼出しはリテラルか宣言済みparameterを使い、実行時の変数の実引数は`+nonce=1`に依存します。入力のコピーを変更する関数を呼んだ後も元の全入力を表示し、定数／実行時のラッパーの結果・符号付き十進数・宣言された戻り値の幅を照合します。固定15,896本・生成9,003本となり、従来のヘルパーと入力は不変です。
- [記録7件](../coverage/README.md)はIcarus 13.0が24pass・12known（class形式のビルド失敗）、Verilator 5.054がseed1/73で各36pass、kirimasim `a6222f0656d4`が4回とも36passです。oracleはIcarus24本・Verilator12本です。独立AIは期待値・作成処理・ヘルパーを見る前に、ソースだけの2通りの計算で720行を導出しました。[有限の検査](../coverage/qualification/wide-constant-calls-20261119s.json)は成功対照12本と、定数値・実行時のラッパー・直接の関数・呼出し元の入力保持を壊す、コンパイル・正常終了する変異48本です。[範囲](simulator-differences.ja.md#wide-constant-calls-20261119s)も記録しました。要求対応・分母・保留・baselineは変えず、設計92.67%・再現可能な実行51.06%を維持します。

- 明示指定する広いシフト・型変換のランダムモデル2種類を加え、選択可能20種類としました。既定13種類と従来18種類の生成列は不変です。保存した3組は288プログラム・2,304ベクトル・独立に導出した5,760行で、実際のCLI12回はkirimasim1,152pass・Icarus288pass・Verilator300passとコンパイル前の4値の除外276件を残します。実行1,740回と比較先のビルド588回を分けて記録します。[方法と検証](random-cross-verification.md#opt-in-wide-bit-operation-profiles)に単体検査15件・保存入力の維持・成功対照32本とコンパイルする変異64本・過去の入力の保全ハッシュを記録しました。固定入力・要求対応・分母・baseline・保留・過去の履歴や結果は不変です。

- 255/256/257・511/512/513ビットの実行時の引数渡し36本を追加しました。既知値でoutput/inout/refと符号あり／なしを扱います。別のrefで同じ自動変数を参照し、変更可能な仮引数を書き換えた後、復帰する前の値を読みます。全ビットのbefore/inside/after/戻り値で即時の更新と復帰時のコピーを区別し、inputの対照で呼出し元の保持を確認します。4語のpackedな戻り値・符号付き十進数・外側の呼出し元の値・幅を観測します。固定15,932本・生成9,039本となり、過去の入力とヘルパーは不変です。
- [記録7件](../coverage/README.md)はIcarus 13.0が36known（ビルド失敗）、Verilator 5.054がseed1/73で各36pass、kirimasim `a6222f0656d4`が4回とも36passです。全36本にVerilatorのトークンを付けます。[レビューの経緯](simulator-differences.ja.md#wide-runtime-aliases-20261119u)では、予約語を仮引数名にした非公開の草案を却下したことを明記します。合法な修正後のv3は648行の期待値を維持し、独立した2通りの方法で、以前の期待値・モデルを知った後に再計算しました。[有限の検査](../coverage/qualification/wide-runtime-aliases-20261119u.json)は成功対照12本と、引数の渡し方／戻り値を変える、コンパイル・正常終了する変異36本です。要求対応・分母・保留・baselineは変えず、設計92.67%・再現可能な実行51.06%を維持します。

- 255/256/257・511/512/513ビットの書式化と読み取り36本を追加しました。既知値で符号あり／なしと2進・16進・10進を扱います。実行時に依存する入力の全値・最小幅の文字列と長さ・読み取った全値・変換個数・元の入力の保持を別々に確認します。小文字化は必要な16進だけに適用します。固定15,968本・生成9,075本となり、過去の入力とヘルパーは不変です。
- [記録7件](../coverage/README.md)はIcarus 13.0が24pass・16進12known（ビルド失敗）、Verilator 5.054がseed1/73で各24pass・10進12known（実行後の出力差）、kirimasim `a6222f0656d4`が4回とも36passです。oracleはIcarus24本・Verilator12本です。ソース先行の独立AIの2通りの方法で504行を導出し、その後、2進・10進で恒等変換になる小文字化だけを外しても期待値が不変であることを確認しました。[有限の検査](../coverage/qualification/wide-format-roundtrips-20261119v.json)は成功対照12本と、書式化する値・読み取ったビット・変換個数を壊すコンパイルする変異36本です。[範囲](simulator-differences.ja.md#wide-format-roundtrips-20261119v)を記録し、要求対応・分母・保留・baselineは変えず、設計92.67%・再現可能な実行51.06%を維持します。

- 255/256/257・511/512/513ビットの読取り専用パック配列96本を追加しました。行／ビットのプログラムを分け、2次元それぞれの昇順／降順、内側のゼロ／非ゼロの起点を扱います。リテラルと実行時の配列の読み取りを、別にアドレスを計算した平坦なベクトルの対照と照合します。値と添字は実行時に依存し、前後の全値を表示し、全体の初期化後に要素を書き換えません。固定16,064本・生成9,171本となり、従来の入力と参照ヘルパーは不変です。
- [記録7件](../coverage/README.md)はIcarus 13.0が行48pass・ビット48known（ビルド失敗）、Verilator 5.054がseed1/73で各96pass、kirimasim `a6222f0656d4`が4回とも60pass・実行後の出力差36件です。oracleはIcarus48本・Verilator48本で、本体の失敗は隠しません。独立AIは期待値・作成処理・ヘルパーを見る前に1,728行を導出しました。[Verilatorによる有限の検査](../coverage/qualification/packed-read-controls-20261119w.json)は成功対照32本とコンパイル・正常終了する観測の変更64本です。[範囲](simulator-differences.ja.md#packed-read-controls-20261119w)では既存のパック配列192本も`a6222f0656d4`で4回確認し、各50pass・出力差142件を別組として残します（新規本数ゼロ）。要求対応・分母・保留・baselineは変えず、設計92.67%・再現可能な実行51.06%を維持します。

- 広い数値の書式化・読み取りの明示指定モデルを追加し、選択可能21種類・既定13種類としました。保存288プログラム・2,304ベクトルの[方法](random-cross-verification.md#opt-in-wide-format-scan-profile)に、独立導出7,200行・kirimasim1,152pass・Icarus185passと既知のビルド失敗103件・Verilator398passと既知の実行時不一致178件を残します。実行1,913回と比較先のビルド864回（失敗103回）を分け、単体検査15件・対照24本とコンパイルする変異72本・保存入力の再生を確認します。固定入力・要求対応・履歴・従来の入力組は不変です。45分の上限到達が起きたCheckの文書ジョブに60分を与え、全検査を維持します。

- 正の数値表示幅72本を加え、固定16,136本・生成9,243本としました。従来の往復の作成処理で255/256/257・511/512/513ビット・符号2種類・基数3種類・表示幅3/W+2を扱います。[範囲](simulator-differences.ja.md#wide-format-fields-20261119y)にIcarus24pass・2進24実行時差異・16進24ビルド失敗、Verilator各48pass・10進24実行時差異、kirimasim4回各72passを残します。独立AIの2手法で1,008行を導出し、有限の対照24本・コンパイルする変異72本を確認します。過去の入力・履歴・台帳は不変、要求対応の追加はなく、設計92.67%・再現可能な実行51.06%を維持します。

- 従来の8形式を使い、255/256/257・511/512/513ビットの問い合わせ48本を追加しました。固定16,184本・生成9,291本です。[範囲](simulator-differences.ja.md#wide-bitvector-queries-20261119z)にIcarus48pass・kirimasim4回各48pass・Verilator各18passと既知のビルド失敗6件／実行時差異24件を残します。独立AIの2手法で276行を導出し、説明6件だけ正確に直して本体と期待値を維持します。有限の対照16本・コンパイルする変異32本を添え、過去の入力・履歴・保護した台帳は不変、要求対応の追加はなく、設計92.67%・再現可能な実行51.06%を維持します。

- 広いビット問い合わせの明示指定モデルを加え、選択可能22種類・既定13種類としました。保存288プログラム・2304ベクトル・独立導出9504行の[方法](random-cross-verification.md#opt-in-wide-bitquery-profile)にkirimasim1,152pass・Icarus288pass・Verilator0pass／既知のビルド失敗262件／4値の除外314件を残し、実行1440回・ビルド550回・失敗ビルド262回を分けます。単体検査15件・保存入力の再生・対照16本とコンパイルする変異32本を添え、固定本数・台帳・履歴・従来の保存組を保全します。

- 従来の10形式を使う広い配列形状60本を追加し、固定16,244本・生成9,351本としました。[範囲](simulator-differences.ja.md#wide-array-shapes-20261119ab)にIcarusのビルド失敗12件・終了コード1の実行失敗36件・終了コード0の不一致12件、Verilator各30pass・30known、kirimasim4回各48pass・明示的な非対応12件を残します。独立AIの2手法で714行を導出し、有限の対照16本・コンパイルする変異32本を確認します。別に既存756本を現在の本体で4回再実行して全てpassを確認し、本数や要求対応には加えません。CIは全検査と60分の上限を維持して検査名のログだけ追加します。過去の入力・履歴・台帳は不変で、設計92.67%・再現可能な実行51.06%を維持します。

- 生成される照合JSONの字下げと区切りの任意の空白を省き、57,281,277→45,439,021バイト（54.63→43.33 MiB）にしました。読み戻した全項目・記録・schema・入力のハッシュは一致し、人が読む従来のMarkdownは不変です。GitHubから注意が出た現在のファイルのサイズに対処し、以前のGitのデータ・機能テストの履歴・入力・台帳・保留・baselineは維持します。履歴の書き換えやGit LFSへの移行は行わず、本数や要求対応は増やしません。

- カバレッジの1回の照合内で、登録された各テストのパスを一度だけ解決し、既存の入力ハッシュと同じ処理内でIDを再利用します。実際の493記録で、対象273件・除外220件・実行された要求9,686件と返り値全体が修正前後で一致しました。IDの解決は4,107,012→6,644回です。入力の新しさ・ランナー・oracle・状態・複数の証拠の組み合わせの判定は不変で、カバレッジ一式を使う入力・統合検査5回・全ての単体検査の判定も維持します。実際に測った処理量の増大を減らす修正であり、シミュレータの速度改善や過去の全CI停止の原因を特定したとの主張ではありません。本数・要求対応・データや履歴・除外は増減しません。

## 2026-11-20

### 2・7・14・15・23〜29・32・39・40章と附属書A・I・L・M・Nのテストのない要求

- 2026-11-14と11-15の作業で扱っていない章（2・7・14・15・23〜29・32・39・40章と附属書A・I・L・M・N）のテストのない要求158件を1つの区画にまとめ、テストの作成担当と独立した検証担当を置いて進めました。34〜38章と附属書C・G・H・J・Kは対象にしていません。
- 27本のテストを追加し、36件の要求に対応を登録しました。新しいテストによるもの、既存のテストによるもの、両者を組み合わせたグループがあります。検証担当は27本すべてを合格とし、照合案38件のうち2件を却下しました。`$dist_chi_square`と`$dist_erlang`の引数の検査の行で、自由度や段数が0以下なら検査がなくても乱数を引かないので、値とseedでは検査の有無を区別できず、区別できるのは警告の数だけだからです。
- 97件の要求は対象外にしました。規格が値を決めないもの、許可・推奨・警告だけを述べるもの、種別と唯一の観測の方法が合わないもの、読みが分かれるもの、ライブラリのmapファイルやSDFの設定ファイルが要るものです。39章のVPIアサーションや32章のSDFのINTERCONNECTなど23件は、手元のシミュレータがどれも実装していないので見送りました。
- `ch20/test_dist_nonpositive_shape_argument_warns_keeps_seed`は、`:expected_stdout_icarus:`を使う最初のテストです。規格は警告の文言も出力先も決めず、Icarus Verilog 13.0は警告を標準出力に書くので、警告の行を含むIcarus用の期待出力を持ちます。
- `ch14/test_illegal_clocking_skew_real_constant`は14.3の本文のとおり、時間の単位がなく値が整数でないスキュー`#1.5`を違反とします。Verilator 5.054は受け付けます。kirimasimの固定版`a6222f0656d4`は、`#1step`以外のclockingの入力スキューが未対応です。
- テストは16,271件になりました。

### ch37のVPIテストのvirtual interfaceのポート

- virtual interfaceの仮引数をtask `t`の引数`tv`に移しました（25.9はtaskの引数を許す）。Cのコードは`tv`のio宣言の式が`vpiVirtualInterfaceVar`であることを表示し、期待出力からポートの`vif`を除いて、ポートの添字を詰めました。
- modportのないインタフェースポート`b`を、modportの`bi.dev`で接続するようにしました（25.5）。`vpiPortType`が接続ではなく宣言に従うこと（37.14）を区別するためで、期待出力は変わりません。
- 独立した検証担当が、修正したテストと12件の対応の更新を確かめました。`SV2023-37.13-EXTRACT-IO-REFERENCE`はvirtual interfaceの引数の行、`SV2023-37.14-EXTRACT-PORT-FORMAL-TYPE`は`b`の接続の行を観測に加えました。結果は`coverage/results/vpi-io-decl-refinement-20261120-*.json`で、Icarus Verilog 13.0・Verilator 5.054・kirimasimはどれもこのテストを実行できません。

### LyraのNightlyスイートの分割

- [Nightly 44540686011](https://github.com/kurochan001/kirimasim-tests/actions/runs/44540686011)のLyraテストステップは345分の上限に達しました。ログは保存されましたが、ランナーは完了後にだけJSONを書くため、この晩のLyra結果はありません。
- `lyra-shards`は、チェックアウト先に依存しないテストIDのSHA-256で4つの重複しない部分を選び、`lyra-build`が確定したビルドで実行します。各分割にステップの上限とartifactを設けます。`lyra`の統合ジョブは、4つの部分をこのチェックアウトと照合し、判定を保持して、欠落・重複・途中の結果・古い証跡・異なる設定を拒否します。`results-lyra`へ渡すのは統合した全スイートだけです。
- 回帰テストで、全テストの割当て、分割の場所への非依存、formalの除外、全体の統合、不正な証跡の拒否、失敗時の既存出力の保持を検査します。SystemVerilogの期待値と要求の対応付けは変更していません。
- 最初に検証した4分割のNightlyは公開を含む全11ジョブが成功しました。Lyraの統合結果は対象のシミュレーション16,004本を収録し、判定と理由が全件で一致しました。4つのテストステップの所要時間は4,278、5,508、4,824、4,101秒でした。[Nightly 44631823505](https://github.com/kurochan001/kirimasim-tests/actions/runs/44631823505) · [検証記録](../coverage/qualification/lyra-nightly-shards-20261120.json)

<a id="language-gap-second-pass-20261120"></a>

### 言語仕様の未対応269要求の2巡目

- 3〜6・8〜13・16〜22・30・31・33章の未対応269要求を再調査しました。作成担当と別のAI検証担当が規格と観測の全条件を確かめ、新規20本と入力を変えていない既存1本で、14要求に対応を追加しました。残る項目は個別の調査理由を保ち、任意の診断や規格が決めない振る舞いを必須にはしていません。
- 型付き・型なしの左辺assignment patternの4条件と、型付きpatternの右辺の2条件を、それぞれAND集合で覆います。bit-stream型であること、代入互換性、ビット数を別々の刺激で区別し、既存の保留は残します。幅だけが違うpacked integralの反例も加え、配列の型不適合だけを幅の検査の根拠にしていません。
- sequence methodのポート・呼出し位置でのclock推論、checker変数のモデル、covergroup構築時のfilter/distribution、foreach制約のguard有無を4本で観測します。EVCD・PLAの3本と、automatic nettype resolverの観測も追加しました。既存のglobal precisionのstepテストには、入力を変えずに対応を付けました。
- 独立検証で、診断書式を固定したIO案と、根拠が確定しないEVCDコマンド記録を必須にした案を外しました。定数関数の3案も、内側callの実引数が別の定数式条件に反する可能性を排除できず外しました。報告方法がツール固有である4候補も取り下げました。どれもスイートや網羅率へ加えていません。検証はAIによるもので、人による独立した承認ではありません。

<a id="dpi-vpi-gap-second-pass-20261120"></a>

### DPI/VPIの未対応要求とマクロのトークン対応の訂正

- 35・37・38章と附属書Hの未対応216要求を全件調査しました。別担当のAIによる規格検証を通った新規7本で8要求に対応を追加しました。残る208件には未対応を維持する個別理由を残し、任意・未定義・利用者側の義務を固定した必須出力にはしていません。
- 引数の宣言先と呼出し元の文脈、interconnect配列のpacked有無、interface/modport参照とnull定数、virtual interface宣言の所有元である解決済みclass specializationを区別します。個数や非NULLだけでなく、名前・範囲・パラメータ値・対象の同一性を観測します。原図も目視し、古いテストとの組に付いた既存の保留は維持しました。
- APIの3本は、delay bufferの5種類の個数とmin/typ/max・pulse rejectionの全4フラグ組合せ、伝播抑止と通常伝播の対照、delay/event/wait再開時の2つの生存中threadの同一性を観測します。7本の全36期待行を作者の期待値との照合前に規格から独立導出しました。非公開の契約fixtureと故障注入は検査コードの確認であり、シミュレータのoracleではありません。
- 新しい`coverage/results/reqgap8-20261120-*.json`は28結果です。Icarus 13.0は1 pass・未対応による6 known、Verilator 5.054はseed 1・73とも未対応による7 known、kirimasim固定版`a6222f0656d4`は7 unsupportedです。呼出し元の1本だけにIcarus oracleを付け、ほか6本は`spec`を維持します。ツールへ合わせる期待値変更はありません。
- 既存の`SV2023-I.3-EXTRACT-SIGNED-TEXT`の対応1件を取り下げ、限定した保留M130を追加しました。従来のヘルパーはマクロ展開後の空白を消すため、shiftを別々のless-thanトークンへ変えたヘッダでも旧期待出力と一致します。C11・C++17の別の対照では、正しいヘッダだけが通常の数値呼出しをコンパイルできます。[有限の検査](../coverage/qualification/signed-macro-token-audit-20261120.json)はnative helperの実行記録で、新たなシミュレータのpassではありません。この異なるトークンの反例は、同じ意味を持つalias定義を許すかの解釈には依存しません。
- 旧テスト・oracle・期待値・保存結果は残しますが、このテキスト要求全体の証拠には数えません。要求定義・分母・印刷どおりのbit-N式は不変です。ベースラインには撤回の具体的な理由を残しました。

## 2026-11-21

### レビュー対応の第1段階：抽き取りレビュー・読み方が割れるテスト・1800-2023で加わった機能

- 2026-11-12と11-13の見直しで読み方が割れるとしたテスト74本と、規格の不備に頼る4本を、`coverage/interpretation-splits.json`の台帳にしました。2つの読み方・期待値が従う読み方・出典を持ち、78本とも未解決です。`tools/interpretation_splits.py`が[一覧](interpretation-splits.md)を作り、Nightlyのレビュー候補はこれらの結果を別枠で出します。どの件数も変わりません。
- 1800-2023で加わった20機能の台帳`coverage/sv2023-features.json`と`tools/sv2023_features.py`を加えました。DVConのチュートリアルの18項目に、`ref static`・実数のカバーポイント・型パラメータの制限を加えたものです。この3つが2023で加わったものかは規格の本文だけでは確かめられません。台帳のテストはコードを読んで確かめたもので、正規表現の候補39本を除き、漏れていた12本を加えました。
- 新しいテストはすべて、すでに対応のある要求の行を検査します。照合キットは対応のある行に2つ目の検査を足さないので、要求カバレッジの数値は変わりません。結果は`coverage/results/sv2023-thin-20261121-*.json`です。kirimasim `a6222f0656d4`は、反復子を省いて添字の引数だけを書く`a.find(, pos)`を、7.12の構文7-5が許すのに拒否します。

### レビュー対応の第1段階：テストのない要求の仕分けと補充、メタモルフィック検査

- テストのない847行を、1回の実行で観測できる245行、準備が要る279行、対象外の候補323行に仕分けました（AIによる仕分け）。[仕分けの資料](unmapped-requirements-20261120.md)。分母は変えていません。
- 優先する33・38・31・35・20・21章の観測できるとした51行に、2つの担当がテストを書きました。独立した検証で15本のうち12本が合格し、照合案7件のうち2件（`SV2023-35.5.3-EXTRACT-OPTIMIZATION-BARRIER`、`SV2023-20.6.2-EXTRACT-BITS-DYNAMIC-RESTRICTIONS`）を対応付けました。38章の3本は、規格が対象外と書くだけで結果を定めない物への書き込みや登録に期待値を置いていたので外しました。
- 残る行の多くは、詳しく見ると観測できませんでした。38・35章の13行はCの実行時の誤用でしか起こせないのに種類がerrorなので、正常系のテストを対応付けられません。20.10.1の6行はエラボレーションの出力をランナーが照合しないことと種類の食い違いが、31.3.3の2行は負のタイミングチェックのオプションが要ることが理由です。種類の付け替えは所有者の判断を待ちます。
- `$set_coverage_db_name`と`$load_coverage_db`は、保存が実行の後であることと、前の実行のデータベースが要ることから、1回の実行では観測できないのでテストを作りません。
- 1本のテストにしか出なかったシステムタスク・関数21個に2本目を足し（7本）、固定版のoracleを持つテストがない39条項のうち4.9.2と10.10.3に、Verilator 5.054で再現できるテストを足しました。残る37条項は、両方の固定版が対応しない構文が要るか、Verilatorが規格と違う動作をするためです。
- `tools/metamorphic.py`を加えました。識別子の付け替え・空白とコメント・時間の単位の拡大の3つの変換で、変換の前後の出力を同じシミュレータで比べます。Icarus Verilog 13.0とkirimasimで、変換による違いはありませんでした。Icarusで既知の`$countones`の非決定性（20.9）が出て、macOSでも変動するようになりました。[メタモルフィック検査](metamorphic.md)。
- テストは16,338件になりました。

### 文書の見直し

READMEには今の情報だけを書く決まりなので、README.ja.mdとREADME.mdにあった次の記述をここへ移しました。

- 要求カバレッジの分母：[分母レビュー](denominator-review-20261028.md)で、重複を統合した12,298要求を承認しました。その後、所有者の承認を得て、受理される形と拒否される形が混ざった34行を2行ずつに分け（2026-11-14に7行、2026-11-15に27行）、76行の種別か文を観測できる形に直しました（23行と53行）。拒否される設計でしか示せなかった行と、合法な動作も述べていたerrorの行です。
- シミュレーション速度：[0.1.1の速度改善記録（2026-11-17）](simulation-speed-20261117.ja.md)では、7f5a9134の全13入力測定（Icarusより短いのは10本）と、1745b8fcの最終3入力比較を分けています。直接比較でIcarusより中央値が短いのはproc_waitだけで、gate_udpとmem_rwは遅い結果でした。並行CIの制約と全サンプルも保存しています。[2026-11-16のMac・WSL2比較と原因・対策の調査](simulation-speed-20261116.ja.md)に、kirimasim 0.1.0とIcarus 14.0 develの全サンプル、データ品質、試作の効果をまとめています。WSL2の2回の測定には背景負荷の制約があり、Linuxでの試作の検証と時間も記録しています。
- 機能間クロス：[不一致対応と次の優先順位](cross-verification-followup.md)に記録したfail件数の経過は11→9→4です。

### リポジトリのレビュー

- 5つのAIのレビュー担当が、`82b5713f`の時点のリポジトリを読みました。保存済みの結果や公開の数値を誤らせる問題はツールにはなく、テストに1本ありました。`ch23/test_vpi_port_kind_defaults`の`input int`のポートは、ネットが持てない型のネットです。直したものとあとに回すものは[レビューの記録](repo-review-20261121.md)にあります。
- 要求カバレッジの数値は変わりません。

### リポジトリのレビューの後の決定

- Nightlyのkirimasimのratchetは、前回の結果で一致したテストが未対応になったときにも失敗するようになりました（`tools/results_ratchet.py`、所有者の決定）。既知の差分への変化では、これまでどおり失敗しません。
- GitHubの上限に近づいていた3つのファイルを分けました（所有者の決定）。要求カバレッジの履歴`coverage/behavior-history.json`（29.9 MB）は`coverage/behavior-history/`の1日1ファイルに、機能間クロスの集計`coverage/interaction-summary.json`（51.3 MB）は`coverage/interaction-summary/`（計画とシミュレータごとの実行）に、照合台帳`coverage/test-matching.json`（45.6 MB）は`coverage/test-matching/`（テストのディレクトリごとのファイル）に分けました。どれも組み直した内容を元のファイルと比べてから、元を消しました。resultsブランチのNightlyの履歴は、次の公開のときに1日1ファイルに移ります。Checkの`tools/file_sizes.py --check`は、40 MiBを超える追跡ファイルがあると失敗します。今の最大は`coverage/behaviors.json`（29.7 MiB）です。

## 2026-11-22

- シーケンステストの実行を有限にし、VPIの `vpiInstance` がinterfaceを実体化したmoduleを返すことを確認するようテストを修正しました。解釈の台帳78本のうち、1本が解決済み、77本が未解決になりました。[修正コミット](https://github.com/kurochan001/kirimasim-tests/commit/67b4acd9)・[台帳](interpretation-splits.md)

## 2026-12-01

- kirimasim の P13 のため、6本の[波形のテスト](wave-tests-20261201.ja.md)と `tools/run_wave.py` を加えました。VCD と FST のダンプを、波形ビューア Surfer の読み込みライブラリ wellen で読み戻します（[Issue #110](https://github.com/kurochan001/kirimasim-tests/issues/110)）。kirimasim `6703a5b0` と Icarus Verilog 13.0 がそれぞれ5本に一致しました。kirimasim は FST で、エスケープしたインスタンス名を、名前を終える空白ごと書きます。

## 2026-12-02

- 13本目の波形のテストで、ダンプを止めている間に階層名や階層名でのタスク呼び出しで書いた値を `$dumpon` がダンプすることを確かめます。kirimasim `4133d0df` と Icarus Verilog 13.0 が一致しました（[結果](wave-tests-20261201.ja.md#results-2026-12-02)）。
- kirimasim `7881392117fa`がvirtual interfaceを実行できるようになったので、programとinterfaceの間の領域のクロスモデルにvirtual interfaceの経路を加えました（`program_interface_regions@2`、合法640行から40件）。[kirimasimの実装を待つ候補](cross-verification-followup.md#program-interface-virtual-route-20261202)の7件目でした。全4,519件の実行は4,019 pass・484 unsupported・16 failで、新しい8件のfailはvirtual interfaceを通してinterfaceのtaskやfunctionを呼ぶもので、[kirimasim#149](https://github.com/kurochan001/kirimasim/issues/149)として報告しました。
- 既存テスト4本を修正しました。負のサイクル遅延の診断では、同じエラー行に違反理由とソース位置があることを確かめます。正常系の `$isunbounded` からリテラル引数を除きました。DPI の2本では、エクスポートした task をインポートした context task から呼び出し、C 側の task の戻り値を `int` にそろえました。

## 2026-12-03

- §38.36.1 に合わせてVPIサイズ通知テストを修正しました。文字列はサイズ通知中に更新前の値を、代入後に更新後の値をVPIで読みます。動的配列、キュー、連想配列は、拡大と縮小で通知されたサイズを確認します。[VPIテスト](../tests/ch37/test_vpi_size_callbacks_precede_value_callbacks_and_report_new_size.sv)
- kirimasim ランナーでも `$stacktrace` のフレーム順を照合します。`27b94932bf48` での全件再実行では、停止後に再開するタスクを含む対象2本が Fail から一致に変わりました。[#96](https://github.com/kurochan001/kirimasim-tests/issues/96)・[実行証跡](../coverage/results/kirimasim-stacktrace-revalidation-20261203.json)
- Z3 を含まない kirimasim `e8812898f6c5` で、ソルバーを必要とする合法な44本を未対応にしました。不正な `solve (x)` のテストは引き続き Fail です。本体の不具合7件を最小再現例付きで起票しました。[テスト側 #121](https://github.com/kurochan001/kirimasim-tests/issues/121)・[kirimasim #178](https://github.com/kurochan001/kirimasim/issues/178)〜[#184](https://github.com/kurochan001/kirimasim/issues/184)

## 2026-12-05

- kirimasim の最新の main `c738e43d910d`（0.4.1）をビルドし、固定シミュレーションテスト 22,793 本を実行しました。18,631 本が一致、3,948 本が未対応、213 本が不一致、1 本が既知の差です。未対応から不一致に変わった 29 本のうち、kirimasim の不具合 9 本を [kirimasim#190](https://github.com/kurochan001/kirimasim/issues/190)〜[#194](https://github.com/kurochan001/kirimasim/issues/194)、slang が診断しない不正なテスト 14 本を [kirimasim#195](https://github.com/kurochan001/kirimasim/issues/195) として起票し、テスト側を疑う 5 本と解釈が分かれる 1 本を [#132](https://github.com/kurochan001/kirimasim-tests/issues/132)〜[#134](https://github.com/kurochan001/kirimasim-tests/issues/134) に記録しました。
- 同じビルドで並行アサーションとアサーション制御が動いたので、クロスモデル `assertion_vector_query@2`（並行アサーションを追加、合法 510 行から 32 件）と `assertion_control@1`（合法 1,984 行から 31 件）を加えました。全クロス選択は 114 モデル・4,552 件・195 章対になり、kirimasim `c738e43d910d` で 4,306 pass・238 unsupported・8 fail です。それまで README に載せていた 12月2日の `91df496c2005` の実行（113 モデル・4,519 件、4,047 pass・411 unsupported・61 fail）は[追跡記録](cross-verification-followup.md)に残しています。 [追加したモデル](cross-verification-followup.md#assertion-models-20261205)・[Verilator 5.054 の差](simulator-differences.ja.md#assertion-control-differences)

## 2026-12-06

- kirimasim の最新の main `683c3126d60d`（0.5.0）をビルドし、固定シミュレーションテストを実行しました。27 本が未対応から不一致に変わりました。そのうち 15 本は、kirimasim にない §31.9 の負のタイミングチェックのオプションを必要とするので、kirimasim のランナーは `:negative_timing: enabled` のテストを実行せずに未対応と報告するようにしました。2 つのモジュールのモジュールパスが使う interface のネットで起きる内部エラーを [kirimasim#201](https://github.com/kurochan001/kirimasim/issues/201) に、slang も受け付ける不正な specify とタイミングチェックのテスト 9 本を [kirimasim#200](https://github.com/kurochan001/kirimasim/issues/200) にしました。所有者の承認を得て、負のサイクル遅延のテストは値を述べる診断も受け入れ、エッジ記述子のテストは時刻 0 の notifier の変化を無視するようにしました。ランナーを変えたので、要求に対応付けたテストを同じビルドで実行し直しました（[記録](../coverage/results/kirimasim-mapped-witnesses-683c3126-20261206.json)）。
- 同じビルドでサイクル遅延と同期ドライブが動いたので、クロスモデル `cycle_delay_drive@1`（合法 240 行から 31 件）を加えました。最初のドライブがイベントの間で右辺に `##` を持つ行は、§14.16 の 2 つの読みをどちらも受け入れます。全クロス選択は 115 モデル・4,583 件・197 章対になり、kirimasim `683c3126d60d` で 4,343 pass・232 unsupported・8 fail です（[追跡記録](cross-verification-followup.md#cycle-delay-drive-20261206)）。
- 文書を見直しました。README の進捗図は12月6日の Nightly を示し、formal テストは 272 本になり、Nightly・章間表・FAQ・手法の説明は今の数値になりました。slang の参照を kirimasim の固定版 `1340a98f` で実行し直しました。2026-11-14 から入力が変わらないテストでは、47 本の判定が期待どおりの側へ、2 本が逆へ変わりました（[結果](slang-reference.md#results-of-2026-12-06)）。

## 2026-12-12

- Rust で書かれ、独自のフロントエンドを持つオープンソースのシミュレータ [Xezim](https://github.com/aionhw/xezim) を比較対象に加えました（`tools/run_xezim.py`）。Lyra と同じく動作カバレッジと機能間クロスに数え、Nightly は実行ごとに最新の `main` をビルドします。`d79a26a4`（0.11.7、macOS）のローカル実行では、formal 以外の 22,858 本のうち 16,834 本が一致し、29 本が未対応でした。残りのうち、出力の不一致が 3,784 本、規格違反の設計の受理が 1,164 本、`file:line` のないエラーが 282 本、Xezim のヘッダで VPI アプリケーションをビルドできないものが 282 本（`vpiAttribute` などの定数がない）、DPI のテストをビルドできないものが 123 本（`svdpi.h` に `SV_CANONICAL_SIZE` がない）、時間切れが 4 本でした。program の VPI の確認4件も、すべて不一致です。
- README のシリーズの表に、このリポジトリを含む各リポジトリの版を記録する [kirima-meta](https://github.com/kurochan001/kirima-meta) を加えました。
- kirimasim のランナーは、kirimasim にオプションがない準備を必要とする 21 本を、実行せずに未対応と報告するようにしました（`tools/run_kirimasim.py` の `DEDICATED_SETUP`）。ライブラリマップのテストが 17 本、別々にコンパイルしたセルのテストが 2 本、`$stop` 後の再開、標準インクルードの場所、既定のキーワード集合の選択のテストが 1 本ずつです。12 月 11 日の Nightly では、kirimasim の不一致 238 本のうちの 21 本でした。これらのオプションは kirimasim の [#231](https://github.com/kurochan001/kirimasim/issues/231)、[#232](https://github.com/kurochan001/kirimasim/issues/232)、[#233](https://github.com/kurochan001/kirimasim/issues/233) で要望しました。ランナーが変わったので、要求に対応付けたテスト 7,179 本と機能間クロスのテスト 4,583 本を同じビルド `683c3126d60d` で実行し直しました（[記録](../coverage/results/kirimasim-mapped-witnesses-683c3126-20261212.json)、[クロスのテスト](../coverage/interaction-results/full-20261212-kirimasim-683c3126-dedicated-setup.json)）。変わったのはその 21 本だけで、不一致から未対応になりました。

## 2026-12-13

- モジュールパスの出力が長い遅延信号を待つのはモデルがその遅延信号を読むときだけ、という kirimasim の 31.9.1 の出力の規則の読み方を、[kirimasim #235](https://github.com/kurochan001/kirimasim/issues/235) で報告しました。テストはそのままです。

## 2026-12-19

- kirimasim のランナーは、C コードを伴う 1,306 本を実行するようになりました。kirimasim は DPI-C のライブラリを `-sv_lib` で、VPI のアプリケーションを `--vpi=` で読み込めますが、ランナーはこれらを実行せずに未対応と報告していました。C コードは kirimasim 自身のヘッダでビルドします。ビルドできないテストは、ほかのランナーと同じく不一致とします。[program/interface の VPI 検査](../tools/run_program_vpi.py)も、プローブを kirimasim で試すようにしました。
- kirimasim `9559fb63b20e`（0.6.2、macOS）でスイート全体を 1 回実行しました。22,863 本のうち 19,698 本が一致、2,431 本が未対応、733 本が不一致、1 本が既知の差です。C コードを伴う 1,306 本では、521 本が一致、55 本が未対応、730 本が不一致でした。730 本のうち 667 本は C コードをビルドできません。666 本は kirimasim のヘッダが宣言していない名前を使い、1 本はヘッダにもある型を自分で定義しています。足りない名前の大半は、kirimasim の Issue [#265](https://github.com/kurochan001/kirimasim/issues/265)〜[#272](https://github.com/kurochan001/kirimasim/issues/272) にすでにありました。`SV_CANONICAL_SIZE` や `s_vpi_arrayvalue` など、どれにもなかった名前は [#283](https://github.com/kurochan001/kirimasim/issues/283) として起票しました。C コードを伴わないテストのうち、`795504b5c558` を使った 12 月 18 日の Nightly から変わったのは 7 本です。どれも不一致ではなくなり、3 本が一致、4 本が未対応になりました。
- C コードをビルドできるのに kirimasim で結果が合わない 63 本の原因を調べました。57 本は、kirimasim の未解決の Issue（[#266](https://github.com/kurochan001/kirimasim/issues/266)〜[#269](https://github.com/kurochan001/kirimasim/issues/269)、[#271](https://github.com/kurochan001/kirimasim/issues/271)〜[#274](https://github.com/kurochan001/kirimasim/issues/274)）にある未実装機能で止まっていました。新しく見つかった原因は三つで、配列要素への force（[#286](https://github.com/kurochan001/kirimasim/issues/286)）、ハンドルの `==?`（[#287](https://github.com/kurochan001/kirimasim/issues/287)）、VPI の登録を拒否すると設計のエラーが隠れること（[#288](https://github.com/kurochan001/kirimasim/issues/288)）です。2 本は 35.9 と 9.6.2 の読み方が割れるため、[台帳](interpretation-splits.md)に加え、台帳は 85 本になりました（[二つの読み方](dpi-function-disable-interpretation.md)）。残る 1 本の [`test_dpi_open_array_pointer_and_size_distinguish_native_and_packed`](../tests/ch35/test_dpi_open_array_pointer_and_size_distinguish_native_and_packed.sv) は、H.12.3 がポインタでのアクセスを認めている配列に NULL を要求しています。保存結果を次に取り直すときに、どちらの実装も通るように直します。

## 2026-12-20

- [12 月 19 日の Nightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/50405477718) には Lyra の結果がありません。ランナーに届いた `uvm-1.2.tar.gz` のチェックサムが Lyra の指定と違い、Bazel がビルドの前に止まりました。[12 月 16 日の実行](https://github.com/kurochan001/kirimasim-tests/actions/runs/49758407983)も、別のチェックサムで同じように失敗していました。`lyra-build` ジョブは、`bazelisk build --nobuild` を使う独立したステップでソースを先に取得し、5 回まで試してから、1 回だけビルドするようにしました。小さな Bazel プロジェクトで試したところ、最初の 2 回だけ壊れたファイルを返すサーバーには 3 回問い合わせ、そのあとのビルドは何も取得しませんでした。いつも壊れたファイルを返すサーバーでは、5 回試してステップが失敗しました。
- [12 月 20 日の Nightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/50546960610) では、新しい取得ステップで Lyra `e6606db171b9` のソースを 1 回で取得できました。ビルドと 4 分割の実行がすべて成功し、Nightly とローカルで統合した結果は全 22,863 本で同じでした。内訳は一致 19,763 本、不一致 1,043 本、未対応 2,057 本です。[新たに不一致になった 7 本](simulator-differences.ja.md#lyra-nightly-20261220)は、Lyra の結果が前回そろったときには 2 本が一致、5 本が未対応でした。
- 同じ Nightly と macOS で kirimasim 0.7.0（`bbabd4ab5d5e`）の判定が全 22,863 本で一致しました。内訳は一致 20,711 本、不一致 731 本、未対応 1,420 本、既知の差 1 本です。12 月 19 日に一致した 19,698 本はすべて引き続き一致し、未対応だった 1,011 本と、不一致だった[配列要素への force](https://github.com/kurochan001/kirimasim/issues/286) と[ハンドルのワイルドカード等価比較](https://github.com/kurochan001/kirimasim/issues/287)の 2 本が新たに一致しました。
- [kirimasim の再検証一覧](../coverage/qualification/kirimasim-recheck-20261220.csv)には、この実行で不一致だった 646 本を重複なく収録しました。まず `probe=1` の 12 本を試し、次に `priority` で対象を選びます。優先度 1 は [#265](https://github.com/kurochan001/kirimasim/issues/265)・[#266](https://github.com/kurochan001/kirimasim/issues/266)・[#267](https://github.com/kurochan001/kirimasim/issues/267) の範囲に収まる 443 本、2 は [#283](https://github.com/kurochan001/kirimasim/issues/283)・[#271](https://github.com/kurochan001/kirimasim/issues/271) の範囲に収まる 151 本、3 は両方に関わる 24 本、4 はほかの Issue も関わる 28 本です。Issue ごとに調べるときは `issues` の空白区切りの番号から選びます。`primary` は最初に止まる原因だけを示します。`test` のパスを `tools/run_kirimasim.py` に渡します。C のビルドで止まった 615 本とビルド後に差が出た 31 本を別に再実行し、646 本すべてで判定と理由が全件実行と一致しました。`mapped=1` の 492 本は保存済みの要求対応テスト 7,177 本に含まれます。

## 2026-12-21

- [#162 の追加検証](simulator-differences.ja.md#nested-default-162)で、Lyra `e6606db171b9` は 3 行とも一致しました。Xezim 0.11.8 `5b13f04931ea` は `a: 7 7 7` と表示しました。Icarus Verilog 14.0 devel `eb2f75a2` は `a` 単独で同じ値を表示し、テスト全体では `b` と `data` の宣言で止まりました。

## 2026-12-22

- [4 値の列挙型への所属判定](composition.ja.md#enum)（#163）の期待値を維持し、144 本すべてを 3 方式で通常の case と照合しました。宣言済みの X/Z での不一致 72 本は [kirimasim #335](https://github.com/kurochan001/kirimasim/issues/335) で追跡します。
- [組み合わせの確認](composition.ja.md#focused)に 18 本を追加し、既存の 7 本と併せて実行しました。構造体メンバーの初期値とシーケンスの型付き引数について、正常例と不正例を組にして判定するようにしました。[除算の縮小例](composition.ja.md#division)には両方のシードを残し、商と剰余を全桁 Python で確認します。
- [幅の検査](composition.ja.md#widths)で実行方式ごとにアサーション 1,512 項目と 1 ビット更新 64 項目を記録しました。[追加 11 本](composition.ja.md#targets)は step T の書き込み先と算術変換 2 件を調べます。[ヘッダーの検査](composition.ja.md#macro-values)はプリプロセッサの試験と独立に 33 通りの幅で数値を確認します。
- kirimasim #335 の対応後に[列挙型への所属判定](composition.ja.md#enum)を再検証し、`76cc86356` で同一入力の 864 回がすべて一致しました。[除算の試験](composition.ja.md#division)にはさらに 2 シードを取り込み、連続代入の商と手続き内での評価を比較しました。
- [全 22,893 本の再検証](composition.ja.md#recheck)で、`c0d876873` は `e7a1e0c8e` より一致が 75 本増えました。幅の検査は各方式とも 1,576 項目すべてが一致しました。
- [型付き引数の試験](composition.ja.md#arguments)でキャスト適合性とキューのサンプリングへの対応を区別しました。拒否テスト 1 本を訂正し 7 本を追加しました。`efc4dcdb1` の 44 本は一致 39 本、キューの未対応 2 本、DPI マクロの字句の差 3 本です。
- [DPI の出力方向](composition.ja.md#open-output)について C を実行する対照を設け、動的配列とキューの拒否を分けました。`112ca85b5` でアサーションのキュー 2 本は一致しました。DPI の不正な呼び出し 2 本の受理は kirimasim #342 に報告しました。
- [22,902 本の比較](composition.ja.md#fixed-revisions)で `e7a1e0c8e` から `c4081323f` にかけて一致が 159 本増え、後退はありませんでした。[ランダム比較](composition.ja.md#random-checkpoint)には 112,080 シード、82,104 ケースのモデル比較と Icarus の再検証 58 本を記録しました。

## 2026-12-23

- kirimasim `053feadaa250`（0.7.1）で全 22,902 本を実行しました。一致 21,511 本、不一致 421 本、未対応 969 本、既知の差 1 本です。同じ入力の `c4081323f` より一致が 95 本増え、後退はありません。不一致のうち 408 本は、kirimasim の未解決の Issue にある未対応の機能などが原因です。新しい不具合は、クラス変数の値変化コールバック（[#346](https://github.com/kurochan001/kirimasim/issues/346)）、インスタンス配列の `vpiArrayMember`（[#347](https://github.com/kurochan001/kirimasim/issues/347)）、システムタスクの空の引数（[#348](https://github.com/kurochan001/kirimasim/issues/348)）として起票しました。
- 仮想インタフェースの要素を `always` と `always_ff` の先頭のイベント制御に書く ch25 の 2 本は、25.9 の「感度リスト」の読み方が割れるため、[台帳](interpretation-splits.md)に加えました。台帳は 87 本になりました（[二つの読み方](virtual-interface-event-control-interpretation.md)）。テストと期待値は変えていません。
- 資料を補いました。[スイートの変更手順](changing-the-suite.ja.md)は、変更の種類ごとに、更新するものと変更に気付く検査を示します。複製ごとに変更を一つだけ入れて試した結果に基づきます。図は日英 6 組で、[スイートの全体像](../README.ja.md#how-the-suite-fits-together)、[`:oracle:` の決め方](../README.ja.md#where-the-expected-outputs-come-from)、[要求カバレッジと一致率](faq.md#q15-is-the-nightly-match-rate-requirement-coverage)、[実際のテスト 1 本](faq.md#q49-read-a-real-test)、[ランダム比較](random-cross-verification.md#verification-process)、[変更の流れ](changing-the-suite.ja.md)を示します。[ランナー](../README.ja.md#running-the-suite)、Check と Nightly、結果の区分、カバレッジの指標、フォーマルのジョブを比べる表も加えました。6 組の図は[`draw_diagrams.py`](../tools/draw_diagrams.py)が一つの配置から日英を描きます。テスト・期待結果・保存した実行記録は変えていません。
- 翻訳した 44 ページの英語の見出し 259 か所と、自動生成の報告 6 種の見出しに使う辞書の訳 41 件を、機械翻訳の誤りや不自然な箇所について書き直しました。日本語ページのアンカーとリポジトリ内のリンクも新しい見出しに合わせました。
- 翻訳した英語ページの本文を日本語の原文と照合し、50 ページの約 2,200 行について、機械翻訳の誤りや不自然な文を直しました。[仕様書から検証項目とテストシナリオを作る手順](spec-to-verification-method.md)、[要求の抽出とテストでの検証の手順](requirements-to-tests-method.md)、[要求抽出](requirement-extraction.md)と[その注意点](requirement-extraction-notes.md)、[SVA 参照評価器とフォーマル検証](sva-reference-formal-verification.md)、[機能間クロス検証](interaction-verification.md)などの手引きと、10 月と 11 月の日付付きの記録です。元の記録の数値と判定は変えていません。自動生成の報告（`behavior-coverage`、`interaction-coverage`、`p1-combination-regressions` など）の本文は機械翻訳のままで、見直していません。
- 日本語ページ 11 本の 104 行（ほとんどは表の行）で、2026-11-01 の二言語化のときに誤って訳された英語の用語、ツールの出力、理由の説明を直しました。用語と出力の引用は元の表記に戻しています。

## 2026-12-24

- 英語から機械翻訳した日本語ページ 8 本を英語の原文と照合し、約 1,100 行を直しました。[シミュレータの差異一覧](simulator-differences.ja.md)、[2026-10-21 の棚卸し](inventory-20261021.ja.md)、[FST のテスト](fst-tests-20261029.ja.md)、[照合作業用のツール一式](../tools/matching_kit/README.ja.md)、[SVA 参照評価器](../tools/sva_reference/README.ja.md)の 4 ページです。
- 自動生成の報告に使う `tools/doc_locales/` の訳を見直し、日本語から英語への 3,236 件と、英語から日本語への 10,993 件を直しました。`interaction-coverage`、`p1-combination-regressions-20261030`、`chapter-cross-triage`、`test-requirement-matching`、カバレッジの要約の英語は、誤っていた箇所を書き直しました。量の多い[要求カバレッジ](behavior-coverage.md)と[テストカタログの日本語版](tests/README.ja.md)では、繰り返し現れる文と用語だけを直しました。その後に無作為に選んで調べたところ、要求カバレッジの英語は 60 文のうち 23 文、両方の日本語は 100 文のうち 34 文が、まだ誤りか、読めない訳でした。訳文が分かりにくいときは、もう一方の言語のページを参照してください。
- 報告の生成器を直し、英語ページでは、リテラルを並べた箇所の日本語の句読点を変換するように、また、日本語の文に並んだ二つのコンパイラ指示子を一つのコード表記と取り違えないようにしました。テスト、期待結果、件数、保存した実行記録は変えていません。

## 2026-12-25

- 手書きのテストを 43 本追加しました。スイートがほかの機能の組み合わせか、不正な設計でしか確かめていなかった規則を調べます。着想は、このリポジトリの外で管理している回帰テストの事例を見直して得たもので、テストはどれも、引用した条項から新しく書きました。既存のテストで確かめている事例、規格の読み方が分かれる事例、特定のツールの機能に依存する事例は除きました。新しく加わったものには、[`inside` の集合に書いた連想配列](../tests/ch11/test_inside_associative_array_values.sv)、[パッケージの変数への継続代入](../tests/ch10/test_continuous_assignment_to_package_variables.sv)、[mailbox、semaphore、process を待つタスクの `disable`](../tests/ch9/test_disable_task_waiting_for_mailbox_semaphore_process.sv)、[`inside`、`<->`、`$size` のオペランドのサンプル値](../tests/ch16/test_sampled_operands_of_inside_equivalence_and_queries.sv)、[制約の中で桁あふれする和](../tests/ch18/test_constraint_sum_wraps_at_expression_width.sv)、[`supply0` と `supply1` のネット配列](../tests/ch28/test_supply_net_arrays_resolve_each_element.sv)などがあります。
- 43 本のうち、Icarus Verilog 13.0 は 4 本、Verilator 5.054 はシード 1 と 73 の両方で同じ 24 本が一致しました。18 本は、出力全体が一致する固定版がないため、根拠は規格だけです。この 18 本では、問題の構文を避けた等価な設計を書けるものについて、それを実行して期待値を確かめました。一致しなかった点は[シミュレータの差異一覧](simulator-differences.ja.md#external-regressions-20261225)にあります。
- kirimasim 0.7.3 `87178d30c5f9` は、43 本のうち 18 本が一致、15 本が不一致、10 本が未対応でした（[記録](../coverage/results/external-regressions-20261225-kirimasim-87178d30.json)）。GCC 13.3 の `-O1` でローカルにビルドし、`z3-solver` パッケージの Z3 5.3.3 のライブラリをリンクした実行ファイルです。
- 43 本のうち 42 本を要求に対応付けました。対応付けた要求にはどれもすでにテストがあったので、設計カバレッジは変わりません。Icarus Verilog、Verilator、SymbiYosys のどれかで確認できた要求は、12,332 件中 3,577 件から 3,595 件に増えました。`disable` のテストは、該当する要求が決まったテストの組で判定されるため、対応付けていません。

## 2026-12-26

- 規格より厳しかったテストと、規格に反していたテストを、合わせて 5 本直しました。
  - [`test_dpi_open_array_pointer_and_size_distinguish_native_and_packed`](../tests/ch35/test_dpi_open_array_pointer_and_size_distinguish_native_and_packed.sv) は、パック要素の開放配列に、空のポインタと大きさ 0 を求めていました。H.12.3 は、このような配列にもポインタでのアクセスを認めています。そこで、各要素の番地が配列全体の番地と大きさに合う場合は、ポインタを返す実装も受け入れます。
  - [`test_vpi_property_instance_links`](../tests/ch37/test_vpi_property_instance_links.sv) には、クロックのない並行アサーションがありました。16.16 f) に反するため、クロックを明記しました。
  - [`test_vpi_bulk_array_rejects_delay_and_unknown_flags`](../tests/ch38/test_vpi_bulk_array_rejects_delay_and_unknown_flags.sv)、[`test_vpi_bulk_array_rejects_unsupported_and_inconsistent_formats`](../tests/ch38/test_vpi_bulk_array_rejects_unsupported_and_inconsistent_formats.sv)、[`test_vpi_refuses_force_release_disable_callbacks_on_variable_bits`](../tests/ch38/test_vpi_refuses_force_release_disable_callbacks_on_variable_bits.sv) は、`vpi_printf` の行を標準エラーにも求めていました。38.30 では、この行はツールの出力に書かれます。同じ行は、標準出力の期待値で確かめています。最後のテストでは、C コードがエラーの報告を確かめていることが分かるように、出力の行を `vpi-error=1` と書く形にしました。
- [12 月 26 日の Nightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/51864256984) にも Lyra の結果がありません。`uvm-1.2.tar.gz` が、12 月 20 日に加えた 5 回の試行すべてで壊れていました。12 月 22 日も同じです。取り直しでは直らないので、`lyra-build` ジョブは、チェックサムの合うファイルを一度取得したらキャッシュに保存し、次からは Bazel の `--distdir` でそのファイルを使うようにしました。キャッシュがないときは accellera.org から取得し、壊れていれば Internet Archive の同じファイルを使います。使うかどうかは、Lyra が指定するチェックサムだけで決めます。両方の取得元から正しいファイルを取得できることと、小さな Bazel プロジェクトで、壊れたファイルを返すサーバーがあってもビルドできることを確かめました。Nightly での実行はこれからです。

## 2026-12-27

- 規格より厳しかったテストと、規格の規則に反していたテストを、合わせて 12 本直しました。
  - `test_matches_precedes_boolean_and_or` は、`if` の条件で `matches` を `&&` と `||` の中に書いていました。A.10 の脚注 30 がこの優先順位を定めているのは、クロスの選択式だけです。`if` の条件では、項を `&&&` でつなぎます（12.6.2、A.6.6）。テストは [`test_matches_with_a_boolean_condition`](../tests/ch12/test_matches_with_a_boolean_condition.sv) に改め、脚注の要求は [`test_cg_cross_matches_binds_before_or`](../tests/ch19/test_cg_cross_matches_binds_before_or.sv) で確かめる形にしました（[#164](https://github.com/kurochan001/kirimasim-tests/issues/164)）。
  - [`test_deferred_assertion_flush`](../tests/ch16/test_deferred_assertion_flush.sv) は、Postponed 領域で動く `assert final` のアクションで変数を書き換えていました。代わりに 1 行を表示します（[#165](https://github.com/kurochan001/kirimasim-tests/issues/165)）。
  - [`test_expect_action_control`](../tests/ch16/test_expect_action_control.sv) は、メッセージの中の重大度とファイル名の順を決めていました。20.10 は順を定めていません（[#166](https://github.com/kurochan001/kirimasim-tests/issues/166)）。
  - [`test_vpi_other_transient_objects`](../tests/ch37/test_vpi_other_transient_objects.sv) は、呼び出し側の automatic 変数を、呼び出し文の引数から読んでいました。呼び出し側のフレームとその `vpiAutomatics` をたどる形にしました（[#172](https://github.com/kurochan001/kirimasim-tests/issues/172)）。
  - [`test_associative_key_uses_queue_and_string_values_structurally`](../tests/ch7/test_associative_key_uses_queue_and_string_values_structurally.sv) は、`exists` が返す `int` を `%b` で表示し、1 桁を求めていました（[#174](https://github.com/kurochan001/kirimasim-tests/issues/174)）。
  - [`test_weak_reference_null_referent_no_warning`](../tests/ch8/test_weak_reference_null_referent_no_warning.sv) は、メッセージのどこにも `warn` の文字がないことを求めていたため、自分のファイル名に一致していました。独立した語だけを調べます（[#175](https://github.com/kurochan001/kirimasim-tests/issues/175)）。
  - [`test_coverage_control_bad_arguments`](../tests/ch40/test_coverage_control_bad_arguments.sv) と [`test_coverage_root_hierarchy`](../tests/ch40/test_coverage_root_hierarchy.sv) は、二つの文字列リテラルを選ぶ条件演算子の結果を `%s` で表示していました。短いほうのリテラルには詰め物が入るので、`string` 型を使う形にしました。[#176](https://github.com/kurochan001/kirimasim-tests/issues/176) の残る 2 本はまだ直していません。
  - [`test_dimensions_of_types_without_dimensions`](../tests/ch20/test_dimensions_of_types_without_dimensions.sv) は、`real` と `shortreal` の変数とアンパック構造体に `$dimensions` を使わなくなりました。20.7 がこの関数の対象として説明しているのは、配列、整数型、文字列です。Icarus Verilog 13.0 と Verilator 5.054 でも出力全体が一致するようになったので、両方を根拠に加えました。
  - [`test_vpi_pattern_constraint_properties`](../tests/ch37/test_vpi_pattern_constraint_properties.sv) は、純粋制約の `vpiVirtual` として 0 と 1 のどちらも受け入れます。37.34 が値を定めていないためです。
  - [`test_std_package_system_types`](../tests/ch26/test_std_package_system_types.sv) は、まだプロセスがない静的変数の初期化で `process::self()` を呼んでいました。
  - [`test_supply_net_arrays_resolve_each_element`](../tests/ch28/test_supply_net_arrays_resolve_each_element.sv) は、supply ネットへの継続代入に駆動強度を付けていました。10.3.4 に反するため、強度を付けたバッファで要素を駆動します。
- DPI の `svDimensions` の数え方で結果が決まるテスト 165 本を、[読み方が割れるテストの台帳](interpretation-splits.md)に加えました。次の項目の 9 本と合わせて、台帳は 261 本になりました。packed の次元も数えるかどうかは、H.12.2 から決められません（[二つの読み方](svdimensions-interpretation.md)）。同じ理由の 3 本は、すでに台帳にありました。Lyra は [#2787](https://github.com/hankhsu1996/lyra/commit/a0a0d6d7559d) から packed の次元も数えるようになり、[12 月 27 日の Nightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/52020793986) では 168 本とも不一致です。テストと期待値は変えていません。
- config の use 句に空の `#()` を書くテスト 9 本も、同じ台帳に加えました。この形は 33.4.3 の例にありますが、構文 33-4 と A.1.5 にはありません（[記録済みの食い違い](simulator-differences.ja.md#config-use-parameter-form)）。同じ形を使う 4 本は、すでに台帳にありました。この Nightly の Xezim は 13 本ともこの形を拒みます。そのうち 6 本は、前回の Nightly では合格していました。テストと期待値は変えていません。
- config の use 句に `#(.W(8))` のように中身のある形を書くテスト 30 本も、同じ理由で台帳に加えました。台帳は 291 本になりました。同じ形の [`test_config_cell_parameter`](../tests/ch33/test_config_cell_parameter.sv) は、すでに台帳にありました。違法な config を調べる 8 本もこの形を使いますが、どちらの読み方でもエラーになるので加えていません。テストと期待値は変えていません。

## 2026-12-30

- #184〜#188で必要なオプションを[kirimasimランナー](../tools/run_kirimasim.py)でテストごとに選ぶようにしました。kirimasim 0.7.5 `b6266ce0efea` では、レビュー済みの `$system` の2本に実行を許可すると15本すべてが一致しました。既定ではこの2本が未対応、残る13本が一致です。対話処理では各停止点で個別に終了できることを確かめ、引数を省略したときの診断を0・1・2の指定時と比較します。
- #167〜#169、#171、#173、#177〜#180では、VPIの一時文字列を保護し、規定のハンドル関係を使い、フレームとスレッドの起点を区別しました。回収通知の登録にはオブジェクトか型仕様を使います。文のコールバックでは遅延制御に続く2個の空文を識別し、UDPのエラーはメッセージの有無によらず `vpi_chk_error` で確認します。
- #176、#181〜#183では、カバレッジの問い合わせを測定範囲から外し、時刻0を過ぎてから信号を反転させました。二次元配列では行ごとに列をたどり、タイミングチェックの端子にはモジュールのポートを使います。[正しいメモリスライス](../tests/ch21/test_readmem_slice_before_unspecified_dimension.sv)と[スライスの後に添字を置いた例](../tests/ch21/test_illegal_readmem_higher_range.sv)は両方を合わせて判定します。Icarus Verilog 13.0とVerilator 5.054は両方を拒否したため、拒否だけでは§21.4の規則を確認できません。
- #189、#190では、遅延を設定した入力が13・25、隣の入力が10・20に変化し、経路遅延の配列配置は出力に受け手がある状態で調べます。変数直結、コンパイル終了時、遅延書き込み無効、受け手がない最上位の出力での拒否は[個別の検査](../tools/probe_kirimasim_delays.py)で再現できます。
- #192、#193では、DPIのテストで負数の左シフトを評価せず、トークンと型を検査します。VPIでの表示とアサーション通知の登録はシミュレーション開始時に移しました。legacyモードは一致しました。選んだ76本のうち、DPIヘッダー3本、新しい互換モード3本、仮想インターフェース引数の方向1本は引き続き不一致です。
- [シミュレーション全件](../coverage/results/full-20261230-kirimasim-b6266ce0.json)で22,847本が一致、35本が不一致、67本が未対応、既知の差が1本でした。[機能間クロス4,583本](../coverage/interaction-results/full-20261230-kirimasim-b6266ce0.json)はすべて一致し、[#21の88本](../coverage/combination-results/issue21-20261230-kirimasim-b6266ce0.json)は79本が一致、9本が未対応でした。他の環境でも関連テストと対照を実行し、`coverage/results/test-fixes-20261230-*.json` に記録しました。
- 「規格のみ」のレビューで、第3・5・8・10・21・23章の6本に [Icarus Verilog 13.0 の実行結果](../coverage/results/spec-review-20261230-icarus13.json)を登録し、#191 後の8,966本から8,960本になりました。Verilator でも第3・23章は5.052、第5章は5.054で seed 1 と 73 の両方が一致しました。§8.19 では、Icarus が24行目の2回目の代入を拒否し、どちらか一方の代入を削った対照2本を受理しました。
- 最新の集計と実行例を[README](../README.ja.md)、手順の詳細を[リファレンス](suite-reference.ja.md)、過去の測定を[別冊](readme-records-20261230.ja.md)に整理しました。[章間表](chapter-cross-matrix.md)の解説をCSVの集計元に合わせました。197組の章対を扱う115モデルすべてで選択全件が一致しました。[12月29日のNightly](https://github.com/kurochan001/kirimasim-tests/blob/eeeebea848e7eb76152bf6e62c70dc16bf516f22/behavior-history/2026-12-29.json)（`6b2105298`、23,221本）では、5シミュレータで9,771件の要求を確認しました。kirimasim `47050bf6049c` はシミュレーション22,949本中22,817本、規格適合テスト22,948本中22,819本が一致しました。

- 固定版の登録がある [Icarus 13.0 の185本](../coverage/results/mapped-20261230-icarus13.json)が一致しました。Verilator 5.052 は[307本](../coverage/results/unconfirmed-20261230-verilator5.052-seed1.json)と[790本](../coverage/results/reproducible-20261230-verilator5.052-seed1.json)、5.054 は[71本](../coverage/results/unconfirmed-20261230-verilator5.054-seed1.json)と[79本](../coverage/results/reproducible-20261230-verilator5.054-seed1.json)がシード1・73で全件一致しました。別に選んだ「規格のみ」の105本は 5.054 の[シード1](../coverage/results/spec-sample-20261230-verilator5.054-seed1.json)・[73](../coverage/results/spec-sample-20261230-verilator5.054-seed73.json)で同じ59本が一致し、46本が既知の差異でした。別の選択で [Icarus 13.0 で調べた55本](../coverage/results/spec-sample-20261230-icarus13.json)は全件が既知の差異でした。固定版の登録は変更していません。

- 公開ツールで確認できた要求は6,558件（53.18%）から **6,784件（55.01%）** に増えました。macOS で [Icarus 14 の `3d9bdcc7`](../coverage/results/mapped-20261230-icarus14-3d9bdcc7.json) は68本中67本、Verilator 5.055 の `cc0cb5ce` は seed [1](../coverage/results/mapped-20261230-verilator5.055-cc0cb5ce-seed1.json) と [73](../coverage/results/mapped-20261230-verilator5.055-cc0cb5ce-seed73.json) ともに85本中74本が一致しました。重複を除くと、これまで公開ツールで確認できていなかった216件を確認できました。
- 同じ開発版を使った Linux の [Nightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/52649079950)（スイート `677d252b7`）でさらに10件を確認しました。配布された ZIP の SHA-256 を照合し、[Icarus](../coverage/results/nightly-52649079950-icarus.json) と [Verilator](../coverage/results/nightly-52649079950-verilator.json) の各22,951本の判定が `results` の [`87b03fc36`](https://github.com/kurochan001/kirimasim-tests/tree/87b03fc36402bda39605765f177a6d53411947c8/latest) と一致することを確認しました。古い入力を除き、複数のテストが必要な要求は同じ実行ですべてが通った場合だけ数えました。テスト、対応付け、判定条件は変えていません。
- 規格違反テスト24本に Verilator 5.054 を登録し、固定版の記録がない「規格のみ」は8,960本から8,936本になりました。[診断行と対照](verilator-rejection-review-20261230.ja.md)を確認し、既存の1本を含む25本を[シード1](../coverage/results/rejection-review-20261230-verilator5.054-seed1.json)と[シード73](../coverage/results/rejection-review-20261230-verilator5.054-seed73.json)で再実行しました。§6.8 の構造体と共用体、§19.6.1.2 の `matches` のゼロと負数は、それぞれ同じ回で両方が通ったことを確認してから入力ハッシュを更新しました。

- 出所を確認できない実行結果を取り下げ、保存した履歴と章別の件数を残りの記録から再計算しました。Nightly の対象は Icarus Verilog、Verilator、kirimasim、Lyra、Xezim の 5 つです。

- 取り下げ直後の実行確認率は11,138 / 12,332件（90.32%）でした。スイート `eea292de2` の[Nightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/52703142780)で、5シミュレータそれぞれの22,951本について配布ファイルのSHA-256、ランナーと入力のハッシュ、公開された判定を照合しました。[kirimasim](../coverage/results/nightly-52703142780-kirimasim.json) で7件、[Lyra](../coverage/results/nightly-52703142780-lyra.json) で4件、[Xezim](../coverage/results/nightly-52703142780-xezim.json) で15件を新たに確認しました。重複1件を除いて25件増え、累積は **11,163件（90.52%）** です。[Icarus Verilog](../coverage/results/nightly-52703142780-icarus.json)・[Verilator](../coverage/results/nightly-52703142780-verilator.json)・SymbiYosys で確認した累積は6,810件（55.22%）のままです。
- 形式検証では `f43_push_nonoverlap_bmc` が既定の30秒で時間切れになりました。[SymbiYosys v0.68で全件を再実行](../coverage/results/formal-recheck-20261230-sby.json)し、各ジョブの上限を300秒にそろえたところ、272本すべてが合格しました。[今回の測定](nightly-results.md#latest-verified-checkpoint)では、シミュレーションで9,856件、形式検証でさらに293件、計10,149件（82.30%）の要求を確認しました。

## 2027-01-02

- 公開版の kirimasim 0.7.6（`52ed108f77e2`）で全件を実行し、不一致27本を担当ごとに分けました。22本は kirimasim の対応待ちか規格の解釈によるもので、すでに追跡していました。残る5本はスイート側の誤りでした（[#196](https://github.com/kurochan001/kirimasim-tests/issues/196)、[#197](https://github.com/kurochan001/kirimasim-tests/issues/197)）。この5本と、うち1本と同じ誤りのあるもう1本を直しました。
- `ch37/test_vpi_ref_obj_actual_port_insts` は、`ref` 引数の接続先をタスクの宣言から読んでいました。宣言は特定の呼び出しに属しません。実行中の呼び出しの引数から読むように改め、別の変数を渡す2回目の呼び出しを加え、ポートの所属先は `vpiInstance` で取ります。期待値は元の7行を残し、3行を加えました。
- `ch37/test_vpi_module_relations` は、参考の附属書Eの `` `default_decay_time `` に頼っていました。その観測を新しいテスト `ch37/test_vpi_module_default_decay_time` に分け、`SV2023-37.5-EXTRACT-DIAGRAM-042` の対応先も移しました。新しいテストは、規格が定めていないことに頼る293本目のテストとして[台帳](interpretation-splits.md)に載せました（[説明](vpi-default-decay-time-interpretation.md)）。
- 仮想インタフェースの要素を `always` と `always_ff` の先頭のイベント制御に書く ch25 の2本は、仮想インタフェースを宣言で初期化するようにしました。kirimasim が時刻0で止まらなくなり、設計を受け付けることが結果からわかります。期待値と[二つの読み方](virtual-interface-event-control-interpretation.md)は変えていません。
- `ch37/test_vpi_assertion_objects` と `ch37/test_vpi_instance_assertion_members` は、`vpiFile` のパスを短い配列に写してからファイル名を取り出していたため、それぞれ128文字と256文字から不一致になりました。先にファイル名を取り出すように直しました。
- この7本だけの実行を記録しました。[kirimasim 0.7.6](../coverage/results/test-fixes-20270102-kirimasim-52ed108f.json) は4本が合格し、ch25 の2本と新しいテストは上記のとおり異なります。[Icarus Verilog 13.0](../coverage/results/test-fixes-20270102-icarus13.json) と、Verilator 5.054 のシード[1](../coverage/results/test-fixes-20270102-verilator5.054-seed1.json)・[73](../coverage/results/test-fixes-20270102-verilator5.054-seed73.json)では、7本とも既知の差異のままです。これらのテストに基づく要求34件を見直しました。10件で初めて合格を確認し、失われた要求はありません。累積は11,163件（90.52%）から **11,173件（90.60%）** に増えました。Icarus Verilog・Verilator・SymbiYosys で確認した累積は6,810件（55.22%）のままです。
