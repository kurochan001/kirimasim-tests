# program のインターフェースポートと VPI

[English](vpi-program-interface-port-interpretation.en.md)

<a id="program-interface-port-ownership"></a>

## 関係図とポート接続

IEEE 1800-2023 の37.9の図には、program からインターフェースとインターフェース配列を列挙する関係があり、逆方向には `vpiInstance` が示されています。インターフェースのインスタンス化は、24.3と附属書 A.1.7が定める program 本体の項目に含まれません。program のポートには、外側で宣言したインターフェースを接続できます。37.10では、`vpiInstance` がオブジェクトをインスタンス化した直近のインスタンスを返します。

- 読み方aでは、37.9の図の列挙対象にポート接続が含まれます。列挙から得られる program 側のオブジェクトの `vpiInstance` は program を返し、外側の実体から取得したオブジェクトの `vpiInstance` は宣言元を返します。
- 読み方bでは、図は program に属するインスタンスを対象とします。外側からポートを介して接続したオブジェクトの所有関係は接続によって変わらず、この列挙で別の program 側オブジェクトを作ることは指定されていません。

二つの解釈用テストは読み方aに従い、スカラー接続と配列接続を個別に検査します。Ghost は HDL 側の値を正しく読み出し、実体の所有元にモジュールを返し、program からの両一覧を空で返しました。Ghost と Slang 12.0.0 は、program 本体に直接インターフェースをインスタンス化した対照を拒否しました。[観測値](../coverage/qualification/vpi-program-checkpoint-20261125-ghost-observations.json)

図がポート接続にどう適用されるか明確になるまで、`SV2023-37.9-EXTRACT-DIAGRAM-010` から `013` までを解釈保留とし、規格要件に対応するテストを割り当てません。既存の[所有関係の参照テスト](../tests/ch37/vpi_interface_ownership/)は、program にオブジェクトを追加したモデルで列挙と逆引きを確認する対照です。規格解釈の Issue は継続中です。[Issue #137](https://github.com/kurochan001/kirimasim-tests/issues/137)

## ポート接続の独立したテスト

スカラーと配列のテストは `program_vpi/probe.c` を共用し、program の最後の initial プロセスが終了する前に観測します。同じ実体への二つの接続と、別の実体への接続を比較します。表は各テストが観測する規格要件の範囲です。Nightly の規格に基づくテスト件数には補助テストとして集計します。

| 観測 | 要件 ID |
| --- | --- |
| インターフェースポートの種別とポートからの下位接続 | `SV2023-37.14-EXTRACT-PORT-FORMAL-TYPE`、`SV2023-37.14-EXTRACT-DIAGRAM-010`、`SV2023-37.15-EXTRACT-DIAGRAM-001` |
| IO 宣言の式と、二つの参照経路で得たインターフェースの実体 | `SV2023-37.13-EXTRACT-DIAGRAM-009`、`SV2023-37.15-EXTRACT-DIAGRAM-009` |
| 実体の同一性とインスタンス化したモジュール | `SV2023-38.3-EXTRACT-COMPARE-SIGNATURE`、`SV2023-38.3-EXTRACT-CURRENT-OBJECT-IDENTITY`、`SV2023-37.10-EXTRACT-MODULE-ENCLOSURE` |
| 添字で取得した配列要素と名前で取得した要素との照合 | `SV2023-37.11-EXTRACT-DIAGRAM-002`、`SV2023-38.19-EXTRACT-INDEX-SIGNATURE` |

12月16日の Ghost の再実行では、スカラーが合格し、配列で異なる実体を区別する検査が失敗しました。同じ定義の別々の配列を同一と判定する挙動は、最小構成の VPI テストでも再現しました。同じビルドで二つの解釈用テストは観測 O を返しました。[対象テストの結果](../coverage/qualification/vpi-program-20261216-ghost.json)

12月14日の Nightly では、Icarus はスカラーに必要な VPI ヘッダーの定義がなく、配列はコンパイルで失敗しました。Verilator はコンパイルに失敗し、Xezim は出力が一致しませんでした。Kirimasim と Lyra は VPI テストを未対応として扱いました。[Nightly の実行結果](https://github.com/kurochan001/kirimasim-tests/actions/runs/49246022098)
