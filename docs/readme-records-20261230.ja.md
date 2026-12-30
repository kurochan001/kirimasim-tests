# 旧READMEと章間表の検証記録（2026-12-30移管）

[English](readme-records-20261230.md) · [README](../README.ja.md) · [資料一覧](README.ja.md)

移管前の[README](https://github.com/kurochan001/kirimasim-tests/blob/0adf0549b9af596b8d394f77253c6059410346a5/README.ja.md)と章間表の解説に掲載していた記録です。対応状況と数値は各実行時点のものです。[現在の収録内容](../README.ja.md#contents)・[章間表](chapter-cross-matrix.md)・[変更履歴](history.ja.md)と併せて参照してください。

## 12月17日のNightlyを使った読み方

**進捗図の読み方**　上段には収録本数と要求カバレッジ、中央と下段にはテストの一致率を示します。[2026-12-17 の図](diagrams/suite-progress.ja.svg)で見ると、次のように分母が異なります。

- **要求カバレッジ**は、台帳の12,332件中、テストを対応付けた要求が12,327件（99.96%）、この回に少なくとも1つの環境で確認できた要求が10,004件（81.12%）です。複数の保存実行を使う[集計](behavior-coverage-summary.md)とは証拠の範囲が異なります。
- **シミュレーション結果**は、収録23,135本からformal専用272本を除いた22,863本が対象です。kirimasim `00e538d1` は19,174本が一致、10本が不一致、1本が既知の差異、3,678本が未対応でした。
- **規格適合テスト一致率**は、解釈保留の2本と他ツール専用の期待値しかないテストを除き、独立したVPIプローブ2本を加えます。kirimasimは19,174 / 22,862本です。[この回の結果と内訳](https://github.com/kurochan001/kirimasim-tests/blob/d70e16d4bd08727667e824d031750d21d0b2a387/README.ja.md)

<a id="interaction-comparison"></a>

## 12月17日と19日の同一選択での比較

**同じ4,583件を使ったkirimasimの比較**　[選択リスト](../coverage/interaction-summary/plan.json)のテストIDで各実行を集計しました。右端は選択した全件が一致したモデル数です。

| 実行（2026年、日本時間） | kirimasim | 一致 | 不一致 | 未対応 | 全件一致モデル |
| --- | --- | ---: | ---: | ---: | ---: |
| [12月19日の保存実行](../coverage/interaction-results/full-20261218-kirimasim-9559fb63.json)（当時の章間CSVの出典） | `9559fb63b20e` | 4,415 | 0 | 168 | 101 / 115 |
| [12月17日のNightly](https://github.com/kurochan001/kirimasim-tests/blob/d70e16d4bd08727667e824d031750d21d0b2a387/latest/kirimasim.json)（スイート `08796c26`） | `00e538d1f030` | 4,369 | 0 | 214 | 100 / 115 |

12月17日のNightlyは、DPI-Cのコードを伴う選択64件をすべて未対応に数えています。当時のランナーが実行していなかったためです。保存実行では、このうち46件が一致し、18件が未対応です。Nightly全体の不一致10件はいずれもこの選択範囲外です。[Nightlyのクロス検証レポート](https://github.com/kurochan001/kirimasim-tests/blob/results/interaction-coverage.md)は、各モデルで利用できる全ケースを集計するため、短時間実行の選択に含まれないケースも扱います。

12月17日のNightlyでは、[サイクル遅延と同期ドライブ](interaction-verification.md#cycle-delay-drive)の選択31件もすべて一致しました。モデル追加時の経緯は[12月6日の検討記録](cross-verification-followup.md#cycle-delay-drive-20261206)にあります。

## 各モデルの導入時点の記録

名前付きイベントとループ制御（第12章×第15章）は、代表化後の合法2,016通りから36件を選びます。
同じタイムスロットでの待機開始、blocking/NBA発火、break/continueによる受信・保持・終了を照合します。
kirimasimは全36件PASSです。[設計・具体例・固定版の差異](interaction-verification.md#named-event-loop-transfer)を参照してください。

packageの配列問い合わせと名前解決（第20章×第26章）は、合法3,456通りから36件を選びます。
関数内のimportと修飾参照で問い合わせ先を決め、幅・境界・向きが実際の走査と全幅集計に反映されるかを確認します。
kirimasimは全36件PASSです。[設計・独立検算・固定版比較](interaction-verification.md#package-array-query-scope)から同名ローカル配列を含む具体例を辿れます。

programの終了とautomatic task（第13章×第24章・第12章×第24章）は、合法3,456通りから36件を選びます。
重なる呼出しの局所値、正常復帰時の出力コピー、途中終了時のコピー抑止と別programの生存を確認します。
kirimasimは全36件PASS、固定Icarusは6 pass・30 known、固定Verilatorは36 knownです。[設計・独立検算・確認範囲](interaction-verification.md#program-task-frame-lifetime)を参照してください。

書式付き読取りと部分書込み（第11章×第21章・第20章×第21章）は、代表化後の合法5,760通りから36件を選びます。
途中で止まった変換の書込み範囲・後続出力の保持・全成功の再呼出しを、全格納語で確認します。
kirimasimは全36件PASS、固定Icarusは17 pass・19 knownです。[設計・独立検算・固定版の差異](interaction-verification.md#formatted-scan-partial-write)を参照してください。

定数式とgenerate（第11章×第27章・第20章×第27章）は、合法6,912通りから36件を選びます。
オペランドの符号・文脈幅・結果の宣言符号を分離し、実際の分岐・生成個数・要素幅・全幅データを観測します。
kirimasimと固定Icarusは全36件PASSです。[設計・独立検算・固定版比較](interaction-verification.md#generated-constant-expression-shape)を参照してください。

interface内の配列問い合わせ（第7章×第25章・第20章×第25章・第13章×第20章）は、合法4,608通りから36件を選びます。
問い合わせの値で走査の開始位置・回数・方向を決め、順序依存の全幅チェックサムと、呼出し後の別実体の保持を観測します。
kirimasimと固定Icarusは全36件PASSです。[設計・独立検算・固定版比較](interaction-verification.md#interface-array-query-walk)を参照してください。

生成プロセスとループ制御（第12章×第27章・第9章×第27章、および第7章×第27章）は、合法6,912通りから36件を選びます。
各スコープのbreak/continue、全配列要素と結果、入力変更後の再起動、立下り・待機中の保持を確認します。
kirimasimは全36件PASS、固定Icarusは31 pass・5 known、固定Verilatorの両seedは各12 pass・24 knownです。
[設計・独立検算・repeat回数1の差異](interaction-verification.md#generated-process-loop-transfer)を参照してください。

クラスの条件選択と早期return（第8章×第11章・第8章×第12章）は、合法1,296通りから36件を選びます。
直呼び・virtual/非virtual、if/caseと条件演算子のX/Z、receiverだけの更新、型付き結果の拡張、再束縛後の別名を区別します。
kirimasimは全36件がPASS、固定Verilatorのseed 1/73は各12 pass・24 knownです。
[設計・独立検算・制限](interaction-verification.md#class-conditional-return)を参照してください。

生成スコープのサブルーチンと配列状態（第13章×第27章・第7章×第27章、および第7章×第13章）は、合法2,304通りから36件を選びます。
既定引数の再評価、局所型と定数、functionの戻り値とtaskのcopy-out、配列境界、各呼出し後の別スコープの独立性を照合します。
kirimasimと固定Icarus 13.0は36件すべてPASS、固定Verilatorの両seedは各11 pass・25 knownです。
[設計・独立検算・保存した差異](interaction-verification.md#generated-subroutine-binding)を参照してください。

クラスメソッドとpackage import（第8章×第26章）は、合法3,264通りから34件を選びます。
メソッド内と外側の名前解決、型付きのfunction/taskの結果、共有package状態、オブジェクトの別名とハンドル再束縛を照合します。
34件はkirimasimで全PASSです。固定Verilatorの両seedは各18 pass・16 known、固定Icarusは全34件のビルドを拒否します。
[設計・独立検算・制限](interaction-verification.md#class-method-package-lookup)を参照してください。

disableと遅延報告（第9章×第16章）は、720通りから31件を選びます。取消し対象、引数取得と副作用、報告時の生値、通常の制御移動を照合します。kirimasimは31件すべてPASSで、兄弟報告・入力取得の副作用・成熟済み履歴を保持します。固定Verilatorは両seedで13 pass・18 knownです。[範囲と再現出力](interaction-verification.md#deferred-disable-reports)を参照してください。

遅延報告の引数（第13章×第16章）は合法368通りから29件を選び、値渡しでの取得・静的な参照・幅と符号の変換・引数評価の副作用を照合します。29件はkirimasimで全PASSです。固定Verilatorは両seedで各29 known、固定Icarusは29件コンパイル拒否で、共通期待値を保持しています。[設計・独立検算・制限](interaction-verification.md#deferred-argument-capture)を参照してください。

package変数の変更通知（第9章×第26章、第11章×第26章）は合法2,592通りから36件を選び、複数モジュールのイベント待機・wait・関数経由のalways_comb感度を照合します。全体と最下位ビットの変化、条件のX、起床履歴、再書込みと隣接要素・別packageの独立性を確認し、kirimasimで全36件PASSです。[設計・独立検算・制限](interaction-verification.md#package-change-observers)を参照してください。

package変数とNBA（第10章×第26章）は合法1,296通りを36件に絞り、モジュールをまたぐ共有状態、予約時の値と添字、同じinitial内での予約順序、遅延と状態型変換を照合します。36件はkirimasimで全PASSです。固定Verilatorは既知値12件が両seedでPASS、X/Z観測の24件は2値実行の既知差です。[設計・独立検算・制限](interaction-verification.md#package-nba-capture)を参照してください。

列挙型とgenerate（第6章×第27章）は合法1,056通りを36件に絞り、生成要素ごとの幅・符号・値表、next/prevの巡回と保持コピーを照合します。36件はkirimasimで全PASSです。固定Verilatorは両seedとも18 pass・18 known、固定Icarusは36 knownです。[設計・独立検算・制限](interaction-verification.md#generated-enum-navigation)を参照してください。

clocking入力と名前付きイベントの待機（第14×15章）は192通りから24件を選択し、採取値の保持、生値、通知回数、複数待機者への通知、再待機を確認します。kirimasimでは`#1step`と`#0`の各12件がすべて一致しました。固定Verilatorの両seedは各12 pass・非ブロッキング通知の既知差12件です。[設計・対照・制限](interaction-verification.md#clocking-named-event)を参照してください。

<a id="previous-matrix-notes"></a>

## 以前の章間表の測定と内訳

以下は選択内容の変化を記録したものです。最後の比較には kirimasim `9559fb63b20e` を使いました。[現行のCSV](chapter-cross-matrix.md#execution-policy)はその後のビルドを使っています。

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
当時のCSVの出典は[2026-12-19（日本時間）のローカル保存実行](../coverage/interaction-results/full-20261218-kirimasim-9559fb63.json)です。kirimasim `9559fb63b20e` で選択4,583件のうち4,415件が一致、168件が未対応で、不一致はありませんでした。115モデル中101モデルで全選択ケースが一致しました。[Nightlyとの比較](#interaction-comparison)は別集計で、複数の実行の部分的な成功をCSVに合成しません。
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

## 過去のSVA検証

[SVA参照評価器](../tools/sva_reference/README.ja.md)は、サンプル済みの入力トレースから、
選択した45本のテスト出力を独立に再現します。任意で実行するYosys/SymbiYosysの検査は、
入力を固定せず、別に書いたRTLモデルと計算規則を比較します。
2026-10-29のカタログの再実行は267件のBMCと、入力長の上限を置かない44件のPDR証明に成功し、2026-11-24にはその267ケースがSymbiYosys 0.68で再び成功しました。カタログは当時272ケースで、その後に加えた5ケースは追加時に成功しています。
後続の[境界値の拡張](sva-formal-expansion-20261026.md)は全111ケースでBMC・PDRに成功し、
28本のテストの127個のシーケンス部分式と対応付けています。セット同士には重複があります。
対応付けが対象とするのは0／1のシーケンス計算で、アサーション全体やシミュレータの動作ではありません。
両セットは到達例と、意図的な誤りに対する反例も含みます。
oracleメタデータやシミュレータ実行確認率は変更しません。
[日本語ガイド](sva-reference-formal-verification.md)に範囲・結果・再実行方法、
[技術報告](../tools/sva_reference/FORMAL_REVIEW.ja.md)に保存済み証跡へのリンクがあります。

## kirimasimランナーのCコード対応

**Cコードを伴うテスト**　[このスイートのランナー](../tools/run_kirimasim.py)は、`:dpi_c:`と`:vpi_c:`のCコードを共有ライブラリにビルドし、`-sv_lib`または`--vpi=`で読み込みます。ヘッダにはkirimasim自身の`svdpi.h`、`vpi_user.h`、`sv_vpi_user.h`を使います。場所は、インストール先でもソースからのビルドでも実行ファイルの位置から探し、`--include DIR`で別のディレクトリを指定できます。Cコードをビルドできないテストは、ほかのランナーと同じく不一致とします。テストが使う名前をこれらのヘッダが宣言していない場合が、これに当たります。足りない名前は、kirimasimのIssue [#265](https://github.com/kurochan001/kirimasim/issues/265)〜[#272](https://github.com/kurochan001/kirimasim/issues/272)と[#283](https://github.com/kurochan001/kirimasim/issues/283)で扱っています。2026年12月18日までのNightlyでは、ランナーがCコードを伴う1,306本を実行していなかったため、すべて未対応に数えています。

## 以前の速度比較

過去の測定は[Macでの0.1.1の速度改善（2026年11月17日）](simulation-speed-20261117.ja.md)、[旧READMEの速度比較](readme-records-20261101.ja.md#simulation-speed)、[履歴](history.ja.md)を参照してください。

## 旧基準構成の関連リポジトリ

[kirimasim の構成図](https://github.com/kurochan001/kirimasim/blob/main/README.ja.md#関連リポジトリ)で各ツールの関係を、[互換表](https://github.com/kurochan001/kirimasim/blob/main/docs/COMPATIBILITY.ja.md)で一緒に動かした版を確認できます。[kirima-meta](https://github.com/kurochan001/kirima-meta) は当スイートを含む[11リポジトリ](https://github.com/kurochan001/kirima-meta/blob/main/manifest.toml)の版を管理します。[基準構成 `2026.12.1`](https://github.com/kurochan001/kirima-meta/blob/b0da79695d9199122cf5a9d8840fe8ccd28cb1c6/manifest.lock.json)は結合検証前です。

| リポジトリ | 内容 |
| --- | --- |
| [kirimasim](https://github.com/kurochan001/kirimasim) | SystemVerilog シミュレータ本体 |
| [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) | シミュレータ向けの IEEE 1800-2023 の適合テスト（このリポジトリ） |
| [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) | シミュレータ向けの IEEE 1800.2-2020（UVM）の適合テスト |
| [kirimasim-unr](https://github.com/kurochan001/kirimasim-unr) | 未達のカバレッジ点の到達例を探索・再生し、到達不能の証明を検査 |
| [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress) | 検証計画からの回帰テストと Excel の報告書 |
| [kirimasim-bench](https://github.com/kurochan001/kirimasim-bench) | 文書にした方法での SystemVerilog シミュレータの速度比較 |
| [kirimaspice](https://github.com/kurochan001/kirimaspice) | 姉妹プロジェクトの SPICE 回路シミュレータ |
| [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams) | kirimaspice とのミックスドシグナル・シミュレーションの VPI ブリッジ |
| [kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi) | FMI 3 の連成シミュレーションのマスター |
| [kirima-meta](https://github.com/kurochan001/kirima-meta) | シリーズの横断管理：このリポジトリを含む各リポジトリの版を記録し、依存の順にビルドし、読み取り専用のレビューを行う |
| [lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook) | 実行できる例で kirimasim も確かめる LSI 検証のハンドブック |
| [kurochan001/slang](https://github.com/kurochan001/slang) | kirimasim がフロントエンドに使う slang のフォーク |

管理対象外の関連プロジェクトには、[kirimasim-formal](https://github.com/kurochan001/kirimasim-formal) と [kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native) の2つの検査器、両者を照合して反例を再生する [kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests)、保存済みの結果を閲覧する [kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode) があります。
