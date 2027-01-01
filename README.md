# kirimasim-tests

We use AI to assist development. People decide specifications and acceptance. [AI policy](AI_POLICY.md)

[日本語](README.ja.md)

[Run one test](#quick-start) · [Catalog](docs/tests/README.md) · [Nightly](#nightly-results) · [Runner reference](docs/suite-reference.md) · [Documentation](docs/README.md) · [History](docs/history.md)

[![Check](https://github.com/kurochan001/kirimasim-tests/actions/workflows/check.yml/badge.svg)](https://github.com/kurochan001/kirimasim-tests/actions/workflows/check.yml)
[![Nightly](https://github.com/kurochan001/kirimasim-tests/actions/workflows/nightly.yml/badge.svg)](https://github.com/kurochan001/kirimasim-tests/actions/workflows/nightly.yml)
[![Speed benchmarks](https://github.com/kurochan001/kirimasim-tests/actions/workflows/benchmark.yml/badge.svg)](https://github.com/kurochan001/kirimasim-tests/actions/workflows/benchmark.yml)
[![License: Apache-2.0 WITH LLVM-exception](https://img.shields.io/badge/license-Apache--2.0%20WITH%20LLVM--exception-blue)](LICENSE)

### Use of commercial simulators and other commercial EDA tools

Commercial software licenses may restrict reverse engineering, use of a product to develop competing products, and publication of comparisons and evaluation results.

To avoid license violations, keep development independent and make verification reproducible, this project prohibits the following activities regardless of the license terms of any individual product.

- Running commercial simulators or other commercial electronic design automation (EDA) tools for the purpose of development, investigation, comparison, or verification within this project
- Comparing behavior, performance or results with those of these products
- Reverse engineering these products or investigating how they work internally
- Asking a third party to perform any of the above activities
- Using or posting output or diagnostics from these products

This prohibition also covers third-party results, anonymized excerpts and summaries. Sharing this material through file attachments or external links is also prohibited.

Base implementation and verification on published standards and specifications, minimal examples you create to reproduce the behavior, analytical solutions, independent reference models and [open-source tools approved by the project](docs/OPEN_SOURCE_TOOLS.md).

## Project overview

This suite checks the simulation semantics of **IEEE 1800-2023 SystemVerilog**. Each test cites the relevant clauses and states what a simulator should print, diagnose or reject. The same tests run on [kirimasim](https://github.com/kurochan001/kirimasim) and four other simulators.

<a id="テストの進捗"></a>

## Test progress

The suite has **23,223 tests** across 38 chapters, including [22,951 simulation tests and 272 formal tests](#contents). Reviewed test observations cover **12,327 of 12,332 requirements (99.96%)** in the [ledger](coverage/README.en.md).

| Evidence | Confirmed in any environment | Confirmed with the three public tools |
| --- | ---: | ---: |
| [December 30, 2026 rerun](docs/nightly-results.en.md#latest-verified-checkpoint) | 10,149 (82.30%) | 5,782 (46.89%) |
| [Cumulative qualifying runs](docs/behavior-coverage-summary.en.md) | **11,163 (90.52%)** | **6,810 (55.22%)** |

The rerun combines [five simulators in Nightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/52703142780) with [SymbiYosys v0.68](coverage/results/formal-recheck-20261230-sby.json) on suite `eea292de2`. All 272 formal tests passed. The three public tools are Icarus Verilog, Verilator and SymbiYosys. A requirement counts once per column. Both columns exclude results of uncertain provenance.

These provisional percentages use all 12,332 requirements. Five await interpretation, one on [same-named cells](docs/portable-fixtures-20261216.en.md#bindings) and four on [VPI relations between programs and interfaces](docs/vpi-program-interface-port-interpretation.en.md#program-interface-port-ownership). An AI model checked the tests against the standard. [Independent human review](docs/review-sample.en.md) is still pending.

The chart shows simulation results from the [latest published Nightly](https://github.com/kurochan001/kirimasim-tests/tree/results#readme). It excludes formal tests and earlier runs.

[![Nightly requirement coverage, five simulator results and normative test match rates](https://raw.githubusercontent.com/kurochan001/kirimasim-tests/results/charts/suite-progress.en.svg)](https://github.com/kurochan001/kirimasim-tests/tree/results#readme)

<a id="1本試す"></a>

## Quick start

Install Python 3.12 or later and put Icarus Verilog 13.0 (`iverilog` and `vvp`) on `PATH`. Run this command from the repository root.

```sh
python3 tools/run_icarus.py tests/ch10/test_declaration_initialization_is_not_driver.sv
```

Expect `1/1 tests match`. The [test](tests/ch10/test_declaration_initialization_is_not_driver.sv) changes the source after initialization. The initialized variable stays at 7 in both [output lines](tests/ch10/test_declaration_initialization_is_not_driver.expected). [Walk through the test](docs/faq.en.md#q49-read-a-real-test) or [choose a runner](#running-the-suite).

<a id="スイートの全体像"></a>

## How the suite fits together

![The clauses of IEEE 1800-2023 decide the tests and the requirement registry. One runner per simulator compares the same tests with the same expected results. Check, Nightly and saved runs use the results in three ways.](docs/diagrams/suite-overview.en.svg)

The suite combines several kinds of checks. They differ in where the expected result comes from and in what their results count towards.

| Kind of check | Question it answers | Expected result comes from | Counts towards |
| --- | --- | --- | --- |
| [Legal designs](#how-a-test-is-judged) (`tests/chNN/`) | Does the output follow the cited clauses? | The clauses, confirmed with a fixed release where possible | Test totals, match rate and requirement coverage |
| [Illegal designs](#how-a-test-is-judged) (`:should_fail_because:`) | Is the design rejected for the intended reason? | The clauses and the place of the error | The same |
| [Generated tests](#generated-tests) (`tests/gen/`) | Does a rule hold for many small variations and for combined features? | A Python reference model written from the clauses | The same; the crosses also have [their own report](docs/interaction-verification.en.md) |
| [Formal tests](#symbiyosys) (`:type: formal`) | Do two separately written models of an SVA rule agree for every input in scope? | The other model | Test totals and requirement coverage, not the match rates of the simulators |
| [Random comparisons](docs/random-cross-verification.en.md) | Do further values and operation sequences also agree? | A Python reference model | Nothing here; a kirimasim case that is not a valid pass fails its Nightly job |
| [Metamorphic checks](docs/metamorphic.en.md) | Does the output stay the same after a change that keeps the meaning? | None: two runs are compared with each other | Nothing here |
| [Sampled human review](docs/review-sample.en.md) | How many expected results could be wrong? | A person reading the standard | Nothing here; it bounds the error rate |

To change a test or a document, follow [changing the suite](docs/changing-the-suite.md). It lists what to update and which check to run for each kind of change.

<a id="収録内容"></a>

## Contents

The `:oracle:` columns show which pinned release confirmed the expected result. When both match, the test counts once under Icarus. The **8,936 standard-only tests** include 272 formal tests and 8,664 simulation tests with no pinned release in `:oracle:`.

In the [December 30 Nightly](docs/nightly-results.en.md#latest-verified-checkpoint), **8,599 of those 8,664** simulation tests matched on at least one development build. Matches on development builds do not count towards the pinned release totals.

<details>
<summary>Inventory by chapter and fixed release</summary>

<!-- suite-stats:begin -->
The suite has **23223 tests** in 38 chapters. 15289 of them are generated. The [generator catalog](docs/generators.md) lists their current counts and scope.

| Expected result recorded with | Tests |
| --- | ---: |
| Icarus Verilog 13.0 (`iverilog@13.0` in `:oracle:`) | 10585 |
| Verilator 5.052 or 5.054, with no Icarus Verilog 13.0 oracle recorded | 3702 |
| The standard only, with no fixed-release simulator oracle recorded | 8936 |

6175 tests depend on x or z values (`:fourstate: yes`). 1317 tests include C code. 501 use DPI (`:dpi_c:`) and 821 use VPI (`:vpi_c:`). A test can use both. 3158 tests are illegal designs, which a simulator has to reject (`:should_fail_because:`). 187 tests check the exit code of the simulation (`:expected_exit:`). 127 tests list additional source or include files (`:files:`), 5 define macros (`:defines:`), 9 name include directories (`:incdirs:`), 249 name the top-level module or configuration (`:top_module:`), and 1318 pass arguments to the simulation (`:args:`). Every test has been checked against the standard by an AI model (`:spec_check: ai`); none has been checked by a person yet.

| Clause | Title | Tests | Icarus | Verilator | Standard only |
| ---: | --- | ---: | ---: | ---: | ---: |
| 3 | Design and verification building blocks | 166 | 124 | 15 | 27 |
| 4 | Scheduling semantics | 487 | 446 | 8 | 33 |
| 5 | Lexical conventions | 533 | 448 | 31 | 54 |
| 6 | Data types | 1883 | 749 | 304 | 830 |
| 7 | Aggregate data types | 2575 | 419 | 698 | 1458 |
| 8 | Classes | 648 | 79 | 294 | 275 |
| 9 | Processes | 777 | 635 | 59 | 83 |
| 10 | Assignment statements | 1360 | 648 | 123 | 589 |
| 11 | Operators and expressions | 3774 | 2340 | 262 | 1172 |
| 12 | Procedural programming statements | 441 | 216 | 83 | 142 |
| 13 | Tasks and functions (subroutines) | 813 | 335 | 300 | 178 |
| 14 | Clocking blocks | 206 |  | 135 | 71 |
| 15 | Interprocess synchronization and communication | 218 | 3 | 69 | 146 |
| 16 | Assertions | 902 | 32 | 141 | 729 |
| 17 | Checkers | 145 |  | 49 | 96 |
| 18 | Constrained random value generation | 318 | 4 | 152 | 162 |
| 19 | Functional coverage | 263 |  | 81 | 182 |
| 20 | Utility system tasks and system functions | 1092 | 554 | 163 | 375 |
| 21 | Input/output system tasks and system functions | 1298 | 803 | 153 | 342 |
| 22 | Compiler directives | 1332 | 1245 | 42 | 45 |
| 23 | Modules and hierarchy | 625 | 371 | 59 | 195 |
| 24 | Programs | 236 | 38 | 44 | 154 |
| 25 | Interfaces | 289 | 91 | 130 | 68 |
| 26 | Packages | 273 | 98 | 73 | 102 |
| 27 | Generate constructs | 296 | 238 | 22 | 36 |
| 28 | Gate-level and switch-level modeling | 424 | 329 | 3 | 92 |
| 29 | User-defined primitives | 148 | 97 | 14 | 37 |
| 30 | Specify blocks | 74 | 38 | 1 | 35 |
| 31 | Timing checks | 94 | 21 | 1 | 72 |
| 32 | Backannotation using the standard delay format | 83 | 19 |  | 64 |
| 33 | Configuring the contents of a design | 112 | 7 | 9 | 96 |
| 34 | Protected envelopes | 59 | 31 | 2 | 26 |
| 35 | Direct programming interface | 492 |  | 145 | 347 |
| 36 | Programming language interface (PLI/VPI) overview | 105 | 36 | 22 | 47 |
| 37 | VPI object model diagrams | 306 | 20 | 1 | 285 |
| 38 | VPI routine definitions | 279 | 70 | 10 | 199 |
| 39 | Assertion API | 51 |  | 1 | 50 |
| 40 | Code coverage control and API | 46 | 1 | 3 | 42 |
<!-- suite-stats:end -->

</details>

- [Clause depth](docs/coverage-depth.md) covers 1,095 in-scope leaf clauses. Each has at least two direct citations. The [clause list](docs/tests/clauses.md) explains exclusions.
- [Requirement matching](docs/test-requirement-matching.en.md) links 7,530 test files to one or more reviewed observations. A requirement with a group of tests needs every member to pass in the same run.
- [Open interpretations](docs/interpretation-splits.en.md) track individual tests. The [requirement ledger](docs/behavior-coverage-summary.en.md) separately holds four requirements on [VPI ownership](docs/vpi-program-interface-port-interpretation.en.md) and one on [duplicate cell definitions](docs/portable-fixtures-20261216.en.md#bindings).
- [IEEE 1800-2023 features](docs/sv2023-features.en.md) links new language features to tests and requirements.

<a id="interaction-comparison"></a>

<a id="機能間クロス検証"></a>

### Feature interactions

The [chapter matrices](docs/chapter-cross-matrix.en.md) cover **197 chapter pairs**. In the December 30 Nightly, [kirimasim `117423ec16d3`](coverage/results/nightly-52703142780-kirimasim.json) matched **all 4,583 selected tests across 115 models**. The [selection](coverage/interaction-summary/plan.json) covers pairs, selected higher-order combinations and boundaries. One model can contribute to several cells.

[Model design](docs/interaction-verification.en.md) · [Execution evidence](docs/interaction-coverage.en.md) · [Pairs without a model](docs/chapter-cross-triage.en.md) · [How to extend the models](docs/interaction-verification-method.en.md)

<a id="nightlyの結果"></a>

## Nightly results

[Nightly](.github/workflows/nightly.yml) is scheduled for 19:23 UTC (04:23 JST the next day). It builds development revisions, runs the simulation tests and publishes the results on [`results`](https://github.com/kurochan001/kirimasim-tests/tree/results#readme). Formal tests run separately. The [Nightly requirement summary](https://github.com/kurochan001/kirimasim-tests/blob/results/behavior-coverage-summary.en.md) includes evidence from that run alone.

The progress chart above marks missing results. The chapter chart and the published report use each simulator’s latest available results. Dates can differ. For the normative match rate, two independent VPI probes replace two contested tests. Tests applicable only to other simulators are excluded. Unsupported language features still count.

![Tests that match their expected results](https://raw.githubusercontent.com/kurochan001/kirimasim-tests/results/charts/overview.svg)

<a id="章別の結果"></a>

### By chapter

Each cell shows matches divided by recorded results, including known differences and unsupported tests. [How to read the report](docs/nightly-results.en.md)

[![Matching tests by chapter](https://raw.githubusercontent.com/kurochan001/kirimasim-tests/results/charts/chapters.svg)](https://raw.githubusercontent.com/kurochan001/kirimasim-tests/results/charts/chapters.svg)

<a id="結果の分類"></a>

### Result statuses

| JSON | Meaning |
| --- | --- |
| `pass` | Output and required checks matched, or the simulator rejected an illegal design as expected. |
| `fail` | The result differed, a required diagnostic was missing or the test failed to build or run outside the cases below. |
| `known` | A mismatch on Icarus without `iverilog@13.0` or Verilator without `verilator@5.052`. Also used by kirimasim when the only expectations are for other simulators. |
| `unsupported` | A feature or required setup was unavailable. This includes tests skipped before simulation, such as VPI on Lyra. |

[Trace a status to the test](docs/faq.en.md#q9-what-do-match-differ-known-difference-and-unsupported-mean) · [Why a green Nightly can report failures](docs/faq.en.md#q11-why-can-nightly-be-green-with-differ-results)

<a id="シミュレーション速度"></a>

## Simulation speed

The daily graph compares kirimasim with Icarus Verilog 14 devel. Each point is the geometric mean of the elapsed time ratios for 25 designs. Lower is faster. A missing comparison leaves a gap. Weekly tests and holdouts have separate results.

[![Daily 25-design overall elapsed ratio: lower is faster](https://raw.githubusercontent.com/kurochan001/kirimasim-tests/benchmark-results/charts/daily-icarus14.svg)](https://github.com/kurochan001/kirimasim-tests/tree/benchmark-results#readme)

[Method](docs/daily-benchmark.md) · [Benchmark definitions](bench/daily.json) · [Simulator benchmarks](https://github.com/kurochan001/kirimasim/tree/main/bench)

<a id="ディレクトリ構成"></a>

## Layout

[`tests/`](tests/) holds the designs and expectations, [`generators/`](generators/) produces the generated tests, [`tools/`](tools/) contains the runners and checks, and [`coverage/`](coverage/README.en.md) stores the ledgers and evidence. [Full directory guide](docs/suite-reference.md#layout)

<a id="テストの形式"></a>

## Test format

Each test pairs a SystemVerilog source with its expected observations. The [reference](docs/suite-reference.md#test-format) covers the fields and comparison rules.

<a id="メタデータ"></a>

### Metadata

`:lrm:` identifies the clauses. `:oracle:` records the basis for the expectation. `:spec_check:` identifies the reviewer type. [All fields](docs/suite-reference.md#metadata)

<a id="合否の判定方法"></a>

### How a test is judged

The runner compares normalized output, the exit code and any required diagnostics. An illegal design must be rejected at the specified location for the intended reason. [Comparison rules](docs/suite-reference.md#how-a-test-is-judged)

<a id="cコードを伴うテスト"></a>

### Tests with C code

The suite contains 501 DPI tests and 821 VPI tests. Five use both, giving 1,317 distinct tests with C code. [C helpers](docs/suite-reference.md#tests-with-c-code)

<a id="期待出力の決め方"></a>

### Where the expected outputs come from

Start with the cited clauses. Check with Icarus Verilog 13.0 and, where applicable, Verilator 5.052 or 5.054 at two seeds. A matching run needs review before adding a release to `:oracle:`. [Oracle policy](docs/suite-reference.md#where-the-expected-outputs-come-from)

<a id="svaの独立確認とフォーマルモデル"></a>

### Independent SVA checks and formal models

The [SVA evaluator](tools/sva_reference/README.md) checks sampled traces. [Formal models](docs/sva-reference-formal-verification.en.md) compare two implementations of a rule over the model’s inputs.

<a id="自動生成テスト"></a>

### Generated tests

See the [generator catalog](docs/generators.md) for test families. Edit the generator, regenerate its outputs and run `python3 generators/generate.py --check`. [Regeneration steps](docs/suite-reference.md#generated-tests)

<a id="スイートの実行"></a>

## Running the suite

Run the commands from the repository root. Append test paths to restrict the selection, `-j N` to run simulations in parallel, or `--json FILE` to save results. [Runner options and limits](docs/suite-reference.md#running-the-suite)

### Icarus Verilog

```sh
python3 tools/run_icarus.py -j 8
```

All simulation tests. Use `--iverilog-bin DIR` to choose the installation. [Options and setup](docs/suite-reference.md#icarus-verilog)

### Verilator

```sh
python3 tools/run_verilator.py -j 8
```

The default selection uses `verilator@5.052`. Use `--all` for all simulations. Check tests tagged `verilator@5.054` separately with that version. [Options and setup](docs/suite-reference.md#verilator)

### kirimasim

```sh
python3 tools/run_kirimasim.py --kirimasim /path/to/kirimasim -j 8
```

The runner builds and loads DPI and VPI libraries. The two reviewed `$system` tests require `--allow-system` in a trusted, isolated environment. By default the runner reports them as `unsupported`. [Options and setup](docs/suite-reference.md#kirimasim)

### Lyra

```sh
python3 tools/run_lyra.py --lyra /path/to/lyra --commit SHA --cxx c++ -j 8
```

Use the commit of the build. Lyra runs DPI tests and reports VPI tests as unsupported. [Options and setup](docs/suite-reference.md#lyra)

### Xezim

```sh
python3 tools/run_xezim.py --xezim /path/to/xezim --include /path/to/xezim/include --commit SHA -j 8
```

Use matching headers and executable from the same build. [Options and setup](docs/suite-reference.md#xezim)

### SymbiYosys

```sh
python3 tools/run_sby.py --timeout 300 --json out/formal.json
```

Only `:type: formal` tests run here. Use a 300-second limit per job for a full run. The simulation runners exclude these tests. [Options and setup](docs/suite-reference.md#symbiyosys)

<a id="他のシミュレータ"></a>

### Other simulators

To add a runner, follow the [runner conventions](docs/suite-reference.md#other-simulators) and the [JSON format](tools/suite_results.py).

<a id="ローカルでの結果記録とグラフ生成"></a>

### Recording and drawing results locally

Save the simulation results with `--json` and use `tools/results_history.py` to build a separate local report. [Commands and import options](docs/suite-reference.md#recording-and-drawing-results-locally)

<a id="ワークフロー"></a>

## Workflows

- [Check](.github/workflows/check.yml) verifies pinned results, generated files, coverage, bilingual documentation and tool tests. The Icarus job also checks the [VCD reader](tools/test_vcd_scope_reader.py) with three valid headers and nine invalid examples.
- [Nightly](.github/workflows/nightly.yml) reports simulator results. The kirimasim job fails when a previously passing test becomes `fail` or `unsupported`. It also requires all 96 [random comparisons](docs/random-cross-verification.en.md) across 13 default profiles to pass.
- [Speed benchmarks](.github/workflows/benchmark.yml) publish independent measurements on [`benchmark-results`](https://github.com/kurochan001/kirimasim-tests/tree/benchmark-results#readme).

[Job details](docs/suite-reference.md#workflows) · [Reading the results](docs/nightly-results.en.md)

<a id="変更への参加"></a>

## Contributing

Do not include commercial simulator outputs or diagnostics in issues or comments,
including attachments, screenshots, waveforms, external links, anonymized excerpts
or summaries. Use IEEE 1800-2023 clause references and independently written examples
to explain expected behavior. See the [issue posting policy](docs/faq.en.md#q45-may-i-post-commercial-simulator-output-or-diagnostics-in-an-issue).
The [issue form](.github/ISSUE_TEMPLATE/report.yml) presents this policy before submission.

Changes that modify, remove, or relax an existing expected result must say
why and cite the IEEE 1800-2023 clause. Do not copy text, figures, or example
code from the standard; describe behavior in your own words and cite clause
numbers.

[Contribution rules](docs/suite-reference.md#contributing) · [Update and check a change](docs/changing-the-suite.md) · [FAQ](docs/faq.en.md) · [Glossary](docs/glossary.en.md) · [Handoff](CODEX-HANDOFF.md)

Keep current figures here. File dated measurements in the [history](docs/history.md). See the [archived README](docs/readme-records-20261230.md) for earlier comparisons and model notes.

<a id="kirimasim-シリーズ"></a>

## The kirimasim series

[kirima-meta](https://github.com/kurochan001/kirima-meta) lists the [managed projects](https://github.com/kurochan001/kirima-meta/blob/main/manifest.toml) and [pinned revisions](https://github.com/kurochan001/kirima-meta/blob/main/manifest.lock.json). See the [compatibility report](https://github.com/kurochan001/kirimasim/blob/main/docs/COMPATIBILITY.md) for revisions tested together.

| Area | Repositories |
| --- | --- |
| Simulation and language support | [kirimasim](https://github.com/kurochan001/kirimasim) · [slang](https://github.com/kurochan001/slang) · [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) · [kirimasim-bench](https://github.com/kurochan001/kirimasim-bench) |
| Regression, coverage and results | [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress) · [kirima-db](https://github.com/kurochan001/kirima-db) · [kirimasim-unr](https://github.com/kurochan001/kirimasim-unr) · [kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode) |
| Formal verification | [kirimasim-formal](https://github.com/kurochan001/kirimasim-formal) · [kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native) · [kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests) |
| UVM | [kirima-uvm](https://github.com/kurochan001/kirima-uvm) · [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) · [kirimasim-uvm-template](https://github.com/kurochan001/kirimasim-uvm-template) · [kirimasim-uvm-builder](https://github.com/kurochan001/kirimasim-uvm-builder) · [kirimasim-uvm-ddr](https://github.com/kurochan001/kirimasim-uvm-ddr) |
| Mixed signal and co-simulation | [kirimaspice](https://github.com/kurochan001/kirimaspice) · [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams) · [kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi) |
| Verification methods | [lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook) |

<a id="ライセンス"></a>

## License

Apache License 2.0 with LLVM Exceptions (`Apache-2.0 WITH LLVM-exception`).
See [LICENSE](LICENSE).
