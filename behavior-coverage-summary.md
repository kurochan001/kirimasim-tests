<a id="ieee-1800-2023-requirement-coverage-aggregation"></a>

# IEEE 1800-2023 要求カバレッジ集計

[English](behavior-coverage-summary.en.md) / [日本語](behavior-coverage-summary.md)

[全項目の詳細](behavior-coverage.md) / [管理手順](https://github.com/kurochan001/kirimasim-tests/blob/7330ad3f353d5c266af02c16185d0e93f4a05fbe/coverage/README.md) / [解釈・再検討記録](https://github.com/kurochan001/kirimasim-tests/blob/7330ad3f353d5c266af02c16185d0e93f4a05fbe/docs/requirement-extraction-notes.md)

割合の分母は要求台帳の行で、テスト本数ではありません。[設計・実行・PASSの違い](https://github.com/kurochan001/kirimasim-tests/blob/7330ad3f353d5c266af02c16185d0e93f4a05fbe/docs/faq.md#q16-how-do-design-and-execution-coverage-differ)を具体例で確認できます。

<a id="provisional-values-for-the-full-standard-requirement-registry"></a>

## 全規格の要求台帳に対する暫定値

- 要求カバレッジ（テスト設計）: **99.96%** (12327/12332)。
- Icarus Verilog・Verilator・SymbiYosysによる実行確認率は **44.22%** (5453/12332)です。いずれかのツールで確認した要求を重複なく数えます。うちシミュレータで確認した要求は5453行、formalだけで確認した要求は0行です。
- 全環境での実行確認率は **81.12%** (10004/12332)です。うちシミュレータで確認した要求は10004行、formalだけで確認した要求は0行です。
- 分母には解釈保留と未対応も含みます。未実装・未対応を除外していません。
- 登録単位は要求の出現箇所・条件・初期の観測ケースであり、意味の重複整理前の暫定値です。 全プログラム・全入力の組み合わせを試した割合や、単一シミュレータの規格適合率ではありません。

<a id="aggregation-of-existing-tests"></a>

## 既存テストの集計状況

- 全 23135 本のうち、要求との対応を登録済みのテストは 7447 本。未登録は 15688 本です。
- 上記の網羅率は、刺激と期待結果を確認して要求との対応を登録した分だけを計上しています。 未登録の既存テストも検証に役立ちますが、その貢献はまだ割合に反映できていません。
- 登録済み本数は少なくとも一つの要求との対応がある本数で、テスト全体のレビュー完了数ではありません。

- 複数テストで分担する要求は 879 行。各グループの全テストが同じ実行回で成功した場合だけ、要求全体の実行成功に数えます。

<a id="definite-value"></a>

## 確定値

- 要求カバレッジ（テスト設計）: 未確定。
- 規格要求の実行確認率: 未確定。
- 分母の承認: 承認済み。計測状態: `provisional`。
- 資料確認、保留解釈の解決、要求単位の重複整理、分母のレビューを経て確定します。

<a id="remains"></a>

## 残件

- 現行入力に対応するパス結果の記録あり: 10004 行。
- 対応済み・パス結果の記録なし: 2323 行。
- テスト対応未確認（解釈保留以外）: 0 行。
- 解釈保留: 5 行。

未対応は、既存テストが存在しないという判定ではありません。

<a id="execution-confirmation-rate-by-simulator"></a>

## シミュレータ別の実行確認率

各行は独立した保存実行です。小範囲の実行で未実行が多い場合もあるため、[日時・版・対象範囲の読み方](https://github.com/kurochan001/kirimasim-tests/blob/7330ad3f353d5c266af02c16185d0e93f4a05fbe/docs/faq.md#q14-why-do-main-results-or-simulator-totals-differ)と計測元を確認してください。

- `ghost` / `private build 455f709efb59`: 10003/12332 (81.11%)。 計測元: `2026-12-18T01:39:52.575605+00:00` / `ghost.json`。 失敗 0、既知不一致 0、未対応 1、未実行 767、古い証跡 0、規格違反テストの判定根拠が未承認 1556 行。
- `icarus` / `Icarus Verilog version 14.0 (devel) (s20260301-1644-g9ec699c0)`: 2783/12332 (22.57%)。 計測元: `2026-12-18T01:24:37.878109+00:00` / `icarus.json`。 失敗 22、既知不一致 7591、未対応 0、未実行 765、古い証跡 0、規格違反テストの判定根拠が未承認 1166 行。
- `kirimasim` / `kirimasim 0.6.2 (commit 795504b5c558), built with GNU 13.3.0`: 4679/12332 (37.94%)。 計測元: `2026-12-18T01:55:08.657194+00:00` / `kirimasim.json`。 失敗 13、既知不一致 1、未対応 5341、未実行 765、古い証跡 0、規格違反テストの判定根拠が未承認 1528 行。
- `lyra` / `Lyra (commit 269630710ebb)`: 4311/12332 (34.96%)。 計測元: `2026-12-18T04:29:47.701178+00:00` / `lyra.json`。 失敗 501、既知不一致 0、未対応 5341、未実行 765、古い証跡 0、規格違反テストの判定根拠が未承認 1409 行。
- `verilator` / `Verilator 5.055 devel rev v5.054-658-ge818d245`: 3907/12332 (31.68%)。 計測元: `2026-12-18T00:36:53.383097+00:00` / `verilator.json`。 失敗 20、既知不一致 6581、未対応 0、未実行 765、古い証跡 0、規格違反テストの判定根拠が未承認 1054 行。
- `xezim` / `xezim version 0.11.7 (commit 66e498c5a8f6)`: 4504/12332 (36.52%)。 計測元: `2026-12-18T02:00:47.831080+00:00` / `xezim.json`。 失敗 6307、既知不一致 0、未対応 35、未実行 765、古い証跡 0、規格違反テストの判定根拠が未承認 716 行。
- 不採用の結果ファイル: 0 件。

<a id="by-chapter-and-appendix-percentage-of-registered-items"></a>

## 章・附属書別（登録項目に対する割合）

- 1 Overview: テスト対応 対象項目なし、実行確認 対象項目なし、Icarus Verilog・Verilator・SymbiYosysによる実行確認 対象項目なし、解釈保留 0 行。
- 2 Normative references: テスト対応 2/2 (100.00%)、実行確認 0/2 (0.00%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 0/2 (0.00%)、解釈保留 0 行。
- 3 Design and verification building blocks: テスト対応 146/146 (100.00%)、実行確認 120/146 (82.19%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 113/146 (77.40%)、解釈保留 0 行。
- 4 Scheduling semantics: テスト対応 107/107 (100.00%)、実行確認 91/107 (85.05%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 62/107 (57.94%)、解釈保留 0 行。
- 5 Lexical conventions: テスト対応 155/155 (100.00%)、実行確認 132/155 (85.16%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 123/155 (79.35%)、解釈保留 0 行。
- 6 Data types: テスト対応 720/720 (100.00%)、実行確認 585/720 (81.25%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 464/720 (64.44%)、解釈保留 0 行。
- 7 Aggregate data types: テスト対応 347/347 (100.00%)、実行確認 273/347 (78.67%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 184/347 (53.03%)、解釈保留 0 行。
- 8 Classes: テスト対応 255/255 (100.00%)、実行確認 153/255 (60.00%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 117/255 (45.88%)、解釈保留 0 行。
- 9 Processes: テスト対応 192/192 (100.00%)、実行確認 163/192 (84.90%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 112/192 (58.33%)、解釈保留 0 行。
- 10 Assignment statements: テスト対応 156/156 (100.00%)、実行確認 114/156 (73.08%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 70/156 (44.87%)、解釈保留 0 行。
- 11 Operators and expressions: テスト対応 459/459 (100.00%)、実行確認 418/459 (91.07%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 352/459 (76.69%)、解釈保留 0 行。
- 12 Procedural programming statements: テスト対応 115/115 (100.00%)、実行確認 96/115 (83.48%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 52/115 (45.22%)、解釈保留 0 行。
- 13 Tasks and functions (subroutines): テスト対応 124/124 (100.00%)、実行確認 79/124 (63.71%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 64/124 (51.61%)、解釈保留 0 行。
- 14 Clocking blocks: テスト対応 87/87 (100.00%)、実行確認 67/87 (77.01%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 52/87 (59.77%)、解釈保留 0 行。
- 15 Interprocess synchronization and communication: テスト対応 88/88 (100.00%)、実行確認 78/88 (88.64%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 49/88 (55.68%)、解釈保留 0 行。
- 16 Assertions: テスト対応 557/557 (100.00%)、実行確認 406/557 (72.89%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 75/557 (13.46%)、解釈保留 0 行。
- 17 Checkers: テスト対応 81/81 (100.00%)、実行確認 50/81 (61.73%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 9/81 (11.11%)、解釈保留 0 行。
- 18 Constrained random value generation: テスト対応 323/323 (100.00%)、実行確認 257/323 (79.57%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 139/323 (43.03%)、解釈保留 0 行。
- 19 Functional coverage: テスト対応 276/276 (100.00%)、実行確認 215/276 (77.90%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 36/276 (13.04%)、解釈保留 0 行。
- 20 Utility system tasks and system functions: テスト対応 320/320 (100.00%)、実行確認 300/320 (93.75%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 134/320 (41.88%)、解釈保留 0 行。
- 21 Input/output system tasks and system functions: テスト対応 383/383 (100.00%)、実行確認 360/383 (93.99%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 230/383 (60.05%)、解釈保留 0 行。
- 22 Compiler directives: テスト対応 363/363 (100.00%)、実行確認 77/363 (21.21%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 74/363 (20.39%)、解釈保留 0 行。
- 23 Modules and hierarchy: テスト対応 260/260 (100.00%)、実行確認 197/260 (75.77%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 102/260 (39.23%)、解釈保留 0 行。
- 24 Programs: テスト対応 29/29 (100.00%)、実行確認 19/29 (65.52%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 6/29 (20.69%)、解釈保留 0 行。
- 25 Interfaces: テスト対応 63/63 (100.00%)、実行確認 33/63 (52.38%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 22/63 (34.92%)、解釈保留 0 行。
- 26 Packages: テスト対応 44/44 (100.00%)、実行確認 26/44 (59.09%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 24/44 (54.55%)、解釈保留 0 行。
- 27 Generate constructs: テスト対応 32/32 (100.00%)、実行確認 16/32 (50.00%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 14/32 (43.75%)、解釈保留 0 行。
- 28 Gate-level and switch-level modeling: テスト対応 384/384 (100.00%)、実行確認 370/384 (96.35%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 344/384 (89.58%)、解釈保留 0 行。
- 29 User-defined primitives: テスト対応 52/52 (100.00%)、実行確認 34/52 (65.38%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 30/52 (57.69%)、解釈保留 0 行。
- 30 Specify blocks: テスト対応 157/157 (100.00%)、実行確認 139/157 (88.54%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 110/157 (70.06%)、解釈保留 0 行。
- 31 Timing checks: テスト対応 180/180 (100.00%)、実行確認 163/180 (90.56%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 11/180 (6.11%)、解釈保留 0 行。
- 32 Backannotation using the standard delay format: テスト対応 131/131 (100.00%)、実行確認 131/131 (100.00%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 67/131 (51.15%)、解釈保留 0 行。
- 33 Configuring the contents of a design: テスト対応 62/63 (98.41%)、実行確認 27/63 (42.86%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 7/63 (11.11%)、解釈保留 1 行。
- 34 Protected envelopes: テスト対応 214/214 (100.00%)、実行確認 5/214 (2.34%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 5/214 (2.34%)、解釈保留 0 行。
- 35 Direct programming interface: テスト対応 143/143 (100.00%)、実行確認 111/143 (77.62%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 82/143 (57.34%)、解釈保留 0 行。
- 36 Programming language interface (PLI/VPI) overview: テスト対応 163/163 (100.00%)、実行確認 147/163 (90.18%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 43/163 (26.38%)、解釈保留 0 行。
- 37 VPI object model diagrams: テスト対応 1753/1757 (99.77%)、実行確認 1723/1757 (98.06%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 74/1757 (4.21%)、解釈保留 4 行。
- 38 VPI routine definitions: テスト対応 348/348 (100.00%)、実行確認 326/348 (93.68%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 150/348 (43.10%)、解釈保留 0 行。
- 39 Assertion API: テスト対応 95/95 (100.00%)、実行確認 95/95 (100.00%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 2/95 (2.11%)、解釈保留 0 行。
- 40 Code coverage control and API: テスト対応 128/128 (100.00%)、実行確認 126/128 (98.44%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 34/128 (26.56%)、解釈保留 0 行。
- 41 Data read API: テスト対応 対象項目なし、実行確認 対象項目なし、Icarus Verilog・Verilator・SymbiYosysによる実行確認 対象項目なし、解釈保留 0 行。
- A Formal syntax: テスト対応 811/811 (100.00%)、実行確認 803/811 (99.01%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 544/811 (67.08%)、解釈保留 0 行。
- B Keywords: テスト対応 248/248 (100.00%)、実行確認 0/248 (0.00%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 0/248 (0.00%)、解釈保留 0 行。
- C Deprecation: テスト対応 20/20 (100.00%)、実行確認 17/20 (85.00%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 11/20 (55.00%)、解釈保留 0 行。
- D Optional system tasks and system functions: テスト対応 対象項目なし、実行確認 対象項目なし、Icarus Verilog・Verilator・SymbiYosysによる実行確認 対象項目なし、解釈保留 0 行。
- E Optional compiler directives: テスト対応 対象項目なし、実行確認 対象項目なし、Icarus Verilog・Verilator・SymbiYosysによる実行確認 対象項目なし、解釈保留 0 行。
- F Formal semantics of concurrent assertions: テスト対応 253/253 (100.00%)、実行確認 0/253 (0.00%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 0/253 (0.00%)、解釈保留 0 行。
- G Std package: テスト対応 32/32 (100.00%)、実行確認 30/32 (93.75%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 20/32 (62.50%)、解釈保留 0 行。
- H DPI C layer: テスト対応 223/223 (100.00%)、実行確認 210/223 (94.17%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 137/223 (61.43%)、解釈保留 0 行。
- I svdpi.h: テスト対応 147/147 (100.00%)、実行確認 144/147 (97.96%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 115/147 (78.23%)、解釈保留 0 行。
- J Inclusion of foreign language code: テスト対応 16/16 (100.00%)、実行確認 1/16 (6.25%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 1/16 (6.25%)、解釈保留 0 行。
- K vpi_user.h: テスト対応 544/544 (100.00%)、実行確認 543/544 (99.82%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 542/544 (99.63%)、解釈保留 0 行。
- L vpi_compatibility.h: テスト対応 88/88 (100.00%)、実行確認 86/88 (97.73%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 0/88 (0.00%)、解釈保留 0 行。
- M sv_vpi_user.h: テスト対応 412/412 (100.00%)、実行確認 411/412 (99.76%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 408/412 (99.03%)、解釈保留 0 行。
- N Algorithm for probabilistic distribution functions: テスト対応 39/39 (100.00%)、実行確認 37/39 (94.87%)、Icarus Verilog・Verilator・SymbiYosysによる実行確認 37/39 (94.87%)、解釈保留 0 行。
- O Encryption/decryption flow: テスト対応 対象項目なし、実行確認 対象項目なし、Icarus Verilog・Verilator・SymbiYosysによる実行確認 対象項目なし、解釈保留 0 行。
- P Glossary: テスト対応 対象項目なし、実行確認 対象項目なし、Icarus Verilog・Verilator・SymbiYosysによる実行確認 対象項目なし、解釈保留 0 行。
- Q Bibliography: テスト対応 対象項目なし、実行確認 対象項目なし、Icarus Verilog・Verilator・SymbiYosysによる実行確認 対象項目なし、解釈保留 0 行。

<a id="denominator-and-history"></a>

## 分母と履歴

- 分母SHA-256: `b1c44b76d232b315ae8ef20862e76f25c60a767ff8f5cc43edb366d94c279a6f`。
- 計測規則の版: 3。
- 履歴には分母の識別子、暫定値と確定値、環境別の状態内訳を保存します。 分母が異なる回の割合を、そのまま改善・悪化として比較しません。
- この集計は保存済み実行証跡から再生成されます。上記の計測元時刻が実行時刻です。
