<a id="svaフォーマル検証の拡張境界値と実テストとの対応"></a>

# Extending SVA formal verification: boundary values and mappings to actual tests

[English](sva-formal-expansion-20261026.en.md) / [日本語](sva-formal-expansion-20261026.md)

> On 2026-10-29, the 228 jobs were rerun with the current sources, and the saved JSON and the three counterexample VCDs were updated.
> 225 expected PASS results and 3 expected FAIL results were confirmed, and `--check-results` succeeded.
> The model definitions, the mapping to actual tests, the hashes of models and settings and the result of each job are the same as before.

On 2026-10-26, 111 cases were added after the [40 basic models](../tools/sva_reference/FORMAL_REVIEW.md), and the boundary values of the operators and their mapping to actual tests were recorded. In the rerun of 2026-10-29, **all 111 BMC checks and all 111 PDR proofs succeeded** again.

This is a separate set that contains some of the expressions of the basic set. Do not add 40 and 111 and say that 151 different expressions were verified. The expected output, `:oracle:` and the confirmed execution of simulators did not change.

The [comparison table of the main guide](sva-reference-formal-verification.en.md#結果の見方) shows how the 45 matching test outputs, the 40 basic models and these 111 cases are related.

These job counts include normal models and intentional negative controls. See [expected FAIL versus a problem](faq.en.md#q23-is-a-formal-fail-necessarily-a-problem) and [bounded checks versus proofs](faq.en.md#q21-do-bmc-and-pdr-pass-mean-the-same-thing).

<a id="何を広げたか"></a>

## What was expanded

The earlier set verified a representative example, such as a delay range of 1 to 3 ticks. This one varies the lower and upper limits of the ranges and also examines 0 ticks, equal limits and the ends of the ranges.

|Group of operations|Values varied|Cases|
| --- | --- | ---: |
|Delay and concatenation| `a ##[low:high] b`, 0 ≤ low ≤ high ≤ 3 | 10 |
|First match|`first_match` applied to the delays above| 10 |
|Repetition|`a[*low:high]`, 0 ≤ low ≤ high ≤ 3, including empty matches| 10 |
|Containment|Inner delay 1–3 and outer delay 1–3, where the inner one fits| 6 |
|Condition over the whole period|`throughout` with delay ranges within 1–3| 6 |
|Both sequences match|`and`. Left delay: lower limit 0–2, upper limit from there to 3; right delay 1–3| 27 |
|Match with the same length|`intersect`. The same delay ranges as above| 27 |
|Several first matches|Two sequences end at the same tick. Possible ends 1–3| 3 |
|goto and a following condition|1–3 occurrences, following delay 0–2| 9 |
| nonconsecutive |1–3 occurrences, including false values afterwards| 3 |
|Total|| **111** |

The input signals are free sequences of 0 and 1. For each case, a finite state machine that represents the actual sequence calculation of the Python evaluator is compared with a separately written RTL calculation. The number of matches is compared at each point, so sequences that end together are checked for duplicates as well.

The BMC depth is 8 steps for finite patterns and 16 steps for the 12 goto and nonconsecutive cases. In addition, ABC PDR proved equivalence without a limit on the input length for all 111 cases. The numeric parameters in the table above are fixed in each case, however. This does not prove arbitrary integer parameters or every SVA expression at once.

<a id="実テストのどこに関係するか"></a>

## Where this relates to actual tests

The 38 tests with 188 directives evaluated in M2 and M3 were examined. The 7 tests of M4 for sampled value functions are not part of this mapping of sequence subexpressions.

- **127 sequence subexpressions in 91 directives of 28 tests** correspond to verification models.
- 24 of the 111 cases have such a counterpart. The other 87 are additional variants that check nearby boundary values.
- The 97 directives without a corresponding sequence subexpression are recorded as `no_family_match`.

`bindings` in the [result JSON](../tools/sva_reference/fixtures/formal_expanded_results.json) contains the input SHA-256 of the test, the name of the directive, the original assertion expression, the position in the expression tree, the SHA-256 of the subexpression, and how the case and its inputs correspond. A subexpression that appears again through the expansion of a named sequence is not counted twice.

For example, the subexpression `(x & y) ##1 z` maps to the model `a ##1 b`: the result of judging `x & y` is assigned to `a` of the model, and that of `z` to `b`. The model examines every 0/1 input, which includes the results that occur in the actual test.

**This mapping verifies "how sequence matches are found from the results of judging conditions as 0 or 1".** It does not prove the type, 4-state operations or sampling time of `x & y` itself, the enclosing property, `disable iff`, the execution of actions or the final output. The mapping depends on the existing Python parser; it does not mean that another front end proved the parsing correct.

<a id="検査経路自体の確認"></a>

## Testing the check path itself

Three cover jobs reached examples of an empty repetition, a containment in which both ends of the inner and outer sequences coincide, and two sequences that end together after the shortest delay.

With a deliberate mistake in the same three cases, BMC found a counterexample each time. The mistakes are dropping an empty match, dropping a containment match, and merging two sequences that end together into one. The [index of the counterexample VCDs and their hashes](../tools/sva_reference/fixtures/formal_expanded_counterexamples/index.json) is saved.

In the waveforms of the negative cases, `reference_count` may still hold the value of the correct model of the clauses. The comparison expression that was changed deliberately is recorded in `compared_reference` of the index. In the example of two sequences ending together, the evaluator and the correct model both give 2, and changing the compared value to 1 gives a counterexample.

Of the 228 jobs in total, 225 gave the expected PASS and 3 the expected FAIL. FAIL is the result of detecting a planned mistake. UNKNOWN, TIMEOUT and ERROR are never counted as success.

<a id="再実行"></a>

## Rerun

Run this from the root of the repository. `SBY_BIN` is the `sby` of the OSS CAD Suite, and the output goes to a new or empty directory. The earlier commands for the 40 basic models still work too.

```sh
# 111件ずつのBMCとPDR、およびcover・負例検査を実行。
python3 tools/sva_formal_sweep.py --sby "$SBY_BIN" --output-dir "$SWEEP_RUN_DIR"

# 外部ツールを動かさず、モデルと実テストとの対応だけを出力。
python3 tools/sva_formal_sweep.py --emit-only --output-dir "$SWEEP_EXPORT_DIR"

# ソース、テスト、モデル、設定、必要ジョブが保存記録と合うか確認。
# ソルバーの再実行はしない。
python3 tools/sva_formal_sweep.py \
  --check-results "$SWEEP_RUN_DIR/results.json"

# リポジトリに保存した今回の証跡を確認。
python3 tools/sva_formal_sweep.py \
  --check-results tools/sva_reference/fixtures/formal_expanded_results.json
```

The environment was Yosys 0.68+71, SBY 0.68, Yices 2.7.0 and ABC 1.01. The PATH of the tools is set only for the child processes. The Python code that generates models and checks results uses only the standard library.

`tools/sva_formal_cases.py` contains the independent RTL expressions; `tools/sva_formal_sweep.py` generates the models, maps them to actual tests, runs them and checks the evidence. The files with expected output are not read. The existing evaluator and the implementation of the 40 basic models were not changed.

If a source or test changes during the run, the results become invalid. Changes after saving, different hashes of models or settings, and missing required jobs are detected too. A parse error during generation is never hidden as out of range. Twelve offline regression checks confirm these boundaries without running external formal tools.

<a id="次に残ること"></a>

## Remaining work

Proofs that include the result of a whole assertion and the time at which it becomes final, the display adapter, scheduling, several clocks, 4-state sequences, arbitrary types and arithmetic remain separate work. These results are additional evidence for the sequence calculations that appear in actual tests and for nearby boundary values. No separate CI job and no new qualification value in the metadata was added.

At the time of the extension on 2026-10-26, all 205 unit tests, the concrete comparison of the output of the 45 existing tests, the evidence checks of the 40 basic models and the 111 added cases, and the consistency checks of the README totals, generated tests, catalog, tests per clause, metadata and ledger succeeded.
