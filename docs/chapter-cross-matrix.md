<a id="chapter-interaction-matrix"></a>

# 章間クロス検証マトリクス

[English](chapter-cross-matrix.en.md)

IEEE 1800-2023のどの章とどの章を組み合わせて検証しているかを、
縦横とも第1〜41章のCSVで確認できます。Excelなどで開けるUTF-8 BOM付きです。
左の2列は章番号と章名、上の見出しは列側の章番号です。

- [登録モデル数のマトリクス](../coverage/chapter-cross-models.csv)：各マスは、その章対に対応付けた異なるモデルの数です。
- [全選択ケースPASSのモデル数のマトリクス](../coverage/chapter-cross-passed-models.csv)：同じ配置で、後述の保存実行においてモデルの選択ケースがすべてPASSしたものだけを数えます。
- [対応と実行結果の明細](../coverage/chapter-cross-details.csv)：章対・モデルID・対応根拠・該当条件・ケース数・pass/fail/known/unsupported・代表テスト・期待値・実行結果JSONを辿れます。

0の理由と次に取り組む候補は、[0セルの仕分け](chapter-cross-triage.md)を参照してください。
分類コードを表示する別の41章×41章のCSVと、根拠・優先度・因子案・観測目標の一覧があります。
未精査のセルは対象外や低リスクと断定せず、要精査として残しています。

たとえば第7章「集合データ型」×第13章「タスクと関数」は4モデルで、
配列要素の引数渡し、添字変更後の引数の結合先、キュー要素の参照、生成スコープ内の配列を読む既定引数を確認しています。
第9章「プロセス」×第14章「クロッキングブロック」は2モデルで、
`iff`で限定したクロッキングイベントと、手続き文の中のサイクル遅延と同期ドライブを確認しています。
この章対は登録2モデルのうち、全選択ケースPASSは1モデル（`iff`のモデルの選択12件はkirimasimで未対応）なので、全選択ケースPASSのマトリクスでは2ではなく1になります。

<a id="reading-the-counts"></a>

## 数字の読み方

セルはテスト数ではなくモデル数です。[合計してはいけない理由](faq.md#q32-can-i-sum-matrix-cells-to-get-the-cross-test-total)、[0やM/E/C/N/Rの意味](faq.md#q33-do-zero-cells-and-mecnr-indicate-missing-tests-or-passes)、[completeと全選択ケースPASSの違い](faq.md#q34-are-complete-and-all-selected-tests-pass-the-same-judgment)を参照してください。

対角線以外は**章間クロスに対応付けたモデル数**です。同じモデルが複数の章対に
対応する場合があります。対角線は**その章を主題とするモデル数**で、テストの先頭の
`:lrm:`参照に合わせています。対角線だけを合計すると全モデル数になります。
対角線は同じ章の機能を網羅的にクロスしたことを意味しません。

表は対称です。上下の三角部分や複数マスの数字を足して、テスト数やモデル総数にはしません。
`0`は「この表の集計対象に、対応付けたモデルがない」という意味です。
その章にテストが存在しない、シミュレータが未実装、要求カバレッジが0という意味ではありません。
附属書はこの表の軸に含めていません。

対象は、[有限の因子モデルとして登録したクロス検証](interaction-verification.md)だけです。
全テストの集計ではありません。
[Issue #21の境界条件の回帰](p1-combination-regressions-20261030.md)のうち、
有限モデルに登録していない56件や、それ以外の通常テストは加算していません。
章全体の要求網羅率や、章どうしの全機能の直積の達成率は表していません。

<a id="mapping-rationale"></a>

## 対応付けの根拠

[対応付け台帳](../coverage/chapter-interactions.json)は、各モデルの因子・刺激・観測目的を
確認して作成したAIレビューの記録です。テストに引用されたすべての章から機械的に
章対を作る方法は採っていません。表示用の`$display`や、実行のためだけのプロセスなどを
章間クロスとして水増ししないためです。ここで挙げた章対は、確認した相互作用の整理であり、
可能な対応をすべて列挙したものではありません。

一部の条件だけがその章対を検証する場合は、台帳の`when`で因子の水準を限定します。
たとえばタスク引数モデルの第7章×第13章は、配列要素を渡すケースだけを対応付けます。
明細の「該当選択ケース数」と状態別件数はこの条件で絞った数です。
「モデル選択ケース数」はモデル全体の数なので、両者は一致しない場合があります。
代表テストは該当ケースの一例です。全選択ケースは
[クロス計画のJSON](../coverage/interaction-summary/plan.json)の各モデルの`selection`から確認できます。

<a id="execution-policy"></a>

## 実行結果の扱い

2026-11-08の更新では110モデル・4,416選択ケースを、対角線以外の189組の章対に対応付けています。
CSVに使用した結果は[kirimasim f029ddd0eee1の全110モデルのローカル保存実行](../coverage/interaction-results/cross110-kirimasim-f029ddd0-scopecaselit.json)で、
3,915 pass・487 unsupported・14 fail、全選択ケースPASSは83モデルです。
2026-11-12に、同じ内容のケースを選ばないように二つのモデルを改訂しました。対応付けは110モデル・4,413選択ケースになり、章対は同じ189組です。同じ日にモデル`dpi_openarray_shape`の期待値を1か所直した後に保存し直した[kirimasim 7de185f776a1の全モデルのローカル保存実行](../coverage/interaction-results/full-20261112-kirimasim-7de185f7-dpi-array.json)は3,915 pass・484 unsupported・14 failで、全選択ケースPASSは83モデルです。
2026-11-14に、終了を呼ぶ場所とシミュレーションの終わり方のモデルを加えました。対応付けは111モデル・4,455選択ケース・191組の章対です。[kirimasim afc7733c8167の全モデルのローカル保存実行](../coverage/interaction-results/full-20261114-kirimasim-afc7733c.json)は3,967 pass・484 unsupported・4 failで、全選択ケースPASSは86モデルです。
同じ日に、programとinterfaceの間の書込みと反応の領域のモデルを加えました。対応付けは112モデル・4,485選択ケース・192組の章対です。[kirimasim 77c27531437cの全モデルのローカル保存実行](../coverage/interaction-results/full-20261114-kirimasim-77c27531.json)は3,997 pass・484 unsupported・4 failで、全選択ケースPASSは87モデルです。
同じ日に、programのインスタンスを階層に置く方法のモデルを加えました。対応付けは113モデル・4,509選択ケース・193組の章対です。[kirimasim 77c27531437cの全モデルのローカル保存実行](../coverage/interaction-results/full-20261114-kirimasim-77c27531-progmod.json)は4,017 pass・484 unsupported・8 failで、全選択ケースPASSは87モデルです。
2026-12-02に、programとinterfaceの間の領域のモデルへvirtual interfaceの経路を加えました。対応付けは113モデル・4,519選択ケースで、章対は同じ193組です。[kirimasim 7881392117faの全モデルのローカル保存実行](../coverage/interaction-results/full-20261202-kirimasim-78813921.json)は4,019 pass・484 unsupported・16 failで、全選択ケースPASSは86モデルです。新しい8件のfailは、virtual interfaceを通してinterfaceのtaskやfunctionを呼ぶものです（[kirimasim#149](https://github.com/kurochan001/kirimasim/issues/149)）。
2026-12-05に、アサーションの中のビットベクタ関数のモデルへ並行アサーションを加え、アサーション制御のモデルを加えました。対応付けは114モデル・4,552選択ケース・195組の章対です。[kirimasim c738e43d910dの全モデルのローカル保存実行](../coverage/interaction-results/full-20261205-kirimasim-c738e43d.json)は4,306 pass・238 unsupported・8 failで、全選択ケースPASSは95モデルです。
2026-12-06に、サイクル遅延と同期ドライブのモデルを加えました。対応付けは115モデル・4,583選択ケース・197組の章対です。[kirimasim 683c3126d60dの全モデルのローカル保存実行](../coverage/interaction-results/full-20261206-kirimasim-683c3126.json)は4,343 pass・232 unsupported・8 failで、全選択ケースPASSは97モデルです。

[基点67321079のCheck](https://github.com/kurochan001/kirimasim-tests/actions/runs/42120289584)は成功し、追加前の88モデルを含む固定版比較・静的検査を確認しました。
[同じ基点のNightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/42136599265)もworkflowと全ジョブが成功しましたが、個別artifactは未照合です。その後の追加は両実行の対象外です。
現在のCSVの出典は[2026-12-19（日本時間）のローカル保存実行](../coverage/interaction-results/full-20261218-kirimasim-9559fb63.json)です。kirimasim `9559fb63b20e` で選択4,583件のうち4,415件が一致、168件が未対応で、不一致はありませんでした。115モデル中101モデルで全選択ケースが一致しました。[Nightlyとの比較](../README.ja.md#interaction-comparison)は別集計で、複数の実行の部分的な成功をCSVに合成しません。
13プロファイルのランダム比較や、Nightlyの96 PASSも章間表へ加算しません。

第12章×第15章にskip/stopの24件を対応付け、登録1モデル・全選択ケースPASS 1モデルを追加します。モデルの成功にはallの対照12件も含め、同じ保存実行で全36件の成功が必要です。[設計と独立証跡](interaction-verification.md#named-event-loop-transfer)を参照してください。

第20章×第26章にpackage問い合わせの全36件を対応付け、登録1モデル・全選択ケースPASS 1モデルを追加します。モデル全体の合格には、同じ保存実行で全36件の成功が必要です。[設計と独立証跡](interaction-verification.md#package-array-query-scope)を参照してください。

第13章×第24章に全36件、第12章×第24章に早期returnの8件を対応付け、各1モデル・全選択ケースPASS 1モデルを追加します。モデル全体の合格には全36件の同時PASSが必要です。[設計と独立証跡](interaction-verification.md#program-task-frame-lifetime)を参照してください。

第11章×第21章は部分選択の24件、第20章×第21章は実行時書式の12件を対応付け、各1モデル・全選択ケースPASS 1モデルを追加します。第11章×第21章は書式表示のモデルと合わせて2モデルとも全件一致しています。モデル全体の合格には全36件の同時PASSが必要です。[設計と独立証跡](interaction-verification.md#formatted-scan-partial-write)を参照してください。

第11章×第27章・第20章×第27章は定数式とgenerateを各1モデル・全選択ケースPASS 1モデルとして追加し、全36件を対応付けます。[設計と独立証跡](interaction-verification.md#generated-constant-expression-shape)を参照してください。

第7章×第25章・第20章×第25章・第13章×第20章はinterface配列問い合わせを各1モデル・全選択ケースPASS 1モデルとして追加し、全36件を対応付けます。第13章×第20章ではシミュレーション終了のモデルも全件一致しています。[設計と独立証跡](interaction-verification.md#interface-array-query-walk)を参照してください。

第12章×第27章・第9章×第27章は生成プロセスのループ制御で各1モデル・全選択ケースPASS 1モデルを追加し、全36件を対応付けます。第7章×第27章も補強します。[設計と独立証跡](interaction-verification.md#generated-process-loop-transfer)を参照してください。

第8章×第11章・第8章×第12章のクラスの条件選択と早期returnは、各モデル数1・全選択ケースPASSモデル数1です。前者は全36件、後者はif/caseの24件に対応し、モデル全体の合格には全36件の同時PASSが必要です。呼出し先、X/Zの選択、型付き結果、receiverの更新、別名とreturn後の副作用を観測します。[設計と独立証跡](interaction-verification.md#class-conditional-return)を参照してください。

第13章×第27章・第7章×第27章の生成サブルーチンと配列の結合は、生成サブルーチンの全36件を使います。第13章×第27章は1モデル、第7章×第27章は生成ループを含む2モデルが全選択ケースPASSです。既存の第7章×第13章には4番目のモデルとして追加します。局所幅・範囲、既定値の再評価、function/taskの結果、隣接保持と反復呼出しを観測します。[設計と独立証跡](interaction-verification.md#generated-subroutine-binding)を参照してください。

第8章×第26章のメソッド内package参照は、モデル数1・全選択ケースPASSモデル数1です。
全34件でimportの字句スコープ、型付きfunction/taskの結果、別名・再束縛を経たオブジェクトの同一性と状態保持を確認します。
[設計・独立検算・制限](interaction-verification.md#class-method-package-lookup)を参照してください。

第14章×第15章の採取値とイベント待機は1モデルです。12月19日の保存実行では、`#1step`と`#0`の各12件がすべてPASSです。
固定Verilatorの両seedは各12 pass・非ブロッキング通知の既知差12件、固定Icarusは24件ビルド拒否です。
[設計・対照・制限](interaction-verification.md#clocking-named-event)を参照してください。
第9章×第16章の2モデルのうち、遅延報告は全31件がPASSです。ビットベクタ関数のモデルは未対応のケースが残るため、全選択ケースPASSは1モデルです。
12月19日の保存実行では、選択した全件に不一致がありません。以前のビルドで不一致だった`inside`の2件とconfigのパラメータリセット4件も、PASSになりました。
[切り分けと当時の修正ビルドの版](cross-verification-followup.md)を参照してください。
配列リダクション制約の第7章×第18章は、モデル数1・全選択ケースPASSモデル数0です。
制約内の`sum`呼び出し7件と`product`呼び出し6件が未対応です。固定Verilatorでは両seedとも元の全13件が出力不一致です。
[設計と補助対照の確認範囲](interaction-verification.md#array-reduction-constraints-and-retention)を参照してください。
第7章×第20章は、連想配列の問い合わせ18件と配列問い合わせのループ40件がすべてPASSで、全選択ケースPASSは2モデルです。
連想配列の18件について、固定Verilatorでは両seedとも出力不一致、固定Icarusではビルド時の拒否です。
[設計と確認記録](interaction-verification.md#associative-array-domains-and-allocation)を参照してください。
第9章×第14章は2モデルのうち、サイクル遅延と同期ドライブの1モデルが全選択ケースPASSです。
`iff`付きクロッキングイベントの12件は未対応です。固定Verilatorでは両seedとも4件がPASS、8件が既知の内部ビルドエラーです。
[設計と確認記録](interaction-verification.md#clocking-event-guards-and-held-samples)を参照してください。
第8章×第25章のクラス内virtual interfaceは、1モデルの全13件がPASSです。
固定Verilatorでも両seedとも全13件が一致します。
[設計と確認記録](interaction-verification.md#class-virtual-interface-rebinding)を参照してください。
強度表示の第21章×第28章は、モデル数1・全選択ケースPASSモデル数1です。
今回のkirimasimと固定Icarus Verilog 13.0は、全31件が一致します。
[設計と確認記録](interaction-verification.md#resolved-strength-formatting)を参照してください。
第7章×第8章のクラス配列は、固定長配列6件と動的配列・キュー12件がすべてPASSで、全選択ケースPASSは1モデルです。
固定Verilatorでも両seedとも全18件が一致します。
[設計と確認記録](interaction-verification.md#class-array-storage-and-shared-elements)を参照してください。
DPI open arrayの第7章×第35章は、モデル数1・全選択ケースPASSモデル数0です。
固定配列の18件がPASSで、動的配列・キューの12件は未対応です。
固定Verilatorは両seedとも固定配列18件が一致し、動的配列・キュー12件は既知のビルド失敗です。
[設計と確認記録](interaction-verification.md#dpi-open-array-shape-and-copyback)を参照してください。
clocking/assertionの第14章×第16章は、モデル数1・全選択ケースPASSモデル数0です。
並行アサーションに使うこのクロック指定は全18件が未対応です。固定Verilatorでは両seedとも全18件が一致します。
[設計と確認記録](interaction-verification.md#clocking-inputs-and-assertion-clocks)を参照してください。
第8章×第18章の継承制約は、1モデルの全13件がPASSです。
固定Verilatorでも両seedとも全13件が一致します。
[設計と確認記録](interaction-verification.md#constraint-inheritance-and-failure-retention)を参照してください。
DPI/NBAの第10章×第35章は、モデル数1・全選択ケースPASSモデル数1です。
全18件がPASSです。固定Verilatorの14件の部分成功は加算しません。
[設計と確認記録](interaction-verification.md#dpi-copyback-and-nba-capture)を参照してください。
イベント変数の再結合の第6章×第15章は、モデル数1・全選択ケースPASSモデル数0です。
呼出し前・待機登録前・登録後の再結合を、input/ref/直接参照と組み合わせた27件を対応付けています。
全27件の構文・意味解析は通過しますが、イベント値の操作が未対応です。
[設計と確認記録](interaction-verification.md#イベント変数の再結合と登録済み待機の保持)を参照してください。
mailboxとclassハンドルの第8章×第15章は、モデル数1・全選択ケースPASSモデル数0です。
全36件を対応付け、FIFO・peek/get・容量・nullと、別名経由の双方向のメンバ更新を照合します。
この保存実行では27件がPASS、型を指定しないmailboxを使う9件が未対応です。固定Verilatorの部分成功を足して
kirimasimの合格にはしません。[設計と確認記録](interaction-verification.md#mailboxのclassハンドルと別名経由の更新)を参照してください。
interfaceヘッダのimportの第25章×第26章・第6章×第26章は、モデル数1・全選択ケースPASSモデル数1です。
第25章×第26章は全36件、第6章×第26章はX/Zを渡す24件を対応付けています。
ヘッダでの型・関数・既定値の結合と、仮引数への型変換を演算前に行う順序、targetだけのパラメータ変更を照合します。
[設計と確認記録](interaction-verification.md#interfaceヘッダのimportとpackage関数の型変換)を参照してください。
逐次UDPの第27章×第29章・第6章×第29章は、モデル数1・全選択ケースPASSモデル数1です。
第27章×第29章は全36件、第6章×第29章はX/Zを格納する24件を対応付けています。
生成時の初期値、共通/部分駆動のクロック、対照の保持と後の採取、入力変換の順序を照合します。
[設計と確認記録](interaction-verification.md#generateで生成した逐次udpの状態と入力変換)を参照してください。
UDPと強度の第28章×第29章は、モデル数1・全選択ケースPASSモデル数1です。
全25件でUDPの強度・別ドライバ・配列範囲・パック範囲・入力の共通接続とビット分配を照合します。
単独出力と競合後の論理値、全4状態の入力対を観測し、個別インスタンスの添字の階層参照は含めません。
[設計と確認記録](interaction-verification.md#udpの配列接続と駆動強度の解決)を参照してください。
configとgenerateの第23章×第33章・第27章×第33章は、モデル数1・全選択ケースPASSモデル数1です。
全41件を両方の章対へ対応付けています。以前のビルドで全体リセット後もdefparamの値が残っていた4件も、PASSになりました。
通常のmodule階層へ設定した結果として生成幅・個数・if/case分岐が変わる範囲です。
generate内部への直接config指定は含みません。[設計と差異](interaction-verification.md#configのパラメータ設定とgenerateの形状)を参照してください。
programのイベント領域を検証するモデルは、第4/6/10章×第24章の各章対で全選択ケースPASSです。第4章×第24章では、programとinterfaceのモデルも含めた2モデルが全件一致しています。
イベント領域のモデルでは、第4章×第24章に全36件、第6章×第24章にX/Zの24件、第10章×第24章にprogramのNBA出力の6件を対応付けています。
module側の先行観測とNBA連鎖完了後の値・予約回数・採取文脈、NBA予約直後の旧値を照合します。
generate interfaceの第25章×第27章・第6章×第25章は、モデル数1・全選択ケースPASSモデル数1です。
第25章×第27章は全36件、第6章×第25章はX/Zを格納する24件を対応付けています。
生成要素ごとの幅、if/caseとmodport接続、選択側・対照側のデータとタグ、格納時の型変換を確認します。
default_nettypeの第6章×第22章・第22章×第23章は、モデル数1・全選択ケースPASSモデル数1です。
全40件で既定net型・明示wire・ポート形式・幅・多重ドライバの解決と、設定を戻した後の別moduleを照合します。
program終了の第9章×第24章・第15章×第24章は、モデル数1・全選択ケースPASSモデル数1です。
第9章×第24章は全18件、第15章×第24章は名前付きイベント待機の6件を対応付けています。
自然終了と直接/タスク内の$exit、initial数、子/孫の取消し、別programの起床と暗黙の全体終了を確認します。
第6章×第21章は、列挙型の8件を対応付けたメモリファイルと書式表示の2モデルが全選択ケースPASSです。
第7章×第21章は、ファイル監視のモデルと合わせてモデル数2・全選択ケースPASSモデル数2です。
今回の全36件で型の変換・要素の数値・明示した範囲と読込み方向・範囲外の保持を確認しています。
package importの第23章×第26章は、モデル数1・全選択ケースPASSモデル数1で、全39件を対応付けています。
名前の可視性・局所宣言・既定値と、別の親スコープへのimportの混入を、入力ポートと出力・サンプルで確認します。
連続代入遅延の第10章×第28章・第6章×第28章は、モデル数1・全選択ケースPASSモデル数1です。
第10章×第28章は全63件、第6章×第28章はbit型へX/Zを格納する28件を対応付けています。
スカラ/ベクタの遅延選択、状態変換後の伝播と予約取消しを、値・遷移時刻・回数で確認します。
イベント引数の第4章×第15章・第13章×第15章・第15章×第25章・第15章×第26章は、
モデル数1・全選択ケースPASSモデル数1です。第4/13章×第15章は全13件、interfaceは5件、packageは4件を対応付け、
モデル全体の13件がPASSしたことを確認しています。第10章×第15章にも1モデルを追加しています。
起床する領域と値、引数を介した同期対象の共有、別インスタンス・別イベントの独立性を観測しています。
デフォルト引数のモデルは第13章×第23章・第23章×第25章の両方で全選択ケースPASSです。第13章×第23章には階層をまたぐプロセス制御も含まれ、2モデルとも全件一致しています。
該当条件はそれぞれ全36件、interfaceの15件で、宣言元の既定値の評価と呼出し先インスタンスを確認します。
第13章×第25章はデフォルト引数、暗黙プロセス、interfaceメンバ式、programとinterfaceの4モデルすべてが全選択ケースPASSです。
generateの第10章×第27章・第23章×第27章・第26章×第27章は、モデル数1・全選択ケースPASSモデル数1です。
いずれも型・定数の選択と階層パス、生成要素ごとの連続代入を全36件で観測しています。
暗黙プロセスは第9章×第25章・第13章×第25章にそれぞれ1モデルを対応付け、全選択ケースPASSを確認しています。
該当条件はそれぞれinterfaceの7件、interface内の関数の4件で、モデル全体の36件がPASSしたことを確認しています。
関数内部の感度を確認する第9章×第13章にも、関数を使う9件を対応付けています。
ループ代入の第10章×第12章・第10章×第25章はモデル数1・全選択ケースPASSモデル数1です。
第10章×第25章の明細はinterface内から代入する7件で、モデル全体の36件がPASSしたことを確認しています。
関数returnのモデルは第12章×第13章・第13章×第26章の両方で全選択ケースPASSです。第13章×第26章はpackageの名前解決を含む2モデルとも全件一致しています。
第13章×第26章の明細はpackage関数を呼ぶ12件で、モデル全体の36件がPASSしたことを確認しています。
クラスメソッドの第6章×第8章・第8章×第13章は各1モデルです。
36件中34件がPASSで、クラスのプロパティをタスクの`ref`引数に渡す2件が未対応のため、全選択ケースPASSモデル数は0です。
アサーションの追加で第4/6/10/11/25章と第16章の章対を登録しましたが、
未対応が残るため、この5章対の全選択ケースPASSモデル数は0です。
コンテナwaitの第7章×第9章はモデル数1・全選択ケースPASSモデル数1です。
クロッキング入力の採取は全36件がPASSです。第4/6/10/25章と第14章の4章対に対応付けています。
このうち第4章×第14章では、サイクル遅延と同期ドライブを含む2モデルが全選択ケースPASSです。

遅延報告の引数の第13章×第16章は、モデル数1・全選択ケースPASSモデル数1です。
全29件で入力値の登録時の取得と静的な参照の報告時の読出し、仮引数の幅・符号変換、入力評価の副作用を照合します。
[設計と証拠](interaction-verification.md#deferred-argument-capture)に選択目標と除外範囲を記載しています。

列挙型とgenerateの第6章×第27章は、モデル数1・全選択ケースPASSモデル数1です。
全36件で生成要素ごとの型幅・値表・符号と、列挙メソッドの宣言順・巡回・保持値を照合します。
[設計と証拠](interaction-verification.md#generated-enum-navigation)に選択目標と対象外の範囲を記載しています。

packageのNBAモデル自体は、第10章×第26章・第4章×第26章・第7章×第26章にそれぞれ対応付けます。モデルの全選択ケースはPASSです。
前二者は全36件、配列の第7章×第26章は24件を対応付けます。共有変数の参照、Active／NBAの領域順序、
予約時の添字と隣接要素・別packageの保持を観測します。[設計・証拠・制限](interaction-verification.md#package-nba-capture)を参照してください。

package変更の観測は**9×26と11×26**を追加し、それぞれモデル数1・全選択ケースPASSモデル数1です。前者は全36件、後者はlogicのX/Zを扱う12件を対応付けます。既存の4×26・7×26はpackageのNBAモデルと合わせて各モデル数2・全選択ケースPASSモデル数2となり、新しい配列の対応は24件です。感度・通知回数・起床履歴・現在値と保持値の違いを観測します。[設計・証拠・制限](interaction-verification.md#package-change-observers)を参照してください。

ツールは登録済みの実行から、現在の全選択ケースを含む最新の適格なkirimasim実行を一つ選びます。
入力・期待値とランナーのハッシュ、実行中のランナー不変性を検査します。
未対応や不一致はそのまま残し、複数回の部分的な成功を合成しません。
新しい実行が一部モデルしか含まない場合は、それより前の全件を含む適格な実行を使います。
使用したJSONのパス・版・実行日時は明細の各行にも記録しています。

PASS表の判定は、章対の該当ケースだけでなく**モデルの全選択ケースが同じ実行ですべてPASS**することです。
明細の「モデル全選択ケースpass」は成立時に`1`、それ以外は`0`になります。
[クロス検証レポート](interaction-coverage.md)の因子組合せの充足判定とは異なる集計です。
Checkの成功、Nightlyの結果、規格要求のカバレッジとは分けて扱います。

<a id="updating-and-checking"></a>

## 更新と検査

モデルや選択ケースを変更した場合は、通常の生成・実行・証跡更新を先に行います。
新モデルには対応付け台帳のエントリを追加し、主題章と章対の根拠、必要な因子条件をレビューしてください。
台帳のモデル集合が計画と一致しない場合、CSVの更新は失敗します。
現在の入力に対応する全選択ケースの保存実行がない場合も失敗します。

```sh
python3 tools/interaction_coverage.py --update
python3 tools/chapter_cross_matrix.py --update
python3 tools/chapter_cross_matrix.py --check
python3 -m unittest discover -s tools -p test_chapter_cross_matrix.py
```

`--check`は台帳、入力、保存実行と3つのCSVの整合性を確認し、Checkでも実行します。
ツールはシミュレータの起動やビルドを行いません。
新しい保存実行へ切り替わった場合は、この節の件数と版も更新してください。
クロス検証の追加判断や他プロジェクトでの実践方法は
[考え方と実践手順](interaction-verification-method.md)を参照してください。
