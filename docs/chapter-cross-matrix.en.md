<a id="章間クロス検証マトリクス"></a>

# Chapter interaction matrix

[日本語](chapter-cross-matrix.md)

The CSV matrices show which IEEE 1800-2023 chapters are crossed. Both axes cover chapters 1–41; UTF-8 BOM encoding allows opening them in Excel. The first two columns identify the row chapter and title; column headings identify the other chapter.

- [Registered model counts](../coverage/chapter-cross-models.en.csv): distinct models mapped to each chapter pair.
- [All-selected-cases-pass model counts](../coverage/chapter-cross-passed-models.en.csv): the same layout, counting only models whose entire selection passed in the saved run below.
- [Mapping and execution details](../coverage/chapter-cross-details.en.csv): pair, model ID, rationale, conditions, case counts, pass/fail/known/unsupported, representative test, expectation and result JSON.

See [zero-cell triage](chapter-cross-triage.en.md) for reasons and next candidates. A separate 41×41 CSV shows classification codes, with rationales, priorities, factor proposals and observations. Unreviewed cells remain awaiting review rather than being declared out of scope or low risk.

For example, chapter 7 (aggregate data types) × 13 (tasks and functions) has four models covering array-element argument passing, binding after index changes, queue-element references and generated-scope array defaults. For chapters 9 and 14, the [execution policy](#execution-policy) illustrates how the cases for a pair relate to the entire model.

<a id="数字の読み方"></a>

## Reading the counts

Cells count models, not tests. Read [why cells cannot be summed](faq.en.md#q32-can-i-sum-matrix-cells-to-get-the-cross-test-total), [zero and M/E/C/N/R](faq.en.md#q33-do-zero-cells-and-mecnr-indicate-missing-tests-or-passes), and [complete versus every selected case passing](faq.en.md#q34-are-complete-and-all-selected-tests-pass-the-same-judgment).

Off-diagonal cells count **models mapped to chapter interactions**. A model can map to several pairs. Diagonal cells count **models whose primary chapter is that chapter**, following the test's first `:lrm:` clause. Only the diagonal sums to the model total; it does not establish exhaustive crossing within a chapter.

The matrix is symmetric. Summing triangles or arbitrary cells gives neither test nor model totals. Zero means no mapped model in this aggregation, not absent tests, unsupported implementation or zero requirement coverage. Annexes are not axes.

The scope is [registered finite interaction models](interaction-verification.en.md), not an aggregation of all tests. It excludes ordinary tests and the 56 [issue #21 boundary regressions](p1-combination-regressions-20261030.en.md) not registered as finite models. It measures neither chapter requirement coverage nor the full product of chapter features.

<a id="対応付けの根拠"></a>

## Mapping rationale

The [mapping registry](../coverage/chapter-interactions.json) records AI review of factors, stimulus and observations. Pairs are not inferred from every chapter cited in a test: display-only `$display` use or a process needed merely to execute a test must not inflate interaction counts. These are reviewed interactions, not an exhaustive list of possible mappings.

Where only some factor levels exercise a pair, `when` restricts the mapping. For example, chapter 7×13 in the task-argument model includes only array-element actuals. Matching-selection and status counts apply that filter; whole-model selection counts may differ. A representative test is one example. Every selected path is in each model's `selection` in the [plan JSON](../coverage/interaction-summary/plan.json).

<a id="実行結果の扱い"></a>

## Execution policy

The [saved run](../coverage/interaction-results/full-20261230-kirimasim-b6266ce0.json) on kirimasim `b6266ce0efea` supplies every row of the current CSVs. All **4,583 selected cases** across **115 models** passed. The models cover **197 distinct chapter pairs**. The registered-model and passing-model counts therefore agree in every cell.

For example, chapters 9 and 14 share two models. All 12 selected `clocking_event_iff` cases involve both chapters. Only 13 of the 31 `cycle_delay_drive` cases involve both, but the model must pass all 31 for the pair to get credit. Both models did. See the [case breakdown](../coverage/chapter-cross-details.en.csv).

The 96 random comparisons in Nightly have a separate result. The [previous matrix records](readme-records-20261230.md#previous-matrix-notes) preserve the revisions and model-specific differences that earlier CSVs used.

The tool chooses one latest admissible kirimasim run containing all current selections. It checks input/expectation and runner fingerprints and runner stability during execution. Unsupported/failing cases remain, and partial successes from separate runs are never merged. If a newer run covers only some models, an older complete admissible snapshot is used. Every detail row identifies JSON path, version and execution timestamp.

The pass matrix requires **every selected case in the entire model to pass in the same run**, not just cases matching one pair's filter. The detail field for this condition is `1` when true and `0` otherwise. This differs from target-combination fulfillment in the [interaction report](interaction-coverage.en.md), Check success, Nightly results and requirement coverage.

<a id="更新と検査"></a>

## Updating and checking

Generate tests, execute affected cases and save evidence first. Add a registry entry for a new model, reviewing primary chapter, pair rationale and factor filters. A model-set mismatch or absent current-input full-selection run makes CSV generation fail.

```sh
python3 tools/interaction_coverage.py --update
python3 tools/chapter_cross_matrix.py --update
python3 tools/chapter_cross_matrix.py --check
python3 -m unittest discover -s tools -p test_chapter_cross_matrix.py
```

`--check` validates registry, inputs, saved execution and all three CSVs, and runs in Check. It neither builds nor starts a simulator. When selecting a new saved run, update this guide's counts/version too. See the [practical method](interaction-verification-method.en.md) for extension decisions and application elsewhere.
