<a id="ieee-1800-2023-要求カバレッジ集計"></a>

# IEEE 1800-2023 requirement coverage aggregation

[English](behavior-coverage-summary.en.md) / [日本語](behavior-coverage-summary.md)

[Details of all items](behavior-coverage.en.md) / [Management procedures](https://github.com/kurochan001/kirimasim-tests/blob/7330ad3f353d5c266af02c16185d0e93f4a05fbe/coverage/README.en.md) / [Interpretation and Re-examination Record](https://github.com/kurochan001/kirimasim-tests/blob/7330ad3f353d5c266af02c16185d0e93f4a05fbe/docs/requirement-extraction-notes.en.md)

The denominator counts requirement-ledger rows, not test files. See [Design, execution and PASS distinctions](https://github.com/kurochan001/kirimasim-tests/blob/7330ad3f353d5c266af02c16185d0e93f4a05fbe/docs/faq.en.md#q16-how-do-design-and-execution-coverage-differ) for concrete examples.

<a id="全規格の要求台帳に対する暫定値"></a>

## Provisional values for the full standard requirement registry

- Requirement coverage (test design): 99.96% ( 12327/12332 ).
- Execution coverage for Icarus Verilog, Verilator and SymbiYosys is 44.22% (5453/12332). Each requirement counts once if any of these tools confirms it. Of these, 5453 rows are confirmed by a simulator and 0 rows by formal checks alone.
- Execution coverage across all environments is 81.12% (10004/12332). Of these, 10004 rows are confirmed by a simulator and 0 rows by formal checks alone.
- The denominator includes pending interpretations and items without test mappings. Requirements for unimplemented or unsupported features remain in the denominator.
- Entries represent occurrences, conditions, and initial observations. The figures remain provisional until semantic duplicates are reviewed. This is neither the fraction of all program/input combinations tested nor a single simulator's standard conformance rate.

<a id="既存テストの集計状況"></a>

## Aggregation of existing tests

- 7447 of 23135 tests have a registered correspondence with the requirements. 15688 tests remain unregistered.
- The above coverage rate is calculated only for the part which registered the response to the demand by confirming the stimulus and the expected result. Existing tests that are not registered are also useful for verification, but their contribution is not yet reflected in the proportion.
- The number of registered units is the number of units that correspond to at least one requirement, not the number of completed reviews of the whole test.

- The requests that are shared by multiple tests are in the 879 row. Only if all tests in each group are successful in the same run, they count as a success for the entire request.

<a id="確定値"></a>

## Definite value

- Requirement coverage (test design): pending.
- Execution coverage of standard requirements: pending.
- Approval of denominator: Approval. The measured state is `provisional`.
- Final figures require source review, resolution of interpretation questions, semantic duplicate review, and approval of the denominator.

<a id="残件"></a>

## Remains

- There is a record of the path result corresponding to the current input: 10004 line.
- No record of passed/passout results: 2323 line.
- Test compatibility not confirmed (except for interpretation reservation): 0 line.
- Interpretation reservation: 5 line.

Unsupported behavior does not mean that no existing test is available.

<a id="シミュレータ別の実行確認率"></a>

## Execution confirmation rate by simulator

Each row is a separate saved run. A narrow run can leave many tests unexecuted; check [how to read dates, versions and scope](https://github.com/kurochan001/kirimasim-tests/blob/7330ad3f353d5c266af02c16185d0e93f4a05fbe/docs/faq.en.md#q14-why-do-main-results-or-simulator-totals-differ) and the measurement source.

- `ghost` / `private build 455f709efb59` : 10003/12332 ( 81.11% )。 Measurement source: `2026-12-18T01:39:52.575605+00:00` / `ghost.json` 。 Failures 0; known mismatches 0; unsupported 1; not run 767; stale evidence 0; unapproved judgment evidence for illegal-design tests 1556 rows.
- `icarus` / `Icarus Verilog version 14.0 (devel) (s20260301-1644-g9ec699c0)` : 2783/12332 ( 22.57% )。 Measurement source: `2026-12-18T01:24:37.878109+00:00` / `icarus.json` 。 Failures 22; known mismatches 7591; unsupported 0; not run 765; stale evidence 0; unapproved judgment evidence for illegal-design tests 1166 rows.
- `kirimasim` / `kirimasim 0.6.2 (commit 795504b5c558), built with GNU 13.3.0` : 4679/12332 ( 37.94% )。 Measurement source: `2026-12-18T01:55:08.657194+00:00` / `kirimasim.json` 。 Failures 13; known mismatches 1; unsupported 5341; not run 765; stale evidence 0; unapproved judgment evidence for illegal-design tests 1528 rows.
- `lyra` / `Lyra (commit 269630710ebb)` : 4311/12332 ( 34.96% )。 Measurement source: `2026-12-18T04:29:47.701178+00:00` / `lyra.json` 。 Failures 501; known mismatches 0; unsupported 5341; not run 765; stale evidence 0; unapproved judgment evidence for illegal-design tests 1409 rows.
- `verilator` / `Verilator 5.055 devel rev v5.054-658-ge818d245` : 3907/12332 ( 31.68% )。 Measurement source: `2026-12-18T00:36:53.383097+00:00` / `verilator.json` 。 Failures 20; known mismatches 6581; unsupported 0; not run 765; stale evidence 0; unapproved judgment evidence for illegal-design tests 1054 rows.
- `xezim` / `xezim version 0.11.7 (commit 66e498c5a8f6)` : 4504/12332 ( 36.52% )。 Measurement source: `2026-12-18T02:00:47.831080+00:00` / `xezim.json` 。 Failures 6307; known mismatches 0; unsupported 35; not run 765; stale evidence 0; unapproved judgment evidence for illegal-design tests 716 rows.
- The result file of the rejection: 0.

<a id="章附属書別登録項目に対する割合"></a>

## By chapter and appendix (percentage of registered items)

- 1 Overview: test mapping no registered items, execution confirmed no registered items, confirmed by Icarus Verilog, Verilator or SymbiYosys no registered items, interpretation pending 0 rows.
- 2 Normative references: test mapping 2/2 ( 100.00% ), execution confirmed 0/2 ( 0.00% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 0/2 ( 0.00% ), interpretation pending 0 rows.
- 3 Design and verification building blocks: test mapping 146/146 ( 100.00% ), execution confirmed 120/146 ( 82.19% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 113/146 ( 77.40% ), interpretation pending 0 rows.
- 4 Scheduling semantics: test mapping 107/107 ( 100.00% ), execution confirmed 91/107 ( 85.05% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 62/107 ( 57.94% ), interpretation pending 0 rows.
- 5 Lexical conventions: test mapping 155/155 ( 100.00% ), execution confirmed 132/155 ( 85.16% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 123/155 ( 79.35% ), interpretation pending 0 rows.
- 6 Data types: test mapping 720/720 ( 100.00% ), execution confirmed 585/720 ( 81.25% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 464/720 ( 64.44% ), interpretation pending 0 rows.
- 7 Aggregate data types: test mapping 347/347 ( 100.00% ), execution confirmed 273/347 ( 78.67% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 184/347 ( 53.03% ), interpretation pending 0 rows.
- 8 Classes: test mapping 255/255 ( 100.00% ), execution confirmed 153/255 ( 60.00% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 117/255 ( 45.88% ), interpretation pending 0 rows.
- 9 Processes: test mapping 192/192 ( 100.00% ), execution confirmed 163/192 ( 84.90% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 112/192 ( 58.33% ), interpretation pending 0 rows.
- 10 Assignment statements: test mapping 156/156 ( 100.00% ), execution confirmed 114/156 ( 73.08% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 70/156 ( 44.87% ), interpretation pending 0 rows.
- 11 Operators and expressions: test mapping 459/459 ( 100.00% ), execution confirmed 418/459 ( 91.07% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 352/459 ( 76.69% ), interpretation pending 0 rows.
- 12 Procedural programming statements: test mapping 115/115 ( 100.00% ), execution confirmed 96/115 ( 83.48% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 52/115 ( 45.22% ), interpretation pending 0 rows.
- 13 Tasks and functions (subroutines): test mapping 124/124 ( 100.00% ), execution confirmed 79/124 ( 63.71% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 64/124 ( 51.61% ), interpretation pending 0 rows.
- 14 Clocking blocks: test mapping 87/87 ( 100.00% ), execution confirmed 67/87 ( 77.01% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 52/87 ( 59.77% ), interpretation pending 0 rows.
- 15 Interprocess synchronization and communication: test mapping 88/88 ( 100.00% ), execution confirmed 78/88 ( 88.64% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 49/88 ( 55.68% ), interpretation pending 0 rows.
- 16 Assertions: test mapping 557/557 ( 100.00% ), execution confirmed 406/557 ( 72.89% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 75/557 ( 13.46% ), interpretation pending 0 rows.
- 17 Checkers: test mapping 81/81 ( 100.00% ), execution confirmed 50/81 ( 61.73% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 9/81 ( 11.11% ), interpretation pending 0 rows.
- 18 Constrained random value generation: test mapping 323/323 ( 100.00% ), execution confirmed 257/323 ( 79.57% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 139/323 ( 43.03% ), interpretation pending 0 rows.
- 19 Functional coverage: test mapping 276/276 ( 100.00% ), execution confirmed 215/276 ( 77.90% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 36/276 ( 13.04% ), interpretation pending 0 rows.
- 20 Utility system tasks and system functions: test mapping 320/320 ( 100.00% ), execution confirmed 300/320 ( 93.75% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 134/320 ( 41.88% ), interpretation pending 0 rows.
- 21 Input/output system tasks and system functions: test mapping 383/383 ( 100.00% ), execution confirmed 360/383 ( 93.99% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 230/383 ( 60.05% ), interpretation pending 0 rows.
- 22 Compiler directives: test mapping 363/363 ( 100.00% ), execution confirmed 77/363 ( 21.21% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 74/363 ( 20.39% ), interpretation pending 0 rows.
- 23 Modules and hierarchy: test mapping 260/260 ( 100.00% ), execution confirmed 197/260 ( 75.77% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 102/260 ( 39.23% ), interpretation pending 0 rows.
- 24 Programs: test mapping 29/29 ( 100.00% ), execution confirmed 19/29 ( 65.52% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 6/29 ( 20.69% ), interpretation pending 0 rows.
- 25 Interfaces: test mapping 63/63 ( 100.00% ), execution confirmed 33/63 ( 52.38% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 22/63 ( 34.92% ), interpretation pending 0 rows.
- 26 Packages: test mapping 44/44 ( 100.00% ), execution confirmed 26/44 ( 59.09% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 24/44 ( 54.55% ), interpretation pending 0 rows.
- 27 Generate constructs: test mapping 32/32 ( 100.00% ), execution confirmed 16/32 ( 50.00% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 14/32 ( 43.75% ), interpretation pending 0 rows.
- 28 Gate-level and switch-level modeling: test mapping 384/384 ( 100.00% ), execution confirmed 370/384 ( 96.35% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 344/384 ( 89.58% ), interpretation pending 0 rows.
- 29 User-defined primitives: test mapping 52/52 ( 100.00% ), execution confirmed 34/52 ( 65.38% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 30/52 ( 57.69% ), interpretation pending 0 rows.
- 30 Specify blocks: test mapping 157/157 ( 100.00% ), execution confirmed 139/157 ( 88.54% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 110/157 ( 70.06% ), interpretation pending 0 rows.
- 31 Timing checks: test mapping 180/180 ( 100.00% ), execution confirmed 163/180 ( 90.56% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 11/180 ( 6.11% ), interpretation pending 0 rows.
- 32 Backannotation using the standard delay format: test mapping 131/131 ( 100.00% ), execution confirmed 131/131 ( 100.00% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 67/131 ( 51.15% ), interpretation pending 0 rows.
- 33 Configuring the contents of a design: test mapping 62/63 ( 98.41% ), execution confirmed 27/63 ( 42.86% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 7/63 ( 11.11% ), interpretation pending 1 rows.
- 34 Protected envelopes: test mapping 214/214 ( 100.00% ), execution confirmed 5/214 ( 2.34% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 5/214 ( 2.34% ), interpretation pending 0 rows.
- 35 Direct programming interface: test mapping 143/143 ( 100.00% ), execution confirmed 111/143 ( 77.62% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 82/143 ( 57.34% ), interpretation pending 0 rows.
- 36 Programming language interface ( PLI / VPI ) overview: test mapping 163/163 ( 100.00% ), execution confirmed 147/163 ( 90.18% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 43/163 ( 26.38% ), interpretation pending 0 rows.
- 37 VPI object model diagrams: test mapping 1753/1757 ( 99.77% ), execution confirmed 1723/1757 ( 98.06% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 74/1757 ( 4.21% ), interpretation pending 4 rows.
- 38 VPI routine definitions: test mapping 348/348 ( 100.00% ), execution confirmed 326/348 ( 93.68% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 150/348 ( 43.10% ), interpretation pending 0 rows.
- 39 Assertion API : test mapping 95/95 ( 100.00% ), execution confirmed 95/95 ( 100.00% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 2/95 ( 2.11% ), interpretation pending 0 rows.
- 40 Code coverage control and API : test mapping 128/128 ( 100.00% ), execution confirmed 126/128 ( 98.44% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 34/128 ( 26.56% ), interpretation pending 0 rows.
- 41 Data read API : test mapping no registered items, execution confirmed no registered items, confirmed by Icarus Verilog, Verilator or SymbiYosys no registered items, interpretation pending 0 rows.
- A Formal syntax: test mapping 811/811 ( 100.00% ), execution confirmed 803/811 ( 99.01% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 544/811 ( 67.08% ), interpretation pending 0 rows.
- B Keywords: test mapping 248/248 ( 100.00% ), execution confirmed 0/248 ( 0.00% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 0/248 ( 0.00% ), interpretation pending 0 rows.
- C Deprecation: test mapping 20/20 ( 100.00% ), execution confirmed 17/20 ( 85.00% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 11/20 ( 55.00% ), interpretation pending 0 rows.
- D Optional system tasks and system functions: test mapping no registered items, execution confirmed no registered items, confirmed by Icarus Verilog, Verilator or SymbiYosys no registered items, interpretation pending 0 rows.
- E Optional compiler directives: test mapping no registered items, execution confirmed no registered items, confirmed by Icarus Verilog, Verilator or SymbiYosys no registered items, interpretation pending 0 rows.
- F Formal semantics of concurrent assertions: test mapping 253/253 ( 100.00% ), execution confirmed 0/253 ( 0.00% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 0/253 ( 0.00% ), interpretation pending 0 rows.
- G Std package: test mapping 32/32 ( 100.00% ), execution confirmed 30/32 ( 93.75% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 20/32 ( 62.50% ), interpretation pending 0 rows.
- H DPI C layer: test mapping 223/223 ( 100.00% ), execution confirmed 210/223 ( 94.17% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 137/223 ( 61.43% ), interpretation pending 0 rows.
- I svdpi.h : test mapping 147/147 ( 100.00% ), execution confirmed 144/147 ( 97.96% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 115/147 ( 78.23% ), interpretation pending 0 rows.
- J Inclusion of foreign language code: test mapping 16/16 ( 100.00% ), execution confirmed 1/16 ( 6.25% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 1/16 ( 6.25% ), interpretation pending 0 rows.
- K vpi_user.h : test mapping 544/544 ( 100.00% ), execution confirmed 543/544 ( 99.82% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 542/544 ( 99.63% ), interpretation pending 0 rows.
- L vpi_compatibility.h : test mapping 88/88 ( 100.00% ), execution confirmed 86/88 ( 97.73% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 0/88 ( 0.00% ), interpretation pending 0 rows.
- M sv_vpi_user.h : test mapping 412/412 ( 100.00% ), execution confirmed 411/412 ( 99.76% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 408/412 ( 99.03% ), interpretation pending 0 rows.
- N Algorithm for probabilistic distribution functions: test mapping 39/39 ( 100.00% ), execution confirmed 37/39 ( 94.87% ), confirmed by Icarus Verilog, Verilator or SymbiYosys 37/39 ( 94.87% ), interpretation pending 0 rows.
- O Encryption/decryption flow: test mapping no registered items, execution confirmed no registered items, confirmed by Icarus Verilog, Verilator or SymbiYosys no registered items, interpretation pending 0 rows.
- P Glossary: test mapping no registered items, execution confirmed no registered items, confirmed by Icarus Verilog, Verilator or SymbiYosys no registered items, interpretation pending 0 rows.
- Q Bibliography: test mapping no registered items, execution confirmed no registered items, confirmed by Icarus Verilog, Verilator or SymbiYosys no registered items, interpretation pending 0 rows.

<a id="分母と履歴"></a>

## Denominator and history

- The denominator is SHA-256 : `b1c44b76d232b315ae8ef20862e76f25c60a767ff8f5cc43edb366d94c279a6f`.
- Version of the measurement rule: 3.
- The history stores the identifier of the denominator, the provisional and definitive values, and the state summary by environment. The ratio of the rounds with different denominators is not compared as improvement or deterioration.
- This aggregation is re-generated from the saved execution trace. The above time of measurement is the time of execution.
