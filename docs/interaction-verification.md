<a id="introducing-cross-feature-verification"></a>

# 機能間クロス検証の導入

[English](interaction-verification.en.md) / [日本語](interaction-verification.md)

全機能の直積を実行する代わりに、意味上の相互作用がある小さなモデルに分け、 制約付きの2因子網羅を基本とします。見逃したくない相互作用には3因子網羅を指定し、 幅の境界などの重要なケースを個別に保持します。生成計画と実行による確認は [クロス検証レポート](interaction-coverage.md)で分けて集計します。

設計思想、選択アルゴリズム、モデルの追加手順、他プロジェクトやLSIへの適用方法は、 [考え方と実践手順](interaction-verification-method.md)を参照してください。 [用語集](glossary.md#8-機能間クロス検証)と[FAQ](faq.md#7-機能間クロス検証)では、 章間表、実行充足、対照・故障注入、保存記録の読み方を説明しています。 Issue #21で追加した境界条件の回帰テストと、保留した解釈・別APIの範囲は [回帰取り込みレポート](p1-combination-regressions-20261030.md)と [照合台帳](../coverage/combination-gaps.json)にまとめています。

初めて読む場合は[2因子100%でも欠ける3因子条件](faq.md#q28-why-not-simply-cross-every-feature)と、[計画と実行PASSの違い](faq.md#q29-can-a-complete-plan-still-have-unsupported-or-failing-execution)を確認してから、モデル別の数字を読んでください。

<a id="saved-run-summary"></a>

## 保存実行の概要

[章間表](chapter-cross-matrix.md#execution-policy)は重複を除いて197組の章対を扱います。集計元の [kirimasim `b6266ce0efea` の保存実行](../coverage/interaction-results/full-20261230-kirimasim-b6266ce0.json)では、115モデルの選択4,583件がすべて一致しました。[12月29日のNightly](https://github.com/kurochan001/kirimasim-tests/blob/d8bd723173c4c7c5542dea6478ea34b117a0f072/latest/kirimasim.json)（`47050bf6049c`）でも同じテストIDを照合すると4,583件すべてが一致します。章間表には保存実行だけを使います。[Nightlyのクロス検証レポート](https://github.com/kurochan001/kirimasim-tests/blob/results/interaction-coverage.md)は選択範囲外のケースも扱います。

### 過去の版ごとの実行記録

以下は各時点のモデルとビルドでの測定結果です。現在の対象は[選択計画](../coverage/interaction-summary/plan.json)で確認できます。

2026-12-06に、kirimasim `683c3126d60d`で動いたサイクル遅延と同期ドライブを[サイクル遅延と同期ドライブ](#cycle-delay-drive)のモデルとして新しく加え、**115モデル・4,583件・197章対**になりました。
当時の `main` をビルドしたkirimasim `683c3126d60d`の[単一実行](../coverage/interaction-results/full-20261206-kirimasim-683c3126.json)は、**4,343 pass・232 unsupported・8 fail**です。
failは同じconfigのリセットの4件と、パラメータを持つ入れ子のprogramの4件です。全選択ケースPASSは97モデルです。

2026-12-05に、kirimasim `c738e43d910d`で動いた並行アサーションを[アサーションの中のビットベクタ関数](#assertion-vector-query)へ加え、[アサーション制御](#assertion-control)のモデルを新しく加えて、**114モデル・4,552件・195章対**になりました。
当時の `main` をビルドしたkirimasim `c738e43d910d`の[単一実行](../coverage/interaction-results/full-20261205-kirimasim-c738e43d.json)は、**4,306 pass・238 unsupported・8 fail**です。
failはconfigのリセットの4件（[kirimasim#188](https://github.com/kurochan001/kirimasim/issues/188)）と、パラメータを持つ入れ子のprogramの4件（[kirimasim#132](https://github.com/kurochan001/kirimasim/issues/132)）です。全選択ケースPASSは95モデルです。

2026-12-02に[programとinterfaceの間の領域](#program-interface-regions)へvirtual interfaceの経路を加え、113モデル・4,519件・193章対になりました。
当時の `main` をビルドしたkirimasim `7881392117fa`の[単一実行](../coverage/interaction-results/full-20261202-kirimasim-78813921.json)は、
4,019 pass・484 unsupported・16 failでした。failはconfigの4件、入れ子のprogramの4件、virtual interfaceを通してinterfaceのtaskやfunctionを呼ぶ8件です（[kirimasim#149](https://github.com/kurochan001/kirimasim/issues/149)）。
変わったか新しい20件のうち12件がPASSで、ほかの4,499件の入力と状態は不変でした。全選択ケースPASSは86モデルでした。

2026-11-14のprogramのインスタンスを階層に置く方法の追加で、113モデル・4,509件・193章対になりました。
kirimasim `77c27531437c`の[単一実行](../coverage/interaction-results/full-20261114-kirimasim-77c27531-progmod.json)は4,017 pass・484 unsupported・8 failで、全選択ケースPASSは87モデルでした。
[programのインスタンスを階層に置く方法](#program-hierarchy-instances)に独立検算と固定版比較を記録します。

2026-11-15以降のNightlyは、113モデルをすべて含むsuiteで実行しています（例：4分割を初めて検証した[Nightly 44631823505](https://github.com/kurochan001/kirimasim-tests/actions/runs/44631823505)、suite `03b2e107`）。
Nightlyごとの実行確認は`results`ブランチの[機能間クロスの実行確認](https://github.com/kurochan001/kirimasim-tests/blob/results/interaction-coverage.md)にあります。
以下の段落の「Nightlyでは未実行」は、それぞれの追加の時点の記録です。

同じ日のprogramとinterfaceの間の書込みと反応の領域の追加で、**112モデル・4,485件・192章対**になりました。
当時の `main` をビルドしたkirimasim `77c27531437c`の[単一実行](../coverage/interaction-results/full-20261114-kirimasim-77c27531.json)は、
**3,997 pass・484 unsupported・4 fail**です。failは既存configの4件だけです。
追加30件は全PASSで、従来4,455件の入力と状態は不変です。全選択ケースPASSは87モデルです。
[programとinterfaceの間の書込みと反応の領域](#program-interface-regions)に独立検算と固定版比較を記録します。

同じ日の終了を呼ぶ場所とシミュレーションの終わり方の追加で、**111モデル・4,455件・191章対**になりました。
当時の `main` をビルドしたkirimasim `afc7733c8167`の[単一実行](../coverage/interaction-results/full-20261114-kirimasim-afc7733c.json)は、
**3,967 pass・484 unsupported・4 fail**です。failは既存configの4件だけです。
追加42件は全PASSです。前回failだった`defparam`の型と範囲の4件と、生成ブロックのクラスの6件がPASSになりました。従来4,413件の入力は不変です。全選択ケースPASSは86モデルです。
[終了を呼ぶ場所とシミュレーションの終わり方](#simulation-end-sources)に独立検算と固定版比較を記録します。

2026-11-08のmoduleとgenerateブロックで宣言したクラス・case項目のリテラルの桁・構造体リテラルのキーの追加で、**110モデル・4,416件・189章対**になりました。
当時の `main` をビルドしたkirimasim `f029ddd0eee1`の[単一実行](../coverage/interaction-results/cross110-kirimasim-f029ddd0-scopecaselit.json)は、
**3,915 pass・487 unsupported・14 fail**です。failは既存configの4件、`defparam`の4件と、追加のクラスの6件です。
追加120件のうち106件がPASSで、6件は条件の生成ブロックのクラスでkirimasimが内部エラーになり、8件は構造体のlocalparamが未実装です。
従来4,296件の入力と状態は不変です。全選択ケースPASSは83モデルです。
[moduleとgenerateブロックで宣言したクラス](#scoped-class-declaration)、[case項目のリテラルの桁](#case-literal-wildcard)、[構造体リテラルのキー](#aggregate-literal-key)に独立検算と固定版比較を記録します。
追加120件は[`a9c8a8eb`のCheck](https://github.com/kurochan001/kirimasim-tests/actions/runs/42461618429)で固定版比較が成功しました。Nightlyでは未実行です。

2026-11-12に、モデル[`edge_event_expression`](#event-expression-edge-classification-xz-transitions-and-update-timing)と[`sv_dpi_array_queries`](#sv-dpi-array-queries)を、同じ内容のケースを選ばないように改訂しました。この時点では**110モデル・4,413件・189章対**です。
kirimasim `7de185f776a1`の[単一実行](../coverage/interaction-results/full-20261112-kirimasim-7de185f7-edgedpiquery.json)は**3,915 pass・484 unsupported・14 fail**で、failは同じ14件です。全選択ケースPASSは83モデルです。

2026-11-12に、モデル[`dpi_openarray_shape`](#dpi-open-arrayの形状と書戻し)の期待値を1か所直しました。1要素の動的配列・キューの`svIncrement`は-1です（20.7、H.12.2）。選択済みの4件の期待出力が変わりました。行、選択、合計は変わっていません。
修正後のkirimasim `7de185f776a1`による全4,413件の[単一実行](../coverage/interaction-results/full-20261112-kirimasim-7de185f7-dpi-array.json)は**3,915 pass・484 unsupported・14 fail**で、failは同じ14件です。

2026-11-08の遅延の値の書き方・packageの名前の探索・エスケープした識別子の追加で、**107モデル・4,296件・185章対**になりました。
kirimasim `28c6c1a1cb83`の[単一実行](../coverage/interaction-results/cross107-kirimasim-28c6c1a1-delaypkgesc.json)は、
**3,809 pass・479 unsupported・8 fail**です。failは既存configの4件と、`defparam`の型と範囲を取り違える4件で、前回と同じです。
追加126件は全PASSで、従来4,170件の入力と状態は不変です。全選択ケースPASSは82モデルです。
[遅延の値の書き方](#delay-value-form)、[packageの名前の探索](#package-name-lookup)、[エスケープした識別子の結合](#escaped-name-binding)に独立検算と固定版比較を記録します。
追加126件は[`c229a05f`のCheck](https://github.com/kurochan001/kirimasim-tests/actions/runs/42435564931)で固定版比較が成功しました。Nightlyでは未実行です。

2026-11-08の階層名によるプロセスの制御・%mの階層名・配列の問い合わせ関数とループの追加で、**104モデル・4,170件・181章対**になりました。
当時の `main` をビルドしたkirimasim `28c6c1a1cb83`の[単一実行](../coverage/interaction-results/cross104-kirimasim-28c6c1a1-hierloop.json)は、
**3,683 pass・479 unsupported・8 fail**です。failは既存configの4件と、`defparam`の型と範囲を取り違える4件で、前回と同じです。
追加147件は全PASSで、従来4,023件の入力と状態は不変です。全選択ケースPASSは79モデルです。
[階層名によるプロセスの制御](#hierarchical-process-control)、[%mの階層名](#hierarchical-name-display)、[配列の問い合わせ関数とループ](#array-query-loop)に独立検算と固定版比較を記録します。
追加147件は[`b091fd3a`のCheck](https://github.com/kurochan001/kirimasim-tests/actions/runs/42424091234)で固定版比較が成功しました。Nightlyでは未実行です。

2026-11-07のパラメータの上書き・アサーションのビットベクタ関数・リテラルの引数の追加で、**101モデル・4,023件・177章対**になりました。
当時の `main` をビルドしたkirimasim `eee8cd16ba1d`の[単一実行](../coverage/interaction-results/cross101-kirimasim-eee8cd16-paramassertlit.json)は、
**3,536 pass・479 unsupported・8 fail**です。failは既存configの4件と、`defparam`の型と範囲を取り違える追加の4件です。
追加136件のうち132件がPASSで、従来3,887件の入力と状態は不変です。全選択ケースPASSは76モデルです。
[パラメータの上書きと型](#parameter-override-type)、[アサーションの中のビットベクタ関数](#assertion-vector-query)、[リテラルの引数と変換](#literal-argument-conversion)に独立検算と固定版比較を記録します。
追加136件は[`76cb9785`のCheck](https://github.com/kurochan001/kirimasim-tests/actions/runs/42386486773)で固定版比較が成功しました。Nightlyでは未実行です。

2026-11-07のインタフェースの式・ループの制御・リテラルの表示の追加で、**98モデル・3,887件・173章対**になりました。
当時の `main` をビルドしたkirimasim `6e32b04ed6ec`の[単一実行](../coverage/interaction-results/cross98-kirimasim-6e32b04e-ifexprloopfmt.json)は、
**3,404 pass・479 unsupported・既存configの4 fail**です。追加195件は全PASSです。従来3,692件の入力は不変で、
`inside`・範囲・`case inside`の50件がunsupportedからPASSになりました。全選択ケースPASSは74モデルです。
[インタフェースのメンバ](#interface-member-expression)、[ループの制御とスケジューリング領域](#loop-control-scheduling)、[リテラルと表示の書式](#literal-format-display)に独立検算と固定版比較を記録します。
追加195件は[`b81077b0`のCheck](https://github.com/kurochan001/kirimasim-tests/actions/runs/42377388671)で固定版比較が成功しました。Nightlyでは未実行です。

2026-11-07のマクロ展開・force/release・暗黙の感度の追加で、**95モデル・3,692件・168章対**になりました。
当時の `main` をビルドしたkirimasim `97d5b0001e7c`の[単一実行](../coverage/interaction-results/cross95-kirimasim-97d5b000-macroforcesense.json)は、
**3,159 pass・529 unsupported・既存configの4 fail**です。追加247件は全PASSで、従来3,445件の入力・状態分類は不変です。
全選択ケースPASSは68モデルです。
[マクロ展開と文脈](#macro-expansion-context)、[forceとrelease](#force-release-visibility)、[暗黙の感度](#implicit-sensitivity-update)に独立検算と固定版比較を記録します。
追加247件は[`6a0f260c`のCheck](https://github.com/kurochan001/kirimasim-tests/actions/runs/42352682135)で固定版比較が成功しました。Nightlyでは未実行です。

2026-11-07の時間スコープ・リテラル・ゲート配列の追加で、**92モデル・3,445件・151章対**になりました。
当時の `main` をビルドしたkirimasim `60c26d7c8113`の[単一実行](../coverage/interaction-results/cross92-kirimasim-60c26d7c-timelitgate.json)は、
**2,912 pass・529 unsupported・既存configの4 fail**です。追加165件は全PASSで、従来3,280件の入力・状態分類は不変です。
全選択ケースPASSは65モデルです。第3章と第5章を主題とするモデルは初めてです。
[時間スコープと遅延](#time-scope-delay)、[リテラルと式の文脈](#literal-context-extension)、[ゲート配列の接続](#gate-array-connection)に独立検算と固定版比較を記録します。
追加165件とイベント受信ループの36件は正式Check・Nightlyでは未実行です。以下は各追加時点の記録です。

2026-11-07にIssue #28の修正で`scheduling_visibility`の選択ケース2件の入力が変わったので、kirimasim `1e840ea322cc`の保存ビルドで[全3,280件を再実行](../coverage/interaction-results/cross89-kirimasim-1e840ea3-assignwait.json)しました。
**2,747 pass・529 unsupported・既存configの4 fail**で、`6f5c69841228`の前回の全実行から状態の変化はありません。同じモデルの51件は[Icarus 13.0](../coverage/interaction-results/scheduling-20261107-icarus13.json)で全PASS、Verilator 5.052の[seed 1](../coverage/interaction-results/scheduling-20261107-verilator5052-seed1.json)・[seed 73](../coverage/interaction-results/scheduling-20261107-verilator5052-seed73.json)で43 pass・8 knownです。

2026-11-06のイベント受信ループの追加で、**89モデル・3,280件・132章対**になりました。
最新取得・ビルドの`6f5c69841228`による[単一実行](../coverage/interaction-results/cross89-kirimasim-6f5c6984-eventflow.json)は、
**2,747 pass・529 unsupported・既存configの4 fail**です。追加36件は解析成功・全PASS、従来3,244件の入力・状態分類は不変です。
全選択ケースPASSは62モデルです。[名前付きイベントとループ制御](#named-event-loop-transfer)に独立検算と固定版比較を記録します。
基点67321079のCheckとNightlyはworkflow成功を確認しました。Nightlyの個別artifactは未照合で、今回の36件は両実行の対象外です。[確認範囲](nightly-results.md#latest-verified-checkpoint)を参照してください。以下は各追加時点の記録です。

2026-11-06のpackage問い合わせの追加で、**88モデル・3,244件・131章対**になりました。
最新取得・ビルドの`6f5c69841228`による[単一実行](../coverage/interaction-results/cross88-kirimasim-6f5c6984-pkgquery.json)は、
**2,711 pass・529 unsupported・既存configの4 fail**です。追加36件は解析成功・全PASS、従来3,208件の入力・状態分類は不変です。
全選択ケースPASSは61モデルです。[packageの配列問い合わせと名前解決](#package-array-query-scope)に独立検算と固定版比較を記録します。
確認済みCheckは9c39d865の86モデル、確認済み正式Nightlyは19cd790aの82モデルで、今回の36件は両方で未実行です。以下は各追加時点の記録です。

2026-11-06のprogramとtaskの追加で、**87モデル・3,208件・130章対**になりました。
最新取得・ビルドの`6f5c69841228`による[単一実行](../coverage/interaction-results/cross87-kirimasim-6f5c6984-progframe.json)は、
**2,675 pass・529 unsupported・既存configの4 fail**です。追加36件は解析成功・全PASS、従来3,172件の入力・状態分類は不変です。
全選択ケースPASSは60モデルです。[programの終了とautomatic task](#program-task-frame-lifetime)に独立検算と固定版の制約を記録します。
確認済みCheckは9c39d865の86モデル、確認済み正式Nightlyは19cd790aの82モデルで、今回の36件は両方で未実行です。以下は各追加時点の記録です。

2026-11-05の書式付き読取りの追加で、**86モデル・3,172件・128章対**になりました。
最新取得・ビルドの`6f5c69841228`による[単一実行](../coverage/interaction-results/cross86-kirimasim-6f5c6984-scansel.json)は、
**2,639 pass・529 unsupported・既存configの4 fail**です。追加36件はparse成功・全PASS、従来3,136件の入力・分類は不変です。
全選択ケースPASSは59モデルです。[書式付き読取りと部分書込み](#formatted-scan-partial-write)に独立検算と固定版の差を記録します。
確認済みCheckはd98d6e4cの85モデル、確認済み正式Nightlyは19cd790aの82モデルで、今回の36件は両方で未実行です。以下は各追加時点の記録です。

2026-11-05の定数式とgenerateの追加で、**85モデル・3,136件・126章対**になりました。
最新mainを取得・構成・ビルドした`92001039e896`の[単一実行](../coverage/interaction-results/cross85-kirimasim-92001039-genexpr.json)は、
**2,603 pass・529 unsupported・既存configの4 fail**です。追加36件はparse成功・全PASS、従来3,100件の入力・分類は不変です。
全選択ケースPASSは58モデルです。[定数式とgenerate](#generated-constant-expression-shape)に独立検算と固定版の比較を記録しています。
基点8df0dde9のCheckは84モデルの固定版比較・静的検査に成功しました。確認済み正式Nightlyは19cd790aの82モデルです。
今回の36件はCheck・Nightlyでは未実行です。以下は各追加時点の記録です。

2026-11-05のinterface配列問い合わせの追加で、**84モデル・3,100件・124章対**になりました。
最新mainを取得・構成・ビルドした`50a897dee62a`の[単一実行](../coverage/interaction-results/cross84-kirimasim-50a897de-ifquery.json)は、
**2,567 pass・529 unsupported・既存configの4 fail**です。追加36件はparse成功・全PASSで、従来3,064件の入力・分類は不変です。
全選択ケースPASSは57モデルです。[interface配列問い合わせ](#interface-array-query-walk)に独立検算と固定版の比較を記録しています。
基点`19cd790a`の[正式Check・Nightly](nightly-results.md#latest-verified-checkpoint)は82モデルを確認済みで、
生成ループとinterface配列問い合わせの計72件は正式CIでは未実行です。以下は各追加時点の記録です。

2026-11-05の生成プロセスの追加で、**83モデル・3,064件・121章対**になりました。
最新mainを取得・構成・ビルドした`50a897dee62a`の[単一実行](../coverage/interaction-results/cross83-kirimasim-50a897de-genloop.json)は、
**2,531 pass・529 unsupported・既存configの4 fail**です。追加36件はparse成功・全PASSで、従来3,028件の入力・分類は不変です。
全選択ケースPASSは56モデルです。[生成プロセスのループ制御](#generated-process-loop-transfer)に独立検算と固定版の差異を記録しています。
基点`19cd790a`の[正式Check・Nightly](nightly-results.md#latest-verified-checkpoint)は、追加前の82モデルを確認済みです。
新しい36件の正式CIは未実行です。以下の追加ごとの記録は、それぞれの確認時点を示します。

2026-11-05のクラスの条件選択の追加で、**82モデル・3,028選択ケース・119章対**になりました。
実行直前に上流mainを取得・構成・ビルドしたkirimasim `162222153c57`の
[全クロスのローカル実行](../coverage/interaction-results/cross82-kirimasim-16222215-classsel.json)は、
**2,495 pass・529 unsupported・既存configの4 fail**です。追加36件は解析成功・全PASSで、
従来2,992件の入力ハッシュ・状態分類は不変、**全選択ケースPASSは55モデル**です。
第8章×第11章は全36件、第8章×第12章はif/caseの24件に対応付けます。
[クラスの条件選択とreturn](#class-conditional-return)に設計・独立確認・固定版の観測を記載しています。
新しいケースの正式Check・Nightlyは未実行です。以下の生成サブルーチンの記録は、前回の追加時点の結果です。

2026-11-05の生成スコープのサブルーチンの追加で、**81モデル・2,992選択ケース・117章対**になりました。
実行直前に上流mainを取得・構成・ビルドしたkirimasim `162222153c57`の
[全クロスのローカル実行](../coverage/interaction-results/cross81-kirimasim-16222215-gensub.json)は、
**2,459 pass・529 unsupported・configの4 fail**です。追加36件は解析成功・全PASSで、
従来2,956件の入力ハッシュ・状態分類は不変、**全選択ケースPASSは54モデル**です。
第13章×第27章・第7章×第27章を追加し、既存の第7章×第13章も補強しました。
[生成スコープのサブルーチン](#generated-subroutine-binding)に範囲・独立確認・固定版の差異を記載しています。
基点[`fd140002`のCheck](https://github.com/kurochan001/kirimasim-tests/actions/runs/41852637183)は成功していますが、
新しい36件は正式Check・Nightlyでは未実行です。

2026-11-04のクラス×packageの追加で、**80モデル・2,956選択ケース・115章対**になりました。
実行直前に上流mainを取得・構成・ビルドしたkirimasim `9113955914d8`の
[単一の全クロス保存実行](../coverage/interaction-results/cross80-kirimasim-91139559-classimp-final.json)は、
**2,423 pass・529 unsupported・configの4 fail**です。追加34件は全て解析成功・PASSで、
従来2,922件の入力ハッシュ・状態分類は不変、**全選択ケースPASSは53モデル**です。
以下の正式確認は追加前の状態を記録しており、今回のローカル結果とは別です。
[メソッド内のpackage参照](#class-method-package-lookup)に設計と独立確認を記載しています。

2026-11-04（日本時間）に照合した[確認済み状態](nightly-results.md#checkpoint-9926160a)では、
suite `9926160a`のCheck・Nightlyがともに成功しています。
この正式Nightlyのkirimasim `9113955914d8`実行には、追加前の**79モデルの全2,922件**が含まれ、
**2,389 pass・529 unsupported・configの4 fail**、**全選択ケースPASSは52モデル**、**章対は114組**です。
全選択ケースの入力ハッシュ・状態分類は、以下の保存済みcross79と一致しています。
[確認記録](../coverage/interaction-qualification/formal-ci-9926160a-20261104.json)では、正式確認とCSVの元になるローカル証跡を分けています。
同じNightlyの13プロファイルのランダム比較も96件すべて有効なPASSですが、有限クロスの件数へ加算しません。

以下の日時付きスナップショットは、各追加・修正を実行した当時の記録です。
未コミットの修正という記述は、その時点のビルド条件を示し、現在の上流の状態を示すものではありません。

package変更の観測追加（2026-11-03）：当時は**79モデル・2,922件・114章対**です。
実行直前に上流mainを取得・構成・ビルドしたkirimasim `a682e19e3238`の
[全クロス保存実行](../coverage/interaction-results/cross79-kirimasim-a682e19e-pkgwatch.json)は
**2,389 pass・529 unsupported・既存configの4 fail**です。追加36件は全て解析成功・PASSで、
従来2,886件の入力fingerprintと状態分類は不変、全選択ケースPASSは52モデルです。
本体の変更はなく、正式Nightlyとは別のローカル実行です。[設計・独立検算・制限](#package-change-observers)を参照してください。

packageのNBA追加（2026-11-03）：当時は**78モデル・2,886件・112章対**です。
実行直前に上流mainを取得・構成・ビルドしたkirimasim `7554bb47`の
[全クロス保存実行](../coverage/interaction-results/cross78-kirimasim-7554bb47-pkgnba.json)は
**2,353 pass・529 unsupported・既存configの4 fail**です。追加36件は全て解析成功・PASSで、
従来2,850件の入力fingerprintと状態分類は不変、全選択ケースPASSは51モデルです。
本体の変更はなく、正式Nightlyとは別のローカル実行です。[設計・独立検算・制限](#package-nba-capture)を参照してください。

列挙型とgenerateの追加（2026-11-03）：当時は**77モデル・2,850件・109章対**です。
実行直前に上流mainを取得・構成・ビルドしたkirimasim `7554bb47`の
[全クロス保存実行](../coverage/interaction-results/cross77-kirimasim-7554bb47-genenum.json)は
**2,317 pass・529 unsupported・既存configの4 fail**です。追加36件は全て解析成功・PASSで、
従来2,814件の入力fingerprintと状態分類は不変、全選択ケースPASSは50モデルです。
本体の変更はなく、正式Nightlyとは別のローカル実行です。
[第6章×第27章の設計・独立検算・制限](#generated-enum-navigation)を参照してください。

遅延報告引数の追加（2026-11-03）：当時は**76モデル・2,814件・108章対**です。
実行直前に上流mainを取得・再ビルドしたkirimasim `7654825d`＋保持中の未コミット修正で、
[全クロス保存実行](../coverage/interaction-results/cross76-kirimasim-7654825d-deferarg.json)は
**2,281 pass・529 unsupported・既存configの4 fail**です。新規29件はすべて解析成功・PASSで、
従来2,785件の入力fingerprintと状態分類は不変、全選択ケースPASSは49モデルです。
本体コードの追加変更はありません。正式Nightly・upstream公開版の結果とは区別します。
[第13章×第16章の設計・独立検算・制限](#deferred-argument-capture)を参照してください。

各実行の版はリンク先JSONに記録しています。以下のモデル別説明にある追加件数・全体件数・ 検査結果は、断りがなければそのモデルを追加した時点の記録です。現在の集計はこの概要の先頭と [生成レポート](interaction-coverage.md)を参照してください。

承認済みラベル取消しの実装（2026-11-03）：upstream main `7654825d`＋未コミット修正で[全2,785件](../coverage/interaction-results/cross75-kirimasim-7654825d-labelcancel-final.json)を実行し、**2,252 pass・529 unsupported・configの4 fail**でした。遅延報告31件は全PASSで、全選択ケースPASSは48モデルです。入力fingerprintは不変で、inside修正時点からの変化はラベル取消し5件のfail→passだけです。[承認後の実装・再現記録](cross-verification-followup.md)を参照してください。

inside修正の取り込み（2026-11-03）：ローカルmain `26a3e5a3`に未コミット修正を加えた[全2,785件](../coverage/interaction-results/cross75-kirimasim-26a3e5a3-insidefix.json)は**2,247 pass・529 unsupported・9 fail**です。従来のinside不一致2件だけがPASSへ変わり、入力fingerprintは不変です。元の失敗snapshotは保持し、正式Nightly・upstream公開版とは区別します。[切り分け・19機構の一覧・次の章対](cross-verification-followup.md)を参照してください。

clocking通知追加（2026-11-03）：当時は**75モデル・2,785件・107章対**です。実行直前に取得・ビルドしたkirimasim `f3ea0379a7e5`の[全クロス実行](../coverage/interaction-results/cross75-kirimasim-f3ea0379.json)は**2,245 pass・529 unsupported・既存11 fail**でした。新規24件は全てparse可能で、12件PASS・`input #0`未対応12件です。従来2,761件の入力fingerprintと状態分類は不変で、全選択ケースPASSは47モデルです。固定Verilatorの両seedは各12 pass・12 known、固定Icarusは24件ビルド拒否です。章14×15を登録し、E候補3章対・C候補1章対が残ります。[設計・独立照合・制限](#clocking-named-event)を参照してください。

2026-11-03の遅延報告disable追加：当時は**74モデル・2,761件・106章対**でした。実行直前に上流mainを取得・ビルドしたkirimasim `786c94bbeafb`の[全クロス保存実行](../coverage/interaction-results/cross74-kirimasim-786c94bb.json)は**2,233 pass・517 unsupported・11 fail**です。新規31件はすべて解析成功、26 pass・ラベル取消し5 failでした。従来2,730件の入力ハッシュと結果区分は同じです。新規5件を出力差として再現し、正常対照4件と対象報告がない別対照1件も保存しました。全選択ケースPASSは47モデルです。固定Verilatorは両seedで13 pass・18 known、固定Icarusは23件ビルド拒否・8件出力不一致です。第9章×第16章を登録し、E候補3対・C候補2対です。[設計・独立検算・再現出力](#deferred-disable-reports)を参照してください。

同日のコンテナsample追加時点では**73モデル・2,730件・105章対**でした。実行直前に上流mainを取得・ビルドしたkirimasim `786c94bbeafb`の[全クロス保存実行](../coverage/interaction-results/cross73-kirimasim-786c94bb.json)は**2,207 pass・517 unsupported・既存6 fail**です。新規33件はすべて解析成功・covergroup未対応です。従来2,697件の入力ハッシュと結果区分は同じで、全選択ケースPASSは47モデルです。固定Verilatorは両seedで33件すべて一致し、固定Icarusは33件ともビルド拒否でした。第7章×第19章を登録し、E候補4対・C候補2対です。[設計・独立検算・実行限界](#container-coverage-sampling)を参照してください。

同日のprogramアサーション試行追加時点では**72モデル・2,697件・104章対**でした。実行直前に上流mainを取得・ビルドしたkirimasim `786c94bbeafb`の[全クロス保存実行](../coverage/interaction-results/cross72-kirimasim-786c94bb.json)は**2,207 pass・484 unsupported・既存6 fail**です。新規27件はすべて解析成功・並行アサーション未対応です。従来2,670件の入力ハッシュと結果区分は同じで、全選択ケースPASSは47モデルです。固定Verilatorは両seedで18 pass・9 known、固定Icarusは27件ともビルド拒否でした。第16章×第24章を登録し、E候補4対・C候補3対です。[設計・独立検算・実行限界](#program-assertion-attempts)を参照してください。

同日のcheckerサンプリング追加時点では**71モデル・2,670件・103章対**でした。実行直前に上流mainを取得・ビルドしたkirimasim `2ffb5dddca04`の[全クロス保存実行](../coverage/interaction-results/cross71-kirimasim-2ffb5ddd.json)は**2,207 pass・457 unsupported・既存6 fail**です。新規27件の解析は成功し、実行はcheckerインスタンスが未対応でした。従来2,643件の入力ハッシュと結果区分はすべて同じで、全選択ケースPASSは47モデルのままです。固定Verilatorは両seedで25 pass・2 known、固定Icarusは27件ともビルド拒否です。第16章×第17章と、interface配置7件に第17章×第25章を登録し、E候補5対・C候補3対です。[設計・独立モデル・実行限界](#checker-assertion-sampling)を参照してください。

同日のSDF条件付きパス追加時点では**70モデル・2,643件・101章対**でした。実行直前に上流mainを取得・ビルドしたkirimasim `2ffb5dddca04`の[全クロス保存実行](../coverage/interaction-results/cross70-kirimasim-2ffb5ddd.json)は**2,207 pass・430 unsupported・既存6 fail**です。新規18件の解析は成功し、実行は条件付きパス12件・$sdf_annotate 6件で未対応の診断でした。従来2,625件の入力ハッシュと結果区分はすべて同じで、全選択ケースPASSは47モデルのままです。固定Icarusは3 pass・15 known、固定Verilatorは両seedで18 knownです。第30章×第32章を登録し、E候補は6対です。[設計・正常対照・故障注入・限界](#sdf-conditional-paths)を参照してください。

同日のSV/DPI配列問い合わせ追加時点では**69モデル・2,625件・100章対**でした。実行直前に上流mainを取得・ビルドしたkirimasim `50f1f77b8c94`の[全クロス保存実行](../coverage/interaction-results/cross69-kirimasim-50f1f77b.json)は**2,207 pass・412 unsupported・既存6 fail**です。新規19件は解析が成功しましたが、ランナーがCコード付きテストを未対応に分類し、DPI実行は未確認です。従来2,606件の入力ハッシュと結果区分はすべて同じで、全選択ケースPASSは47モデルのままです。固定Verilatorは両seedで11 pass・8 known（範囲の不一致2件・ビルド拒否6件）でした。第20章×第35章を登録し、C候補は4対です。[設計・対照・確認限界](#sv-dpi-array-queries)を参照してください。

同日の自動イベント寿命追加時点では**68モデル・2,606件・99章対**でした。実行直前に上流mainを取得・ビルドしたkirimasim `50f1f77b8c94`の[全クロス保存実行](../coverage/interaction-results/cross68-kirimasim-50f1f77b.json)は**2,207 pass・393 unsupported・既存6 fail**です。新規18件は解析が成功し、実行はイベント値操作が未対応です。従来2,588件の入力ハッシュと結果区分はすべて同じで、全選択ケースPASSは47モデルのままです。固定Icarus／Verilatorは新規18件をビルド時に拒否しました。第7章×第15章を登録し、E候補は7対です。[設計・独立検算・確認限界](#aggregate-event-lifetime)を参照してください。

同日のdist優先順位追加時点では**67モデル・2,588件・98章対**でした。実行直前に上流mainを取得・ビルドしたkirimasim `50f1f77b8c94`の[全クロス保存実行](../coverage/interaction-results/cross67-kirimasim-50f1f77b.json)は**2,207 pass・375 unsupported・既存6 fail**です。新規31件は解析が成功し、実行はrandomize未対応です。従来2,557件の入力ハッシュと結果区分はすべて同じで、全選択ケースPASSは47モデルのままです。固定Verilatorは両seedで19件が一致し、全重みゼロを含む12件は不一致です。第11章×第18章を登録し、E候補を8対へ減らしました。[設計・補助対照・確認範囲](#distribution-expression-binding)を参照してください。

前日のgenerate default disable追加時点では**66モデル・2,557件・97章対**でした。実行直前に上流mainを取得・ビルドしたkirimasim `2edfebbc6270`の[全クロス保存実行](../coverage/interaction-results/cross66-kirimasim-2edfebbc.json)は**2,207 pass・344 unsupported・既存6 fail**です。新規18件は解析が成功し、実行は並行アサーション未対応です。従来2,539件の入力ハッシュと結果区分はすべて同じで、全選択ケースPASSは47モデルのままです。固定Verilatorは両seedで5件が一致し、13件は出力不一致です。第16章×第27章を登録し、E候補を9対へ減らしました。[設計・対照・確認範囲](#generate-default-disable-scopes)を参照してください。

同日の配列リダクション制約追加時点では**65モデル・2,539件**でした。実行直前に上流mainと照合してビルドしたkirimasim `80859f34f0aa`の[全クロス保存実行](../coverage/interaction-results/cross65-kirimasim-80859f34.json)は**2,207 pass・326 unsupported・既存6 fail**です。新規13件の解析は成功し、固定配列8件はrandomize、動的配列5件はクラス内配列操作が未対応です。従来2,526件の入力ハッシュと結果区分は同じです。第7章×第18章を登録し、章対は96対、全選択ケースPASSは47モデルです。固定Verilator 5.052は両seedとも元の13件が出力不一致、固定Icarus Verilog 13.0は全13件をビルド時に拒否しました。固定版oracleは追加していません。[設計と補助対照の確認範囲](#array-reduction-constraints-and-retention)を参照してください。

同日の連想配列問い合わせ追加時点では**64モデル・2,526件**でした。実行直前に上流mainと照合してビルドしたkirimasim `80859f34f0aa`の[全クロス保存実行](../coverage/interaction-results/cross64-kirimasim-80859f34.json)は**2,207 pass・313 unsupported・既存6 fail**です。新規18件の解析は成功し、実行は型付き連想配列変数が未対応です。従来2,508件の入力ハッシュと結果区分は同じです。第7章×第20章を登録し、章対は95対、全選択ケースPASSは47モデルです。固定Verilator 5.052は両seedとも新規18件が出力不一致、固定Icarus Verilog 13.0は全18件をビルド時に拒否しました。固定版oracleは追加せず、規格に基づく期待値を保持しています。[設計と確認範囲](#associative-array-domains-and-allocation)を参照してください。

前日のclocking iff追加時点では**63モデル・2,508件**でした。実行直前に上流mainと照合してビルドしたkirimasim `80859f34f0aa`の[全クロス保存実行](../coverage/interaction-results/cross63-kirimasim-80859f34.json)は**2,207 pass・295 unsupported・既存6 fail**です。新規12件はガード付きclocking event未対応で、解析はすべて成功しました。従来2,496件の入力ハッシュと結果区分は同じです。第9章×第14章を登録し、章対は94対、全選択ケースPASSは47モデルです。固定Verilator 5.052は両seedともスカラ条件4件が一致し、ベクタ条件8件はビルド時内部エラーです。[設計と確認範囲](#clocking-event-guards-and-held-samples)を参照してください。

同日のクラスvirtual interface追加時点では**62モデル・2,496件**でした。実行直前に上流mainと照合してビルドしたkirimasim `80859f34f0aa`の[全クロス保存実行](../coverage/interaction-results/cross62-kirimasim-80859f34.json)は**2,207 pass・283 unsupported・既存6 fail**です。新規13件はクラス内のvirtual interface型が未対応で、解析はすべて成功しました。従来2,483件の入力ハッシュは同じです。うち強度表示31件がunsupportedからPASSへ改善し、ほかの2,452件の結果区分は同じです。第8章×第25章を登録し、章対は93対、全選択ケースPASSは47モデルです。固定Verilator 5.052は両seedとも新規13件すべてが一致しました。[設計と確認範囲](#class-virtual-interface-rebinding)を参照してください。

同日の強度表示追加時点では**61モデル・2,483件**でした。実行直前に上流mainと照合してビルドしたkirimasim `f2d9a1136576`の[全クロス保存実行](../coverage/interaction-results/cross61-kirimasim-f2d9a113.json)は**2,176 pass・301 unsupported・既存6 fail**です。新規31件は`%v`未対応で、従来2,452件の入力ハッシュと結果区分は同じです。新規31件の構文・意味解析はすべて成功しました。第21章×第28章を登録し、章対は92対、全選択ケースPASSは46モデルです。固定Icarus Verilog 13.0は新規31件すべてが一致しました。[設計と確認範囲](#resolved-strength-formatting)を参照してください。

同日のクラス配列追加時点では**60モデル・2,452件**でした。実行直前に上流mainと照合してビルドしたkirimasim `f2d9a1136576`の[全クロス保存実行](../coverage/interaction-results/cross60-kirimasim-f2d9a113.json)は**2,176 pass・270 unsupported・既存6 fail**です。新規18件は6 pass・12 unsupportedで、従来2,434件の入力ハッシュと結果区分は同じです。新規18件の構文・意味解析はすべて成功しました。第7章×第8章を登録し、章対は91対、全選択ケースPASSは46モデルです。固定Verilator 5.052は両seedとも新規18件すべてが一致しました。[設計と確認範囲](#class-array-storage-and-shared-elements)を参照してください。

同日のDPI open array追加時点では**59モデル・2,434件**でした。実行直前に上流mainと照合してビルドしたkirimasim `f2d9a1136576`の[全クロス保存実行](../coverage/interaction-results/cross59-kirimasim-f2d9a113.json)は**2,170 pass・258 unsupported・既存6 fail**です。新規30件はランナーのC読込み未対応で、従来2,404件の入力ハッシュと結果区分は同じです。別途行った解析は24件が成功し、合法なキュー6件が引数の型照合で拒否されました。第7章×第35章を登録し、章対は90対、全選択ケースPASSは46モデルです。固定Verilator 5.052は両seedとも固定配列18件が一致し、動的配列・キュー12件は既知のビルド失敗です。[設計と確認範囲](#dpi-open-array-shape-and-copyback)を参照してください。

同日のclocking/assertion追加時点では**58モデル・2,404件**でした。実行直前に上流mainと照合してビルドしたkirimasim `1144b2acab1e`の[全クロス保存実行](../coverage/interaction-results/cross58-kirimasim-1144b2ac.json)は**2,170 pass・228 unsupported・既存6 fail**です。新規18件は並行アサーション未対応で、従来2,386件の入力ハッシュと結果区分は同じです。第14章×第16章を登録し、章対は89対、全選択ケースPASSは46モデルです。固定Verilator 5.052は両seedとも新規18件すべてが一致しました。[設計と確認範囲](#clocking-inputs-and-assertion-clocks)を参照してください。

同日の継承制約追加時点では**57モデル・2,386件**でした。実行直前に上流mainと照合してビルドしたkirimasim `1144b2acab1e`の[全クロス保存実行](../coverage/interaction-results/cross57-kirimasim-1144b2ac.json)は**2,170 pass・210 unsupported・既存6 fail**です。新規13件はrandomize未対応で、従来2,373件の入力ハッシュと結果区分は同じです。第8章×第18章を登録し、章対は88対、全選択ケースPASSは46モデルです。固定Verilator 5.052は両seedとも新規13件すべてが一致しました。[設計と確認範囲](#constraint-inheritance-and-failure-retention)を参照してください。

同日のDPI/NBA追加時点では**56モデル・2,373件**でした。実行直前の上流mainからビルドしたkirimasim `1144b2acab1e`の[全クロス保存実行](../coverage/interaction-results/cross56-kirimasim-1144b2ac.json)は**2,170 pass・197 unsupported・既存6 fail**です。新規18件はCコード読込み未対応で、従来2,355件の入力ハッシュと結果区分は同じです。第10章×第35章を登録し、章対は87対、全選択ケースPASSは46モデルです。固定Verilator 5.052は両seedとも新規14件が一致し、65ビットのoutput/inout書戻し4件がビルド時の内部エラーです。[設計と確認範囲](#dpi-copyback-and-nba-capture)を参照してください。

同日のイベント再結合追加時点では**55モデル・2,355件**でした。 実行直前の上流mainを確認してビルドしたkirimasim `ddf48e2b0436`で、新規27件はすべてイベント値の操作が未対応でした。 [全クロスの保存実行](../coverage/interaction-results/cross55-kirimasim-ddf48e2b.json)は 2,170 pass・179 unsupported・既存6 failです。従来2,328件の入力ハッシュと結果区分は同じです。 第6章×第15章を登録し、章対は86対、全選択ケースPASSは46モデルです。 [イベント再結合の設計・確認範囲](#イベント変数の再結合と登録済み待機の保持)を参照してください。

同日のmailbox追加時点では**54モデル・2,328件**でした。 実行直前の上流mainを確認してビルドしたkirimasim `d0865eb65999`で、新規36件はすべてmailbox型未対応でした。 [全クロスの保存実行](../coverage/interaction-results/cross54-kirimasim-d0865eb6.json)は 2,170 pass・152 unsupported・既存6 failです。従来2,292件の入力ハッシュと結果区分は同じです。 第8章×第15章を登録し、章対は85対、全選択ケースPASSは46モデルです。 [mailboxの設計・固定版での確認・適用限界](#mailboxのclassハンドルと別名経由の更新)を参照してください。

同日のinterface import追加時点では**53モデル・2,292件**でした。 全体回帰前の上流更新へ合わせてビルドしたkirimasim `4fb5f6b1aec8`で、新規36件はすべてPASSしました。 [全クロスの保存実行](../coverage/interaction-results/cross53-kirimasim-4fb5f6b1.json)は 2,170 pass・116 unsupported・既存6 failです。従来2,256件の入力ハッシュと結果分類は同じです。 第25章×第26章・第6章×第26章を登録し、章対は84対、全選択ケースPASSは46モデルになりました。 [interfaceヘッダのimport・型変換の設計と確認](#interfaceヘッダのimportとpackage関数の型変換)を参照してください。

同日の逐次UDP追加時点は**52モデル・2,256件**でした。 全体回帰の直前に検出した上流更新へ合わせ、再構成・ビルドしたkirimasim `3550d77474f1`で、新規36件はすべてPASSしました。 [全クロスの保存実行](../coverage/interaction-results/cross52-kirimasim-3550d774.json)は 2,134 pass・116 unsupported・既存6 failです。従来2,220件の入力ハッシュは同じです。 本体の更新により、クラスメソッドの既存18件がunsupportedからpassへ改善しました。ほかの結果分類は同じです。 第27章×第29章・第6章×第29章を登録し、章対は82対、全選択ケースPASSは45モデルになりました。 [逐次UDPの生成・状態保持・入力変換の設計と確認](#generateで生成した逐次udpの状態と入力変換)を参照してください。

同日のUDP追加時点は**51モデル・2,220件**でした。 実行直前に上流mainとビルド版を照合したkirimasim `4b58e29f8c94`で、新規25件はすべてPASSしました。 [全クロスの保存実行](../coverage/interaction-results/cross51-kirimasim-4b58e29f.json)は 2,080 pass・134 unsupported・既存6 failです。従来2,195件の入力ハッシュと結果分類は同じです。 第28章×第29章を登録し、章対は80対、全選択ケースPASSは44モデルになりました。 [UDPの配列接続と強度の設計・確認](#udpの配列接続と駆動強度の解決)を参照してください。

同日のconfig追加時点は**50モデル・2,195件**でした。 実行直前に上流mainとビルド版を照合したkirimasim `4b58e29f8c94`で、新規41件は37 pass・4 failでした。 [全クロスの保存実行](../coverage/interaction-results/cross50-kirimasim-4b58e29f.json)は 2,055 pass・134 unsupported・6 fail（既存2件と新規4件）です。従来2,154件の入力ハッシュと結果分類は同じです。 第23章×第33章・第27章×第33章を登録し、章対は79対、全選択ケースPASSは43モデルです。 [configとgenerateの設計、全体リセットの差異](#configのパラメータ設定とgenerateの形状)を参照してください。

同日のprogram Reactive追加時点は**49モデル・2,154件**でした。 実行直前に上流mainとビルド版を照合したkirimasim `4b58e29f8c94`で、新規36件はすべてPASSしました。 [全クロスの保存実行](../coverage/interaction-results/cross49-kirimasim-4b58e29f.json)は 2,018 pass・134 unsupported・既存2 failです。従来2,118件の入力ハッシュと結果分類は同じです。 第4章×第24章・第10章×第24章・第6章×第24章を登録し、章対は77対、全選択ケースPASSは43モデルになりました。 [programのイベント領域の設計と確認](#programのイベント領域と非ブロッキング代入)を参照してください。

同日のgenerate interface追加時点は**48モデル・2,118件**でした。 実行直前に上流mainとビルド版を照合したkirimasim `4b58e29f8c94`で、新規36件はすべてPASSしました。 [全クロスの保存実行](../coverage/interaction-results/cross48-kirimasim-4b58e29f.json)は 1,982 pass・134 unsupported・既存2 failです。従来2,082件の入力ハッシュと結果分類は同じです。 第25章×第27章と第6章×第25章を登録し、章対は74対、全選択ケースPASSは42モデルになりました。 [generateとinterfaceの設計と確認](#generateで生成したinterfaceとmodport接続)を参照してください。

前日のdefault_nettype追加時点は**47モデル・2,082件**でした。 実行直前に上流mainとビルド版を照合したkirimasim `4b58e29f8c94`で、新規40件はすべてPASSしました。 [全クロスの保存実行](../coverage/interaction-results/cross47-kirimasim-4b58e29f.json)は 1,946 pass・134 unsupported・既存2 failです。従来2,042件の入力ハッシュと結果分類は同じです。 第6章×第22章と第22章×第23章を登録し、章対は72対、全選択ケースPASSは41モデルになりました。 [net型とポート宣言の設計と確認](#default_nettypeとポートnetの解決)を参照してください。

同日のprogram終了追加時点は**46モデル・2,042件**でした。 実行直前に上流mainとビルド版を照合したkirimasim `4b58e29f8c94`で、新規18件はすべてPASSしました。 [全クロスの保存実行](../coverage/interaction-results/cross46-kirimasim-4b58e29f.json)は 1,906 pass・134 unsupported・既存2 failです。従来2,024件の入力ハッシュと結果分類は同じです。 第9章×第24章と第15章×第24章を登録し、章対は70対、全選択ケースPASSは40モデルになりました。 [program終了の設計と確認](#program終了と子孫プロセスの取消し)を参照してください。

同日のメモリファイル追加時点は**45モデル・2,024件**でした。 実行直前に上流mainとビルド版を照合したkirimasim `4b58e29f8c94`で、新規36件はすべてPASSしました。 [全クロスの保存実行](../coverage/interaction-results/cross45-kirimasim-4b58e29f.json)は 1,888 pass・134 unsupported・既存2 failです。従来1,988件の入力ハッシュと結果分類は同じです。 第6章×第21章を登録し、章対は68対、全選択ケースPASSは39モデルになりました。 [メモリファイルの設計と確認](#型と範囲を組み合わせたメモリファイル入出力)を参照してください。

同日のpackage import追加時点は**44モデル・1,988件**でした。 実行直前に上流mainとビルド版を照合したkirimasim `4b58e29f8c94`で、新規39件はすべてPASSしました。 [全クロスの保存実行](../coverage/interaction-results/cross44-kirimasim-4b58e29f.json)は 1,852 pass・134 unsupported・既存2 failです。従来1,949件の入力ハッシュと結果分類は同じです。 第23章×第26章を登録し、章対は67対、全選択ケースPASSは38モデルになりました。 [importとポート接続の設計と確認](#packageのimportとワイルドカードポート接続)を参照してください。

同日の連続代入遅延追加時点は**43モデル・1,949件**でした。 実行直前に上流mainとビルド版を照合したkirimasim `4b58e29f8c94`で、新規63件はすべてPASSしました。 [全クロスの保存実行](../coverage/interaction-results/cross43-kirimasim-4b58e29f.json)は 1,813 pass・134 unsupported・既存2 failです。従来1,886件の入力ハッシュと結果分類は同じです。 第10章×第28章・第6章×第28章を新しく登録し、章対は66対、全選択ケースPASSは37モデルになりました。 [連続代入遅延の設計と確認](#連続代入の遅延と短パルスの除去)を参照してください。

同日のイベント引数追加時点は**42モデル・1,886件**でした。 実行直前に上流mainとビルド版を照合したkirimasim `4b58e29f8c94`で、新規13件はすべてPASSしました。 [全クロスの保存実行](../coverage/interaction-results/cross42-kirimasim-4b58e29f.json)は 1,750 pass・134 unsupported・既存2 failです。従来1,873件の入力ハッシュと結果分類は同じです。 第4/13/25/26章×第15章を新しく登録し、章対は64対、全選択ケースPASSは36モデルになりました。 [イベント引数の設計と確認](#イベント引数によるスコープ間の同期)を参照してください。

同日のデフォルト引数追加時点は**41モデル・1,873件**でした。 実行直前に上流mainとビルド版を照合したkirimasim `4b58e29f8c94`で、新規36件はすべてPASSしました。 [全クロスの保存実行](../coverage/interaction-results/cross41-kirimasim-4b58e29f.json)は 1,737 pass・134 unsupported・既存2 failです。従来1,837件の入力ハッシュと結果分類は同じです。 第13章×第23章・第23章×第25章を登録し、章対は60対、全選択ケースPASSは35モデルになりました。 [デフォルト引数の設計と確認](#デフォルト引数と階層呼出しのスコープ)を参照してください。

同日のgenerate追加時点は**40モデル・1,837件**でした。 実行直前に上流mainとビルド版を照合したkirimasim `4b58e29f8c94`で、新規36件はすべてPASSしました。 [全クロスの保存実行](../coverage/interaction-results/cross40-kirimasim-4b58e29f.json)は 1,701 pass・134 unsupported・既存2 failです。従来1,801件の入力ハッシュと結果分類は同じです。 第10/23/26章×第27章を登録し、章対は58対、全選択ケースPASSは34モデルになりました。 [generateの設計と確認](#generate階層でのpackageと局所宣言の名前探索)を参照してください。

同日の暗黙プロセス追加時点は**39モデル・1,801件**でした。 実行直前に上流mainとビルド版を照合したkirimasim `95eefebeb952`で、新規36件はすべてPASSしました。 [全クロスの保存実行](../coverage/interaction-results/cross39-kirimasim-95eefebe.json)は 1,665 pass・134 unsupported・既存2 failです。従来1,765件の入力ハッシュと結果分類は同じです。 第9章×第25章・第13章×第25章を登録し、章対は55対、全選択ケースPASSは33モデルになりました。 [暗黙プロセスの設計と確認](#暗黙の感度リストとラッチ保持)を参照してください。

同日のループ代入追加時点は**38モデル・1,765件**でした。 実行直前に上流mainとビルド版を照合したkirimasim `95eefebeb952`で、新規36件はすべてPASSしました。 [全クロスの保存実行](../coverage/interaction-results/cross38-kirimasim-95eefebe.json)は 1,629 pass・134 unsupported・既存2 failです。従来1,729件の入力ハッシュと結果分類は同じです。 第10章×第12章・第10章×第25章を登録し、章対は53対、全選択ケースPASSは32モデルになりました。 [ループ代入の設計と確認](#ループ代入の更新順序とインスタンスの独立性)を参照してください。

同日の関数return追加時点は**37モデル・1,729件**でした。 実行直前に上流mainとビルド版を照合したkirimasim `3a31b060c158`で、新規36件はすべてPASSしました。 [全クロスの保存実行](../coverage/interaction-results/cross37-kirimasim-3a31b060.json)は 1,593 pass・134 unsupported・既存2 failです。従来1,693件の入力ハッシュと結果分類は同じです。 第12章×第13章・第13章×第26章を登録し、章対は51対、全選択ケースPASSは31モデルになりました。 [関数returnの設計と確認](#ループからの関数returnと状態の共有範囲)を参照してください。

同日のクラスメソッド追加時点は**36モデル・1,693件**でした。 実行直前に上流mainとビルド版を照合したkirimasim `3a31b060c158`で、新規36件は クラス型が未対応でした。[全クロスの保存実行](../coverage/interaction-results/cross36-kirimasim-3a31b060.json)は 1,557 pass・134 unsupported・既存2 failです。従来1,657件の入力ハッシュと結果分類は同じです。 第6章×第8章・第8章×第13章を登録し、モデル登録済みの章対は49対になりました。 [クラスメソッドの設計と確認](#クラスメソッドの呼出し先と再帰引数)を参照してください。

同日のアサーション・コンテナwait追加時点は**35モデル・1,657件**でした。 実行直前に上流mainを取得し、再構成・ビルド・版の一致を確認したkirimasim `3a31b060c158`で、 コンテナwaitの36件はすべて一致しました。アサーションの36件はconcurrent assertion自体が未対応です。 [全クロスの保存実行](../coverage/interaction-results/cross35-kirimasim-3a31b060.json)は 1,557 pass・98 unsupported・2 failで、従来1,585件の入力ハッシュと結果分類は同じです。 コンテナwaitの214ペア・3因子88組・必須6件はすべて成功で充足しました。 アサーションの225ペア・3因子96組・必須7件は計画として保持し、未対応によって分母を減らしていません。 [アサーションの設計と比較](#アサーションのサンプル値とactionのライブ値)と [コンテナwaitの設計と確認](#コンテナ変更とwaitの起床)を参照してください。

同日のクロッキング入力追加では 33 モデル・ 1,585 件でした。実行直前に上流mainを取得し、再構成・ビルド・版の一致を確認した kirimasim `55ce80b9d5bc` で、 新規の `clocking_input_sampling` 36 件は 24 pass・ 12 unsupported・ 0 failでした。[全クロスの保存実行](../coverage/interaction-results/cross33-kirimasim-55ce80b9.json) は 1,521 pass・ 62 unsupported・ 2 fail である。従来 1,549 件の入力ハッシュと結果分類は同じです。新モデルは 165 ペア・ 3 因子 72 組・必須 5 件を計画していますが、実行による充足は未達です。入力スキュー# 0 とvirtual modport型の未対応を、合法な計画から除外していません。[設計と固定版・故障注入の確認](#クロッキング入力のサンプリングと参照経路) を参照してください。

同日の引数結合追加では 32 モデル・ 1,549 件でした。実行直前に上流mainとビルド版を照合した kirimasim `a08e3489b8ab` で、 新規の `argument_binding_index` 36 件はすべて一致しました。[全クロスの保存実行](../coverage/interaction-results/cross32-kirimasim-a08e3489.json) は 1,497 pass・ 50 unsupported・ 2 fail である。従来 1,513 件の入力指紋と結果の分類は同じです。新モデルの 162 ペア・ 3 因子 63 組・必須 5 件はすべて成功で充足しました。未対応と不一致が残る 3 モデルは今回の追加対象とは別です。[引数結合の設計と確認記録](#引数の結合と呼出し後の添字変更) も参照してください。

同日のキュー参照追加では 31 モデル・ 1,513 件でした。実行直前に上流mainとビルド版を照合した kirimasim `29ad73153518` で、 新規の `queue_element_reference` 60 件はすべて一致しました。[全クロスの保存実行](../coverage/interaction-results/cross31-kirimasim-29ad7315.json) は 1,461 pass・ 50 unsupported・ 2 fail である。従来 1,453 件の入力指紋と結果の分類は同じです。新モデルの 257 ペア・ 3 因子 96 組・必須 5 件はすべて成功で充足しましたが、 insideとcase insideの不一致 2 件と、 3 モデルの未対応 50 件は残っています。[キュー参照の設計と確認記録](#キュー要素への参照と要素の寿命) も参照してください。

同日の先行追加では 30 モデル・ 1,453 件でした。新しい `event_or_iff` の 27 件は、 実行直前に上流mainとビルド版を照合した kirimasim `17b7192b4f05` ですべて一致しました。[全クロスの保存実行](../coverage/interaction-results/cross30-kirimasim-17b7192b.json) は 1,401 pass・ 50 unsupported・ 2 fail である。従来 1,426 件の入力指紋は変更していません。以前の `f303beca` と比べて配列スライス 6 件がunsupportedからpassへ変わり、 insideとcase insideの符号付き配列に関する不一致 2 件は残っています。新規 27 件の対象 104 ペア・ 3 因子 59 組・必須 4 件はすべて成功で充足しましたが、 全 30 モデルの成功を意味しません。[モデルの設計と確認記録](#イベントorと項ごとのiff条件) も参照してください。

以下は2026-10-30の記録です。

2026-10-30に保存した、スイート`af21eff0`以降の記録です。各項目に対象の版を示します。現在の計画と、各実行の入力ハッシュを 照合した集計は[自動レポート](interaction-coverage.md)を正とします。 この節の値を、後から更新されたシミュレータの対応状況へ読み替えないでください。

- 登録は27モデル、短時間実行の対象は1,346件です。スイート全体の9,095件とは範囲が異なります。
- 実行直前の上流mainを確認してビルドしたkirimasim `74fb2340925a`では、 [保存実行](../coverage/interaction-results/cross27-kirimasim-latest.json)の1,313件が一致し、 32件が未対応、1件が不一致でした。
- 複合シフト代入の40件はすべて一致しています。集合所属判定の46件は、 19件一致・26件未対応・1件不一致です。この2モデルの計画上の対象網羅と、実行の充足は別です。
- 集合所属判定の成功で確認できた対象は、305ペア中208組、3因子174組中84組です。 必須5件は1件一致・3件未対応・1件不一致で、モデル全体の充足は未達です。
- 32件の未対応は、従来の配列スライス代入6件と、集合所属判定で動的配列・キューを読む26件です。 不一致1件は、幅と符号が異なる固定配列要素と個別列挙の判定結果が食い違うケースです。 [最小例・対照条件・ビルド証跡](../coverage/interaction-qualification/20261030-inside.json)を保存しています。
- 同日、実行直前の上流mainを確認して再ビルドしたkirimasim `fb79248e46f6`でも全1,346件を実行し、 [別の保存実行](../coverage/interaction-results/cross27-kirimasim-fb79248e.json)として残しました。 1,313件一致・32件未対応・1件不一致で、状態が変わったケースはありません。入力ハッシュも同じです。
- 範囲指定のモデルを加えた28モデル・1,392件は、実行直前の上流mainを確認してビルドした kirimasim `f303becad9ca`で[保存実行](../coverage/interaction-results/cross28-kirimasim-f303beca.json)し、 1,343件一致・48件未対応・1件不一致でした。従来の1,346件の状態は`fb79248e46f6`の実行と同じです。 範囲指定の46件は30件一致・16件未対応で、未対応はすべて許容差の範囲 （`tolerance range (not implemented yet)`）です。一致で確認できた対象は303ペア中252組、 3因子178組中117組、必須6件中4件で、このモデルの充足も未達です。
- case insideのモデルを加えた29モデル・1,426件は、同じkirimasim `f303becad9ca`で [保存実行](../coverage/interaction-results/cross29-kirimasim-f303beca.json)し、 1,368件一致・56件未対応・2件不一致でした。従来の1,392件の状態は28モデルの実行と同じです。 case insideの34件は25件一致・8件未対応・1件不一致です。未対応は関数呼び出しの項目 （`set member with side effects (not implemented yet)`）、不一致は符号付き固定配列の項目です。 一致で確認できた対象は315ペア中274組、3因子154組中115組、必須7件中3件です。

[Checkの構成](../.github/workflows/check.yml)と [実行履歴](https://github.com/kurochan001/kirimasim-tests/actions/workflows/check.yml)も参照してください。 Checkの成功は、固定oracle対象や生成物・台帳の整合性などの 検査が通ったことを示し、kirimasimの全件合格や全クロスの充足を示すものではありません。 `--require-pass`は指定したモデルの全対象組合せと必須ケースの成功を、保存実行ごとに判定します。 この回の集合所属判定では未達となります。

これらは選択したクロスの保存実行であり、Nightlyの全スイート実行とは別です。 Nightlyと比較するときは、対象スイートのコミット、シミュレータの版、実行範囲を確認してください。 Icarus・Verilatorの固定参照版の差異は[差異一覧](simulator-differences.ja.md)と、 末尾のモデル別確認記録に整理しています。

<a id="implemented-models"></a>

## 導入済みのモデル

<a id="scheduling-and-value-observation"></a>

### スケジューリングと値の観測

`scheduling_visibility`は既存の`scheduling`生成器を利用します。 書き込み方法、読み取り方法、実行する場所、遅延を因子にし、制約を満たす325通りから 短時間実行用に51件を選びます。全因子対の126組に加え、 「書き込み方法×読み取り方法×遅延」の51組を網羅します。

各ケースの書き込みと観測時刻・イベント領域は既存生成器の参照モデルに対応します。 規格で観測結果が定まらない場合などは既存の`allowed()`で除外します。 シミュレータの未対応機能を理由にモデルの分母を減らす制約ではありません。 既存の325件と期待値は保持し、通常の全件実行でも引き続き実行します。

<a id="determining-nonblocking-assignment-values-and-destinations"></a>

### ノンブロッキング代入の値と代入先の確定

`nba_capture`は次の因子を組み合わせる、新しい36件の生成テストです。

- 幅：1、32、33、64、65、129ビット。
- 状態型：2値型の`bit`、4値型の`logic`。
- 入力値：最上位・最下位ビットが立った既知値、X、Z。
- 代入先：スカラ、固定長のアンパック配列。
- 配列の添字方向：非該当、昇順`[2:3]`、降順`[3:2]`。
- 代入を実行する場所：initial、automaticタスク。
- 更新タイミング：遅延なし、代入内遅延`#1`。

スカラでは添字方向を非該当とし、配列では昇順・降順を選びます。 直積864通りのうち制約を満たす432通りを候補にし、全因子対162組と、 「幅×状態×入力値」の36組、「代入先×場所×更新タイミング」の8組を 36件で網羅します。さらに次の3件を、他のケースで因子の組合せを代替できても保持します。

- 65ビット、logic、X、降順配列、automaticタスク、遅延付きNBA。
- 129ビット、logic、Z、昇順配列、automaticタスク、遅延付きNBA。
- 129ビット、bit、X、降順配列、automaticタスク、遅延なしNBA。

NBAをスケジュールした直後に元の値と添字を変更します。代入直後、変更した刺激、 時刻1のActive領域、時刻2の結果を表示し、元の値と代入先が確定していること、 隣接要素が変わらないこと、遅延付きNBAより先にActive領域の読み取りが行われることを 期待出力で判定します。タスクを選んだケースでは、更新前にタスクが復帰しています。 代入先の寿命はstaticです。automatic変数や動的配列要素へのNBAは対象外です。

期待値はIEEE 1800-2023の10.4.2、9.4.5、4.4.2.2、4.4.2.4、6.11.2、 13.5.1、7.4.1を基にPythonで計算します。X/Zを含むケースには、bitへの変換を 確認する場合も含めて`:fourstate: yes`を付けます。テスト内に機能名が存在することだけで クロスの充足を認定しません。

<a id="operation-width-signedness-and-assignment-context"></a>

### 演算の幅・符号・代入コンテキスト

`expression_context`は、左オペランドの幅（1・32・33・64・65・129）、 右オペランドと代入先の幅（左に対し1ビット狭い・同じ・1ビット広い）、 両オペランドそれぞれの符号属性、加算・減算・乗算をクロスします。 幅0になる組合せを除いた588通りから51件を選びます。 全因子対143組に加え、「幅×代入先の幅×演算子」の51組と 「左の符号×右の符号×演算子」の12組を網羅します。

1件ごとに4組の入力を与え、負値、最上位ビット、桁上がり、切り捨てを確認します。 期待値は11.6.1・11.8.1・11.8.2に基づき、演算前に代入先の幅も含めて 評価幅を決め、両オペランドがsignedのときだけ符号拡張します。 129ビットの符号付き乗算、65ビット付近の混合符号の加算、33ビット付近の減算を 必須ケースにします。除算、シフト、自己決定式によるコンテキストの遮断は今回のモデルに含みません。

<a id="packed-array-index-direction-and-writes-to-part-selects"></a>

### パック配列の添字方向と部分選択への書き込み

`packed_part_select`は、幅（1・32・33・64・65・129）、添字の昇順・降順、 インデックス付き部分選択の`+:`・`-:`、選択幅（1ビット・全体の半分）、 選択位置（下位端・上位端・内部）、bit/logic、既知値/X/Zをクロスします。 幅0の選択と、端・内部が同じ位置になる組合せを除いた744通りから36件を選びます。 全因子対162組と、「幅×状態×入力値」の36組、 「添字方向×選択方向×選択位置」の12組を網羅します。

添字の下限を4にして、0始まりを仮定した実装も検出対象にします。 実行時のベース添字と定数の選択幅で読み書きし、書き込み前後の全ビットと 選択範囲を表示します。既知値は元の選択範囲の反転値とし、書き込みが必ず変化を 起こすようにします。選択していないビットの保持も期待値で確認します。 期待値は11.5.1・7.4.1・6.11.2に基づき、添字の構文とは独立した ビットの重み順で計算します。範囲外アクセスは今回の対象外です。 65ビットの昇順`-:`によるZ書き込み、129ビットの内部へのX書き込み、 33ビットの上位端でのXからbitへの変換を必須ケースにします。

<a id="conditional-operator-xz-merging-and-destination-conversion"></a>

### 条件演算子のX/Z結合と代入先への変換

`conditional_merge`は、幅（1・33・65・129）、両分岐それぞれの符号属性、 条件（0・1・X・Z）、分岐値のパターン（同一既知値・反転既知値・同一X/Z・異なるX/Z）、 代入先の幅（1ビット狭い・同じ・1ビット広い）、bit/logicをクロスします。 幅0になる組合せを除いた1,408通りから32件を選びます。 全因子対185組と、「幅×条件×状態」の32組、 「条件×分岐パターン×状態」の32組、「左分岐の符号×右分岐の符号×代入先の幅」の12組を網羅します。

期待値は11.4.11・11.6.1・11.8.1・11.8.2・6.11.2に基づきます。 条件が既知なら片方を選び、X/Zなら拡張した両分岐を表11-20でビットごとに結合し、 最後に切り捨てとbitへの変換を適用します。同じ位置のZ/Zも、曖昧な条件ではXになります。 129ビットの同一X/Z分岐の結合、65ビットの混合符号の拡張、 33ビットからの切り捨てと2値変換を必須ケースにします。 両分岐の元の幅は同一とし、非整数型や副作用を持つ分岐式は対象外です。

<a id="shift-amount-signedness-and-operation-width"></a>

### シフト量・符号・演算幅

`shift_context`は、元の幅（1・32・33・64・65・129）、符号属性、 `<<`・`>>`・`<<<`・`>>>`、シフト量（0・1・幅−1・幅・幅+1・X・Z）、 既知値/X/Z、代入先の幅（1ビット狭い・同じ・1ビット広い）、bit/logicをクロスします。 幅0の代入先と、幅1で数値が重複する代表値を除いた5,520通りから56件を選びます。 全因子対298組に加え、「演算子×シフト量×符号」の56組と 「幅×入力値×状態」の36組を網羅します。

11.4.10・11.6.1・11.8.1・11.8.2・6.11.2に基づき、まず代入先の幅も含めて 左オペランドを拡張してからシフトします。元の幅と同じシフト量でも、評価幅が1ビット広い 場合には結果が残ることを確認します。右オペランドは結果の符号属性を変えません。 符号付き`>>>`はX/Zの符号ビットも複製し、シフト量がX/Zなら結果をXにした後で 最終的な2値変換を適用します。65ビットのZ符号、129ビットの切り捨て、 33ビットから広い代入先への論理右シフト、64ビットの幅超過シフトを必須ケースにします。

<a id="casts-and-type-conversion-in-subsequent-operations"></a>

### キャストと後続演算の型変換

`cast_pipeline`は、元の幅（1・32・33・64・65・129）、符号属性、既知値/X/Z、 キャスト（サイズ・signed・unsigned・bit型・logic型）、キャスト幅（1ビット狭い・同じ・ 1ビット広い）、後続演算（そのまま代入・1を加算）、代入先のbit/logicをクロスします。 signing castは幅を変えないため同じ幅だけとし、幅0も除いた1,512通りから32件を選びます。 全因子対214組と、「キャスト×入力値×後続演算」の30組、「幅×符号×状態」の24組、 「キャスト×キャスト幅×符号」の22組を網羅します。

6.24.1・6.11.2・11.6.1・11.8.1・11.8.2に基づき、キャストの中間値を先に確定させ、 元の幅+2の代入先へ拡張してから後続演算を行います。加算の1には`2'sb01`を使い、 符号付きキャストの符号属性を保持します。bit型キャストが演算前にX/Zを0にする場合と、 logic型キャストがX/Zを残して加算結果をXにする場合を区別します。 元の値・キャスト直後・最終結果を別々に表示します。129ビットのbit型への変換と加算、 65ビットのZの符号拡張、33ビットからの切り捨てと加算を必須ケースにします。 型キャストの型はunsignedのパック型に限定し、実数・列挙型・ビットストリームキャストは対象外です。

<a id="task-arguments-passed-by-copy-and-by-reference"></a>

### タスク引数のコピー渡しと参照渡し

`task_argument_visibility`は、幅（1・32・33・64・65・129）、bit/logic、既知値/X/Z、 引数方向（input・output・inout・ref）、実引数（スカラ・固定長配列の要素）、 復帰タイミング（遅延なし・`#1`後）をクロスします。576通りから36件を選びます。 全因子対144組と、「幅×状態×入力値」の36組、 「引数方向×実引数の格納先×復帰タイミング」の16組を網羅します。

13.5・13.5.1・13.5.2に基づき、タスク内部・復帰直前・復帰後から実引数を観測します。 inputへの書き込みは実引数に戻らず、output/inoutは復帰時にコピーし、refは直ちに 実引数を書き換えることを期待値で確認します。outputの未初期化値には依存しません。 配列は`[2:3]`とし、隣接要素が変わらないことも確認します。 129ビットの配列要素のrefとZ、65ビットのinoutとX、33ビットのoutputからbitへの変換を 必須ケースにします。全ケースでautomaticタスクを使い、refの型は同じtypedefで一致させます。 呼出し中の実引数の添字変更、NBA、並行する別の書き込みは対象外です。

<a id="packed-structure-layout-member-updates-and-sign-extension"></a>

### パック構造体の配置・メンバ更新・符号拡張

`packed_structure`は、payload幅（1・32・33・64・65・129）、メンバ順序、構造体全体と payloadそれぞれの符号属性、bit/logic、既知値/X/Z、メンバへの書き込み・全体への書き込み、 ブロッキング代入・NBAをクロスします。1,152通りから36件を選びます。 全因子対186組と、「幅×状態×入力値」の36組、「順序×アクセス×更新方法」の8組、 「全体の符号×メンバの符号×順序」の8組を網羅します。

7.2.1・10.4.1・10.4.2・11.8.1・11.8.2・6.11.2に基づき、先頭のメンバを上位側に配置し、 payloadと固定タグ`101`の全ビットを期待値で確認します。書き込み直後に元の値を変えてから `#1`で観測し、NBAが値を確定していることも確認します。payloadのメンバ式と構造体全体を 別々の広い変数へ代入し、それぞれの符号属性に従って拡張されることを確認します。 129ビットのZと全体NBA、65ビットのXとメンバNBA、33ビットのbitメンバ更新を必須ケースにします。 全メンバを2値型または4値型のいずれかに統一し、2値型と4値型の混在やアンパック構造体は対象外です。

<a id="case-widths-signedness-wildcards-and-priority"></a>

### caseの幅・符号・ワイルドカード・優先順位

`case_matching`は、セレクタ幅（1・32・33・64・65・129）、セレクタと項目それぞれの符号、 項目幅（1ビット狭い・同じ・1ビット広い）、case/casez/casex、既知値/X/Z、 項目パターン（同値・下位ビット反転・上位Z・下位X）をクロスします。 幅0を除いた2,448通りから36件を選びます。全因子対220組に加え、 「種類×入力値×項目パターン」の36組、「幅×項目幅×セレクタの符号」の34組、 「セレクタの符号×項目の符号×種類」の12組を網羅します。

12.5・12.5.1に基づき、最長の式に幅を合わせ、全式がsignedの場合だけ符号拡張します。 caseはX/Zを含めた完全一致、casezは両辺のZ、casexは両辺のX/Zをマスクします。 1件につき、同じ値の項目を2つ置く場合と、2項目目を基準値に戻す場合の2回を判定し、 最初に一致した項目が選ばれることと、フォールバック・defaultへの分岐を確認します。 129ビットのcasez、65ビットの混合符号、33ビットのcasexを必須ケースにします。 両項目は同じ型・幅とし、unique/priority修飾、inside、matches、式の副作用は対象外です。

<a id="module-port-connections-and-width-conversion"></a>

### モジュールのポート接続と幅変換

`port_connection`は、元の幅（1・32・33・64・65・129）、input/output、駆動元の符号、 接続先幅（1ビット狭い・同じ・1ビット広い）、既知値/X/Z、サンプル変数のbit/logic、 名前指定・位置指定接続、ANSI・非ANSI宣言をクロスします。幅0を除いた1,632通りから 36件を選びます。全因子対204組と、「幅×入力値×サンプル型」の36組、 「接続方向×符号×接続先幅」の12組、「接続方向×接続形式×宣言形式」の8組を網羅します。

23.3.3・23.3.3.3・23.3.3.8・10.7に基づき、inputでは親の変数から子のポートへ、 outputでは子の出力ポートから親の接続線へ、代入と同じ規則で値を渡します。 `#1`後に元の値・接続線・サンプルを表示し、最後に行う2値変換を区別します。 ポートと接続線自体は明示的な4値wireです。bit/logic因子はサンプル変数の型を表し、 2値ポートを検証したという意味ではありません。inout、ref、複数ドライバは対象外です。

129ビットの符号付きoutput、65ビットのinput切り捨て、33ビットのunsigned出力に加え、 Icarusで差が出た33ビットのX入力と、同じ拡張を既知値で確認する32ビットの入力を必須ケースにします。

<a id="unpacked-array-copies-index-direction-and-element-types"></a>

### アンパック配列のコピーと添字方向・要素型

`unpacked_array_copy`は、要素幅（1・32・33・64・65・129）、signed/unsigned、 bit/logic、コピー元とコピー先それぞれの添字方向、既知値/X/Z、全体・スライス代入を クロスします。576通りから36件を選びます。全因子対148組と、 「幅×状態型×入力値」の36組、「コピー元方向×コピー先方向×代入範囲」の8組、 「符号×代入範囲×コピー元方向」の8組を網羅します。

7.6・7.4.6に従い、両配列は同じtypedefの要素型とし、非ゼロ添字の固定長3要素を 宣言順に対応付けます。全体代入は3要素、スライス代入は先頭2要素をコピーし、 後者では残る1要素の保持も確認します。入力を巡回させた2パターンで、1ビット幅でも 要素の取り違えを識別します。代入後にコピー元を変更してコピー先との独立性を確認し、 読み出した各要素を1ビット広げて符号拡張も確認します。 129ビットのZを含む逆方向スライス、65ビットのbit型へのX格納、33ビットsignedを 必須ケースにします。要素型が異なる配列間の変換、動的配列、キューは対象外です。

<a id="bit-vector-countingtest-functions-and-expression-forms"></a>

### ビットベクタの集計・判定関数と式の形

`bit_vector_queries`は、幅（1・32・33・64・65・129）、bit/logic、式の形 （変数・下位半分・先頭1の連結・2回の複製）、値のパターン（0・単一の1・複数の1・ X・Z・X/Z/1混在）、注目ビットの位置、`$countbits`の制御ビット集合をクロスします。 幅1では成立しない下位半分・複数ビットのパターンなどを除いた3,320通りから60件を選びます。 全因子対285組と、「値のパターン×状態型×制御集合」の60組、 「式の形×値のパターン×状態型」の48組を網羅します。

20.9に従い、状態型の変換と式の構成を済ませたビット列から、`$countbits`、 `$countones`、`$onehot`、`$onehot0`、`$isunknown`の期待値を計算します。 `$countbits`の同じ制御ビットは1回だけ数え、one-hot判定はX/Zを含む場合も 既知の1の数で決めます。元の変数、関数の実引数、`$bits`の結果も観測します。 129ビットの混在値の複製と制御ビット重複、65ビット目のX、下位半分から落ちる 33ビット目の1、連結を伴う32ビットのZを必須ケースにします。

<a id="streaming-operations-partial-blocks-and-inverse-conversion"></a>

### ストリーミング演算と端数ブロック・逆変換

`streaming_permutation`は、幅（1・32・33・64・65・129）、左右方向、 スライス幅（1・4・8・16）、単一ベクタ・3ビットタグ付き、pack/unpack、 格納先のbit/logic、既知値/X/Zをクロスします。1,152通りから36件を選びます。 全因子対182組と、「幅×状態型×入力値」の36組、「方向×スライス幅×pack/unpack」の16組、 「タグ有無×スライス幅×pack/unpack」の16組を網羅します。

11.4.14.1〜11.4.14.3に基づき、右方向は順序を保持し、左方向は右端から切り出した ブロックの順序を反転します。ブロック内の順序と端数ブロックを保持し、unpackには packの逆の添字置換を適用します。端数があると同じ置換を2回適用しても元に戻りません。 例えば6ビットを文字で`abcdef`、スライス幅を4と表すと、packは`cdefab`、 同じ入力のunpackは`efabcd`になります。単体テストでも逆変換の往復を確認します。

129ビット＋タグのZを含むunpack、65ビットのXを含むpack、33ビット・幅4の 端数unpack、32ビット＋タグの右方向を必須ケースにします。入出力のビット数は等しくし、 幅不一致のパディング、動的配列、`with`範囲指定は対象外です。

<a id="comparison-width-signedness-unknowns-and-result-storage"></a>

### 比較演算の幅・符号・未知値と結果の格納

`comparison_context`は、左辺幅（1・32・33・64・65・129）、右辺幅（1ビット狭い・ 同じ・1ビット広い）、両辺それぞれの符号、10種の比較演算子、5種の値のパターンを クロスします。幅0を除いた3,400通りから100件を選びます。全因子対302組と、 「演算子×値のパターン×右辺の符号」の100組、「幅×右辺幅×左辺の符号」の34組、 「左辺の符号×右辺の符号×演算子」の40組を網羅します。

11.4.4〜11.4.6に基づき、`< <= > >= == != === !== ==? !=?`を扱います。 両辺がsignedの場合だけ符号拡張し、関係演算はX/Zが1ビットでもあればX、 論理等価`==`は既知の不一致があれば0、論理不等価`!=`は1とします。case等価演算は4値を完全に比較し、 ワイルドカード等価演算では右辺のX/Zだけをマスクします。

各テストで4組の入力を使い、負数・上位ビット・既知の不一致・未知値の一致を確認します。 `both_unknown`は上位ビットにX/X・Z/Z・X/Z・Z/Xを順に置きます。 比較結果を1ビットで観測するとともに、7ビットのlogic/bitへ同じ式を直接代入し、 unsignedの1ビット結果を0で拡張した後に2値へ変換することと、`$bits`が1であることを確認します。 129ビットの混合符号ワイルドカード、65ビットの両signedと未知値、 33ビットの既知値の関係演算、1ビットの未知値を含むcase等価演算を必須ケースにします。 実数、ハンドル、文字列の比較は対象外です。

<a id="array-reduction-element-types-with-expressions-and-containers"></a>

### 配列リダクションの要素型・with式・コンテナ

`array_reduction_pipeline`は、要素幅（1・32・33・64・65・129）、bit/logic、 signed/unsigned、固定長配列・動的配列・キュー、`sum/product/and/or/xor`、 変換（withなし・幅+1のサイズキャスト・intキャスト・integerキャスト）、 既知値・最上位X・最上位Zをクロスします。4,320通りから72件を選びます。 全因子対261組と、「幅×変換×入力値」の72組、「メソッド×コンテナ×変換」の60組、 「メソッド×状態型×入力値」の30組を網羅します。

7.12.3・6.24.1・6.11.2に基づき、要素をwith式の型へ変換してから、その型の幅で リダクションを行います。`int`は32ビットsignedの2値型、`integer`は同じ幅・符号の 4値型として区別します。固定長配列は`[3:1]`、他のコンテナも3要素です。 一つの注目値と、すべて1・すべて0の背景値を2回に分けて使い、算術の桁あふれ、 ビット単位演算の支配値、X/Zの伝播、32ビット化による上位ビットの切り捨てを確認します。

結果を所定の型へ格納した値、メソッド呼出しから1ビット広い変数へ直接代入した値、 格納済みの結果を広げた値、メソッド式の`$bits`を観測します。例えばunsignedの 1ビット要素3個がすべて1なら、通常のsumは1ビットで桁あふれして1、2ビットの with式で集計すると3です。広い代入先を用意するだけでは集計時の桁あふれは防げません。

129ビットのキューと型キャスト、65ビットの動的配列と幅拡張、33ビットの固定長配列、 1ビットの集計、Xをint/integerへ変換する対、32ビットproductの拡張、 129ビットの動的配列andを必須ケースにします。空配列、連想配列、with式の副作用は対象外です。

<a id="variable-bit-selects-index-ranges-and-invalid-accesses"></a>

### 可変ビット選択と添字範囲・無効アクセス

`variable_bit_index`は、幅（1・32・33・64・65・129）、添字範囲の始点 （0・5・全添字が負）、昇順/降順、bit/logic、16ビットのインデックスの符号、 インデックス値（最小・最大・中央・範囲の直前・直後・X・Z）、書き込み値をクロスします。 幅1の最大・中央は最小と同じなので除き、2,880通りから44件を選びます。 全因子対253組と、「幅×状態型×書き込み値」の36組、 「範囲始点×インデックスの符号×インデックス値」の42組、 「範囲方向×インデックス値×状態型」の28組を網羅します。

11.5.1・7.4.5に基づき、読み取り・書き込み・再読み取りを全ケースで確認します。 インデックスは実行時の4値変数で、ベクタの幅に依存せず、自身の型とビット幅で評価します。 同じ負数の16ビット表現でも、signedなら負数、unsignedなら大きな正数です。 無効なインデックスの読み取りはlogicでX、bitで0、書き込みは全ビットを保持することを確認します。 有効な既知値の書き込みは必ず対象ビットを反転し、X/Zの書き込みは格納先の型に従います。 書き込み前後の全ビットと読み取り値、bit型へのサンプル値を観測します。

129ビットの負の範囲とunsignedインデックス、65ビットの非ゼロ始点・中央のX書き込み、 33ビットの負のsignedインデックス、1ビットのbit型とZインデックスを必須ケースにします。 部分選択、多次元配列、複合代入はこのモデルの対象外です。

<a id="queue-operations-capacity-initial-size-and-element-types"></a>

### キュー操作と容量・初期サイズ・要素型

`queue_update_capacity`は、要素幅（1・32・33・64・65・129）、bit/logic、 signed/unsigned、容量（無制限・2要素・3要素）、初期サイズ（0・2・3）、 push_front/push_back/insert/size()位置への書き込み/pop_front/pop_back、既知値/X/Zを クロスします。容量2に対する初期サイズ3を除いた3,456通りから48件を選びます。 全因子対258組と、「幅×状態型×入力値」の36組、 「容量×初期サイズ×操作」の48組、「操作×符号×入力値」の36組を網羅します。

7.10.1・7.10.2・7.10.5に基づき、操作後の容量超過分を末尾から破棄します。 容量2・3はそれぞれ`[$:1]`・`[$:2]`です。満杯のキューへの追加では必須の警告も検査します。 insertは中央、要素への書き込みは`q[q.size()]`を使います。 空キューからの取り出しは、bit要素なら0、logic要素ならXという既定値を確認し、 取り出した値を1ビット広げて、要素型の符号に従う拡張も観測します。

追加する引数は要素より1ビット広くし、切り捨てと2値変換を確認します。 2組の入力を巡回させ、1ビット要素でも要素順を識別します。操作前に取ったキューのコピー、 操作後の全要素とサイズ、取り出した値、操作後に変更した元の引数を観測し、 値コピーの独立性を確認します。各ケースの条項は、実際に使う操作と容量に合わせて付けます。

129ビットの満杯キューへのpush_front、65ビットの満杯キューへのinsert、 符号付きlogic型要素とbit型要素の空キューからの取り出し、1ビットの満杯キューへの末尾書き込みを 必須ケースにします。要素参照の有効期間、キュースライス、無効なinsert位置は対象外です。

<a id="divisionremainder-and-widthsign-alignment-before-operation"></a>

### 除算・剰余と演算前の幅・符号の統一

`division_context`は、左幅（1・32・33・64・65・129）、右幅と代入先幅 （左より1ビット狭い・同じ・1ビット広い）、両入力の符号、除算/剰余、 既知値・ゼロ除算・左右それぞれのX/Z、代入先のbit/logicをクロスします。 幅0を除いた4,704通りから72件を選びます。全因子対283組と、 「幅×入力値×状態型」の72組、「両入力の符号×演算」の8組、 「右幅×代入先幅×演算」の18組を網羅します。

11.4.3・11.6.1・11.8.1・11.8.2に基づき、演算前に代入先も含めた幅へ拡張し、 両入力がsignedの場合だけ符号付きとして計算します。商は0方向に丸め、 剰余は左入力と同じ符号にします。Pythonの負数の`//`や`%`をそのまま使わず、 整数の絶対値から商を求め、剰余を「左入力−商×右入力」で計算します。 ゼロ除算やX/Z入力は結果全体をXにし、bitへの変換は演算後に適用します。

全ケースに4組の既知入力を与え、ゼロ/X/Zのケースでは追加4組も観測します。 未知値で結果がすべてXになるケースでも、符号やコンテキストの影響を既知入力で確認します。 自然幅で格納した結果と広い・狭い代入先へ直接代入した結果、入力、式の`$bits`を表示します。 129ビットの最小負値/−1、65ビットの混合符号の剰余、33ビットの切り捨て、 ゼロ除算後のbit変換、1ビットsigned同士の除算から2ビットへの拡張を必須ケースにします。 実数と副作用のある入力式は対象外です。

<a id="dynamic-array-resizing-initialization-and-copy-independence"></a>

### 動的配列のサイズ変更・初期化・コピーの独立性

`dynamic_array_resize`は、要素幅（1・32・33・64・65・129）、bit/logic、 signed/unsigned、既知値/X/Z、元のサイズ（0・2・3）、新サイズ（0・1・2・4）、 別配列からのコピー・自己リサイズ・初期化式なしの再生成をクロスします。 元のサイズ0では値をknownに固定し、重複を除いた2,016通りから38件を選びます。 全因子対219組と、「幅×状態型×値」の36組、「元サイズ×新サイズ×操作」の36組、 「状態型×新サイズ×操作」の24組を網羅します。

7.5.1・6.8に従い、`new[n](source)`は先頭からコピーし、短縮時は末尾を切り詰め、 拡張時は要素型の既定値（bitは0、logicはX）で補います。自己リサイズでは変更前の値を使い、 `new[n]`では元の値を残しません。サイズには実行時変数を使い、要素型は同じtypedefです。 2組の入力を巡回させ、1ビット要素でも位置を識別します。再確保前後のサイズと全要素、 コピー元と結果を順に変更した後の両配列、要素を1ビット広げた値を観測します。 入力が既知値でも、logicの新規領域のXを観測するケースは4値テストです。

129ビットlogicのZを保持する自己拡張、65ビットbitのX入力と短縮コピー、 33ビットlogicの同サイズ再生成、空の1ビットbit配列の自己拡張、 65ビットlogicの空配列への変更を必須ケースにします。 要素参照の有効期間と多次元配列は対象外です。

<a id="assignments-to-concatenated-left-hand-sides-type-conversion-and-nba"></a>

### 連結した左辺への代入・型変換・NBA

`concatenated_assignment`は、連結全体の幅（2・32・33・64・65・129）、 分割（左が1ビット・左右半分・右が1ビット）、右辺の幅（全体より1ビット狭い・同じ・広い）、 右辺の符号、左右のbit/logicの4組、両項共通の符号、ブロッキング/NBA、既知値/X/Zを クロスします。2項とも正幅とし、幅2の分割重複を除いた4,608通りから72件を選びます。 全因子対265組と、「幅×左右の状態型×値」の72組、「分割×右辺幅×右辺の符号」の18組、 「左右の状態型×更新方法×値」の24組、「右辺の符号×項の符号×右辺幅」の12組を網羅します。

11.4.12・10.7・6.11.2に基づき、右辺を連結全体の幅へ変換してから分割し、 各項のbit/logicに従って格納します。左辺の連結がunsignedでも、単独の右辺変数の signed/unsignedは変わらず、狭い右辺はその符号に従って拡張します。 読み出すときは各項の符号に従って拡張しますが、連結式全体はunsignedなので0拡張します。

全ケースに2組の既知入力を与え、X/Zのケースには追加2組も与えます。更新直後、右辺を変更した後、 次時刻の両項と拡張した値を観測し、NBAは変更前の右辺を確定していることを確認します。 代入先は別々のstatic変数です。129ビットの混在型とZを使うNBA、65ビットの切り捨てと 2値変換、33ビットのNBA、32ビットの逆向き混在型、1ビット右辺の符号拡張を必須にします。 代入先の重複、部分選択、多次元配列は対象外です。

<a id="packed-vector-logicalreduction-operations-and-state-conversion-order"></a>

### パックベクタの論理・リダクションと状態変換の順序

`packed_logical_reduction`は、幅（1・32・33・64・65・129）、入力のbit/logic、 式の形（そのまま・下位半分・先頭0連結・先頭1連結）、値（全0・全1・単一1・X・Z・X/Z/1混在）、 注目ビットの位置、結果のbit/logicをクロスします。全0・全1の位置は非該当とし、 幅1の位置重複・混在値・幅0の部分選択を除いた1,180通りから70件を選びます。 全因子対218組と、「幅×入力の状態型×値」の70組、「式×入力の状態型×値」の48組、 「入力の状態型×結果の状態型×値」の24組を網羅します。

各行で`&/~&/|/~|/^/~^`と論理否定`!`をすべて実行します。演算子ごとにケースを増やす 代わりに、同じ刺激で7演算の期待値を個別に判定します。既存の単体演算テストに加え、 入力の状態変換、式の形、幅境界、結果の拡張を一連の処理として確認するモデルです。

11.4.9・11.4.7に従い、0はANDの支配値、1はORの支配値です。既知の1があれば、 他の位置にX/Zがあっても論理否定は0になります。XORは未知値を伝播し、入力が既知なら 1の個数の偶奇を確認します。入力型のbit変換は演算前、結果型のbit変換は演算後です。 同じX入力でも、前者では既知の0/1になり、後者ではXの演算結果を0へ変換する違いを観測します。

元の4値入力、型変換後の入力、実際の式、1ビット結果、7ビットへの直接代入、式の`$bits`を 観測します。入力の符号はsignedに固定し、演算結果はunsignedの1ビットで0拡張することを 確認します。全ケースで既知の全1入力も使い、X/Zの行でも幅と支配値の効果を識別します。 129ビット上位の混在値、65ビットの先頭1とZ、33ビットの部分選択と入力bit変換、 1ビットZ、先頭0のAND支配値、65ビット全1のパリティを必須ケースにします。 二項論理演算と副作用のある式は対象外です。

<a id="short-circuit-evaluation-side-effects-and-type-conversion-in-binary-logical-operations"></a>

### 二項論理演算の短絡評価・副作用・型変換

`logical_short_circuit`は、左幅（1・32・33・64・65・129）、右幅（左より1ビット狭い・同じ・広い）、 左右のbit/logicの4組、左右それぞれの値の分類（全0・最上位の単一1・未知値・未知値と既知1の混在）、 結果のbit/logicをクロスします。幅0と幅1で成立しない混在値を除いた2,088通りから92件を選びます。 全因子対214組と、「幅×左右の状態型×左の値」の92組、「左右の値×状態型」の64組、 「左右の値×結果の状態型」の32組、「右幅×状態型×右の値」の48組を網羅します。

各行で`&&/||/->/<->`をすべて実行します。11.4.7に従い、左が偽なら`&&`と論理含意`->`は 右を評価せず、左が真なら`||`は右を評価しません。左が不明なら右を評価します。 論理等価`<->`は左右を各1回だけ評価します。左右の関数には独立した呼出しカウンタ、 読み出した値の記録、マーカーを持たせ、右を呼び出さなかった場合の保持も判定します。 一方の関数が他方の値や副作用を書き換えることはなく、規格が定めない評価順序には依存しません。

入力型への2値変換は真偽判定より前、結果型への変換は演算より後です。 単一1と未知値は最上位に置き、混在値では最下位にも1を置きます。 64ビットを超える位置も真偽判定へ寄与することを確認します。 入力はsignedに固定し、unsignedの1ビット結果を7ビットへ0拡張することも確認します。 1ビット結果と7ビットへの直接代入は別々に実行し、その都度、副作用の記録をリセットします。 `$bits`には関数呼出しではなく変数式を渡し、余計な副作用を生じさせません。

未知値を含む行では、既知の0/1で短絡する対と、X/Zの異なる入力対を同じケースで観測します。 両辺に未知値がある場合はX/X・X/Z・Z/X・Z/Zを使います。129ビットの上位未知値、65ビットの入力bit変換、 33ビットの混在真偽値、1ビットと2ビットの左右、ゼロ左辺からの論理含意を必須ケースにします。 実数、二つの関数で共有する副作用、待ち時間を伴う関数は対象外です。

<a id="event-expression-edge-classification-xz-transitions-and-update-timing"></a>

### イベント式のエッジ判定・X/Z遷移・更新時点

`edge_event_expression`は、幅（1・32・33・64・65・129）、bit/logic、イベント式 （ベクタ全体・LSB・MSB・ORリダクション）、変更位置（下位・中央・上位）、 変更前後それぞれの0/1/X/Z、ブロッキング/NBAをクロスします。合法な4,032通りから64件を選びます。幅1では変更位置を下位だけにします。model version 2（2026-11-12）からは、幅1のビット選択式もLSBだけにします。幅1ではLSBとMSBが同じビット`source[0]`だからです。全因子対259組と、「式×変更前×変更後」の64組、 「状態型×変更前×変更後」の32組、「幅×位置×状態型」の32組、 「式×位置×更新方法」の24組を網羅します。

各行で背景0/1の両方を使い、`posedge`、`negedge`、エッジ指定のない値変化イベントを別カウンタで観測します。 9.4.2に従い、posedgeは0→1/X/ZとX/Z→1、negedgeは1→0/X/ZとX/Z→0です。 X↔Zでは`posedge`も`negedge`も発生せず、エッジ指定のないイベント制御だけが起動します。 ベクタ式のエッジ判定はLSBだけを見ますが、エッジ指定のないイベント制御は全ビットの変化を見ます。ORリダクションでは、背景の1があれば 注目ビットが変わっても式の結果が変わらず、イベントが起きないことを確認します。 入力がbitならX/Zを0へ変換した後の値で判定します。

初期設定から`#1`待ってカウンタをクリアし、さらに`#1`待って対象の更新を行い、 その`#1`後に値と3カウンタを観測します。更新直後には元の信号値だけを観測し、 ブロッキングとNBAの違いを確認します。イベント処理と競合する直後のカウンタは読みません。 各行で既知0→1も観測し、bit変換で指定遷移が無変化になる場合も識別に使います。

129ビット上位のX→Z、65ビットMSBのX→1、33ビットbit型のZ→1とNBA、 1ビットの0→Z、背景1によるOR式の変化抑制を必須ケースにします。 イベントOR、iff、同一時間ステップ内の複数更新、グリッチ、複数クロックは対象外です。

model version 1は合法4,096通りで、幅1で同じ内容のテストを5組選んでいました。version 2では、選択64件のうち17件が入れ替わりました。残った行の期待値は変えていません。
合法な4,032行すべてを、kirimasim `7de185f776a1`と固定Icarus Verilog 13.0で1回実行しました。どちらも全行が一致します（[記録](../coverage/interaction-qualification/edgedpiquery-all-rows.json)）。
選択64件は[kirimasim](../coverage/interaction-results/full-20261112-kirimasim-7de185f7-edgedpiquery.json)と[固定Icarus Verilog 13.0](../coverage/interaction-results/edgedpiquery-20261112-icarus13.json)で全件PASSです。固定Verilator 5.052は[seed 1](../coverage/interaction-results/edgedpiquery-20261112-verilator5052-seed1.json)と[seed 73](../coverage/interaction-results/edgedpiquery-20261112-verilator5052-seed73.json)のどちらも16 pass・48 knownです。

<a id="file-monitoring-of-queuesdynamic-arrays-and-placement-of-registration-code"></a>

### キュー・動的配列のファイル監視と登録元の記述位置

`heap_file_monitor_context@1`は、`$fmonitor`を登録する場所9種類 （initial・task・void function・fork・generate・interface・program・package・always）、 キュー/動的配列、MCD/FDをクロスします。合法な36通りから18件を選び、 全因子対40組を網羅します。program×動的配列×MCD、package×キュー×FD、 function×キュー×MCDの3件は必須ケースとして保持します。

監視対象のコンテナと選択添字は静的寿命の変数です。登録する場所と監視対象の寿命を 混同しないようにし、programには別の存続プロセスを置きます。 登録完了を待ってから値を変え、同一時刻内の複数更新、非選択要素だけの更新、 選択添字の変更、コンテナの置換、サイズ変更を順に与えます。 21.2.3・21.3.2・4.4.2.9に基づき、Postponed領域での最終値とサイズを、 SV内でファイルを読み戻して確認します。`$monitoroff`の後もファイル監視が続くことと、 21.3.1に従ってclose後は出力されないことも観測します。 close後に別ファイルを開いて内容を確認しますが、同じ番号の記述子が再利用されることは要求しません。

この選択は登録元9種類×コンテナ2種類×記述子2種類の有限モデルに対するものです。 全36個の3因子組合せ、任意の構文のネスト、自動変数のコンテナ、class内の登録は保証しません。 出力の停止だけで、内部GCルートの除去や実メモリの解放を確認したとは扱いません。 ネイティブcallback実行中の登録・再確保は別APIの試験範囲として未確認です。 Postponed領域の制約があるため、副作用付きSV関数をそのまま代用できるとは判断せず、 任意の入れ子登録を違法とも断定しません。

<a id="compound-shift-assignments-and-left-hand-side-selection"></a>

### 複合シフト代入と左辺の選択

`compound_shift_target@1`は、幅（1・32・33・64・65・129）、bit/logic、signed/unsigned、 左辺（スカラ・固定配列要素・packed部分選択）、`<<=`/`>>=`/`>>>=`、 シフト量（0・幅−1・幅・全1・X・Z）、シフト量の幅（8・65）、入力（既知値・X・Z）を クロスします。幅1で「幅−1」が0と重複する行だけを除き、7,560通りから40件を選びます。 全因子対308組に加え、「演算子×シフト量×符号」「幅×状態型×入力」 「符号×演算子×左辺」の計90組を網羅し、4件の境界ケースを必須とします。

11.4.1に従い、配列要素と部分選択の添字関数は1回だけ評価されます。 関数は次の戻り値を変更するため、2回評価すると呼出し回数や書込み先が変わります。 2組の背景値を使い、演算前の入力とシフト量、演算後のスカラ・配列全要素・親ベクタ、 1ビット拡張した読出し値、添字と呼出し回数を観測します。 結果だけでなく、非選択の要素とビットが保持されることも確認します。

11.8.1に従い、配列要素は要素型の符号を保ち、部分選択は親がsignedでもunsignedです。 11.4.10・11.6.1に従い、signedな8/65ビットのシフト量は自己決定のunsigned値として扱い、 データ幅や符号を変えません。全1は宣言上は−1でも、大きな正のシフト量です。 X/Zのシフト量による不明値と、6.11.2のbit格納時の変換も区別します。 期待値はビット位置の対応で作り、既知値の全候補を別の整数・2の補数計算でも照合します。

65ビットsigned要素のZ符号の複製、33ビットsigned親のunsigned部分選択、 129ビットbit要素とXシフト量、1ビット部分選択と全1シフト量を必須ケースにします。 左辺と右辺が共有する副作用、無効な添字、NBA、重複する左辺、`<<<=`は対象外です。 計画上の網羅率はこの有限モデルだけを対象とし、任意の式や高次の組合せを保証しません。

<a id="set-membership-and-set-storage-forms"></a>

### 集合所属判定と集合の格納形式

`membership_container@1`は、集合要素の幅（1・32・33・64・65・129）、左辺の幅 （1ビット狭い・同じ・1ビット広い）、双方のsigned/unsigned、集合要素のbit/logic、 格納形式（個別列挙・固定配列・動的配列・キュー）、要素数（0・1・3）、 入力（既知値・左辺X・右辺X・右辺Z・両辺X/Z）をクロスします。 幅0になる行、空の個別列挙と固定配列、空集合の存在しないRHS値だけを除き、 5,984通りから46件を選びます。全因子対305組に加え、次の3因子群の174組を網羅します。

- 集合要素の幅×左辺の幅の関係×左辺の符号
- 集合要素の状態型×入力×格納形式
- 左辺の符号×集合要素の符号×入力
- 要素数×格納形式×入力
- 左辺の幅の関係×要素数×入力

11.4.13に従い、配列の集合要素を個別の値までたどり、整数要素を11.4.6の`==?`で 比較してから4状態のORを取ります。右辺のX/Zだけをワイルドカードとして扱います。 X/Zがbitへ格納されて先に0へ変換される場合と、logicのままワイルドカードになる場合を 区別します。全要素は同じ型・幅で、比較時の幅と符号は11.8.2に従います。

4組の入力で0・1・MSB・全1を使い、要素の順序も入れ替えます。 入力、供給した値と格納後の値、全要素、実際のサイズ、1ビットの判定結果、 広いlogic/bitへの直接代入結果と`$bits`を観測します。 空でない集合は同じ値を逆順に個別列挙した結果とも比較します。 走査順や式の評価回数は規定されないため、関数の副作用や評価順には依存しません。

129ビット動的配列と両辺X/Z、65ビットbitキューと幅・符号の相違、 33ビットsigned固定配列と広いunsigned左辺、1ビットの空キューと左辺X、 同幅の33ビット個別列挙でXの比較と一致が混在するケースを、5件の必須条件として保持します。 最後の条件では、一部の比較がXでも別の比較が1なら結果を1にすることを検査します。 一方、`1'bx inside {1'b0, 1'b1}`はXです。左辺の全2値具体化がいずれかの要素に一致する ことを理由に1へ変えてはいけません。独立検算も、比較ごとに具体化を列挙してからORを取ります。

範囲、非整数、異なる型の集合要素、入れ子配列、副作用付き式は対象外です。 範囲は次の`membership_range@1`で扱います。 シミュレータの未対応や不一致を理由に、合法な対象をモデルから除外しません。

<a id="set-membership-ranges-and-endpoint-types"></a>

### 集合所属判定の範囲指定と端点の型

`membership_range@1`は、端点と集合要素の幅（1・32・33・64・65・129）、左辺の幅 （1ビット狭い・同じ・1ビット広い）、左辺と端点のsigned/unsigned、端点のbit/logic、 範囲の形（閉区間`[lo:hi]`・逆順・`[$:hi]`・`[lo:$]`・絶対許容差`[a +/- b]`・ 相対許容差`[a +%- b]`）、入力（既知値・左辺X・端点X・端点Z）、 集合の構成（範囲だけ・範囲と値の混在）をクロスします。 5,680通りから46件を選び、全因子対303組に加え、次の3因子群の178組を網羅します。

- 端点の幅×左辺の幅の関係×左辺の符号
- 左辺の符号×端点の符号×範囲の形
- 端点の状態型×入力×範囲の形
- 範囲の形×入力×集合の構成
- 左辺の幅の関係×端点の符号×範囲の形

11.4.13に従い、範囲は左辺が両端点の間（端点を含む）にあるときに一致し、 端点との比較には関係演算子（11.4.4）を使います。集合の値は`==?`（11.4.6）で比較し、 右辺のX/Zだけをワイルドカードとして扱います。全端点と集合要素は同じ型・幅にし、 比較時の幅と符号は11.8.1・11.8.2に従います。符号なしの側があれば、符号付きの端点も 0拡張します。`$`は左辺の型の最小値・最大値を表すので、その側は左辺が既知なら常に成立します。 許容差の範囲は`a`の型を持ち、絶対許容差は`a`から`b`を引いた値と足した値、 相対許容差は`a`の`b`パーセントを0方向へ切り捨てた値で両端を作り、必要なら両端を入れ替えます。 符号付きの負の`b`や負の`a`で入れ替えが起き、相対許容差では切り捨てが結果に効く値を選んでいます。

各行は4組の入力を使います。比較時の型で拡張した端点（一致すべき値）、端点自身の符号で 拡張した端点（誤って符号拡張する実装だけが一致する値）、端点の1つ下、全1などを、 左辺の幅で与えます。入力、与えた端点と格納後の端点、1ビットの判定結果、 広いlogic/bitへの直接代入結果と`$bits`を観測します。コロンで書く範囲では、 同じ端点を関係演算子で書いた判定も並べて出力します。混在する集合では、 X/Zを持つ端点と同じ変数を値としても並べ、全1の値を加えます。範囲ではX/Zが比較をXにし、 値ではワイルドカードになる違いと、一致がXに優先するORを確認します。

規格本文が一つの結果を定めない組合せは、制約と入力の選び方で避けています。

- 逆順の範囲は、符号の解釈によらず左端が大きい正の値（3と1）で作ります。 幅1では作れないため除き、X/Zを含む空の範囲の扱いは本文が定めないので既知値だけにします。
- 閉区間の端点にX/Zがある場合は、もう一方の端点を満たす入力だけを使います。 二つの関係を`&&`で結ぶ読み方でも、一方の比較がXなら範囲をXとする読み方でも、結果はXになります。
- 許容差は`a`の型の範囲を超えない値に限ります。端点の計算を広いコンテキストで行うか、 `a`の型で行うかによって結果が変わらないようにするためです。

33ビットsigned閉区間と広いunsigned左辺、129ビットbitの絶対許容差と広いunsigned左辺、 65ビットsignedの相対許容差と狭い左辺、64ビットunsigned端点Xと値の混在、 32ビットの逆順の範囲と値の混在、1ビットsigned`[$:hi]`と左辺Xを、6件の必須条件として保持します。

独立検算は、ビット列ではなく整数の区間で各ケースを計算し直します。許容差は10進の厳密計算を 0方向へ切り捨てます。参照モデルへの故障注入では、端点を自身の符号で拡張する、端点のX/Zを 0と読む、許容差の両端を入れ替えない、相対許容差を四捨五入する、`$`を端点の型から取る、 逆順の範囲の両端を入れ替える、左辺のX/Zを0と読む、の7種類すべてを2件以上のケースで検出しました。

非整数、異なる型の集合要素、副作用付き式、評価順は対象外です。

<a id="case-inside-item-kinds-and-selection"></a>

### case insideの項目の種類と選択

`case_inside_selection@1`は、項目の幅（1・32・33・64・65・129）、ケース式の幅 （1ビット狭い・同じ・1ビット広い）、ケース式と項目のsigned/unsigned、項目のbit/logic、 先頭項目の種類（値・範囲`[lo:hi]`・2要素の固定配列・2つの値のリスト）、入力（既知値・ ケース式X・項目X・項目Z）、修飾子（なし・`unique0`）、3番目の項目（変数・評価回数を数える 関数呼び出し）をクロスします。8,704通りから34件を選び、全因子対315組に加え、 次の3因子群の154組を網羅します。

- 項目の幅×ケース式の幅の関係×ケース式の符号
- ケース式の符号×項目の符号×先頭項目の種類
- 項目の状態型×入力×先頭項目の種類
- 先頭項目の種類×入力×修飾子
- ケース式の幅の関係×項目の符号×先頭項目の種類
- 3番目の項目×修飾子×先頭項目の種類

12.5.4に従い、ケース式を左辺、各項目を右辺として`inside`で比較します。値の項目のX/Zは ワイルドカード、範囲の端点のX/Zは比較をXにし、ケース式のX/Zはワイルドカードになりません。 結果が1の項目だけが一致で、0とXはどちらも不一致として次の項目へ進み、どれも一致しなければ `default`を実行します。全項目は同じ型・幅にし、整数リテラルの項目は使いません。 このため、各比較の幅と符号は11.8.1・11.8.2のケース式と項目の型の組で決まり、 12.5の全項目をそろえる規則とも同じ結果になります。

各`case`は、先頭項目、値の`second`、変数または関数呼び出しの3番目、`default`の順です。 4組のケース式で先頭・2番目・3番目・`default`をそれぞれ狙い、狙いに届く値のうち、 手前の項目がXになる値を優先します。値の候補には、比較時の型で拡張した項目値と、 項目自身の符号で拡張した項目値（誤って符号拡張する実装だけが選ぶ値）を含めます。 ケース式は呼出し回数を数える関数で与え、毎回1回だけ評価されることを観測します。 修飾子なしでは、手前の項目が一致すると3番目の関数は呼ばれません。 `unique0`では一致した後も残りの項目を評価するので呼ばれたこと（12.5.3）を出力し、 一致する項目が2つ以上になる入力は使いません。格納前後の項目値も出力します。

priority・uniqueは、一致がないときの違反報告と`default`の関係を本文が明記しないため対象外です。 3番目の項目を変数と関数呼び出しの因子に分けたのは、副作用のある項目が未対応の実装でも、 幅・符号・X/Zと項目の種類の相互作用を確認できるようにするためです。

33ビットsigned固定配列と広いunsignedのケース式、65ビットsigned範囲と`unique0`・関数呼び出し、 129ビットの値の項目X、64ビットbitのリストの項目Zと`unique0`、32ビットのケース式Xと 関数呼び出し、1ビットsigned範囲の項目X、64ビットunsigned範囲の端点Xで先頭がXになり 2番目が選ばれるケースを、7件の必須条件として保持します。

独立検算は、整数の比較と線形探索で各ケースを計算し直します。参照モデルへの故障注入では、 Xの結果を一致とみなす、項目を自身の符号で拡張する、ワイルドカード比較の左右を入れ替える、 最後に一致した項目を選ぶ、項目のX/Zを0と読む、一致の後も3番目を呼ぶ、 比較ごとにケース式を評価し直す、の7種類すべてを検出しました。

項目内の複数の式の評価回数、副作用の順序、casez/casexとの組合せ、非整数の項目は対象外です。

<a id="short-runs-and-passfail-checks"></a>

## 短時間実行と合否の確認

113モデルを合わせた短時間実行の対象は4,509件です。 短絡評価とイベント制御の2モデルは、制約を満たす6,120通りから選んだ156件です。 次の例は選択したパスを引数として 既存ランナーへ渡します。シミュレータは事前に用意したものを指定してください。

```sh
python3 tools/interaction_coverage.py --list-tests
python3 tools/interaction_coverage.py --list-tests --model nba_capture
python3 tools/interaction_coverage.py --list-tests --model expression_context
python3 tools/interaction_coverage.py --list-tests --model task_argument_visibility
python3 tools/interaction_coverage.py --list-tests --model port_connection
python3 tools/interaction_coverage.py --list-tests --model unpacked_array_copy
python3 tools/interaction_coverage.py --list-tests --model bit_vector_queries
python3 tools/interaction_coverage.py --list-tests --model streaming_permutation
python3 tools/interaction_coverage.py --list-tests --model comparison_context
python3 tools/interaction_coverage.py --list-tests --model array_reduction_pipeline
python3 tools/interaction_coverage.py --list-tests --model variable_bit_index
python3 tools/interaction_coverage.py --list-tests --model queue_update_capacity
python3 tools/interaction_coverage.py --list-tests --model division_context
python3 tools/interaction_coverage.py --list-tests --model dynamic_array_resize
python3 tools/interaction_coverage.py --list-tests --model concatenated_assignment
python3 tools/interaction_coverage.py --list-tests --model packed_logical_reduction
python3 tools/interaction_coverage.py --list-tests --model logical_short_circuit
python3 tools/interaction_coverage.py --list-tests --model edge_event_expression
python3 tools/interaction_coverage.py --list-tests --model heap_file_monitor_context
python3 tools/interaction_coverage.py --list-tests --model compound_shift_target
python3 tools/interaction_coverage.py --list-tests --model membership_container
python3 tools/interaction_coverage.py --list-tests --model membership_range
python3 tools/interaction_coverage.py --list-tests --model case_inside_selection
```

```python
import subprocess
import sys

tests = subprocess.check_output(
    [sys.executable, "tools/interaction_coverage.py", "--list-tests"],
    text=True,
).splitlines()
subprocess.run(
    [sys.executable, "tools/run_icarus.py", "--iverilog-bin", "/path/to/icarus/bin",
     "-j", "8", "--json", "my-results/cross.json", *tests],
    check=True,
)
```

ランナーの終了コードに加え、次のコマンドでクロスの充足を確認します。 ランナーが既知の差異を許容して正常終了していても、クロスの合格証跡にはなりません。

```sh
python3 tools/interaction_coverage.py --results my-results/cross.json --require-pass
python3 tools/interaction_coverage.py --model nba_capture \
  --results my-results/cross.json --require-pass
```

`--require-pass`は指定した各実行について、選んだ全モデルの対象組合せと必須ケースの 合格を要求します。4値を実行できないシミュレータでは、X/Zケースを省略しても モデル全体の充足にはなりません。部分的な結果は同じコマンドから `--require-pass`を外して確認できます。

通常の全件実行は変更しません。全件の実行結果では、同じモデルに登録した利用可能な 全ケースの合格を利用できるため、選択した51件以外の既存スケジューリングテストも 証跡になります。短時間実行の選択数の減少を、実行時間の短縮率とはみなしません。

<a id="handling-plans-and-execution-evidence"></a>

## 計画と実行証跡の扱い

`generators/interaction_cover.py`は制約を満たす完全な組合せを列挙し、そこに含まれる因子対・因子群から分母を作ります。 部分的な割当てだけでは、他の制約と両立できるかを判定しません。 選択は決定的な貪欲選択と冗長ケースの除去によるもので、最小件数の一般的な保証はありません。 直積が10,000行を超えるモデルは拒否します。対象を意味ごとに分割してから登録します。

`tools/interaction_coverage.py`は、生成ファイルと期待値の一致を確認し、実行証跡の シミュレータ版、日時、ランナーのハッシュ、各テストの入力ハッシュを検査します。 実行中にランナーや入力が変わった結果も合格に含めません。

- `pass`：現行の入力・ランナーと一致した合格。合格確認済みの組合せに算入します。
- `fail`、`known`、`unsupported`：合格として利用しません。
- `stale`：入力ハッシュが異なるなど、現行の証跡として利用できない結果です。
- `not_run`：その実行に結果がありません。

版やseedが異なる実行の部分成功は合成しません。必須ケースはそのケース自体の合格が 必要です。失敗した実行でどの刺激に到達したかという、生の到達率は計測していません。 この集計の100%は登録モデルの対象組合せについての値であり、全言語の組合せ網羅や 不具合がないことを示す値ではありません。

<a id="ci-and-update-procedure"></a>

## CI・更新手順

Checkは生成結果、選択計画、保存済み実行証跡からの集計、単体テストを検査します。 固定リリースのIcarus Verilog 13.0、またはVerilator 5.052の両seedで期待値と一致したケースにoracleを登録しています。 2026-11-14から固定版を移すまでに追加したケースは、Verilator 5.052の代わりに5.054で確かめます（[暫定の固定版](simulator-differences.ja.md#verilator-5054-interim)）。 規格ベースの期待値と異なるケースは`spec`のまま保持し、実行確認済みとは数えません。 固定リリースによる確認と、開発版の最新コミットによるNightly測定を区別します。 Nightlyはその回のシミュレータ別JSONから`results`ブランチの `interaction-coverage.md`（英語版は`interaction-coverage.en.md`）と`interaction-coverage.json`を生成します。

<a id="regression-tests-for-the-boundary-conditions-of-issue-21"></a>

### Issue #21の境界条件の回帰テスト

Issue #21では、イベント9件、NBA16件、複合型18件、I/O13件、ファイル監視18件の 計74件を追加しました。このうち18件だけが`heap_file_monitor_context@1`の選択ケースです。 残る56件は機構の境界条件を確認する回帰テストであり、因子と全対象を定義した クロスモデルのt-way達成率には含めません。既存テストも再利用し、候補ごとの 主観測・対照・規格根拠・入力指紋を[照合台帳](../coverage/combination-gaps.json)で管理します。

[回帰取り込みレポート](p1-combination-regressions-20261030.md)に、保留した規格解釈、 別APIで確認する範囲、現在の入力に対応する実行結果を記載しています。 登録や規格確認の完了と、実装の合格は分けて確認してください。 次の一覧には、有限モデルの18件に加えて、他の新規テストと既存の再利用テストも含まれます。

```sh
python3 tools/combination_gaps.py --list-tests
python3 tools/combination_gaps.py --check
```

`--check`は台帳、テストの指紋、保存済み結果から作るレポートの整合性を検査します。 シミュレータの全件合格を要求するコマンドではありません。 一覧のパスを既存ランナーへ渡し、新しい結果JSONを`coverage/combination-results/`へ保存した後に `python3 tools/combination_gaps.py --update`でレポートを更新します。 kirimasimは実行直前に上流の最新コミットを確認し、そのコミットからビルドします。 未対応や不一致は期待値を変えずに記録します。

<a id="historical-introduction-checks"></a>

### 過去の導入確認

`main`に保存する実行証跡は`coverage/interaction-results/`です。 2026-10-29の導入確認では、Icarus Verilog 13.0と、実行直前に上流mainとの一致を 確認したkirimasim `dd2c01887e0a`で87件すべてが一致しました。 Verilator 5.052はseed 1・73で各63件を実行し、新規の既知値12件は両方で一致しました。 既存スケジューリングの既知の差異8件と、未実行のX/Zケース24件は未達として報告します。

同日の3モデル拡張後は、上流mainとの一致を実行直前に確認して再ビルドした kirimasim `f8408ea37ac1`で206件すべてが一致しました。Icarus Verilog 13.0は 204件が一致し、次の条件演算2件はZを保持するため、規格の表11-20に基づく期待値と異なります。 分母や期待値を変えず、`known`として未達に残します。

Verilator 5.052はseed 1・73でそれぞれ134件を実行し、各126件が一致しました。 既存スケジューリングの既知の差異8件と、実行対象から外した4値72件は合格に含めません。

- `test_gen_cross_cond_w129_ss_x_same_xz_w_l`：129ビットの両signed分岐、条件X、拡張先logic。
- `test_gen_cross_cond_w65_uu_z_same_xz_n_l`：65ビットの両unsigned分岐、条件Z、切り捨て先logic。

初回と拡張後の実行結果は別ファイルに保存します。初回の87件の結果で、後から追加した モデルの実行済みを主張することはありません。

続くシフト・キャスト・タスクの拡張では、実行直前に上流mainとの一致を確認した kirimasim `b86ccb6eeee4`で330件すべてが一致しました。Icarus Verilog 13.0は 322件が一致し、以前の条件演算2件に加え、新しいref引数6件がコンパイル未対応です。 Verilator 5.052はseed 1・73で各181件を実行し、各172件が一致しました。 従来の差異8件と、配列要素のref呼出し1件が既知の差異です。4値149件は未実行です。

追加124件の確認元は、Icarus 13.0が118件、Icarusでは未対応でもVerilator 5.052の 両seedで一致したケースが1件、規格のみが5件です。Icarusのref未対応6件と、 Verilatorの`test_gen_cross_task_w33_b_k_ref_e_i`の`Error-IMPURE`による拒否は、 テストから除かずに記録します。後者は外部変数を読む非インライン化タスクへの 配列要素のref呼出しで発生しました。対応状況によって計画の分母を変えません。

構造体・case・ポートの拡張後は、上流mainとの一致を確認して再ビルドしたkirimasim `ee36c83de3c9`で438件すべてが一致しました。Icarus 13.0は428件が一致し、従来8件と 次のポート接続2件が既知の差異です。ランナーが使う`-ginterconnect`付きでは、 符号付きの親変数を広いinputへ接続すると0で拡張されます。同じケースはこのオプションなしでは 期待値と一致しました。期待値は23.3.3.8・10.7に従う符号拡張のまま保持します。

- `test_gen_cross_port_w32_i_s_w_k_l_n_a`：32ビットの既知値、名前指定、ANSI宣言。
- `test_gen_cross_port_w33_i_s_w_x_b_p_n`：33ビットのX、位置指定、非ANSI宣言。

Verilator 5.052はseed 1・73で各211件を実行し、各202件が一致しました。 既知の差異9件は従来どおりで、4値227件は未実行です。追加108件の確認元は、 Icarusが106件、Verilatorの両seedが1件、規格のみが1件です。既知値のポート接続は Verilatorでも確認し、Icarusとの設定依存の差を[差異一覧](simulator-differences.ja.md)に記録します。

配列コピー・ビット関数・ストリーミングの拡張後は、実行直前に上流mainとの一致を 確認して再ビルドしたkirimasim `5e8ab597520a`で570件を実行し、564件が一致しました。 配列スライス代入6件は`assignment of this unpacked array value (not implemented yet)`で 未対応です。比較不一致はありませんが、全件合格ではありません。 ビット関数とストリーミングは全件一致し、配列モデル全体の`--require-pass`は未達です。

追加132件の確認元はIcarus 13.0が39件、Verilatorの両seedが25件、規格のみが68件です。 Icarusでビット関数60件を同じ入力で計6回確認すると、一致数が54・52・55・56・53・54件と 変わり、全回一致は51件でした。連結・複製後の幅が64を超え、32の倍数でない9件で `$countones`の結果が変動しました。さらにCheckのUbuntu 24.04環境では、手元の全6回で 一致したうち12件にも差が出ました。引数幅は2・33・34ビットです。これらを合わせた 連結・複製後の幅が32の倍数でない21件には、Icarusのoracleを登録しません。 予備確認のJSONと選別基準は[確認元選別の記録](../coverage/interaction-qualification/README.md)に 保存し、元の入力ハッシュを保持します。現行の実行証跡とは分けて扱い、単体テストでも 結果が実行や環境で異なったケースへのIcarus oracle登録を禁止します。

Verilator 5.052はseed 1・73で各247件を実行し、各237件が一致しました。 既知の差異は従来9件と、`test_gen_cross_stream_w33_l_s4_p_unpack_b_k`の1件です。 この33ビット・幅4のunpackでは、実測結果がpackと同じ添字置換になりました。 期待値は11.4.14.3に従う逆変換のまま保持します。逆変換という読み方は、 条文の提案者による[Accelleraでの説明](https://www.accellera.org/images/eda/sv-ec/4737.html)とも 整合しますが、この過去の議論を現行規格の代わりにはしません。 4値の323件はVerilatorでは実行していません。

2026-10-30の比較演算・配列リダクション拡張では、実行直前に上流mainとの一致を確認した kirimasim `5e8ab597520a`で追加172件すべてが一致しました。全742件では736件が一致し、 前回からの配列スライス代入6件は未対応です。今回の2モデルの`--require-pass`は合格しますが、 全16モデルを指定すると、この6件を含む配列コピーモデルが未達となります。 追加分の確認元はIcarus 13.0が100件、Verilatorの両seedが13件、規格のみが59件です。 Icarusの比較演算100件は一致し、配列メソッド72件はコンパイル未対応です。

Verilator 5.052はseed 1・73で各291件を実行し、各266件が一致しました。 4値ケース451件は実行対象から外しています。既知の差異25件のうち、今回の追加分は 比較演算4件と配列メソッド11件です。比較演算4件は、既知値を格納した変数であっても 4値型の非定数をワイルドカード演算の右辺に置くと`UNSUPPORTED`で拒否されます。

配列メソッド11件のうち4件はC++ビルドで失敗し、7件は戻り値・拡張・幅の観測が 期待値と異なりました。例えば`test_gen_cross_method_w1_b_u_d_sum_plain_known`では、 1ビットunsignedの結果1を2ビットへ拡張した値が、期待値`01`に対し`11`になりました。 `test_gen_cross_method_w32_l_u_f_product_widen_known`では、with式で決まる戻り値を 広く代入すると期待値と異なるビットが生じます。どちらも規格に基づく期待値を保持します。 出力差のある7件は、次のとおりです。

- `test_gen_cross_method_w1_b_u_d_sum_plain_known`
- `test_gen_cross_method_w32_b_u_d_and_integer_known`
- `test_gen_cross_method_w32_l_u_f_product_widen_known`
- `test_gen_cross_method_w33_b_u_d_product_int_known`
- `test_gen_cross_method_w33_b_u_d_xor_integer_known`
- `test_gen_cross_method_w33_b_u_q_product_widen_known`
- `test_gen_cross_method_w64_l_u_d_or_int_known`

実行証跡の失敗診断に含まれる一時ビルドディレクトリ名だけを伏せ字にしています。 実行日時・版・判定・入力とランナーのハッシュは変更しません。

同日の可変ビット選択・キュー操作の拡張では、上流の更新を取り込み、独立した作業 ディレクトリでビルドしたkirimasim `b0fc996cc2c7`を使用しました。上流mainとの一致を 実行直前に確認しています。追加92件すべてが一致し、今回の2モデルの`--require-pass`は 合格します。全834件では828件が一致し、従来の配列スライス代入6件は未対応です。 追加分の確認元は、Icarus 13.0が64件、Verilatorの両seedが3件、規格のみが25件です。

Icarusは追加92件を同じ入力で2回実行し、どちらも64件が一致しました。 可変ビット選択の差異18件は、bit型の無効な読み取りが0ではなくXになるケースです。 キューでは、bit型の空キューからの取り出し3件がXを返し、幅の異なる引数を4値要素の キューへ追加する7件では実行時assertで停止しました。例えば `test_gen_cross_queue_w129_l_s_c2_n0_insert_known`は、コンパイルに成功した後、 `value.size() == wid`というassertで停止します。テストと期待値は保持します。

Verilator 5.052はseed 1・73で各324件を実行し、各292件が一致しました。 4値ケース510件は実行していません。既知の差異32件のうち、今回の追加分は7件です。 次の3件は無効なビット選択で、要求される読み取り値0・書き込み無効化と異なる結果でした。

- `test_gen_cross_index_w129_z_a_b_u_before_known`
- `test_gen_cross_index_w64_n_a_b_u_after_known`
- `test_gen_cross_index_w65_n_a_b_s_before_known`

キューの4件のうち、`test_gen_cross_queue_w1_b_u_c3_n3_insert_known`は満杯の容量3の キューがサイズ4になりました。次の3件は要素とサイズが一致しても、容量超過時に必須の 警告が確認できず、合格には含めません。

- `test_gen_cross_queue_w1_b_u_c2_n2_push_front_known`
- `test_gen_cross_queue_w1_b_u_c3_n3_write_end_known`
- `test_gen_cross_queue_w65_b_s_c2_n2_push_back_known`

同日の除算・剰余と動的配列の拡張では、実行直前に上流mainとの一致を確認した kirimasim `2020305e0ae2`を独立した作業ディレクトリでビルドして使用しました。 追加110件すべてが一致し、全944件では938件が一致しました。配列スライス代入6件は 引き続き未対応です。今回の2モデルの`--require-pass`はkirimasim・Icarusとも合格します。 kirimasimの全20モデルでは、この6件を含む配列コピーモデルだけが未達です。

追加110件はIcarus 13.0で全件を2回再現し、同版のoracleを登録しました。 全体の固定oracle対象741件も一致しています。固定oracle以外を含む実測では757件が一致し、 187件が既知の差異です。過去に出力が不安定だったビット集計の結果もこの実測に含みますが、 その回だけ一致した結果を根拠にoracleを追加してはいません。

Verilator 5.052はseed 1・73で各346件を実行し、各314件が一致しました。 追加分の4値ケース88件は実行対象外で、残る22件は両seedで一致しています。 全体の既知の差異32件は前回と同じです。追加モデルの期待値は、除算では独立した有理数計算、 動的配列では別の配列操作モデルでも検算しました。テスト数とクロスの対象は増えますが、 要求台帳への対応付けは追加していないため、全規格の要求カバレッジの分母と達成数は変わりません。 実行証跡は`coverage/interaction-results/cross-20261030-divresize-*.json`に保存しています。

続く連結代入・論理リダクションの拡張では、上流mainとの一致を実行直前に確認し、 そのコミットからビルドしたkirimasim `1d67d4ec852c`を使用しました。 追加142件すべてが一致し、全1,086件では1,080件が一致、配列スライス代入6件は引き続き 未対応です。今回の2モデルの`--require-pass`は合格し、kirimasimの全22モデルでは、 配列コピーモデルだけが未達です。

Icarus 13.0は追加分を2回実行して、各136件が一致しました。確認できた136件にoracleを 登録し、残る6件は規格のみの期待値を保持します。論理・リダクションの70件は全件一致し、 同モデルの`--require-pass`も合格します。連結代入は72件中66件の一致です。 混在するbit/logicの格納先6件では、bit側へX/Zが残る、またはlogic側のX/Zが0へ変わる 差異がありました。例えば`test_gen_cross_concat_w33_halves_s_u_bl_ms_b_z`では、 左のbit項にZが残り、`test_gen_cross_concat_w64_head_bit_s_u_lb_mu_b_z`では、 左のlogic項のZが0になりました。6.11.2に基づく各項の状態変換を再監査し、期待値は変えていません。 全体では固定oracle対象877件が一致し、oracle以外も含む実測は893件一致・193件が既知の差異です。

Verilator 5.052はseed 1・73で各406件を実行し、各374件が一致しました。 追加分の4値ケース82件は実行対象外で、残る60件は両seedで一致しています。 既知の差異32件は前回と同じです。新しい証跡は `coverage/interaction-results/cross-20261030-concatlogic-*.json`に保存しています。

短絡評価・イベント制御の拡張では、実行直前に上流mainとの一致を確認し、 そのコミットからビルドしたkirimasim `51cda3143aed`を使用しました。 追加156件すべてが一致し、全1,242件では1,236件が一致しました。配列スライス代入6件は 引き続き未対応です。今回の2モデルの`--require-pass`は合格し、kirimasimの全24モデルでは 配列コピーモデルだけが未達です。

追加分の確認元はIcarus 13.0が80件、Verilator 5.052の両seedが12件、規格のみが64件です。 Icarusは初回と登録後の再実行で、イベント制御64件すべてと短絡評価16件が一致しました。 イベント制御の`--require-pass`も合格します。短絡評価の残る76件では、偽の左辺に対する 論理含意`->`の右関数が評価され、呼出し回数と副作用の保持が期待値と異なりました。 例えば`test_gen_cross_sc_w1_s_ll_zero_one_l`では、結果は1でも左右の回数が`1,1`となり、 規格で要求される`1,0`と異なります。11.4.7に基づき期待値を保持します。 全体の固定oracle対象957件はすべて一致し、oracle以外も含む実測は972件一致・270件が既知の差異です。

Verilator 5.052はseed 1・73で各454件を実行し、各414件が一致しました。 追加分の4値ケース108件は対象外で、実行した48件は各40件が一致、8件が既知の差異です。 8件はいずれも論理等価`<->`で、例えば`test_gen_cross_sc_w1_s_ll_zero_one_l`は 左右の回数が`2,1`、`test_gen_cross_sc_w1_s_bl_one_one_l`は`2,2`でした。 11.4.7では`<->`の各オペランドを1回ずつ評価するため、結果値だけが合っていても合格には含めません。 既存32件に加え、全体では40件が既知の差異です。

両シミュレータの差異は最小例と規格で再監査し、実装ソースは参照していません。 期待値は別方式でも検算し、演算結果・呼出し回数・副作用・遷移表の一致を確認しています。 今回の証跡は`coverage/interaction-results/cross-20261030-logicedge-*.json`に保存しています。

<a id="additional-compound-shift-assignment-checks-2026-10-30"></a>

### 複合シフト代入の追加確認（2026-10-30）

実行直前に上流mainを確認して再ビルドしたkirimasim `56964ff9b02a`では、 追加40件すべてが一致し、このモデルの`--require-pass`は合格しました。 全1,300件では1,294件が一致し、従来の配列スライス代入6件は引き続き未対応です。 ビルド版とバイナリ指紋は[確認証跡](../coverage/interaction-qualification/20261030-compound-shift.json)、 全実行結果は`coverage/interaction-results/cross26-*.json`に保存しています。

Icarus 13.0は追加33件が一致し、この33件だけをoracleへ登録しました。 残る7件のうち6件は、bitの書込み先に対するX/Zのシフト量で、 11.4.10が要求する不明値を格納時に0へ変換した結果と異なり、入力値が残りました。 もう1件は65ビットのsignedな配列要素で、Zの符号ビットを複製せず0になりました。 規格による期待値を保持し、既知の差異として残します。 全1,300件の実測は1,005件一致・295件が既知の差異で、固定oracleの対象はすべて一致しました。 以前から変動を記録しているビット関数の3件でも状態が変わっていますが、 この3件のoracle登録や既存の期待値は変更していません。

Verilator 5.052はseed 1・73で2状態の481件を実行し、各421件が一致しました。 追加分は4値の31件を対象外とし、2状態の9件中7件が両seedで一致しています。 残る2件は33/129ビットの部分選択で、添字関数の期待呼出し回数1に対して2回呼び出され、 選択位置と非選択ビットも変わりました。両seedの詳細出力を確認証跡に残しました。 これを理由にケースを除外したり、期待回数を2へ変更したりはしません。

Icarusで一致する配列要素のケースには、左辺を2回評価する代入への故障注入も行い、 呼出し回数と出力の不一致を検出しました。シミュレータの実装ソースは参照していません。

<a id="additional-set-membership-checks-2026-10-30"></a>

### 集合所属判定の追加確認（2026-10-30）

実行直前に上流mainを確認して再ビルドしたkirimasim `74fb2340925a`では、 追加46件は19件一致・26件未対応・1件不一致でした。 26件は動的配列・キューを集合として読む際の`set member of this array (not implemented yet)`です。 これらを対象から外したり、診断を成功の期待値にしたりはしません。 全1,346件では1,313件一致・32件未対応・1件不一致で、従来の配列スライス代入6件も残ります。 このモデルの`--require-pass`は未達です。計画上の網羅と実装の合格を分けて保存しています。

不一致は`test_gen_cross_inside_w33_w_us_l_fixed_n3_rhs_x`です。 34ビットunsignedの全1を、33ビットsignedの要素を持つ固定配列と比較すると、 配列形式の結果は1、同じ要素の個別列挙は0でした。11.4.13・11.4.6・11.8.2に従う 比較では共通のunsigned型へ0拡張するため、期待値は0を維持します。 2/3ビットの既知値だけを使った最小例でも、bit/logicの双方で 配列=1・個別列挙=0・直接の`==?`=0となることを確認しました。 同符号の対照条件も含め、[切り分けとビルドの証跡](../coverage/interaction-qualification/20261030-inside.json)に 入力・期待値・実測値を保存しています。シミュレータの実装ソースは参照していません。

同日、上流main `fc4cc356`で再ビルドしたkirimasimでも同じ最小例で再現しました。 左辺の値を変えた追加の最小例から、配列の符号付き要素を0拡張ではなく符号拡張して比較していることがわかります。 同じ比較を定数として評価すると期待値どおりになり、ずれは実行時の配列集合の比較に限られます。 この性質を2状態だけで確かめる手書きテスト [`test_inside_array_set_mixed_sign_width`](../tests/ch11/test_inside_array_set_mixed_sign_width.sv)を追加しました。 Verilator 5.052でも配列形式が別の形でずれるため、[固定版の差異一覧](simulator-differences.ja.md)へ記録しています。 再確認の証跡は[`20261030-inside-fc4cc356.json`](../coverage/interaction-qualification/20261030-inside-fc4cc356.json)です。

Icarus 13.0は`inside`を未対応として46件すべてが既知の差異でした。 新規のIcarus oracleは登録しません。Verilator 5.052はseed 1・73で2状態の11件を実行し、 各6件が一致しました。この6件だけをVerilatorのoracleへ登録し、残る40件は規格の期待値を保持します。 5件の差異は、変数の4状態RHSを比較できない4件と、128ビットsignedの全1を 129ビットunsignedの要素と比較して0ではなく1になる1件です。4値の35件は実行対象外です。 全体の結果と現在の入力ハッシュは`coverage/interaction-results/cross27-*.json`を参照してください。

独立検算では1/2/3ビットの全4値パターン・全符号組合せを比較ごとに具体化して照合しました。 正常に動く個別列挙の必須ケースには、先頭の要素だけを比較する故障注入も行い、 後続の一致を見落とす不一致を検出しました。故障注入の入力は通常のスイートへ加算しません。

<a id="additional-range-checks-2026-10-30"></a>

### 範囲指定の追加確認（2026-10-30）

実行直前に上流mainを確認して再ビルドしたkirimasim `f303becad9ca`では、 追加46件は30件一致・16件未対応で、不一致はありませんでした。16件は絶対・相対許容差の範囲で、 `tolerance range (not implemented yet)`と報告されます。これらを対象から外したり、 診断を成功の期待値にしたりはしません。閉区間・逆順・`$`端点では、配列集合で見つかった 符号拡張の誤りは再現せず、符号付きの端点を広いunsignedの左辺に対して0拡張していました。

Icarus 13.0は`inside`を未対応として46件すべてが既知の差異でした。 新規のIcarus oracleは登録しません。Verilator 5.052はseed 1・73で2状態の16件を実行し、 各7件が一致しました。この7件（逆順の範囲5件と閉区間2件）だけをVerilatorのoracleへ登録し、 残る39件は規格の期待値を保持します。差異9件の内訳は、許容差の構文が未対応の4件、 変数の4状態RHSを`==?`で比較できない3件、`$`を端点にした範囲の結果が異なる2件です。 後者は小さな例でも、上端`$`の範囲が下端を満たす値に0を返すなどの結果を両seedで確認し、 [固定版の差異一覧](simulator-differences.ja.md)へ記録しました。kirimasimは同じ例で期待値どおりです。 例と出力、ビルド版、故障注入の結果は[範囲指定の証跡](../coverage/interaction-qualification/20261030-range.json)に 保存しています。シミュレータの実装ソースは参照していません。

全1,392件では、Icarus 13.0が1,008件一致・384件が既知の差異、Verilator 5.052が 2状態の508件のうち両seedとも434件一致・74件が既知の差異でした。従来分の状態と入力ハッシュは 27モデルの保存実行と同じです。ただしIcarusでは、以前から変動を記録しているビット関数の2件が 既知の差異から一致に変わりました。この2件のoracle登録や既存の期待値は変更していません。 全体の結果は`coverage/interaction-results/cross28-*.json`を参照してください。

<a id="additional-case-inside-checks-2026-10-30"></a>

### case insideの追加確認（2026-10-30）

同じ上流main `f303becad9ca`からビルドしたkirimasimでは、追加34件は25件一致・8件未対応・ 1件不一致でした。8件は評価回数を数える関数呼び出しを3番目の項目に置いた行で、 `set member with side effects (not implemented yet)`と報告されます。最初の設計では全行に 関数呼び出しを置いたため全件が未対応になり、3番目の項目を変数と関数呼び出しの因子に分けました。 関数呼び出しの行を対象から外したり、診断を成功の期待値にしたりはしません。

不一致は`test_gen_cross_caseinside_w33_w_us_l_array_known_pv`です。33ビットsignedの 固定配列を項目にし、34ビットunsignedのケース式と比べると、0拡張した配列要素の値では `default`へ進み、要素を符号拡張した値で配列の項目を選びました。期待値は逆です。 2/3ビットの最小例でも、配列の項目は左辺`111`で選ばれ`011`で選ばれず、同じ値を値の項目で 書くと期待値どおりでした。`inside`の配列集合で見つかった符号拡張と同じ形で、 case insideの配列項目でも起きています。値・範囲・リストの項目では起きていません。

Icarus 13.0は`case inside`を未対応として34件すべてが既知の差異でした。 Verilator 5.052はseed 1・73で2状態の9件を実行し、各4件が一致しました。この4件だけを Verilatorのoracleへ登録し、残る30件は規格の期待値を保持します。差異5件の内訳は、 配列の項目で生成したC++がビルドできない2件、変数の4状態RHSを`==?`で比較できない2件、 一致した後の項目を評価する1件です。最後の1件は手書きテスト `test_case_inside_evaluation_order_by_qualifier`で記録済みの差異と同じ動作です。 最小例、kirimasimの出力、故障注入の結果は [case insideの証跡](../coverage/interaction-qualification/20261030-case-inside.json)に保存しています。

全1,426件では、Icarus 13.0が1,007件一致・419件が既知の差異、Verilator 5.052が 2状態の517件のうち両seedとも438件一致・79件が既知の差異でした。従来分の入力ハッシュは 28モデルの保存実行と同じで、Icarusでは変動を記録しているビット関数の1件が再び既知の差異に なりました。全体の結果は`coverage/interaction-results/cross29-*.json`を参照してください。

<a id="event-or-and-per-term-iff-conditions"></a>

### イベントORと項ごとのiff条件

`event_or_iff@1`は、既存の`edge_event_expression`が対象外としていたイベントORと `iff`の相互作用を独立したモデルにしたものです。 [生成器](../generators/interaction_iff.py)は9.4.2.1・9.4.2.3・12.4・15.5.1を根拠に、 次の6因子を組み合わせます。

- ORの表記：`or`、カンマ。
- 発火元：二つの信号、二つの名前付きイベント、左が信号で右が名前付きイベント。
- 信号項の検出：値の変化、posedge、negedge。信号二項には同じ種別を適用。
- `iff`を付ける項：両方、左だけ、右だけ。
- 条件：既知の0/1、1ビットのX/Z、33ビットの既知値とX/Zの混在。
- 更新：ブロッキング代入／`->`、NBA／`->>`。

直積324通りのうち、名前付きイベントだけの行はエッジ指定を`change`へ統一し、 合法な252通りから27件を選びます。全104ペアに加え、発火元×条件を付ける項×条件、 OR表記×条件を付ける項×エッジ、発火元×エッジ×更新の計59組を網羅します。 重要な混在・カンマ・NBA・4状態の4行は必須ケースとして保持します。 未対応による組合せの除外はしていません。

各行では条件だけを変更した後、左右の立上り・立下り・左の同値での再更新を別時刻で与えます。 左右それぞれの生のイベント数と、条件付きORの起床数を同時に観測します。 これにより、`iff`を式全体へ誤って結合する、片方の項を失う、条件の変化で起床する、 同値代入と名前付きイベントの再発火を同じものとして扱う誤りを区別します。 既知入力は全行に含め、X/Zだけで常に起床しないテストにはしません。 33ビットの条件では、X/Zを含んでも既知の1があれば真、0またはX/Zだけなら不成立となります。 信号の更新直後の値も表示し、ブロッキングとNBAを識別します。 計数の観測と次の刺激は1 tickずつ離し、時刻0の初期イベントは計数から除きます。 同時発火の併合、信号二項で異なるエッジ種別の混在、グリッチ、sequenceイベント、条件式の副作用は対象外です。

期待値は独立したPythonモデルで計算し、[検算テスト](../tools/test_interaction_iff.py)では 全252行をフェーズごとの閉じた計数式でも照合しました。 [故障注入](../coverage/interaction-qualification/20261031-event-iff.json)は、選択済みの4行を 正の対照条件としてすべて一致させた上で、条件の取り違え、両項への誤った条件付け、 右項の欠落、条件をイベントへ追加、既知の1とXの混在を拒否、名前付きの再発火を欠落、 NBAを即時更新に置換、の7種類をすべて出力の相違として検出しました。 故障注入の結果は通常の成功証跡へ加算していません。

新規分の固定版結果は、Icarus 13.0が[27 known](../coverage/interaction-results/event-or-iff-20261031-icarus13.json) （`iff`構文を拒否）、Verilator 5.052の [seed 1](../coverage/interaction-results/event-or-iff-20261031-verilator5.052-seed1.json)・ [seed 73](../coverage/interaction-results/event-or-iff-20261031-verilator5.052-seed73.json)が 2状態9件中それぞれ7 pass・2 knownです。両seedで一致した7件だけにoracleを登録しました。 残る2件は`->>`で名前付きイベントを発火しても生のイベント数が増えず、 既存の非ブロッキングイベントの差異と同じ動作です。4状態18件はVerilatorの確認対象外です。 新規27件は通常のスイートにも追加し、全体は9,203件、生成2,766件になりました。 要求との承認済み対応付けは追加しておらず、要求カバレッジの分母と設計・実行確認率は維持します。

このモデルだけ再実行する場合は、最新上流を取得・ビルドして版の一致を確認した上で、 保存先を新しい名前にして次の形で実行します。

```sh
python3 tools/interaction_coverage.py --model event_or_iff --list-tests > /tmp/event-iff-tests.txt
python3 tools/run_kirimasim.py --kirimasim BIN --json NEW.json $(cat /tmp/event-iff-tests.txt)
python3 tools/interaction_coverage.py --model event_or_iff --results NEW.json --require-pass
```

追加時のツール回帰339件はすべて成功しました。生成物、クロス計画・保存実行、 組合せ台帳、件数、カタログ、要求カバレッジ、要求照合の整合性検査も成功しています。 メタデータは9,203件で新規問題0件（既知395件）、`git diff --check`も成功です。 GitHub CheckとNightlyの全件実行結果とは区別します。

<a id="references-to-queue-elements-and-element-lifetime"></a>

### キュー要素への参照と要素の寿命

`queue_element_reference@1`は、既存の`queue_update_capacity`が対象外としていた 要素参照の寿命をモデル化したものです。7.10.3・7.10.4・13.5.2に基づき、 メソッドによる更新では削除されない要素の同一性を保持し、削除・キュー全体への代入では 参照を古い要素へ残すことを検証します。古い参照は保持しているタスク内で引き続き使用できますが、 その書込みは現在のキューへ届きません。物理的なメモリ回収の時期は検証しません。

[生成器](../generators/interaction_queue_ref.py)の因子は次の6つです。

- 要素幅：1・32・33・64・65・129ビット。
- 状態型：bit、logic。
- 容量：無制限、要素数3の上限付き。初期要素数はどちらも3。
- 保持する要素：先頭、中央、末尾。
- 操作：push_front、push_back、添字1へのinsert、pop_front、pop_back、 保持要素のdelete、別要素のdelete、値コピーからの全体代入、連結による全体代入、全削除。
- 書込む値：既知値、X、Z。

全2,160通りから60件を選び、全257ペアと「幅×状態型×値」の36組、 「容量×保持要素×操作」の60組を網羅します。後者の構造上の全60通りと必須5件を残し、 型や値の組合せを同じケースへ重ねる方式です。未対応による組合せの除外はしていません。 動的配列・連想配列、ref static、実引数の添字変更、同時刻の競合は対象外です。

タスクが参照を保持した1 tick後に親プロセスが操作し、タスクは2・4 tick後に書込みます。 キューは1・3・5 tick後に全要素を観測するので、操作直後、最初の書込み、復帰後を 競合なく区別できます。保持中の値も書込み前後に表示し、古い要素を読めることと、 現在のキューへの書込みの可視性を別々に確認します。操作前の値コピーも保持・観測します。 初期値を3組で巡回させ、1ビットでも3要素の同一性を識別します。 X/Zの行にも既知値の対照条件を含め、bit型への変換で値が同じになって欠落が隠れることを避けます。 上限付きでは7.10.5による末尾の破棄と必須の容量超過警告も確認します。

期待値は、数値の位置とは独立した要素オブジェクトを持つPythonモデルで計算します。 [検算テスト](../tools/test_interaction_queue_ref.py)では、全2,160行を位置対応の表でも照合しました。 同じ値を作るpush_backと連結代入でも、既存参照の有効性が異なることを対照条件にしています。 [故障注入](../coverage/interaction-qualification/20261031-queue-ref.json)では選択済み4行がすべて一致し、 誤った要素の取得、refの値渡し化、メソッドの全体代入化、最初の書込みの欠落、 全体代入での参照の誤保持、削除済み参照から現在のキューへの漏出、容量制限の欠落、 logic入力のbit化、の8種類をすべて正常終了時の出力相違として検出しました。 故障注入を通常の成功証跡やスイートの件数へ加算していません。

Icarus 13.0はref引数が未対応で、[60件すべてknown](../coverage/interaction-results/queue-ref-20261031-icarus13.json)です。 Verilator 5.052の[seed 1](../coverage/interaction-results/queue-ref-20261031-verilator5.052-seed1.json)・ [seed 73](../coverage/interaction-results/queue-ref-20261031-verilator5.052-seed73.json)では、 2状態36件中それぞれ19 pass・17 knownでした。一致した19件だけにoracleを登録しました。 4状態24件はVerilatorの確認対象外です。差異は、参照値または書込みの可視性9件、 上限付きinsert後のサイズ2件、出力なし1件、出力は一致するが必須の警告がない5件です。 出力なしの1件は[黒箱の再確認](../coverage/interaction-qualification/20261031-queue-ref-verilator.json)でも 両seedでSIGBUSによる終了となりました。実装ソースによる原因の調査はしていません。 詳細は[固定版の差異一覧](simulator-differences.ja.md)を参照してください。

新規60件は通常スイートにも追加し、全体は9,263件、生成2,826件になりました。 新たな要求対応付けは登録しておらず、要求カバレッジの分母と設計・実行確認率は維持しています。 モデルだけ再実行する場合は、最新上流を取得・ビルドして版の一致を確認した上で、 保存先を新しい名前にして次の形で実行します。

```sh
python3 tools/interaction_coverage.py --model queue_element_reference --list-tests > /tmp/qref-tests.txt
python3 tools/run_kirimasim.py --kirimasim BIN --json NEW.json $(cat /tmp/qref-tests.txt)
python3 tools/interaction_coverage.py --model queue_element_reference --results NEW.json --require-pass
```

追加時のツール回帰344件はすべて成功しました。生成物、クロス計画・保存実行、組合せ台帳、 件数、カタログ、要求カバレッジ、要求照合の整合性検査も成功しています。 メタデータは9,263件で新規問題0件（既知395件）、`git diff --check`も成功です。 GitHub CheckとNightlyの全件実行結果とは区別します。

<a id="argument-binding-and-index-changes-after-calls"></a>

### 引数の結合と呼出し後の添字変更

`argument_binding_index@1`は、既存の`task_argument_visibility`が対象外としていた 呼出し後の添字変更をモデル化したものです。13.5・13.5.1・13.5.2に基づき、 inputのコピーと、元の変数を共有するref・const refの違いを確認します。 const refはタスクから書き換えられませんが、呼出し元による変更は読取りへ反映されます。 今回はこれらの明確な規則を対象にし、output/inoutの復帰先の評価時点は対象外としています。

[生成器](../generators/interaction_binding.py)の因子は次の6つです。

- 要素幅：1・32・33・64・65・129ビット。
- 状態型：bit、logic。
- 呼出し元が後から書込む値：既知値、X、Z。
- 引数の渡し方：input、ref、const ref。
- 実引数の格納先：固定配列`[2:4]`、3要素の動的配列、3要素のキュー。
- 呼出し後の添字：変更なし、隣の要素の添字、-1。

全972通りから36件を選び、全162ペアと「幅×状態型×値」の36組、 「渡し方×格納先×添字」の27組を網羅し、必須5件を保持します。 添字が-1になるのは有効な先頭要素を渡した後です。正しいプログラムは変更後の添字で配列を読まず、 すでに結合した元の要素を使い続けます。無効アクセスを正常な期待値にしているわけではありません。 保持中のサイズ変更、引数評価の副作用、NBA、output/inoutは対象外です。

親プロセスは1 tick後に添字と元の要素・隣の要素を変更します。タスクの2 tick後の読取りでは、 inputは初期値、refとconst refは元の要素の新しい値を観測します。 inputとrefは既知のマーカーを書込み、const refは読むだけです。 親は3 tick後に全3要素を観測し、さらに元の要素へ異なる値を書込みます。 4 tick後の読取りではref・const refがその値を観測し、inputは自分のコピーを保持します。 復帰後の5 tickで再度全要素を観測するので、誤った書戻しや隣接要素の破壊も識別できます。 刺激と観測は競合する時刻を避け、3組の初期値を巡回して1ビットでも要素を識別します。 全X/Z行にも既知値の対照条件を含め、親の書込み時のbit/logic変換と参照先の確定を分けて確認します。

期待値は独立したPythonモデルで計算し、[検算テスト](../tools/test_interaction_binding.py)では 共有する要素オブジェクトとinput用の独立したコピーを使って全972行を照合しました。 [故障注入](../coverage/interaction-qualification/20261031-binding.json)は選択済みの正の対照条件4件が一致し、 要素の取り違え、refの値渡し化、refの書込みの欠落、const refの値渡し化、inputの参照化、 遅い時刻の親の更新の欠落、logicのbit化、保護用要素の破壊の8種類をすべて出力相違として検出しました。 構文エラー・未対応・異常終了は検出として数えず、故障注入を通常の成功証跡へ加算しません。

固定版の[Icarus 13.0](../coverage/interaction-results/binding-20261031-icarus13.json)は 18 pass・18 knownでした。成功はinputの18件で、ref・const refは未対応です。 Verilator 5.052の[seed 1](../coverage/interaction-results/binding-20261031-verilator5.052-seed1.json)・ [seed 73](../coverage/interaction-results/binding-20261031-verilator5.052-seed73.json)は 2状態12件中それぞれ8 pass・4 knownでした。差異は、親の変更前の値を読む2件と、 合法なconst ref実引数を型の診断で拒否する2件です。4状態24件はVerilatorの確認対象外です。 Icarusの18件、両seedで一致したVerilatorの8件だけにoracleを登録しました。 重複する5件を除く21件が固定oracleを持ち、残る15件は規格からの期待値を保持します。

通常スイートは36件増えて9,299件、生成2,862件です。新しい要求対応付けは登録しておらず、 要求カバレッジの分母と設計・実行確認率は維持しています。 最新上流を取得・ビルドして版を照合した後、モデル単体は次の形で再実行できます。 過去の証跡を上書きせず、新しい保存先を指定してください。

```sh
python3 tools/interaction_coverage.py --model argument_binding_index --list-tests > /tmp/bind-tests.txt
python3 tools/run_kirimasim.py --kirimasim BIN --json NEW.json $(cat /tmp/bind-tests.txt)
python3 tools/interaction_coverage.py --model argument_binding_index --results NEW.json --require-pass
```

追加時のツール回帰349件はすべて成功しました。生成物、クロス計画・保存実行、組合せ台帳、 件数、カタログ、要求カバレッジ、要求照合の整合性検査も成功しています。 メタデータは9,299件で新規問題0件（既知395件）、`git diff --check`も成功です。 GitHub CheckとNightlyの全件実行結果とは区別します。

<a id="clocking-input-sampling-and-reference-paths"></a>

### クロッキング入力のサンプリングと参照経路

`clocking_input_sampling`は、第14章の入力サンプリングを、更新方法・状態型・参照経路と 組み合わせるモデルです。章対の仕分けで優先候補にした第4章×第14章、第14章×第25章に加え、 第6章×第14章、第10章×第14章をモデル表へ登録しました。 第14章を主題とする最初の有限クロスモデルです。 既存の単発のクロッキング試験も保持しています。

IEEE 1800-2023の14.4・14.13に従い、`#1step`はクロック直前の値、`#0`はObservedでの値を サンプルします。14.10・14.13に従って、観測側は生のクロックエッジではなく`@(cb)`で待ち、 クロック変数の更新との競合を避けます。10.4.1・10.4.2のblocking/NBA、6.11.2の状態型変換、 25.5.5・25.9.1のmodport・virtual interfaceを合わせて確認します。

- 幅：1・32・33・64・65・129ビット。
- 格納先の状態型：bit／logic。
- 入力値：既知値／Xを含む値／Zを含む値。
- 観測経路：module内、interface経由、virtual modport経由。
- 入力スキュー：`#1step`／`#0`。
- クロック：posedge／negedge。
- 更新方式：blocking／NBA。

全864通りから36件を選び、全因子対165組を網羅します。 重点3因子群は「幅×状態型×値」36組、「参照経路×スキュー×エッジ」12組、 「参照経路×スキュー×更新方式」12組、「状態型×値×スキュー」12組の計72組で、 必須ケース5件を保持します。未対応によって制約や分母を減らしません。

各ケースでは3組の背景条件を使い、既知値の更新で全ビットを反転させます。 X/Zの行にも既知値の対照を置き、幅が広い場合は端と中央に未知値、残りには既知値を含めます。 刺激はエッジの2 tick前に準備し、moduleの更新側がエッジで書き込みます。 観測側は`@(cb)`でサンプル値・ライブ値・累積起床回数を保存し、1 tick後に実格納先と合わせて表示します。 これにより、古い値と更新後の値、bitへの状態変換、更新の欠落、起床の欠落を区別します。

期待値は生成器の規格モデルで計算し、[検算テスト](../tools/test_interaction_clocking.py)では Active→NBA→Observedと進める別のイベント順序モデルで全864行を照合しています。 期待値をシミュレータの出力から生成していません。 program由来のクロック、出力スキュー、inout、iff、複数クロック、複数interface実体の選択、 同一時刻内の複数エッジは、このモデルの対象外です。

最新上流`55ce80b9d5bc`を照合して再ビルドした [全33モデルの保存実行](../coverage/interaction-results/cross33-kirimasim-55ce80b9.json)では、 新規36件中24件が一致し、12件が未対応でした。不一致はありません。 合格で確認できた範囲は118/165ペア、3因子38/72組、必須ケース2/5件です。 未対応診断は、入力スキュー`#0`とvirtual modportの型です。 [ビルド証跡](../coverage/interaction-qualification/20261031-clocking-build.json)には 上流とソースのコミット、バイナリの実行前後のハッシュ、従来1,549件との比較を記録しています。 新モデルの全選択ケースPASSや全対象組合せの充足を主張しません。

固定版の[Icarus 13.0](../coverage/interaction-results/clocking-20261031-icarus13.json)は 36 knownで、クロッキング構文を受理しませんでした。oracleは登録していません。 Verilator 5.052の[seed 1](../coverage/interaction-results/clocking-20261031-verilator5.052-seed1.json)・ [seed 73](../coverage/interaction-results/clocking-20261031-verilator5.052-seed73.json)では、 X/Zを含まない12件が両方で一致しました。この12件だけに固定oracleを登録し、 既存のoracle登録は保持しています。X/Zを含む24件は固定Verilatorの確認対象外です。

[故障注入](../coverage/interaction-qualification/20261031-clocking.json)は、kirimasimが対応する `#1step`の直接参照／interface経由に限って実施しました。 正の対照3件が一致し、ライブ値とサンプル値の取り違え、書込みの欠落、書込みエッジの誤り、 起床回数の欠落、サンプルの0固定、上位ビットの切捨て、logicのbit化、bitのlogic化、 ライブ値の観測先の誤りの9種類をすべて出力相違で検出しました。 構文エラーや未対応は検出に数えず、未対応の`#0`やvirtual経路の検出能力へ読み替えません。

通常スイートは36件増えて9,335件、生成2,898件です。短時間選択は1,585件です。 要求への新たな対応付けは登録しておらず、要求カバレッジの分母と設計・実行確認率は維持します。 章対のモデル数は37対から41対へ増えますが、新モデルの全選択ケースPASSは未達なので、 追加した4章対の全選択ケースPASSモデル数は0です。

最新の上流を取得・再ビルドし、バイナリの版を照合してから、次の形で再実行してください。 保存先には過去の証跡を上書きしない新しいパスを指定します。

```sh
python3 tools/interaction_coverage.py --model clocking_input_sampling --list-tests > /tmp/clock-tests.txt
python3 tools/run_kirimasim.py --kirimasim BIN --json NEW.json $(cat /tmp/clock-tests.txt)
python3 tools/interaction_coverage.py --model clocking_input_sampling --results NEW.json --require-pass
```

この保存実行に対する`--require-pass`は未対応が残るため失敗します。 CheckやNightlyの全件実行結果とは範囲を区別します。 追加時のツール回帰378件、生成物・保存実行・章対CSV・仕分け台帳・件数・カタログ・要求照合・ 要求カバレッジの整合性検査は成功しました。メタデータは9,335件で新規問題0件（既知395件）、 `git diff --check`も成功です。故障注入は通常スイートの件数や成功証跡へ加算しません。

<a id="assertion-sampled-values-and-live-values-in-actions"></a>

### アサーションのサンプル値とactionのライブ値

`assertion_sample_visibility`は、第16章を主題とする最初の有限クロスモデルです。 第4章×第16章、第6章×第16章、第10章×第16章、第11章×第16章、第16章×第25章を登録しました。 静的な変数をPreponedでサンプリングする16.5.1、Boolean式の0/X/Zを偽とする16.6、 `$sampled`の16.9.3、pass/failのactionをReactiveで実行する16.14.1を根拠にしています。

- 幅：1・32・33・64・65・129ビット。状態型：bit／logic。入力値：既知値／X／Z。
- 式：リダクションOR、0との論理等価`==`、0とのケース等価`===`。
- クロック：posedge／negedge。更新方式：blocking／NBA。
- 更新時点：エッジの 1 tick前／エッジと同時／ 1 tick後。配置：module／interface。

全2,592通りから36件を選び、225ペアと重点3因子96組、必須7件を保持します。 重点群は「幅×状態型×値」36組、「式×状態型×値」18組、 「更新時点×エッジ×更新方式」12組、「配置×更新時点×更新方式」12組、 「配置×式×更新時点」18組です。

各ケースの既知値の対照には、passとfailが両方発生する入力を含めます。 X/Z行では、未知値から既知値と、その逆の変化も与えます。 両方のactionで、累積回数、`$sampled(data)`、`$sampled(式)`、その場のdataを保存し、 2 tick後のdataと合わせて表示します。単一サイクルのBoolean propertyを使い、 含意による空虚な成功は作りません。エッジ前更新ではサンプル・action・最終値が一致し、 同時更新ではサンプルだけが古く、後更新ではサンプルとactionが古いことを区別します。 論理等価の結果Xとケース等価の結果0も、1ビットの式の観測として区別します。

期待値は生成器の規格モデルで計算し、[独立したイベント順序モデル](../tools/test_interaction_assertion_wait.py)で 全2,592行を照合しました。program、clocking変数、automatic変数、disable iff、 アサーション制御、時間演算、履歴関数は対象外です。

[追加時のkirimasimの保存実行](../coverage/interaction-results/cross35-kirimasim-3a31b060.json)では36 unsupportedで、 診断は`statement 'ConcurrentAssertion' (not implemented yet)`です。 計画から除外せず、成功の組合せ数は0として記録しています。 [Icarus 13.0](../coverage/interaction-results/assertion-wait-20261031-icarus13.json)も36 knownでした。 Verilator 5.052の[seed 1](../coverage/interaction-results/assertion-wait-20261031-verilator5.052-seed1.json)・ [seed 73](../coverage/interaction-results/assertion-wait-20261031-verilator5.052-seed73.json)では、 既知値12件中11 pass・1 knownです。両seedで一致した11件だけにoracleを登録しました。 X/Zの24件は固定Verilatorの確認対象外です。

このモデルの規格期待値だけを持つ25件は、既存のSVA参照評価器M4にも探索されますが、 actionで値を保存して後で表示する形式はM4の承認済みadapterの対象外です。 [保留台帳](../tools/sva_reference/fixtures/m4_deferred.json)へソースハッシュと理由を登録し、 [M4の範囲確認](../tools/sva_reference/M4_REVIEW.ja.md)では既存の7本の一致と42本の保留を区別しています。 このクロスをM4の成功や追加のformal証明には加算していません。

差異は`test_gen_cross_assert_1_bit_known_reduce_or_posedge_nba_edge_module`の NBAを伴う同時更新です。最初のactionで`sampled=0 at_action=1 final=1`を期待しますが、 固定版は`sampled=0 at_action=0 final=1`を出します。期待値は変更していません。

[故障注入](../coverage/interaction-qualification/20261031-assertion.json)は、固定Verilatorで一致する 既知値のエッジ前／後更新だけを使い、正の対照2件が一致しました。 常にpass／failする判定、pass／fail回数の欠落、サンプルと式の0固定、 ライブ値を将来の入力で置き換える誤り、後の書込みの欠落の8種類を出力差として検出しました。 コンパイル・実行・正規化の終了コードがすべて0であることも確認し、 異常終了、未対応、構文エラーを検出に数えていません。 この確認をエッジ同時更新や4状態の検出能力へ読み替えません。

<a id="container-changes-and-wait-wakeups"></a>

### コンテナ変更とwaitの起床

`container_wait_visibility`は、7章の動的配列・キューの変更と9.4.3のレベル感知待機を組み合わせます。 新しい章対は第7章×第9章です。型と格納の第6章×第7章、型変換と条件の第6章×第9章、 要素のケース等価と複合条件の第7章×第11章にも対応付けました。

- 幅・状態型・値：1・32・33・64・65・129ビット、bit／logic、既知値／X／Z。
- コンテナ：動的配列／キュー。変更：作成、拡大、縮小、削除、同じサイズでの全体置換。
- 待機条件：サイズ一致、先頭要素とmarkerのケース等価、両条件。
- 待機開始：条件が偽の状態から待つ／変更済みで既に真の状態から進む。

空を含む作成・削除はサイズ条件だけにし、先頭要素を読む行ではコンテナを非空に保ちます。 同サイズ置換は要素条件を含む行だけにし、変更前の条件を偽にします。 これは無効な添字と、waiting行で変更前から成立してしまう条件を避ける制約で、 未対応を除く制約ではありません。合法な1,440通りから36件を選び、214ペア・3因子88組・必須6件を保持します。 重点群は「幅×状態型×値」36組、「コンテナ×変更×条件」20組、 「変更×条件×待機開始」20組、「コンテナ×条件×待機開始」12組です。

各ケースは既知値の対照3組に加え、X/Z行では未知値のmarkerも使います。 動的配列は準備済み配列を初期化式とするnewで置き換え、キューはpush_front／pop_front／ delete／全体代入で変更します。別コンテナだけを+1 tickで変更し、+2 tickで早期起床がないことを確認します。 対象の変更は+3 tick、最終観測は+4 tickです。既に真の行は待機開始の0 tickで進みます。 待機側は経過時間と内容の値コピーを残すので、起床時点と捕捉した全要素を確認できます。 観測後に`disable fork`で子を取消し、通知が欠落した場合もタイムアウトでなく出力差で検出します。 内部で条件を再評価した回数を測定するテストではありません。

[検算](../tools/test_interaction_assertion_wait.py)は、リストのinsert/pop/clear/置換とイベント時刻を使って 全1,440行を照合しました。サイズが変わらない置換でも要素条件は起床し、空への削除ではサイズ0を待ちます。 連想配列、無効な添字、参照引数、同時刻の複数の変更元は対象外です。

[追加時のkirimasim](../coverage/interaction-results/cross35-kirimasim-3a31b060.json)は36 passで、 214ペア・3因子88組・必須6件すべてを成功で充足しました。 固定版の[Icarus 13.0](../coverage/interaction-results/assertion-wait-20261031-icarus13.json)は 26 pass・10 knownでした。サイズ変更後も起床しない差異や、期待した行まで出力しない差異があります。 Verilator 5.052の[seed 1](../coverage/interaction-results/assertion-wait-20261031-verilator5.052-seed1.json)・ [seed 73](../coverage/interaction-results/assertion-wait-20261031-verilator5.052-seed73.json)は、既知値の12件がすべて一致しました。 固定oracleを持つのは重複を除く29件で、残る7件は規格の期待値を保持します。

[故障注入](../coverage/interaction-qualification/20261031-wait.json)は正の対照2件が一致し、 条件を常に偽／真にする誤り、別コンテナを待つ誤り、別コンテナへの更新、捕捉と回数の欠落、 ケース等価を論理等価へ変える誤り、logicのbit化、初期化式の取り違えの9種類を出力差として検出しました。 比較演算子の誤りはX/Zの観測にも作用するよう全phaseへ適用し、置換件数を証跡に保存しています。 コンパイル・実行・正規化の終了コードを確認し、異常終了や未対応は検出に含めません。 故障注入は通常の件数や成功証跡に加算しません。

この2モデルで通常スイートは72件増えて9,407件、生成2,970件、短時間選択は1,657件です。 [ビルド証跡](../coverage/interaction-qualification/20261031-assertion-wait-build.json)には、 最新上流`3a31b060c158`、実行前後のバイナリハッシュ、従来1,585件の比較を保存しています。 新しい要求対応付けは登録しておらず、要求カバレッジの分母と設計・実行確認率は維持しています。 章対のモデル登録は41対から47対へ増えます。アサーションの追加5章対は未対応のためPASSモデル数0、 コンテナwaitの第7章×第9章はPASSモデル数1です。 追加時のツール回帰395件、生成物・保存実行・章対CSV・仕分け台帳・件数・カタログ・要求照合・ 要求カバレッジの整合性検査は成功しました。メタデータは9,407件で新規問題0件（既知395件）です。 M4の再確認も7 match・42 deferredで、全出力を生成するまで期待値を読まない検査と、 保留ソースの変更検出を維持しています。 これらのローカル検査は、GitHub CheckやNightlyの全件実行結果とは分けて扱います。

<a id="class-method-callees-and-recursive-arguments"></a>

### クラスメソッドの呼出し先と再帰引数

`class_method_reference`は、第8章のインスタンスとメソッド呼出しに、第13章の引数渡しと 再帰呼出しを組み合わせます。第8章×第13章に加え、プロパティの型と格納値を扱う第6章×第8章を 登録しました。従来の通常テストによるE分類から有限モデルのM分類へ移しています。 第6章×第8章の今回の範囲はbit/logicの格納と読出しで、動的キャストの網羅を意味しません。

- 幅：1・32・33・64・65・129ビット。状態型：bit／logic。値：既知値／X／Z。
- 呼出し経路：派生ハンドル直呼び、基底ハンドル経由のvirtual、基底ハンドル経由の非virtual。
- メソッド：関数／タスク。引数：input／ref／const ref。再帰の深さ： 0 ／ 1 ／ 3 。

全1,944通りから36件を選び、202ペア・重点3因子99組・必須6件を保持します。 重点群は「幅×状態型×値」36組、「呼出し経路×メソッド×引数」18組、 「メソッド×引数×深さ」18組、「呼出し経路×引数×深さ」27組です。 未対応による除外はありません。仮引数と実引数には同じtypedefを使い、参照引数の型を一致させます。 クラスメソッドのautomaticな生存期間は8.6、呼出し先の選択は8.20、値コピーと参照は13.5.1・13.5.2を根拠にしています。

所有者IDが2と5の派生インスタンスを用意し、A→B→Aの順で呼びます。 プロパティは基底クラスに一度だけ宣言し、隠蔽による別変数を作りません。 直呼びとvirtualでは派生側、非virtualの基底ハンドルでは基底側の本体が実行されます。 両本体には異なる識別子と訪問回数を持たせ、誤った本体やインスタンスへの切替えを観測します。

各再帰フレームは、受け手のpayloadを更新してから仮引数を表示します。 inputなら呼出し時のコピー、ref/const refなら更新後の同じプロパティが見えます。 次に、const ref以外は深さごとの既知マーカーを仮引数へ書き、仮引数を次の再帰呼出しへ渡します。 復帰時はinputのフレーム別マーカー、refの最深部の書込み、const refの最深部のプロパティ更新を区別します。 const ref経由では書かず、同じオブジェクトのプロパティを通じて値を変えます。 入口・出口の仮引数とpayload、深さを含む戻り値、両インスタンスのpayload・ガード・訪問回数を表示します。 全ケースに既知値の背景3組を入れ、X/Z行には未知値の初期値と途中更新を追加します。 bitでのX/Z→0変換も、初期状態とフレーム内の更新の両方で確認します。

期待値は[生成器の閉形式モデル](../generators/interaction_class_method.py)で計算します。 [独立した再帰セルモデル](../tools/test_interaction_class_method.py)ではinput用の私有セルと ref/const ref用の共有セルを使い、全1,944行を照合しました。 タスクも時間を消費しません。並行呼出し、配列、時間制御、super呼出し、output/inoutの復帰先評価は別の範囲です。

[追加時のkirimasimの保存実行](../coverage/interaction-results/cross36-kirimasim-3a31b060.json)は 新規36件とも`type 'leaf_t' (not implemented yet)`によるunsupportedでした。 その時点の成功ペア・3因子・必須ケースは0として記録しています。 その後の[kirimasim `4fb5f6b1aec8`の全体回帰](../coverage/interaction-results/cross53-kirimasim-4fb5f6b1.json)では 18 pass・18 unsupportedへ改善しています。初回の証跡は書き換えず、実行回ごとに区別します。 固定版[Icarus 13.0](../coverage/interaction-results/class-method-20261031-icarus13.json)は15 pass・21 knownです。 参照引数の未対応に加え、virtualの3件で派生側でなく基底側の本体を呼ぶ出力差があります。 Verilator 5.052の[seed 1](../coverage/interaction-results/class-method-20261031-verilator5.052-seed1.json)・ [seed 73](../coverage/interaction-results/class-method-20261031-verilator5.052-seed73.json)では既知値12件すべてが一致しました。 X/Zの24件は固定Verilatorの対象外です。固定oracleを持つのは重複を除く24件、残る12件は規格期待値を保持します。

[故障注入](../coverage/interaction-qualification/20261031-class-method.json)では、固定Verilatorの既知値4件と 固定IcarusのX入力1件の正の対照がすべて一致しました。input/ref/const refの取り違え、仮引数とプロパティの 更新漏れ、再帰・深さ・訪問回数の欠落、ガード破壊、virtual/非virtualの逆転、受け手の取り違え、 logicのbit化の13種類を出力差で検出しました。コンパイル・実行・正規化がすべて正常終了したものだけを 検出に数え、未対応や異常終了は含めません。この故障注入はX/Zの参照・virtualの検出能力を保証しません。 通常テスト数と成功証跡にも加算しません。

この追加で通常スイートは36件増えて9,443件、生成3,006件、短時間選択は1,693件です。 [ビルド証跡](../coverage/interaction-qualification/20261031-class-method-build.json)に最新上流コミット、 ソースの未変更状態、実行前後のバイナリハッシュ、従来1,657件の入力・結果比較を保存しています。 新しい要求対応付けは登録せず、要求カバレッジの分母と確認率は維持します。 章対の登録は47対から49対へ増えますが、全選択ケースPASSのモデル数は30のままです。 保存実行の増加に伴い、網羅対象は1回の集計内でモデルごとに計算し、各実行で共有するようにしました。 既存35モデルの計画と85保存実行の集計値がすべて同じであることも照合しています。 修正後のツール回帰406件、生成物・保存実行・章対CSV・仕分け台帳・件数・カタログ・要求照合・ 要求カバレッジの整合性検査は成功しました。メタデータは9,443件で新規問題0件（既知395件）です。 これらはローカル検査の結果で、GitHub CheckやNightlyの全件実行とは分けて扱います。

<a id="function-returns-from-loops-and-state-sharing-scope"></a>

### ループからの関数returnと状態の共有範囲

`function_loop_return`は、第12章のfor／while／repeatと、第13章の関数からのreturnを組み合わせます。 同じ関数をインスタンス内とpackage内へ配置し、状態の更新先と共有範囲を確認する第13章×第26章も登録しました。 2章対とも、従来の通常テストによるE分類から有限モデルのM分類へ移しています。

- 幅：1・32・33・64・65・129ビット。状態型：bit／logic。入力値：既知値／X／Z。
- ループ：for／while／repeat。停止位置：先頭／中間／末尾／該当なし。
- 関数の配置：インスタンス内／package内。

全864通りから36件を選び、161ペア・重点3因子120組・必須6件を保持します。 重点群は「幅×状態型×値」36組、「ループ×停止位置×配置」24組、 「状態型×値×停止位置」24組、「ループ×値×停止位置」36組です。 幅1では先頭・中間・末尾が同じ位置になりますが、合法な境界条件として残しています。 未対応による除外はありません。ループは12.7.1・12.7.2・12.7.4、 早期の復帰は12.8・13.4.1、packageの名前の参照は26.3、状態型は6.11.2を根拠にしています。

関数はLSBから順に入力を走査し、`data[i] !== 1'b0`が最初に成立した位置で入力全体を返します。 該当しなければ全幅を走査して代替値を返します。case不等価を使うため、logicのX/Zは停止対象です。 bitへの入力変換でX/Zが0になると、後の既知の1まで走査するか、末尾へ進みます。 各行には既知値の対照3組を入れ、X/Z行は未知値の停止候補と代替値も3組追加します。

走査した回数と`i+1`の総和、停止添字、末尾到達回数、戻り値、各return直後の文が実行された回数を観測します。 単に最終値を合わせるだけでなく、途中の走査を省いた場合や、return後も処理を続ける誤りを区別します。 先頭・中間・末尾はAとBで左右を入れ替え、2インスタンスをA→B→Aの順に呼びます。 インスタンス内の関数はそれぞれの状態を更新し、package関数は共有状態へ3回分を蓄積します。 packageの行では、呼出し元にある同名の変数を識別用の異なる値で初期化し、それらが保持されることも確認します。 両インスタンスとpackageの全カウンタ、呼出し回数、未変更のガード値を毎回表示します。 観測は同じinitialプロセス内で行い、`$write`と`$display`で1行ずつ出力します。

期待値は[生成器の最初の非0位置と算術和のモデル](../generators/interaction_return.py)で計算し、 [独立した逐次走査モデル](../tools/test_interaction_return.py)で全864行を照合しました。 再帰、break／continue、並行呼出し、時間制御、異なる幅の返り値変換は対象外です。

[追加時のkirimasimの保存実行](../coverage/interaction-results/cross37-kirimasim-3a31b060.json)は追加36件すべてPASSで、 161ペア・3因子120組・必須6件すべてを成功で充足しました。 固定版[Icarus 13.0](../coverage/interaction-results/return-20261031-icarus13.json)もX/Zを含む36件が一致しました。 Verilator 5.052の[seed 1](../coverage/interaction-results/return-20261031-verilator5.052-seed1.json)・ [seed 73](../coverage/interaction-results/return-20261031-verilator5.052-seed73.json)は、既知値12件がすべて一致しました。 X/Zの24件は固定Verilatorの確認対象外です。

[故障注入](../coverage/interaction-qualification/20261031-return.json)は実行時のkirimasimを使い、 1ビットの先頭復帰、129ビットlogic Zのpackage内全走査、65ビットlogic Xの中間復帰の正の対照3件が一致しました。 早期returnの欠落、誤った返り値、走査回数・添字重み・呼出し回数・末尾到達回数の欠落や誤り、 別インスタンスの呼出し、return後の実行、呼出し元の同名変数の更新、ガード破壊、 case不等価の論理不等価への変更、logicのbit化の13種類を出力差で検出しました。 コンパイル・実行・正規化がすべて正常終了したものだけを検出に数えています。 故障注入は通常のテスト数や成功証跡には加算しません。

この追加で通常スイートは36件増えて9,479件、生成3,042件、短時間選択は1,729件です。 [ビルド証跡](../coverage/interaction-qualification/20261031-return-build.json)に最新上流コミットと版、 未変更のソース、実行前後のバイナリハッシュ、従来1,693件の入力・結果比較を保存しています。 章対は49対から51対へ増えます。第12章×第13章は全36件、第13章×第26章はpackageの12件を対応付け、 どちらもモデル全体の36件が同一実行でPASSしたことを確認しています。 このモデル追加では要求への新しい対応付けは登録しておらず、要求カバレッジの分母を変更していません。 コミット前に上流mainのGhost全件結果`80f19e33`を取り込み、要求カバレッジ集計を再生成しました。 保存済み証跡による実行確認率77.33%（9,510/12,298）への更新は、このGhost結果によるもので、 新しいクロスモデルの要求対応付けを増やした結果ではありません。 ツール回帰413件、生成物・保存実行・章対CSV・仕分け台帳・件数・カタログ・要求照合・ 要求カバレッジの整合性検査は成功しました。メタデータは9,479件で新規問題0件（既知395件）です。 これらはローカル検査の結果で、GitHub CheckやNightlyの全件実行とは分けて扱います。

<a id="loop-assignment-update-order-and-instance-independence"></a>

### ループ代入の更新順序とインスタンスの独立性

`loop_assignment_order`は、第12章のループから同じ格納先へ複数回書くときの、第10章の代入順序を確認します。 第10章×第25章ではinterface内の静的な変数・固定配列要素への代入と、インスタンス間の独立性も確認します。 2章対とも、既存の境界テストによるE分類から有限モデルのM分類へ移しています。

- 幅：1・32・33・64・65・129ビット。状態型：bit／logic。入力値：既知値／X／Z。
- ループ：for／while／repeat。反復数： 2 ／ 3 ／ 5 回。
- 代入先：スカラ／固定配列の同一要素／固定配列の要素を巡回。
- 代入方式：ブロッキング代入／NBA。格納先の配置：module／interface。

全3,888通りから36件を選び、246ペア・重点3因子111組・必須6件を保持します。 重点群は「幅×状態型×値」36組、「ループ×反復数×代入先」27組、 「反復数×代入先×代入方式」18組、「配置×代入先×代入方式」12組、 「ループ×反復数×代入方式」18組です。未対応による除外はありません。 代入は10.4.1・10.4.2、ループは12.7.1・12.7.2・12.7.4、interface内の宣言は25.3を根拠にしています。

2個のmoduleまたはinterfaceを用意し、同じプロセスからA→B→Aの順にautomaticタスクを呼びます。 各反復は、現在の格納値と型付きマスクのXORを同じ場所へ代入します。 ブロッキング代入では更新後の値を次の反復が読み、NBAでは更新前の値から各右辺を計算して予約します。 NBAが同じ場所に重なると、最後に予約した値になります。 固定配列は非0開始の`[2:4]`とし、同一要素では添字2、巡回では`2+(i%3)`を使います。 5回の巡回では一部の要素へ再度書き込み、単なる別要素への代入だけで済まない条件を作ります。

各反復で、呼出し元、呼出し回数、反復番号、添字、更新前の値、生のマスクと型変換後のマスクを表示します。 マスクの元の変数は各タスクから戻った直後に0へ書き換えます。 タスクのローカルな右辺と添字が消えた後も、予約時の値と静的な格納先を保持する必要があります。 Activeでの観測と1 tick後の観測で、両インスタンスの全要素・呼出し数・代入数・未変更のガード値を確認します。 途中値だけでなく、最後に残った書込みと、別インスタンスへの混入も区別できます。

全行に既知値の背景3組を入れ、X/Z行には未知値を交えたマスクも3組追加します。 マスクは代入先と同じ状態型へ変換してからXORします。 logicのX/ZはXORでXとなり、ブロッキング代入ではその後の反復へ伝播します。 bitではマスクのX/Zが先に0へ変換されます。NBAでは、以前に予約したXが後の右辺の旧値を変えることはありません。

期待値は[生成器の途中更新と格納先ごとの最終予約値のモデル](../generators/interaction_loop_nba.py)で計算し、 [整数の値・未知ビットマスクとFIFOキューを使う独立モデル](../tools/test_interaction_loop_nba.py)で全3,888行を照合しました。 NBAの左辺は静的なスカラまたは固定配列要素で、automatic変数や動的配列要素へのNBAは作りません。 複数プロセスの競合、遅延付きNBA、modport、interface外の手続きからのNBA直接駆動は対象外です。 既存の[内外からのinterface配列へのNBAテスト](../tests/ch10/test_nba_interface_array_element.sv)は維持します。

[追加時のkirimasimの保存実行](../coverage/interaction-results/cross38-kirimasim-95eefebe.json)は追加36件すべてPASSで、 246ペア・3因子111組・必須6件をすべて成功で充足しました。 固定版[Icarus 13.0](../coverage/interaction-results/loop-nba-20261031-icarus13.json)もX/Zを含む36件が一致しました。 Verilator 5.052の[seed 1](../coverage/interaction-results/loop-nba-20261031-verilator5.052-seed1.json)・ [seed 73](../coverage/interaction-results/loop-nba-20261031-verilator5.052-seed73.json)は、既知値12件がすべて一致しました。 X/Zの24件は固定Verilatorの確認対象外です。

[故障注入](../coverage/interaction-qualification/20261031-loop-nba.json)では、1ビットのmodule内スカラNBA、 65ビットlogic Xのinterface内同一要素へのblocking代入、129ビットlogic Zのinterface内巡回NBAを使います。 正の対照3件が一致し、NBAの即時更新、blockingの遅延化、元の格納値との依存の欠落、 最初のマスクの再利用、logicのbit化、添字の固定・逆転、最終反復の欠落、別インスタンスの呼出し、 代入数・呼出し数の欠落、ガード破壊、XORのOR化の13種類を出力差で検出しました。 コンパイル・実行・正規化がすべて正常終了したものだけを検出に数え、通常のテスト数と成功証跡には加算しません。

この追加で通常スイートは36件増えて9,515件、生成3,078件、短時間選択は1,765件です。 [ビルド証跡](../coverage/interaction-qualification/20261031-loop-nba-build.json)に最新上流コミットと版、 未変更のソース、実行前後のバイナリハッシュ、従来1,729件の入力・結果比較を保存しています。 章対は51対から53対へ増えます。第10章×第12章は全36件、第10章×第25章はinterfaceの7件を対応付け、 どちらもモデル全体の36件が同一実行でPASSしたことを確認しています。 要求への新しい対応付けは登録しておらず、要求カバレッジの分母と確認率は維持しています。 ツール回帰420件、生成物・保存実行・章対CSV・仕分け台帳・件数・カタログ・要求照合・ 要求カバレッジの整合性検査は成功しました。メタデータは9,515件で新規問題0件（既知395件）です。 既存37モデルの計画と93保存実行の集計値がすべて同じであることも照合しています。 これらはローカル検査の結果で、GitHub CheckやNightlyの全件実行とは分けて扱います。

<a id="inferred-sensitivity-lists-and-latch-retention"></a>

### 暗黙の感度リストとラッチ保持

`implicit_process_visibility`は、9.2.2.2・9.2.2.3のalways_comb／always_latchについて、 直接の変数読取りと関数内部の読取り、イネーブルの真偽、状態型、module／interfaceの配置を組み合わせます。 新しい章対は第9章×第25章と第13章×第25章で、関数の読取りが暗黙の感度に寄与する第9章×第13章にも対応付けました。

- 幅：1・32・33・64・65・129ビット。状態型：bit／logic。入力値：既知値／X／Z。
- プロセス：always_comb／always_latch。読取り：式に直接記述／引数なしのautomatic関数。
- 配置：module／interface。イネーブル： 0 ／ 1 ／X／Z。
- 無効時の出力：combは0／1を代入、latchは保持。適用しない組合せは作りません。

合法な1,728通りから36件を選び、242ペア・重点3因子96組・必須6件を保持します。 重点群は「幅×状態型×値」36組、「配置×読取り×プロセス」8組、 「プロセス×イネーブル×無効時の出力」12組、「状態型×値×イネーブル」24組、 「読取り×イネーブル×プロセス」16組です。このモデルではcombを全分岐で代入する回路、 latchを無効時に保持する回路に限定し、対応しないidle値を因子領域から外しています。 シミュレータの未対応による除外ではありません。

各インスタンスのdata=0・mask=1・en=1を宣言時に初期化し、最初の1 tick後に出力と評価回数を観測します。 初期値を設定した後に入力を動かさなくても、プロセスは時刻0に一度起動し、XORの結果1を出力する必要があります。 その後は1回に1インスタンスの1変数だけを変更し、1 tick後に両方のen・data・mask・出力・noise・評価回数を表示します。 入力を同じ格納値へ書いた場合や、他インスタンスの変数だけを変えた場合に、余分な評価がないことも区別します。

関数の行では、引数を使わず、そのインスタンスのdataとmaskを内部から読みます。 9.2.2.2.1に従い、これらは関数を呼ばない無効分岐を選んでいる間も暗黙の感度へ含まれます。 観測用カウンタは同じプロセス内だけで書き、同節bの「書かれる式を感度から除外する」規則も確認します。 誤った自己再実行が起きても実行が終わるよう、カウンタの更新を512回で止めます。 正常な刺激列での評価回数は1インスタンスにつき最大37回で、この上限を使い切ることはありません。 noiseはプロセスや関数から読まず、その反転で出力と評価回数が変わらないことを確認します。

既知値の背景3組に加え、X/Z行では未知値のdataとmaskを3組与えます。 bitへ代入したX/Zが0になって前の値と等しい場合には、値の変化として再実行しません。 イネーブルは常にlogicで、0・X・Zはifの偽分岐になります。combは指定した0または1へ更新し、latchは直前の出力を保持します。 無効中にもdataとmaskを変更し、再びen=1へ戻すと最新の値で更新することを確認します。 latchの出力はNBAで代入し、全観測はその完了後に行います。

期待値は[生成器の値変化と感度集合のモデル](../generators/interaction_process.py)で計算し、 [独立したActive／NBAのイベントキューモデル](../tools/test_interaction_process.py)で全1,728行を照合しました。 関数内の遅延、複数の駆動プロセス、動的な添字、データパスのフィードバック、modportは対象外です。

[追加時のkirimasimの保存実行](../coverage/interaction-results/cross39-kirimasim-95eefebe.json)は追加36件すべてPASSで、 242ペア・3因子96組・必須6件をすべて成功で充足しました。 固定版[Icarus 13.0](../coverage/interaction-results/process-20261031-icarus13.json)も36件が一致しました。 固定Verilator 5.052の[seed 1](../coverage/interaction-results/process-20261031-verilator5.052-seed1.json)・ [seed 73](../coverage/interaction-results/process-20261031-verilator5.052-seed73.json)は、既知値入力7件がすべてknownです。 残る29件はX/Zのdataまたはイネーブルを含むため、固定Verilatorの確認対象外です。

代表例は`test_gen_cross_process_1_bit_known_comb_direct_module_zero_zero`です。 外部入力を変える前の先頭行で、期待値`events=1`に対し、固定Verilatorは両seedとも`events=512`を出します。 このカウンタはプロセス内だけで増加するため、時刻0で上限へ達する評価回数の差異を示します。 9.2.2.2.1 bに基づく期待値は維持し、このモデルにVerilatorのoracleを登録していません。

[故障注入](../coverage/interaction-qualification/20261031-process.json)は実行時のkirimasimを使い、 1ビットのmodule内direct comb、129ビットlogic Zのinterface内function latch、 65ビットlogic Xのinterface内function combの正の対照3件が一致しました。 combの既定値の欠落、latchの保持の欠落、未知のイネーブルを真とする誤り、 関数からのdata／mask読取りの欠落、noiseの感度への混入、評価回数の欠落、時刻0の起動の欠落、 別インスタンスへの刺激、logicのbit化、combの既定値の誤り、イネーブルの無視、XORのOR化の13種類を出力差で検出しました。 コンパイル・実行・正規化がすべて正常終了したものだけを検出に数え、通常のテスト数と成功証跡には加算しません。

この追加で通常スイートは36件増えて9,551件、生成3,114件、短時間選択は1,801件です。 [ビルド証跡](../coverage/interaction-qualification/20261031-process-build.json)に最新上流コミットと版、 未変更のソース、実行前後のバイナリハッシュ、従来1,765件の入力・結果比較を保存しています。 第9章×第25章はinterfaceの7件、第9章×第13章は関数の9件、 第13章×第25章はinterface内の関数の4件を対応付け、モデル全体の36件が同一実行でPASSしたことを確認しています。 要求への新しい対応付けは登録しておらず、要求カバレッジの分母と確認率は維持しています。 ツール回帰427件、生成物・保存実行・章対CSV・仕分け台帳・件数・カタログ・要求照合・ 要求カバレッジの整合性検査は成功しました。メタデータは9,551件で新規問題0件（既知395件）です。 既存37モデルの計画と93保存実行の集計値がすべて同じであることも照合しています。 これらはローカル検査の結果で、GitHub CheckやNightlyの全件実行とは分けて扱います。

<a id="package-and-local-declaration-name-lookup-in-generate-hierarchy"></a>

### generate階層でのpackageと局所宣言の名前探索

`generate_scope_lookup`は、第27章のfor/if/case generateに、第26章のpackage名の参照と、 第23章の名前付き階層へのアクセス、第10章の生成要素ごとの連続代入を組み合わせます。 第23章×第27章・第10章×第27章を既存検証のEから、第26章×第27章を候補のCから有限モデルのMへ移しています。

- packageの型幅：1・32・33・64・65・129ビット。状態型：bit／logic。入力値：既知値／X／Z。
- 参照：ワイルドカードimportを使う無修飾名／package名による明示修飾。
- 局所宣言：なし／分岐 0 に同名の型・定数を宣言。入れ子： 1 段／ 2 段。条件付きgenerate：if/case。

全576通りから36件を選び、148ペア・重点3因子68組・必須6件を保持します。 重点群は「幅×状態型×値」36組、「参照×局所宣言×深さ」8組、 「参照×局所宣言×分岐」8組、「参照×深さ×分岐」8組、「状態型×局所宣言×参照」8組です。 未対応による除外はありません。範囲外の階層添字や、名前が衝突する不正な宣言も作りません。 同じ名前の条件付きgenerateブロックは、27.5が許す同一条件文の相互排他的な分岐に限定しています。

packageはWIDTH、識別用定数ORIGIN=5、word_tを定義します。 各workerはgenvar g=0/1から2要素を作り、SELECTが0/1の2インスタンスで分岐の選択を反転します。 局所宣言の行では分岐0だけにWIDTH=packageの幅+1、ORIGIN=9と、bit/logicを逆にしたword_tを置きます。 ワイルドカードimportの無修飾名はその局所宣言を選び、明示修飾は局所宣言があってもpackageの宣言を選びます。 他方の分岐はpackageの宣言を参照するため、同じケース内に隠蔽の有無を比較する対象があります。

各要素は、選択した型で、親インスタンスのsourceと`used_t'(USED_ORIGIN + INDEX)`のXORを連続代入します。 INDEXは27.4の暗黙のgenvar localparamから得る0/1です。 入力の幅はpackageより1ビット大きくし、3組の既知値で上位ビットの保持と切捨てを区別します。 X/Z行には混合未知値を含む3組を追加し、XOR後に選んだ型へ格納するときの2状態変換も確認します。 入力を先にbitへ変換してXORする期待値にはしていません。

1段／2段の名前付き階層パスを使い、両インスタンスの2要素について、 選択分岐KIND、局所宣言の有無LOCAL、genvar定数INDEX、実際に選んだUSED_WIDTH・TYPE_BITS・USED_ORIGINと値を表示します。 LOCALは局所宣言の存在を示し、その宣言が使われたことを意味しません。 明示修飾の行ではLOCAL=1でも、選択結果はpackage側になります。 WIDTH定数の参照結果と`$bits(used_t)`を別々に観測し、型だけが別スコープを選ぶ誤りも検出できます。 各入力の変更後は1 tick待ち、要素間・インスタンス間で値や定数が混入しないことを確認します。

期待値は[生成器の型・定数の選択とビット列変換](../generators/interaction_generate.py)で計算し、 [独立した字句スコープと階層探索・整数の未知ビットマスクのモデル](../tools/test_interaction_generate.py)で全576行を照合しました。 config、defparam、無名generate、動的な階層添字、相対名による兄弟参照、符号付きデータの演算と符号拡張は対象外です。 既存の[上位スコープも探索する相対階層名参照](../tests/ch23/test_generate_upward_scope_name.sv)や [配列要素への連続代入](../tests/ch27/test_generate_assign.sv)は維持しています。

[追加時のkirimasimの保存実行](../coverage/interaction-results/cross40-kirimasim-4b58e29f.json)は追加36件すべてPASSで、 148ペア・3因子68組・必須6件をすべて成功で充足しました。 固定版[Icarus 13.0](../coverage/interaction-results/generate-20261031-icarus13.json)もX/Zを含む36件が一致しました。 Verilator 5.052の[seed 1](../coverage/interaction-results/generate-20261031-verilator5.052-seed1.json)・ [seed 73](../coverage/interaction-results/generate-20261031-verilator5.052-seed73.json)では、既知値12件がすべて一致しました。 X/Zの24件は固定Verilatorの確認対象外です。

[故障注入](../coverage/interaction-qualification/20261031-generate.json)は実行時のkirimasimを使い、 1ビットのimport/隠蔽なし、129ビットlogic Zの入れ子case/import/局所宣言、 65ビットlogic Xの入れ子if/明示修飾/局所宣言の正の対照3件が一致しました。 packageと局所の幅・定数の誤り、genvarの固定、分岐選択からのgenvarの欠落、インスタンスパラメータの誤り、 局所の状態型の誤り、importの隠蔽と明示修飾の無視、入力への追従の欠落、別インスタンスへの刺激、 XORのOR化の13種類を、正常終了後の出力差として検出しました。 型幅やタグを変えるだけでなく、未知値の状態変換も検出の根拠に含めています。 故障注入は通常のテスト数と成功証跡には加算しません。

この追加で通常スイートは36件増えて9,587件、生成3,150件、短時間選択は1,837件です。 [ビルド証跡](../coverage/interaction-qualification/20261031-generate-build.json)に最新上流コミットと版、 未変更のソース、実行前後のバイナリハッシュ、従来1,801件の入力・結果比較を保存しています。 追加3章対は全36件を対応付け、モデル全体が同一実行でPASSしたことを確認しています。 要求への新しい対応付けは登録しておらず、要求カバレッジの分母と確認率は維持しています。 ツール回帰434件、生成物・保存実行・章対CSV・仕分け台帳・件数・カタログ・要求照合・ 要求カバレッジの整合性検査は成功しました。メタデータは9,587件で新規問題0件（既知395件）です。 既存39モデルの計画と101保存実行の集計値がすべて同じであることも照合しています。 これらはローカル検査の結果で、GitHub CheckやNightlyの全件実行とは分けて扱います。

<a id="scopes-of-default-arguments-and-hierarchical-calls"></a>

### デフォルト引数と階層呼出しのスコープ

`default_argument_scope`は、第13章のデフォルト引数の評価に、第23章の階層呼出しと、 第25章のinterface内の関数を組み合わせます。既存の通常テストを残し、第13章×第23章・ 第23章×第25章を既存検証のEから有限モデルのMへ移します。第13章×第25章にも追加します。

- 幅：1・32・33・64・65・129ビット。状態型：bit／logic。入力値：既知値／X／Z。
- 宣言元：module/interface。既定値の式：変数の読取り／副作用を観測する関数呼出し。
- 実引数の指定：全省略、先頭だけ空、dataだけ名前付き、両方を明示的に0指定、両方を逆順の名前付き指定。

全720通りは合法で、36件を選び、159ペア・重点3因子128組・必須6件を保持します。 重点群は「幅×状態型×値」36組、「宣言元×式×指定形式」20組、 「状態型×値×指定形式」30組、「宣言元×指定形式×値」30組、 「式×状態型×値」12組です。未対応による除外はありません。

13.5.3に従い、既定値の式はその引数に既定値を使う呼出しのたびに、サブルーチンの宣言元の スコープで評価します。実引数を明示した場合は、その既定値の式を評価しません。 13.5.1・13.5.4に従い、空の位置引数と名前付き指定で残した引数を区別し、名前による結合も確認します。

型を揃えた2引数の関数pickを、別々のmoduleまたはinterfaceインスタンスA/B/Aの順で呼びます。 各呼出しの直前に、そのインスタンスのsource・mask_sourceを更新し、呼出し元の同名変数には 異なる既知値を置きます。呼出し元にも同名のgetter関数を定義し、その呼出し回数が0のままか観測します。 宣言元の値の読取り、呼出し元の実引数の評価、宣言時の値への固定、別インスタンスの参照を区別できます。

各ケースに3組の既知値を与え、X/Zの行には混合未知値の3組を追加します。 bitへの未知値変換はsourceへの格納時に行い、その後で既定値を評価してXORを計算します。 戻り値だけでは両引数の取り違えがXORで相殺されるため、関数が保存した両方の仮引数も表示します。 呼出し後には両インスタンスの元の変数、関数本体の呼出し回数、data/maskそれぞれのgetter評価回数も確認します。 2個のgetterは互いの入力やカウンタを変更しないため、実引数の評価順序には依存しません。

期待値は[生成器のビット列と既定値選択のモデル](../generators/interaction_default.py)で計算し、 [別の実引数結合表・遅延評価・整数の未知ビットマスクによるモデル](../tools/test_interaction_default.py)で 全720行の出力を照合しました。class・virtual interface・output/inout/ref引数・時間制御・再帰は対象外です。 既存の[省略時だけの評価](../tests/ch13/test_default_argument_only_when_omitted.sv)と [宣言スコープ](../tests/ch13/test_default_argument_declaring_scope.sv)の通常テストは変更していません。

[追加時のkirimasimの保存実行](../coverage/interaction-results/cross41-kirimasim-4b58e29f.json)は追加36件すべてPASSで、 159ペア・3因子128組・必須6件をすべて成功で充足しました。 固定版[Icarus 13.0](../coverage/interaction-results/default-20261031-icarus13.json)もX/Zを含む36件が一致しました。 Verilator 5.052の[seed 1](../coverage/interaction-results/default-20261031-verilator5.052-seed1.json)・ [seed 73](../coverage/interaction-results/default-20261031-verilator5.052-seed73.json)では、既知値12件がすべて一致しました。 X/Zの24件は固定Verilatorの確認対象外です。

[故障注入](../coverage/interaction-qualification/20261031-default.json)では、必須6件の正の対照が一致しました。 呼出し元の値への置換、既定値の変数・関数の取り違え、二重評価、初期値への固定、明示指定時の余計な評価、 明示0の省略化、空引数・名前付き省略の既定値の欠落、名前による結合の取り違え、別インスタンスの呼出し、 本体呼出しの計数漏れ、logic格納のbit化の13種類を、正常終了後の出力差として検出しました。 名前付き実引数の交換はXORの戻り値を変えなくても、保存した仮引数から検出します。 故障注入は通常のテスト数と成功証跡には加算しません。

この追加で通常スイートは36件増えて9,623件、生成3,186件、短時間選択は1,873件です。 [ビルド証跡](../coverage/interaction-qualification/20261031-default-build.json)に最新上流コミットと版、 未変更のソース、実行前後のバイナリハッシュ、従来1,837件の入力・結果比較を保存しています。 第13章×第23章は全36件、第23章×第25章・第13章×第25章はinterfaceの15件を対応付け、 モデル全体が同一実行でPASSしたことを確認しています。要求への新しい対応付けは登録しておらず、 要求カバレッジの分母と確認率は維持しています。 ツール回帰441件、生成物・保存実行・章対CSV・仕分け台帳・件数・カタログ・要求照合・ 要求カバレッジの整合性検査は成功しました。メタデータは9,623件で新規問題0件（既知395件）です。 既存40モデルの計画と105保存実行の集計値がすべて同じであることも照合しています。 これらはローカル検査の結果で、GitHub CheckやNightlyの全件実行とは分けて扱います。

<a id="cross-scope-synchronization-through-event-arguments"></a>

### イベント引数によるスコープ間の同期

`event_task_scope`は、第15章の名前付きイベントに、第13章のinput/ref引数、 第25章のinterface、第26章のpackage、第4・10章のActive/NBAと代入の可視性を組み合わせます。 第13章×第15章を既存検証のEから、第15章×第25/26章を候補のCから、 第4章×第15章を要精査のRから有限モデルのMへ移します。既存の第10章×第15章にも追加します。

- イベントの宣言元：module／interface／package。引数の渡し方：input／ref。
- トリガ経路：直接／宣言元のタスク経由。トリガ：通常の`->`／非ブロッキングの`->>`。
- イベントごとの待機者数：1／2／3。最初のトリガ順：A→B／B→A。待機開始：早い／遅い。

イベントの識別・待機登録・起床領域に作用する因子を選び、数値の幅やX/Zを形式的に掛け合わせていません。 全288通りは合法で、13件を選び、109ペア・重点3因子52組・必須6件を保持します。 重点群は「宣言元×渡し方×トリガ経路」12組、「渡し方×トリガ×待機開始」8組、 「待機者数×順序×待機開始」12組、「トリガ経路×トリガ×順序」8組、 「宣言元×トリガ×待機開始」12組です。未対応による除外はありません。

module/interfaceの別インスタンス、またはpackageにあるA/Bの2イベントを、 別moduleのautomatic待機タスクへ渡します。inputでコピーするイベントのハンドルも、 refを介して読むハンドルも、同じ同期対象を指します。各イベントに最大3個の待機タスクを登録し、 別イベントとの混入や、一部の待機者だけが起床する誤りを、各待機者の回数・時刻・読取値で確認します。 0で初期化した未使用スロットも観測します。待機者ごとに別の配列要素を更新するため、起床順には依存しません。

早い待機者は時刻1に、遅い待機者は時刻6に`@(ev)`を実行します。 イベントの最初のトリガは時刻3・4、次のトリガは時刻8・10です。15.5.2に従い、 遅い待機者は過去のトリガを記憶せず、時刻8・10まで起床しません。 一度復帰したタスクは後のトリガで再実行しません。時刻12から全待機者を呼び直し、 時刻20・22には最初と逆の順でトリガして、再待機と別イベントの独立性を確認します。 対象と異なるnoiseを2回トリガし、全待機者が完了した後にも両イベントを再度トリガします。

各トリガの前に、待機moduleの静的変数stampへ既知値をblockingで書き、 その値に1を足した値のNBAを予約します。その後でイベントをトリガします。 通常トリガでActiveに戻る待機者は旧値を、NBAトリガで戻る待機者は予約済みの更新値を読みます。 15.5.1・4.4.2.2・4.4.2.4・10.4.2の組合せにより、トリガ演算子を取り違えた場合も出力に差が出ます。 NBAの左辺はautomatic変数ではありません。遅延のないNBAトリガだけを使い、payload更新を先に予約します。 表示は一つの駆動プロセスから行い、そのtickのトリガより先、前tickの起床より後に値を確認します。 `#0`やActive内の競合を使って順序を決める方法は採っていません。

期待値は[生成器の起床時刻と値の閉形式](../generators/interaction_event_task.py)で計算し、 [独立した待機者キューとActive/NBA処理のモデル](../tools/test_interaction_event_task.py)で全288行を照合しました。 イベント変数の再結合・比較・nullへの待機、triggered、wait_order、virtual interface、 自動変数のイベントの寿命は対象外です。input/refの再結合時の差を確認したとは扱いません。 [事前照合](../coverage/interaction-qualification/20261031-event-task-preflight.json)では、既存のイベント再結合・マージは 追加時のkirimasimでも未対応でした。第6章×第15章・第7章×第15章の既存の検証は台帳に残しています。

[追加時のkirimasimの保存実行](../coverage/interaction-results/cross42-kirimasim-4b58e29f.json)は追加13件すべてPASSで、 109ペア・3因子52組・必須6件をすべて成功で充足しました。 固定版[Icarus 13.0](../coverage/interaction-results/event-task-20261031-icarus13.json)は13件とも イベント引数を含むタスクをビルドできず、oracleを登録していません。 Verilator 5.052の[seed 1](../coverage/interaction-results/event-task-20261031-verilator5.052-seed1.json)・ [seed 73](../coverage/interaction-results/event-task-20261031-verilator5.052-seed73.json)は、refと通常トリガの3件がすべて一致しました。 inputの7件、refとNBAトリガの3件は、期待した時点で待機者の起床が記録されない差異を両seedで再現しました。 差異の10件はknownとして保存し、Verilatorのoracleを登録せず、期待値と合法なモデル範囲を維持しています。

[故障注入](../coverage/interaction-qualification/20261031-event-task.json)では、必須6件の正の対照が一致しました。 待機の欠落、早い/遅い待機の交換、別インスタンス・noiseへの待機、値・時刻の保存漏れ、 二重計数、複数待機者の格納先の共有、タスクでの実引数の無視、待機者の欠落、別インスタンスのトリガ、 payloadのNBA欠落、NBAイベントの通常化、payloadのNBAのblocking化の15種類を、正常終了後の出力差として検出しました。 故障注入は通常のテスト数と成功証跡には加算しません。

この追加で通常スイートは13件増えて9,636件、生成3,199件、短時間選択は1,886件です。 [ビルド証跡](../coverage/interaction-qualification/20261031-event-task-build.json)に最新上流コミットと版、 未変更のソース、実行前後のバイナリハッシュ、従来1,873件の入力・結果比較を保存しています。 第4/10/13章×第15章は全13件、第15章×第25章はinterfaceの5件、第15章×第26章はpackageの4件を対応付けています。 要求への新しい対応付けは登録しておらず、要求カバレッジの分母と確認率は維持しています。 ツール回帰449件、生成物・保存実行・章対CSV・仕分け台帳・件数・カタログ・要求照合・ 要求カバレッジの整合性検査は成功しました。メタデータは9,636件で新規問題0件（既知395件）です。 既存41モデルの計画と109保存実行の集計値がすべて同じであることも照合しています。 これらはローカル検査の結果で、GitHub CheckやNightlyの全件実行とは分けて扱います。

<a id="continuous-assignment-delays-and-short-pulse-cancellation"></a>

### 連続代入の遅延と短パルスの除去

`continuous_delay_inertial`は、第10章の連続代入の遅延に、第28章のゲート遅延の選択と、 第6章のbit/logicへの格納時の状態変換を組み合わせます。 第10章×第28章を既存検証のEから、第6章×第28章を要精査のRから有限モデルのMへ移します。 既存の[立上り・立下り遅延と短パルス](../tests/ch10/test_continuous_assign_rise_fall_delay.sv)は変更していません。

- 幅：1・2・32・33・64・65・129ビット。幅1はスカラnet、幅2以上はベクタnetを宣言。
- 元変数の型：bit／logic。入力値：既知値／X／Z。右辺の式：直接／ビットごとの反転。
- 遅延指定：1個の5、2個の(7,3)、3個の(7,5,2)。パルス幅：1／10 tick。

全504通りは合法で、63件を選び、141ペア・重点3因子129組・必須7件を保持します。 重点群は「幅×状態型×値」42組、「幅×値×遅延指定」63組、 「遅延指定×パルス幅×式」12組、「状態型×値×式」12組です。 パルス幅を伝播遅延と一致させず、初期整定とその後の観測を分けます。未対応による除外はありません。

28.16のスカラの遅延選択では、0への変化は立下り、1へは立上り、Zへはターンオフ、 Xへは指定した遅延の最小値を使います。2個の指定ではターンオフにも最小値を使います。 一方、10.3.3のベクタ全体への連続代入は、0への変化に立下り、全ビットZへの変化にターンオフ、 それ以外に立上り遅延を使います。各ビットの遅延を別々に適用する期待値にはしていません。 例えば(7,5,2)で0からXへ変わると、スカラは2 tick、2ビット以上のベクタは7 tick後に変化します。 1ビットpacked vectorの分類は、このモデルの対象外です。

各ケースに、全0・全1・交互ビット・反対の交互ビットの既知値のステップを与えます。 次に1または10 tickのパルスを与え、短いパルスが予約の取消しにより除去されることと、 長いパルスの立上り・立下りの時刻を確認します。予約中の全1を別の既知値へ置き換える刺激も入れ、 古い予約が残らず、現在の出力値と新しい要求から遅延を計算し直すことを確認します。 X/Z行には全ビット未知値・既知値との混合・未知値のパルスを追加します。 raw値を元変数へ格納してから反転するため、bitのX/Z→0変換は遅延を選ぶ前に起こります。 元のraw値、格納後のsource、遅延のないrhsも同じ行で観測します。

20 tickの初期整定後、21.2.2の`$strobe`でPostponedに毎tickの値を表示します。 出力の変化回数と最終変化時刻も観測し、余分な短い遷移や更新時刻の誤りを検出します。 すべてのモデル行で、入力変更と予約済み出力更新の時刻が一致しないことを独立モデルで確認しました。 単一ドライバ・整数の遅延・1ns精度に限定し、解決順、丸め、同一時刻の入力/出力の競合を持ち込みません。 net宣言の遅延、強度、複数ドライバ、SDF、min/typ/max、未知値を使う遅延指定は対象外です。 表示と観測用の`$strobe`を理由に、第21章などとの章対を追加することはしていません。

期待値は[生成器の1個の保留更新と毎tickの計算](../generators/interaction_delay.py)で作り、 [独立したイベントヒープ・世代番号による取消し・4状態の符号化](../tools/test_interaction_delay.py)で全504行を照合しました。 スカラのfrom/to表とベクタ全体の分類を分け、2状態変換・反転の順序も独立に計算しています。

[追加時のkirimasimの保存実行](../coverage/interaction-results/cross43-kirimasim-4b58e29f.json)は追加63件すべてPASSで、 141ペア・3因子129組・必須7件をすべて成功で充足しました。 固定版[Icarus 13.0](../coverage/interaction-results/delay-20261031-icarus13.json)は57件が一致し、6件は遷移時刻などが異なりました。 Verilator 5.052の[seed 1](../coverage/interaction-results/delay-20261031-verilator5.052-seed1.json)・ [seed 73](../coverage/interaction-results/delay-20261031-verilator5.052-seed73.json)は、既知値21件のうち17件が一致し、 幅65/129ビットで2・3個の遅延を使う4件はビルドに失敗しました。X/Zの42件は固定Verilatorの対象外です。 [単独再実行のビルド診断](../coverage/interaction-qualification/20261031-delay-verilator-build.json)も保存しています。 保存JSONでは一時ビルドディレクトリのパスだけを伏字化し、結果分類と入力・ランナーの指紋は変更していません。 差異のケースはknownとして保存し、固定版のoracleを登録せず、期待値と合法なモデル範囲を維持しています。

[故障注入](../coverage/interaction-qualification/20261031-delay.json)は実行時のkirimasimを使い、必須7件の正の対照が一致しました。 スカラ最小遅延、ターンオフ指定、立上り/立下り、単一遅延、反転、bit/logic型、元変数の更新、 遅延ドライバの値、短パルスの幅、遷移の二重計数・計数漏れ、時刻、ベクタ幅、トランスポート遅延への置換、 ベクタの立上り遅延の16種類を、正常終了後の出力差として検出しました。 トランスポート遅延の故障は、連続代入を遅延付きNBAのプロセスに置き換え、取り消されない短パルスを検出します。 故障注入は通常のテスト数と成功証跡には加算しません。

この追加で通常スイートは63件増えて9,699件、生成3,262件、短時間選択は1,949件です。 [ビルド証跡](../coverage/interaction-qualification/20261031-delay-build.json)に最新上流コミットと版、 未変更のソース、実行前後のバイナリハッシュ、従来1,886件の入力・結果比較を保存しています。 前回の42モデル分が未コミットだったため、追加前の計画と113保存実行のダイジェストを [照合用の記録](../coverage/interaction-qualification/20261031-delay-prior-digests.json)にも保存しています。 第10章×第28章は全63件、第6章×第28章はbit型へX/Zを格納する28件を対応付けています。 要求への新しい対応付けは登録しておらず、要求カバレッジの分母と確認率は維持しています。 ツール回帰457件、生成物・保存実行・章対CSV・仕分け台帳・件数・カタログ・要求照合・ 要求カバレッジの整合性検査は成功しました。メタデータは9,699件で新規問題0件（既知395件）です。 既存42モデルの計画と113保存実行の集計値がすべて同じであることも照合しています。 これらはローカル検査の結果で、GitHub CheckやNightlyの全件実行とは分けて扱います。

<a id="package-imports-and-wildcard-port-connections"></a>

### packageのimportとワイルドカードポート接続

`port_import_scope`は、第23章のワイルドカード・暗黙の名前付き・明示的なポート接続と、 第26章のpackage名の可視性を組み合わせます。第23章×第26章を既存検証のEから有限モデルのMへ移します。 既存の[package importとワイルドカード接続](../tests/ch23/test_wildcard_port_connection_package_import.sv)は変更していません。

- 幅：1・32・33・64・65・129ビット。最終サンプルの型：bit／logic。入力値：既知値／X／Z。
- import：ワイルドカード/pの明示import。局所宣言：なし／同名のpを宣言。
- 接続：`.*`だけ、`.p`を併用、`.p(p)`を併用、`.p(port_source::p)`を併用、`.p('0)`を併用。

全720通りのうち、明示importと同名の局所宣言を併用する180通りは26.3で不正なため除外します。 残る合法な540通りから39件を選び、158ペア・重点3因子141組・必須6件を保持します。 重点群は「幅×サンプル型×値」36組、「import×局所宣言×接続」15組、 「サンプル型×値×接続」30組、「import×接続×値」30組、「局所宣言×接続×値」30組です。 未対応による除外はありません。すべての接続の型と幅を揃え、ポートと接続線は明示した4状態wireを使います。 bit/logicは整定後に出力をコピーするサンプル変数の型で、接続先を選ぶ規則には影響しません。

23.3.2.4に従い、`.*`だけではwildcard importのpを取り込むための参照になりません。 局所にpがなく、明示importもなければ、子の入力ポートは23.2.2.4の既定値を使います。 `.p`または`.p(p)`を併用すれば名前の参照が生じ、wildcard importからpackageのpを取り込みます。 局所にpがあれば26.3の隠蔽に従ってそれを使い、修飾名を使う接続は局所宣言があってもpackageのpを使います。 `.p('0)`では既定値を使わず、明示した0を接続します。空の実引数の扱いはこのモデルの対象外です。

各親に2個の子を置き、入力の既定値をそれぞれ全0・全1に設定します。 入力をpackageや局所変数へ接続した場合は両方が同じ値になるため、1ビットでも既定値の組と偶然一致しません。 親にも同名のFALLBACK定数を置き、既定値の定数が子の宣言スコープと各インスタンスのパラメータで決まることを確認します。 さらに別の親スコープのguardにはwildcard importと`.*`だけを置き、常に子の既定値を使う対照にします。 DUTでのimportや名前の参照が、guardの可視性へ混入していないことを確認します。

packageのpは、別moduleのwriterが明示importしてタスクから更新します。 この参照もDUTやguardのスコープから独立しています。`.*`だけの親の中に、表示や型の照会のための 無修飾p参照を追加すると検証条件が変わるため、そのような参照を作っていません。 すべてのnetを宣言して`default_nettype none`を使い、暗黙netの生成で接続誤りが隠れないようにしています。 この補助条件だけを理由に、第22章×第23章のクロスへ加算してはいません。

各ケースで全0・全1・交互ビットの既知値を与え、X/Z行にはMSB・中央・LSBに未知値を置く3組を追加します。 局所変数には既知ビットを反転し、X/Zを入れ替えた値を与え、packageと局所の接続先を区別します。 packageの現在値、局所への刺激、各子の入力ポート、親側の出力、最終サンプルと型幅を、1 tickの整定後に観測します。 最終bitサンプルのX/Z→0変換を、4状態ポート上での値の選択と分けて確認します。 競合する複数package、幅変換、位置指定の接続、inout/ref、暗黙netの動作は対象外です。

期待値は[生成器の接続元の選択とサンプル変換](../generators/interaction_import.py)で計算し、 [独立した遅延importのシンボル表とライブ値の結合](../tools/test_interaction_import.py)で全540行を照合しました。

[追加時のkirimasimの保存実行](../coverage/interaction-results/cross44-kirimasim-4b58e29f.json)は追加39件すべてPASSで、 158ペア・3因子141組・必須6件をすべて成功で充足しました。 固定版[Icarus 13.0](../coverage/interaction-results/import-20261031-icarus13.json)は38件が一致しました。 残る129ビットlogic Z・wildcard import・局所宣言なし・`.p`の1件は、pを結合できずビルドに失敗します。 Verilator 5.052の[seed 1](../coverage/interaction-results/import-20261031-verilator5.052-seed1.json)・ [seed 73](../coverage/interaction-results/import-20261031-verilator5.052-seed73.json)は、既知値13件とも期待出力と異なりました。 例えば幅1・wildcard import・局所宣言なし・`.*`では、右の入力ポートが期待1に対して0になります。 このモデルにはVerilatorのoracleを登録していません。X/Zの26件は固定Verilatorの確認対象外です。 差異のケースはknownとして保存し、固定版のoracleを登録せず、期待値と合法なモデル範囲を維持しています。

[故障注入](../coverage/interaction-qualification/20261031-import.json)は実行時のkirimasimを使い、 必須6件と選択された名前付き接続1件の正の対照が一致しました。 `.*`だけのDUTへの強制参照、guardへの明示importの混入、明示importのwildcard化、`.p`・`.p(p)`の欠落、 明示修飾・局所宣言の無視、明示0のpackage値への置換、対になる既定値の同一化、package更新の欠落、 局所への誤った刺激、bit/logicサンプル型の交換、子の出力の反転・切捨て、明示0の1への置換の16種類を、 正常終了後の出力差として検出しました。故障注入は通常のテスト数と成功証跡には加算しません。

この追加で通常スイートは39件増えて9,738件、生成3,301件、短時間選択は1,988件です。 [ビルド証跡](../coverage/interaction-qualification/20261031-import-build.json)に最新上流コミットと版、 未変更のソース、実行前後のバイナリハッシュ、従来1,949件の入力・結果比較を保存しています。 前回分が未コミットだったため、追加前の43モデル・117保存実行のダイジェストを [照合用の記録](../coverage/interaction-qualification/20261031-import-prior-digests.json)にも保存しています。 第23章×第26章は全39件を対応付けています。要求への新しい対応付けは登録しておらず、 要求カバレッジの分母と確認率は維持しています。 ツール回帰465件、生成物・保存実行・章対CSV・仕分け台帳・件数・カタログ・要求照合・ 要求カバレッジの整合性検査は成功しました。メタデータは9,738件で新規問題0件（既知395件）です。 既存43モデルの計画と117保存実行の集計値がすべて同じであることも照合しています。 これらはローカル検査の結果で、GitHub CheckやNightlyの全件実行とは分けて扱います。

<a id="memory-file-io-combining-types-and-ranges"></a>

### 型と範囲を組み合わせたメモリファイル入出力

`typed_memory_file`は、第21章のメモリファイルの書込み・読込みに、第6章の列挙型の数値と 2状態/4状態の変換、第7章の固定配列の範囲を組み合わせます。 第6章×第21章を既存検証のEから有限モデルのMへ移し、既存の第7章×第21章にも追加します。 既存の[列挙型と整数配列の書出し](../tests/ch21/test_writemem_two_state_enum.sv)、 [読込み方向とアドレス指定](../tests/ch21/test_readmemh_directions_and_addresses.sv)は変更していません。

- 幅：1・32・33・64・65・129ビット。元変数の基底型：bit／logic。要素の型：通常のパックベクタ／列挙型。
- 値：既知値／X／Z。ファイル：binary／hex。書込み範囲：全5要素／中央3要素／単一要素。
- 読込み先の宣言方向：昇順／降順。読込み先の型：bit／logic。明示した読込み方向：順方向／逆方向。

全直積は3,456通りです。単一要素では順方向・逆方向の開始/終了が同じなので、576通りの重複を省きます。 残る2,880通りから36件を選び、248ペア・重点3因子82組・必須6件を保持します。 重点群は「幅×元変数の基底型×値」36組、「要素の型×元変数の基底型×値」12組、 「ファイル形式×値×読込み先の型」12組、「要素の型×ファイル形式×書込み範囲」12組、 「宣言方向×読込み方向×書込み範囲」10組です。重複削減であり、不正な条件やツールの未対応を理由とした除外ではありません。

元配列は[2:6]で、書込みには2:6、3:5、4:4を明示します。 読込み先は[10:16]または[16:10]の別配列で、11からの1/3/5要素を明示した方向で更新します。 21.4に従って開始から終了へ進み、宣言方向を理由に順序を変えません。 両端と未選択要素を初期化し、全7要素を表示して範囲外への書込みや読込み漏れを検出します。

列挙型には6.19.4の静的キャストで数値を格納します。このキャストは基底型へ変換し、 列挙子として定義済みかどうかの有効性検査を行いません。名前や宣言順の番号を出力する期待値にはせず、 格納された数値のビット列を21.5.2に従って照合します。元のbit型へのX/Z→0変換は書出し前に、 読込み先のbit型への変換は読込み時に行い、二つの段階を区別します。 hexで既知ビットを失う比較にならないよう、未知値は有効なニブル全体へ配置します。 最上位の1〜3ビットだけのニブルも含め、binaryとhexの両方で元の幅に戻ることを独立に検算しています。 部分ニブルの混合X/Zの書式化、幅・符号変換、動的/連想配列、多次元の並びは対象外です。

既知値は3回の刺激を通して要素番号1〜5を符号化し、1ビットでも全要素の履歴が異なるようにしています。 X/Z行にもこの既知値の対照を残し、未知値で要素順序の誤りが隠れないようにします。 ファイルを書き出した後、元配列の全ビットを異なる既知値に変えます。 読込みが元配列の現在値に追従せず、書出し時の値を復元することを確認します。 同じファイル名を各刺激で再利用するため、21.5の上書きが行われず古い内容が残る誤りも検出できます。

書き出したファイルに加えて、Pythonモデルから作ったリテラルの入力ファイルも別に用意します。 その内容をDUTの元配列から`%b`や`%h`で整形する処理は使っていません。 両ファイルを同じ条件で別々の配列へ読み、仕様から計算した値と照合します。 書込み・読込みが互いに逆の誤りを持つ場合でも、独立入力側で検出するためです。 コメントの中にだけ@が現れる基準入力を使い、コメントを除いたアドレス指定子数が両ファイルとも0か確認します。 固定配列に@ワードを出力しない21.5.3を確認し、実装ごとの空白・改行・コメントの配置は固定しません。 この考え方の他プロジェクト・LSI検証への適用は[実践手順](interaction-verification-method.md)も参照してください。

期待値は[生成器の格納値と添字対応](../generators/interaction_memfile.py)で計算し、 [独立した整数/X/Zマスク・トークン復号・配列対応表](../tools/test_interaction_memfile.py)で全2,880行を照合しました。

[追加時のkirimasimの保存実行](../coverage/interaction-results/cross45-kirimasim-4b58e29f.json)は追加36件すべてPASSで、 248ペア・3因子82組・必須6件をすべて成功で充足しました。 固定版[Icarus 13.0](../coverage/interaction-results/memfile-20261031-icarus13.json)は35件が一致しました。 65ビットbit基底の列挙型・既知値・binary・単一範囲の1件は、コンパイル時の内部アサーションで失敗しました。 Verilator 5.052の[seed 1](../coverage/interaction-results/memfile-20261031-verilator5.052-seed1.json)・ [seed 73](../coverage/interaction-results/memfile-20261031-verilator5.052-seed73.json)は、既知値12件中11件が一致しました。 32ビットlogic基底の列挙型・binary・中央3要素・逆方向読込みの1件は、期待した下位添字の値が0になる差異を再現しました。 X/Zの24件は固定Verilatorの確認対象外です。不一致・ビルド失敗はknownとして保存し、 その固定版のoracleを登録せず、期待値と合法なモデル範囲を維持しています。

[故障注入](../coverage/interaction-qualification/20261031-memfile.json)では、必須6件の正の対照が一致しました。 書込みと読込みの同時逆転、逆方向の無視、元変数・読込み先のbit/logicの交換、列挙型の数値の誤り、 書込み範囲・読込み先のずれ、どちらかの読込みの欠落、古いファイルの残存、元配列への格納漏れ、 幅の切捨て、誤った基数、@ワードの混入、コメント中の@の誤計数、書出し前の元配列の変更の17種類を、 正常終了後の出力差として検出しました。 同時逆転では、往復側のwritten=1が一致したまま、独立入力側が期待canonical=1に対して0になることを確認しました。 この独立入力側での検出を、故障注入スクリプトの成功条件にも含めています。 故障注入は通常のテスト数と成功証跡には加算しません。

この追加で通常スイートは36件増えて9,774件、生成3,337件、短時間選択は2,024件です。 [ビルド証跡](../coverage/interaction-qualification/20261031-memfile-build.json)に最新上流コミットと版、 未変更のソース、実行前後のバイナリハッシュ、従来1,988件の入力・結果比較を保存しています。 第6章×第21章は列挙型の8件、第7章×第21章は全36件を対応付けています。 要求への新しい対応付けは登録しておらず、要求カバレッジの分母と確認率は維持しています。 ツール回帰473件、生成物・保存実行・章対CSV・仕分け台帳・件数・カタログ・要求照合・ 要求カバレッジの整合性検査は成功しました。メタデータは9,774件で新規問題0件（既知395件）です。 既存44モデルの計画と121保存実行の集計値がすべて同じであることも照合しています。 これらはローカル検査の結果で、GitHub CheckやNightlyの全件実行とは分けて扱います。

<a id="program-termination-and-cancellation-of-descendant-processes"></a>

### program終了と子孫プロセスの取消し

`program_descendant_shutdown`は、第24章のprogramの終了に、第9章のfork・待機と 第15章の名前付きイベントを組み合わせます。既存の [自然終了の回帰](../tests/ch24/test_program_end_kills_descendants.sv)と [タスク内の$exitの回帰](../tests/ch24/test_program_exit_in_task.sv)は変更していません。 第9章×第24章は既存検証Eから有限モデルMへ移し、第15章×第24章は要精査RからMへ移しました。

- 終了方法：自然終了／主initialからの`$exit`／automatic task内の`$exit`。
- 対象programのinitial数：1／2。待機方法：遅延／名前付きイベント／条件待ち。
- 子の構成：直接の子／途中の親が先に終わる孫。待機前の進捗：なし／あり。
- forkの合流：join_none／join_any。存続させる別program：1／2。

全288通りは合法で、18件を選んで全因子対109組・重点3因子38組・必須4件を保持します。 重点群は「終了方法×initial数×待機方法」18組、「合流×子の構成×進捗」8組、 「終了方法×initial数×別program数」12組です。幅や状態型は取消しの違いを増やさないため、因子に加えていません。

対象はmodule内に入れたポートなしprogramで、24.3によって一度だけ暗黙にインスタンス化されます。 主initialは時刻4で終わり、追加initialがある場合は時刻6で終わります。 自然終了はすべてのinitialの終端まで子孫を存続させ、最後のinitialが終わった時点で取り消します。 24.7の`$exit`は呼出し元のprogramの他のinitialと子孫も終了させます。 タスク内の呼出しから戻った場合や、その呼出し元が続行した場合を数える観測変数も用意し、両方0を要求します。

forkには、待機する子、時刻5のチェックポイントから時刻7の禁止された書込みへ進む子、 時刻1で終わる短い子を作ります。join_noneは時刻0、join_anyは時刻1の復帰を記録し、 どちらも主initialの終端は時刻4に揃えます。孫の条件では途中の親だけが時刻2で終わり、 残った孫にも元のprogramによる取消しが及ぶことを確認します。 時刻5のチェックポイントが成功するのは「自然終了かつinitialが2個」の場合だけです。 これにより、主initialの終了時刻4で他のinitialが残っているのに子を取り消す誤りも検出できます。

待機する子は開始を記録し、進捗ありでは時刻1にも記録します。 遅延は時刻7/8、イベントと条件は時刻8で解放するため、すべての終了方法で取消し後になります。 同じ待機条件を持つ別programの対照は必ず起床させ、終了対象の書込み回数0と対照の起床回数1を 時刻9で照合します。イベントを発火し忘れたり、待機が働いていなかったりする検査が合格することを防ぎます。 特に第15章×第24章は、同じイベントを待つ二つのprogramのうち終了対象だけを取り消す6件を対応付けています。

別programは時刻12、2個あるときは時刻15まで存続します。2個の場合は時刻13にも観測し、 一方の終了が他方を止めないことを確認します。24.3の暗黙の`$finish`によって、 moduleの時刻20の番兵は実行されず、9.2.3のfinalで時刻12/15と最終状態を表示します。 明示的な`$finish`や`disable`によって検証対象の取消しを代行する処理は使っていません。 finalはmoduleの一つだけにし、複数finalの実行順に期待値を依存させません。 同時刻のActive/Reactiveの競合やNBAの領域差、class/processハンドル、programから呼ぶmoduleタスクは対象外です。

[生成器](../generators/interaction_program.py)は条件式で期待値を計算し、 [独立した所有者付きイベントキュー](../tools/test_interaction_program.py)で全288行を照合しています。 待機イベントを時刻順に処理し、終了したprogramの予定処理を捨て、最後のprogramが終わるまで moduleの観測を継続する構造で、生成器の閉じた式とは分けて実装しています。

[追加時のkirimasimの保存実行](../coverage/interaction-results/cross46-kirimasim-4b58e29f.json)では18件すべてPASSし、 109ペア・3因子38組・必須4件をすべて成功で充足しています。 固定[Icarus 13.0](../coverage/interaction-results/program-20261031-icarus13.json)は18件ともknownです。 自然終了の6件は出力が異なり、`$exit`を使う12件は未定義のシステムタスクとして実行できません。 [補助証跡](../coverage/interaction-qualification/20261031-program.json)には必須4件の完全な診断と出力も保存しています。 自然終了の対照2件では、取り消すべき子の書込みとmoduleの時刻20の番兵が実行される差異を確認しました。 固定Verilator 5.052の[seed 1](../coverage/interaction-results/program-20261031-verilator5.052-seed1.json)・ [seed 73](../coverage/interaction-results/program-20261031-verilator5.052-seed73.json)は、18件ともmodule内のprogram宣言が 未対応でビルドできません。固定版のoracleは登録せず、合法なモデル範囲と期待値を維持しています。 Icarusの一時パスは診断から伏せ、状態と入力ハッシュは維持しています。

[故障注入](../coverage/interaction-qualification/20261031-program.json)は正常対照4件が一致し、 最後のinitial前の取消し、終了の遅延、直接/タスク内の$exitの無視、開始・進捗・チェックポイントの欠落、 3種類の待機で終了前に解放した場合の起床、イベントを発火しない場合の対照の不起床、 途中の親の終了欠落、join_noneのjoin化、join_anyの復帰時刻の誤り、別programの早期/遅延終了、 主initialの完了記録漏れの18種類を、正常終了後の出力差として検出しました。 この件数を通常のテスト数や要求カバレッジへ加算しません。 停止を検証する際の対照の設計は、[他プロジェクト・LSI向けの実践手順](interaction-verification-method.md)にも追記しました。

実行直前に最新上流とビルド版を照合してから、[確認ツール](../tools/qualify_program.py)を次の形で再実行できます。 `--icarus-bin`は任意で、指定すると固定版の必須4件の完全な診断も保存します。 過去の証跡を上書きせず、新しい保存先を使ってください。

```sh
python3 tools/qualify_program.py --kirimasim BIN --commit VERIFIED_COMMIT \
  --icarus-bin ICARUS13_BIN \
  --output coverage/interaction-qualification/NEW-program.json
```

この追加は通常スイート18件増で、合計9,792件・生成3,355件・短時間選択2,042件です。 [ビルド証跡](../coverage/interaction-qualification/20261031-program-build.json)に最新上流と版、 ソースの未変更、実行前後のバイナリ指紋、既存2,024件の入力と結果の不変性を保存しています。 直前45モデルの計画と125保存実行の集計値は、未コミットだった追加分も含め、 [事前の指紋](../coverage/interaction-qualification/20261031-program-prior-digests.json)と照合しています。 要求への新しい対応付けは登録していません。上流から取り込んだGhostの最新実行結果は保持し、 今回の18件を理由として要求カバレッジの分母や確認率を変更していません。 ツール回帰480件、生成物・保存実行・章対CSV・仕分け台帳・件数・カタログ・要求照合・ 要求カバレッジの整合性検査は成功しました。メタデータは9,792件で新規問題0件（既知395件）です。 これらはローカル検査の結果で、GitHub CheckやNightlyの全件実行とは分けて扱います。

<a id="default_nettype-and-port-net-resolution"></a>

### default_nettypeとポートnetの解決

`implicit_port_nettype`は、第22章の`default_nettype`と`resetall`に、 第6章の暗黙のnet宣言・多重ドライバの解決、第23章のポートの型・幅の決定を組み合わせます。 既存の[暗黙ポートnetの回帰](../tests/ch6/test_implicit_port_expression_nets.sv)は変更していません。 第6章×第22章は要精査Rから有限モデルMへ、第22章×第23章は既存検証EからMへ移しました。

- wire /tri/wand/triand/wor/trior を指示するnet型。
- 幅：1・32・33・64・65・129ビット。宣言形式：非ANSI／ANSI。
- vector出力のnet型：省略／明示wire。入力値：0/1のみ／0/1/X/Z。
- 既定値へ戻す方法：`default_nettype wire`／`resetall`。

全576通りは合法です。40件を選び、全因子対156組・重点3因子72組・必須6件を保持します。 重点群は「既定net型×宣言形式×明示wire」「既定net型×入力値×戻し方」 「幅×宣言形式×明示wire」で各24組です。 wireとtri、wandとtriand、worとtriorはそれぞれ同じ解決規則ですが、 指示の字句と宣言規則の確認のため、別の水準として保持しています。 `none`での暗黙宣言、uwireの多重駆動は正例の範囲外です。 tri0/tri1のpull、triregの電荷保持、ドライバの強度差、伝播遅延は別の検証範囲としています。 ツールの未対応を理由に分母を減らしていません。

対象moduleは指示の下で定義し、vectorの出力yだけをnet型省略または明示wireにします。 scalar出力gは常にnet型を省略して、既定型が働く対照にします。 6.10と23.2.2.3に従い、非ANSIの暗黙netとANSIの既定のport kindの両方を確認します。 ANSIではvector出力を明示wireにしても、方向を改めて指定したscalar出力が そのwireやvector幅を誤って継承しないことを、値と`$bits`で照合します。

各出力は等強度の2個の連続代入で駆動します。 wire/triの競合によるXと、wired-AND／ORの0/1による支配、X/Zの扱いを仕様から計算します。 0/1入力では各ビットが4組、X/Zを含む入力では16組のドライバ値の組をすべて通ります。 解決表の刺激はビット位置ごとに位相をずらします。ただし、この刺激だけでは16ビット周期の同値性が残ります。 そこで同一の0/1を両ドライバへ与える8回の刺激を加え、ビット位置1〜129を履歴で一意に識別します。 この刺激はnet型によらず同じ既知値となり、上位ワードを下位ワードで置き換える誤りも区別します。 1件当たりは0/1入力で12回、X/Z入力で24回の刺激ですが、通常のテスト数は40件のままです。 入力は0/1だけでもwireの競合でXが生じるため、40件すべて`fourstate: yes`です。

指示をwireへ戻すか`resetall`を使った後に、別のmoduleを定義します。 このmoduleの出力はnet型を省略し、同じ入力に対してwireの解決結果を要求します。 両moduleのインスタンス化は設定を戻した後に記述します。 後の指示が先に定義したmoduleへ遡って適用されたり、先の指示が後続moduleに残ったりする誤りを区別するためです。 親と子のvector/scalar出力、後続moduleの内外の値、入力・出力の幅を、毎回1時刻待ってから表示します。 指示の違いを、プロセスの実行順や同時刻の読み書き競合と混ぜません。

[生成器](../generators/interaction_nettype.py)は条件分岐で解決値を計算します。 [独立した解決表と整数ビットマスク](../tools/test_interaction_nettype.py)を使い、全576行の期待値、 各ビットのドライバ値の組、6種類×16組の解決結果、129個のビット位置の識別性を照合しています。 同義のnet型の意味上の一致と字句の違い、設定を戻す二つの方法の結果の一致、 0/1入力でも4状態として分類する必要があることも検査しています。

[追加時のkirimasimの保存実行](../coverage/interaction-results/cross47-kirimasim-4b58e29f.json)では40件すべてPASSし、 156ペア・3因子72組・必須6件をすべて成功で充足しています。 固定[Icarus 13.0](../coverage/interaction-results/nettype-20261031-icarus13.json)はwire/triの14件が一致し、 wand/triand/wor/triorの26件はknownとして保存しています。 たとえばANSIでvectorだけを明示wireにしたworの条件では、vectorの値は一致しても、 scalarが期待1に対してXになる差異を確認しました。 長いvectorの後ろにある差異が省略表示で隠れないよう、 [補助証跡](../coverage/interaction-qualification/20261031-nettype.json)に必須6件の最初の不一致行を省略せず保存しています。 固定Verilator 5.052は`fourstate: no`だけを確認する方針のため、今回の対象は0件です。 [ビルド証跡](../coverage/interaction-qualification/20261031-nettype-build.json)に版とseed 1/73の方針、対象判定、 シミュレーションを起動していないことを記録しています。実行していないものをknownやPASSへ加算していません。 26件の期待値と合法な範囲は維持し、Icarusのoracleは一致した14件だけに登録しています。

[故障注入](../coverage/interaction-qualification/20261031-nettype.json)は正常対照6件が一致し、 AND/ORをwireへ変える誤りと相互の交換、明示wireの欠落・強制、二つの設定戻しの欠落、 ドライバの欠落、scalarの入力ビット誤り、64ビットへの切捨て、scalarの幅継承、 元変数の2状態化、後続moduleでの先の定義の再利用、scalarでのvectorのnet型継承、上位ワードの取り違えの19種類を、 正常終了後の出力差として検出しました。故障注入を通常の合格数へ加算しません。 上位ワードの取り違えは解決表の16回を通過した後、位置を識別する刺激のp22で初めて検出しました。 解決表の後の刺激で検出することも、確認ツールの成功条件に含めています。 設定の適用範囲の比較は、[他プロジェクト・LSI向けの実践手順](interaction-verification-method.md)にも追記しました。

実行直前に最新上流とビルド版を照合してから、[確認ツール](../tools/qualify_nettype.py)を再実行できます。 `--icarus-bin`を指定すると固定版の必須6件の不一致行も保存します。過去の証跡は上書きしません。

```sh
python3 tools/qualify_nettype.py --kirimasim BIN --commit VERIFIED_COMMIT \
  --icarus-bin ICARUS13_BIN \
  --output coverage/interaction-qualification/NEW-nettype.json
```

この追加は通常スイート40件増で、合計9,832件・生成3,395件・短時間選択2,082件です。 [ビルド証跡](../coverage/interaction-qualification/20261031-nettype-build.json)に最新上流と版、 ソースの未変更、実行前後のバイナリ指紋、既存2,042件の入力と結果の不変性を保存しています。 直前46モデルの計画と129保存実行の集計値は、未コミットだった追加分も含め、 [事前の指紋](../coverage/interaction-qualification/20261031-nettype-prior-digests.json)と照合しています。 要求への新しい対応付けは登録しておらず、要求カバレッジの分母と確認率を維持しています。 ツール回帰488件、生成物・保存実行・章対CSV・仕分け台帳・件数・カタログ・要求照合・ 要求カバレッジの整合性検査は成功しました。メタデータは9,832件で新規問題0件（既知395件）です。 これらはローカル検査の結果で、GitHub CheckやNightlyの全件実行とは分けて扱います。

<a id="interfaces-created-by-generate-and-modport-connections"></a>

### generateで生成したinterfaceとmodport接続

`generated_interface_binding`は、第27章のloop/if/case generateに、第25章のinterfaceとmodport、 第6章のbit/logicへの格納を組み合わせます。第25章×第27章は追加候補Cから有限モデルMへ、 第6章×第25章は要精査RからMへ移しました。

- 基底幅：1・32・33・64・65・129ビット。生成要素数：1／2／3。
- 条件付きgenerate：if/case。選択先：a／b。ポート接続：interface全体／modport。
- interfaceのペイロード：bit／logic。入力：既知値／X／Z。

全864通りは合法です。36件を選び、全因子対165組・重点3因子74組・必須6件を保持します。 重点群は「基底幅×状態型×入力」36組、「要素数×generate形式×選択先」12組、 「接続形式×generate形式×選択先」8組、「要素数×状態型×入力」18組です。 virtual interface、interface配列のポート渡し、clocking、modportの不正アクセスは対象外です。 未対応を理由に合法な組合せを分母から外していません。

要素iごとに幅W=BASE+iのinterfaceをa・bの2個生成します。実際の幅は最大131ビットです。 27.4のgenvar由来の定数とパラメータによって、各要素の型と接続をエラボレーション時に確定します。 if/caseは同じroute名の二つの分岐から一方だけを生成する、27.5の規則を使います。 選択したinterfaceへwriterとreaderを接続し、非選択側には独立した既知の対照データと負の識別タグを与えます。 moduleのinterfaceポートはinterface全体を受ける形式と、writer/readerの方向を持つmodportを指定する形式を用意します。 不正な方向のアクセスが拒否されるかという負例は、この正例モデルの達成率に含めません。

aを選ぶ分岐は入力をそのまま格納し、bを選ぶ分岐は入力をビット反転してからpayloadへ格納します。 logicでは反転したZがXになり、bitではそのXが0になります。 bitへ変換してから反転すると1になる条件を含め、変換の順序を区別します。 各要素のraw入力、a・bのpayloadとタグ、readerの出力とタグ、三つの実際の幅、生成された分岐の識別値を表示します。 更新は全要素へ行ってから1時刻待ち、生成順や同時刻の実行順に期待値を依存させません。 第25章×第27章は全36件、第6章×第25章は型変換の違いを観測するX/Zの24件を対応付けています。

既知データの11回の履歴で、生成要素とビット位置を符号化します。 これだけでは反転後の選択側と別要素の対照側で同じ履歴になる可能性があるため、 選択側だけに0→1を与える2回の刺激も加えます。反転後は1→0となり、対照側の0→0とは区別できます。 幅129/130/131の3要素では、選択側と対照側を合わせた780個のビット位置の履歴が、 a・bどちらの分岐でもすべて異なることを独立に検算しています。 タグも要素ごと・役割ごとに異なるため、未知値の格納後でもreaderの接続先を識別できます。 各テストは既知値の13回を必ず保持し、X/Zの条件ではさらに3回の刺激を加えます。通常のテスト数は36件です。

[生成器](../generators/interaction_ifgenerate.py)の値・添字の式に対し、 [独立したinterfaceオブジェクトとreaderの参照](../tools/test_interaction_ifgenerate.py)で全864行を照合しています。 独立検算は整数の値/X/Zマスクで入力を作り、生成要素ごとの二つのオブジェクトへ格納してから、 readerが参照するオブジェクトの値と型を観測します。

[追加時のkirimasimの保存実行](../coverage/interaction-results/cross48-kirimasim-4b58e29f.json)では36件すべてPASSし、 165ペア・3因子74組・必須6件をすべて成功で充足しています。 固定[Icarus 13.0](../coverage/interaction-results/ifgenerate-20261101-icarus13.json)は、interfaceポートの宣言を 構文エラーとするため36件ともビルドできず、knownとして保存しています。合法な範囲と期待値は維持しています。 固定Verilator 5.052の[seed 1](../coverage/interaction-results/ifgenerate-20261101-verilator5.052-seed1.json)・ [seed 73](../coverage/interaction-results/ifgenerate-20261101-verilator5.052-seed73.json)は、既知値12件が両方で一致しました。 X/Zの24件は固定Verilatorの確認対象外です。固定版のoracleは両seedで一致した12件だけに登録しています。 別々の実行の部分的な成功を合わせてモデル全体のPASSにはせず、上記のkirimasimの全36件の保存実行で判定しています。

[故障注入](../coverage/interaction-qualification/20261101-ifgenerate.json)は正常対照6件が一致し、 分岐の誤選択、反転の欠落・強制、bit/logicの交換、変換と反転の順序違い、対照側へのreaderの誤接続、 タグの欠落・別要素との共有、対照の破壊、先頭要素の入力の誤参照、生成要素やinterfaceでの幅の上書き、 writer出力の欠落、readerでの64ビットへの切捨てと下位ワードの再利用の18種類を、正常終了後の出力差として検出しました。 この件数は通常の合格数へ加算しません。

実行直前に最新上流とビルド版を照合してから、[確認ツール](../tools/qualify_ifgenerate.py)を再実行できます。 過去の証跡は上書きせず、新しい保存先を使ってください。

```sh
python3 tools/qualify_ifgenerate.py --kirimasim BIN --commit VERIFIED_COMMIT \
  --output coverage/interaction-qualification/NEW-ifgenerate.json
```

この追加は通常スイート36件増で、合計9,868件・生成3,431件・短時間選択2,118件です。 [ビルド証跡](../coverage/interaction-qualification/20261101-ifgenerate-build.json)に最新上流と版、 ソースの未変更、実行前後のバイナリ指紋、既存2,082件の入力と結果の不変性を保存しています。 直前47モデルの計画と131保存実行の集計値は、未コミットだった追加分も含め、 [事前の指紋](../coverage/interaction-qualification/20261101-ifgenerate-prior-digests.json)と照合しています。 要求への新しい対応付けは登録しておらず、要求カバレッジの分母と確認率を維持しています。 ツール回帰496件、生成物・保存実行・章対CSV・仕分け台帳・件数・カタログ・要求照合・ 要求カバレッジの整合性検査は成功しました。メタデータは9,868件で新規問題0件（既知395件）です。 これらはローカル検査の結果で、GitHub CheckやNightlyの全件実行とは分けて扱います。

<a id="program-event-regions-and-nonblocking-assignments"></a>

### programのイベント領域と非ブロッキング代入

`program_reactive_handoff`は、第24章のprogramのReactive/Re-NBAと、第4章のイベント領域、 第10章の非ブロッキング代入、第6章のbit/logicへの格納を組み合わせます。 既存の[program出力とmoduleのNBA連鎖](../tests/ch24/test_program_output_after_module_nba_chain.sv)と [programのReactive領域での観測](../tests/ch24/test_program_reactive_sees_nba.sv)は変更していません。 第4章×第24章は既存検証Eから有限モデルMへ、第10章×第24章と第6章×第24章は要精査RからMへ移しました。

- 幅：1・32・33・64・65・129ビット。sourceの型：bit／logic。入力：既知値／X／Z。
- moduleのNBA連鎖：1／2／3段。source更新：ブロッキング代入／非ブロッキング代入。
- programの出力：連続代入／ブロッキング代入／非ブロッキング代入。出力式：そのまま／ビット反転。

全1,296通りは合法です。36件を選び、全因子対183組・重点3因子84組・必須6件を保持します。 重点群は「幅×source型×入力」36組、「段数×source更新×program出力」18組、 「source更新×program出力×出力式」12組、「program出力×source型×入力」18組です。 自動変数へのNBA、clocking、複数書込みの競合、同時刻の外部刺激は対象外です。 未対応を理由に合法な組合せを分母から外していません。

moduleのsourceが変わると、1〜3段のNBA連鎖を起こします。 各段iは入力と幅で切り詰めた定数i+1のXORを格納し、幅が許す範囲でsourceと中間段の値を区別します。 初期値もsource=0に対する同じ変換で揃え、時刻0の初期化は回数とイベントの観測から外します。 `module_steps`は各段のalwaysがNBAを予約した回数です。書込みの完了数ではありません。 この回数に加えて全段の値を照合し、予定数の予約があっても更新前である場合を区別します。

sourceと同じ式をmodule内でも連続代入し、出力イベント時の最終段の値をprogramより先行する対照として記録します。 これはActiveで起床するため、その時点では最終段が前の刺激の値であることを要求します。 programの出力イベントで起床するmodule側の観測では、同じ時刻でもNBA連鎖完了後の最終段の値と予約回数を要求します。 24.3.1、24.3.2、4.5に従い、moduleのActive/NBAが静定した後のReactive処理と、 そこから再びmoduleのActiveへ戻る境界を確認するためです。

programにはsource変化を待つプロセスも置き、実際のmodule最終段と予約回数を階層参照で採取します。 ブロッキング出力では代入直後に新しい出力値を採取します。 programのNBA出力では、代入文の直後にはまだ旧値を採取し、Re-NBAで更新した後の出力イベントと区別します。 連続代入の場合は同じReactive内でのプロセス順に依存させず、式の計算結果とmodule側の文脈を採取します。 programの内部変数はmoduleから直接参照せず、採取値・予約回数・起動回数を出力ポート経由で観測します。

各刺激は10 ns間隔とし、1 ns後にraw入力、格納後のsource、program出力、全段の値と採取済みの文脈を表示します。 sourceと同じ値を再度書いても、programの起動回数は増えないことを確認します。 16回の既知刺激はビット位置1〜129を識別するデータとその反転を使い、1ビットでも変化が続く対照にします。 X/Zの各刺激の直前には全1を与え、bitへ変換しても少なくとも1ビットが変化するようにします。 bitのsourceへ格納した後にprogramで反転するため、X/Z→0→1となる順序と、 logicのまま反転してXになる順序を区別できます。段内のXORもZをXへ変換することを期待値へ含めています。 第4章×第24章は全36件、第10章×第24章はprogramがNBAで出力する6件、 第6章×第24章はX/Zを格納する24件を対応付けています。

[生成器](../generators/interaction_reactive.py)は刺激ごとの状態と回数を計算します。 [独立した領域別キューと整数の値/X/Zマスク](../tools/test_interaction_reactive.py)で全1,296行を照合しています。 独立モデルはActiveでの評価、NBAの各段更新、Reactiveでの採取、Re-NBAでの出力更新を別のイベントとして処理します。 全選択ケースではActive内の処理順を逆にした場合も同じ観測列になることを確認しています。

[追加時のkirimasimの保存実行](../coverage/interaction-results/cross49-kirimasim-4b58e29f.json)では36件すべてPASSし、 183ペア・3因子84組・必須6件をすべて成功で充足しています。 固定[Icarus 13.0](../coverage/interaction-results/reactive-20261101-icarus13.json)は36件ともknownです。 固定Verilator 5.052の[seed 1](../coverage/interaction-results/reactive-20261101-verilator5.052-seed1.json)・ [seed 73](../coverage/interaction-results/reactive-20261101-verilator5.052-seed73.json)は既知値12件ともknownで、X/Zの24件は確認対象外です。 期待値と合法な範囲は維持し、固定版のoracleは登録していません。 予備実行のJSONは全入力とランナーの指紋が現在と同じであることを照合して保存し、入力ハッシュや日時を書き換えていません。

1ビット・1段の最小対照では、期待した通知時の最終段0に対し、両固定版とも1を表示しました。 Verilatorでは予約回数が期待どおり1でも、通知時の値は旧値の1でした。 [最初の時刻区間の診断](../coverage/interaction-qualification/20261101-reactive-fixed.json)には、 両固定版の通知時の値と、次の時刻のスナップショットでは最終段0となる出力を保存しています。 Icarus 1回、Verilator seed 1/73の計3回で各プロセスが正常終了したことも確認しました。 予約回数と更新後の実データを分けて観測する理由の具体例です。

[故障注入](../coverage/interaction-qualification/20261101-reactive.json)は正常対照6件が一致し、 3種類のprogram処理をmoduleの領域へ移す誤り、blocking/NBAの交換、bit/logicの交換と型変換の迂回、 最終段・変換定数・採取段の誤り、module側の対照式の誤り、各種回数の欠落、出力幅の切捨て、 NBA直後に旧値でなくRHSを採取する誤りの19種類を、正常終了後の出力差として検出しました。 この件数を通常の合格数へ加算しません。

実行直前に最新上流とビルド版を照合してから、[確認ツール](../tools/qualify_reactive.py)を再実行できます。 過去の証跡は上書きせず、新しい保存先を使ってください。

```sh
python3 tools/qualify_reactive.py --kirimasim BIN --commit VERIFIED_COMMIT \
  --output coverage/interaction-qualification/NEW-reactive.json
```

この追加は通常スイート36件増で、合計9,904件・生成3,467件・短時間選択2,154件です。 [ビルド証跡](../coverage/interaction-qualification/20261101-reactive-build.json)に最新上流と版、 ソースの未変更、実行前後のバイナリ指紋、既存2,118件の入力と結果の不変性、固定版の保存方法を記録しています。 直前48モデルの計画と135保存実行の集計値は、未コミットだった追加分も含め、 [事前の指紋](../coverage/interaction-qualification/20261101-reactive-prior-digests.json)と照合しています。 要求への新しい対応付けは登録しておらず、要求カバレッジの分母と確認率を維持しています。 ツール回帰504件、生成物・保存実行・章対CSV・仕分け台帳・件数・カタログ・要求照合・ 要求カバレッジの整合性検査は成功しました。メタデータは9,904件で新規問題0件（既知395件）です。 これらはローカル検査の結果で、GitHub CheckやNightlyの全件実行とは分けて扱います。

<a id="config-parameter-settings-and-generate-structure"></a>

### configのパラメータ設定とgenerateの形状

`configuration_generated_shape`は、第33章のconfigと、第23章のパラメータ指定・defparam・通常階層、 第27章のループgenerate・条件generateを組み合わせます。 既存の[configとdefparamの優先関係](../tests/ch33/test_config_defparam_precedence.sv)は変更していません。 第23章×第33章を既存検証Eから、第27章×第33章を追加候補Cから有限モデルMへ移しました。 Mはモデルの登録を意味し、全件合格を意味しません。kirimasim `9559fb63b20e`では全41件がPASSです（[2026-12-19の保存実行](../coverage/interaction-results/full-20261218-kirimasim-9559fb63.json)）。

- 基準幅：1・32・33・64・65・129ビット。
- 事前指定：既定値のみ／インスタンス指定／defparam／両方。
- config：W/MODEの設定／Wだけのリセット／全パラメータのリセット。
- 設定値：3種類のmode、数値リテラル／config localparam／通常階層の親パラメータ。
- 生成分岐：if／case。設定対象への通常階層：直下／ラッパmodule経由。

全直積2,592行のうち、リセットで使わないmodeとRHSを0/literalに代表させ、 同じ動作を重複して表す1,536行を整理しました。対象は1,056行です。 未対応を理由に合法な組合せを除外していません。 41件で全因子対213組・重点3因子80組・必須6件を保持します。 重点群は「事前指定×config操作×階層」24組、「config操作×mode×if/case」10組、 「config操作×RHS×階層」10組、「基準幅×config操作×if/case」36組です。

configは、通常のmodule階層にあるtargetのパラメータへ適用します。 適用結果のW・N・MODEが、ベクタ幅・生成要素数・if/caseの分岐を決めます。 33.4.3に従い、configの設定値は同じパラメータへのdefparamより優先し、 `#(.W())`はWだけ、`#()`はすべてのパラメータをmodule宣言の既定値へ戻すことを要求します。 設定しないN/TAGについては、既定値・インスタンス指定・defparamの違いも観測します。 兄弟guardは明示パラメータを持ち、targetへのconfig/defparamの影響を受けない対照です。

数値・config localparam・親moduleパラメータには、幅とMODEの異なる値を与えます。 同じPW/PM名の隠蔽があっても、RHSを正しいスコープから解決したか区別できます。 RHSの階層参照は通常の親moduleで完結し、generate/インスタンス配列を経由しません。 generate内部のインスタンスへの直接config指定、セルやライブラリの置換、未知値のパラメータは対象外です。 以前の第27章×第33章候補にあった直接の生成階層への指定は、このモデルでは実施していません。 この章対の登録は「configの結果が生成形状を変える」という今回の観測に基づきます。

各leafは、自分の実際の配列を手続きループで観測します。 期待した要素数の階層名を固定して参照しないため、誤って生成数が変わっても、 不足した階層名によるコンパイルエラーではなく、出力する個数・データ・幅の差として検出できます。 子moduleには実際の幅を数値で返す出力も設け、親側の`$bits`と別に照合します。 if/caseの選択先ごとに、TAGと要素番号のXOR、反転、下位2ビットのXORを行い、 MODEの表示だけが正しくて処理は違う故障も検出します。

13回の既知刺激は、target/guard・要素番号・ビット位置を符号化します。 最大幅はtarget 134ビット・guard 135ビットで、各3要素の807個のビット位置を識別します。 各履歴の反転も元の履歴群と重ならないことを独立に確認しました。 観測時刻は安定したIDで1 nsずらし、targetとguardの同時表示順に依存させません。

[生成器](../generators/interaction_config.py)はパラメータを順に適用して期待文字列を作ります。 [独立モデル](../tools/test_interaction_config.py)はパラメータごとの候補に優先度を付けて値を選び、 インスタンスと子のオブジェクト、整数のビット面から観測を計算します。 全1,056行の一致、整理した1,536行の同値性、選択の網羅、807位置の識別、 if/case・通常階層の違いで定義済み動作が変わらないことを確認しています。

[追加時のkirimasimの保存実行](../coverage/interaction-results/cross50-kirimasim-4b58e29f.json)では、 41件中37件がPASSし、4件が出力差で失敗しました。成功で充足した対象は213ペア中207組、 3因子80組中72組で、必須6件はすべてPASSです。計画上の網羅と実行成功の範囲を分けています。 失敗した4件は、事前指定がdefparamまたは両方で、config操作が全体リセットの場合です。 W・N・MODE・TAGの既定値を期待しましたが、defparamの値が表示されました。 合法な入力と期待値を維持し、失敗を除外していません。

[最小の比較と故障注入](../coverage/interaction-qualification/20261101-config.json)には、 同じパラメータへ`#()`と4個の明示した空括弧を適用する小さな例のソース・出力・終了コードを保存しました。 `#()`とdefparamの併用だけが不一致となり、個別名のリセット、インスタンス指定だけへの全体リセット、 defparamへのWだけのリセットは一致しました。4例とも正常終了しています。 これは外部から観測した差で、実装内部の原因までは特定していません。

同じ[故障注入記録](../coverage/interaction-qualification/20261101-config.json)で正常対照6件は一致しました。 configの無視、対象外の兄弟への誤適用・波及、defparamとの優先順位やRHSスコープの誤り、 単独/全体リセットの混同、事前指定の欠落、生成要素・分岐・幅の誤り、 要素/インスタンス識別の欠落、上位ビットの再利用、対照幅や子の幅報告の誤りの19種類を、 正常終了後の出力差として検出しました。この件数と最小比較を通常スイートの合格数へ加算しません。

固定[Icarus 13.0](../coverage/interaction-results/config-20261101-icarus13.json)は41件とも構文エラーでビルドできません。 固定Verilator 5.052の[seed 1](../coverage/interaction-results/config-20261101-verilator5.052-seed1.json)・ [seed 73](../coverage/interaction-results/config-20261101-verilator5.052-seed73.json)も、 パラメータ付きuse・config localparamの未対応、または設定対象のトップ階層を見つけられないエラーで全41件を拒否しました。 全行は既知値で、両seedとも同じ範囲を実行しています。固定版のoracleは登録せず、knownとして保存しました。 入力とランナーの指紋が最終生成物と一致した予備実行をそのまま保存し、日時や入力ハッシュは書き換えていません。

実行直前に最新上流とビルド版を照合してから、[確認ツール](../tools/qualify_config.py)を再実行できます。 過去の証跡は上書きせず、新しい保存先を使ってください。

```sh
python3 tools/qualify_config.py --kirimasim BIN --commit VERIFIED_COMMIT \
  --output coverage/interaction-qualification/NEW-config.json
```

この追加は通常スイート41件増で、合計9,945件・生成3,508件・短時間選択2,195件です。 [ビルド証跡](../coverage/interaction-qualification/20261101-config-build.json)に最新上流と版、 ソースの未変更、実行前後のバイナリ指紋、既存2,154件の入力と結果の不変性、固定版の保存方法を記録しています。 直前49モデルの計画と139保存実行の集計値は、未コミットだった追加分も含め、 [事前の指紋](../coverage/interaction-qualification/20261101-config-prior-digests.json)と照合しています。 要求への新しい対応付けは登録しておらず、要求カバレッジの分母と確認率を維持しています。

ツール回帰512件、生成物・保存実行・章対CSV・仕分け台帳・件数・カタログ・要求照合・ 要求カバレッジの整合性検査は成功しました。メタデータは9,945件で新規問題0件（既知395件）です。 これらはローカル検査の結果で、GitHub CheckやNightlyの全件実行とは分けて扱います。

<a id="array-connections-and-drive-strength-resolution-in-udps"></a>

### UDPの配列接続と駆動強度の解決

`udp_array_strength`は、第29章の組合せUDPと、第28章のプリミティブの配列接続・駆動強度を組み合わせます。 既存の[UDPの強度と配列](../tests/ch29/test_udp_instance_strength_and_array_range.sv)は変更していません。 第28章×第29章を既存検証Eから有限モデルMへ移しました。全25件をこの章対へ対応付けています。

- 配列の要素数：1・32・33・64・65・129。
- UDP：A AND NOT B／A OR NOT B。入力の順序が変わると結果も変わる2関数です。
- UDPの強度：既定strong／pull／strong0とweak1／weak0とstrong1。
- 別ドライバの強度：weak／pull／strong。
- インスタンス配列の範囲：降順／昇順。添字の端点は3と要素数+2です。
- 出力のパック範囲：降順／昇順。入力B：スカラーの共通接続／ベクタのビット分配。

全1,152行が合法で、未対応を理由に除外していません。 25件で全因子対182組・重点3因子80組・必須6件を保持します。 重点群は「UDP関数×UDPの強度×別ドライバの強度」24組、 「要素数×Bの接続形式×出力のパック範囲」24組、 「インスタンス配列の範囲×出力のパック範囲×Bの接続形式」8組、 「要素数×UDP関数×Bの接続形式」24組です。

入力Aは降順、ベクタのBは昇順のパック配列です。28.3.6と29.8に従い、 スカラーは各インスタンスへ共通に接続し、ベクタはビットの並びに従って分配することを確認します。 インスタンス配列と出力の宣言方向を独立に変え、外部の端子値として同じ定義済み動作になることを要求します。 個別インスタンス名の添字への階層参照や、特定要素だけへの設定は検証していません。 すべての端子を同じように入れ替えても外部動作が同じになる置換は、今回の観測では区別しません。

同じ入力とUDPの強度を持つ配列を2個置き、一方の出力だけへ別ドライバを接続します。 単独出力と競合後の出力を比較し、強度に従った優先・同強度の競合によるX・別ドライバのZによる解放を確認します。 名前なしの単一UDPも置き、AとBの右端ビットの出力を別に観測します。 強度を表示する`%v`には依存せず、競合させた結果の論理値から強度の適用を確認します。

生成器 `interaction_udp@2` では、競合ドライバを `bufif1` の配列にし、入力がZのときに無効にします。§10.3.4の強度付き連続代入はスカラーネットに限られるため、各バッファが出力の1ビットを駆動するようにしました。kirimasim `91df496c` は選択25件と合法1,152行のすべてに一致し、Icarus 13.0は選択1件と合法48行に一致しました。故障注入は対照6件と意図的な誤り19件を判別しました。 [合法行の実行](../coverage/interaction-qualification/udp-strength-all-rows-20261202.json) · [故障注入](../coverage/interaction-qualification/udp-strength-20261202.json)

各行の最初の30回は、位置1〜129を識別する8回の符号と、全0・全1の2回を使います。 ベクタBはAの反転、スカラーBは各関数がAを通す中立値とするため、UDPの単独出力はAと一致します。 10回すべてで別ドライバを0・1・Zに切り替えます。 各ビットでUDPの出力0/1と別ドライバ0/1/Zの全6組を確認し、非対称なstrength0/strength1の違いを観測します。 全0・全1の追加によって、129個の履歴とその反転も互いに異なることを独立に確認しました。

続く16回は、各端子へ0/1/X/Zの全16入力対を与えます。 29.2と29.4に従い、Z入力はXと同じ扱いになり、表に一致しない入力対はXを出力することを要求します。 この16回では別ドライバをZに解放します。未知のUDP出力と既知の別ドライバが競合する 曖昧な強度の範囲は、このモデルの対象外です。逐次UDP、遅延、`%v`も対象外です。 競合で生じるXと4状態の真理値表を観測するため、全25件を4状態テストとして分類しています。

[生成器](../generators/interaction_udp.py)はUDPの入力条件と強度の大小から期待文字列を計算します。 [独立モデル](../tools/test_interaction_udp.py)は、未知入力のBoolean補完の集合、端子オブジェクト、 最も強いドライバの候補集合から観測値を決め、全1,152行を照合します。 全16入力対と競合の6組がすべてのビットで成立すること、位置履歴と反転の識別、 因子対・重点3因子・必須ケースの保持、宣言方向による外部動作の同値性も確認しています。

[追加時のkirimasimの保存実行](../coverage/interaction-results/cross51-kirimasim-4b58e29f.json)では25件すべてPASSし、 182ペア・3因子80組・必須6件をすべて成功で充足しています。 固定[Icarus 13.0](../coverage/interaction-results/udp-20261101-icarus13.json)は、 要素数1・既定強度の必須ケース1件が一致し、24件は明示強度またはUDPの配列に関するビルド時の拒否でknownです。 一致した1件だけへ固定版oracleを登録し、最終生成物で実行し直しました。 Verilatorは2状態テストだけに適用する方針のため、対象0件で実行していません。 期待値と合法な対象範囲は維持しています。

[故障注入](../coverage/interaction-qualification/20261101-udp.json)は正常対照6件が一致し、 0/1の強度交換、UDPの強度指定の欠落、別ドライバの強度・欠落・解放・単独出力への波及、 入力端子の誤接続・片側だけの順序変更・上位ビット切捨て、名前なしUDPの採取ビット・欠落、 AND NOTからANDへの変更、真理値表の行の欠落・未知行への誤った定数出力、 未知値の2状態化、単独配列の誤接続、最後の配列要素の欠落の19種類を、正常終了後の出力差として検出しました。 最後の要素を省く故障は、接続式も合法な幅に縮め、残る出力の未駆動を観測します。 コンパイルエラーや未対応を故障検出へ含めていません。この件数を通常スイートの合格数へ加算しません。

実行直前に最新上流とビルド版を照合してから、[確認ツール](../tools/qualify_udp.py)を再実行できます。 過去の証跡は上書きせず、新しい保存先を使ってください。

```sh
python3 tools/qualify_udp.py --kirimasim BIN --commit VERIFIED_COMMIT \
  --output coverage/interaction-qualification/NEW-udp.json
```

この追加は通常スイート25件増で、合計9,970件・生成3,533件・短時間選択2,220件です。 [ビルド証跡](../coverage/interaction-qualification/20261101-udp-build.json)に最新上流と版、 ソースの未変更、実行前後のバイナリ指紋、既存2,195件の入力と結果の不変性を記録しています。 直前50モデルの計画と143保存実行の集計値は、未コミットだった追加分も含め、 [事前の指紋](../coverage/interaction-qualification/20261101-udp-prior-digests.json)と照合しています。 要求への新しい対応付けは登録しておらず、要求カバレッジの分母と確認率を維持しています。

ツール回帰521件、生成物・保存実行・章対CSV・仕分け台帳・件数・カタログ・要求照合・ 要求カバレッジの整合性検査は成功しました。メタデータは9,970件で新規問題0件（既知395件）です。 これらはローカル検査の結果で、GitHub CheckやNightlyの全件実行とは分けて扱います。

<a id="state-and-input-conversion-of-sequential-udps-created-by-generate"></a>

### generateで生成した逐次UDPの状態と入力変換

`generated_udp_state`は、第29章の逐次UDPと、第27章のgenerate、第6章のbit/logicへの格納を組み合わせます。 既存の[逐次UDPのインスタンス別状態](../tests/ch29/test_sequential_udp_state_per_instance.sv)と [UDPの初期値](../tests/ch29/test_udp_initial_value_is_current_state.sv)は変更していません。 第27章×第29章・第6章×第29章を要精査Rから有限モデルMへ移しました。 第27章×第29章は全36件、第6章×第29章はX/Zを格納する24件を対応付けています。

- 幅： 1 ・ 32 ・ 33 ・ 64 ・ 65 ・ 129 ビット。module側の変換元の型：bit／logic。入力：既知値／X／Z。
- 採取するクロックエッジ：立上り／立下り。生成分岐：if／case。
- 初期値の選択：`(genvar+offset)%3`。offsetは0・1・2で、0／1／初期指定なしの3種類のUDPを選びます。
- targetのクロック：全ビット共通／偶数・奇数ビットを順番に駆動。

全864行が合法で、未対応を理由に除外していません。 36件で全因子対165組・重点3因子68組・必須6件を保持します。 重点群は「幅×source型×入力」36組、「エッジ×クロック形式×生成分岐」8組、 「初期値offset×生成分岐×クロック形式」12組、「source型×入力×クロック形式」12組です。

各生成ビットに、状態を保持するtargetとguardの2個のUDPを置きます。 29.7と29.3.3に従い、targetは選択した0／1／初期指定なし（X）で開始し、guardは次の初期値区分で開始します。 初期値を採取で上書きする前に、全ビットの状態と生成時の選択コードを表示します。 同じプリミティブ定義を使う複数インスタンスでも状態を共有しないことを確認します。

29.6に従い、指定した既知のエッジで0/1のデータを採取します。 入力データだけの変更と、反対側へ戻るクロックエッジでは、表の保持行で現在の状態を維持します。 指定エッジの未知データには一致する行がないため、出力をXにすることを要求します。 すべてのデータ更新とクロックエッジを1 ns離し、同時変更による評価順には依存させません。 未知クロック、同時入力変化、逐次UDPの遅延・駆動強度、プリミティブの配列形式は対象外です。 UDPは各generate要素に個別にインスタンス化しています。

targetの各刺激を2回のクロックに分けます。共通クロックでは両方で全ビットを、 部分駆動では最初に偶数、次に奇数ビットを採取し、途中では非選択ビットが前の状態を保持することを確認します。 幅1で片方の部分集合が空になる場合も、その観測では状態保持を要求します。 10回の既知刺激は、ビット位置1〜129を表す8回の履歴と、全0・全1の対照です。 部分駆動でも2回目の後には全ビットがその刺激を採取済みとなり、各位置を識別できます。

X/Zの3刺激は、それぞれ直前に全ビットへ全1を採取させます。 これによりbitへ変換した未知ビットは0、logicの未知ビットを採取したUDPはXとなり、 どちらも保持していた1と区別できます。型変換はsourceへの格納時に行い、 logicのZは29.2に従ってUDPの入力でXと同じ扱いになることを確認します。 各刺激でraw入力・格納後のsource・実際のクロック・UDPの出力を、エッジ前・採取後・戻りエッジ後に表示します。

guardの入力はsourceのビット反転ですが、targetを検査する間はguardのクロックを動かしません。 guardはデータが何度変わっても、自分の初期状態を保持する対照です。 最後にtargetを全1へ回復してクロックを止め、10回の既知刺激を与えてguardだけを駆動します。 guardが実際に動いて全ビットを採取することと、その間targetが全1を保持することを確認します。 停止した対照が単に動作していないだけの誤合格を防ぎ、クロック接続の取り違えや状態の混同を区別します。 最大129ビットのtarget履歴とguardの反転履歴は、258個すべて異なることを独立に確認しています。

[生成器](../generators/interaction_udpstate.py)は刺激の選択ビットと状態を直接更新して期待文字列を作ります。 [独立モデル](../tools/test_interaction_udpstate.py)は、各UDPのクロック・データ・現在状態を別のオブジェクトへ持たせ、 遷移表を解釈して、データ変更・採取エッジ・戻りエッジを別のイベントとして処理します。 全864行の一致、全1の準備、2個の部分集合による全ビットの採取、258履歴の識別、 guardの保持と後の動作、型変換の順序、if/caseの同値性を確認しています。

[追加時のkirimasimの保存実行](../coverage/interaction-results/cross52-kirimasim-3550d774.json)では36件すべてPASSし、 165ペア・3因子68組・必須6件をすべて成功で充足しています。 固定[Icarus 13.0](../coverage/interaction-results/udpstate-20261101-icarus13.json)も36件すべて一致しました。 固定Verilator 5.052は対象の2件が[seed 1](../coverage/interaction-results/udpstate-20261101-verilator5.052-seed1.json)・ [seed 73](../coverage/interaction-results/udpstate-20261101-verilator5.052-seed73.json)で一致しました。 これら2件は幅1・offset 0・既知入力で、targetとguardの初期値も0/1に定まるケースです。 ほかの34件は、既知入力のケースでも初期状態にXを含む場合があるため、4状態テストとして比較対象外です。 36件へIcarus、両seedが一致した2件だけへVerilatorのoracleを登録し、最終生成物で実行し直しました。 期待値と合法な対象範囲は維持しています。

[故障注入](../coverage/interaction-qualification/20261101-udpstate.json)は、最新`3550d77474f1`で正常対照6件が一致しました。 初期値0の欠落・初期値1の誤り・未初期化の0固定、生成時の選択・UDP種別・guardの初期値区分の誤り、 bit/logicの交換と型変換の迂回、guardの反転の欠落、target/guardのクロック交換・部分駆動の共通化、 採取エッジ・採取値の誤り、データ変更と戻りエッジの保持行の欠落、未知採取での誤った保持、 上位ビットの再利用、guardクロックの欠落、複数出力の同じビットへの接続の21種類を、正常終了後の出力差として検出しました。 この件数を通常スイートの合格数へ加算しません。

実行直前に最新上流とビルド版を照合してから、[確認ツール](../tools/qualify_udpstate.py)を再実行できます。 過去の証跡は上書きせず、新しい保存先を使ってください。

```sh
python3 tools/qualify_udpstate.py --kirimasim BIN --commit VERIFIED_COMMIT \
  --output coverage/interaction-qualification/NEW-udpstate.json
```

この追加は通常スイート36件増で、合計10,006件・生成3,569件・短時間選択2,256件です。 [ビルド証跡](../coverage/interaction-qualification/20261101-udpstate-build.json)に、直前の上流更新を取り込んだ版、 ソースの未変更、実行前後のバイナリ指紋、従来2,220件の入力の不変性、結果分類が改善した18件を保存しています。 クラスメソッドの18件は本体更新によるunsupported→passで、同モデルの残る18件はまだunsupportedです。 既存6件の出力差は残っています。従来51モデルの計画と145保存実行の集計値・ファイルは、 [事前の指紋](../coverage/interaction-qualification/20261101-udpstate-prior-digests.json)と照合し、そのまま保持しています。 要求への新しい対応付けは登録しておらず、要求カバレッジの分母と確認率を維持しています。

ツール回帰530件と整合性検査11項目は成功しました。メタデータは10,006件で新規問題0件（既知395件）です。 これらはローカル検査の結果で、今回の差分のGitHub CheckやNightlyの全件実行とは分けて扱います。

<a id="interface-header-imports-and-package-function-type-conversion"></a>

### interfaceヘッダのimportとpackage関数の型変換

`interface_header_import`は、第25章のinterfaceと、第26章のヘッダimport・再export、 第6章の型変換を組み合わせます。 既存の[interfaceヘッダの型と関数](../tests/ch26/test_package_import_interface_header_function.sv)と [interfaceのヘッダ要素](../tests/ch25/test_interface_declaration_all_header_elements.sv)は変更していません。 第25章×第26章・第6章×第26章を要精査Rから有限モデルMへ移しました。 第25章×第26章は全36件、第6章×第26章はX/Zを渡す24件を対応付けています。

- 基準幅：1・32・33・64・65・129ビット。packageのword_t型：bit／logic。入力：既知値／X／Z。
- 選ぶpackage：A／B。同じ名前のパラメータ・型・関数を、それぞれ異なる幅・タグ・演算で定義します。
- ヘッダimport：wildcard／明示import／再exportを経由。interfaceヘッダ：ANSI／非ANSI。
- targetのパラメータ：既定値／幅だけを縮小／幅を拡張してタグも変更。guardは既定値のままです。

全1,296行が合法で、未対応を理由に除外していません。 36件で全因子対183組・重点3因子78組・必須6件を保持します。 重点群は「基準幅×word_t型×入力」36組、「package×import形式×ヘッダ形式」12組、 「package×パラメータ指定×ヘッダ形式」12組、「import形式×word_t型×入力」18組です。

26.4と25.3に従い、ヘッダでimportした名前を、パラメータの既定値・ポート宣言・interface本体へ渡します。 package Aは基準幅とタグ11、package Bは基準幅+1とタグ23を持ちます。 両方とも入力のraw_t型はlogicベクタ、word_t型は選択したbit/logicベクタです。 Aのencode関数はビット反転、Bは下位2ビットのXORを行います。

再export経路の中継packageでは、BASE・MARK・raw_t・word_t・encodeの5項目を明示importしてからexportします。 26.6では、wildcard importの候補であるだけの名前が、すべて自動で再公開されるわけではありません。 実際に取り込んだ5項目が、元の宣言としてinterfaceへ届く経路を使います。 競合するimport、型パラメータの変更、modport、virtual interface、時間を使うpackageサブルーチンは対象外です。

呼出し側には同名のBASE・MARK・word_t・encodeを別の値や定義で置きます。 interfaceのパラメータ既定値はimport先のBASE/MARKを使い、入力型と関数もpackageの宣言へ結び付くことを要求します。 一方、インスタンス指定の`.W(BASE), .TAG(MARK)`は呼出し側の宣言を使います。 幅だけの指定は`max(1, 基準幅/2)`へ縮小し、タグを既定値のまま保持します。 幅とタグの指定では、呼出し側の基準幅+3と99を使います。 同じinterface定義から作ったguardは、targetの上書きに影響されない対照です。

入力rawは両packageの入力幅より広い基準幅+2ビットとし、入力ポートでの切捨ても観測します。 incomingはlogicのままX/Zを保持し、そこからinterface内のword_t変数typedへの代入と、 package関数encodeへの入力を別々に作ります。 13.5.1と6.11.2に従い、関数の演算前に仮引数のword_t型へ変換することを要求します。 例えばbitの場合、未知入力を0へ変換してから反転すると1になります。 反転してXになった後でbitへ戻す0とは異なります。logicではZを反転・XORするとXになります。

storedは関数の戻り値、echoはstoredを指定幅へ縮小・ゼロ拡張してからタグをXORした値です。 raw・incoming・typed・stored・echoと、それぞれの実際の幅、W/TAGを表示します。 タグのXORで途中の誤りが相殺される場合でも、変換前後と演算後の値を分けて判定できます。 word_tは符号なしベクタで、拡張時に最上位ビットの1/Xを符号拡張しないことも確認します。

既知入力は9回の位置符号と全0・全1の計11回です。 targetとguardには別の符号を与え、最大131ビットのraw入力2系統の262位置と、その反転を含む524履歴を識別します。 X/Zのケースでは、保持する範囲の最下位・最上位・中央と、ポートで捨てる最上位rawビットに1個ずつ未知値を置きます。 最後の刺激では、捨てた未知ビットがincoming以降を汚さないことを要求します。 各更新の1 ns後に1プロセスで両インスタンスを表示し、ゼロ遅延の評価順に依存させません。

[生成器](../generators/interaction_ifimport.py)は文字列の切捨て・型変換・演算・幅変更で期待値を作ります。 [独立モデル](../tools/test_interaction_ifimport.py)は、元のpackage宣言と再公開する参照を持つ名前環境、 呼出し側と各インスタンスの別々のパラメータ環境、整数の値/X/Zマスクと仮引数変換から観測を計算します。 全1,296行の一致、524履歴の識別、スコープの違い、再exportした宣言の参照、 ANSI/非ANSIの同値性、guardの独立性、捨てた未知ビットの影響がないことを確認しています。

[追加時のkirimasimの保存実行](../coverage/interaction-results/cross53-kirimasim-4fb5f6b1.json)では36件すべてPASSし、 183ペア・3因子78組・必須6件をすべて成功で充足しています。 固定[Icarus 13.0](../coverage/interaction-results/ifimport-20261101-icarus13.json)も36件すべて一致しました。 固定Verilator 5.052は対象の既知値12件が[seed 1](../coverage/interaction-results/ifimport-20261101-verilator5.052-seed1.json)・ [seed 73](../coverage/interaction-results/ifimport-20261101-verilator5.052-seed73.json)で一致しました。 X/Zの24件は4状態テストとして比較対象外です。36件へIcarus、両seedが一致した12件へVerilatorのoracleを登録し、 最終生成物で実行し直しました。期待値と合法な対象範囲は維持しています。

[故障注入](../coverage/interaction-qualification/20261101-ifimport.json)は、`4fb5f6b1aec8`で正常対照6件が一致しました。 import・再export・内部型・関数の結合先の誤り、既定値と実引数のスコープの混同、 幅指定の欠落・guardへの波及・入力型への誤適用、仮引数変換の迂回・bit/logicの交換・ポート型の交換、 packageの演算の誤り、符号拡張・64ビットへの切捨て、タグの欠落、両入力の誤った共通接続・上位ビットの再利用の 20種類を、正常終了後の出力差として検出しました。この件数を通常スイートの合格数へ加算しません。 関数呼出しを`~incoming`へ置き換える故障では、既知11回分の55行は一致したまま、 最初の未知入力の56行目で不一致になることを保存しています。既知値だけで変換順序を確認済みとしない具体例です。

実行直前に最新上流とビルド版を照合してから、[確認ツール](../tools/qualify_ifimport.py)を再実行できます。 過去の証跡は上書きせず、新しい保存先を使ってください。

```sh
python3 tools/qualify_ifimport.py --kirimasim BIN --commit VERIFIED_COMMIT \
  --output coverage/interaction-qualification/NEW-ifimport.json
```

この追加は通常スイート36件増で、合計10,042件・生成3,605件・短時間選択2,292件です。 [ビルド証跡](../coverage/interaction-qualification/20261101-ifimport-build.json)に、直前の上流更新へ合わせた版、 ソースの未変更、実行前後のバイナリ指紋、従来2,256件の入力と結果分類の不変性を保存しています。 従来52モデルの計画と149保存実行の集計値・ファイルは、 [事前の指紋](../coverage/interaction-qualification/20261101-ifimport-prior-digests.json)と照合し、そのまま保持しています。 要求への新しい対応付けは登録しておらず、要求カバレッジの分母と確認率を維持しています。

ツール回帰539件と整合性検査11項目は成功しました。メタデータは10,042件で新規問題0件（既知395件）です。 これらはローカル検査の結果で、今回の差分のGitHub CheckやNightlyの全件実行とは分けて扱います。

<a id="mailbox-class-handles-and-updates-through-aliases"></a>

### mailboxのclassハンドルと別名経由の更新

`mailbox_class_alias`は、第8章のオブジェクトハンドルと第15章のmailboxを組み合わせます。 第8章×第15章を追加候補C1から有限モデルMへ移しました。既存の [classハンドルの送受信](../tests/ch15/test_mailbox_class_handle_messages.sv)は保持し、 幅・状態型・読み出し方式・更新時点・容量・nullを組み合わせた検証を追加します。

- 幅：1・32・33・64・65・129ビット。メンバの型：bit／logic。入力：既知値／X／Z。
- mailbox：パケット型を指定/typeless。同じpacket型を送り、型不一致は扱いません。
- 先頭の取得：get／try_get／peek／try_peek。対象を入れた後に呼ぶため、正常な動作では待機しません。
- 送信元経由の更新：取得前／取得後／両方。取得したハンドル経由の更新も全ケースで行います。
- 容量：2／無制限。3番目のメッセージ：別オブジェクト／null。

全3,456通りから36件を選び、全因子対245組・重点3因子92組・必須9件を保持します。 重点群は「幅×状態型×入力」36組、「mailboxの型指定×取得方式×容量」16組、 「取得方式×更新時点×容量」24組、「取得方式×容量×3番目のメッセージ」16組です。 最初の36組を覆うだけでも36行必要なので、このモデルの選択数はその下限に達しています。 全言語の最小テスト数や、他のモデルの最適性を示すものではありません。

15.4.3・15.4.4・8.4・8.12に従い、mailboxへ格納するメッセージはオブジェクトのコピーではなくハンドルです。 異なるタグ11・22・33のオブジェクトa・b・cを用意し、最初にa・bを送ります。 3番目のtry_putは容量2なら0、無制限なら正の値を返します。成功は`> 0`で比較し、 正の戻り値を特定の整数へ固定しません。nullを受け入れた場合も、メッセージ数は1増えます。

取得前後にaのメンバを書き、取得ハンドルrの値と同一性を確認します。rから書いた値もaへ反映する必要があります。 peekはメッセージを残し、getは取り除くため、取得直後のnumと、最後の非ブロッキング読出しによるFIFO順序を別々に観測します。 nullも成功した読出しとして数え、空mailboxの戻り値0と区別します。nullのメンバは参照しません。 空のtry_get／try_peekでは戻り値0とメッセージ数を比較し、出力引数の値が保持されるとの追加仮定は置きません。

独立したguard mailboxにはタグ99の別オブジェクトを入れます。対象を操作している間の保持と、 guardから取り出した後の更新の両方を確認します。初期値が同じままの対照だけでは、格納先の混同や 更新停止を検出できないためです。複数のプロセスによる同時操作、空・満杯でのブロッキング待機、 待機プロセスの選択順、型不一致、継承したハンドルは、このモデルの範囲外です。

既知入力は位置番号の2進符号10回と全0・全1の計12回です。a・b・c・guardの4系統を異なる履歴で駆動し、 最大516ビット位置と、その反転を含む1,032履歴を区別します。X/Zケースでは最下位・最上位・中央の 1ビットずつへ未知値を与え、bitの0変換とlogicの保持を確認します。1ビット幅でも既知の複数回の刺激が オブジェクトや入力の取り違えを区別します。

[生成器](../generators/interaction_mailbox.py)はFIFOの最終並びと更新段階の文字列から期待値を計算します。 [独立モデル](../tools/test_interaction_mailbox.py)は整数の値/X/Zマスク、別々のPacketオブジェクトと 上限を持つキューを操作して観測を求めます。全3,456行の一致、36行の充足と下限、1,032履歴の識別、 nullと空の違い、別名経由の双方向の更新、4状態の型変換を確認しています。

[kirimasim `d0865eb65999`の全体回帰](../coverage/interaction-results/cross54-kirimasim-d0865eb6.json)では、 新規36件はすべてmailbox型未対応です。計画からは除外せず、実行で確認済みの組合せは0として保持します。 固定[Icarus 13.0](../coverage/interaction-results/mailbox-20261101-icarus13.json)も全36件をビルド時に拒否し、knownです。 固定Verilator 5.052は既知値12件中、typedの11件が[seed 1](../coverage/interaction-results/mailbox-20261101-verilator5.052-seed1.json)・ [seed 73](../coverage/interaction-results/mailbox-20261101-verilator5.052-seed73.json)で一致しました。 残るtypelessの1件は型パラメータの既定値を使えずビルド時に拒否し、knownです。 この11件だけへ固定oracleを登録し、最終生成物でも両seedで再実行しました。X/Zの24件は固定Verilatorの比較対象外です。 未対応・knownを成功へ読み替えず、typelessや4状態の分母と規格期待値を維持しています。 [ビルド証跡](../coverage/interaction-qualification/20261101-mailbox-build.json)と [従来の指紋](../coverage/interaction-qualification/20261101-mailbox-prior-digests.json)で、 実行直前の版・バイナリの不変性・従来2,292件の入力と結果区分、従来モデルと保存実行の保持を確認できます。

[故障注入](../coverage/interaction-qualification/20261101-mailbox.json)では、固定Verilator 5.052の既知値・typedの必須6ケースが正常対照として一致しました。 オブジェクトの誤ったコピー、FIFO順序、peek/getの取違え、容量制限、更新漏れ、別mailboxとの混同、 nullの取違え、64ビットへの切捨てなど19種類を、ビルド・実行が正常終了した後の出力差として検出しました。 typelessやX/Zの動作を、この故障注入で実行確認したとは扱いません。補助記録の件数は通常のテスト数へ加算しません。

```sh
python3 tools/qualify_mailbox.py --verilator verilator --seed 1 \
  --output coverage/interaction-qualification/NEW-mailbox.json
```

再確認には[実行ツール](../tools/qualify_mailbox.py)を使い、出力先は新しいファイルを指定します。この追加で通常スイートは36件増えて10,078件、生成3,641件、 短時間選択は54モデル・2,328件です。要求への新しい対応付けは登録せず、要求カバレッジの分母と確認率は維持します。

ツール単体546件と整合性検査11項目は成功しました。メタデータは10,078件で新規問題0件（既知395件）です。 従来53モデル・153保存実行の計画と集計値、従来6,714生成ファイルをそのまま保持しました。 これらはローカル検査の結果で、GitHub CheckやNightlyの全件実行とは区別します。

<a id="rebinding-of-event-variables-and-retention-of-registered-waits"></a>

### イベント変数の再結合と登録済み待機の保持

`event_rebinding`は、第6章のイベント型と第15章の名前付きイベント待機を組み合わせます。 [仕分け台帳](chapter-cross-triage.md)で既存1例を確認していた第6章×第15章を、 有限モデルへ移しました。元の[test_event_rebinding_retains_old_wait](../tests/ch6/test_event_rebinding_retains_old_wait.sv)は維持しています。

因子は、格納場所（module/interface/package）、待機方法（直接/input/ref）、 再結合時点（呼出し前/呼出し後かつ登録前/登録後）、トリガ（blocking/NBA）、 初期の別名経路（直接/中継）、旧・新イベントの通知順（2通り）、主待機者数（1/2/3）です。 合法648通りから27件を選び、全因子対138組・重点3因子69組・必須6件を保持します。 重点群は「格納場所×待機方法×再結合時点」27組、「待機方法×再結合時点×トリガ」18組、 「別名経路×通知順×待機者数」12組、「再結合時点×トリガ×通知順」12組です。 最初の27組を覆うために最低27行が必要で、この有限モデルの選択は下限に達しています。 他のモデルや言語全体の最小テスト数を示すものではありません。

6.17・15.5.5.1では、イベントの代入が共有するのは同期オブジェクトであり、 変数そのものを相互に結び付ける操作ではありません。登録済みの待機先は再結合で変わらず、 後続の待機だけが新しいハンドルを使います。13.5.1・13.5.2と組み合わせると、 inputは呼出し時にハンドルをコピーし、refと直接参照は待機登録時の値を使う違いが現れます。

主待機者は時刻2で呼び出し、時刻4で`@`を登録します。選択するイベントを時刻1/3/5に 再結合するため、規格が順序を定めない同時刻の登録・再結合の競合はありません。 時刻3に再結合した場合だけ、inputが旧オブジェクトを待ち、ref/直接参照が新オブジェクトを待ちます。 時刻5の再結合は、どの方法でも登録済みの旧オブジェクトの待機を変更しません。

時刻6で呼び出す後着待機者は新オブジェクトを待ち、別に保持した旧ハンドルとnoiseには 独立した待機者を置きます。主待機者の未使用スロットも表示し、1件への集約や過剰起床を区別します。 中継ハンドルは時刻7でnoiseへ変え、先にコピーしたハンドルへ変更が伝わらないことを確認します。 noiseを時刻9、旧・新オブジェクトを時刻11/13に通知し、時刻15/17の再通知でも 完了済みの1回待機が再起動しないことを確認します。表示は生成側だけが別tickで行います。

各通知の前にpayloadのNBAを予約し、blockingトリガのActive領域で読む値と、 NBAトリガで起床して読む更新後の値を分けます。スロット別の回数・起床時刻・payloadと、 selected/copy/中継/新ハンドルの同一性を同時に観測します。 全待機完了後の時刻20でselectedだけをnullにし、他のハンドルの保持を確認します。 nullのトリガは合法な操作として含めますが、この時点に未完了の待機者は置いていないため、 誤った通知先を検出する刺激は含めていません。null待機は結果が未定義なので使いません。 `triggered`、`wait_order`、自動イベントの資源回収も、このモデルの範囲外です。

[生成器](../generators/interaction_event_rebind.py)は呼出し時・登録時のどちらで ハンドルを選ぶかと、最初の通知時刻から閉形式で期待値を計算します。 [独立参照モデル](../tools/test_interaction_event_rebind.py)は同期オブジェクトを別々に作り、 タスクフレーム、時刻付きの登録、オブジェクト別待機キューと2領域の通知を順に処理します。 全648行の期待値一致、27行の充足、後着・別名・noise・未使用スロットを照合しました。 13種類の抽象的な誤りに対して選択刺激の観測差があることも確認しています。 これは参照モデル上の感度検査で、SystemVerilogの実行による故障注入の成功ではありません。

実行直前に上流mainを取得・照合し、kirimasim `ddf48e2b0436`をRelease構成でビルドしました。 27件すべての構文・意味解析は成功しますが、[動作実行](../coverage/interaction-results/cross55-kirimasim-ddf48e2b.json)では イベント値の操作が未対応です。[Icarus 13.0](../coverage/interaction-results/event-rebind-20261101-icarus13.json)と Verilator 5.052の[seed 1](../coverage/interaction-results/event-rebind-20261101-verilator5.052-seed1.json)・ [seed 73](../coverage/interaction-results/event-rebind-20261101-verilator5.052-seed73.json)も全27件がビルド失敗でknownです。 固定oracleは追加していません。構文の受理や独立計算の一致を動作実行のPASSへ読み替えず、 合法な因子と規格期待値を維持します。今後対応した版で再実行し、正常対照が動作してから SystemVerilogの故障注入を行います。

[ビルド・解析記録](../coverage/interaction-qualification/20261101-event-rebind-build.json)と [従来入力・記録の保持](../coverage/interaction-qualification/20261101-event-rebind-prior-digests.json)も保存しています。 全体は55モデル・2,355件で、2,170 pass・179 unsupported・既存6 failです。 従来2,328件の入力と結果区分、54モデルの計画、157保存実行の従来モデル集計、6,786生成ファイルを維持しました。 スイート全体は27件増えて10,105件、生成3,668件です。新しい要求対応付けは登録せず、 要求カバレッジの分母・確認率も維持しています。

ローカルのツール単体552件と整合性検査11項目は成功しました。 メタデータ検査は10,105件で新規問題0件・既知395件です。文書内のローカルリンク765件も問題ありません。 これらはローカルの検査結果で、GitHub CheckやNightlyの全件実行とは区別します。

<a id="dpi-copyback-and-nba-capture"></a>

### DPIの書戻しとNBAの値・代入先の確定

`interaction_dpi_nba.py`の`dpi_nba_capture@1`は、第10章×第35章のP1候補を実装します。
固定長配列の静的寿命の要素をDPIの`input`・`output`・`inout int`へ渡し、呼出しの前後でNBAを予約します。
同じ要素／別の要素、幅8・32・65、signed／unsigned、bit／logicを組み合わせた合法144通りから18件を選び、
全因子対81組・重点3因子48組・必須4件を保持します。件数削減は87.5%で、実行時間の削減率とは別です。

DPIの戻り値と復帰直後の全要素で、コピーイン・書戻しとintへの変換を照合します。
NBAの右辺はDPI実引数の要素とpayloadのXORなので、output/inoutを呼出してから予約する場合は書戻し後の値を使います。
その後、元の要素・両添字・payloadを変更し、Postponedと次の時刻で全要素を照合します。
元の値と代入先の取り違え、別要素の破壊を区別するための観測です。実行は単一moduleプロセスに順序付け、
`#0`の待機や別プロセスとの競合を使いません。根拠は§35.6.1・35.6.1.1・35.6.2・10.4.2・10.8とイベント領域の規則です。
outputの初期値は読まず、Cの演算範囲もオーバーフローしない形にします。

固定Verilator 5.052の[seed 1](../coverage/interaction-results/cross56-dpi-nba-verilator5052-seed1.json)と
[seed 73](../coverage/interaction-results/cross56-dpi-nba-verilator5052-seed73.json)は、両方とも14 pass・4 knownです。
65ビットのoutput/inout実引数4件はビルド時の内部エラーで、規格由来の期待値を維持し、oracleを付けません。
残る14件だけに固定版のoracleを登録しました。モデルの追加時は、kirimasimのランナーがCコードを読み込まなかったため、全18件がunsupportedでした。
2026-12-19からはCコードを読み込み、kirimasim `9559fb63b20e`で全18件がPASSです（[保存実行](../coverage/interaction-results/full-20261218-kirimasim-9559fb63.json)）。固定版の部分成功をkirimasimの成功へ合成しません。

[独立検算と故障注入](../coverage/interaction-qualification/dpi-nba.json)では、文字列のビット列と実際のC ABIを使って
全144行を別計算し、期待値と照合しました。正常対照が一致した上で、即時化・遅い値/添字の確定・書戻し欠落・
符号の取り違えの4故障を、ビルド失敗ではなく出力の相違として検出しました。
[最新ビルドと解析の記録](../coverage/interaction-qualification/dpi-nba-build.json)も保存しています。
再確認は固定Verilator 5.052とCコンパイラを指定し、過去の証跡を上書きしない新しい名前で実行します。

```sh
python3 tools/qualify_dpi_nba.py --verilator /path/to/verilator-5.052 --cc cc \
  --output coverage/interaction-qualification/NEW-dpi-nba.json
```

X/Z、open array、動的配列要素へのNBA、CからのSV再入、時間を消費するDPI task、競合する別プロセス、
スカラ変数への書戻しは対象外です。第35章全体やDPIの全境界を検証済みとは扱いません。

<a id="constraint-inheritance-and-failure-retention"></a>

### 継承制約の動的な選択と失敗時の値の保持

`interaction_constraint.py`の`constraint_inheritance@1`は、第8章×第18章のP1候補を実装します。
基底／派生ハンドル、同名制約の置換／別名制約の追加、pure／通常制約、葉のクラス内／extern定義、
成功→失敗→成功／失敗→成功→失敗、幅4・8・33の合法96通りから13件を選びます。
全因子対70組・重点3因子40組・必須4件を保持し、件数は86.46%削減します。実行時間の削減率とは別です。

基底・中間・葉の3階層を使い、基底の`a`の値制約と`b == a + 3`の関係を継承します。
同名の制約を置換する場合は葉の値へ変わり、別名制約を追加する場合は基底の値制約も残ります。
pure制約は中間クラスがクラス内で実装します。externの因子は葉の置換／追加の定義に適用します。
非randのフラグで唯一解と矛盾を切り替え、戻り値・全rand変数を毎回照合します。
初回失敗では番兵値を、成功後の失敗では直前の解を保持し、反対の静的型のハンドルを使う別オブジェクトは毎回成功させます。
不正設計を拒否する負例ではなく、合法な制約の不充足を規格どおり報告する正例です。
乱数列や探索順序に期待値を置きません。根拠は§18.5.1・18.5.2・18.6.1・18.6.3・8.13・8.21です。

固定Verilator 5.052の[seed 1](../coverage/interaction-results/cross57-constraint-verilator5052-seed1.json)と
[seed 73](../coverage/interaction-results/cross57-constraint-verilator5052-seed73.json)は13件すべてPASSです。
固定版のoracleを登録しました。最新kirimasimでは13件すべての構文・意味解析が成功しますが、
`randomize`は未対応です。固定版の成功をkirimasimの成功へ合成しません。
[最新ビルドと解析の記録](../coverage/interaction-qualification/constraint-inheritance-build.json)を保存しています。

[独立検算と故障注入](../coverage/interaction-qualification/constraint-inheritance.json)は、閉形式の期待値とは別に、
制約名ごとのブロックを置換・追加して候補値を列挙し、全96行の解・矛盾・状態遷移を確認します。
置換と追加それぞれの正常対照が一致した上で、置換の喪失・追加制約の欠落・失敗時の値の破壊・
対照との別名化・基底側の制約による解決の5故障を、ビルド失敗ではなく出力差で検出しました。
再確認には固定Verilator 5.052とZ3を使い、既存の証跡を上書きしない新しい名前を指定します。

```sh
python3 tools/qualify_constraint_inheritance.py --verilator /path/to/verilator-5.052 \
  --output coverage/interaction-qualification/NEW-constraint-inheritance.json
```

X/Z、randc、soft、constraint_mode、rand_mode、コールバック、並列実行、乱数列の一致、pureの再抽象化や
中間クラスでのextern実装は対象外です。クラスや制約の全機能を検証済みとは扱いません。

<a id="clocking-inputs-and-assertion-clocks"></a>

### clocking変数とアサーションの評価クロック

`interaction_clockassert.py`の`clocking_assertion_sampling@1`は、第14章×第16章のP1候補を実装します。
幅1・8・33、bit／logic、サンプル用と評価用の各エッジ極性、更新時点（前／同時刻／間）、blocking／NBA、
既定／明示の入力skewの合法288通りから18件を選びます。全因子対109組・重点3因子50組・必須4件を保持し、件数を93.75%削減します。
幅×状態型×更新時点だけで18組あるため、この計画の網羅には最低18行が必要で、今回の選択はその下限と一致します。
実行時間の削減率や、他の因子モデルの最小性を表すものではありません。

§16.5.1では、アサーションが参照するclocking入力のサンプリングを#1stepに限定しています。
既定と明示の#1stepは等価性の対照です。通常のclocking入力では合法な#0や時間skewを、ここで合法な水準として扱いません。
1周期20tickの中で、入力を時刻6・8・10のいずれかに変更し、clockingイベントを8、別クロックの評価を12、報告を14に分離します。
`@(cb)`のclocking変数、別クロック上の同じclocking変数、別クロック上の生信号を三つの単一サイクルassertionで比較します。
両actionでsampled値とReactiveの生信号を別々の領域へ保存し、pass/fail回数と全ビットを後で照合します。
既知の0/全1と相補パターンで正負の対照を作り、別クロックでの誤った再サンプリングやactionの欠落を区別します。
根拠は§16.18・16.5.1・16.9.3・16.14.1・14.13・14.10・14.4です。
この構成ではblocking/NBAの期待値は同じで、両経路の整合性を確認します。ActiveとNBAの間の観測やNBAの値・代入先の確定を保証するモデルではありません。

固定Verilator 5.052の[seed 1](../coverage/interaction-results/cross58-clockassert-verilator5052-seed1.json)と
[seed 73](../coverage/interaction-results/cross58-clockassert-verilator5052-seed73.json)は全18件がPASSです。
新規18件に固定版のoracleを登録しました。最新kirimasimでは全18件の構文・意味解析が成功しますが、並行アサーションの文が未対応です。
[最新ビルドと解析の記録](../coverage/interaction-qualification/clockassert-build.json)を保存し、固定版の成功をkirimasimの成功へ合成しません。

[独立検算と故障注入](../coverage/interaction-qualification/clockassert.json)は、時刻とイベント領域を持つ別の履歴モデルで全288行を照合します。
同時刻更新とクロック間更新の正常対照が一致した上で、別クロックでの再サンプリング、actionでの生信号の取り違え、
clocking assertionのイベントの取り違え、サンプル極性の取り違え、fail actionの欠落の5故障を出力差として検出しました。
ビルド失敗や、不正な非#1step入力をこの検出数へ加算していません。再確認は固定Verilator 5.052を使い、新しい出力名を指定します。

```sh
python3 tools/qualify_clockassert.py --verilator /path/to/verilator-5.052 \
  --output coverage/interaction-qualification/NEW-clockassert.json
```

X/Z、非#1stepの誤用の拒否、出力skew、program、disable iff、時間演算、同時クロック、virtual interfaceは対象外です。
別々のクロック上のassertionを扱い、複数クロックをまたぐ時間演算のpropertyを検証したとは扱いません。

<a id="dpi-open-array-shape-and-copyback"></a>

### DPI open arrayの形状と書戻し

`interaction_dpi_array.py`の`dpi_openarray_shape@1`は、第7章×第35章のP1候補を実装します。
実引数（昇順固定／降順固定／動的配列／キュー）、input／output／inout、初回要素数1・3・5、
正値／正負混在、Cでの数値順の昇順／降順走査、同じサイズ／サイズ変更を組み合わせます。
直積288行から、§7.7で禁止された動的配列・キューのopen output 48行と、意味を持たない固定配列のresize 72行を除きます。
合法168行から30件を選び、全因子対100組・重点3因子72組・必須4件を保持します。件数は82.14%削減します。
実引数×方向×要素数の合法30組だけで最低30行が必要なため、この計画の選択はその下限と一致します。
実行時間の削減率や、章全体の網羅率ではありません。ツール未対応を理由に合法行を除いていません。

各テストは同じimportを2回呼び出し、呼出しごとに全要素を再設定します。
固定配列は負の開始添字を持つ昇順範囲か、0以外で終わる降順範囲を使います。
動的配列・キューのresizeは1→3、3→5、5→2で、拡大と縮小後の各呼出しの形状を照合します。
Cは`svLeft`／`svRight`／`svLow`／`svHigh`／`svIncrement`／`svSize`／`svDimensions`を報告し、
元のSV添字を使って要素ポインタを一つずつ取得します。全体が連続配置であるとは仮定しません。
全要素の前後の値と走査順に依存するチェックサム、SV復帰後の全要素、別のguard配列を照合します。
inputでは変更せず、outputでは初期値を読まずに全要素を設定し、inoutでは入力値と実添字を使って更新します。
根拠は§7.7・35.5.6.1・35.6.1.1・H.7.6・H.12.2・H.12.4・20.7です。

固定Verilator 5.052の[seed 1](../coverage/interaction-results/cross59-dpi-array-verilator5052-seed1.json)と
[seed 73](../coverage/interaction-results/cross59-dpi-array-verilator5052-seed73.json)は、それぞれ固定配列18件がPASSです。
この18件だけに固定版のoracleを登録しました。動的配列・キュー12件は、DPI open array実引数未対応のビルド時内部エラーで、
specの期待値を保持します。ビルド失敗を動作確認や負例の合格へ読み替えません。

2026-12-19から、kirimasimのランナーはCコードを読み込みます。kirimasim `9559fb63b20e`では固定配列の18件がPASSです。動的配列・キューの12件は、
kirimasimが固定のunpacked領域を持つ実引数だけを受け付けるため未対応です（[保存実行](../coverage/interaction-results/full-20261218-kirimasim-9559fb63.json)）。
モデルの追加時は、ランナーがCコードを読み込まなかったため、kirimasim `f2d9a1136576`で全30件を実行前にunsupportedとしていました。
[別途の解析結果](../coverage/interaction-qualification/dpi-array-build.json)は24件が成功し、キュー6件は引数の型照合で拒否されました。
この6件も§7.7の合法な正例として維持します。当時のランナーの結果には、この解析エラーは現れていません。
解析成功24件をDPI実行の成功として数えません。

[独立検算と故障注入](../coverage/interaction-qualification/dpi-array.json)では、別の明示的な刺激表から全168行の期待値を照合し、
実際のCヘルパーをテスト専用ABIスタブへ接続して全168行を2種類のoutput初期値で実行しました。
要素間にcanaryを置いた配置で、全体ポインタの仮定や範囲外の書込みを避けることを確認します。
これはCコードと期待値の補助検算で、シミュレータの動的配列・キューの受渡しや書戻しを確認した結果ではありません。
固定Verilator上では正常対照1件が一致し、範囲の取り違え・走査方向の反転・SV書戻しの欠落・入力符号の欠落・
2回目の呼出しに古いphaseを使う5故障を、ビルド失敗ではなく出力差で検出しました。

2026-11-12に、`svIncrement`の期待値を直しました。20.7は、キューと動的配列の次元の`$increment`を常に-1とし、H.12.2はCの問い合わせに同じ意味を与えます。左右の境界を比べる規則は、固定長の次元のものです。
モデルはこの規則を1要素の動的配列・キューにも当てはめ、1を期待していました。期待値の文字列が変わったのは、168行のうち32行、選択済み30件のうち4件です。合法な行、選択、デザインは変わらないので、モデルはversion 1のままです。
独立検算も同じ点を直し、ABIスタブは実引数の大きさが変わるものかどうかを受け取るようにしました。[新しい記録](../coverage/interaction-qualification/dpi-array-20261112.json)は、全168行、正常対照、5故障を改めて記録します。生成器と検算は20.7の同じ読み方から直したので、両者の一致はその読み方の確認にはなりません。
[合法な行をすべて1回実行しました](../coverage/interaction-qualification/dpi-array-all-rows-20261112.json)。Verilator 5.052は固定配列の72行が一致し、動的配列・キューの96行をビルドできません。kirimasimはCコードを読み込めず、Icarus Verilog 13.0にはDPIがありません。期待値が変わった行を実行できるシミュレータは、この三つにはありません。
選択済み30件は、[Icarus Verilog 13.0](../coverage/interaction-results/dpi-array-20261112-icarus13.json)（30 known）と、Verilator 5.052の[seed 1](../coverage/interaction-results/dpi-array-20261112-verilator5052-seed1.json)・[seed 73](../coverage/interaction-results/dpi-array-20261112-verilator5052-seed73.json)（どちらも18 pass・12 known）で再実行しました。結果はこれまでと同じです。`generators/oracles.txt`は変わっていません。

```sh
python3 tools/qualify_dpi_array.py --verilator /path/to/verilator-5.052 \
  --output coverage/interaction-qualification/NEW-dpi-array.json
```

X/Z、空配列、多次元、sized formal、ref、要素のポインタ・ハンドルの持越し、Cからの再入は対象外です。
sized formalへの実引数には§35.5.6の実装依存の制限があるため、このモデルはopen formalに限定します。
登録済みP1候補はすべて有限モデルへ移りましたが、P2/P3候補と未精査の章対は残り、全章対の検証完了を意味しません。

<a id="class-array-storage-and-shared-elements"></a>

### クラスの浅いコピーと配列領域・要素ハンドル

`interaction_class_array.py`の`class_array_shallow_copy@1`は、第7章×第8章のP2候補を実装します。
固定配列／動的配列／キュー、幅1・8・33、初回長1・3、先頭／末尾、浅いコピー／ハンドル代入、
元／コピーからの変更、要素置換／サイズ変更を組み合わせます。
直積288行から意味を持たない固定配列のresize 48行を除き、合法240行から18件を選びます。
全因子対108組・重点3因子60組・必須4件を保持し、件数を92.5%削減します。
コンテナ×幅×コピー方式だけで18組あるため、この計画の選択は必要行数の下限と一致します。
実行時間の削減率や、クラス・配列の全機能の網羅率ではありません。未対応を理由に合法行を除いていません。

§8.12の浅いコピーは新しいholderを作り、配列変数の要素格納領域を独立させます。
要素がクラスハンドルの場合、そのハンドルが指すオブジェクトは共有します。通常のハンドル代入はholder自体を共有する対照です。
各holderにbitベクタ配列と同じ形状のハンドル配列を持たせ、次の四つの時点を順序付けて観測します。
コピー直後、共有する要素オブジェクトの更新後、片方の配列の要素置換またはサイズ変更後、保存済みハンドルからの再更新後です。
全要素のビット列・null・参照先の値、holderと要素の同一性、別のguardを照合します。
浅いコピーでコンストラクタを再実行しないことを、holderのコンストラクタ呼出し回数が2のままであることと、コピーされたstampでも確認します。

動的配列は`new[size](old)`、キューはpush_back／pop_backで1→3または3→1へ変更します。
動的配列では追加要素の既定値0／null、キューでは明示的に追加した0／nullを照合します。
接頭部の保持、他方の浅いコピーのサイズと値の保持、縮小や置換後の保存ハンドルの存続も確認します。
初回長1の先頭／末尾は等価な対照です。根拠は§8.12・8.8・7.6・7.5.1・7.10.2.5・7.10.2.7です。

固定Verilator 5.052の[seed 1](../coverage/interaction-results/cross60-class-array-verilator5052-seed1.json)と
[seed 73](../coverage/interaction-results/cross60-class-array-verilator5052-seed73.json)は全18件がPASSで、この18件に固定版のoracleを登録しました。
最新kirimasimでは全18件の解析が成功し、固定配列6件がPASSです。動的配列・キュー12件は配列プロパティの操作が未対応です。
[最新ビルド・解析・実行の記録](../coverage/interaction-qualification/class-array-build.json)を保存しています。
固定版の成功や解析成功をkirimasimの実行成功へ加算しません。

[独立検算と故障注入](../coverage/interaction-qualification/class-array.json)では、別のPythonオブジェクトグラフで全240行を照合しました。
生成側の時点ごとの閉形式と、独立側の実際のオブジェクト同一性・リスト・コピー操作を比較します。
固定配列とサイズ変更の正常対照2件が一致し、浅いコピーの別名化・要素オブジェクトの過剰な複製・ベクタ要素のコピー欠落・
コンストラクタの再実行・書込み添字の誤り・サイズ変更の他holderへの波及の6故障を出力差で検出しました。
ビルド失敗を故障検出へ加算していません。再確認では固定Verilator 5.052と新しい出力名を指定します。

```sh
python3 tools/qualify_class_array.py --verilator /path/to/verilator-5.052 \
  --output coverage/interaction-qualification/NEW-class-array.json
```

X/Z、空配列、継承・基底ハンドル経由、rand状態、covergroup、ref、並行実行は対象外です。
独自のdeep copyメソッドやUVMのコピー実装を検証したとは扱いません。

<a id="resolved-strength-formatting"></a>

### 解決済み駆動強度と表示・文字列整形

`interaction_strengthfmt.py`の`resolved_strength_format@1`は、第21章×第28章のP2候補を実装します。
net型wire／tri0／tri1、5種類のドライバ強度対、更新順AB／BA、display／sformatf／swrite、通常／反転の極性を組み合わせます。
合法180通りから31件を選び、全因子対87組・重点3因子78組・必須4件を保持します。選択件数を82.78%削減しました。
固定Icarus Verilog 13.0の[保存実行](../coverage/interaction-results/cross61-strength-format-icarus13.json)は全31件がPASSで、この31件にoracleを登録しました。

各連続代入は0と1に同じ単一強度を使い、強度対は同じweak／pull／strong、または片方がstrongでもう片方がweakです。
既知の0/1とZを順に与え、等しい最大強度での0/1競合からXを作ります。曖昧な駆動強度を与えるモデルではありません。
wireの全解放時のHiZ、tri0/tri1のpull既定値、強いドライバの優先、同強度の競合を照合します。
最初の全解放、4組の0/1入力について片側更新後と両側更新後、2段階の解放の計11時点を観測します。
各書込みと観測は1tick離し、連続代入が解決してから読みます。極性反転と更新順により、同じ最終値へ至る途中の値も変わります。

同じscalar netを`$display`、`$sformatf`または`$swrite`の`%v`へ直接渡し、値・駆動入力・強度文字列を別々に照合します。
string APIはpoisonで初期化した変数へ毎回上書きし、`%s`で出力します。独立したsupply0／supply1のSu0／Su1も同時に確認します。
根拠は§21.2.1.4・21.3.3・28.12.1・28.15.1・6.6.5・10.3.4です。
We／Pu／Stの既知値・XとHiZを扱い、L/H、強度範囲の数字表示、trireg、wired logic、ベクタ、遅延付きゲート、ファイル出力は対象外です。
変数を介した強度伝達は正例の対象外で、故障注入では誤った変数渡しを検出できるかを確認します。未対応を理由に合法行を除いていません。

追加時点のkirimasim `f2d9a1136576`では解析は成功し、実行は`%v`未対応でした。[追加時点の記録](../coverage/interaction-qualification/strength-format-build.json)を保持しています。
今回のkirimasim `80859f34f0aa`の[全クロス保存実行](../coverage/interaction-results/cross62-kirimasim-80859f34.json)では、同じ入力ハッシュの全31件がPASSしました。
解析や固定版の成功をkirimasimの実行成功へ加算しません。

[独立検算と故障注入](../coverage/interaction-qualification/strength-format.json)では、別の駆動寄与表と優先順位の真理値表で全180行を照合しました。
3種類のAPIの正常対照が一致し、駆動強度の無視・ドライバ強度の入替え・netの変数への取り違え・format指定の誤り・
古い文字列の再利用の5故障を出力差で検出しました。ビルド失敗を検出数へ加算していません。
再確認時は13.0のバイナリディレクトリと新しい出力名を明示します。保存JSONは実際の版表記を保持します。

```sh
python3 tools/qualify_strength_format.py --iverilog-bin /path/to/icarus-13.0/bin \
  --output coverage/interaction-qualification/NEW-strength-format.json
```

<a id="class-virtual-interface-rebinding"></a>

### クラス内virtual interfaceの再結合と保存参照

`interaction_vif_class.py`の`class_virtual_interface@1`は、第8章×第25章のP2候補を実装します。
幅1・8・33、bit／logic、full／modport型、初期結合A／B、浅いコピー／ハンドル代入、元／コピーの操作、
メソッド／プロパティからの直接書込みを組み合わせます。合法192通りから13件を選び、全因子対96組・重点3因子48組・必須4件を保持します。
選択件数を93.23%削減しました。既知値でのbit／logicとfull／modportは等価性の対照で、未対応による除外はありません。

三つのinterfaceは同じ型で、tag 11・22・33と独立したデータを持ちます。modportではdataをref、tagをinputとして公開します。
クラスの浅いコピーはvirtual interfaceの結合変数を別に持ち、通常のクラスハンドル代入はクラス実体を共有します。
最初は同じ実interfaceを参照し、片方の結合変数の再指定が他方へ波及するかを区別します。
コピー直後、最初の書込み、別interfaceへの再結合、そこへの書込み、null時の書込み試行、保存参照からの書込み、
元の結合への復帰の計7時点で、実interfaceの全ビット、tag、結合とクラスの同一性、成功回数、guardを照合します。
保存した参照は元のinterfaceを指し続け、操作側がnullの間にも元の実体へ書き込みます。

§25.9は同じ型の結合・比較とnullを定め、nullのメンバ参照を異常終了としています。
この正例では比較とガードによりnullを扱い、メンバを参照せず、成功回数も増やしません。
読出しメソッドの中立値0とtag -1、書込みの戻り値0、他方の結合と実体の保持を同時に確認します。
根拠は§25.9・25.9.2・25.10・25.5・8.4・8.12です。X/Z、型不一致、null参照の異常終了、継承、clocking、時間制御、並行駆動は対象外です。

固定Verilator 5.052の[seed 1](../coverage/interaction-results/cross62-vif-class-verilator5052-seed1.json)と
[seed 73](../coverage/interaction-results/cross62-vif-class-verilator5052-seed73.json)は全13件がPASSで、この13件にoracleを登録しました。
最新kirimasimでは全13件の解析が成功し、実行時はクラス内のfull／modport virtual interface型が未対応です。
[最新ビルド・解析・実行の記録](../coverage/interaction-qualification/vif-class-build.json)を保存しています。解析と固定版の成功は実行成功へ合成しません。

[独立検算と故障注入](../coverage/interaction-qualification/vif-class.json)では、別のPythonオブジェクトグラフで全192行を照合しました。
生成側の時点ごとの式と、独立側のinterface実体・クラスコピー・参照の再指定を順に実行した結果を比較します。
full／modport／クラス別名の正常対照3件が一致し、浅いコピーの別名化・再結合の欠落・保存参照の誤更新・
書込みの欠落・null時の状態変更・古い読出し値の6故障を出力差で検出しました。ビルド失敗を検出数へ加算していません。

```sh
python3 tools/qualify_vif_class.py --verilator /path/to/verilator-5.052 \
  --output coverage/interaction-qualification/NEW-vif-class.json
```

<a id="clocking-event-guards-and-held-samples"></a>

### clocking eventのガードとサンプル保持

`interaction_clockiff.py`の`clocking_event_iff@1`は、第9章×第14章のP2候補を実装します。
幅1・8・33、bit／logic、posedge／negedge、入力#1step／#0、blocking／NBA、スカラ／33ビット下位1／上位1のガード、
ガード更新の前／後を組み合わせます。合法288通りから12件を選び、全因子対109組・重点3因子44組・必須4件を保持します。
選択件数を95.83%削減しました。幅×型×skewだけで12組あり、この計画の選択は必要行数の下限と一致します。

ウォームアップでclockvarを既知の0にし、4回のrawエッジでガードの目標値を0・1・0・1と交互にします。
ガードはエッジの2tick前または4tick後に更新し、エッジとは同時刻にしません。
各周期はエッジの1tick前・2tick後・5tick後を観測し、選択したガード更新時刻の1tick後の読出しを含めます。
ウォームアップを含む13時点でraw回数・cb起床回数・生データ・clockvar・観測器の保存値を照合します。
§9.4.2.3のiffは元のイベントが生じた時に条件を評価し、ガードだけの変化では起床しません。
ガードだけの変更による誤起床と、rawエッジ通過時の採取を別々に確認します。

入力は全rawエッジでmoduleから更新します。受理したエッジでは§14.13に従い、#1stepは前の値、#0はObservedの更新後の値を採取します。
観測器はcbイベントを待ち、clockvar更新後に読みます。不通過のエッジでは前のサンプルを保持します。
blocking/NBAはこの観測時点では同じ期待値になる経路対照で、ActiveとNBAの間の動作やNBAの値・代入先の確定を保証するモデルではありません。
アサーションは使わず、#0入力も§14.13の正例として扱います。根拠は§14.3・14.13・14.10・14.4・9.4.2.3・12.4です。

固定Verilator 5.052の[seed 1](../coverage/interaction-results/cross63-clockiff-verilator5052-seed1.json)と
[seed 73](../coverage/interaction-results/cross63-clockiff-verilator5052-seed73.json)は、それぞれスカラ条件4件がPASSです。
この4件だけに固定版のoracleを登録しました。ベクタを直接`iff enabled`へ渡す合法8件はビルド時の内部エラーで、specの期待値を保持しています。
未対応を理由に行を除かず、ビルド失敗を動作確認や負例の合格へ読み替えません。
最新kirimasimでは全12件の解析が成功し、ガード付きclocking eventが未対応です。
[最新ビルド・解析・実行の記録](../coverage/interaction-qualification/clockiff-build.json)を保存しています。

[独立検算と故障注入](../coverage/interaction-qualification/clockiff.json)では、別の時刻・操作順のイベントキューで全288行を照合しました。
補助検証の正常対照3件のうち、ベクタの2件だけは`iff (|enabled)`へ変更します。既知値では同じ真偽になり、固定版の内部エラーを避けて時刻・採取の期待値を確認できます。
これは登録した元の8件の実行成功には加算しません。変換内容はJSONに記録しています。
iffの削除・ガード変化のクロック化・skewの誤り・ガードの下位ビットだけの評価・観測値の採取欠落・エッジ極性の誤りの6故障を出力差で検出しました。
ビルド失敗を故障検出数へ加算していません。

```sh
python3 tools/qualify_clockiff.py --verilator /path/to/verilator-5.052 \
  --output coverage/interaction-qualification/NEW-clockiff.json
```

X/Z、同時刻のガード更新、出力skew、program、interface、複数クロック、アサーションは対象外です。
ガードは既知値に限定し、33ビットの真偽と受理イベントの境界を確認するモデルです。

<a id="associative-array-domains-and-allocation"></a>

<a id="associative-array-index-domains-and-allocated-bounds"></a>

### 連想配列の添字型と割当て済み範囲の問い合わせ

`interaction_assocquery.py`の`associative_array_queries@1`は、第7章×第20章のP2候補をモデル化します。
添字幅4・8・33、unsigned／signed、近接／端点キー、昇順／降順／中間からの挿入、最小／中間／最大キーの削除、
次元引数の省略／1の明示指定を組み合わせます。合法216通りから18件を選び、全因子対93組・重点3因子54組・必須4件を保持します。
選択件数を91.67%削減しました。キー配置×挿入順×削除対象だけで18組あり、この計画の選択は必要行数の下限と一致します。

§20.7では、連想配列の`$left`は0、`$right`は添字型の最大値、`$increment`は-1です。
`$low`／`$high`は現在割り当てた最小／最大キー、`$size`は要素数です。型の範囲と割当て済み範囲を混同しません。
戻り型はintegerなので、33ビットの問い合わせ結果は32ビットへ変換します。たとえばunsigned 33ビットの最大値8589934591は-1になります。
問い合わせ値はいったんinteger変数へ保存して観測します。代入先でも32ビットへ変換されるため、関数式そのものの戻り幅を識別する検査ではありません。
一方、`first`／`last`の出力引数とforeach添字は元の添字型を保ちます。§7.8.4に従う符号付き順序と、上位ビットの保持を分けて照合します。
根拠は§20.7・7.8・7.8.4・7.8.7・7.9.1・7.9.2・7.9.4・7.9.5・12.7.3です。

各ケースの10時点は、空状態、3回の挿入、既存キーの上書き、選択キーの削除、存在しないキーの削除、再挿入、全削除、再利用です。
毎回、型に基づく問い合わせ、要素数とnum/sizeメソッド、非空時のlow/highとfirst/last、全キーと値を観測します。
上書きで要素数が増えないこと、欠けたキーの削除で他の要素が変わらないこと、全削除後に古い値が残らないことも確認します。
空配列でlow/highやfirst/lastの出力引数を読まない設計です。空のlow/highがXを返す規則は既存の
[直接テスト](../tests/ch20/test_associative_array_query_functions.sv)に残し、この有限モデルの実行証拠へは加算しません。

固定Verilator 5.052の[seed 1](../coverage/interaction-results/cross64-assocquery-verilator5052-seed1.json)と
[seed 73](../coverage/interaction-results/cross64-assocquery-verilator5052-seed73.json)は、全18件を実行できましたが出力不一致です。
最初の空状態ですでにright=0・increment=1となり、規格に基づく値と異なります。
[固定Icarus Verilog 13.0](../coverage/interaction-results/cross64-assocquery-icarus13.json)は型付き連想配列宣言で全18件をビルド時に拒否しました。
全件のoracleはspecのままです。差異に合わせた期待値変更や合法行の除外はしていません。
最新kirimasimは新規18件の解析が成功し、実行は型付き連想配列変数が未対応です。
[ビルド版・解析・実行の記録](../coverage/interaction-qualification/assocquery-build.json)を保存しています。

[独立検算](../coverage/interaction-qualification/assocquery.json)は、生成器の辞書とは別のエントリ列と境界値の定数表で全216行を照合します。
添字型の最大値を割当て済み最大値にする、low/highを逆転する、要素数を範囲長にする、上書きを新規割当てにする、削除を無視する、
符号付きキーを符号なし順にする、の6種類をPythonの仕様モデルで変更し、選択済みケースの期待出力との差を確認しました。
これはPythonモデルの変異検査であり、SystemVerilogへの故障注入実行やシミュレータの正常対照の成功ではありません。
このモデルではシミュレータによる正しい全出力の再現と、実行による故障検出は未確認です。

```sh
python3 tools/qualify_assocquery.py \
  --output coverage/interaction-qualification/NEW-assocquery.json
```

X/Zを含む添字、整数以外の型およびワイルドカードの添字、多次元配列、並行更新、空状態のXを使う問い合わせは対象外です。
全出力が固定版で再現できていない点を残したまま、規格との照合と独立計算によるテスト設計として登録します。

<a id="array-reduction-constraints-and-retention"></a>

<a id="array-reduction-constraint-types-and-state-retention"></a>

### 配列リダクション制約の型と失敗時の状態保持

`interaction_randreduce.py`の`array_reduction_constraint@1`は、第7章×第18章のP2候補を実装します。
幅4・8・33、unsigned／signed、固定／動的配列、sum／product、要素型／with内のlongint拡張、要素数2／3、
成功→失敗→成功／失敗→成功→失敗を組み合わせます。合法192通りから13件を選び、全因子対96組・重点3因子40組・必須4件を保持します。
選択件数を93.23%削減しました。選択が最小であるとは主張しません。

§18.5.7.2・7.12.3では、withがなければ要素型、あればwith式の型で演算します。
先頭をunsigned最大値またはsigned最小値、残りを3または-3とし、sumとproductの狭幅での桁あふれを観測します。
with内のlongintキャストは演算前に全要素を拡張し、このモデルの全合計・積は符号付き64ビット内に収まります。
通常のリダクションを広い変数へ代入しても演算幅は変わらないという規則も、明示的なwithによる拡張と区別します。
値だけでなく両リダクション式そのものの$bitsを表示します。
根拠は§18.5.7.2・7.12.3・18.5.7.1・18.6.1・18.6.3・6.24.1です。

各要素を制約で固定するため、成功時の解は一意です。非randフラグでリダクションの目標だけを1ずらすと矛盾します。
これは自由な配列から任意の一解を探すモデルではなく、型と演算の条件が解の充足性へ効くことを照合するモデルです。
各3回の呼出しで戻り値、要素数、全要素のビット列、通常／拡張後の演算結果と式の幅を表示します。
別オブジェクトは毎回成功する対照です。失敗時は§18.6.3に従って初期値2または直前の解を保持します。
動的配列は最初に要求より1要素多く確保し、最初の失敗でサイズまで変更されないことと、成功後の要求サイズへの変化を観測します。

固定Verilator 5.052の[seed 1](../coverage/interaction-results/cross65-randreduce-verilator5052-seed1.json)と
[seed 73](../coverage/interaction-results/cross65-randreduce-verilator5052-seed73.json)は、元の13件がすべて出力不一致です。
固定配列8件では広い観測用変数への代入で狭幅の結果が保持されず、動的配列5件では戻り値や診断を含む出力が一致しません。
[固定Icarus Verilog 13.0](../coverage/interaction-results/cross65-randreduce-icarus13.json)は全13件をビルド時に拒否しました。
全件をspecのまま保持し、期待値の変更や合法行の除外、補助対照の成功によるoracle登録はしていません。
最新kirimasimの[ビルド・解析・実行記録](../coverage/interaction-qualification/randreduce-build.json)では全13件の解析が成功し、
固定配列8件はrandomize、動的配列5件はクラス内配列操作が未対応です。

[独立検算と補助対照](../coverage/interaction-qualification/randreduce.json)では、端点の定数表とビット単位の加算・乗算で全192行を照合します。
補助対照4件は固定配列だけを使い、通常の結果を観測する代入にだけ要素型のキャストを追加します。
規格上の期待値と制約式は変えず、固定版の観測経路の差異を避けて制約処理を確認します。
この4件は元の13件の実行成功へ加算せず、動的配列のサイズ保持を実行で確認した証拠にも使いません。
リダクション制約の欠落・要素型の演算の誤拡張・演算後の切捨てを経ての拡張・signed要素のゼロ拡張・
失敗時の値の破壊・対照オブジェクトの別名化・sum/productの取り違え、の7故障を正常終了時の出力差で検出しました。
構文エラー・ビルド失敗・タイムアウトを故障検出には加算していません。

```sh
python3 tools/qualify_randreduce.py --verilator /path/to/verilator-5.052 \
  --output coverage/interaction-qualification/NEW-randreduce.json
```

空配列、X/Z、キュー、soft制約、継承、コールバック、並行randomize、乱数列の一致は対象外です。
元の全出力の再現と動的配列のサイズ保持の実行確認は未達で、補助対照の確認範囲と分けて残しています。

<a id="generate-default-disable-scopes"></a>

<a id="default-disable-iff-across-generate-scopes"></a>

### generateスコープのdefault disable iff

`interaction_gendisable.py`の`generate_default_disable@1`は、第16章×第27章の既存テストを因子モデルへ拡張します。
16.15に基づき、defaultの条件は宣言スコープで名前解決し、子generateへ継承し、内側のdefaultや明示条件があれば置き換えます。
同名信号を子スコープへ置いた場合と、宣言をアサーションの後へ置いた場合も照合します。

<a id="factors-and-observations"></a>

#### 因子と観測

if/case/loopのgenerate形式、親defaultの継承／外側generateでの上書き、内側の同名信号の有無、
default／明示ゼロ／明示条件、開始前／クロック間／終了クロックのNBAによる条件更新、宣言の前後を組み合わせます。
合法216通りから18件を選び、全因子対93組・重点3因子60組・必須4件を保持します。
二つの実体に別々の局所条件と明示条件を与え、独立したカウンタで確認します。

各ケースは、条件なし、親条件、各実体の局所条件と明示条件、成立する後件を使った7フェーズです。
`start |=> datum`の開始クロックは時刻5、終了は15です。条件は時刻2から12、8から12、または15のNBAで立てます。
クロック間だけのパルスも進行中の試行を無効化し、終了クロックの条件は未サンプルの現在値で判定します（16.12）。
`start`は時刻10に下げ、終了クロックに始まる新しい試行のvacuous passと、先の試行の成功・失敗を区別して計数します。
無効化された試行には成功・失敗のアクションがありません。

各実体の明示ゼロによるguardと、module直下のアサーションを対照とし、時刻19に報告します。
同名信号には元の条件を反転した値を与え、誤ったスコープでの再結合を観測可能にします。
X/Z、複数クロック、入れ子のmodule宣言、interface/program、property内の明示disable、アサーション制御は対象外です。

<a id="saved-runs-and-verification-limits"></a>

#### 保存実行と確認範囲

固定Verilator 5.052の[seed 1](../coverage/interaction-results/cross66-gendisable-verilator5052-seed1.json)と
[seed 73](../coverage/interaction-results/cross66-gendisable-verilator5052-seed73.json)は、各5 pass・13 knownです。
一致した5件だけにoracleを追加しました。クロック間パルス6件、終了クロックのNBA6件、局所defaultを使う開始前条件1件は出力不一致です。
最後の1件では、一方の局所条件を立てたときの、他方の実体のアクション回数が期待値と異なります。実装内部の原因は未確認です。
[固定Icarus Verilog 13.0](../coverage/interaction-results/cross66-gendisable-icarus13.json)は全18件をビルド時に拒否します。

kirimasim `2edfebbc6270`の[ビルド・解析記録](../coverage/interaction-qualification/gendisable-build.json)では、全18件の解析が成功し、
実行は`ConcurrentAssertion`未対応です。[全2,557件の保存実行](../coverage/interaction-results/cross66-kirimasim-2edfebbc.json)は
2,207 pass・344 unsupported・既存6 failで、従来2,539件の入力ハッシュと結果区分はすべて同じです。
未対応やknownをPASSへ含めず、規格に基づく期待値と合法集合を保持しています。

<a id="independent-calculations-and-fault-injection"></a>

#### 独立した検算と故障注入

[独立検算と実行記録](../coverage/interaction-qualification/gendisable.json)では、閉じた式による生成器の計算に対し、
別のスコープ木で宣言元を探索し、時刻ごとに進行中の試行を更新する参照モデルを使って全216行を照合します。
固定Verilatorで一致する開始前条件の4選択ケースを正常対照とし、継承条件の欠落、誤った条件の使用、明示ゼロの無視、
明示条件の無視、実体間の明示条件の取り違え、guardアクションの欠落という6種類のSV変異を検出しました。
正常対照・変異の全10実行は終了コード0です。ビルド拒否や実行異常による検出ではありません。

この対照は暗黙のgenerate default上書き、クロック間の無効化、終了クロックのNBAを実行確認したものではありません。
元の13件の不一致やkirimasimの18件の未対応を解消したとは扱わず、同じケースの対照実行を新しいテスト数へ加算しません。

追加時のローカル検査は、ツール単体661件と整合性13項目がすべて成功しました。
メタデータは10,307件で新規問題0件（既知395件）、日英114組とローカルリンク52,201件も検査済みです。
GitHub Check/Nightlyの状態は、各実行のコミットと別途確認してください。

```sh
python3 tools/qualify_gendisable.py --verilator /path/to/verilator-5.052 \
  --output coverage/interaction-qualification/NEW-gendisable.json
```

<a id="distribution-expression-binding"></a>

<a id="distribution-constraints-and-operator-precedence"></a>

### dist制約と演算子の優先順位

`interaction_dist.py`の`distribution_expression_binding@1`は、第11章×第18章の既存の優先順位テストを因子モデルへ拡張します。
11.3.2の優先順位と左結合、11.6.1・11.8の幅と符号、18.5.3の分布の候補集合と重みを同時に照合します。
乱数の出現頻度ではなく、正の合計重みを持つ解を一意にして、randomizeの戻り値と全ビットを確認します。

<a id="factors-and-observations-1"></a>

#### 因子と観測

幅4/8/33、signed/unsigned、加算とシフト／乗算／比較、暗黙の結合／式全体の括弧／結合を変える括弧、
`:=`／`:/`、単一項目／他候補のゼロ重み／重複項目、正常系の反復／成功→失敗→成功／失敗→成功→失敗を組み合わせます。
合法972通りから31件を選び、全因子対154組・重点3因子81組・必須8件を保持します。

式の概形は`x + 1 << 1`、`x + 1 * 2`、`x + 1 < threshold`です。
実際の1・2・thresholdは、xと同じ幅・符号を持つリテラルで生成します。
括弧で`x + (1 << 1)`、`(x + 1) * 2`、`x + (1 < threshold)`へ変えた場合も別の水準とします。
最後の形では、比較結果が1ビットunsignedなので、その外側の加算もunsignedになります。
各幅で二つまたは三つの候補値を定め、負数、上位ビット、32ビット境界、比較前の桁あふれを観測します。
全ての表現可能な入力値を網羅したという意味ではありません。

ゼロ重みと正の重みが同じ値に重複する場合は合計を使い、ゼロ項目だけでその値を禁止しません。
範囲は単一値範囲に限定し、多値範囲の確率比や`:=`と`:/`の統計的な違いは確認しません。
全重みをゼロにした場合は解がなく、失敗時には初期の全1ビット列または直前の解を保持します（18.5.3、18.6.3）。
独立した別オブジェクトは毎回成功する対照です。全ての呼出しで、状態・全ビット・型に従う10進値・式の結果と幅を出力します。
X/Z、実数、randc、default分布、継承、コールバック、並行randomizeは対象外です。

<a id="saved-runs-and-verification-limits-1"></a>

#### 保存実行と確認範囲

固定Verilator 5.052の[seed 1](../coverage/interaction-results/cross67-dist-verilator5052-seed1.json)と
[seed 73](../coverage/interaction-results/cross67-dist-verilator5052-seed73.json)は、各19 pass・12 knownです。
正常系を反復する19件だけにoracleを追加しました。成功と失敗を交互に行う12件では、全重みゼロでもrandomizeが1を返し、
規格から決めた失敗・値保持の期待出力と異なります。内部実装の原因は未確認です。
[固定Icarus Verilog 13.0](../coverage/interaction-results/cross67-dist-icarus13.json)は全31件をビルド時に拒否しました。

kirimasim `50f1f77b8c94`の[ビルド・解析記録](../coverage/interaction-qualification/dist-build.json)では、全31件の解析が成功し、
実行はrandomize未対応です。[全2,588件の保存実行](../coverage/interaction-results/cross67-kirimasim-50f1f77b.json)は
2,207 pass・375 unsupported・既存6 failで、従来2,557件の入力ハッシュと結果区分はすべて同じです。
合法集合と期待値を保持し、未対応やknownをPASSへ含めません。

<a id="independent-calculations-and-fault-injection-1"></a>

#### 独立した検算と故障注入

[独立検算と実行記録](../coverage/interaction-qualification/dist.json)では、生成した宣言・式・候補・分布項目・試行順序を読み取り、
型を持つ式の別のパーサと、候補列挙・重みの加算によって全972行を検算します。
生成器の解や算術の関数は再利用しません。

元の正常系4件に加え、成功後の失敗を確認する補助対照1件を使いました。
補助対照は`if (impossible) x != x;`という独立した矛盾を追加します。規格上は既に解がない条件への追加ですが、
固定Verilatorにおける全重みゼロの差異を回避して失敗の戻り値と保持値を観測できます。
この対照は全重みゼロそのものの拒否や、初回失敗時の観測を確認したものではありません。

三つの演算の誤った結合、正の重みを与える候補の取り違え、重複範囲の取り違え、失敗後の値の破壊、
対照オブジェクトの共有という7種類のSV変異を検出しました。正常対照・変異の全12実行は終了コード0で、
ビルド拒否や実行異常による検出ではありません。補助対照の成功を元の12件の成功へ読み替えず、テスト数へ重複加算しません。

追加時のローカル検査は、ツール単体667件と整合性13項目がすべて成功しました。
メタデータは10,338件で新規問題0件（既知395件）、日英114組とローカルリンク52,291件も検査済みです。
GitHub Check/Nightlyの状態は、各実行のコミットと別途確認してください。

```sh
python3 tools/qualify_dist.py --verilator /path/to/verilator-5.052 \
  --output coverage/interaction-qualification/NEW-dist.json
```

<a id="aggregate-event-lifetime"></a>

<a id="aggregate-events-and-automatic-task-lifetime"></a>

### 構造体内イベントと自動タスクの寿命

`aggregate_event_lifetime@1`は、第7章×第15章の相互作用を確認する18件の選択です。
生成器は[`interaction_eventlife.py`](../generators/interaction_eventlife.py)です。
構造体のメンバと全体の代入は7.2・7.2.2、イベントの既定初期値は6.8・6.17、
タスク復帰後も子プロセスを含むスコープが存続する規則は6.21・9.3.2に基づきます。
待機・トリガ・別名・null・比較は15.5.1・15.5.2・15.5.5.1〜15.5.5.3を参照します。

<a id="factors-and-observations-2"></a>

#### 因子と観測

格納先はscalar／struct／入れ子struct、取得方法は直接参照／コピー、呼出し数は1／2／3です。
別名の解除は待機登録前／登録後／起床後、トリガはblocking／NBA、呼出しへのトリガ順は順方向／逆方向、
待機者数は1／2とします。合法432通りから18件を選び、因子対123組・重点3因子54組・必須6件を保持します。

各automatic taskは、新しいイベントと`100 + tag`のpayloadを作り、子プロセスを残して復帰します。
子は2 tick後に待機を登録し、起床後にローカルのpayloadを読みます。
コピーの行では構造体全体を代入した後、コピー元のイベントをnoiseへ再結合し、payloadを別の値へ変更します。
scalarの行ではイベントと整数を個別にコピーして対照とします。
呼出し側の一つの別名をnullへ解除しても、トリガ用の別名と待機中の子が元のオブジェクトを保持します。

呼出し間の同一性、null状態、各待機者の起床回数・時刻・自動変数の値・静的stampを観測します。
stampへのNBAをイベントのトリガより先に予約し、Active起床とNBA起床の読取りを区別します。
刺激・登録・解除・観測は別tickとし、待機者は別の配列要素だけを更新します。
noise、完了後の再トリガ、別名を全て解除した後の新しい呼出しも含めます。
nullへの待機、triggered、ref引数、遅延付きNBAトリガ、GC実行時期・物理的なメモリ回収は対象外です。

<a id="independent-checks-and-execution-limits"></a>

#### 独立検算と実行の限界

[`qualify_eventlife.py`](../tools/qualify_eventlife.py)は、生成したSVのタスクと直線的なドライバを読み取り、
オブジェクト識別子・自動フレーム・構造体コピー・待機登録・順序付きNBAキューを別にモデル化します。
生成器の期待値計算や時刻表は再利用せず、全432行の出力を照合しました。
[検算記録](../coverage/interaction-qualification/eventlife.json)には、コピー欠落、コピー元の値の誤読、呼出し間のイベント共有、
遅すぎる登録、トリガ別名の早すぎる解放、発火先の取り違え、二重計数、scalarのコピー欠落の8変異も記録します。
これらは独立インタプリタ上の出力差または残存待機で識別したもので、SVの故障注入実行ではありません。

固定Verilator 5.052の[seed 1](../coverage/interaction-results/cross68-eventlife-verilator5052-seed1.json)と
[seed 73](../coverage/interaction-results/cross68-eventlife-verilator5052-seed73.json)は、全18件がイベント代入の未対応によるビルド拒否です。
[固定Icarus Verilog 13.0](../coverage/interaction-results/cross68-eventlife-icarus13.json)も全18件をビルド時に拒否しました。
固定版oracleは追加せず、規格から決めた期待値を保持します。シミュレータ上での正常対照や変異検出は未確認です。

kirimasim `50f1f77b8c94`は、[ビルド・解析記録](../coverage/interaction-qualification/eventlife-build.json)の全18件を解析でき、
実行はイベント値操作が未対応です。[全2,606件の保存実行](../coverage/interaction-results/cross68-kirimasim-50f1f77b.json)は
2,207 pass・393 unsupported・既存6 failで、従来2,588件の入力ハッシュと結果区分はすべて同じです。
計画の達成を実行の充足へ読み替えず、未対応を合法集合から除外しません。

追加時のローカル検査は、ツール単体673件・整合性13項目がすべて成功しました。
メタデータ10,356件は新規問題0件（既知395件）、日英114組とローカルリンク52,327件も検査済みです。
この追加分のGitHub Check/Nightlyの結果とは別の、ローカル検査記録です。

```sh
python3 tools/qualify_eventlife.py \
  --output coverage/interaction-qualification/NEW-eventlife.json
```

<a id="sv-dpi-array-queries"></a>

<a id="sv-and-dpi-c-array-queries"></a>

### SVとDPI-Cの配列問い合わせ

`sv_dpi_array_queries@2`は、第20章×第35章の相互作用を確認する16件の選択です。
生成器は[`interaction_dpiquery.py`](../generators/interaction_dpiquery.py)、
C側は[`cross_dpiquery.c`](../tests/ch35/cross_dpiquery.c)です。
SVの問い合わせは20.7、open arrayの照合と範囲は35.5.6.1・35.6.1.1・H.7.5・H.7.6・H.12.1、
C側の問い合わせはH.12.2に基づきます。

<a id="factors-and-observations-3"></a>

#### 因子と観測

unpacked次元数1/2/3、昇順／降順／混在、負／正の添字オフセット、全次元1要素／次元ごとに異なる要素数、
packed幅4/33、packed仮引数のサイズ固定／open、実引数のpacked範囲の正規化済み／オフセット付き、
同一実引数の再使用／別形状への切替え、定数次元指定／変数次元指定を組み合わせます。
合法832通りから16件を選び、全因子対176組・重点3因子63組・必須7件を保持します。

model version 2（2026-11-12）からは、範囲の向きの値のうち、ほかの値と同じ範囲を宣言しないものだけを合法にします。
1要素の範囲には向きがなく、正規化済みのpacked範囲は常に`[幅-1:0]`です。
全次元が1要素の行は、packed範囲が正規化済みなら降順の値だけ、オフセット付きなら昇順と降順の値だけを残します。
unpacked次元が一つでpacked範囲が正規化済みの行は、昇順と降順の値だけを残します。
これで1,152通りのうち832通りが残ります。version 1は1,152通りすべてを合法とし、同じ内容のテストを1組選んでいました。

同じ実引数について、SVの`$dimensions`・`$unpacked_dimensions`と、各次元の
`$left/$right/$low/$high/$increment/$size`を表示した後、同じimportでCの問い合わせを行います。
Cの`svDimensions`はunpacked次元数で、次元0がpacked部、正の次元がunpacked部です。
SVはunpacked部に続いてpacked部を番号付けするため、SVの最後の次元をCの次元0に対応付けます。
packed範囲はC側で`[幅-1:0]`へ正規化し、unpacked範囲は実引数の添字を保持します。
1要素の固定範囲は、昇順を意図した行でも`increment=1`です。
Cは全問い合わせ値と次元ごとに重みを変えたチェックサムを出力・返却します。

切替え時には各unpacked範囲の端点・方向・要素数を変えます。1要素の行では要素数は維持します。
open packedでは幅も4と33の間で変え、サイズ固定のpacked仮引数では宣言幅を保持します。
動的配列・キュー・空配列・複数packed次元・X/Z・範囲外の次元指定・sized unpacked・Cからの再入・
Cハンドルの持越しは対象外です。要素値のアクセスや書戻しの検証ではありません。

<a id="independent-checks-and-actual-fault-injection"></a>

#### 独立検算と実際の故障注入

[`qualify_dpiquery.py`](../tools/qualify_dpiquery.py)は、生成SVの宣言・問い合わせ式・実引数の呼出し列を読み取ります。
別の添字列挙と次元表を使い、生成器の形状計算・問い合わせ計算を再利用せず、version 2の全832行を照合しました（version 1では1,152行）。
テスト専用のDPI ABIスタブでも、実際のCプローブを全1,664呼出しで照合しました（version 1では2,304呼出し）。
このスタブは合成した形状を与えるもので、シミュレータのDPIマーシャリングを確認するものではありません。

必須ケースの1/2/3次元から、サイズ固定・正規化済みpackedの正常対照3件を実行しました。
Cの左右端点の入替え、incrementの反転、packed次元の取り違え、最終次元の欠落、
SVのpacked次元指定の取り違え、二度目に古いSV形状を問い合わせる誤りの6故障を検出しました。
全9実行は終了コード0で、未対応やビルド拒否による検出ではありません。
version 2の[検算と実行記録](../coverage/interaction-qualification/dpiquery-v2.json)にソース指紋・出力・終了コードを保存しています。[version 1の記録](../coverage/interaction-qualification/dpiquery.json)も残しています。
この実行対照は、オフセット付きpacked範囲の正規化やopen packedの実行を認定するものではありません。

<a id="saved-runs-and-unconfirmed-scope"></a>

#### 保存実行と未確認の範囲

version 2では、固定Verilator 5.052の[seed 1](../coverage/interaction-results/edgedpiquery-20261112-verilator5052-seed1.json)と[seed 73](../coverage/interaction-results/edgedpiquery-20261112-verilator5052-seed73.json)は、各6 pass・10 knownです。
サイズ固定・正規化済みpackedの6件にoracleがあります。オフセット付きpackedの4件はCの次元0が異なり、open packedの6件は構文解析時のビルド拒否です。
[固定Icarus Verilog 13.0](../coverage/interaction-results/edgedpiquery-20261112-icarus13.json)は全16件をビルド時に拒否しました。kirimasim `7de185f776a1`のランナーは、[全4,413件の実行](../coverage/interaction-results/full-20261112-kirimasim-7de185f7-edgedpiquery.json)で全16件をunsupportedに分類します。
[合法な全832行の実行](../coverage/interaction-qualification/edgedpiquery-all-rows.json)でも、どの行も同じ結果です。Verilatorのseed 1は、サイズ固定・正規化済みpackedの176行が一致し、サイズ固定・オフセット付きpackedの240行はCの次元0が異なり、open packedの416行を拒否します。kirimasimとIcarus Verilogは、このモデルの行を1行も実行しません。
2026-12-19から、kirimasimのランナーはCコードを読み込みます。kirimasim `9559fb63b20e`では、packed仮引数のサイズを固定した10件がPASSです。オフセット付きpackedの4件もこれに含まれます。
open packedの6件は未対応です（[保存実行](../coverage/interaction-results/full-20261218-kirimasim-9559fb63.json)）。
以下の段落は、19件だったversion 1の実行の説明です。

固定Verilator 5.052の[seed 1](../coverage/interaction-results/cross69-dpiquery-verilator5052-seed1.json)と
[seed 73](../coverage/interaction-results/cross69-dpiquery-verilator5052-seed73.json)は、各11 pass・8 knownです。
サイズ固定・正規化済みpackedの11件だけにoracleを追加しました。
オフセット付きpackedの2件ではCの次元0が正規化した範囲と異なり、例えば`[4:7]`に対して
期待する`[3:0]`と異なる端点・方向が表示されます。内部実装の原因は未確認です。
open packedの6件は構文解析時のビルド拒否です。
[固定Icarus Verilog 13.0](../coverage/interaction-results/cross69-dpiquery-icarus13.json)は全19件をビルド時に拒否しました。

kirimasim `50f1f77b8c94`の[ビルド・解析記録](../coverage/interaction-qualification/dpiquery-build.json)では全19件が解析成功です。
当時のランナーはCコード付きテストを実行前に`unsupported`へ分類していました。この記録はDPI実行の成否を示しません。
[全2,625件の保存実行](../coverage/interaction-results/cross69-kirimasim-50f1f77b.json)は
2,207 pass・412 unsupported・既存6 failで、従来2,606件の入力ハッシュと結果区分はすべて同じです。
計画の達成と実行の充足を分け、未対応・knownの行や規格から決めた期待値を保持します。

追加時のローカル検査は、ツール単体679件・整合性13項目がすべて成功しました。
メタデータ10,375件は新規問題0件（既知395件）、日英114組とローカルリンク52,399件も検査済みです。
この追加分のGitHub Check/Nightlyの結果とは別の、ローカル検査記録です。

```sh
python3 tools/qualify_dpiquery.py --verilator /path/to/verilator-5.052 \
  --output coverage/interaction-qualification/NEW-dpiquery.json
```

<a id="sdf-conditional-paths"></a>

<a id="conditional-specify-paths-and-sdf-back-annotation"></a>

### 条件付きspecifyパスとSDFバックアノテーション

`sdf_conditional_paths@1`は、第30章×第32章の相互作用を確認する18件の選択です。
生成器は[`interaction_sdfpath.py`](../generators/interaction_sdfpath.py)です。
状態依存パスは30.4.4・30.4.4.2、SDF構文とパスの対応は32.4.1、
遅延の置換／加算は32.5、立上り／立下り値の対応は32.8、注釈の階層範囲は32.9に基づきます。
ここで注釈は、SDFから遅延値を反映するバックアノテーションを指します。

<a id="factors-and-observations-4"></a>

#### 因子と観測

通常IOPATH／COND／CONDELSE、ABSOLUTE／INCREMENT、同一遅延／立上りが遅い／立下りが遅い、
明示したセルからの相対指定／呼出し元からの子インスタンス指定、注釈対象v／g、条件の開始値1／0、
兄弟の条件が同じ／反対という7因子です。合法288通りから18件を選び、
全因子対109組・重点3因子46組・必須7件を保持します。
重点群「path×mode×profile」は18組あり、各テストが担うのは1組なので、この有限計画の選択数18件はその下限に達しています。
全規格に対する最小テスト数を意味するものではありません。

同じ入力を2インスタンスへ与え、片方のyパスだけを注釈します。
両インスタンスのzと、注釈しない兄弟のyは、遅延が保持される対照です。
通常パスのyは立上り2／立下り4、条件付きでは条件1が2／4、条件0またはifnoneが6／2です。
zは4／6を保持します。SDF値は4／4・8／2・2／8で、ABSOLUTEは置換し、INCREMENTは既定値へ加算します。
CONDは同じ条件のパスだけ、CONDELSEはifnoneだけへ対応付けます。
通常IOPATHの行では、セルも通常パスとし、条件付きセルの全パスへ通常IOPATHを適用する場合は含めません。

各条件で立上りと立下りを1回ずつ与えます。条件だけを変える時刻を次の入力遷移の2 tick前へ分けます。
全遅延は正の偶数で最大14、入力間隔は20 tick、観測は入力後1/3/5/7/9/11/13/15 tickです。
4出力の値・変化回数・最終変化時刻を別々に記録し、更新と同時刻の観測競合を避けながら遷移時刻も照合します。
短パルス、X/Z、edge-qualified path、条件式の同値変形、複数注釈、min/typ/max、timescale変換、
INTERCONNECT、TIMINGCHECKは対象外です。

<a id="independent-checks-and-fault-injection"></a>

#### 独立検算と故障注入

[`qualify_sdfpath.py`](../tools/qualify_sdfpath.py)は、生成したspecify宣言、SVが実際に書き出すSDF、
注釈呼出し、刺激・観測列を読み取ります。別のS式パーサ、条件別のパス表、時刻順のイベントヒープで全288行を照合しました。
生成器の条件選択・遅延計算・SDF組立て・期待値の関数は再利用しません。

固定Icarusで、元の通常パス・ABSOLUTEの正常対照3件を実行しました。
セル範囲の取り違え、立上り／立下りの入替え、注釈呼出しの欠落、出力パスの取り違え、
両インスタンスへの誤った注釈、注釈しないzの既定遅延の破壊という6種類のSV/SDF変異を検出しました。
全9実行は終了コード0で、警告・ビルド拒否・実行異常による検出ではありません。

CONDを通常IOPATHへ変更して両分岐に注釈する誤り、INCREMENTを置換にする誤り、
CONDELSEを条件1へ対応付ける誤りの3種類も、独立インタプリタで出力差を確認しています。
この3種類はソースの独立解釈であり、SVの故障注入実行ではありません。
[検算と実行記録](../coverage/interaction-qualification/sdfpath.json)を参照してください。
実行した正常対照・変異は、COND／CONDELSE／INCREMENTの実行動作を認定するものではありません。

<a id="saved-runs-and-unconfirmed-scope-1"></a>

#### 保存実行と未確認の範囲

[固定Icarus Verilog 13.0](../coverage/interaction-results/cross70-sdfpath-icarus13.json)は3 pass・15 knownです。
通常パス・ABSOLUTEの3件だけにoracleを登録しました。条件付き注釈とINCREMENTを含む15件は出力不一致です。
固定Verilator 5.052の[seed 1](../coverage/interaction-results/cross70-sdfpath-verilator5052-seed1.json)と
[seed 73](../coverage/interaction-results/cross70-sdfpath-verilator5052-seed73.json)は、各18 knownで全件出力不一致でした。
これらをPASSへ読み替えず、規格から決めた期待値と合法集合を維持します。

kirimasim `2ffb5dddca04`の[ビルド・解析記録](../coverage/interaction-qualification/sdfpath-build.json)では全18件が解析成功です。
実行で最初に報告された未対応は、条件付きspecifyパス12件、システムタスク$sdf_annotate 6件です。
[全2,643件の保存実行](../coverage/interaction-results/cross70-kirimasim-2ffb5ddd.json)は
2,207 pass・430 unsupported・既存6 failで、従来2,625件の入力ハッシュと結果区分はすべて同じです。
実装版の更新とモデルの追加を分けて記録し、計画の達成を実行の充足へ読み替えません。

追加時のローカル検査は、ツール単体685件・整合性13項目がすべて成功しました。
メタデータ10,393件は新規問題0件（既知395件）、日英114組とローカルリンク52,467件も検査済みです。
この追加分のGitHub Check/Nightlyの結果とは別の、ローカル検査記録です。

```sh
python3 tools/qualify_sdfpath.py --iverilog-bin /path/to/iverilog-13.0/bin \
  --output coverage/interaction-qualification/NEW-sdfpath.json
```

<a id="checker-assertion-sampling"></a>

<a id="checker-and-module-reference-sampling"></a>

### checkerとmodule参照モデルのサンプリング

`checker_assertion_sampling@1`は、第16章×第17章と、interface配置での第17章×第25章を確認する27件の選択です。
生成器は[`interaction_checksample.py`](../generators/interaction_checksample.py)です。
checkerと設計コードのアサーションで同じスケジューリングを適用する根拠は17.7.3、
checker宣言・入力置換・出力引数は17.2・17.3・17.7.1、サンプリングとactionは16.5.1・16.9.3・16.14.1、
default clockingは14.12、interface配置は25.3に基づきます。

<a id="factors-and-observations-5"></a>

#### 因子と観測

幅1/8/33、module／interface配置、位置／名前／wildcard接続、更新時点はクロック前／同時刻／後、
blocking／NBA、posedge／negedge、明示イベント／checker内のdefault clocking、
非ゼロ／ゼロ一致／リダクションXORという8因子です。
合法1,296通りから27件を選び、全因子対174組・重点3因子63組・必須6件を保持します。
「幅×判定式×更新時点」の重点群に27組あり、この有限計画の選択数はその下限27件に達しています。
全規格に対する最小テスト数を意味しません。

2実体へ相補の既知値を与え、クロックは各20 tick周期の時刻8／12に分けます。
各checkerと同じ実引数を、トップ階層の別module参照アサーションにも接続します。
checkerの出力引数から判定回数・サンプル値・サンプルした判定値・action内の生値・実行時刻を観測し、
checker内部への階層参照は行いません。内部状態は宣言時に初期化し、continuous assignmentで出力へ渡します。
checker出力引数そのものの初期値指定を必須にしないため、観測に不要な機能の未対応で全ケースを止めません。
出力引数の初期値指定自体の動作は、このモデルの確認範囲ではありません。

6周期で全0・全1・単一ビット・相補パターンを与えます。
データ更新は各クロックの2 tick前／同時刻／2 tick後、最終観測は時刻16です。
propertyはPreponedの値で判定し、両action枝が`$sampled(data)`とReactiveの`data`を別々に記録します。
更新後の最終データも出力し、同時刻NBAでサンプル値・生値・最終値がどう異なるかを確認します。
X/Z、手続き内checker、bind、checker手続き、free variable、出力NBA、disable iff、
複数サイクルproperty、履歴関数、programは対象外です。

<a id="independent-checks-and-actual-fault-injection-1"></a>

#### 独立検算と実際の故障注入

[`qualify_checksample.py`](../tools/qualify_checksample.py)は、生成した判定式・clocking・接続・出力対応・刺激列を読み取り、
別々のPreponed／Active／NBA／Reactive状態を使って全1,296行を照合します。
生成器の入力列・判定計算・期待値計算は再利用しません。二つの実装の一致だけを合格の根拠にせず、
両方を独立した仕様の期待値と比較します。

元の正常対照5件と、サンプル値を生値にする誤り、生値をサンプル値にする誤り、checker判定の反転、
出力計数の入替え、参照インスタンスの別名化、明示クロックのエッジ反転、fail計数の欠落という7種類のSV変異を実行しました。
全12実行は終了コード0で、故障は出力差として検出しました。
別に不一致の2件も再実行して全出力を保存しています。この2実行は、正常対照や故障検出へ加算しません。
[検算・故障注入・不一致再現の記録](../coverage/interaction-qualification/checksample.json)を参照してください。

<a id="saved-runs-and-checking-for-common-errors"></a>

#### 保存実行と共通の誤りを見逃さない照合

固定Verilator 5.052の[seed 1](../coverage/interaction-results/cross71-checksample-verilator5052-seed1.json)と
[seed 73](../coverage/interaction-results/cross71-checksample-verilator5052-seed73.json)は、各25 pass・2 knownです。
一致した25件だけにoracleを登録しました。残る2件は1ビットベクタ・同時刻NBA・明示クロックで、
module配置のposedge／非ゼロ判定と、interface配置のnegedge／ゼロ判定です。

最初の周期では、時刻8のPreponedで0をサンプルし、NBAで1へ更新した後のReactive actionは生値1を読む期待値です。
実際の保存出力ではcheckerとmodule参照の両方が生値0を記録し、時刻16の最終データは1です。
checkerと参照が同じ結果なので、両者を比較するだけでは誤りを見逃します。独立した仕様モデルとの照合で不一致を検出します。
内部実装の原因は未確認です。この2件の期待値を変更したり、単に二つの実装が一致する期待へ置き換えたりしません。
[固定Icarus Verilog 13.0](../coverage/interaction-results/cross71-checksample-icarus13.json)は全27件をビルド時に拒否しました。

kirimasim `2ffb5dddca04`の[ビルド・解析記録](../coverage/interaction-qualification/checksample-build.json)では全27件が解析成功です。
実行はcheckerインスタンスが未対応です。[全2,670件の保存実行](../coverage/interaction-results/cross71-kirimasim-2ffb5ddd.json)は
2,207 pass・457 unsupported・既存6 failで、従来2,643件の入力ハッシュと結果区分はすべて同じです。
第16章×第17章は27件、第17章×第25章はinterface配置の7件へ対応付けます。
計画の網羅と実行の充足を分け、未対応やknownの行も合法集合へ保持します。

既存のM4サンプル値関数評価器は、監査済みの単一クロック・静的入力・レポート形式を対象とします。
今回の規格のみの2候補は、checkerの入力置換・出力接続と2クロックを使うため、
[ソースハッシュ付き保留台帳](../tools/sva_reference/fixtures/m4_deferred.json)へ理由を記録しました。
[M4の再集計](../coverage/interaction-qualification/checksample-m4.json)は7一致・44保留・未処理0件です。
今回の2件をM4の一致へ数えず、クロス専用モデルでの独立検算と区別します。
入力が変わると保留のハッシュ照合も失敗し、再監査まで未処理へ戻ります。

追加時のローカル検査は、ツール単体692件・整合性13項目がすべて成功しました。
メタデータ10,420件は新規問題0件（既知395件）、日英114組とローカルリンク52,565件も検査済みです。
M4の新規保留は、元の一致7件と既存保留42件を維持し、入力変更時に未処理へ戻す回帰テストも追加しました。
この追加分のGitHub Check/Nightlyの結果とは別の、ローカル検査記録です。

```sh
python3 tools/qualify_checksample.py --verilator /path/to/verilator-5.052 \
  --output coverage/interaction-qualification/NEW-checksample.json
```

<a id="program-assertion-attempts"></a>

<a id="program-and-module-reference-assertion-attempts"></a>

### programとmodule参照モデルのアサーション試行

`program_assertion_attempts@1`は、第16章×第24章の27件です。
生成器は[`interaction_progassert.py`](../generators/interaction_progassert.py)です。
program内でもアサーションのサンプリング・評価時点は変わらないことを24.3.1、
クロックごとの新しい試行を16.14.5、サンプリングを16.5.1/16.9.3、
含意の完了時点を16.12.7、アクションを16.14.1、空虚な成功の既定アクションを20.11から確認します。

<a id="factors-and-observations-6"></a>

#### 因子と観測

幅1/8/33、単周期判定/同サイクル含意/次サイクル含意、クロックの2 tick前/同時刻/2 tick後の更新、
blocking/NBA、posedge/negedge、位置/名前/wildcard接続、実体ごとに3/5回のクロックという7因子です。
合法な648通りから、138因子ペア・重点の75組の3因子組合せ・必須6行を保持する27件を選びます。
幅×property種別×更新時点の27組を持つため、この有限計画の下限27件に到達します。
これは言語全体の最小テスト数を意味しません。

各ケースにprogramとmodule参照モデルを各2実体置き、同じ実引数を渡します。
刺激は既知値の相補パターンで、幅の上位ビットも使います。
各20 tick周期の時刻8/12を別のクロックとし、時刻16に出力引数だけを観測します。
program内部への外部階層参照は行いません。programにinitialを置かず、
program手続きの終了による暗黙のシミュレーション終了も刺激から切り離します。

`(|ack)`、`(|req) |-> (|ack)`、`(|req) |=> (|ack)`の判定数と、
アクション時点での`$sampled(req/ack)`の64ビット総和を両アクションから記録します。
空虚な成功は既定のpassアクションとして集計しますが、非空虚な成功とは区別して期待値を計算します。
次サイクル含意は前の試行の完了と現在の空虚な成功が同じtickに起こり得ます。
実行順に依存する最後の値を使わず、可換な回数・総和を照合します。
最終クロックで開始した未完了の試行は、後件のクロック前には成功数へ含めません。
X/Z、disable iff、履歴関数、programの手続きと終了、clocking block、checker、bind、
複数クロックproperty、アクション制御は対象外です。

<a id="independent-checks-fault-injection-and-limits"></a>

#### 独立検算・故障注入と確認範囲

[`qualify_progassert.py`](../tools/qualify_progassert.py)は、生成されたprogram/module宣言、
接続、property、アクション、刺激列を解析します。Preponed/Active/NBAと、
実体ごとに保持する未完了試行を別に解釈し、生成器の刺激・期待値計算を再利用せず全648行を検算します。

単周期/同サイクル含意の正常対照6件と、実際のSV故障7件を固定Verilatorで実行します。
サンプルを生値へ置換、判定の反転、出力カウンタの交換、同サイクル含意を次サイクルへ変更、
参照先の別実体への誤接続、クロックの反転、req/ack交換を検出します。
全13実行が終了コード0で終わり、故障は出力差で検出します。
別に次サイクル含意の既知差2件を再実行し、正常対照や故障検出には数えません。
これらの正常対照・故障注入によって次サイクル含意の正しい実行まで確認したとは扱いません。
[独立検算・実行出力](../coverage/interaction-qualification/progassert.json)に区分して記録します。

<a id="saved-runs-and-unconfirmed-scope-2"></a>

#### 保存実行と未確認の範囲

固定Verilator 5.052の[seed 1](../coverage/interaction-results/cross72-progassert-verilator5052-seed1.json)と
[seed 73](../coverage/interaction-results/cross72-progassert-verilator5052-seed73.json)は、各18 pass・9 knownです。
一致した18件だけにoracleを登録します。
次サイクル含意9件では、最初の非空虚な試行が後件のクロックを待っている時点で成功が記録されます。
別途再実行した2件ではprogramとmodule参照の両方に同じ差があるため、両者の一致だけでは検出できません。
規格から独立に計算した試行の開始・完了と照合し、期待値は保持します。内部原因は未確認です。
固定[Icarus Verilog 13.0](../coverage/interaction-results/cross72-progassert-icarus13.json)の結果と、
最新上流からのkirimasimの版・解析・実行は[ビルド記録](../coverage/interaction-qualification/progassert-build.json)を参照してください。

kirimasim `786c94bbeafb`は、実行直前に取得した上流mainからビルドし、新規27件をすべて解析しました。
実行は27件とも並行アサーション未対応です。[全2,697件の保存実行](../coverage/interaction-results/cross72-kirimasim-786c94bb.json)は、
2,207 pass・484 unsupported・既存6 failで、従来2,670件の入力ハッシュと結果区分は同じです。
全選択ケースPASSは47モデルです。計画上の網羅と実行による充足は分け、未対応の行も合法な組合せに残します。
固定Icarusは新規27件をすべてビルド時に拒否しました。

M4参照評価器の監査済み入力・報告形式の範囲は拡張しません。
新しいspec-only候補9件には、programの接続・2クロック・未完了試行・総和の報告を別途監査する必要があるため、
[ソースハッシュ付き保留理由](../tools/sva_reference/fixtures/m4_deferred.json)を登録します。
[現在のM4照合](../coverage/interaction-qualification/progassert-m4.json)は、既存の入力トレースを使い、
7 match・53 deferred・0 unhandledです。以前の44保留と7一致は保持します。
これは新しいシミュレータ実行やM4対応の成功を表すものではありません。
ソースが変わると保留ハッシュの照合が失敗し、再監査までunhandledへ戻る回帰も確認します。

追加時のローカル検査は、ツール単体テスト700件と整合性13項目がすべてPASSです。
メタデータ検査は10,447件で新規問題0件（既知395件）、日英114組とローカルリンク52,661件も確認しました。
これは、この追加分のGitHub Check/Nightlyとは別のローカル検査記録です。

```sh
python3 tools/qualify_progassert.py --verilator /path/to/verilator-5.052 \
  --output coverage/interaction-qualification/NEW-progassert.json
```

<a id="container-coverage-sampling"></a>

<a id="coverage-sampling-around-container-mutations"></a>

### コンテナ更新前後のカバレッジサンプリング

`container_coverage_sampling@1`は、第7章×第19章の33件です。
生成器は[`interaction_cgsample.py`](../generators/interaction_cgsample.py)です。
固定配列・動的配列・キューの格納とコピーは7.4.1/7.5/7.10、動的配列の確保・削除は7.5.1/7.5.2、
reverseは7.12.2、coverpointとbinは19.5/19.5.1、オプションは19.7、
問い合わせとsample引数は19.8/19.8.1、割合は19.11.1から確認します。

<a id="factors-and-observations-7"></a>

#### 因子と観測

固定/動的/キュー、要素上書き/reverse/全体置換/clearと再確保、変更前/変更後/両方のsample、
直接参照/sample引数、先頭/末尾、必要ヒット数1/2、全sample/空を除外、初期長1/3の8因子です。
全1,152通りから、固定配列をclearする不正な96通りだけを除外し、合法な1,056通りを作ります。
172因子ペア・重点の79組の3因子組合せ・必須6行を保持する33件を選びます。
container×operation×samplingの合法な33組が下限を与えるため、この有限計画では33件に到達します。
未対応だから除外した行はありません。

同じ型のコンテナへ全体コピーを行い、対象aだけを3段階で変更します。対照bは変更しません。
全体置換では動的配列・キューを長さ1/3の間で変更し、固定配列の長さは保持します。
clearでは削除・再確保・再削除を行います。長さ1のreverseと固定配列のサイズは、不変であるべき対照です。
変更前後の指定した境界で各2回sampleし、各回とsampleしない境界にも、
両コンテナのサイズ・先頭/末尾値・各カバレッジ割合を出力します。
未sampleの変更だけではbin履歴が進まないことと、1回目/2回目のヒットの違いを照合します。

サイズのbinは0〜3の4個、値は0〜3と空コンテナ用の通常bin（値-1）の計5個です。
空の値は関数内でサイズを確認して-1を返し、要素を読みません。
iffだけで範囲外読みを防げるとは仮定しません。nonemptyガードは空のsampleで両coverpointの収集を抑止します。
必要ヒット数`option.at_least`は各coverpointに直接指定し、covergroup既定値の継承とは切り離します。
各covergroupにはcoverpointを1個だけ置き、groupの`get_inst_coverage()`から個別の割合を得ます。
対象/対照・サイズ/値の4インスタンスの履歴を別に保持します。
固定サイズなど到達しないbinがあるため、このテストでSVの全binを100%にすることは目標にしていません。
有限因子計画の網羅とは別の値です。

直接参照ではコンストラクタ引数のlaneで対象/対照を選び、sample時に関数から値を読みます。
sample引数では各呼出しでサイズ・値・ガードを評価して渡します。更新とsampleは1手続き内で順序付けます。
X/Z、並行更新、イベント駆動sample、cross bin、型集計、coverpoint単位の問い合わせAPI、
問い合わせのref出力、start/stop、自動bin、default/ignore/illegal binは対象外です。

<a id="independent-checks-and-actual-fault-injection-2"></a>

#### 独立検算と実際の故障注入

[`qualify_cgsample.py`](../tools/qualify_cgsample.py)は、生成された宣言・格納領域・コピー・更新・関数、
コンストラクタとsample引数、呼出し順序、bin定義・ガード・必要ヒット数を解析します。
生成器の更新関数や期待値計算を再利用せず、別の逐次インタプリタとインスタンス別binカウンタで全1,056行を照合します。

固定Verilatorで元の正常対照6件と、実際のSV故障7件を実行します。
対象sampleの欠落、対象への対照値の入力、空のガードの無視、ヒット数閾値の早期到達、
先頭/末尾の取り違え、対照laneの誤接続、対照コピーの意図しない更新を、終了コード0の後の出力差で検出します。
全13実行を[独立検算・実行出力](../coverage/interaction-qualification/cgsample.json)へ保存します。
これは、対象外に挙げたAPI・既定値継承・負数範囲binの展開までを確認した記録ではありません。

<a id="saved-runs-and-execution-limits"></a>

#### 保存実行と実行限界

固定Verilator 5.052の[seed 1](../coverage/interaction-results/cross73-cgsample-verilator5052-seed1.json)と
[seed 73](../coverage/interaction-results/cross73-cgsample-verilator5052-seed73.json)は、各33件すべて一致しました。
一致した33件だけに固定版oracleを登録します。
固定[Icarus Verilog 13.0](../coverage/interaction-results/cross73-cgsample-icarus13.json)と、
実行直前に上流mainを取得・ビルドしたkirimasimの版・解析・実行結果は
[ビルド記録](../coverage/interaction-qualification/cgsample-build.json)を参照してください。
未対応のケースも合法な因子計画に残し、計画の完了を実装の合格とは扱いません。

kirimasim `786c94bbeafb`は、実行直前に取得した上流mainからビルドし、新規33件をすべて解析しました。
実行は33件ともcovergroup未対応です。[全2,730件の保存実行](../coverage/interaction-results/cross73-kirimasim-786c94bb.json)は、
2,207 pass・517 unsupported・既存6 failで、従来2,697件の入力ハッシュと結果区分は同じです。
全選択ケースPASSは47モデルです。固定Icarusは新規33件をすべてビルド時に拒否しました。

追加時のローカル検査は、ツール単体テスト707件と整合性13項目がすべてPASSです。
メタデータ検査は10,480件で新規問題0件（既知395件）、日英114組とローカルリンク52,757件も確認しました。
これは、この追加分のGitHub Check/Nightlyとは別のローカル検査記録です。

```sh
python3 tools/qualify_cgsample.py --verilator /path/to/verilator-5.052 \
  --output coverage/interaction-qualification/NEW-cgsample.json
```

<a id="deferred-disable-reports"></a>

<a id="disable-deferred-reports-and-input-capture"></a>

### disableと遅延報告・引数取得

`deferred_disable_reports@1`は第9章×第16章の31件です。
生成器は[`interaction_deferdis.py`](../generators/interaction_deferdis.py)です。
通常の制御移動は9.6.2、遅延即時assert/assume/coverと引数取得は16.4、報告の成熟と実行は16.4.1、
flush点は16.4.2、disable対象に応じた取消しは16.4.4から確認します。

<a id="factors-and-observations-8"></a>

#### 因子と観測

取消し対象none/アサーションラベル/最外worker/内側ブロック/task、assert/assume/cover、
奇数回/偶数回の取消し、交互/逆交互/常に真の条件、兄弟文の前/後、変数/関数の入力引数、
payload保持/変更の7因子です。合法な720通りから151因子ペア・重点の92組の3因子組合せ・
必須10行を保持する31件を選びます。scope×cancel×predicateの下限は30件です。
選択は必須行を残す貪欲法で、この計画の最小件数を証明したものではありません。未対応による除外はありません。

workerは時刻10/20/30に処理し、対照プロセスは12/22/32、観測は13/23/33です。
同じworkerの兄弟文と、別プロセスの対照を区別します。
ラベル指定は対象の待機報告だけを取り消し、最外workerのdisableはそのプロセスの未成熟報告をすべて消します。
内側ブロックとtaskのdisableは局所の末尾を飛ばしますが、待機報告を消しません。
最外スコープでは後置の兄弟文自体を飛ばす場合があるため、局所末尾・worker末尾の通過回数も観測します。
以前の周期で報告済みの履歴は消しません。

各文のpass/fail回数、入力取得値の総和、報告関数内で読む生値の総和、引数関数の評価回数、
最終報告時刻を記録します。入力引数は文を処理した時点で取得し、関数引数の副作用もその時点で起きます。
報告を取り消しても、その評価を巻き戻しません。payload変更では対象文の直後に100を加え、
取得済みの値とReactiveの生値を区別します。兄弟を後置した場合、その入力は変更後の値です。
失敗したcoverには報告もアクション引数評価もありません。

対象はobserved deferredの`#0`です。final/Postponed、always_comb、再開時のflush、
同時刻の複数起動、task出力/ref引数、NBA、アサーション制御、X/Zは対象外です。
時刻をずらした別プロセスの対照は、同時刻に複数プロセスが持つ待機キューの相互干渉までを確認しません。

<a id="independent-checks-fixed-tools-and-limits"></a>

#### 独立検算・固定版の実行と限界

[`qualify_deferdis.py`](../tools/qualify_deferdis.py)は生成された文をASTへ読み、
ブロック/taskの制御移動、プロセス別の報告キュー、引数取得・副作用、Observedでの成熟とReactiveの実行を解釈します。
生成器の条件関数・期待値計算を再利用せず、全720行を照合します。

固定Verilator 5.052の[seed 1](../coverage/interaction-results/cross74-deferdis-verilator5052-seed1.json)と
[seed 73](../coverage/interaction-results/cross74-deferdis-verilator5052-seed73.json)は各13 pass・18 knownです。
13件だけにoracleを登録します。ラベル/最外取消しの12件と、それ以外のpayload変更6件は不一致でした。
固定[Icarus Verilog 13.0](../coverage/interaction-results/cross74-deferdis-icarus13.json)は31 knownで、23件はビルド拒否、8件はcoverアクションの回数・入力評価などの出力不一致でした。

元の正常対照6件（payload保持、none/内側/task）と、実際のSV故障7件を固定Verilatorで実行します。
fail回数の欠落、条件反転、別payloadの取得、引数評価の副作用欠落、内側を最外disableへ変更、
task呼出し欠落、対照報告の誤接続を出力差で検出しました。別途、ラベル取消し・最外flush・生値の既知差3件を再実行します。
全16実行が終了コード0です。既知差は正常対照や故障検出に数えません。
[独立検算・実行出力](../coverage/interaction-qualification/deferdis.json)に区分して保存します。
この正常対照だけで、固定Verilatorのラベル取消し・最外flush・Reactive実行時点を確認したとは扱いません。

<a id="label-cancellation-differences-found-on-latest-kirimasim"></a>

#### 最新kirimasimで検出したラベル取消しの不一致

実行直前に上流mainを取得・ビルドしたkirimasim `786c94bbeafb`は新規31件をすべて解析し、26 pass・5 failでした。
[ビルド記録](../coverage/interaction-qualification/deferdis-build.json)と
[全2,761件の保存実行](../coverage/interaction-results/cross74-kirimasim-786c94bb.json)は、
2,233 pass・517 unsupported・11 failです。従来2,730件の入力ハッシュと結果区分はすべて同じです。
11件の内訳は新規ラベル取消し5件と既存6件で、全選択ケースPASSは47モデルのままです。

5件はいずれも内側ブロックの遅延文ラベルをdisableするケースで、取消し対象の報告が残りました。
assert/assume/cover、奇数/偶数、変数/関数、payload保持/変更にまたがります。
同じ最新取得・ビルド手順で[出力を再採取](../coverage/interaction-qualification/deferdis-native.json)し、
5件を終了コード0の出力差として再現しました。観測ヘッダ・兄弟・別プロセスの出力と、対象の引数評価回数は一致しています。
比較対象の内側/task/最外/liveの正常対照4件はPASSです。stderrの実行パスだけを公開用のテストパスへ置換しています。

別のcover対照1件もPASSですが、取消しが働く周期には対象が偽で、取り消す報告がありません。
これは取消し対象の報告がない対照であり、ラベル取消し成功の証拠には数えません。兄弟の報告は待機するため、プロセス全体のキューが空という意味ではありません。
内部原因は未確認です。期待値や既存の回帰テストは変更しません。

追加時のローカル検査は、ツール単体テスト714件と整合性13項目がすべてPASSです。
メタデータ検査は10,511件で新規問題0件（既知395件）、日英114組とローカルリンク52,855件も確認しました。
これは、この追加分のGitHub Check/Nightlyとは別のローカル検査記録です。

```sh
# 実行直前に上流mainからビルドした版を指定する
python3 tools/run_kirimasim.py --kirimasim /path/to/latest/kirimasim \
  tests/gen/ch16/test_gen_cross_deferdis_assertion_assert_odd_inverse_before_function_change.sv
python3 tools/qualify_deferdis.py --verilator /path/to/verilator-5.052 \
  --output coverage/interaction-qualification/NEW-deferdis.json
```

<a id="updates-after-model-changes"></a>

<a id="clocking-named-event"></a>

### clocking入力と名前付きイベントの待機

2026-11-03に`clocking_named_event@1`を追加しました。第14章の入力サンプリングと、
第15章の名前付きイベントによる通知・待機を一つの刺激と観測で結ぶモデルです。
生成器は[`interaction_clockevent.py`](../generators/interaction_clockevent.py)です。
期待値の根拠は§14.4・14.10・14.13の採取値とclocking event、
§15.5.1・15.5.2の通知、§10.4.1・10.4.2の更新です。

因子は幅（1/32/33/64/65/129）、入力skew（`#1step`/`#0`）、posedge/negedge、
入力更新（ブロッキング/NBA）、イベント通知（`->`/`->>`）、待機者数（1/2）です。
全192通りが合法で、未対応による除外はありません。決定的な24件で2因子100目標、
幅×skew×通知・skew×更新×通知・エッジ×通知×待機者数の3因子40目標と必須境界6件を満たします。
幅×skew×通知だけで24件を要するため、このモデルは下限に達しています（直積から87.5%削減）。
他のモデルでの最小件数は保証しません。

各ケースは既知値だけの3周期です。クロック前後のデータを全bitで反転させ、
`@(cb)`からイベントを通知します。待機者は受信直後と二tick後の採取値・生値を保存し、
その間の翌tickで生信号だけを戻します。`#1step`は更新前、`#0`は更新後を採取し、
次のクロックまで保持します。起床回数・時刻・各待機者の保存先・最終アイドル期間を照合し、
周期間の別イベントで誤起床がないことと再待機も確認します。
同一tick内の待機者の順序や通知領域そのものの区別は判定せず、手続き的な`#0`観測も使いません。
X/Z、再結合、virtual interface、出力skew、programは対象外です。章14×15全体の網羅は主張しません。

[`qualify_clockevent.py`](../tools/qualify_clockevent.py)は生成器の期待値関数を使わず、
出力SVの値・代入・待機・通知・表示を別のイベントキューで解釈し、全192行を照合します。
固定Verilatorで正常対照4件と実際のSV故障9件を実行し、終了コード0で正常対照の一致と故障の出力不一致を確認しました。
故障は生値との取り違え、保持失敗、skew違い、通知先違い、2人目の待機先違い、入力更新欠落、
更新エッジ違い、上位bit欠落、再待機欠落です。[独立照合・実行記録](../coverage/interaction-qualification/clockevent.json)を参照してください。
正常対照はブロッキング通知に限り、`->>`の成功や通知領域の区別を証明しません。

固定Verilator 5.052の[seed 1](../coverage/interaction-results/cross75-clockevent-verilator5052-seed1.json)と
[seed 73](../coverage/interaction-results/cross75-clockevent-verilator5052-seed73.json)は各12 pass・12 knownです。
ブロッキング通知の12件だけを固定oracleに登録しました。`->>`の12件はbridge回数と採取値が一致する一方、
待機者が起床しません。元のSV・期待値を保持し、`#1step`と`#0`の代表例は
[全出力の再実行](../coverage/interaction-qualification/clockevent-notification-replays.json)にも記録します。
固定[Icarus Verilog 13.0](../coverage/interaction-results/cross75-clockevent-icarus13.json)は24件ともビルド拒否です。

upstream mainを実行直前に取得・ビルドしたkirimasim `f3ea0379a7e5`は全24入力をparseでき、
`#1step`の12件はPASS、`#0`の12件は未対応です。[ビルド記録](../coverage/interaction-qualification/clockevent-build.json)と
[全2,785件の実行](../coverage/interaction-results/cross75-kirimasim-f3ea0379.json)は2,245 pass・529 unsupported・既存11 failです。
従来2,761件の入力fingerprintと状態分類は不変です。異なるシミュレータやケースの部分的成功は合成しません。
要求台帳の分母やランダム探索の件数も変更しません。

```sh
python3 -m unittest discover -s tools -p test_interaction_clockevent.py
python3 tools/qualify_clockevent.py --verilator /path/to/verilator-5.052 \
  --output my-results/clockevent-qualification-new.json
python3 tools/run_kirimasim.py --kirimasim /path/to/latest/kirimasim -j 4 \
  --json my-results/clockevent-kirimasim-new.json tests/gen/ch14/test_gen_cross_clockevent_*.sv
```

<a id="deferred-argument-capture"></a>

### 遅延報告の引数取得・静的参照・幅変換

`deferred_argument_capture@1`は第13章×第16章に29件を追加します。
生成器は[`interaction_deferarg.py`](../generators/interaction_deferarg.py)です。
IEEE 1800-2023の13.5.1・13.5.2・16.4・16.4.1を根拠に、入力引数とその評価中の
関数呼出しはアサーション登録時、参照引数は報告動作の実行時に読むことを確認します。
参照先は型が同値のモジュール内の静的変数全体に限り、サブルーチンはautomaticです。
値渡しの幅変換・符号拡張・切捨ては10.4・11.8.2に従います。

因子は入力幅1/32/33/64/65/129、unsigned/signed、input/constref、仮引数幅same/narrow/wide、
function/task、observed/final、blocking/NBA更新です。仮引数幅は入力幅または±1、最大130ビットです。
直積576通りから、型が異なる参照渡しと幅1のnarrowだけを合法性の理由で除き、**368通り**にします。
未対応を理由に除外していません。2因子145目標と次の重点3因子71目標、必須境界7件を保持し、
**29件に選択（合法全行に比べ92.12%削減）**します。最小件数の証明ではありません。

- 幅×渡し方×仮引数幅、幅×渡し方×報告キュー
- 渡し方×更新方式×報告キュー、サブルーチン×渡し方×報告キュー
- 符号×渡し方×仮引数幅

各ケースは交互ビット・最上位ビットのみ・全0の三組を使い、登録後に全ビットを反転します。
常に値渡しする対照引数、inputまたはconst refの検査対象、報告時の元変数を同時表示します。
仮引数の2進値・符号付きまたは符号なし10進値・幅、時刻、更新後のready、引数評価関数の呼出し回数も比較します。
幅1の符号拡張、33→32の切捨て、65ビットの拡張、129ビット参照、signed inputの同一幅対照などを必須境界に含めます。
時刻2/12/22の報告、3/13/23の後続観測、30のアイドル観測で後続状態も確認します。

Observed遅延アサーションの動作はReactive、finalの動作はPostponedで表示だけを行い、静的変数を書き換えません。
この刺激ではproducerとNBAの更新後に両方が報告するため、**ReactiveとPostponedの相対順序自体は識別しません**。
同一時刻の無関係なプロセス間の順序も仮定しません。参照先の添字変更、自動変数・動的要素の参照渡し、
output/inout、X/Z、失敗条件、取消し、flush、報告中の待機は対象外です。
取消しは[既存モデル](#deferred-disable-reports)を保持します。

[`qualify_deferarg.py`](../tools/qualify_deferarg.py)は、実際に生成したSVの型・リテラル・代入・呼出し・表示を
別のイベントキューで解釈します。生成器の期待値関数や幅変換関数を使わず、全368通りを照合しました。
選択済みの正常対照4件は最新kirimasimでPASSし、SVを実際に変更する故障10件はすべてコンパイル・正常終了後の
出力不一致として検出しました。渡し方の入替え、取得値と生値の混同、副作用欠落、上位ビット欠落、仮引数幅・符号の誤り、
ready欠落、即時呼出し化、NBA更新欠落が対象です。[独立検算・正常対照・故障の全出力](../coverage/interaction-qualification/deferarg.json)を保存しています。
専用の[回帰テスト12件](../tools/test_interaction_deferarg.py)は合法領域と選択、独立性、手計算した境界、
生成SVの実変化への感度、未知構文の拒否を確認します。

固定Verilator 5.052の[seed 1](../coverage/interaction-results/cross76-deferarg-verilator5052-seed1.json)と
[seed 73](../coverage/interaction-results/cross76-deferarg-verilator5052-seed73.json)は各29 known・0 passです。
function/task×observed/finalの原ケース4件の[全出力再実行](../coverage/interaction-qualification/deferarg-fixed-replays.json)では、
ready=0と更新前の生値を報告しています。入力取得後・producer更新前の早い報告という観測であり、内部実装の原因は断定しません。
既知差の再実行を正常対照や故障検出件数へ加算しません。
固定[Icarus Verilog 13.0](../coverage/interaction-results/cross76-deferarg-icarus13.json)は全29件でコンパイル拒否です。
共通期待値は規格由来のまま維持し、この追加で固定版oracleは登録していません。

[ビルド・解析・不変性の記録](../coverage/interaction-qualification/deferarg-build.json)には上流revision、
保持中の本体パッチのハッシュ、slang `d02b7cda`、実バイナリ・runnerのハッシュ、全29件の解析結果、従来2,785件との比較を保存しています。
追加29件のPASSを固定要求の達成率へ自動加算せず、既存入力と期待値、529 unsupportedとconfigの4 failを保持します。

導入時のローカル検査はツール回帰766件と、統計・生成物・カタログ・クロス計画・章間表・仕分け・
組合せ台帳・日英資料・要求照合・要求カバレッジ・メタデータの13検査がPASSです。
メタデータは10,564件で新規問題0件（既知395件）、日英115組とローカルリンク52,623件も確認しました。
この未コミット変更に対するGitHub Checkと正式Nightlyは未実行です。

```sh
python3 -m unittest discover -s tools -p test_interaction_deferarg.py
# 実行直前に最新upstreamを確認してkirimasimを再ビルドする
python3 tools/qualify_deferarg.py --kirimasim /path/to/latest/kirimasim \
  --output my-results/deferarg-qualification-new.json
python3 tools/run_kirimasim.py --kirimasim /path/to/latest/kirimasim -j 4 \
  --json my-results/deferarg-kirimasim-new.json tests/gen/ch13/test_gen_cross_deferarg_*.sv
python3 tools/run_verilator.py --verilator /path/to/verilator-5.052 --seed 1 -j 4 \
  --json my-results/deferarg-verilator-new.json tests/gen/ch13/test_gen_cross_deferarg_*.sv
```

<a id="generated-enum-navigation"></a>

### generateごとの列挙型とメソッドの巡回

`generated_enum_navigation@1`は第6章×第27章に36件を追加します。
生成器は[`interaction_genenum.py`](../generators/interaction_genenum.py)です。
IEEE 1800-2023の6.19・6.19.1・6.19.5と27.4・27.5を根拠に、生成要素ごとの型と列挙値表を観測します。
既存のgenerateモデルは名前解決を中心に扱い、符号付き演算を対象外としていたため、別の有限モデルにしました。

因子は基底幅1/32/33/64/65/129、unsigned/signed、if/case generate、
連続値／最上位ビットを含む値／降順の符号化、列挙子数2/3、next/prev、
移動数zero/one/cycle/beyondです。直積1,152通りから、幅1で列挙子3個の行だけを除き、
**1,056合法行から36件を選択（96.59%削減）**します。未対応による除外はありません。
2因子181目標、重点3因子110目標、必須境界6件を保持します。重点群は次のとおりです。

- 幅×符号×符号化、幅×generate形式×列挙子数
- 符号化×メソッド×移動数、列挙子数×メソッド×移動数
- generate形式×符号化×列挙子数

各ケースは、分岐選択が反対の2インスタンスで、それぞれ2生成要素を作ります。
局所幅は基底幅に暗黙のgenvarローカルパラメータと分岐値を加え、最大131ビットになります。
分岐1では、宣言順に割り当てる値の列を一つ回します。first/last/num、next/prev、name、2進値と符号付き／符号なし10進値を比較し、
数値の大小順ではなく宣言順で巡回することを確認します。全ケースで先頭・末尾の両方から操作し、
別要素を操作した後とアイドル時に、操作後の値と保持コピーを読み直します。
移動数は0、1、列挙子数、列挙子数+2です。0と一周で観測が一致しても、異なる入力として保持します。

1ビットの負数、32/33・64/65ビット境界、129ビット基底幅、先頭・末尾での巡回、
複数インスタンス・生成要素の値表と状態の独立性が対象です。
X/Z列挙子、非メンバ値、負の移動数、config、defparam、型不一致代入の拒否は対象外です。
型メソッドの正例の値を観測する検証であり、異なる生成型どうしの代入互換性を証明するものではありません。

[`qualify_genenum.py`](../tools/qualify_genenum.py)は実際のSVを読み、インスタンス、ループ生成、分岐、
定数式、幅・符号、列挙子の宣言順、タスク本体とトップからの呼出しを独立に解釈します。
生成器の期待値・値表・移動数の計算関数に依存せず、全1,056行を照合しました。
正常対照4件は最新kirimasimでPASSし、実際のSV故障8件は正常終了後の出力不一致として検出しました。
故障はgenvarの幅への反映欠落、別インスタンスの分岐誤り、巡回方向・移動数・符号の誤り、
上位ビット欠落、保持コピーの上書き、列挙子名の取り違えです。
[独立検算・正常対照・故障の全出力](../coverage/interaction-qualification/genenum.json)と
[専用回帰テスト13件](../tools/test_interaction_genenum.py)を保存しています。
解釈器の対応外の式や文は無視せず拒否します。合法全行の期待値の照合と、選択36件のネイティブ実行は別の検証です。

固定Verilator 5.052の[seed 1](../coverage/interaction-results/cross77-genenum-verilator5052-seed1.json)と
[seed 73](../coverage/interaction-results/cross77-genenum-verilator5052-seed73.json)は各18 pass・18 knownです。
基底幅1/32/33の18件だけに固定版oracleを登録しました。基底幅64/65/129では実際の型幅が64ビットを超え、
列挙値を64ビット以内に制限するビルド診断が出ます。幅を減らして合格させる変更はしていません。
固定[Icarus Verilog 13.0](../coverage/interaction-results/cross77-genenum-icarus13.json)は全36件でビルド時の既知差です。
[元ケース4件の全診断再実行](../coverage/interaction-qualification/genenum-fixed-replays.json)では、
Verilatorの幅に関する診断とIcarusのBus error（終了コード138）を保存しています。
この異常終了から内部原因は断定しません。既知差の再実行は正常対照や故障検出数へ加算しません。
診断中のローカルパスだけを伏せ、元バイト列のハッシュを保持しています。

[ビルド・解析・不変性の記録](../coverage/interaction-qualification/genenum-build.json)と
[全2,850件の単一実行](../coverage/interaction-results/cross77-kirimasim-7554bb47-genenum.json)は、
上流main `7554bb47`と実バイナリを識別し、追加36件の解析・PASS、従来2,814件の入力・判定不変を確認します。
本体コードの変更、要求台帳への自動加算、既存期待値の変更はありません。

導入時のローカル検査は、ツール回帰779件と統計・生成物・カタログ・クロス・章間表・仕分け・
組合せ台帳・日英資料・要求照合・要求カバレッジ・メタデータの13検査がPASSです。
メタデータ10,600件で新規問題0件（既知395件）、日英115組とローカルリンク52,729件も確認しました。
この未コミット変更に対するGitHub Checkと正式Nightlyは未実行です。

```sh
python3 -m unittest discover -s tools -p test_interaction_genenum.py
# 実行直前に上流mainを確認し、構成し直して最新kirimasimをビルドする
python3 tools/qualify_genenum.py --kirimasim /path/to/latest/kirimasim \
  --output my-results/genenum-qualification-new.json
python3 tools/run_kirimasim.py --kirimasim /path/to/latest/kirimasim -j 8 \
  --json my-results/genenum-native-new.json tests/gen/ch6/test_gen_cross_genenum_*.sv
python3 tools/run_verilator.py --verilator /path/to/verilator-5.052 --seed 1 -j 4 \
  --json my-results/genenum-verilator-new.json tests/gen/ch6/test_gen_cross_genenum_*.sv
```

<a id="package-nba-capture"></a>

### package共有変数のNBA予約と反映

`package_nba_capture@1`は[`interaction_pkgnba.py`](../generators/interaction_pkgnba.py)が生成する36件です。
IEEE 1800-2023の26.3・26.4、10.4.2、4.6・4.4.2.2・4.4.2.4、7.4.1・13.5.1を根拠に、
複数モジュールが同じpackageオブジェクトを参照し、予約済みのNBAが値と代入先を保持することを確認します。

因子は幅1/32/33/64/65/129、bit/logic、既知値/X/Z、明示修飾/ワイルドカードimport/明示import、
スカラ/昇順配列/降順配列、即時/遅延NBA、a→b/b→aの呼出し順序です。
**全1,296行が合法**で、未対応を理由に除外していません。2因子183目標・重点3因子126目標・必須境界6件を保持し、
**36件を選択（97.22%削減）**します。重点群は次のとおりです。

- 幅×状態型×入力値、参照方法×格納先×予約順序
- 格納先×遅延×予約順序、幅×格納先×遅延
- 状態型×入力値×予約順序、参照方法×遅延×予約順序

二つのwriterモジュールのautomaticタスクを、**同じinitialから順に呼びます**。
独立した並行プロセス間の競合順序を仮定していません。両タスクは同じ静的package変数へNBAを予約し、
予約後に入力引数と添字を変更して復帰します。呼出し元もsourceと添字を変更します。
別の参照方法を使うprobeからも同じ対象を読み、隣接要素と別packageの同名変数を対照にします。
配列は昇順の負添字[-2:-1]と降順の非零添字[2:1]を使います。

二つの入力フレームそれぞれで、予約直後のActive、1時刻後のActive、2時刻後の反映済み状態、
3時刻後のアイドル状態を比較します。遅延NBAの反映予定は1時刻後のため、その時刻のActiveではまだ旧値です。
タスクの入力ログはX/Zを保持し、bit型の格納先への代入だけで0へ変換します。
相反する予約値と順序、隣接要素の保持、別名読出しが同じ観測列に効くようにしています。
動的配列、実数、net、force、VPI、独立writer間の順序、より一般的な遅延式は対象外です。

[`qualify_pkgnba.py`](../tools/qualify_pkgnba.py)は、実際のSVのpackage型、参照先、タスク本体、
入力リテラル、添字、表示と呼出し列を読み取る独立のイベントキューです。
生成器の期待値・刺激・アドレス計算関数に依存せず、全1,296行を照合しました。
解釈範囲外の式・文と追加のproducerは拒否します。正常対照4件は最新kirimasimでPASSし、
実際のSV故障8件は全て正常終了後の出力不一致として検出しました。
故障はpackage／import先の誤り、blocking化、遅延欠落、予約順序の逆転、別要素への書込み、
4値情報の欠落、引数の早すぎる上書きです。
[正常対照・故障の全出力](../coverage/interaction-qualification/pkgnba.json)と
[専用回帰テスト14件](../tools/test_interaction_pkgnba.py)を保存しています。
全合法行の独立検算と、選択36件のネイティブ実行は分けて扱います。

固定Verilator 5.052の[seed 1](../coverage/interaction-results/cross78-pkgnba-verilator5052-seed1.json)と
[seed 73](../coverage/interaction-results/cross78-pkgnba-verilator5052-seed73.json)は各12 pass・24 knownです。
X/Zの観測が不要な既知値の12件だけに固定oracleを登録し、登録後の最終入力も再実行しました。
残る24件はX/Zの入力ログなどを必要とするため、2値実行の差を機能不正の根拠や正しさのoracleにはしません。
固定[Icarus Verilog 13.0](../coverage/interaction-results/cross78-pkgnba-icarus13.json)は36件ともビルド時の既知差です。
[原ケース4件の全出力・診断](../coverage/interaction-qualification/pkgnba-fixed-replays.json)は、VerilatorのX/Z差2件と
Icarusのビルド診断2件を保存します。既知差の再実行は正常対照や故障検出に加算しません。
ローカルパスの伏字と元バイト列のハッシュを明示しています。
原ケース2件では、最初の既知値の入力ログにも差がありました。両ケースのX/Z入力箇所だけを既知の0にした
[別の診断対照](../coverage/interaction-qualification/pkgnba-known-input-controls.json)は、kirimasimと固定Verilatorで一致しました。
対照の実際のSVと独立に解釈した期待値を保存し、元ケースの期待値・oracleは変更していません。
この対照だけで元の差の内部原因は断定せず、対照2件を固定スイート・有限モデル・正常対照4件へ加算しません。

[ビルド・解析・不変性の記録](../coverage/interaction-qualification/pkgnba-build.json)と
[全2,886件の単一実行](../coverage/interaction-results/cross78-kirimasim-7554bb47-pkgnba.json)は、
実行直前に取得・構成・ビルドした上流main `7554bb47`を識別します。追加36件は解析成功・PASSで、
従来2,850件の入力と判定は不変です。全体は2,353 pass・529 unsupported・既存configの4 failです。
本体コードと既存期待値は変更せず、要求台帳へ自動加算していません。

章間表では第10章×第26章と第4章×第26章に全36件、第7章×第26章に配列の24件を対応付けます。
各章対の全選択ケースPASS判定はモデル全体の36件が同じ実行で合格したことに基づきます。
packageの参照、領域の観測、予約時の配列添字が実際の観測へ影響する根拠を台帳に登録しました。

導入時のローカル検査は、ツール回帰793件と、統計・生成物・カタログ・クロス・章間表・仕分け・
組合せ台帳・日英資料・要求照合・要求カバレッジ・メタデータの13検査がPASSです。
メタデータ10,636件で新規問題0件（既知395件）、日英115組とローカルリンク52,839件も確認しました。
この未コミット変更に対するGitHub Checkと正式Nightlyは未実行です。

```sh
python3 -m unittest discover -s tools -p test_interaction_pkgnba.py
# 実行直前に上流mainを確認し、構成し直して最新kirimasimをビルドする
python3 tools/qualify_pkgnba.py --kirimasim /path/to/latest/kirimasim \
  --output my-results/pkgnba-qualification-new.json
python3 tools/run_kirimasim.py --kirimasim /path/to/latest/kirimasim -j 8 \
  --json my-results/pkgnba-native-new.json tests/gen/ch26/test_gen_cross_pkgnba_*.sv
python3 tools/run_verilator.py --verilator /path/to/verilator-5.052 --seed 1 -j 4 \
  --json my-results/pkgnba-verilator-new.json tests/gen/ch26/test_gen_cross_pkgnba_*.sv
```

<a id="package-change-observers"></a>

### package変数の変更通知と独立した観測プロセス

`package_change_observers@1`は、同じpackage変数を読む二つのモジュールと、別packageの同名変数を読む対照を組み合わせます。
[生成器](../generators/interaction_pkgwatch.py)は幅1/32/33/64/65/129、bit/logic、既知値/X/Z、
修飾名/ワイルドカードimport/明示import、スカラー/昇順配列/降順配列、ブロッキング/NBA、
全体/最下位ビットのイベント感度、論理等価/等価性によるwait条件を因子にします。
合法な直積2,592通りから**36件**を選び、2因子225目標・重点3因子122目標・必須6ケースを保持します。
選択件数は直積より約98.61%少なく、実行時間の削減率や一般的な最小性を保証するものではありません。
未対応を理由に合法な行を除いていません。

IEEE 1800-2023の26.3/26.4を結合先、9.4.2をイベント、9.4.3をwait、
9.2.2.2.1を関数内の外部参照を含むalways_comb感度、11.4.6を比較の根拠とします。
時刻零に全ビットを1へ初期化し、時刻1にイベント待機とwaitを登録、時刻2に登録後の状態を観測します。
最初の書込みは時刻5で、登録と変更の競合を避けます。
単一の書込みプロセスが5刻みで、最下位ビットのみ1、同値再書込み、全1またはX/Z、最上位ビットのみ1、
ゼロ、ゼロの再書込み、隣接要素の変更、対照packageの変更を行います。
直後には実際の入力と書込み対象だけを表示し、各1刻み後に観測プロセスの状態を読みます。
ブロッキング直後の新値とNBA予約直後の旧値を区別し、観測プロセス同士の実行順序は期待しません。

各観測モジュールは、関数経由でpackage変数を読むalways_combの値、イベント回数・最終通知時刻・通知時の全体値、
現在のwait条件、一回だけ完了するwaitの起床回数・時刻・保持値を出します。
幅が複数ビットなら、全1から最下位ビットのみ1への変化は全体の監視だけを起こします。
最下位ビット監視の最終通知値は、上位ビットだけが変わった後も古い全体値を保持し、現在値と区別できます。
logicのX/Zとゼロの論理等価はX、等価性は0で、ともにwaitを起こしません。
bitへのX/Z書込みはゼロへ変換されるため最初の起床は時刻15、logicは既知ゼロへ戻る時刻25です。
起床後に条件が偽へ戻っても、最初の起床履歴を保持します。
再書込みや隣接要素の更新で余計な通知がないこと、二つの観測先への通知、別packageの独立性と時刻40の後続進行も確認します。

[独立検算器](../tools/qualify_pkgwatch.py)は生成済みSVの型・参照先・関数・イベント式・wait式・
コールバック・実際の代入列と表示を解釈します。生成器の操作列・添字・参照期待値の関数は呼ばず、
全2,592通りで期待値と一致しました。観測プロセスの処理順を逆にしても出力は同じです。
共有するのは既存の[値デコーダ](../tools/qualify_pkgnba.py)のWordとliteralだけです。
一般的な並行スケジューラの証明ではなく、単一writerと読取り専用の独立した観測プロセスに限定します。
可変の監視添字、class、動的配列、独立writer間の順序、XからZへの直接遷移は対象外です。

[実行した対照と故障注入](../coverage/interaction-qualification/pkgwatch.json)は正常対照4件がPASS、
実際のSVを変更した故障8件すべてがコンパイル・正常終了の後に元の期待値との差として検出されました。
変更は関数のpackage参照先、通知先の欠落、全体イベントから部分選択への誤変更、通知回数の欠落、
早すぎるwait起床、誤った保持値、未知状態の欠落、NBAからブロッキングへの誤変更です。
元の刺激・期待値は保持し、故障ケースを固定suite件数へ加算しません。

固定Verilator 5.052の[seed 1](../coverage/interaction-results/cross79-pkgwatch-verilator5052-seed1.json)と
[seed 73](../coverage/interaction-results/cross79-pkgwatch-verilator5052-seed73.json)は各12 pass・24 knownです。
X/Zを使わない12件だけを固定版oracleへ登録し、実際のX/Z入力も表示する24件はbit宛先でもfourstateのままです。
[Icarus Verilog 13.0](../coverage/interaction-results/cross79-pkgwatch-icarus13.json)は36件ともコンパイル段階のknownです。
[元のSVの再実行](../coverage/interaction-qualification/pkgwatch-fixed-replays.json)に、X/Zの2件のVerilator出力と
2件のIcarus診断を保存しています。内部原因を断定せず、knownを正常対照や故障検出成功へ数えません。
入力や期待値、oracleを差異に合わせて弱めていません。

元の2件では、最初の既知値の入力表示にも差がありました。[X/Z入力だけを既知ゼロへ置換した診断用対照](../coverage/interaction-qualification/pkgwatch-known-input-controls.json)は、実際の変更済みSVを独立に解釈した期待値でkirimasimと固定Verilatorの両方に一致しました。元の失敗記録は保持し、これだけで内部原因を断定しません。この対照は固定suite、モデル件数、正常対照4件へ加算しません。

[ビルド・解析・安定性の記録](../coverage/interaction-qualification/pkgwatch-build.json)と
[全2,922件の単一実行](../coverage/interaction-results/cross79-kirimasim-a682e19e-pkgwatch.json)は、
直前に取得・構成・ビルドした上流main `a682e19e3238`、実バイナリ、未改変slang pin、runnerを識別します。
新規36件は解析成功・PASSで、従来2,886件の入力と状態分類は同じです。
全体は2,389 pass・529 unsupported・既存configの4 failです。本体コードの変更はありません。
章間表は9×26と4×26に全36件、11×26にlogicのX/Zを扱う12件、7×26に配列24件を対応付けます。
各章対の全選択ケースPASSは一つの実行でモデル全体36件の合格を必要とします。
規格要求との新しい対応付けや分母変更はありません。

導入時のローカル検査はツール回帰811件と整合性13項目が全PASSです。固定suiteは36件増えて10,672件、うち生成4,235件・生成器88個です。メタデータは新規問題0件・既知395件、日英115組とローカルリンク53,265件も確認しました。既存78モデルの計画と過去250実行の既存モデル集計、既存テストの入力・期待値は保持しています。GitHub Check・正式Nightlyは今回の変更では未実行です。

```sh
python3 -m unittest discover -s tools -p test_interaction_pkgwatch.py
# 実行直前に上流mainを確認し、最新kirimasimを再構成・ビルドする。
python3 tools/qualify_pkgwatch.py --kirimasim /path/to/latest/kirimasim \
  --output my-results/pkgwatch-qualification-new.json
python3 tools/run_kirimasim.py --kirimasim /path/to/latest/kirimasim -j 8 \
  --json my-results/pkgwatch-native-new.json tests/gen/ch26/test_gen_cross_pkgwatch_*.sv
python3 tools/run_verilator.py --verilator /path/to/verilator-5.052 --seed 1 -j 4 \
  --json my-results/pkgwatch-verilator-new.json tests/gen/ch26/test_gen_cross_pkgwatch_*.sv
python3 tools/run_icarus.py --iverilog-bin /path/to/iverilog-13/bin -j 4 \
  --json my-results/pkgwatch-icarus-new.json tests/gen/ch26/test_gen_cross_pkgwatch_*.sv
```

### モデル変更時の更新

モデルやテストを変えたときは、必要なケースを再実行して新しい証跡を保存してください。 古い結果の入力ハッシュだけを書き換えて合格を引き継いではいけません。

```sh
python3 generators/generate.py
# シミュレータで実行し、必要ならcoverage/interaction-results/へ新しいJSONを保存
python3 tools/interaction_coverage.py --update
python3 tools/interaction_coverage.py --check
python3 tools/chapter_cross_matrix.py --update
python3 tools/chapter_cross_matrix.py --check
python3 tools/chapter_cross_triage.py --update
python3 tools/chapter_cross_triage.py --check
python3 -m unittest discover -s tools -p test_interaction_coverage.py
```

生成テスト追加時はREADMEの統計、カタログ、条項別テスト数、要求照合一覧、要求カバレッジ、 二つの読み方と1800-2023の機能の台帳から作るレポート（`tools/interpretation_splits.py`・`tools/sv2023_features.py`の`--update`）の 生成物も通常どおり更新します。新しいクロスモデルは要求台帳の分母を変更しません。 章間の対応は[章間クロス検証マトリクス](chapter-cross-matrix.md)の台帳にも登録し、CSVを更新します。 [0セルの仕分け](chapter-cross-triage.md)に該当章対の既存検証や候補がある場合は、登録後の扱いを再確認します。 新規テストを要求カバレッジに算入するには、別途、刺激・観測・期待値と要求の対応を レビューして登録する必要があります。既存テスト、負例、期待値は維持します。

方式の背景は[NIST SP 800-142，実践的組合せテスト](https://csrc.nist.gov/pubs/sp/800/142/final) を参照してください。ここでは2因子だけで十分とは仮定せず、指定した3因子群と 必須ケースを併用します。

<a id="class-method-package-lookup"></a>

## クラスメソッド・package参照・保持した別名（第8章×第26章）

[interaction_class_import.py](../generators/interaction_class_import.py)の`class_method_package_lookup@1`で34件を追加しました。
因子の直積3,456通りから、packageの型幅がゼロになる192通りだけを除き、合法3,264通りを定義します。
選択34件で全因子対244組、重点3因子110組、必須6件を保持し、合法な全組合せから98.96%削減します。
因子は戻り値の幅（1/32/33/64/65/129）、bit/logic、符号、戻り値に対するpackageの幅、既知値/X/Z、
wildcard/明示/qualified/外側の名前解決、function/task、別名の保持/ハンドル再束縛です。

IEEE 1800-2023 §26.3のpackage修飾とスコープ内import、§8.6のオブジェクトごとのメソッド、
§8.7の割当て、§8.12のハンドル代入と新規割当てを組み合わせます。代入変換の根拠は§10.8・§11.8.2です。
importはメソッド内か外側moduleに置き、クラス直下には置きません。
メソッド内のimportはそのメソッドの`data`を参照元packageへ結び、修飾参照もそのpackageを選びます。
内側importがない場合は、クラスのプロパティが外側moduleのimportした同名宣言を隠します。
別メソッドとmodule自身の結合先も、それぞれ保持されることを確認します。

各テストで、初期化、プロパティ更新、package更新、任意のハンドル置換、保持した別名の更新、
外側package更新、独立オブジェクトの後続更新、既知値への回復の8段階を観測します。
各段階で両packageの値、3オブジェクトのプロパティ、型付きメソッド結果3個、ハンドルの同一性を照合します。
再束縛後も別名は元のオブジェクトを参照し、import経由の読出しは共通packageを参照します。
packageと結果の幅の違いで拡張・切詰めを、別オブジェクトと別packageで誤った共有を識別します。
操作は単一initialで行い、メソッドは時間を消費しないため、並行呼出しの順序を期待値に持ち込みません。

[独立検算器](../tools/qualify_class_import.py)は、実際のSVの宣言・import・メソッド・割当て・代入・呼出し・表示を解釈します。
生成器のビット列変換と操作スケジュールとは別に、整数の値/X/Zの各ビット面とオブジェクト識別で計算し、
全3,264プログラムが参照値と一致しました。保存SVの解釈中に生成器・参照・刺激の関数を呼ばない検査と、未知構文を拒否する検査を含みます。
[確認記録](../coverage/interaction-qualification/classimp-final.json)には、ネイティブの正常対照4件と、
**実際のSVへの8故障**も保持します。参照package、プロパティ参照、別名の対象、別メソッドのスコープ、
符号、参照元の幅、状態型、moduleへのimportの漏出を誤らせ、全て正常終了後の出力差で検出しました。
これらの補助実行を通常のPASS件数へ加算しません。

実行直前に上流mainを取得・構成・ビルドした`9113955914d8`の
[全クロス実行](../coverage/interaction-results/cross80-kirimasim-91139559-classimp-final.json)は、80モデル・2,956件で
**2,423 pass・529 unsupported・既存configの4 fail**です。追加34件は全て解析成功・PASSで、
従来2,922件の入力ハッシュ・状態分類は不変です。対応付けは115章対、全選択ケースPASSは53モデルです。
[ビルド記録](../coverage/interaction-qualification/classimp-build-final.json)に実行ファイル・依存の固定版・解析結果を記載しています。本体コードの変更はありません。

固定Verilator 5.052は、両seed（1/73）で元の同一入力に対して**18 pass・16 known**です。
knownの全16件はX/Z入力が必要で、bit型への変換を調べる8件も含みます。両seedともZ入力8件はビルド拒否、X入力8件は出力不一致でした。この2値での観測を4値動作の適合確認に使わず、16件にはVerilatorのoracleを登録しません。
固定Icarus 13.0は、package修飾付きの書込みで全34件のビルドを拒否し、knownとして保持します。
[固定版の確認記録](../coverage/interaction-qualification/classimp-fixed-replays-final.json)に各実行と実行ファイルを記録し、
4値を必要とせず固定Verilatorの両seedに一致した18件だけに、そのoracleを登録しています。
期待値は規格から独立に導いたままです。この導入時点では正式Check・Nightlyは未実行でした。
その後の[`fd140002`のCheck](https://github.com/kurochan001/kirimasim-tests/actions/runs/41852637183)は成功していますが、正式Nightlyはこのクラス×package追加前のままです。

[メタデータ修正の記録](../coverage/interaction-qualification/classimp-metadata-correction.json)に、bitのX/Zを使う8件の`fourstate`だけをnoからyesへ直した履歴を保持します。SV本体・期待値のバイト列は不変です。先行スナップショットは別に保持し、その8件のハッシュは古い証跡として扱います。最終実行は修正後のメタデータを使っています。


```sh
python3 tools/interaction_coverage.py --list-tests --model class_method_package_lookup
python3 -m unittest discover -s tools -p test_interaction_class_import.py
# 実行直前に本体の最新mainを取得・構成・ビルドし、未使用の証跡出力先を指定します。
python3 tools/qualify_class_import.py --kirimasim /path/to/latest-build/kirimasim \
  --output my-results/classimp-qualification-new.json
```

クラスの宣言場所は一つのmodule内に固定し、package内で宣言したクラス型は対象外です。
継承、staticメソッド、浅いコピー、null/GC、並行呼出し、時間制御、入出力の混合符号、クラス直下のimportは対象外です。
有限モデル一つの確認であり、クラス×package全体の網羅を示すものではありません。ランダムプロファイルや要求の対応付けも追加しません。

<a id="generated-subroutine-binding"></a>

## 生成スコープのサブルーチン・既定引数・配列状態（第13章×第27章・第7章×第27章）

[interaction_gensub.py](../generators/interaction_gensub.py)の`generated_subroutine_binding@1`で、合法2,304通りから選んだ36件を追加しました。
全因子対228組・重点3因子112組・必須6件を保持し、合法な全組合せから98.44%削減します。
因子は基底幅（1/32/33/64/65/129）、bit/logic、符号、if/case generate、既定/明示入力、function/task、呼出し順序、
既知値/X/Z、配列範囲の昇順/降順です。未対応による除外はありません。
未精査だった第13章×第27章・第7章×第27章を追加し、既存の第7章×第13章も補強します。

IEEE 1800-2023 §27.4の各ループ生成スコープの暗黙の局所パラメータと、§27.5の条件分岐を使います。
二つのインスタンスが各二つの生成要素を持ち、選択した分岐が局所幅・定数・配列境界・サブルーチンを宣言します。
§13.5.3に従い、省略引数を毎回、宣言スコープで評価します。入出力の変換は§13.5.2・§11.8.2、
固定配列の負・非零の添字を含む範囲は§7.4.2に基づきます。実際の境界問い合わせと要素更新で、その相互作用を観測します。

全ケースで、最初に既知値、次に既知値またはX/Zの二つの相を実行します。単一initialで全スコープを初期化し、
指定順に呼出した後、呼出し元の入力と一つの呼出し先要素を外部更新し、逆順で再呼出しします。
隣接要素だけの更新後にもプローブ呼出しと保持確認を行います。各段階で全スコープの実際の両境界、要素幅、局所更新定数、
対象/隣接要素の値、保持した型付き結果を表示します。functionの戻り値とtaskの出力を同じ広い変数へ渡し、
更新前の値と更新後の配列を別々に観測します。bit型への変換でもX/Z入力のタグを保持します。
並行プロセス間の呼出し順序には依存しません。

[独立解釈器](../tools/qualify_gensub.py)は、実際のSVのworkerパラメータ・ループ/条件生成・局所宣言・既定式・
サブルーチン文・呼出し元の代入・表示を読みます。各スコープを別に展開し、既存の独立な定数式評価器と値/X/Zのビット面の処理を再利用します。
生成器の配置・刺激・参照の関数は呼ばず、全2,304プログラムが参照値に一致しました。未知構文や範囲外アクセスも拒否します。
[確認記録](../coverage/interaction-qualification/gensub.json)には、正常対照4件と**実際のSVへの9故障**を保持します。
スコープ定数、既定値の要素、書込み要素、functionでの取得値、taskのcopy-out、戻り値の符号、生成幅、呼出し先、配列範囲の向きを誤らせ、
全て終了コード0の実行後の出力差で検出しました。コード・入力・バイナリのハッシュは確認前後で照合しています。
これらの補助実行や全合法行の解釈を、スイート件数・カバレッジへ加算しません。

実行直前に上流mainを取得・構成・ビルドした`162222153c57`の
[単一の全クロス実行](../coverage/interaction-results/cross81-kirimasim-16222215-gensub.json)は、81モデル・2,992件で
**2,459 pass・529 unsupported・既存configの4 fail**です。追加36件は解析成功・全PASS、従来2,956件の入力・状態分類は不変です。
対応は117章対、全選択ケースPASSは54モデルです。[ビルド記録](../coverage/interaction-qualification/gensub-build.json)に
本体revision・依存の固定版・バイナリの不変を保持しています。本体コードの変更はありません。

固定Icarus 13.0は、X/Zを使う24件を含めて36件すべて一致し、全件にその固定版oracleを登録しました。
固定Verilator 5.052のseed 1/73は、どちらも**11 pass・25 known**で、knownはX/Zの24件と既知値の不一致1件です。
[固定版の結果](../coverage/interaction-qualification/gensub-fixed-replays.json)を別に保持し、2値の出力を4値動作の確認として使いません。
既知値の1件は、33ビットの符号付きtask出力を36ビットの呼出し元変数へ渡すとき、両seedとも、期待した符号拡張に対して上位3ビットが0になります。
配列と隣接要素の観測値は一致し、差異は保持した結果に限られます。
[全出力の再現記録](../coverage/interaction-qualification/gensub-known-replays.json)には、両seed・元のIcarusの一致と、
期待値のバイト列が同じ[functionへの置換対照](../coverage/interaction-qualification/gensub-function-control/)を保持しています。
IcarusとVerilatorの両seedは、このfunction対照に一致しました。観測上の差をtaskのcopy-out経路へ絞る対照であり、
シミュレータ実装のソース解析、通常のPASS件数の追加、期待値を弱める根拠とはしません。

```sh
python3 tools/interaction_coverage.py --list-tests --model generated_subroutine_binding
python3 -m unittest discover -s tools -p test_interaction_gensub.py
# 実行直前に本体の最新mainを取得・構成・ビルドし、未使用の出力先を指定します。
python3 tools/qualify_gensub.py --kirimasim /path/to/latest-build/kirimasim \
  --output my-results/gensub-qualification-new.json
```

対象は二moduleインスタンスの各二つの生成要素、固定配列、ANSI形式のinput既定値、時間を消費しないautomaticサブルーチン、
既知の定数による分岐です。再帰・ref・並行性・時間制御・動的配列・オブジェクト経由の呼出し・既定値の関数による副作用は対象外です。
ランダムプロファイルや要求の対応付けは追加しません。新しいケースの正式Check・Nightlyは未実行です。

<a id="class-conditional-return"></a>

## クラスの条件選択・型付きの早期return・参照先の保持

[`interaction_class_select.py`](../generators/interaction_class_select.py)は`class_conditional_return@1`を実装します。
全1,296行が合法で、**因子対183組・重点3因子135組・必須6件**を保持する36件を選びます（件数を97.22%削減）。
因子は幅1/32/33/64/65/129、bit/logic、unsigned/signed、直呼び・virtual/非virtual、
if・通常case・条件演算子、既知値/X/Z、ハンドルの保持・再束縛です。
根拠はクラスの呼出し先とハンドル同一性（8.6、8.12、8.20）、条件演算子のマージ（11.4.11）、
代入の幅と符号拡張（11.8.2）、if/case（12.4、12.5）、functionのreturn（13.4.1）です。
未対応による除外や既存テストの変更はありません。

二つの派生オブジェクトは、data・backup・guardと基底/派生の別々の呼出し数を持つ基底クラスを共有します。
派生メソッドは基底メソッドと真偽の選択値を逆にし、XORによる更新定数も変えます。
直呼びとvirtualな基底ハンドルは派生側、非virtualな基底ハンドルは基底側を呼ぶ必要があります。
各本体は選択値を保存し、receiverのdataだけを更新して、保存した型付きの値を返します。
return後の文は実行しません。幅を広げたunsigned logicの受取先で、戻り値の符号拡張を観測します。
ifと通常caseはX/Z条件を偽側/defaultへ送り、条件演算子は対応するビットをマージします。
プロパティがbitでも条件はlogicに保つため、選択結果のbitへの変換を理由にfourstateを外すことはできません。

各ケースは既知値の相を先に実行し、次に既知値またはX/Zの相を実行します。保持した別名は最初にオブジェクトAを指します。
A/Bの呼出し、別名経由の外部更新、AのハンドルをBへ再束縛する選択、再束縛したハンドルと保持した別名からの呼出し、
guardだけの更新、反復呼出し、最終保持を通じて参照先と状態を観測します。
各段階で三つのハンドル、二つの同一性比較、全プロパティ、呼出し数・到達してはならない文の回数、保持した結果を表示します。
並行プロセスの実行順序やシミュレータの乱数値に観測を依存させません。

[`qualify_class_select.py`](../tools/qualify_class_select.py)は、実際のSVの宣言・ハンドルの静的型・virtual宣言・
制御文・型付き式・代入・呼出し・表示を独立に読みます。
既存の独立な値/X/Zのビット面とXORの評価器を再利用し、生成器の文字列による選択・参照関数は呼びません。
全1,296プログラムが参照値に一致し、未知構文や余分なプロセスを拒否します。
[`classsel.json`](../coverage/interaction-qualification/classsel.json)には正常対照5件と**実際のSVへの9故障**を保持します。
virtualの喪失、選択プロパティ、更新定数、返す取得値、return前への副作用移動、符号拡張の喪失、
未知条件マージの喪失、保持した別名、呼出し先receiverを誤らせます。
全て正常終了し、全故障を出力差で検出しました。確認中のコード・入力・ランナー・実行バイナリのハッシュは不変です。
補助実行を固定スイートのPASSや要求カバレッジへ加算しません。

実行直前にmainを取得・構成・ビルドしたkirimasim `162222153c57`の
[単一の全クロス実行](../coverage/interaction-results/cross82-kirimasim-16222215-classsel.json)は、82モデル・3,028件で
**2,495 pass・529 unsupported・既存configの4 fail**です。追加36件は解析成功・全PASSで、従来2,992件の入力ハッシュ・分類は不変です。
[`classsel-build.json`](../coverage/interaction-qualification/classsel-build.json)に実際のrevision・バイナリ・parseの結果を保持します。
章間表は119章対、全選択ケースPASSは55モデルです。第8章×第11章は全36件、
第8章×第12章はif/caseの24件だけに対応付けます。モデル全体の合格には同じ実行で全36件のPASSが必要です。

[固定版の比較](../coverage/interaction-qualification/classsel-fixed-replays.json)は、シミュレータごとに識別しています。
Verilator 5.052のseed 1/73は各**12 pass・24 known**です。両seedに一致した既知値の12件だけにoracleを登録します。
Xのケースは2値の未知値処理で出力が異なり、Zのケースはクラスメンバへのトライステート代入をビルド時に拒否します。
Icarus 13.0は、クラスハンドルの比較が未実装という診断で全36件のビルドを拒否します。
[保存入力の全出力再実行](../coverage/interaction-qualification/classsel-known-replays.json)には、代表X入力の両seedの全出力、
Zのビルド診断、Icarusの拒否と、変更していない期待値を保持します。
2値の観測を4値動作の確認には使いません。このX/Z入力の外部4値シミュレータでの確認は未確認で、
現在の証跡はnativeの一致と独立解釈です。knownの分類と期待値は維持します。

```sh
python3 tools/interaction_coverage.py --list-tests --model class_conditional_return
python3 -m unittest discover -s tools -p test_interaction_class_select.py
# native実行の直前に本体の最新mainを取得・構成・ビルドします。
python3 tools/qualify_class_select.py --kirimasim /path/to/latest-build/kirimasim \
  --output my-results/classsel-qualification-new.json
python3 tools/run_verilator.py --all --seed 1 \
  tests/gen/ch8/test_gen_cross_classsel_32_logic_s_virtual_if_known_rebind.sv
```

範囲は二つの派生オブジェクト、一段の継承、継承プロパティ、保持した別名、同じ符号の整数型、時間を消費しないautomatic functionです。
再帰・ref・nullの参照・プロパティの隠蔽・super・混合符号の演算・並行性・GC・大量生成は対象外です。
ランダムプロファイルは13のままで、要求の対応付け・本体コードは不変です。新しいケースの正式Check・Nightlyは未実行です。

<a id="generated-process-loop-transfer"></a>

## 生成プロセスのループ制御と局所配列の保持

[`interaction_genloop.py`](../generators/interaction_genloop.py)は`generated_process_loop_transfer@1`を定義します。
全**6,912行**が合法で、**因子対293組・重点3因子160組・必須6件**を保持する**36件**を選びます（件数を99.48%削減）。
因子は幅1/32/33/64/65/129、bit/logic、既知値/X/Z、for/while/repeat、break/continue、
head/middle/tail/miss、if/caseの生成、昇順/降順の範囲、長さ1/3です。
根拠はgenerate（27.4/27.5）、alwaysとエッジ（9.2.2.1/9.4.2）、ループと制御移動（12.7.1/12.7.2/12.7.4/12.8）、
アンパック範囲（7.4.2）、等価性の不一致（11.4.6）、状態型の変換（6.11.2）です。未対応による除外はありません。

異なるパラメータの二workerは、それぞれ二つの独立したposedgeプロセスを展開します。分岐とgenvarが幅と境界を決め、
負の昇順添字・非零の降順添字を含みます。論理位置順に配列を走査し、最下位ビットのマーカーでbreak/continueします。
logicのX/Zは!==0でヒットし、bit格納では先に0へ変換されるため条件が変わります。
while/repeatは条件による移動前に添字を進め、continueでも停止性を保ちます。forはヘッダで進めるため、
同じ要素まで読んだbreakでも最終添字は異なる場合があります。

各ケースは既知値・既知値またはX/Z・既知への回復の三相を実行し、それぞれ二回立ち上げます。
間にa0の先頭要素とb1のguardだけを変えます。全幅のXORによる入力更新では上位のZもXになるため、
単に最下位ビットだけを変えたとみなさず独立に計算します。次の立上りまでは前回の結果を保持します。
全要素、境界・幅、チェックサム、訪問/保持数と順序の重み、ヒット数、現在/最終添字、起動/完了数を各段階で読みます。
立下りと待機中には再実行されないことを確認します。各プロセスが自身の状態を所有し、独立writer間の競合はありません。

[`qualify_genloop.py`](../tools/qualify_genloop.py)は実際のSVのパラメータ・分岐・型・配列境界・エッジ宣言・
ループ文・制御移動・代入・表示を読みます。限定した整数ASTと独立な値/X/Zのビット面を使い、主生成器の配置・刺激・参照関数は呼びません。
全6,912プログラムが一致しました。[`genloop.json`](../coverage/interaction-qualification/genloop.json)は正常対照5件と、
生成幅、break/continueの喪失、誤ったマーカー要素、最終反復の欠落、集約の喪失、クロックエッジ、guard破損、範囲反転の9故障を記録します。
全て正常終了し、全故障を出力差で検出しました。コード・入力・ランナー・バイナリの前後ハッシュを照合し、補助実行を通常PASSへ加算しません。

上流mainを直前に取得・構成・ビルドした`50a897dee62a`では、[全3,064件の単一実行](../coverage/interaction-results/cross83-kirimasim-50a897de-genloop.json)で追加36件がparse成功・全PASSです。
全体は**2,531 pass・529 unsupported・既存configの4 fail**で、従来3,028件の入力ハッシュ・分類は不変です。
[`genloop-build.json`](../coverage/interaction-qualification/genloop-build.json)に実ビルドとparse結果を保持します。
83モデル・121章対・全選択ケースPASSは56モデルです。新規の第12章×第27章・第9章×第27章と、補強した第7章×第27章は全36件を使い、別実行の部分PASSを合成しません。

[固定版の比較](../coverage/interaction-qualification/genloop-fixed-replays.json)は、Icarus 13.0が**31 pass・5 known**で、X/Zの19件も一致します。
knownの5件は全てrepeat回数1で、break/continueがループにないというビルド診断で拒否されます。
[全診断と別の回数3対照](../coverage/interaction-qualification/genloop-known-replays.json)に元のケースを保持し、
独立に解釈した[対照SV・期待値](../coverage/interaction-qualification/genloop-repeat-controls/)は両制御移動でIcarusに一致します。
固定版の観測範囲を絞る対照であり、実装ソースを読んで内部原因や後続版の動作を断定するものではありません。
Verilator 5.052のseed 1/73は各**12 pass・24 known**です。Icarusに一致した31件にoracleを登録し、
既知値12件にはVerilatorのoracleも保持します。残るX/Zの5件は2値の結果だけで検証済みとはしません。
基点`19cd790a`の正式Check・Nightlyは成功しましたが、この追加36件はその範囲外です。

```sh
python3 tools/interaction_coverage.py --list-tests --model generated_process_loop_transfer
python3 -m unittest discover -s tools -p test_interaction_genloop.py
# native実行の直前に本体の最新mainを取得・構成・ビルドします。
python3 tools/qualify_genloop.py --kirimasim /path/to/latest-build/kirimasim \
  --output my-results/genloop-qualification-new.json
```

範囲は局所的な固定配列、一つの共有クロック、単一プロセス内の制御移動、有限のパラメータです。
符号付き演算・foreach・動的コンテナ・NBA・名前付きdisable・並行writer・可変階層添字は対象外です。
ランダムプロファイルは13のままで、要求の対応付け・本体実装は変更しません。

<a id="interface-array-query-walk"></a>

## interface内の配列問い合わせによる走査と型付き結果

[`interaction_ifquery.py`](../generators/interaction_ifquery.py)は`interface_array_query_walk@1`を定義します。
全**4,608行**が合法で、**因子対274組・重点3因子96組・必須6件**を保持する**36件**を選びます（件数を99.22%削減）。
因子は幅1/32/33/64/65/129、bit/logic、既知値/X/Z、アンパック範囲の昇順/降順、負/正の添字原点、
長さ1/3、次元の省略/明示、function/task、呼出し順ab/ba、packed範囲の昇順/降順です。
根拠はinterfaceとサブルーチン（25.2/25.7）、配列問い合わせ（20.7）、$bits（20.6.2）、
アンパック配列（7.4.2）、関数と引数（13.4/13.5）、bitへの変換（6.11.2）、シフト（11.4.10）です。未対応による除外はありません。

二つのinterfaceは、幅WとW+2、長さNとN+1、異なる原点と逆方向の範囲を持ちます。
各automatic function/taskが`at=$left(data)`から`$size(data)`回、`at-=$increment(data)`で走査します。
問い合わせは表示だけでなく、実際に読む要素と回数を決めます。packed次元の原点と方向も変わります。
配列の次元1はunpacked、次元2はpackedです。長さ1では宣言の向きによらず`$increment`は1です。
[実際の幅1のケース](../tests/gen/ch25/test_gen_cross_ifquery_1_bit_known_up_negative_one_default_function_ab_up.sv)では、
aの範囲は[-4:-4]で、最初の値は0です。1回だけ読んでチェックサム0、visited=1、weight=-4、terminal=-5となり、
末尾の反転後の再呼出しではチェックサム1になります。単に「昇順だからincrementは-1」と実装すると境界を誤ります。

チェックサムは各要素の前に1ビット左シフトし、その後で全幅XORします。要素の下位に位置を識別する値を入れ、
逆順走査でも同じ結果になり得る対称な刺激だけにしません。各呼出しはaccと添字を初期化し、
訪問数、添字の重み、最終添字、呼出し数、全幅チェックサムと戻り値/outputコピーを比較します。
結果は幅W+4のlogicへ格納し、aでは4ビット、bでは2ビットのゼロ拡張を観測します。

既知値・既知値またはX/Z・既知値への回復の三相で、指定順に呼び、毎回両実体の全要素と状態を読みます。
その後aの末尾要素だけを反転し、bのguardだけを反転します。入力変更直後も計算済みの結果は保持され、
逆順の再呼出しでのみ更新されます。logicのX/Z、格納時に0になるbit、反転時にZがXになることも区別します。
最後の同一状態の観測は、時間経過やクロックエッジの検証を意味しません。

[`qualify_ifquery.py`](../tools/qualify_ifquery.py)は実際の宣言・インスタンスのパラメータ・問い合わせ・式・
ループ・呼出し先・表示を読み、独立な値/X/Zのビット面と限定した整数ASTで解釈します。
主生成器の配置・刺激・参照・問い合わせ計算関数は使いません。全4,608プログラムが一致しました。
[`ifquery.json`](../coverage/interaction-qualification/ifquery.json)は正常対照5件と、幅・走査方向・最終要素の欠落・
シフトの欠落・集約の喪失・最終添字・呼出し数・呼出し先・guardの9故障を実際のSVへ入れた実行を記録します。
全て正常終了し、全故障を出力差で検出しました。コード・入力・ランナー・バイナリの前後ハッシュを照合し、補助実行を通常PASSへ加算しません。

最新mainを直前に取得・構成・ビルドした`50a897dee62a`では、[単一の全3,100件の実行](../coverage/interaction-results/cross84-kirimasim-50a897de-ifquery.json)で追加36件がparse成功・全PASSです。
全体は**2,567 pass・529 unsupported・既存configの4 fail**で、従来3,064件の入力・分類は不変です。
[`ifquery-build.json`](../coverage/interaction-qualification/ifquery-build.json)に実際のビルドとparse結果を記録します。
第7×25・20×25・13×20章はそれぞれ全36件を対応付け、84モデル・124章対・全選択ケースPASSは57モデルです。

[固定版比較](../coverage/interaction-qualification/ifquery-fixed-replays.json)はIcarus 13.0が**36 pass**で、X/Zを使う24件も一致します。
Verilator 5.052のseed 1は**12 pass・24 known**、73は**13 pass・23 known**です。
両seedで一致した既知値12件にだけVerilatorのoracleを登録します。
seed 73で追加一致した`33_bit_x_up_negative_one_explicit_function_ab_down`はbitへのX変換を含み、
2値の乱数化結果がこのseedで一致した観測であって、4値動作を検証済みとはしません。Icarusは同じ保存SV・期待値に一致しています。
36件全てにIcarusのoracleを登録し、既存oracle・期待値・既存ケースは変更しません。
基点19cd790aの正式Check・Nightlyは追加前の82モデルが対象で、今回と生成ループの計72件は未実行です。

```sh
python3 tools/interaction_coverage.py --list-tests --model interface_array_query_walk
python3 -m unittest discover -s tools -p test_interaction_ifquery.py
# native実行の直前に本体の最新mainを取得・構成・ビルドします。
python3 tools/qualify_ifquery.py --kirimasim /path/to/latest-build/kirimasim \
  --output my-results/ifquery-qualification-new.json
python3 tools/run_icarus.py --iverilog-bin /path/to/icarus/bin \
  --json my-results/ifquery-icarus-new.json tests/gen/ch25/test_gen_cross_ifquery_*.sv
python3 tools/run_verilator.py --all --seed 73 \
  --json my-results/ifquery-verilator-new.json tests/gen/ch25/test_gen_cross_ifquery_*.sv
```

対象は固定の一段unpacked配列、unsignedの一段packed要素、直接の階層呼出し、一つのinitialです。
interfaceポート・modport・virtual interface・動的配列・符号付き演算・並行呼出し・時間制御・refは対象外です。
一般的な配列問い合わせ・interface全体の完了を意味しません。要求の対応付け・本体コード・ランダム13プロファイルは不変です。

<a id="generated-constant-expression-shape"></a>

## 定数式の型と文脈幅によるgenerate形状

[`interaction_genexpr.py`](../generators/interaction_genexpr.py)は`generated_constant_expression_shape@1`を定義します。
全**6,912行**が合法で、**因子対297組・重点3因子132組・必須6件**を保持する**36件**を選びます（件数を99.48%削減）。
因子は幅1/32/33/64/65/129、bit/logic、実行時の既知値/X/Z、左右それぞれのsigned/unsigned、結果の宣言符号、
同幅/一つ広い代入文脈、加算/XOR/条件演算子、if/case generate、名前/位置によるパラメータ指定です。
根拠は式の幅・符号（11.8.2）、算術・関係・ビット・条件演算（11.4.3/11.4.4/11.4.8/11.4.11）、
generate（27.4/27.5）、$bits（20.6.2）、bit変換（6.11.2）です。未対応による除外はありません。
主題章はgenerateです。生成器の`CHAPTER=27`、先頭の`:lrm:`条項27.4、章間台帳の`primary_chapter=27`を揃え、重点テストと章間表のゲートで整合性を検査します。

二つのmoduleはSELECT=0/1です。定数Aは最上位だけが1または値1、Bは全ビット1とし、両オペランドは同じ幅で独立に符号を選びます。
型付きlocalparam Eの代入文脈が式の計算幅を決めます。このモデルの三演算は、両オペランドがsignedのときだけ符号拡張します。
格納先Eの宣言がsignedであることだけでは、mixed-sign式を符号拡張しません。格納後のEの宣言符号は、負判定と十進表示を決めます。

[実際の幅1のケース](../tests/gen/ch27/test_gen_cross_genexpr_1_bit_known_s_s_s_wide_add_if_named.sv)では、
AもBもsignedの1'b1、つまり-1です。2ビットの代入文脈で加算するためEは2'b10（-2）となり、NEG=1、COUNT=3です。
先に1ビットで加算して0にしてから幅を広げる計算ではありません。同幅の文脈ではE=1'b0、NEG=0、COUNT=1になります。
この違いで生成する分岐と実際の階層の個数が変わります。

Eの最上位と最下位から個数を1〜4へ制限し、`BASE+1+($bits(E)%3)`で基底の生成幅を決め、genvarで要素ごとの幅も増やします。
$bitsは1の個数ではなく型のビット数で、表示だけでなく実際の形状計算に使います。
if/caseの分岐は異なるKIND/TAGを持ち、各生成要素は独立したraw・guard・全幅XORの連続代入結果を持ちます。
Eのビット列・十進値・負判定・生成個数・基底幅・各要素の実際の幅と全語を観測します。

既知値・既知値またはX/Z・既知値への回復の三相で、全要素へ刺激を設定して1時刻単位待ちます。
次にaの先頭入力だけ、続いてbの末尾guardだけを更新し、その都度全要素と別実体の保持を読みます。
bitへのX/Z変換と、全幅XORによるZ→Xを区別します。X/Zは実行時刺激に限り、定数式とgenerate条件は既知値です。
未知のgenerate条件、全ての定数演算、全ビット位置の独立網羅を検証したとはみなしません。

[`qualify_genexpr.py`](../tools/qualify_genexpr.py)は、実際のtypedef・localparam・型付き式・パラメータ指定・分岐・
generateループ・連続代入・書込み・表示を読みます。独立なビット面と限定した整数ASTで文脈幅・共通符号・格納後の符号を計算し、
主生成器の定数・形状・刺激・参照関数は使いません。全6,912プログラムが一致しました。
[`genexpr.json`](../coverage/interaction-qualification/genexpr.json)は正常対照5件と、オペランド符号・結果宣言符号・文脈幅・演算・
$bitsの参照先・分岐定数・パラメータ指定・連続代入マスク・書込み先の9故障を実際のSVへ入れた実行を保持します。
全て正常終了し、全故障を出力差で検出しました。補助実行を通常PASSへ加算しません。

最新mainを直前に取得・構成・ビルドした`92001039e896`では、[単一の全3,136件の実行](../coverage/interaction-results/cross85-kirimasim-92001039-genexpr.json)で追加36件がparse成功・全PASSです。
全体は**2,603 pass・529 unsupported・既存configの4 fail**で、従来3,100件の入力・分類は不変です。
[`genexpr-build.json`](../coverage/interaction-qualification/genexpr-build.json)にビルドとparse結果を保持します。
実ビルドと同じハッシュのバイナリを固定して使い、共有作業領域での後続ビルドから分離しています。
コード・入力・ランナー・実行バイナリの前後ハッシュを照合しています。

[固定版の比較](../coverage/interaction-qualification/genexpr-fixed-replays.json)は、Icarus 13.0が**36 pass**で、X/Zの24入力も一致します。
Verilator 5.052のseed 1/73は各**12 pass・24 known**です。全36件にIcarusのoracleを登録し、両seedで一致した既知値12件にだけVerilatorも登録します。
2値の結果でX/Zを検証済みとはせず、既存の期待値・分類処理・seedは変更しません。
第11×27章・第20×27章に各36件を対応付け、85モデル・126章対・全選択ケースPASSは58モデルです。
[基点8df0dde9のCheck](../coverage/interaction-qualification/check-8df0dde9-20261105.json)は前回までが対象で、この36件はCheck・Nightlyでは未実行です。

```sh
python3 tools/interaction_coverage.py --list-tests --model generated_constant_expression_shape
python3 -m unittest discover -s tools -p test_interaction_genexpr.py
# native実行直前に本体の最新mainを取得・構成・ビルドします。
python3 tools/qualify_genexpr.py --kirimasim /path/to/latest-build/kirimasim \
  --output my-results/genexpr-qualification-new.json
python3 tools/run_icarus.py --iverilog-bin /path/to/icarus/bin \
  --json my-results/genexpr-icarus-new.json tests/gen/ch27/test_gen_cross_genexpr_*.sv
python3 tools/run_verilator.py --all --seed 73 \
  --json my-results/genexpr-verilator-new.json tests/gen/ch27/test_gen_cross_genexpr_*.sv
```

対象は既知の型付き定数、加算/XOR/条件演算子、有限のif/caseとgenerateループ、直接の階層参照と単一initialです。
config・defparam・可変階層添字・未知の定数条件・符号付きruntime演算は対象外です。
既存の回帰・要求対応付け・本体コード・ランダム13プロファイルは不変です。

<a id="formatted-scan-partial-write"></a>

## 書式付き読取りの途中停止と部分書込みの保持

[`interaction_scansel.py`](../generators/interaction_scansel.py)は`formatted_scan_partial_write@1`を定義します。
直積6,912行のうち、whole対象では使わないplacementのhigh 1,152行をlowへ代表化し、**合法5,760行**を対象にします。
未対応や過去のPASSによる除外ではありません。**因子対292組・重点3因子142組・必須6件**を保持する**36件**を選びます（代表化後から99.38%削減）。
因子は幅1/32/33/64/65/129、bit/logic、既知値/X/Z数字、bin/hex、全成功/先頭の余分な文字/第二変換不一致/空入力、
whole/+:型/-:型の格納先、対象/格納語からのフィールド幅、低位/高位の配置、literal/runtimeの書式です。
根拠は読取り（21.3.4.3）、書式文字列の生成（21.3.3）、部分選択（11.5.1）、$bits（20.6.2）、2値変換（6.11.2）です。
生成器のCHAPTER、先頭の:lrm:条項、章間台帳の主題章は全て21へ揃えます。

二つの格納先は幅WとW+1で、部分選択では幅W+7のwa/wbへ埋め込みます。
低位/高位、+:と-:を区別し、全変数a/b/wa/wbと選択ビューを毎回読みます。成功した部分だけの比較では、
走査が格納語全体を上書きして非選択ビットを壊した不具合を見逃すためです。
実行時書式の先頭フィールド幅は、実際の対象またはwaへの$bitsから作ります。literalは同じ内容を呼出しへ直接埋めます。
書式の幅は**最大文字数**です。例えば説明用の`%2h`はa5という2文字から8ビットを読みます。格納先が4ビットなら低位の5だけを格納します。
$bitsを数値の選び方に使っても、hexのフィールド幅がビット数になるわけではありません。

説明用に、8'hA5の下位4ビット、別の出力8'h5A、marker=-91を考えます。
`0011|!|7`を`%4b|%b|%d`で読むと、一つ目だけ成功し、戻り値1・格納語8'hA3・別の出力8'h5A・marker=-91です。
空入力なら戻り値-1で何も書きません。先頭が`00111|...`なら最大4文字の後に余った1で区切り文字との一致が止まり、後続出力を保持します。
この例は説明用で、固定スイートの追加件数には含めません。

各ケースは既知値・既知値またはX/Z・既知値への回復の三相で、指定した試行と、その直後の全成功の再呼出しを行います。
値を初期化し直さず、変換済みの先頭・未変換の後続・以前のmarkerを保持する履歴を検査します。最後に走査対象外のguardだけを変えます。
入力は既知ASCIIのx/z文字であり、string自体のビットが未知なのではありません。logicへのX/Z格納と、bitなら0になる変換を区別し、bitでもfourstateを指定します。

[`qualify_scansel.py`](../tools/qualify_scansel.py)は実際の宣言・文字列連結・$bits・書式生成・呼出し・選択範囲・表示を読みます。
独立した文字カーソルで最大幅と変換/区切りの停止を処理し、値/X/Zのビット面で選択領域だけを書き戻します。主生成器の刺激・参照・変換・添字関数は使いません。
全5,760プログラムが一致しました。[`scansel.json`](../coverage/interaction-qualification/scansel.json)には正常対照6件と、
問い合わせ先・選択位置・格納先・失敗後の語/markerの破壊・部分保持の喪失・literalの幅・guard更新先・入力数字の9故障を記録します。
全て正常終了し、全故障を出力差で検出しました。補助実行を通常PASSへ加算しません。

最新mainを直前に取得・構成・ビルドした`6f5c69841228`では、[単一の全3,172件の実行](../coverage/interaction-results/cross86-kirimasim-6f5c6984-scansel.json)で追加36件がparse成功・全PASSです。
全体は2,639 pass・529 unsupported・既存configの4 fail、従来3,136件の入力・分類は不変です。
[`scansel-build.json`](../coverage/interaction-qualification/scansel-build.json)に版・バイナリ指紋・parse結果を保持し、実ビルドと同じハッシュのバイナリを固定して実行します。
コード・入力・runner・バイナリの前後ハッシュを照合します。第11×21章は部分選択24件、第20×21章はruntime書式12件に限定し、
モデル全体のPASSには全36件の同時成功が必要です。86モデル・128章対・全選択ケースPASSは59モデルです。

[固定版比較](../coverage/interaction-qualification/scansel-fixed-replays.json)はIcarus 13.0が**17 pass・19 known**です。
一致した17件（うちX/Zは9件）だけにIcarusのoracleを登録します。差はruntime書式の12件と、literalでbitへX/Zを格納する7件です。
[全19件の出力と診断](../coverage/interaction-qualification/scansel-known-replays.json)を保持し、再実行では17件が正常終了、2件はreturncode -10/-11を観測しました。
[別のliteral書式対照](../coverage/interaction-qualification/scansel-literal-controls/)は保存入力と期待値を保持し、書式引数だけを変えた12件で、7件が一致、bit/X/Zの5件には差が残ります。
元の失敗を対照の成功で上書きしたり、スイートの合格へ加算したりしません。

Verilator 5.052のseed 1/73は各**3 pass・33 known**です。両seedで一致した既知値2件だけにoracleを登録します。
追加1件のbit/X入力の一致は記録しますが、logicの4値動作の根拠へ流用しません。
同じ保存SVの再実行で、runtime書式の構文拒否、literalの64ビット選択の生成C++ビルド失敗、129ビット選択の出力差の3例を全診断付きで保持します。
実装ソースを読んで内部原因を断定せず、規格に基づく期待値・seed・既存の分類を維持します。今回の36件は正式Check・Nightlyでは未実行です。

```sh
python3 tools/interaction_coverage.py --list-tests --model formatted_scan_partial_write
python3 -m unittest discover -s tools -p test_interaction_scansel.py
# native実行の直前に本体の最新mainを取得・構成・ビルドします。
python3 tools/qualify_scansel.py --kirimasim /path/to/latest-build/kirimasim \
  --output my-results/scansel-qualification-new.json
python3 tools/run_icarus.py --iverilog-bin /path/to/icarus/bin \
  --json my-results/scansel-icarus-new.json tests/gen/ch21/test_gen_cross_scansel_*.sv
python3 tools/run_verilator.py --all --seed 73 \
  --json my-results/scansel-verilator-new.json tests/gen/ch21/test_gen_cross_scansel_*.sv
```

対象は固定した選択添字、先頭bin/hex・第二binary・第三decimalの三変換、既知のASCII文字列、単一initial、有限の入力列です。
可変添字・変換抑制・既知数字とX/Zの混在・空白やNULの境界・短いX/Z数字の拡張・実数・ファイルI/O・並行性は対象外です。
要求対応付け・既存テスト・本体コード・ランダム13プロファイルは不変です。

<a id="program-task-frame-lifetime"></a>

## programの終了とautomatic taskの局所値・出力コピー（2026-11-06）

[`interaction_progframe.py`](../generators/interaction_progframe.py)は`program_task_frame_lifetime@1`を定義します。
第13章×第24章には全36件、第12章×第24章には`completion=return`の8件を対応付けます。
単にprogram内にtaskを書くためではなく、終了範囲と復帰方法が実際の出力コピー・呼出し履歴を変えるための対応です。
[呼出しごとの局所値とコピーアウト](glossary.md#9-クロステストで使う言語機能)も参照してください。

### 因子と選択

幅1/32/33/64/65/129、bit/logic、既知/X/Z、unsigned/signed、output/inout、
スカラー/固定配列要素、最初の復帰前/復帰の間/自然終了、endtask/早期return、呼出し順ab/baを交差します。
全3,456行が合法です。36件で全因子対249目標・重点3因子100目標・必須6件を保持します（件数98.96%削減）。
重点群は幅×状態型×入力、終了時期×引数方向×復帰方法、符号×引数方向×格納先、
終了時期×復帰方法×順序、幅×符号×引数方向、格納先×引数方向×順序です。
未対応を理由に分母から除外しません。2因子の100%は全3,456行の実行済みを意味しません。
[数字の読み方](faq.md#q28-why-not-simply-cross-every-feature)を参照してください。

### 刺激・観測・期待値

同じmodule内の独立したprogram `p`と`q`が、automatic taskをそれぞれ二つ重ねて呼び出します。
開始は1/3、復帰は7/11です。時刻5で元入力と実引数を書き換え、呼出し時に取得した入力・inoutと局所変数が保持されるかを調べます。
`p`だけが6または9で`$exit`する場合と、自然終了する場合を分けます。
正常なendtaskとtaskの早期returnは出力を戻し、後者ではreturn後の文を実行しません。
途中終了したtaskは出力を戻さず、`p`の終了が`q`へ影響しないことも照合します。

実引数は仮引数より3ビット広いlogicで、符号拡張・切詰めと配列の隣接要素も全幅で観測します。
時刻12の既知値への更新後、生存programは同じtaskを再呼出しし、13で復帰します。
回数を初期化せず、元のX/Zを保持した別呼出しと既知値への回復を区別します。

実在する[幅1・output・途中終了のケース](../tests/gen/ch24/test_gen_cross_progframe_1_bit_known_u_output_scalar_before_end_ab.sv)では、
1で取得した`sampled=1`に対してtask内の`result`は0になります。
これは仮引数の値であり、まだ4ビットの実引数へ書き戻しません。5の更新後、`p_a=1011`です。
6で`p`が終了するため、8の観測でも`p_a=1011`を保持します。生存する`q`は7で正常復帰し、`q_a=0000`になります。
[期待出力](../tests/gen/ch24/test_gen_cross_progframe_1_bit_known_u_output_scalar_before_end_ab.expected)の`entry_first`、`refresh`、`first_return`を順に追えます。

### 競合を避ける範囲と独立確認

出力はmoduleの監視だけで行い、通常の復帰・終了とは異なる時刻で観測します。
12のmoduleによる更新・表示はActive、programからの再呼出しはReactiveで、更新後の値を取得します。
相手programのinitialは20まで待ち、moduleは15で明示終了します。暗黙の全体終了は通常ケースの対象外です。
ref、可変添字、NBA、join_none、再帰、static task、同時刻に競合するwriterは対象外です。

[`qualify_progframe.py`](../tools/qualify_progframe.py)は生成済みSVの型・宣言・task文・呼出し先・待ち時間・表示を解釈します。
独立した値/X/Zマスク、呼出しごとのフレーム、Active/Reactiveのイベント列を使い、主モデルの入力生成・期待値関数を呼びません。
全3,456行で期待値と一致しました。[補助証跡](../coverage/interaction-qualification/progframe.json)には、正常対照6件と実行できるSVの誤り9件を保持します。
終了の除去・遅延、returnから$exitへの置換、return除去、コピーアウト除去、符号拡張の破壊、入力・出力先の誤り、局所値の再取得を、
すべて正常終了後の出力差として検出しました。これら15実行は固定suite・要求・章間表の件数へ加算しません。

### 実行結果と限界

直前にmainを取得・構成・ビルドしたkirimasim `6f5c69841228`の[全3,208件の単一実行](../coverage/interaction-results/cross87-kirimasim-6f5c6984-progframe.json)では、
新規36件が解析成功・全PASSです。従来3,172件の入力と状態分類は不変で、全体は2,675 pass・529 unsupported・既存configの4 failです。
[ビルド記録](../coverage/interaction-qualification/progframe-build.json)に版・バイナリ指紋・解析結果を保持します。
87モデル・130章対・全選択ケースPASSは60モデルです。一つのモデルの合格には、同じ保存実行で全36件の成功が必要です。

[固定版比較](../coverage/interaction-qualification/progframe-fixed-replays.json)は、Icarus 13.0が6 pass・30 knownです。
自然終了の一致6件だけにoracleを付けました。残る30件は再現時にコンパイル成功後、`$exit`未定義で実行を拒否しました。
Reactiveの割当てについても警告があるため、6件の一致をprogram領域全般の保証とはしません。
Verilator 5.052は両seedとも36 knownで、既知入力の比較でもmodule内program宣言を未対応として拒否しました。
[全30件のIcarus診断とVerilatorの代表再現](../coverage/interaction-qualification/progframe-known-replays.json)を保存しています。
X/Zはbitへの変換もfourstateとして保持し、2値の一致や多数決で規格期待値を変更しません。

suiteは36件増えて10,958件、生成4,521件・96生成器です。要求への新規対応付けはなく、要求の分母・確認率と13ランダムプロファイルは維持します。
今回の追加はローカル確認で、正式Check・Nightlyは未実行です。確認済みCheckは追加前の86モデル、正式Nightlyは82モデルです。

### 再実行

保存したSVと期待値をそのまま使います。補助証跡の出力先には未使用のパスを指定してください。
本体は[最新コミットの取得とビルド手順](../README.ja.md#kirimasim)に従って準備します。

```sh
python3 -m unittest discover -s tools -p test_interaction_progframe.py
python3 tools/run_kirimasim.py --kirimasim /path/to/latest-build/kirimasim -j 8 \
  --json my-results/progframe-native-new.json tests/gen/ch24/test_gen_cross_progframe_*.sv
python3 tools/qualify_progframe.py --kirimasim /path/to/latest-build/kirimasim \
  --output my-results/progframe-qualification-new.json
python3 tools/run_icarus.py --iverilog-bin /path/to/icarus/bin -j 4 \
  --json my-results/progframe-icarus-new.json tests/gen/ch24/test_gen_cross_progframe_*.sv
python3 tools/run_verilator.py --all --seed 1 -j 3 \
  --json my-results/progframe-verilator-new.json tests/gen/ch24/test_gen_cross_progframe_*.sv
```

<a id="package-array-query-scope"></a>

## packageの配列問い合わせと名前解決（2026-11-06）

[`interaction_pkgquery.py`](../generators/interaction_pkgquery.py)は`package_array_query_scope@1`を定義します。
第20章×第26章には全36件を対応付けます。packageを置いただけではなく、関数内の名前解決が問い合わせ対象の型・寸法を決め、
走査する要素と結果を変えることを確認します。関数は呼出しと観測のための器であり、章対を水増しする根拠にしません。
[スコープと名前の隠蔽](glossary.md#9-クロステストで使う言語機能)も参照してください。

### 因子・選択と対象範囲

幅1/32/33/64/65/129、bit/logic、既知/X/Z、昇順/降順、負/正の添字原点、長さ1/3、
明示import/ワイルドカードimport/修飾参照、第一/第二package、省略次元/明示次元1を交差します。
全3,456行が合法です。36件で全因子対249目標・重点3因子118目標・必須6件を保持します（件数98.96%削減）。
重点群は幅×状態型×入力、参照方法×選択package×次元指定、向き×原点×長さ、
幅×選択package×参照方法、向き×長さ×選択package、参照方法×入力×次元指定です。
未対応を理由に分母から除外しません。[2因子100%の確認範囲](faq.md#q28-why-not-simply-cross-every-feature)を参照してください。

二packageは同名配列`data`を持ち、幅W/W+2、長さ1/3と2/4、異なる原点と逆向きの範囲を使います。
二つの呼出し元moduleにも、幅W+5/W+7・長さ5の別の`data[7:11]`があります。
automatic function内の明示importまたはワイルドカードimportが、外側の同名ローカル配列より内側で参照先を決めます。
修飾参照はpackageを直接指定します。export、動的配列、符号付き演算、task、時間制御、並行呼出しは対象外です。

### 問い合わせが実際の値を変える仕組み

関数は`$left(data)`から開始し、`$size(data)`回走査して、各回で`$increment(data)`を引きます。
単一要素のincrementは1です。集計は`acc=(acc << 1) ^ data[at]`で、型へ格納するたびに幅と状態型を適用します。
要素の総和だけでなく順序依存の全幅チェックサム、訪問数、添字の重み付き和、終端添字を観測します。
戻り値とchecksumは、基準幅より5ビット広いlogicへ格納し、上位ビットも照合します。

`$bits`・`$dimensions`・`$unpacked_dimensions`、両次元のleft/right/low/high/increment/sizeを関数内で記録します。
たとえば[幅1の実在ケース](../tests/gen/ch26/test_gen_cross_pkgquery_1_bit_known_up_negative_one_explicit_first_default.sv)では、
選択した`first_pkg::data[-4:-4]`は1ビット×1要素です。最初の呼出し後はbits=1、size=1、left=right=-4、
increment=1、visited=1、terminal=-5です。時相0の要素は0なので、6ビットへ広げた結果も000000です。
同名の`a.data[7:11]`は6ビット×5要素で、bits=30・size=5です。ローカル配列を誤って問い合わせると、値が偶然同じでも寸法と訪問数が異なります。
[期待出力](../tests/gen/ch26/test_gen_cross_pkgquery_1_bit_known_up_negative_one_explicit_first_default.expected)の`before`と`first0`を順に追えます。

### 状態の保持と独立検算

既知値、既知またはX/Z、既知値への回復の三相で、二つのmoduleから順に呼び出します。
まず非選択packageの末尾だけを更新し、再呼出ししても選択先の問い合わせと結果が変わらないことを確認します。
次に選択packageの末尾と両moduleの別々のローカル要素だけを更新し、逆順で再呼出しします。
呼ばれる前の結果を保持し、全配列要素・全幅の結果・呼出し回数を各操作後に表示します。最終的な呼出し回数はa=9、b=6です。
X/Zからbitへの変換もfourstateとして残し、回復時にも履歴とローカル値を初期化しません。

[`qualify_pkgquery.py`](../tools/qualify_pkgquery.py)は、実際のpackage宣言、型、範囲、関数内import、修飾参照、
問い合わせの引数、走査文、書込み先と表示を読みます。別の型付き配列と値/X/Zマスクを使い、
主モデルのlayout・刺激・問い合わせ値・期待値の関数を呼ばず、全3,456プログラムを照合しました。
[補助証跡](../coverage/interaction-qualification/pkgquery.json)の正常対照6件と誤ったSVの9件は、すべて正常終了しています。
importの除去・誤ったpackage、逆走査・走査不足、シフトの欠落、次元の取り違え、呼出し先の取り違え、
ローカル値の破壊、問い合わせの対象誤りを、すべて出力差で検出しました。補助15実行は固定suiteや章間表へ加算しません。

### 結果と確認の限界

実行直前に上流mainを取得・構成・ビルドしたkirimasim `6f5c69841228`の[単一の全3,244件](../coverage/interaction-results/cross88-kirimasim-6f5c6984-pkgquery.json)では、
新規36件がすべて解析成功・PASSです。従来3,208件の入力と状態分類は不変で、全体は2,711 pass・529 unsupported・既存configの4 failです。
[ビルド記録](../coverage/interaction-qualification/pkgquery-build.json)は本体revision、同一バイナリの指紋と解析結果を保持します。
全体は88モデル・131章対・全選択ケースPASSは61モデルです。一つのモデルの成功には、同じ実行で全36件の成功が必要です。

[固定版比較](../coverage/interaction-qualification/pkgquery-fixed-replays.json)では、Icarus 13.0は36件すべてビルド拒否・knownです。
[元の全36件の診断](../coverage/interaction-qualification/pkgquery-known-replays.json)を保持し、package配列への修飾名付き書込み位置でのsyntax errorを観測しました。
シミュレータのソースコードは読んでおらず、この観測だけで内部原因や問い合わせ機能全般の未対応を断定しません。
Verilator 5.052はseed 1が12 pass・24 known、seed 73が13 pass・23 knownです。
両seedで一致した既知入力12件だけにoracleを付けました。seed 73で一致したbit/Xの1件は4状態の確認に使いません。
代表的なlogic/X・logic/Z・bit/Zと、このbit/Xの同一入力を両seedで保存し、元の期待値と診断を維持しています。
外部シミュレータによる全4状態ケースの確認は未確認です。多数決や2値での偶然の一致では期待値を変更しません。

suiteは36件増えて10,994件、生成4,557件・97生成器です。要求の新規対応付けはなく、要求の分母・確認率と13ランダムプロファイルは維持します。
今回の追加はローカル確認で、正式Check・Nightlyでは未実行です。

### 再実行

保存済みSVと期待値を使います。本体は[最新コミットの取得・ビルド手順](../README.ja.md#kirimasim)に従って準備します。
補助証跡の出力先には未使用のパスを指定してください。

```sh
python3 -m unittest discover -s tools -p test_interaction_pkgquery.py
python3 tools/run_kirimasim.py --kirimasim /path/to/latest-build/kirimasim -j 8 \
  --json my-results/pkgquery-native-new.json tests/gen/ch26/test_gen_cross_pkgquery_*.sv
python3 tools/qualify_pkgquery.py --kirimasim /path/to/latest-build/kirimasim \
  --output my-results/pkgquery-qualification-new.json
python3 tools/run_icarus.py --iverilog-bin /path/to/icarus/bin -j 4 \
  --json my-results/pkgquery-icarus-new.json tests/gen/ch26/test_gen_cross_pkgquery_*.sv
python3 tools/run_verilator.py --all --seed 1 -j 3 \
  --json my-results/pkgquery-verilator-new.json tests/gen/ch26/test_gen_cross_pkgquery_*.sv
```

<a id="named-event-loop-transfer"></a>

## 名前付きイベントとループ制御（2026-11-06）

[`interaction_eventflow.py`](../generators/interaction_eventflow.py)は`named_event_loop_transfer@1`を定義します。
第12章×第15章にはskip/stopの24件を対応付けます。allの対照12件も含む全36件が、同じ保存実行で成功して初めてモデル全体のPASSです。
[名前付きイベントとtriggered](glossary.md#9-クロステストで使う言語機能)も参照してください。

### 因子・対象範囲

幅1/32/33/64/65/129、bit/logic、既知/X/Z、`@`/`wait(triggered)`、発火前/発火文の後の待機開始、
blocking/NBA発火、all/continue/break、受信の先頭/中間/末尾を交差します。
直積2,592行のうち、allで使わないpivotをmiddleへ代表化して576行を整理し、2,016合法行から36件を選びます。
全因子対223目標、重点3因子140目標、必須6件を保持し、代表化後の件数は98.21%削減します。実行時間の削減率とは別です。
重点群は幅×状態型×入力、待機×開始順×発火、制御×位置×待機、制御×位置×発火、
開始順×制御×位置、幅×発火×制御、状態型×入力×制御です。未対応による除外はありません。

静的な名前付きイベントを二つ使い、対象は2/8/14/20、対照は5/11/17/23で発火します。
payloadは発火前に代入します。イベント値のコピー・再結合、null、ref、遅延付き発火、同時発火、GCは対象外です。

### 待機開始とループの意味

lateでは、最初の発火文の後にjoin_noneで対象の待機者を作ります。親が時間待ちへ進むと、子は同じ時刻に開始します。
blocking発火が済んでからの`@(go)`は最初の通知を受信しません。`wait(go.triggered)`は同じタイムスロットの発火状態を検出します。
NBA発火はActiveでの待機登録後に処理されます。親が発火文の直後に保存した`scheduled`はblockingで1、NBAで0です。
各観測は発火の2 tick後なので、その時点の`triggered`自体は0へ戻っています。

forループは受信を四回まで試みます。位置は**受信した順番**であり、ドライバの発火番号ではありません。
continueでは保存語と受信時刻を残し、集計・保持マスク・後続文を飛ばします。breakでは受信ループを終了します。
毎回1 tick進めてから再待機するため、triggeredの持続状態を同じ時刻に繰り返し消費しません。
再待機は発火+1、観測は+2として競合を避けています。出力は親だけが行います。

[幅1の実在ケース](../tests/gen/ch15/test_gen_cross_eventflow_1_bit_known_edge_early_blocking_all_middle.sv)では、
対象の保存語は順に1/0/1/0、受信時刻は2/8/14/20です。1ビット集計では左シフトの上位が切り詰められ、最後のchecksumは0です。
対照のchecksumは1です。[期待出力](../tests/gen/ch15/test_gen_cross_eventflow_1_bit_known_edge_early_blocking_all_middle.expected)の`b3`で確認できます。

[late・edge・blockingのケース](../tests/gen/ch15/test_gen_cross_eventflow_64_logic_known_edge_late_blocking_all_middle.sv)は、最初の発火を受けず、25の観測でhits=3、armed=4、done=0です。
doneはforを抜けたかを示します。この条件では第四の受信を待っている状態が期待どおりです。テストの合否は保存した期待出力との一致で決まります。
26で残る子を中断し、28で新しい一回限りの待機者を作り、30/33の既知入力で再確認します。
元の受信履歴・checksum・doneを保持し、freshの値と時刻を別に観測するため、取消し漏れや履歴の消去を検出できます。
X/Zはbitへの変換前のraw値も表示します。

### 独立検算と実行結果

[`qualify_eventflow.py`](../tools/qualify_eventflow.py)は、実際のSVの型・配列・for/if・break/continue・fork・待機・発火・書込み・表示を読みます。
独立した型付き値、呼出しフレーム、Active/NBAのキュー、時刻ごとのイベント状態、子プロセスの取消しで全2,016プログラムを解釈します。
主モデルの閉形式の期待値・payload・waiter生成関数を呼びません。一般的なSystemVerilog実装やフォーマル証明ではなく、この限定文法の検算です。
[補助証跡](../coverage/interaction-qualification/eventflow.json)には正常対照6件と実行可能な誤り9件を保存しました。
triggeredからedgeへの誤変更、再待機前の遅延欠落、break/continueの誤変更、payload取り違え、取消し漏れ、
ループ不足、集計シフト欠落、発火領域の変更を、すべて正常終了後の出力差で検出しました。補助15実行は固定suiteへ加算しません。

実行直前に取得・構成・ビルドしたkirimasim `6f5c69841228`の[単一の全3,280件](../coverage/interaction-results/cross89-kirimasim-6f5c6984-eventflow.json)では、追加36件が解析成功・全PASSです。
従来3,244件の入力と状態分類は不変で、全体は2,747 pass・529 unsupported・既存configの4 failです。
[ビルド記録](../coverage/interaction-qualification/eventflow-build.json)にrevisionと固定バイナリの指紋を保持します。全体は89モデル・132章対・全選択ケースPASSは62モデルです。
この版は当時の実行版であり、その後のmainの動作を示すものではありません。

### 固定版の差異と補助対照

[固定版比較](../coverage/interaction-qualification/eventflow-fixed-replays.json)はIcarus 13.0が36 known、Verilator 5.052が両seedとも8 pass・28 knownです。
両seedで一致した既知入力8件だけにoracleを付けました。Icarusの全36件は、eventのtriggeredメンバ等へのビルド拒否として記録しています。
Verilatorは既知入力のNBA発火4件にも受信数の差があり、[全Icarus診断と元のVerilator出力](../coverage/interaction-qualification/eventflow-known-replays.json)を保存しました。
残るX/Z入力24件は2状態の一致で4状態の確認に使いません。

[別のblocking発火対照4件](../coverage/interaction-qualification/eventflow-blocking-controls/)は、元のSVの`->>`だけを`->`へ変え、
変更後の意味に対応する期待値を独立解釈で作ったものです。元の入力・期待値は変更していません。
この別対照はkirimasimで4件、Verilatorで両seedの計8実行が一致しました。元のNBAケースの成功へは数えません。
発火方式の変更で差が消えるという観測を記録したもので、シミュレータ内部の原因やNBA機能全般の可否を断定しません。シミュレータの実装ソースは読んでいません。

suiteは36件増えて11,030件、生成4,593件・98生成器です。要求対応・分母・確認率と13ランダムプロファイルは維持しています。
今回の追加はローカル確認で、正式Check・Nightlyでは未実行です。

### 再実行

本体は[最新コミットの取得・ビルド手順](../README.ja.md#kirimasim)で準備し、保存済みSV・期待値を使います。証跡の出力先には未使用のパスを指定してください。

```sh
python3 -m unittest discover -s tools -p test_interaction_eventflow.py
python3 tools/run_kirimasim.py --kirimasim /path/to/latest-build/kirimasim -j 8 \
  --json my-results/eventflow-native-new.json tests/gen/ch15/test_gen_cross_eventflow_*.sv
python3 tools/qualify_eventflow.py --kirimasim /path/to/latest-build/kirimasim \
  --output my-results/eventflow-qualification-new.json
python3 tools/run_icarus.py --iverilog-bin /path/to/icarus/bin -j 4 \
  --json my-results/eventflow-icarus-new.json tests/gen/ch15/test_gen_cross_eventflow_*.sv
python3 tools/run_verilator.py --all --seed 1 -j 3 \
  --json my-results/eventflow-verilator-new.json tests/gen/ch15/test_gen_cross_eventflow_*.sv
```

<a id="time-scope-delay"></a>

## 時間スコープと遅延（2026-11-07）

[`interaction_timescope.py`](../generators/interaction_timescope.py)は`time_scope_delay@1`を定義します。第3章を主題とする初めてのモデルです。
第3章×第20章・第21章は全48件に対応し、第5・9・10・13・22・23・25・26章との章対は条件に合う行だけに対応します。
全48件が同じ保存実行で成功して初めてモデル全体のPASSです。

### 因子・対象範囲

スコープの決め方（timeunitとtimeprecision、スラッシュ付きtimeunit、`` `timescale ``、`$unit`のtimeunit、入れ子の継承）、
入れ物（module/interface/package）、単位（1us/10ns/100ps）、精度（単位と同じ・10分の1・1000分の1）、
遅延の書き方（実数、単位と同じ接尾辞の時間リテラル、細かい接尾辞の時間リテラル、実数の実引数）、
丸め（端数なし・切下げ・同点・切上げ）、呼出し元の単位（10倍・10分の1）、文（遅延文・NBAの代入内遅延）を交差します。
packageの入れ子だけを除いた合法8,064行から48件を選びます。全因子対291目標、重点3因子136目標、必須6件を保持します。

`$timeunit`・`$printtimescale`・program・クラスメソッドは対象外です。固定Icarusが`$timeunit`を受理せず、kirimasimがpackage内の`$printtimescale`を未対応とするので、
遅延と時刻の読出しだけで単位と精度を観測します。

### 何を区別するか

効かないはずの指定を必ず置きます。宣言と入れ子の行では`` `timescale 1ms/1us ``を前に置き、`` `timescale ``の行では`$unit`のtimeunitを置きます。
優先順位（3.14.2.3）を誤ると、遅延の長さが変わって出力に現れます。定義の後ろの`` `timescale ``が先行する定義へ届かないことも同じ観測で確かめます。

[実数の遅延の例](../tests/gen/ch3/test_gen_cross_timescope_keyword_module_10ns_tenth_real_up_finer_statement.sv)では、単位10ns・精度1nsの`#1.27`は12.7nsで、13nsへ丸められます。
呼出しを2回行うと13ns+13nsで、合計の25.4nsを丸めた値にはなりません。呼出し元は1nsの単位なので、同じ`#1.27`は1.27nsです。
読出しは呼び出したスコープの単位になり、同じ時刻でもtask内と呼出し元で`$time`と`$realtime`が変わります（20.3）。`%t`は`$timeformat`で揃えたfs表記で比べます。

同点には二進で正確に表せる値（2.5・1.25・1.0625）だけを使い、3.14.1の2.75→2.8の例に従って切り上げます。
`$time`自体の同点は規格の定めがはっきりしないので、呼出し元の開始遅延を0.47にして全行で現れないようにしました。検算は同点の読出しを誤りとして止めます。

### 独立検算と実行結果

[`qualify_timescope.py`](../tools/qualify_timescope.py)は実際のSVを読み、宣言・指令・入れ子の順にスコープを決め、時刻をfsの正確な分数で進めます。
主モデルの閉形式の期待値・換算関数を呼ばず、全8,064プログラムが一致しました。[補助証跡](../coverage/interaction-qualification/timescope.json)には正常対照5件と実行可能な誤り9件を保存し、すべて正常終了後の出力差で検出しました。

kirimasim `60c26d7c8113`の[単一の全3,445件](../coverage/interaction-results/cross92-kirimasim-60c26d7c-timelitgate.json)で追加48件は全PASSです。[ビルド記録](../coverage/interaction-qualification/timelitgate-build.json)にrevisionと固定バイナリの指紋を保持します。

### 固定版の差異

[固定Icarus 13.0](../coverage/interaction-results/cross92-timelitgate-icarus13.json)は44 pass・4 knownです。knownは入れ子の4件で、moduleは未解決の定義、interfaceはインスタンス化の制限としてビルドを拒否します。
[固定Verilator 5.052](../coverage/interaction-results/cross92-timelitgate-verilator5052-seed1.json)は[seed 73](../coverage/interaction-results/cross92-timelitgate-verilator5052-seed73.json)でも48 knownで、4件は入れ子の未対応、44件は出力の差です。[代表出力](../coverage/interaction-qualification/timelitgate-known-replays.json)を保存しました。

<a id="literal-context-extension"></a>

## リテラルと式の文脈（2026-11-07）

[`interaction_literal.py`](../generators/interaction_literal.py)は`literal_context_extension@1`を定義します。第5章を主題とする初めてのモデルです。
第5章×第11・10・22章は全66件に対応し、第6章はbitの代入先、第20章はサイズ付きの行に対応します。

### 因子・対象範囲

基数（b/o/d/h、unbased unsized）、符号指定、桁とサイズの関係（短い・ちょうど・切り捨て・無サイズ）、先頭桁（0/1/x/z）、文脈（代入、符号付きとの加算、符号なしとの加算、条件演算、単項マイナス、算術右シフト）、
代入先（logic、signed、bit）、幅（8/33/65）を交差します。文法に合わない形を除いた合法6,552行から66件を選びます。全因子対303目標、重点3因子148目標、必須8件を保持します。

1件の中で同じリテラルを四通りに運びます。initial内の直接の記述、型なしlocalparam、サイズ・基数・桁を分けたマクロ、continuous assignです。
無サイズ数は「少なくとも32ビット」なので、桁は32ビット以内に収め、`$bits`を観測しません。その幅が結果に現れる形（先頭がx/zの無サイズ数の右シフト）も除外します。

### 何を区別するか

短い桁は左を0で詰め、先頭がx/zならその値で詰めます。長い桁は左から切り捨てるので、切り捨てる桁にx/zを置いても残りません（5.7.1）。
符号はリテラル自身ではなく式全体で決まり、符号なしの相手と加算すると符号付きリテラルもゼロ拡張されます（11.8）。代入先の符号は拡張に影響しません。
先頭がx/zの符号なし無サイズ数とunbased unsizedは式の幅まで広がり、localparamに入れると固有の幅の値になります。例えば`'hx`を65ビットへ代入するとすべてxですが、localparamを経ると上位33ビットは0です。

### 期待値の誤りと全行の実行

**最初の版は期待値が誤っていました。** 生成器と独立検算の両方が、先頭がx/zの符号なし無サイズ数を32ビットを超えるとゼロ拡張していました。5.7.1の例4（85ビットへの`'hx`）とは異なります。
選択66件には該当行が入らなかったので、kirimasimとIcarusの選択実行は全PASSでした。全合法行を一度実行して96行の差が出て、kirimasim側が規格どおりと分かりました。
両方を条文から直し、必須2件を足しました。[全行の記録](../coverage/interaction-qualification/timelitgate-all-rows.json)に経緯と件数を残します。これを受けて、[手順](interaction-verification-method.md#run-every-legal-row-once)に全行の実行を加えました。

### 独立検算と実行結果

[`qualify_literal.py`](../tools/qualify_literal.py)はマクロ展開後の字句からビットを作り、式の幅と符号を演算子ごとに求めます。全6,552プログラムが一致しました。
[補助証跡](../coverage/interaction-qualification/literal.json)には正常対照6件と実行可能な誤り9件を保存しました。単一の全実行で追加66件は全PASSです。

### 固定版の差異

固定Icarus 13.0は全66件が一致します。固定Verilator 5.052は両seedとも32 pass・34 knownです。known 34件のうち11件はビルドを拒否し（9件はサイズより長い桁、2件はzを含む加算の三状態の未対応）、23件はx/zの出力差です。
x/zの行の2値の一致は4値の確認に使いません。

<a id="gate-array-connection"></a>

## ゲート配列の接続（2026-11-07）

[`interaction_gatearray.py`](../generators/interaction_gatearray.py)は`gate_array_connection@1`を定義します。
第7・23章×第28章は全51件に対応し、第11章は連結の出力、第4章は遅延付きの行に対応します。

### 因子・対象範囲

ゲート（and、xnor、not、bufif1、nmos）、配列の範囲（`[3:0]`、`[0:3]`、`[6:9]`）、出力の式（降順・昇順のベクタ、部分選択、連結）、入力の式（降順・昇順のベクタ、連結、スカラ）、
第二入力（スカラ、部分選択、なし）、遅延（なし・1値・2値・3値）、入力の値（既知、X、Z）を交差します。合法4,464行から51件を選びます。全因子対278目標、重点3因子135目標、必須6件を保持します。

遅延より短いパルスは第28章に規則がないので使いません。最初の遅延が終わる前の出力も規格が定めない（6.5）ので、第一段階は全出力が落ち着いてから読みます。
試作ではこの区間の`nmos`の出力がkirimasimはz、Icarusはxで、どちらも規格に反しないので期待値にしません。

### 何を区別するか

幅が同じ端子は全インスタンスで共有し、異なる端子は配列範囲の右端のインスタンスが式のLSBを受けます（28.3.6）。
ビットの対応は式の中の位置で決まるので、配列の向きを変えても結果は同じです。全行でこの不変を検査します。部分選択の外のビットはzのままです。

配列は別々のゲートの集まりなので、遅延もビットごとに選びます（28.16）。[例](../tests/gen/ch28/test_gen_cross_gatearray_bufif1_up_whole_up_concat_vector_three_x.sv)の`bufif1 #(1, 3, 2)`では、
同じ語の中で1へは1、xへは1、zへは2、0へは3の時間で変わります。読出しは半時刻で行うので、出力の更新と同じ時刻になりません。

### 独立検算と実行結果

[`qualify_gatearray.py`](../tools/qualify_gatearray.py)は端子の式を宣言からビットの列に直し、インスタンスごとに真理値表と遅延を適用します。全4,464プログラムが一致しました。
パルス、最初の遅延より前の読出し、接続の不一致は検算自体が止めます。[補助証跡](../coverage/interaction-qualification/gatearray.json)には正常対照6件と実行可能な誤り9件を保存しました。単一の全実行で追加51件は全PASSです。

### 固定版の差異

固定Icarus 13.0は34 pass・17 knownです。knownはすべて2値か3値の遅延の行で、語の中に異なる遷移が混ざるとビットごとの遅延になりません。全行の実行でも差は2値・3値の行だけで、計1,440行です。
固定Verilator 5.052は両seedとも6 pass・45 knownです。12件は三状態の未対応でビルドを拒否し、残りは出力の差です。既知入力の1件はseedで出力が変わります。

全行の実行で、kirimasim `60c26d7c8113`は3モデルの全19,080行で期待値と一致しました。この行は固定suiteに含めず、件数にも加えません。

suiteは165件増えて11,193件、生成4,758件・101生成器です。要求対応・分母・確認率と13ランダムプロファイルは維持しています。
今回の追加はローカル確認で、正式Check・Nightlyでは未実行です。

### 再実行

```sh
python3 -m unittest discover -s tools -p 'test_interaction_timescope.py'
python3 -m unittest discover -s tools -p 'test_interaction_literal.py'
python3 -m unittest discover -s tools -p 'test_interaction_gatearray.py'
python3 tools/run_kirimasim.py --kirimasim /path/to/latest-build/kirimasim -j 8 \
  --json my-results/timelitgate-native-new.json tests/gen/ch3/test_gen_cross_timescope_*.sv \
  tests/gen/ch5/test_gen_cross_literal_*.sv tests/gen/ch28/test_gen_cross_gatearray_*.sv
python3 tools/qualify_timescope.py --kirimasim /path/to/latest-build/kirimasim \
  --output my-results/timescope-qualification-new.json
python3 tools/qualify_literal.py --kirimasim /path/to/latest-build/kirimasim \
  --output my-results/literal-qualification-new.json
python3 tools/qualify_gatearray.py --kirimasim /path/to/latest-build/kirimasim \
  --output my-results/gatearray-qualification-new.json
```

<a id="macro-expansion-context"></a>

## マクロ展開と文脈（2026-11-07）

[`interaction_macro.py`](../generators/interaction_macro.py)は`macro_expansion_context@1`を定義します。
第11章×第22章は全114件に対応し、第7・8・9・10・12・13・20・21・25・26・27章×第22章は、その文脈の行だけに対応します。
全114件が同じ保存実行で成功して初めてモデル全体のPASSです。

### 因子・対象範囲

定義の形（引数あり、引数なし、既定値で省略、空の実引数で既定値、後ろの引数の既定値、後で定義する内側のマクロ、実引数の中のマクロ、複数行と注釈、トークンの連結、文字列化、引用符のエスケープ）、
本体（括弧なし、括弧あり、仮引数を二度使う）、実引数（単純、優先順位の低い式、波括弧の中のカンマ、条件演算）、
文脈（連続代入、case項目、関数、`$display`、パッケージ、インタフェース、生成ブロック、クラス、fork、幅の式、構造体の代入パターン）、
定義の置き方（コンパイル単位の先頭、別のモジュール、使う要素の中、再定義、`` `undef ``、`` `elsif ``、`` `ifndef ``）を交差します。
合法7,679行から114件を選びます。全因子対463目標、必須9件を保持します。`` `__LINE__ ``と`` `__FILE__ ``は対象外です。

### 何を区別するか

マクロは文字として置かれるので、外側の演算子と実引数は置かれた位置で結合します（22.5.1）。全件で外側に`* 3`を付けます。
[括弧なしの本体](../tests/gen/ch22/test_gen_cross_macro_function_bare_low_show_unit.sv)に`1 | 6`を渡すと`1 | 6 + 1 * 3`で9、[括弧ありの本体](../tests/gen/ch22/test_gen_cross_macro_function_wrap_low_show_unit.sv)では24です。
仮引数を二度使うと`1 | 6 + 1 + 1 | 6 * 3`で27です。条件演算の実引数は括弧がなければ残りをすべて取り込むので2です。

内側のマクロは外側より後に定義し、定義時ではなく使う時点で展開されることを確かめます。再定義では最後の定義が使われ、別のモジュールの中の定義はコンパイル単位の残りへ届きます。
選ばれない枝には未定義のマクロと対応しないキーワードを置き、コンパイルされないことを確かめます。case項目の条件演算のコロンや、代入パターンの中のカンマも文脈ごとに確かめます。

### 独立検算と実行結果

[`qualify_macro.py`](../tools/qualify_macro.py)は小さなプリプロセッサで実際のSVを展開し、演算子の優先順位から値を求めます。主モデルの本体や値の表を呼ばず、全7,679プログラムが一致しました。
[補助証跡](../coverage/interaction-qualification/macro.json)には正常対照9件と実行可能な誤り10件を保存し、すべて正常終了後の出力差で検出しました。

kirimasim `97d5b0001e7c`の[単一の全3,692件](../coverage/interaction-results/cross95-kirimasim-97d5b000-macroforcesense.json)で追加114件は全PASSです。[全行の記録](../coverage/interaction-qualification/macroforcesense-all-rows.json)では全7,679行でkirimasimの差は0件です。

### 固定版の差異

[固定Icarus 13.0](../coverage/interaction-results/cross95-macroforcesense-icarus13.json)は90 pass・24 knownです。全行では5,537行が一致し、2,115行を拒否し、27行が異なります。[固定Verilator 5.052](../coverage/interaction-results/cross95-macroforcesense-verilator5052-seed1.json)は[seed 73](../coverage/interaction-results/cross95-macroforcesense-verilator5052-seed73.json)でも114 passです。
内訳は[シミュレータ差異](simulator-differences.ja.md#macro-force-sense-differences)を参照してください。

<a id="force-release-visibility"></a>

## forceとrelease（2026-11-07）

[`interaction_force.py`](../generators/interaction_force.py)は`force_release_visibility@1`を定義します。
第10章×第21章は`$strobe`と`$monitor`の行、第10章×第20章はビット問い合わせの行、第4章×第6章は網と駆動のある変数の行に対応します。

### 因子・対象範囲

左辺（変数、連続代入のある変数、`assign`が有効な変数、網、網の部分選択、`wor`、変数の連結、網の連結）、右辺（定数、X/Zを含む定数、式）、
forceの間の動作（なし、ドライバの書込み、右辺の信号の書込み）、書込みの形（ブロッキング、ノンブロッキング）、観測（`$display`、`$strobe`、`$monitor`、`@`、`$countones`・`$isunknown`・`$bits`）、場所（直接、task、階層参照）を交差します。
合法2,160行から72件を選びます。全因子対228目標、重点3因子72目標、必須8件を保持します。変数のビット選択・部分選択は10.6.2で禁じられているので使いません。

### 何を区別するか

forceはすべての代入とドライバを上書きし、式のforceは右辺の変化に追従します。releaseの後は対象の種類で分かれます（10.6.2）。
網は直ちにドライバの値を持ち、連続代入や`assign`のある変数は再評価で値が戻り、それ以外の変数は次の代入まで値を保ちます。
[`assign`の例](../tests/gen/ch10/test_gen_cross_force_pca_const_driver_nba_strobe_direct.sv)では、forceの間にドライバを書き、releaseで`0011`へ戻ります。`deassign`の後も値は残り、次の手続き代入で変わります。

再評価の結果が定まらない、release直後の同じ時刻の読出しは行いません。読むのは規格が結果を定める網と駆動のない変数だけです。
`$monitor`の最初の表示は規格が明示しないので、開始と同じ時刻に値を変えて必ず表示が出る形にしました。値が変わらなければ`$monitor`と`@`は反応しないことも確かめます。

### 独立検算と実行結果

[`qualify_force.py`](../tools/qualify_force.py)は宣言をビットごとの状態にし、force・`assign`・ドライバの順に読み値を決めます。全2,160プログラムが一致しました。
[補助証跡](../coverage/interaction-qualification/force.json)には正常対照8件と実行可能な誤り10件を保存しました。単一の全実行で追加72件は全PASS、全2,160行でkirimasimの差は0件です。

### 固定版の差異

[固定Icarus 13.0](../coverage/interaction-results/cross95-macroforcesense-icarus13.json)は52 pass・20 knownです。全行では1,392行が一致し、360行を拒否し、408行が異なります。[固定Verilator 5.052](../coverage/interaction-results/cross95-macroforcesense-verilator5052-seed1.json)は[seed 73](../coverage/interaction-results/cross95-macroforcesense-verilator5052-seed73.json)でも46 pass・26 knownです。
内訳は[シミュレータ差異](simulator-differences.ja.md#macro-force-sense-differences)を参照してください。

<a id="implicit-sensitivity-update"></a>

## 暗黙の感度と更新（2026-11-07）

[`interaction_sense.py`](../generators/interaction_sense.py)は`implicit_sensitivity_update@1`を定義します。
第4章×第7章は配列の要素と構造体のメンバの行、第4章×第11章は部分選択・条件演算・連結の行、第4章×第6章は連続代入の行に対応します。

### 因子・対象範囲

プロセス（`always_comb`、`always_latch`、`always @*`、連続代入、網の宣言代入）、読む式（単純、定数添字の要素、変数添字の要素、構造体メンバ、パックド構造体メンバ、部分選択、引数を読む関数、引数以外を読む関数、条件演算、連結）、
書込み（読む部分、読まない部分、同じ値、もう一方のオペランド、添字または選択）、書込みの形（ブロッキング、ノンブロッキング、task）を交差します。
合法630行から61件を選びます。全因子対177目標、必須25件を保持します。読む式ごとに`always_comb`の読まない部分への書込みを必須にしました。

### 何を区別するか

`always_comb`と`always_latch`は読む式の最長静的接頭辞で起きます（9.2.2.2.1、11.5.3）。別の要素・メンバ・部分への書込みでは起きず、変数添字では接頭辞が配列全体になるので起きます。
本体の`$display`で評価の回数を、別の時刻の読出しで値を観測します。同じ値の書込みは更新ではないので、どの形でも起きません。

関数の中で読む変数に反応するのは`always_comb`と`always_latch`だけで、`always @*`と連続代入は実引数にしか反応しません（9.2.2.2.2、10.3.2）。
[連続代入の例](../tests/gen/ch4/test_gen_cross_sense_assign_fnglobal_read_task.sv)では、関数が読む`a`を変えても出力は古いままで、次に`b`が変わると全体を評価して`3c`になります。

時刻0の競合を避けるため、初期値は宣言の初期化で与え、各段階の書込みは一つにしました。`always @*`は最初の変化を待つので、最初の読出しはXです。

### 独立検算と実行結果

[`qualify_sense.py`](../tools/qualify_sense.py)は右辺の文字列から依存先を求め、書込みが重なるかで起床を決めます。全630プログラムが一致しました。
[補助証跡](../coverage/interaction-qualification/sense.json)には正常対照9件と実行可能な誤り9件を保存しました。単一の全実行で追加61件は全PASS、全630行でkirimasimの差は0件です。

### 固定版の差異

[固定Icarus 13.0](../coverage/interaction-results/cross95-macroforcesense-icarus13.json)は50 pass・11 knownです。全行では546行が一致し、60行を拒否し、24行が異なります。[固定Verilator 5.052](../coverage/interaction-results/cross95-macroforcesense-verilator5052-seed1.json)は[seed 73](../coverage/interaction-results/cross95-macroforcesense-verilator5052-seed73.json)でも19 pass・42 knownです。
内訳は[シミュレータ差異](simulator-differences.ja.md#macro-force-sense-differences)を参照してください。

kirimasim、Icarus、Verilatorの[ビルドと固定版の記録](../coverage/interaction-qualification/macroforcesense-build.json)と[差異の再生](../coverage/interaction-qualification/macroforcesense-known-replays.json)を保存しました。

<a id="interface-member-expression"></a>

## インタフェースのメンバと式・文（2026-11-07）

[`interaction_ifexpr.py`](../generators/interaction_ifexpr.py)は`interface_member_expression@1`を定義します。
第11章×第25章と第12章×第25章は全49件に対応し、第13章×第25章はmodportでimportしたtaskで更新する行だけに対応します。
全49件が同じ保存実行で成功して初めてモデル全体のPASSです。

### 因子・対象範囲

アクセス経路（インタフェースのポート、modportのポート、総称インタフェースのポート、インタフェース配列の要素、階層名）、
メンバ`v`の宣言（符号付き8ビット、符号なし8ビット、符号付き4ビット。ビットはすべて`fa`または`a`）、
式（4での除算、2ビットの算術右シフト、`1'b0`との加算、`[3:0]`の部分選択、0との比較、単項マイナス、`2'sb11`との乗算）、
文（if、case、repeat、while、for、do、foreach）、更新（直接代入、複合代入、値を渡すimportしたtask、インタフェースの中で式を計算するtask）を交差します。
合法2,940行から49件を選びます。全因子対264目標、必須7件を保持します。

### 何を区別するか

経路が変わっても、メンバの型は宣言のままです。式の幅と符号は11.6と11.8の規則で決まります。
符号付きの`v`（-6）を4で割ると-1、算術シフトは-2で、符号なし（250）ではどちらも62です。
`1'b0`を加えると式全体が符号なしになるので、4ビットのメンバは10になります。部分選択は宣言にかかわらず符号なしです。
`2'sb11`は符号付きの式では-1、符号なしの式では3なので、[符号なしの乗算](../tests/gen/ch25/test_gen_cross_ifexpr_modport_u8_mul_repeat_task.sv)は1回で750です。

文の制御はインタフェースの`n`を経路から読み、更新のたびに`n`が1減ります。repeatは回数を一度だけ評価するので3回、whileとforは2回、doは1回です。
[配列の要素への接続](../tests/gen/ch25/test_gen_cross_ifexpr_element_s8_shift_while_compound.sv)では、他方の要素の値が変わらないことも確かめます。

### 独立検算と実行結果

[`qualify_ifexpr.py`](../tools/qualify_ifexpr.py)は実際のSVを字句に分け、宣言とmodportから記憶域と許される方向を作ります。
式は各オペランドの自己決定の幅と符号を求め、代入や比較の文脈を下へ伝えてから値を計算します。主モデルの値の表は使いません。
modportにない名前への書込みやimportしていないtaskの呼出しは誤りとして止めます。全2,940プログラムが一致しました。
[補助証跡](../coverage/interaction-qualification/ifexpr.json)には正常対照7件と実行可能な誤り7件を保存し、すべて正常終了後の出力差で検出しました。

kirimasim `6e32b04ed6ec`の[単一の全3,887件](../coverage/interaction-results/cross98-kirimasim-6e32b04e-ifexprloopfmt.json)で追加49件は全PASSです。[全行の記録](../coverage/interaction-qualification/ifexprloopfmt-all-rows.json)では全2,940行でkirimasimの差は0件です。
Icarus 13.0はインタフェースのポートとmodportのimportを受理しないので、全行をVerilator 5.052でも一度実行し、2,940行がすべて一致しました。

### 固定版の差異

[固定Icarus 13.0](../coverage/interaction-results/cross98-ifexprloopfmt-icarus13.json)は49件とも解析で拒否します（known）。[固定Verilator 5.052](../coverage/interaction-results/cross98-ifexprloopfmt-verilator5052-seed1.json)は[seed 73](../coverage/interaction-results/cross98-ifexprloopfmt-verilator5052-seed73.json)でも49 passで、比較相手はVerilatorです。
内訳は[シミュレータ差異](simulator-differences.ja.md#interface-loop-literal-differences)を参照してください。

<a id="loop-control-scheduling"></a>

## ループの制御とスケジューリング領域（2026-11-07）

[`interaction_loopsched.py`](../generators/interaction_loopsched.py)は`loop_control_scheduling@1`を定義します。
第4章×第12章は全55件に対応し、第12章×第21章は`$strobe`と`$monitor`の行、第9章×第12章は本体が`#0`か`#2`で待つ行に対応します。

### 因子・対象範囲

ループ（repeat、while、for、do、`break`付きのforever）、本体の待ち（なし、`#0`、`#2`）、
制御変数`n`の変更（別のプロセスの時刻1のNBA、時刻1の`#0`の後のブロッキング代入、時刻2のブロッキング代入、本体での減算）、
観測（`$display`、`$strobe`、ループの前に始める`$monitor`）を交差します。
合法165行から55件を選びます。ループ・待ち・変更の3因子群を含む137目標、必須6件を保持します。

### 何を区別するか

repeatは回数を入口で一度だけ評価し（12.7.2）、while・for・foreverは毎回の前に、doは本体の後に条件を評価します。
`n`は3から5に変わります。待たない本体と`#0`だけで待つ本体は、NBA領域より前に同じタイムスロットでループを終えるので、古い3を読みます。
`#2`で待つ本体は次の時刻に5を読みます。[repeat](../tests/gen/ch12/test_gen_cross_loopsched_repeat_delay_nba_display.sv)は3回、[while](../tests/gen/ch12/test_gen_cross_loopsched_while_delay_nba_display.sv)は5回です。

`$display`は呼んだ時点の値を、`$strobe`と`$monitor`はタイムスロットの最後（Postponed領域）の値を表示します。
[ループの中の`$strobe`](../tests/gen/ch12/test_gen_cross_loopsched_do_zero_nba_strobe.sv)はループが3を読んだ後でも、NBAの後の5を3回表示します。
本体の`#0`と別のプロセスの`#0`の後の書込みは同じInactive領域に並び、順序が決まらないので除外します。

### 独立検算と実行結果

[`qualify_loopsched.py`](../tools/qualify_loopsched.py)は各initialを文の木に分け、Active・Inactive・NBA・Postponedの領域を持つ小さなスケジューラで実行します。
同時に動けるプロセスの全順序で同じ出力になることを確かめるので、除外した競合は検出されます。全165プログラムが一致しました。
[補助証跡](../coverage/interaction-qualification/loopsched.json)には正常対照6件と実行可能な誤り6件を保存し、すべて正常終了後の出力差で検出しました。

kirimasim `6e32b04ed6ec`の[単一の全3,887件](../coverage/interaction-results/cross98-kirimasim-6e32b04e-ifexprloopfmt.json)で追加55件は全PASSです。全165行でkirimasimの差は0件、Icarusも全行一致です。

### 固定版の差異

[固定Icarus 13.0](../coverage/interaction-results/cross98-ifexprloopfmt-icarus13.json)は55 passです。[固定Verilator 5.052](../coverage/interaction-results/cross98-ifexprloopfmt-verilator5052-seed1.json)は[seed 73](../coverage/interaction-results/cross98-ifexprloopfmt-verilator5052-seed73.json)でも48 pass・7 knownです。
全行ではVerilatorは95行が一致し、70行が異なります。差はすべて`$strobe`と`$monitor`の行です。

<a id="literal-format-display"></a>

## リテラルの字句と表示の書式（2026-11-07）

[`interaction_litfmt.py`](../generators/interaction_litfmt.py)は`literal_format_display@1`を定義します。
第5章×第21章は全91件に対応し、第6章×第21章は`localparam`、第21章×第22章はマクロ、第11章×第21章は連結で運ぶ行に対応します。

### 因子・対象範囲

リテラル（無サイズの10進、サイズ付き10進、xで左へ詰める16進、zで左へ詰める16進、`?`と下線を含む2進、xの桁を含む8進、下線を含む16進、`'1`、
否定したサイズ付き10進、符号付き16進、16進と8進のエスケープを含む文字列）、
書式（`%d`、`%0d`、`%h`、`%0h`、`%o`、`%b`、`%8d`、`%8h`、`%s`）、
経路（`$display`、`$write`、`$sformatf`、`$swrite`、標準出力への`$fdisplay`、書式なしの`$display`・`$displayh`・`$displayo`・`$displayb`）、
運び方（そのまま、型のない`localparam`、マクロ、連結）を交差します。
合法1,778行から91件を選びます。全因子対301目標、必須9件を保持します。

### 何を区別するか

字句が幅・符号・各ビットを決めます。`12'hx5`は左をxで詰め、`?`はzです（5.7.1）。
16進と8進は桁ごとに、全部x・zなら小文字、一部なら大文字です。10進は一文字で、全幅の桁数に右詰めします（21.2.1.3）。
全幅の桁数は最大値から決まり、幅0は先頭の0を省き、幅を指定すると16進は0で、10進は空白で左を詰めます（21.2.1.2）。
[xを含む値の`%8h`](../tests/gen/ch21/test_gen_cross_litfmt_xpad_wh_display_direct.sv)は`00000xx5`です。

`localparam`とマクロはリテラルの型を保ち、連結は符号なしにします。書式のない引数の文字列リテラルは書式の文字列として表示されるので、
[そのまま渡すと](../tests/gen/ch21/test_gen_cross_litfmt_string_d_default_direct.sv)`AA`です。型のないパラメータは同じ幅のlogicベクタなので（6.20.2）、[パラメータで渡すと](../tests/gen/ch21/test_gen_cross_litfmt_string_h_default_param.sv)`4141`です。
無サイズ数の全幅の桁数は「少なくとも32ビット」で定まらず、符号付きの値の`%d`の全幅は読み方が分かれるので除外します。

### 独立検算と実行結果

[`qualify_litfmt.py`](../tools/qualify_litfmt.py)は実際のSVのリテラルを字句からビットの列にし、マクロを文字として展開してから、書式を一桁ずつ適用します。
主モデルのリテラルの表や書式の関数は使わず、全1,778プログラムが一致しました。
[補助証跡](../coverage/interaction-qualification/litfmt.json)には正常対照9件と実行可能な誤り9件を保存し、すべて正常終了後の出力差で検出しました。

kirimasim `6e32b04ed6ec`の[単一の全3,887件](../coverage/interaction-results/cross98-kirimasim-6e32b04e-ifexprloopfmt.json)で追加91件は全PASSです。全1,778行でkirimasimの差は0件です。

### 固定版の差異

[固定Icarus 13.0](../coverage/interaction-results/cross98-ifexprloopfmt-icarus13.json)は79 pass・12 knownです。全行では1,555行が一致し、223行が異なります。
[固定Verilator 5.052](../coverage/interaction-results/cross98-ifexprloopfmt-verilator5052-seed1.json)は[seed 73](../coverage/interaction-results/cross98-ifexprloopfmt-verilator5052-seed73.json)でも91 passですが、X/Zを含む行は比較相手にしません。

<a id="parameter-override-type"></a>

## パラメータの上書きと型（2026-11-07）

[`interaction_paramtype.py`](../generators/interaction_paramtype.py)は`parameter_override_type@1`を定義します。
第6章×第23章は全44件に対応し、第11章×第23章は上書きの値が式（単項マイナス・連結・加算）の行、第7章×第23章はパック構造体のパラメータの行に対応します。

### 因子・対象範囲

宣言（型なし、`[7:0]`、`signed [7:0]`、`signed`だけ、`int`、`logic [3:0]`、パック構造体）、
値（`8'd200`、`-8'sd3`、`4'b1010`、`12'hf0f`、連結、加算）、
上書きの方法（宣言の既定値、`#()`の位置指定、名前指定、`defparam`、`#()`と`defparam`の両方、親の`localparam`経由）を交差します。
合法252行から44件を選びます。全因子対120目標、必須8件を保持します。

### 何を区別するか

型も範囲もないパラメータは、最終的な上書きの値の型と範囲になります（6.20.2、23.10）。範囲だけなら符号なしで宣言の幅、`signed`だけなら値の範囲で符号付き、型と範囲があればその両方へ変換します。
`defparam`は同じインスタンスの`#()`より優先し、そのときも型と範囲は`defparam`の値から決まります。
[型なしの`defparam`](../tests/gen/ch23/test_gen_cross_paramtype_untyped_wide_defparam.sv)は`12'hf0f`で3855・12ビット、[`signed`だけの両方](../tests/gen/ch23/test_gen_cross_paramtype_signed_concat_both.sv)は4ビットの連結で-3・4ビットです。
上書きの式は、それ自身の幅で評価しても、パラメータの幅で評価しても同じ値になるものだけを使います。規格はどちらで評価するかを定めないからです。

### 独立検算と実行結果

[`qualify_paramtype.py`](../tools/qualify_paramtype.py)は実際のSVから宣言・`#()`・`defparam`・`localparam`を読み、値を字句から計算して宣言の規則で変換します。全252プログラムが一致しました。
[補助証跡](../coverage/interaction-qualification/paramtype.json)には正常対照8件と実行可能な誤り8件を保存し、すべて正常終了後の出力差で検出しました。

kirimasim `eee8cd16ba1d`の[単一の全4,023件](../coverage/interaction-results/cross101-kirimasim-eee8cd16-paramassertlit.json)で、追加44件のうち40件がPASS、4件がfailです。
全行では252行のうち24行が異なります。型なしか`signed`だけのパラメータを`defparam`で上書きすると、型と範囲が`defparam`の前の値（既定値か`#()`の値）のまま残り、値も切り詰められます。
固定Icarus 13.0はこの24行のうち20行で期待値と一致し、残る加算の4行はIcarusが加算を9ビットとする別の差だけが異なります。固定Verilator 5.052は`#()`と併用しない`defparam`の12行で一致します。

### 固定版の差異

[固定Icarus 13.0](../coverage/interaction-results/cross101-paramassertlit-icarus13.json)は36 pass・8 knownです。[固定Verilator 5.052](../coverage/interaction-results/cross101-paramassertlit-verilator5052-seed1.json)は[seed 73](../coverage/interaction-results/cross101-paramassertlit-verilator5052-seed73.json)でも37 pass・7 knownです。
内訳は[シミュレータ差異](simulator-differences.ja.md#param-assert-literal-differences)を参照してください。

<a id="assertion-vector-query"></a>

## アサーションの中のビットベクタ関数（2026-11-07）

[`interaction_assertquery.py`](../generators/interaction_assertquery.py)は`assertion_vector_query@2`を定義します。2026-12-05に並行アサーションを加え、`@1`から上げました。
第16章×第20章は全32件に対応し、第4章×第16章は遅延アサーションと並行アサーションの行、第9章×第16章は`always_comb`の行に対応します。

### 因子・対象範囲

関数（`$onehot`、`$onehot0`、`$countones(v) == 2`、`!$isunknown`、`$countbits(v, '0) == 2`）、
値（`0100`、`0000`、`0110`、`01x0`、`xxxx`、`1z00`）、アサーション（即時、`#0`、`final`、並行の`assert property`）、
場所（initial、`always_comb`、`always @(posedge clk)`）、タイミング（確定済み、途中の値または立上りと同時のNBA）を交差します。
並行アサーションはmoduleの項目として置き、`@(posedge clk)`で評価するので、場所はクロックの立上りだけです。
合法510行から32件を選びます。種類・場所・タイミングの3因子群を含む169目標、必須7件を保持します。

### 何を区別するか

`$onehot`・`$onehot0`・`$countones`は1のビットだけを、`$countbits`は指定した値のビットだけを数え、xとzは数えません（20.9）。
`01x0`は`$onehot`が真、`xxxx`は`$onehot0`が真です。`$isunknown`はxかzがあれば1です。
`always_comb`は時刻0に一度評価します。途中の値`0011`で再評価すると、[`#0`の報告](../tests/gen/ch16/test_gen_cross_assertquery_onehot_xone_observed_comb_glitch.sv)は取り消されて最後の値だけが残り、[即時アサーション](../tests/gen/ch16/test_gen_cross_assertquery_known_xall_simple_comb_glitch.sv)は両方を報告します（16.4.2）。
立上りと同時のNBAは、その立上りで評価する値を変えません。
並行アサーションは、立上りのタイムスロットのPreponed領域でサンプルした値で評価し、アクションブロックをReactive領域で実行します（16.5.1、16.14.1）。
途中の値`0011`を書き、1後に`01x0`へ戻すと同時に立ち上げる[ケース](../tests/gen/ch16/test_gen_cross_assertquery_onehot_xone_concurrent_clocked_glitch.sv)では、`01x0`ではなく`0011`で評価するので、`$onehot`は偽です。

### 独立検算と実行結果

[`qualify_assertquery.py`](../tools/qualify_assertquery.py)は4値のビットから関数を計算し、Active・Inactive・NBA・Observed・Postponedの領域を持つスケジューラで実行します。
同じプロセスの再実行で、遅延アサーションの待ち行列を空にします。並行アサーションは、各タイムスロットの始めの値を取っておき、クロックの立上りで評価してReactive領域で報告します。同時に動けるプロセスの全順序で同じ出力になることも確かめ、`@2`の全510プログラムが一致しました。
[補助証跡](../coverage/interaction-qualification/assertquery.json)には正常対照6件と実行可能な誤り6件を保存し、すべて正常終了後の出力差で検出しました。`@2`の[補助証跡](../coverage/interaction-qualification/assertquery-20261205.json)は、kirimasim `c738e43d910d`での正常対照7件と誤り7件です。加えた誤りは、値を戻した後にもう一度立ち上げ、立上りの時点の値が評価に入るものです。

kirimasim `eee8cd16ba1d`の[単一の全4,023件](../coverage/interaction-results/cross101-kirimasim-eee8cd16-paramassertlit.json)で`@1`の30件は全PASSでした。全450行でkirimasimの差は0件でした。
並行アサーションはkirimasimが未実装だったので`@1`には含めず、[実装を待つ候補](cross-verification-followup.md#models-waiting-for-kirimasim)に挙げていました。kirimasim `c738e43d910d`で動いたので`@2`に加えました（[追跡記録](cross-verification-followup.md#assertion-models-20261205)）。
kirimasim `c738e43d910d`の[単一の全4,552件](../coverage/interaction-results/full-20261205-kirimasim-c738e43d.json)では、`@2`の32件のうち30件がPASSです。残る2件は並行アサーションの中の`$countones(v) == 2`と`$countbits(v, '0) == 2`で、kirimasimは`sampled operand of this form`を未実装と報告します。
[全510行の1回実行](../coverage/interaction-qualification/assertquery-all-rows-20261205.json)では、kirimasimは486行が一致します。残る24行はすべて並行アサーションの中の`$countones`と`$countbits`の行で、kirimasimは未実装と報告します。

### 固定版の差異

[固定Icarus 13.0](../coverage/interaction-results/cross101-paramassertlit-icarus13.json)は18 pass・12 knownです。全行では即時アサーションの150行が一致し、遅延アサーションの300行を拒否します。
[固定Verilator 5.052](../coverage/interaction-results/cross101-paramassertlit-verilator5052-seed1.json)は[seed 73](../coverage/interaction-results/cross101-paramassertlit-verilator5052-seed73.json)でも17 pass・13 knownです。
`@2`の32件では、[Icarus 13.0](../coverage/interaction-results/assertion-models-20261205-icarus13.json)は12件がPASSで、並行アサーションも受け付けません。[Verilator 5.054](../coverage/interaction-results/assertion-models-20261205-verilator5054-seed1.json)はseed 1で20件、[seed 73](../coverage/interaction-results/assertion-models-20261205-verilator5054-seed73.json)で18件がPASSです。xとzを乱数にするので、値の差はseedで変わります。全510行では、Icarusは即時アサーションの150行が一致し、遅延アサーションと並行アサーションの360行を拒否します。Verilator 5.054（seed 1）は253行が一致します。

<a id="literal-argument-conversion"></a>

## リテラルの引数と変換（2026-11-07）

[`interaction_litarg.py`](../generators/interaction_litarg.py)は`literal_argument_conversion@1`を定義します。
第5章×第13章は全62件に対応し、第6章×第13章は二値の型・`real`・`string`の仮引数の行に対応します。

### 因子・対象範囲

リテラル（`-3`、`'1`、`'x`、`4'sb1010`、`4'b1010`、`'hff`、`2.5`、`1.5e1`、`-2.5`、`"AB"`）、
仮引数の型（`bit [7:0]`、`byte`、`logic [11:0]`、`logic signed [11:0]`、`int`、`real`、`string`）、
渡し方（位置指定、名前指定、既定値、`return`）、名前（通常の識別子、エスケープした識別子）を交差します。
合法472行から62件を選びます。全因子対169目標、必須8件を保持します。

### 何を区別するか

実引数・既定値・戻り値は、どれも代入と同じ規則で仮引数の型へ変換します（13.5、10.7）。
unbased unsizedは整数型の仮引数の幅いっぱいに広がり、[既定値の`'1`](../tests/gen/ch13/test_gen_cross_litarg_fill1_byte_default_escaped.sv)は`byte`で-1です。二値の型ではxが0になります。
実数は0.5を0から離れる向きに丸め、[`-2.5`を返す関数](../tests/gen/ch13/test_gen_cross_litarg_negreal_bit8_return_plain.sv)は`bit [7:0]`で253です。文字列リテラルは8ビットの文字を並べた符号なしの整数です。
エスケープした識別子は空白で終わるので、`\a+v `のように名前の後に空白を置きます（5.6.1）。

### 独立検算と実行結果

[`qualify_litarg.py`](../tools/qualify_litarg.py)は実際のSVからtask・function・仮引数・既定値を読み、リテラルを字句から値にして、代入の変換と表示の書式を適用します。全472プログラムが一致しました。
[補助証跡](../coverage/interaction-qualification/litarg.json)には正常対照8件と実行可能な誤り8件を保存し、すべて正常終了後の出力差で検出しました。

kirimasim `eee8cd16ba1d`の[単一の全4,023件](../coverage/interaction-results/cross101-kirimasim-eee8cd16-paramassertlit.json)で追加62件は全PASSです。全472行でkirimasimの差は0件です。

### 固定版の差異

[固定Icarus 13.0](../coverage/interaction-results/cross101-paramassertlit-icarus13.json)は57 pass・5 knownです。全行では422行が一致し、20行が異なり、30行を拒否します。差はすべて既定値の行です。
[固定Verilator 5.052](../coverage/interaction-results/cross101-paramassertlit-verilator5052-seed1.json)は[seed 73](../coverage/interaction-results/cross101-paramassertlit-verilator5052-seed73.json)でも57 pass・5 knownです。

<a id="hierarchical-process-control"></a>

## 階層名によるプロセスの制御（2026-11-08）

[`interaction_hierproc.py`](../generators/interaction_hierproc.py)は`hierarchical_process_control@1`を定義します。
第9章×第23章は全42件に対応し、第15章×第23章はイベントの起動の行、第13章×第23章はtaskの呼出しの行、第10章×第23章は値の書込みの行に対応します。

### 因子・対象範囲

操作（名前付きブロックの`disable`、イベントの`->`、即時代入で`@`を起こす、即時代入で`wait`を進める、ノンブロッキング代入、遅延のあるtaskの呼出し）、
階層名（下向き、孫への下向き、インスタンス配列の要素、ループ生成ブロックの中、`$root`から、モジュール名による上向き、兄弟のインスタンスへの上向き）、
タイミング（対象が時刻1から待つ、操作の後の時刻4から待つ）、操作する側（initial、自分のtask、`fork`-`join_none`の子）を交差します。
合法252行から42件を選びます。操作・タイミング・操作する側の3因子群を含む149目標、必須7件を保持します。

### 何を区別するか

階層名は、下向きの名前、`$root`からの名前、モジュール名や兄弟のインスタンス名による上向きの名前のどれでも同じ対象を指します（23.6、23.8）。
実行中のブロックを`disable`すると、そのブロックの後から続きます。[実行中でないブロックの`disable`](../tests/gen/ch23/test_gen_cross_hierproc_disable_root_late_initial.sv)は何もしません（9.6.2）。
待つプロセスのないイベントの起動と値の変化は失われますが、[`wait`](../tests/gen/ch23/test_gen_cross_hierproc_level_generate_late_initial.sv)は待ち始めに条件が成り立っていればすぐに進みます（9.4.3）。
ノンブロッキング代入の直後に読む値は古い値です。階層名で呼んだtaskは、定義したインスタンスの変数を書き、遅延は呼び出し元のプロセスで経過します。
操作する側は操作の前に値を表示するので、同じタイムスロットでほかのプロセスと表示の順序を競いません。

### 独立検算と実行結果

[`qualify_hierproc.py`](../tools/qualify_hierproc.py)は実際のSVからインスタンス・生成ブロック・task・名前付きブロックの木を作り、23.6と23.8の手順で名前を解決します。
各プロセスをActive領域とNBA領域を持つスケジューラで実行し、プロセスの開始の全順序で同じ出力になることを確かめました。全252プログラムが一致しました。
[補助証跡](../coverage/interaction-qualification/hierproc.json)には正常対照7件と実行可能な誤り7件を保存し、すべて正常終了後の出力差で検出しました。

kirimasim `28c6c1a1cb83`の[単一の全4,170件](../coverage/interaction-results/cross104-kirimasim-28c6c1a1-hierloop.json)で追加42件は全PASSです。全252行でkirimasimの差は0件です。

### 固定版の差異

[固定Icarus 13.0](../coverage/interaction-results/cross104-hierloop-icarus13.json)は36 pass・6 knownです。全行では`$root`を含む36行を構文エラーとし、残る216行は一致します。
[固定Verilator 5.052](../coverage/interaction-results/cross104-hierloop-verilator5052-seed1.json)は[seed 73](../coverage/interaction-results/cross104-hierloop-verilator5052-seed73.json)でも40 pass・2 knownです。全行ではインスタンス配列の要素と生成ブロックを通る`disable`の12行を未対応とし、残る240行は一致します。

<a id="hierarchical-name-display"></a>

## %mの階層名（2026-11-08）

[`interaction_hiername.py`](../generators/interaction_hiername.py)は`hierarchical_name_display@1`を定義します。
第21章×第23章は全65件に対応し、第21章×第27章は生成ブロックの中の行、第13章×第21章はサブルーチンの行、第9章×第21章は名前付きブロックとラベルの行、第12章×第21章はループのラベルの行に対応します。

### 因子・対象範囲

場所（トップ、子、孫、インスタンス配列の要素、ループ生成、名前付きの生成ブロック、名前のない生成ブロック）、
スコープ（モジュール、名前付きbegin、入れ子のbegin、名前付きfork、文のラベル、変数を宣言する`for`のラベル、task、automatic task、function）、
呼出し（自分のモジュール、下向き、`$root`から、モジュール名による上向き）、手続き（initial、final）を交差します。
合法177行から65件を選びます。スコープ・呼出し・手続きの3因子群を含む170目標、必須7件を保持します。

### 何を区別するか

`%m`は表示を含むモジュールのインスタンス、名前付きブロック、ラベル付きの文、サブルーチンの階層名を出します（21.2.1.5）。
サブルーチンは、自分のモジュール・下向き・`$root`・[上向き](../tests/gen/ch21/test_gen_cross_hiername_unnamedgen_task_up_initial.sv)のどこから呼んでも、定義の場所の名前になります。呼び出す側は先に自分の名前を表示します。
文のラベルと、変数を宣言する`for`のラベルは名前付きのブロックを作ります（9.3.5）。
名前のない生成ブロックは、同じスコープの生成構文を前から数えた番号で`genblk`と名付けます（27.6）。このモデルでは名前付きのループ生成が先にあるので`genblk2`です。
名前のない生成ブロックの中は外から参照できないので、その下向きと`$root`の呼出しは除きます。finalは関数に書ける文だけを持つので、taskの呼出しと`fork`-`join`を除きます。

### 独立検算と実行結果

[`qualify_hiername.py`](../tools/qualify_hiername.py)は実際のSVから木を作り、生成構文の番号から名前のない生成ブロックの名前を決め、ラベルとサブルーチンの名前を解決します。全177プログラムが一致しました。
[補助証跡](../coverage/interaction-qualification/hiername.json)には正常対照7件と実行可能な誤り7件を保存し、すべて正常終了後の出力差で検出しました。

kirimasim `28c6c1a1cb83`の[単一の全4,170件](../coverage/interaction-results/cross104-kirimasim-28c6c1a1-hierloop.json)で追加65件は全PASSです。全177行でkirimasimの差は0件です。

### 固定版の差異

[固定Icarus 13.0](../coverage/interaction-results/cross104-hierloop-icarus13.json)は45 pass・20 knownです。全行では文のラベルとループのラベルの28行、`$root`の24行を構文エラーとし、残る125行は一致します。
[固定Verilator 5.052](../coverage/interaction-results/cross104-hierloop-verilator5052-seed1.json)は[seed 73](../coverage/interaction-results/cross104-hierloop-verilator5052-seed73.json)でも58 pass・7 knownです。全行ではループのラベルの14行で、`%m`が`.unnamedblk1`を余分に足します。

<a id="array-query-loop"></a>

## 配列の問い合わせ関数とループ（2026-11-08）

[`interaction_arrayloop.py`](../generators/interaction_arrayloop.py)は`array_query_loop@1`を定義します。
第12章×第20章と第7章×第20章は全40件に対応し、第7章×第12章は`foreach`と`do`-`while`の行に対応します。

### 因子・対象範囲

次元（`[0:3]`、`[3:0]`、`[5:2]`、`[-2:1]`、パックの`[1:4]`、動的配列、キュー、空の動的配列）、
問い合わせ（変数、`typedef`の型の名前、2番目の次元、要素の選択`w[1]`）、
ループ（`for`、`while`、`do`-`while`、`repeat`、`foreach`）、範囲（左から右、小さい順、大きい順、`$size`で数える）を交差します。
合法440行から40件を選びます。全因子対151目標、必須7件を保持します。

### 何を区別するか

`$increment`は固定の次元で左が右以上なら1、そうでなければ-1、動的配列とキューでは-1です。`$low`と`$high`はそこから決まります（20.7）。
空の動的配列では`$right`と`$high`が-1、`$size`が0です。`$dimensions`はパックの次元も数え、`$unpacked_dimensions`は数えません。
[2番目の次元の問い合わせ](../tests/gen/ch20/test_gen_cross_arrayloop_neg_dim_for_leftright.sv)は負の範囲`[-2:1]`を左から右へ進みます。型の名前と2番目の次元は固定の大きさの次元だけに使います（20.7.1）。
`foreach`は左の添字から右へ進みます（12.7.3）。[空の配列の`do`-`while`](../tests/gen/ch20/test_gen_cross_arrayloop_empty_elem_do_highlow.sv)は一度実行して、ない要素のxを読みます（7.4.5）。

### 独立検算と実行結果

[`qualify_arrayloop.py`](../tools/qualify_arrayloop.py)は実際のSVの宣言から、アンパック・パックの順に次元を並べ、20.7の規則で問い合わせを計算して、文とループを直接評価します。全440プログラムが一致しました。
[補助証跡](../coverage/interaction-qualification/arrayloop.json)には正常対照7件と実行可能な誤り7件を保存し、すべて正常終了後の出力差で検出しました。

kirimasim `28c6c1a1cb83`の[単一の全4,170件](../coverage/interaction-results/cross104-kirimasim-28c6c1a1-hierloop.json)で追加40件は全PASSです。全440行でkirimasimの差は0件です。

### 固定版の差異

[固定Icarus 13.0](../coverage/interaction-results/cross104-hierloop-icarus13.json)は14 pass・26 knownです。全行では169行が一致し、49行が異なり、221行を拒否し、1行が終わりません。
[固定Verilator 5.052](../coverage/interaction-results/cross104-hierloop-verilator5052-seed1.json)は[seed 73](../coverage/interaction-results/cross104-hierloop-verilator5052-seed73.json)でも38 pass・2 knownです。全行では432行が一致し、8行が異なります。
内訳は[シミュレータ差異](simulator-differences.ja.md#hier-array-differences)を参照してください。

<a id="delay-value-form"></a>

## 遅延の値の書き方（2026-11-08）

[`interaction_delayval.py`](../generators/interaction_delayval.py)は`delay_value_form@1`を定義します。
第5章×第9章は全60件に対応し、第9章×第10章は代入の中の遅延の行、第3章×第9章は実数と時間リテラルの行に対応します。

### 因子・対象範囲

値（`3`、`(3'b101)`、`2.4`、`2.6`、`3ns`、`2700ps`、`(1'bx)`、`(1'bz)`、`(4'b00x1)`、`(-1)`）、
場所（文の前、即時代入の中、ノンブロッキング代入の中、`fork`の枝、task、`repeat`）、
開始（時刻0、時刻10）、精度（1ns、100ps）を交差します。時間単位はどれも1nsです。
合法222行から60件を選びます。全因子対126目標、必須7件を保持します。

### 何を区別するか

遅延は時間単位で値を求め、精度へ丸めてから待ちます（3.14.1）。時間リテラルは自分の単位から換算します（5.8）。
[`2.4`を2回待つ`repeat`](../tests/gen/ch9/test_gen_cross_delayval_real_down_repeat_later_unit.sv)は、精度1nsでは2ずつ進み、100psなら2.4ずつ進みます。丸めの境目の値は使いません。
xかzのビットを一つでも含む遅延は0です（9.4.1）。[ノンブロッキング代入の中の`(1'bx)`](../tests/gen/ch9/test_gen_cross_delayval_x_nba_later_tenth.sv)は、その時刻のNBA領域で値を変えます。
負の遅延は時間変数と同じ64ビットの符号なしの値なので、[その文](../tests/gen/ch9/test_gen_cross_delayval_neg_repeat_zero_unit.sv)は終わりまで実行されません。
現在の時刻に足すと最大値を超える場合と、精度へ換算すると最大値を超える場合は、規格が定めないので使いません。

### 独立検算と実行結果

[`qualify_delayval.py`](../tools/qualify_delayval.py)は実際のSVの`timeunit`と`timeprecision`から、各遅延の字句を精度の刻みに直します。
Active・Inactive・NBAの領域を持つスケジューラで、プロセスの開始の全順序を実行します。全222プログラムが一致しました。
[補助証跡](../coverage/interaction-qualification/delayval.json)には正常対照7件と実行可能な誤り7件を保存し、すべて正常終了後の出力差で検出しました。

kirimasim `28c6c1a1cb83`の[単一の全4,296件](../coverage/interaction-results/cross107-kirimasim-28c6c1a1-delaypkgesc.json)で追加60件は全PASSです。全222行でkirimasimの差は0件です。

### 固定版の差異

[固定Icarus 13.0](../coverage/interaction-results/cross107-delaypkgesc-icarus13.json)は全60件がPASSで、全222行も一致します。
[固定Verilator 5.052](../coverage/interaction-results/cross107-delaypkgesc-verilator5052-seed1.json)はseed 1で46 pass・14 known、[seed 73](../coverage/interaction-results/cross107-delaypkgesc-verilator5052-seed73.json)で43 pass・17 knownです。
全行では、xかzを含む遅延の37行が異なり、zの遅延の12行を未対応とします。

<a id="package-name-lookup"></a>

## packageの名前の探索（2026-11-08）

[`interaction_pkglookup.py`](../generators/interaction_pkglookup.py)は`package_name_lookup@1`を定義します。
第12章×第26章は全37件に対応し、第13章×第26章は関数の呼出しの行に対応します。

### 因子・対象範囲

`lk_p`の入れ方（モジュールのwildcard import、ブロックのwildcard import、明示のimport、`lk_p::`）、
競う名前（なし、手続きの前の宣言、ブロックの変数、ブロックでの`lk_q`のwildcard import、手続きの後の宣言、手続きの後の`lk_q`のwildcard import）、
参照（変数`n`、関数`f()`）、ループ（`for`、`while`、`repeat`、`do`-`while`）を交差します。
不正な組合せを除いた合法148行から37件を選びます。入れ方・競う名前・参照の3因子群を含む125目標、必須7件を保持します。

### 何を区別するか

参照のあるスコープで、宣言と明示のimportを先に探し、なければその点より前のwildcard importを探して、外側のスコープへ進みます（26.3）。
そのため[ブロックのwildcard import](../tests/gen/ch26/test_gen_cross_pkglookup_block_wild_outer_decl_var_for.sv)は、手続きの前のモジュールの宣言より先に見つかります。
関数の呼出しはスコープの終わりまでの宣言を探すので、[手続きの後のモジュールの関数](../tests/gen/ch26/test_gen_cross_pkglookup_module_wild_later_decl_call_repeat.sv)が、前のwildcard importより優先します。
参照より後のwildcard importは使いません。明示のimportと同じスコープの宣言、参照でimportされた名前の後の宣言、二つのwildcard importが同じ名前を与える参照は不正なので除きます。

### 独立検算と実行結果

[`qualify_pkglookup.py`](../tools/qualify_pkglookup.py)は実際のSVのpackage・import・宣言を文字の順に読み、26.3の手順でスコープごとに探します。全148プログラムが一致し、除いた不正な28行はすべてエラーとしました。
[補助証跡](../coverage/interaction-qualification/pkglookup.json)には正常対照7件と実行可能な誤り7件を保存し、すべて正常終了後の出力差で検出しました。

kirimasim `28c6c1a1cb83`の[単一の全4,296件](../coverage/interaction-results/cross107-kirimasim-28c6c1a1-delaypkgesc.json)で追加37件は全PASSです。全148行でkirimasimの差は0件です。

### 固定版の差異

[固定Icarus 13.0](../coverage/interaction-results/cross107-delaypkgesc-icarus13.json)と[固定Verilator 5.052](../coverage/interaction-results/cross107-delaypkgesc-verilator5052-seed1.json)（[seed 73](../coverage/interaction-results/cross107-delaypkgesc-verilator5052-seed73.json)も）は、全37件と全148行で一致します。

<a id="escaped-name-binding"></a>

## エスケープした識別子の結合（2026-11-08）

[`interaction_escname.py`](../generators/interaction_escname.py)は`escaped_name_binding@1`を定義します。
第5章×第23章は全29件に対応し、第5章×第13章はtaskの行、第5章×第27章は生成ブロックの行に対応します。

### 因子・対象範囲

名前を付けるもの（モジュール、インスタンス、ポート、パラメータ、変数、task、生成ブロック）、
宣言の書き方（平易、同じ文字のエスケープ、`+1`を含むエスケープ、エスケープしたキーワード）、
参照（宣言と同じ書き方、平易な形とエスケープした形の入れ替え）、参照を終える空白（空白、タブ、改行、複数の空白）を交差します。
合法126行から29件を選びます。全因子対100目標、必須7件を保持します。

### 何を区別するか

エスケープした識別子は`\`から次の空白までで、`\`と終わりの空白は名前に含みません。`\abc`と`abc`は同じ名前で、エスケープしたキーワードは利用者の名前です（5.6.1）。
階層名では、[エスケープしたインスタンス名](../tests/gen/ch5/test_gen_cross_escname_inst_special_same_newline.sv)の後に改行などの空白を置いてからピリオドを続けます（23.6）。
`+1`を含む名前には`+`の前の部分と同じ名前の宣言を別に置き、[名前を誤って分けると値が変わる](../tests/gen/ch5/test_gen_cross_escname_var_special_same_tab.sv)ようにします。

### 独立検算と実行結果

[`qualify_escname.py`](../tools/qualify_escname.py)は実際のSVを5.6の規則で字句に分け、モジュール・パラメータ・ポート・変数・task・生成ブロックを名前で結合して評価します。全126プログラムが一致しました。
[補助証跡](../coverage/interaction-qualification/escname.json)には正常対照7件と実行可能な誤り7件を保存し、すべて正常終了後の出力差で検出しました。

kirimasim `28c6c1a1cb83`の[単一の全4,296件](../coverage/interaction-results/cross107-kirimasim-28c6c1a1-delaypkgesc.json)で追加29件は全PASSです。全126行でkirimasimの差は0件です。

### 固定版の差異

[固定Icarus 13.0](../coverage/interaction-results/cross107-delaypkgesc-icarus13.json)と[固定Verilator 5.052](../coverage/interaction-results/cross107-delaypkgesc-verilator5052-seed1.json)（[seed 73](../coverage/interaction-results/cross107-delaypkgesc-verilator5052-seed73.json)も）は、全29件と全126行で一致します。

<a id="scoped-class-declaration"></a>

## moduleとgenerateブロックで宣言したクラス（2026-11-08）

[`interaction_scopeclass.py`](../generators/interaction_scopeclass.py)は`scoped_class_declaration@1`を定義します。
第8章×第23章は全48件に対応し、第8章×第27章は生成ブロックで宣言した36件に対応します。

### 因子・対象範囲

クラスを宣言する場所（子module、forの生成ブロック、if-elseの生成ブロック、caseの生成ブロック）、
メソッドが読むもの（パラメータ`P`、局所パラメータ`L`、変数`v`、関数`f()`）、
呼び出す場所（宣言したスコープの`initial`、topからの階層名）、
メソッド（インスタンスメソッド、クラススコープで呼ぶ静的メソッド、`super.get()`に1000を足す派生クラスのメソッド）、
同じ名前（なし、クラスの静的メンバー、外側のスコープ）を交差します。子moduleは`P`が1と2の二つのインスタンスにします。
静的メソッドは宣言したスコープからだけ呼ぶので、階層名との組合せを除きます。
合法240行から48件を選びます。場所・読むもの・同じ名前の3因子群を含む148目標、必須7件を保持します。

### 何を区別するか

メソッドの中の名前は、クラスのメンバーと継承したメンバーを先に探し、次にクラスを宣言したスコープと、その外側のスコープを探します（23.9）。
そのため[forの生成ブロックのクラス](../tests/gen/ch8/test_gen_cross_scopeclass_gen_for_local_local_instance_outer.sv)は、そのブロックの`L`を読み、子moduleとtopの同じ名前は使いません。
変数は二回の読み出しの間に100増やし、メソッドが呼出し時の値を読むことを確かめます。
条件の生成では選ばれたブロックだけが存在し、両方の分岐にある同じ名前のクラス`C`は別の型です（27.5）。
[ifの分岐で静的メソッドが呼ぶ`f()`](../tests/gen/ch8/test_gen_cross_scopeclass_gen_if_function_local_static_property.sv)は、クラスの静的メソッドが外側の関数を隠します。
topから[`u1.g[0].h.get()`](../tests/gen/ch8/test_gen_cross_scopeclass_gen_for_variable_hier_derived_outer.sv)で呼んでも、名前は宣言の場所で結合し、topの同じ名前は読みません。

### 独立検算と実行結果

[`qualify_scopeclass.py`](../tools/qualify_scopeclass.py)は実際のSVのmodule・生成構文・宣言・クラス・`initial`を読みます。
インスタンスごとにパラメータで展開し、forはgenvarごとのブロックを、if・caseは条件が成り立つブロックだけを作ります。
メソッドの名前は23.9の順で探し、`initial`を遅延の順に実行します。全240プログラムが一致しました。
[補助証跡](../coverage/interaction-qualification/scopeclass.json)には正常対照7件と実行可能な誤り7件を保存し、すべて正常終了後の出力差で検出しました。

kirimasim `f029ddd0eee1`の[単一の全4,416件](../coverage/interaction-results/cross110-kirimasim-f029ddd0-scopecaselit.json)では、追加48件のうち42件がPASSで、6件がfailです。
failは、if・caseの生成ブロックのクラスが静的プロパティを持つ行です。インスタンスにならない分岐の、静的プロパティを持つクラスとその型の変数で、kirimasimが内部エラーになります。
全240行では、この形の30行がすべて同じ内部エラーで、ほかの210行は一致します。期待値は規格どおりのままです。
kirimasim `33cee3fa2f0d`でも同じ6件が同じ内部エラーになり、Ubuntu 24.04のGCC 13.3でビルドした[Nightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/42477954992)でも終了コード3で失敗しました。

### 固定版の差異

[固定Icarus 13.0](../coverage/interaction-results/cross110-scopecaselit-icarus13.json)は11件がPASSで37件がknownです。生成ブロックの中のクラスは、コンパイラの内部の検査で止まります。
moduleで宣言したクラスの静的メソッドの呼出し`C::get()`は構文エラーです。全240行では48行が一致し、192行を拒否します。
[固定Verilator 5.052](../coverage/interaction-results/cross110-scopecaselit-verilator5052-seed1.json)は、seed 1と[seed 73](../coverage/interaction-results/cross110-scopecaselit-verilator5052-seed73.json)のどちらも全48件がPASSで、全240行も一致します。
kirimasimがfailする6件も、Verilatorは期待値と一致します。

<a id="case-literal-wildcard"></a>

## case項目のリテラルの?・z・xの桁（2026-11-08）

[`interaction_casedigit.py`](../generators/interaction_casedigit.py)は`case_literal_wildcard@1`を定義します。
第5章×第12章は全24件に対応します。

### 因子・対象範囲

項目のリテラルの基数（2進、8進、16進、10進）、桁（`?`、`z`、`x`）、先頭の桁（不定値、既知の値）、
幅（6ビット、8ビット、12ビット、無サイズ）、文（`case`、`casez`、`casex`、`case inside`）を交差します。
10進は不定値の桁を一つだけ書けるので先頭は不定値だけ、16進の2桁は6ビットに入らないので除きます。
合法312行から24件を選びます。桁・先頭の桁・文の3因子群を含む136目標、必須7件を保持します。
各プログラムは8ビットの選択式を5回比べます。不定値の位置を既知の値で埋めた値、既知の位置を一つ反転した値、既知の位置をzにした値とxにした値、項目と同じ4値の値です。

### 何を区別するか

`?`は`z`の別の書き方で、16進の一桁は4ビット、8進は3ビットを決めます。10進の`x`・`z`・`?`は全ビットを決めます（5.7.1）。
リテラルが幅より短いときは、先頭のビットがxかzならその値で、そうでなければ0で左を埋めます。
caseは、そのあと選択式と項目を広いほうの幅へ0で広げます（12.5）。
そのため[`6'b1z0z`](../tests/gen/ch5/test_gen_cross_casedigit_bin_z_known_narrow_casez.sv)の上の2ビットは0で、[`12'b?1?0`](../tests/gen/ch5/test_gen_cross_casedigit_bin_q_wild_wide_casez.sv)の上のビットはzです。
`casez`はzを、`casex`はxとzを、どちらの側にあっても比べません（12.5.1）。
`case inside`は項目の側のxとzだけを比べず、選択式のxやzは一致しません（12.5.4、11.4.6）。[`8'hx5`の`case inside`](../tests/gen/ch5/test_gen_cross_casedigit_hex_x_wild_same_inside.sv)で、この非対称を確かめます。

### 独立検算と実行結果

[`qualify_casedigit.py`](../tools/qualify_casedigit.py)は実際のSVのリテラルを5.7.1で読み、文の種類ごとの規則でビットを比べます。全312プログラムが一致しました。
[補助証跡](../coverage/interaction-qualification/casedigit.json)には正常対照7件と実行可能な誤り7件を保存し、すべて正常終了後の出力差で検出しました。

kirimasim `f029ddd0eee1`の[単一の全4,416件](../coverage/interaction-results/cross110-kirimasim-f029ddd0-scopecaselit.json)で追加24件は全PASSです。全312行でkirimasimの差は0件です。

### 固定版の差異

[固定Icarus 13.0](../coverage/interaction-results/cross110-scopecaselit-icarus13.json)は18件がPASSです。`case inside`の6件は構文エラーです。全312行では`case inside`以外の234行が一致します。
[固定Verilator 5.052](../coverage/interaction-results/cross110-scopecaselit-verilator5052-seed1.json)（[seed 73](../coverage/interaction-results/cross110-scopecaselit-verilator5052-seed73.json)も）は、zを含む値をタスクの引数に渡すところを、未対応のtristateの構文として全行で拒否します。

<a id="aggregate-literal-key"></a>

## 構造体リテラルのキー（2026-11-08）

[`interaction_agglit.py`](../generators/interaction_agglit.py)は`aggregate_literal_key@1`を定義します。
第5章×第7章は全48件に対応します。

### 因子・対象範囲

構造体は、`nib_t`（`logic [3:0]`）のメンバー`a`、int・`nib_t`・byte・integerの4メンバーを持つ構造体`n`、intの配列`q[2]`を持ちます。
キー（位置、メンバー名、複製、default、入れ子のパターンの型キー、型キーとdefault、メンバー名と型キーとdefault、二回書いた型キー）、
値（`'1`、`'x`、`-2`、`2.5`、`12'h9f5`、`3'sb101`）、文脈（宣言の初期値、手続きの代入、型付きのパターン式、localparam）を交差します。
全192行が合法で、48件を選びます。全因子対104目標、必須7件を保持します。

### 何を区別するか

構造体リテラルは、位置・メンバー名・型・defaultで値を与えます（5.10、10.9.2）。
メンバー名が先、次に型が一致する型キー、最後にdefaultです。同じ型キーを二回書けば後の値を使います。
defaultは、名前でも型でも決まらない構造体と配列のメンバーの中へ降り、そこでも型キーを当てはめます。
intとintegerは状態の数が違うので一致する型ではなく（6.22.1）、[intのキーはintegerに当たりません](../tests/gen/ch5/test_gen_cross_agglit_type_default_fillx_assign.sv)。
値は各メンバーへの代入として変換します（10.7）。`3'sb101`は符号を広げ、`12'h9f5`は切り詰め、`2.5`は3に丸め、二値のメンバーではxが0になります。
defaultがないときに型キーが入れ子へ降りるかは読み方が分かれるので、その形では型キーを入れ子のパターンに直接書きます。

### 独立検算と実行結果

[`qualify_agglit.py`](../tools/qualify_agglit.py)は実際のSVのtypedefを型に読み、パターンを10.9の規則で当てはめて、各メンバーの型へ変換します。全192プログラムが一致しました。
[補助証跡](../coverage/interaction-qualification/agglit.json)には正常対照7件と実行可能な誤り7件を保存し、すべて正常終了後の出力差で検出しました。

kirimasim `f029ddd0eee1`の[単一の全4,416件](../coverage/interaction-results/cross110-kirimasim-f029ddd0-scopecaselit.json)では、追加48件のうち40件がPASSで、localparamの8件がunsupportedです。
kirimasimは非パックの構造体のlocalparamをまだ実装していません。全192行では、localparamの48行がunsupportedで、ほかの144行は一致します。

### 固定版の差異

[固定Icarus 13.0](../coverage/interaction-results/cross110-scopecaselit-icarus13.json)は非パックの構造体を実装しておらず、全48件と全192行を拒否します。
[固定Verilator 5.052](../coverage/interaction-results/cross110-scopecaselit-verilator5052-seed1.json)（[seed 73](../coverage/interaction-results/cross110-scopecaselit-verilator5052-seed73.json)も）は15件がPASSで、33件がknownです。
defaultを入れ子の構造体と配列へ降ろさず、typedefの名前の型キーを受け付けず、`'x`を二値で読みます。全192行では60行が一致します。

<a id="simulation-end-sources"></a>

## 終了を呼ぶ場所とシミュレーションの終わり方（2026-11-14）

[`interaction_simend.py`](../generators/interaction_simend.py)は`simulation_end_sources@1`を定義します。
第9章×第20章は全42件に対応します。第13章×第20章はtaskとfunctionから呼ぶ件、第20章×第24章はprogramから呼ぶ件に対応します。

### 因子・対象範囲

終了のタスク（`$finish`、`$fatal`、`$exit`）、呼ぶ場所（initial、always、join_noneでforkした子、automaticのtask、automaticのfunction）、
時刻5までの待ち方（遅延、名前付きイベント、変数の変化）、呼ぶ側のスコープ（トップのmodule、子のインスタンス、入れ子のprogram）、
時刻8に予定した2番目の終了（なし、`$finish`、`$fatal`）を交差します。
programにはalwaysを置けないので（24.3）、その組を除きます。`$exit`はprogramからだけ呼びます。
moduleのスレッドから呼んだ`$exit`は、20.2では全programの完了を待つ暗黙の`$finish`、24.7では無視となり、読み方で結果が変わるためです。
合法288行から42件を選びます。タスク・場所・スコープ、場所・待ち方・スコープ、タスク・スコープ・2番目の終了の3因子群を含む205目標と、必須10件を保持します。

### 何を区別するか

各プログラムは、呼ぶ直前に時刻・場所・スコープ・タスクを1行表示し、一つのfinal手続きで終了時刻と次の値を表示します。
時刻3の書込み、偶数時刻のクロックの立上りの数、呼んだスレッドで1後の書込み、forkの親で20後の書込み、時刻7の遅延とイベントによる書込み、時刻8の2番目の終了の直前の書込みです。
`$finish`はシミュレーションを終え（20.2）、`$fatal`は暗黙の`$finish`を呼びます（20.10）。
`$exit`は、programのinitialから始まったスレッドから呼ぶと、そのprogramのinitialと子孫をすべて終えます（24.7）。唯一のprogramが終わると、24.3の暗黙の`$finish`が実行を終えます。
どの行も時刻5で終わり、final手続きは時刻3の書込みと時刻2のクロックの立上りだけを示します。
終了コードは`$fatal`を呼んだときに0以外、それ以外は0で、[時刻8の`$fatal`が実行されないこと](../tests/gen/ch20/test_gen_cross_simend_finish_function_delay_child_fatal.sv)も確かめます。
時刻5に動くのは、呼ぶプロセスと、その待ちを解くプロセスだけです。終了を呼んだ後、同じ時刻のうちに実行される文は規格が定めないので観測しません。
final手続きは実行順が定まらないので（9.2.3）、一つだけにします。

### 独立検算と実行結果

[`qualify_simend.py`](../tools/qualify_simend.py)は実際のSVを構文として読み、小さなイベントスケジューラで実行します。
プロセスの順序を正順と逆順、`$finish`の後を即時に終えるか同じ時刻の終わりまで続けるかの4通りで実行し、すべてが同じ出力と終了コードになることを求めます。全288プログラムが期待値と一致しました。
[補助証跡](../coverage/interaction-qualification/simend.json)には、kirimasim `afc7733c8167`での正常対照6件と実行可能な誤り10件を保存しました。誤りはすべて正常終了後の出力差で検出しました。

kirimasim `afc7733c8167`の[単一の全4,455件](../coverage/interaction-results/full-20261114-kirimasim-afc7733c.json)で、追加42件は全PASSです。
[全288行の1回実行](../coverage/interaction-qualification/simend-all-rows-20261114.json)でも、kirimasimは全行が一致しました。

### 固定版の差異

[固定Icarus 13.0](../coverage/interaction-results/simend-20261114-icarus13.json)は38件がPASSです。`$exit`の4件は実行できません。全288行では、`$exit`の36行以外の252行が一致します。
[固定Verilator 5.052](../coverage/interaction-results/simend-20261114-verilator5052-seed1.json)（[seed 73](../coverage/interaction-results/simend-20261114-verilator5052-seed73.json)も）は20件がPASSです。
入れ子のprogramを未対応として拒否し、`$fatal`ではfinal手続きを実行しません。全288行では90行が一致します。

<a id="program-interface-regions"></a>

## programとinterfaceの間の書込みと反応の領域（2026-11-14）

[`interaction_progif.py`](../generators/interaction_progif.py)は`program_interface_regions@2`を定義します。2026-12-02にvirtual interfaceの経路を加え、`@1`から上げました。
第24章×第25章は全40件に対応します。第4章×第24章はprogramから書く件、第13章×第25章はinterfaceのtask・functionを通す件に対応し、第4章×第25章も補強します。

### 因子・対象範囲

呼出し側（program、module）、interfaceへの経路（ポート、modport、階層名、virtual interface）、書き方（直接の代入、interfaceのtask、`#0`の後に書くinterfaceのtask、interfaceのvoid function、呼出し側のtaskから呼ぶinterfaceのtask）、
代入（blocking、NBA）、xへの反応（always、always_comb、連続代入、NBAで書くalways）、反応を置く場所（interfaceの中、interfaceをポートで受けるmodule）を交差します。
全640行が合法です。functionの中のNBAは13.4.4が、programからinterfaceのサブルーチンを呼ぶことは24.5が認めています。
virtual interfaceの経路では、呼出し側が`virtual bus_if v`を宣言し、時刻5の前にトップのmoduleのinterfaceのインスタンスを代入します。`v`を通した名前はそのインスタンスの名前です（25.9）。この経路はkirimasimが未実装の間は外していましたが、`7881392117fa`で動いたので加えました（[追跡記録](cross-verification-followup.md#program-interface-virtual-route-20261202)）。
合法640行から40件を選びます。呼出し側・代入・反応、呼出し側・書き方・代入、呼出し側・経路・書き方、呼出し側・反応・場所の3因子群を含む238目標と、必須12件を保持します。

### 何を区別するか

呼出し側は時刻5に進捗を1にしてから、interfaceの変数x（初期値`8'h11`）へ`8'h5a`を書きます。書いた直後、`#0`の後（進捗を2にした直後）、その1後に、xと反応が書くy（初期値`8'h12`）を読みます。
時刻1から待つ観測プロセスは、yが変わるたびに、その時点の進捗・時刻・回数を記録します。
programのコードと、programから呼んだサブルーチンは、宣言した場所にかかわらずReactive領域群で実行されます（24.3.1、24.5）。programの`#0`はRe-Inactive領域で再開し（4.4.2.7）、NBAはRe-NBA領域で更新されます（24.3.1）。
programの書込みに反応する設計側のプロセスはActive領域群で起床し（24.3.2）、Reactive領域群が空になるまで動きません（4.5）。そのためprogramは、書いた直後も`#0`の後も古いyを読み、観測プロセスは進捗2を見ます。
moduleのblocking書込みでは、blockingで書く反応がActive領域で動き、`#0`で再開するInactive領域（4.4.2.3）より先に終わります。そのためmoduleは`#0`の後に新しいyを読み、観測プロセスは進捗1を見ます。
NBAの書込みや、NBAで書く反応は、`#0`の再開より後のNBA・Re-NBA領域で更新されます。
moduleが書いた直後のyの読取りは、4.7の割込みで反応が先に動くことがあり値が定まらないので、programの場合だけ置きます。

### 独立検算と実行結果

[`qualify_progif.py`](../tools/qualify_progif.py)は実際のSVを構文として読み、4.5の領域（Active・Inactive・NBA・Reactive・Re-Inactive・Re-NBA）を持つイベントスケジューラで実行します。
スレッドは開始した手続きの領域群を保ち、modportは列挙した名前だけを通し、virtual interfaceは代入されたインスタンスを指します（ヌルのまま使うと止めます）。同じ領域の事象を正順と逆順で処理し、書込みで起床したプロセスがその場で割り込むかどうかを変えた4通りで実行し、すべてが同じ出力になることを求めます。全640プログラムが期待値と一致しました。
moduleの書込みの直後にyを読む版は4通りで出力が分かれ、競合として退けられることも、単体テストで確かめています。
[補助証跡](../coverage/interaction-qualification/progif.json)には、kirimasim `77c27531437c`での正常対照6件と実行可能な誤り9件を保存しました。誤りはすべて正常終了後の出力差で検出しました。`@2`の[補助証跡](../coverage/interaction-qualification/progif-20261202.json)は、kirimasim `7881392117fa`での正常対照8件と誤り11件です。加えた誤りは、virtual interfaceが同じinterfaceの別のインスタンスを持つものと、それを通して古い値を書くものです。

kirimasim `77c27531437c`の[単一の全4,485件](../coverage/interaction-results/full-20261114-kirimasim-77c27531.json)で、`@1`の30件は全PASSでした。
[全480行の1回実行](../coverage/interaction-qualification/progif-all-rows-20261114.json)でも、kirimasimは全行が一致しました。
kirimasim `7881392117fa`の[単一の全4,519件](../coverage/interaction-results/full-20261202-kirimasim-78813921.json)では、`@2`の40件のうち32件がPASSです。残る8件はvirtual interfaceを通してinterfaceのtaskやfunctionを呼ぶもので、kirimasimでは書込みがインスタンスに届きません（[kirimasim#149](https://github.com/kurochan001/kirimasim/issues/149)）。
[全640行の1回実行](../coverage/interaction-qualification/progif-all-rows-20261202.json)では、kirimasimは496行が一致し、残る144行はすべてvirtual interfaceの経路です（サブルーチンを通す128行と、kirimasimが未実装と報告する直接のNBAの16行）。

### 固定版の差異

[固定Icarus 13.0](../coverage/interaction-results/progif-20261114-icarus13.json)は6件がPASSです。interfaceのポート、modportのimport、functionの中のNBAを受け付けず、programのblocking代入をReactive領域で実行しません。全480行では57行が一致します。
[固定Verilator 5.052](../coverage/interaction-results/progif-20261114-verilator5052-seed1.json)（[seed 73](../coverage/interaction-results/progif-20261114-verilator5052-seed73.json)も）は20件がPASSです。
programをmoduleと同じ領域で実行し、`#0`の直後のblocking書込みにalways・always_comb・連続代入が反応しないことがあります。全480行では372行が一致します。
`@2`の40件では、[Icarus 13.0](../coverage/interaction-results/progif-20261202-icarus13.json)は6件がPASSで、virtual interfaceを受け付けません（全640行では57行）。[Verilator 5.054](../coverage/interaction-results/progif-20261202-verilator5054-seed1.json)（[seed 73](../coverage/interaction-results/progif-20261202-verilator5054-seed73.json)も）は26件がPASSで、全640行では502行が一致します。差異はほかの経路と同じ種類です。[固定版の差異一覧](simulator-differences.ja.md#program-interface-differences)も参照してください。

<a id="program-hierarchy-instances"></a>

## programのインスタンスを階層に置く方法（2026-11-14）

[`interaction_progmod.py`](../generators/interaction_progmod.py)は`program_hierarchy_instances@1`を定義します。
第23章×第24章は全24件に対応し、第21章×第24章（%mの階層名）も補強します。

### 因子・対象範囲

programのインスタンスの置き方（トップに入れ子で宣言した、ポートのない暗黙のインスタンス、入れ子で宣言してトップで明示したインスタンス、コンパイル単位で宣言してトップで明示したインスタンス、同じく子のmoduleで明示したインスタンス、明示しないトップレベルのprogramの暗黙のインスタンス）、
インスタンスの数（1個、2個）、トップの変数への書き方（トップからの階層名、入れ子のprogramから親の名前だけ）、
パラメータ（既定値、インスタンスでの名前による指定、defparam）、2個目が1個目のprogramの変数を階層名で読むかどうか、ポートを持つ入れ子のprogramを明示しないで置くかどうかを交差します。
暗黙のインスタンスは1個だけで、ポートとインスタンスのパラメータ指定を持ちません（24.3）。名前だけで親の変数を読めるのは、同じスコープで宣言して置いた入れ子のprogramだけです（23.4）。
2個で既定のパラメータでは遅延が等しく、同じ時刻の書込みが競合するので除きます。トップレベルの暗黙のインスタンスへのdefparamも除きます。
ref ポートの経路は、kirimasimが未実装なので外し、[実装待ちの一覧](cross-verification-followup.md#models-waiting-for-kirimasim)に載せました。
合法66行から24件を選びます。置き方・書き方・パラメータ、置き方・数・相手の読取り、置き方・パラメータ・置くだけのprogramの3因子群を含む142目標と、必須6件を保持します。

### 何を区別するか

各インスタンスは、パラメータDの時刻に、パラメータKと入力ポートbaseの和をトップの変数totalへ足し、%mの階層名と時刻と足した値を表示します。
2個のときは、2個目が階層名で1個目の局所変数を読み、その値も表示します。programの間をまたぐ階層名は24.3が認めています。
パラメータは既定値、インスタンスの指定、defparamの順に決まり（23.10）、%mはインスタンスの階層名を出します（21.2.1.5）。
ポートのない入れ子のprogramは、宣言と同じ名前のインスタンスとして1回だけ置かれ、明示しないトップレベルのprogramはトップレベルのインスタンスになります（24.3）。ポートを持つ入れ子のprogramは、明示しなければ動きません（23.4）。
すべてのprogramのinitial手続きが終わると、24.3の暗黙の`$finish`が実行を終えるので、時刻50のmoduleの表示は出ず、final手続きは最後のprogramの終了時刻と合計を表示します。

### 独立検算と実行結果

[`qualify_progmod.py`](../tools/qualify_progmod.py)は実際のSVを構文として読み、階層を組み立て（暗黙のインスタンス化、パラメータの決定、名前の探索）、moduleの処理をActive領域、programの処理をReactive領域で実行します。
同じ領域のプロセスを正順と逆順で実行し、両方が同じ出力になることを求めます。全66プログラムが期待値と一致しました。
[補助証跡](../coverage/interaction-qualification/progmod.json)には、kirimasim `77c27531437c`での正常対照5件と実行可能な誤り7件を保存しました。誤りはすべて正常終了後の出力差で検出しました。正常対照は、kirimasimが一致する置き方の行から選びました。

kirimasim `77c27531437c`の[単一の全4,509件](../coverage/interaction-results/full-20261114-kirimasim-77c27531-progmod.json)で、追加24件のうち20件がPASSです。
残る4件は、パラメータを持ちポートのない入れ子のprogramです。kirimasimはこれを暗黙にインスタンス化せず、programが動かないので時刻50の表示が出るか、defparamの対象が見つからずに止まります。パラメータのない入れ子のprogramは正しく動き、パラメータを持つ入れ子のmoduleでも同じことが起きます。期待値は変えていません。
[全66行の1回実行](../coverage/interaction-qualification/progmod-all-rows-20261114.json)では、kirimasimは58行が一致し、この置き方の8行が一致しません。

### 固定版の差異

[固定Icarus 13.0](../coverage/interaction-results/progmod-20261114-icarus13.json)は24件とも一致しません。入れ子のprogramのインスタンスを作れず、全programの終了後も時刻50のmoduleの表示を実行します。
Verilator 5.054（[seed 1](../coverage/interaction-results/progmod-20261114-verilator5054-seed1.json)、[seed 73](../coverage/interaction-results/progmod-20261114-verilator5054-seed73.json)）も24件とも一致しません。入れ子のprogramを未対応とし、全programの終了後も実行を続けます。全66行の1回実行（Verilator 5.052）でも、IcarusとVerilatorはどの行も一致しません。[固定版の差異一覧](simulator-differences.ja.md#program-hierarchy-differences)も参照してください。

<a id="assertion-control"></a>

## アサーション制御タスクの選択と効果（2026-12-05）

[`interaction_assertctl.py`](../generators/interaction_assertctl.py)は`assertion_control@1`を定義します。
第16章×第20章は全31件に対応します。第4章×第20章は待ち行列の報告に制御を掛ける行、第20章×第23章は子インスタンスのアサーションの行に対応します。
kirimasim `c738e43d910d`で[実装を待つ候補](cross-verification-followup.md#models-waiting-for-kirimasim)のアサーション制御が動いたので加えました（[追跡記録](cross-verification-followup.md#assertion-models-20261205)）。

### 因子・対象範囲

制御（Off、Kill、FailOff、PassOff、Lockの後のOff）、形（タスク、`$assertcontrol`で全種類、自身の種類のビット、別の種類のビット）、
アサーション（即時、`#0`、`final`、並行の`assert property`）、置き場所（トップのmodule、子インスタンス）、
対象（全体、トップのスコープとlevels=0、トップのスコープとlevels=1、アサーションの階層名）、制御の時期（時刻1の評価の前、評価が報告を待ち行列に入れた後の`#0`）、結果（成功、失敗）を交差します。
同じタイムスロットで既に始まった並行アサーションの試行に制御が届くかと、待ち行列にある遅延アサーションの報告にFailOff・PassOffが効くかは、20.11が定めていないので除きます。
合法1,984行から31件を選びます。制御・アサーション・時期の3因子群を含む252目標と、必須8件を保持します。

### 何を区別するか

アサーションは時刻1、3、5のクロックの立上りで評価します。制御は時刻1の評価の前か後に掛け、時刻3の評価はその制御の下で行い、時刻4に同じ形の対の制御（On、FailOn、PassOn、Unlock）で戻してから時刻5に評価します。
タスクの形は、On・Off・Killがassertion_type 15、動作の制御が31の`$assertcontrol`と同じです（20.11）。制御はassertion_typeのビット（表20-6）とassert（directive_typeのビット1）、スコープとlevels、名前で選んだアサーションにだけ効きます。levelsは21.7.1.2のとおりで、1はそのスコープだけ、0はその下の全体です。
Offは新しい検査を止めますが、[待ち行列にある遅延アサーションの報告](../tests/gen/ch20/test_gen_cross_assertctl_off_task_observed_top_name_queued_fail.sv)は残して出させます。[Killはそれも消します](../tests/gen/ch20/test_gen_cross_assertctl_kill_task_observed_top_name_queued_fail.sv)。即時アサーションは評価の時点で報告を終えているので、後の制御は時刻1の報告に効きません。
[Lockの後のOff](../tests/gen/ch20/test_gen_cross_assertctl_locked_all_types_observed_top_scope0_before_fail.sv)は効かず、Unlockまで状態は変わりません。FailOffとPassOffは、それぞれの動作だけを止めます。

### 独立検算と実行結果

[`qualify_assertctl.py`](../tools/qualify_assertctl.py)は実際のSVを構文として読み、タスクの形を対応する`$assertcontrol`に直してから、型・directive・スコープ・levels・名前の選択とLock・On・Off・Kill・動作の制御を適用します。
Active・Inactive・Observed・Reactive・Postponedの領域を持つスケジューラで、ポートの接続による子インスタンスへの伝わりも含めて実行します。即時アサーションはその場で、`#0`はObserved領域、`final`はPostponed領域、並行アサーションはタイムスロットの始めの値でReactive領域に報告します。
同時に動ける事象を先入れ先出しと後入れ先出しで処理し、両方が同じ出力になることを求めます。全1,984プログラムが期待値と一致しました。
[補助証跡](../coverage/interaction-qualification/assertctl.json)には、kirimasim `c738e43d910d`での正常対照8件と実行可能な誤り8件を保存しました。誤りは、OffとKillの取り違え、`final`を即時にしたもの、評価の前に制御を掛けたもの、FailOffとPassOffの取り違え、levelsを2にしたもの、Lockの代わりにUnlockを掛けたもの、別の種類のビットを自身の種類にしたものです。すべて正常終了後の出力差で検出しました。

kirimasim `c738e43d910d`の[単一の全4,552件](../coverage/interaction-results/full-20261205-kirimasim-c738e43d.json)で、追加31件は全PASSです。
[全1,984行の1回実行](../coverage/interaction-qualification/assertctl-all-rows-20261205.json)でも、kirimasimは全行が一致しました。

### 固定版の差異

[固定Icarus 13.0](../coverage/interaction-results/assertion-models-20261205-icarus13.json)は31件とも一致しません。アサーション制御のシステムタスクを定義せず、並行アサーションも受け付けません。
Verilator 5.054（[seed 1](../coverage/interaction-results/assertion-models-20261205-verilator5054-seed1.json)、[seed 73](../coverage/interaction-results/assertion-models-20261205-verilator5054-seed73.json)）は28件がPASSです。Killが待ち行列にある遅延アサーションの報告を消さない2件と、levels=1のPassOffが子インスタンスのアサーションにも効く1件が異なります。
全1,984行では、Icarusはどの行も一致せず、Verilator 5.054（seed 1）は1,786行が一致します。異なる198行は、因子ごとの行数が、levels=1の制御を子インスタンスにも掛けること（114行）と、Killが待ち行列の報告を消さないこと（84行）から求めた数と一致します。[固定版の差異一覧](simulator-differences.ja.md#assertion-control-differences)も参照してください。

<a id="cycle-delay-drive"></a>

## 手続き文の中のサイクル遅延と同期ドライブ（2026-12-06）

[`interaction_cycledrive.py`](../generators/interaction_cycledrive.py)が`cycle_delay_drive@1`を定義します。
4章×14章は31件すべてに、12章×14章は`for`と`repeat`の中の行に、9章×14章はbegin-endとfork-joinの中の行に、13章×14章はautomaticなtaskの中の行に対応します。
[kirimasimを待つ候補](cross-verification-followup.md#models-waiting-for-kirimasim)のうちサイクル遅延と同期ドライブがkirimasim `683c3126d60d`で動いたので加えました（[追跡記録](cross-verification-followup.md#cycle-delay-drive-20261206)）。

### 因子と範囲

手続きのサイクル遅延（`##0`、`##1`、段の番号kを使う`##(k)`）、置き場所（begin-end、ループ変数を使う`for`、カウンタを使う`repeat`、fork-joinの1つの枝、引数を持つautomaticなtaskの呼出し）、開始（`@(cb)`でクロッキングブロックのイベントの後、または時刻3でエッジの間）、同期ドライブ（遅延なし、右辺に`##0`・`##1`・`##(k)`）、出力スキュー（0か2）を掛け合わせます。
240行すべてが合法です。31件で、3因子の組3つを含む169個の目標を覆い、必須の6行を残します。

### 区別すること

クロックは5から10ごとに立ち上がります。2つの段で、段の番号を`cb.o`へドライブし、サイクル遅延で待ち、時刻を表示します。oの変化もすべて表示します。oは0から始まるので、2値のシミュレータでも最初のドライブで値が変わります。
`##0`は、エッジの間では次のイベントまで待ち、イベントの後では待ちません。エッジの間からの`##1`は次のイベントで終わります（14.11）。イベントの間で実行したドライブは次のイベントで実行したものとして扱い、右辺の`##0`は効果を持たず、信号は成熟するイベントから出力スキューだけ後に変わります（14.16）。
同じRe-NBA領域で成熟する2つのドライブは最後の値だけを駆動するので（14.16.2）、`##0`で2つの段が最初のイベントに留まると、[最初の値は現れません](../tests/gen/ch14/test_gen_cross_cycledrive_zero_block_between_now_noskew.sv)。
最初のドライブがイベントの間で右辺に`##1`か`##(k)`を持つとき、14.16では次のイベントで実行したものとして扱うので、数え始めもそこからです。kirimasim、Verilator 5.054、Ghostは、実行時刻の後のイベントから数え、1サイクル早く更新します。この60行はどちらの読みも受け入れます。両方の読みが成熟した後の時刻に`$strobe`でoを一度表示し、その後の変化だけを表示します（[例](../tests/gen/ch14/test_gen_cross_cycledrive_expr_for_between_rhsk_skew2.sv)）。31件のうち6件がこの行です。

### 独立した確認と実行

[`qualify_cycledrive.py`](../tools/qualify_cycledrive.py)は実際のSVを構文として読み、ループ、forkの枝、taskの呼出しを展開し、`clk`の初期値と反転から求めたクロックに対して各段を進めます。同じ時刻の更新は実行順にRe-NBA領域で適用し、その後に`always @(o)`を、Postponed領域で`$strobe`を実行します。
イベントの間で実行した`##`付きのドライブの2つの読みでそれぞれ実行し、同じ出力になることを求めます。`$strobe`の形でない読み分かれる行は、この確認で失敗します。240のプログラムすべてが期待値と一致します。
[補助証跡](../coverage/interaction-qualification/cycledrive.json)には、kirimasim `683c3126d60d`での通常の対照6件と、実行できる故障6件を残しています。故障は、`##0`を`##1`に、`##1`を`##0`に変え、最初のドライブを右辺の`##1`で遅らせ、出力スキューを外し、`##(i)`を`##1`に、右辺の`##1`を`##2`に替えます。すべて正常終了の後の出力の差で検出しました。

kirimasim `683c3126d60d`による[全4,583件の単一実行](../coverage/interaction-results/full-20261206-kirimasim-683c3126.json)では、追加した31件すべてがPASSです。
[全240行を一度ずつ実行](../coverage/interaction-qualification/cycledrive-all-rows-20261206.json)すると、kirimasimとVerilator 5.054はすべての行で一致します。Verilatorはseed 73でもすべての行で一致します。

### 固定版の差異

[固定Icarus 13.0](../coverage/interaction-results/cycledrive-20261206-icarus13.json)は31件とも一致しません。クロッキングブロックを受け付けないためです。
Verilator 5.054（[seed 1](../coverage/interaction-results/cycledrive-20261206-verilator5054-seed1.json)、[seed 73](../coverage/interaction-results/cycledrive-20261206-verilator5054-seed73.json)）は31件すべてPASSです。
