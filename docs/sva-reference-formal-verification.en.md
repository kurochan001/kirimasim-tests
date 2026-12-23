<a id="sva参照評価器とフォーマル検証"></a>

# SVA reference evaluator and formal verification

[English](sva-reference-formal-verification.en.md) / [日本語](sva-reference-formal-verification.md)

This work does two things: it **confirms the expected output of tests**, and it **confirms the calculation rules of the evaluator that is used for that**.

SVA is the part of SystemVerilog for writing rules such as "when a condition holds, respond at the next clock". Simulators do not support all of these rules, so a Python reference evaluator written from the standard supplements the checks. The formal verification described here compares that evaluator with a separately written model.

[Example 1](#実例1実際のテストから出力を読み解く) calculates an output by hand, and [Example 2](#実例2同じ規則を決まった入力以外でも確かめる) shows how this connects to formal verification. The counts, the range of the proofs and the commands for rerunning everything follow after that.

<a id="実例1実際のテストから出力を読み解く"></a>

## Example 1: Reading the output of an actual test

The subject is [test_sequence_first_match.sv](../tests/ch16/test_sequence_first_match.sv) in this repository. First compare these two expressions.

```systemverilog
a ##[1:3] b
first_match(a ##[1:3] b)
```

|Notation|What this means in this example|
| --- | --- |
| tick |One point in time at which values are sampled on the rising edge of the clock. In this test, every 10 ns|
| `a`, `b` |The signal values sampled at that tick. Here 0 or 1|
| `a ##[1:3] b` |Matches if a is 1 at the starting tick and b is 1 one to three ticks later|
| `first_match(...)` |Keeps the match that ends first. If several matches end at that same earliest tick, it keeps all of them|

The first four ticks of this test have the following inputs. **First look only at the one evaluation that starts at 5 ns.** In the actual test, a new evaluation also starts at every later rising edge.

|Signal or calculation| tick 0: 5 ns | tick 1: 15 ns | tick 2: 25 ns | tick 3: 35 ns |
| --- | --- | --- | --- | --- |
| a | **1** | 0 | 0 | 0 |
| b | 0 | **1** | **1** | **1** |
|c (used later)| 0 | 0 | 0 | **1** |
| `a ##[1:3] b` |Start|Match|Match|Match|
| `first_match(a ##[1:3] b)` |Start|**Match is kept**|Not kept|Not kept|

`a ##[1:3] b` matches three times, at 15, 25 and 35 ns. With `first_match`, only the match at 15 ns remains. "Match" means that the values from the start up to that point satisfied the expression.

<a id="後ろに条件を付けると何が変わるか"></a>

### What changes when a condition follows?

The same test also has expressions with `##1 c` at the end. This adds the condition "c is 1 one tick after the match".

```mermaid
flowchart LR
    Start["5ns: a is 1"] --> Plain["Normal: retain candidate matches<br/>at 15, 25, and 35ns"]
    Start --> First["first_match:<br/>retain only 15ns"]
    Plain --> PlainEnd["Match at 25ns → c is 1 at 35ns<br/>The whole sequence matches at 35ns"]
    First --> FirstEnd["Match at 15ns → c is 0 at 25ns<br/>The whole sequence does not match"]
```

`first_match` does not look at the later c and choose again. **It first selects the first match, and only then is the additional condition checked.** This is why the two expressions give different results.

<a id="実際の期待出力と照合する"></a>

### Compare against the actual expected output

The whole test has 15 ticks, and its [expected output](../tests/ch16/test_sequence_first_match.expected) is the following five lines. The numbers of a line are the times (in ns) at which `cover sequence` matched and recorded the time in a queue for display.

```text
a ##[1:3] b: 15 25 35 75 115
first_match(a ##[1:3] b): 15 75 115
(a ##[1:3] b) ##1 c: 35 125
first_match(a ##[1:3] b) ##1 c: 125
first_match of the or: 15 75 75 115
```

The first four lines contain the results calculated by hand above. The `75 75` of the last line also has a meaning: two paths matched at the same time, so the time is recorded twice. The next example uses this.

The following command can be run from the root of the repository. It uses only the Python standard library and saved inputs, so neither a simulator nor Yosys is needed.

```sh
python3 tools/sva_reference/check.py tests/ch16/test_sequence_first_match.sv
```

```text
MATCH test_sequence_first_match: 15 ticks, 15 actions
1 generated; 1 matched; 0 mismatched
```

Here, `MATCH` means that the five output lines calculated by the reference evaluator equal `.expected`. The "15 actions" are the total number of times in the five lines. This does not say that any particular simulator executed this SVA correctly.

<a id="実例2同じ規則を決まった入力以外でも確かめる"></a>

## Example 2: Checking the same rule for inputs other than the fixed ones

Example 1 confirmed the test for **its own fixed input of 15 ticks**. The next step leaves the input open and looks for disagreements in the same calculation rules.

The subject is the expression behind the last output line of the same test. In the basic formal set it is registered as `first_match_tie`.

```systemverilog
first_match((a ##[1:2] b) or (a ##2 c))
```

This `or` combines the matches of two sequences. In the actual test, the evaluation that starts at 55 ns goes as follows.

|Signal or calculation|55 ns: start|65 ns: one tick later|75 ns: two ticks later|
| --- | --- | --- | --- |
| a | **1** | 0 | 0 |
| b | 0 | **0** | **1** |
| c | 0 | 0 | **1** |
|Left side `a ##[1:2] b`|Start|No match, because b is 0|**Match**|
|Right side `a ##2 c`|Start|Waiting|**Match**|

Both first matches end at 75 ns. So even with `first_match` the **number of matches is 2**, which gives the `75 75` of the expected output.

<a id="フォーマル検証では何を比較するか"></a>

### What does formal verification compare?

```mermaid
flowchart TD
    Input["a, b, c: each may be 0 or 1 at every tick<br/>The input example above is one possibility"] --> A["A: convert the Python evaluator's<br/>computation into a verification circuit"]
    Input --> B["B: RTL written separately from the clauses<br/>Count simultaneous completions as 2 matches"]
    A --> Compare["Compare match counts at every step<br/>assert(actual_count == reference_count)"]
    B --> Compare
    Compare --> Search["Is there an input for which the counts differ?"]
    Search --> BMC["BMC: search for counterexamples<br/>up to the configured depth"]
    Search --> PDR["PDR: prove this model<br/>without an upper bound on input length"]
```

`assert(...)` is a condition that must always hold during verification. Here the condition is "A and B have the same number of matches". **Yosys does not run the original SystemVerilog test; models of the calculation of the extracted sequence are compared.**

The conversion for A is in [formal.py](../tools/sva_reference/formal.py), and the calculation rules of B are in [formal_cases.py](../tools/sva_reference/formal_cases.py).

<a id="正しいモデルとわざと間違えたモデルの結果を読む"></a>

### Read the results of the correct model and the intentionally wrong model

Before interpreting PASS/FAIL, read [the different scope of BMC, PDR and cover](faq.en.md#q21-do-bmc-and-pdr-pass-mean-the-same-thing) and [terminology](glossary.en.md#6-formal-verification).

With the mistaken rule "matches at the same tick count as one", this example gives a difference of 2 versus 1. The basic set also puts this mistake into the comparison model B, to confirm that the check does not miss it.

The four jobs concerned have these results in the [saved results](../tools/sva_reference/fixtures/formal_symbolic_results.json). A rerun prints lines with the same names in its log.

|Job|Saved result|How to read it|
| --- | --- | --- |
| `first_match_tie_bmc` |PASS (expected PASS)|Up to BMC depth 8, the correct A and B have the same number of matches|
| `first_match_tie_prove` |PASS (expected PASS)|For this fixed sequence model, it is proved that the results agree with no limit on the length of the input|
| `first_match_tie_cover` |PASS (expected PASS)|An input with two or more matches was actually reached|
| `first_match_tie_mutant_bmc` |FAIL (expected FAIL)|The difference from the deliberately wrong B was found as a counterexample|

BMC depth 8 is the number of steps set for this verification model. It is unrelated to the 15 ticks of the whole test in Example 1. A successful PDR does not mean "checked for 8 steps only".

**A FAIL of an ordinary model must be investigated. A `mutant` check contains a deliberate mistake, so its FAIL is the planned detection.** A successful `cover` alone does not prove that A and B agree.

A counterexample is a specific input for which the two results differ. In the [VCD saved for this negative case](../tools/sva_reference/fixtures/formal_counterexamples/first_match_tie_mutant_bmc.vcd), the state after three samples (`age=3`) has `actual_count=2` and `reference_count=1`. The input chosen by the solver is not the input of the actual test, but it creates the same situation, in which two matches end at the earliest tick. The times in the VCD are verification steps and do not correspond to the 75 ns of the actual test.

What this check shows is that **two implementations calculate the same result for the selected expression**. It does not prove that a simulator as a whole, or every SVA expression, is correct.

<a id="取り組み全体と検証件数"></a>

## Overview of the work and the number of checks

Example 1 belongs to "Confirming test output" in the table below, and Example 2 to "Formal verification of the evaluator: basic set". The results as of 2026-10-26 were as follows.

This table records the runs of 2026-10-26. On 2026-10-29, all 267 cases of the current catalog were rerun: 267 BMC, 44 PDR and 267 cover jobs succeeded, and the five deliberate mistakes produced counterexamples. In total, the 583 jobs gave 578 PASS and 5 FAIL, as expected. The 228 jobs of the separate boundary-value set were rerun as well, with 225 PASS and 3 FAIL. The saved JSON and counterexample VCDs of both sets were updated, and `--check-results` succeeds for the current sources. The 40 models of the old basic set are part of the current 267 cases; the breakdown of the 40 models below describes the initial set. To run the current catalog and check the consistency of the evidence, see [Rerun](#再実行).

|Check|Question|Input and comparison|Result|
| --- | --- | --- | --- |
|Confirming test output|Does the expected output of this test agree with the result calculated from the standard?|Evaluate the fixed input of an existing test and compare with its expected output|**45 tests match**|
|Formal verification of the evaluator: basic set|Do the calculation rules for sequences, properties and sampled value functions agree with a separately written model of the clauses?|Compare the two models for the selected expressions and input ranges|**BMC succeeds for 40 models**; the PDR proof also succeeds for 22 of them|
|Formal verification of the evaluator: boundary values|Does the calculation of sequences also agree at the ends of the ranges of delays and repetitions?|Compare sequence models with varied numeric parameters, and map them to subexpressions of actual tests|**BMC and PDR succeed for all 111 cases**, which correspond to 127 subexpressions in 91 directives of 28 tests|

**45 is a number of tests; 40 and 111 are the numbers of models in each set. Do not add models to tests, and do not add the two sets as if they did not overlap.**

A sampled value is called a "sample". A "sequence" is a pattern of signal changes such as `a ##[1:3] b`, and a "property" is a rule to be met for such patterns. For example, `a |=> b` is a property that requires b at the next tick after a holds.

<a id="仕組みを図で見る"></a>

## The mechanism in diagrams

<a id="1-決まった入力からテストの出力を計算する"></a>

### 1. Compute the output of a test from its fixed input

```mermaid
flowchart TD
    Input["Test inputs"] --> Python["Python<br/>reference evaluator"]
    Python --> Actual["Evaluator output"]
    Actual --> Compare["Compare outputs"]
    Expected["Existing expected output"] --> Compare
    Compare --> Result["Matches on 45 tests"]
```

From Clause 16 and Annex F of IEEE 1800-2023, the [reference evaluator](../tools/sva_reference/README.md) calculates when a sequence matches, when a property succeeds or fails, and so on. The expected output is used only for the comparison, after the calculation is finished.

This covers 10 tests of M2, 28 of M3 and 7 of M4. Two mistakes found in M3, in an expected output and in a description, were corrected after the user approved it.

<a id="2-評価器の計算規則を別の実装と照合する"></a>

### 2. Compare the evaluator's rules with a separate implementation

```mermaid
flowchart TD
    Standard["IEEE standard clauses"] --> Python["Python<br/>reference evaluator"]
    Standard --> Reference["Separately written<br/>RTL model B"]
    Python --> Export["Evaluator computation<br/>Verification circuit A"]
    Inputs["Arbitrary inputs<br/>within the covered scope"] --> Export
    Inputs --> Reference
    Export --> Check["Yosys<br/>SymbiYosys<br/>Compare A and B"]
    Reference --> Check
    Check --> Outcome["An input that produces a difference<br/>is presented as a counterexample"]
```

RTL here means "a model that describes the states and steps of the calculation as a circuit". Yosys reads the circuits for verification, and SymbiYosys compares them with a solver.

For example, it examines what happens when an input is 0, when it is 1 and when the order changes, without limiting itself to a particular test stimulus. An input for which the two models give different results is called a **counterexample**. BMC limits the range to be searched. PDR proves the property for these sequence models without a limit on the length of the input.

The earlier formal pilot with 10 tests was model checking with fixed inputs. In this extension the inputs are free variables, and no `assume` restricts them to particular stimuli.

<a id="結果の見方"></a>

## How to read the results

In the table below, the basic set is the 40 models of 2026-10-26. The results of the current catalog of 2026-10-29 are the 267 cases and 583 jobs given above. The numbers of the boundary-value set did not change in the rerun.

|Check|What it confirms|Basic set|Boundary values|
| --- | --- | --- | --- |
|BMC: bounded model checking|Is there no input within the chosen length for which the results differ?|**Succeeded for 40 models**|**Succeeded for 111 cases**|
|PDR: proof with no bound on input length|Do the results of the sequence model agree for inputs of any length?|**Succeeded for 22 of these 40 models**|**Succeeded for all 111 cases**|
|cover: reachability check|Can the situation of interest, such as two sequences ending together, really occur?|**Witnesses for 4 cases**|**Witnesses for 3 cases**|
|Check with a deliberate mistake|Is a wrong model rejected with a counterexample?|**Counterexamples for all 5 kinds**|**Counterexamples for all 3 cases**|

The initial basic set has 40 BMC, 22 PDR and 4 cover jobs and 5 jobs that detect mistakes, **71 jobs** in total. 66 gave the expected PASS and 5 the expected FAIL. One further job confirmed that the first_match mistake also gives a counterexample under PDR; it was rerun on 2026-10-29 and its saved result was updated.

The boundary-value set has 111 BMC and 111 PDR jobs, 3 cover jobs and 3 jobs that detect mistakes, **228 jobs** in total. 225 gave the expected PASS and 3 the expected FAIL.

FAIL here is the planned result that **a deliberate mistake was detected**. It does not mean that a new error was found in the current evaluator. UNKNOWN, TIMEOUT and ERROR are not counted as success.

<a id="40モデルで何を比べたか"></a>

## What did the 40 models compare?

|Subject|Models|Range of the input|Results compared|
| --- | ---: | --- | --- |
|Sequences| 22 |Signal sequences of 0 and 1. No limit on the input length with PDR|Number of matches at each point. Matches that coincide are counted separately|
|Properties| 16 |0/1 inputs over 1 to 3 samples|State (success, failure, vacuous pass, pending and so on) and the tick at which it becomes final|
|6 sampled value functions| 1 |Previous and current value of a 2-bit 4-state vector, all 256 pairs|Current sample, past value, rise and fall, change of the value|
|Gated past values| 1 |2-bit 0/1 input and a 1-bit gate over 4 samples, all 4,096 combinations|Values one and two cycles back, ordinary and gated|

The sequences include empty matches, concatenation, repetition, goto and nonconsecutive repetition, and/or/intersect, first_match, throughout and within. The properties include implication and followed-by, the alignment of an empty antecedent, the four forms of until, and the difference between strong and weak at the end of the trace.

The sampled value functions are `$sampled`, `$past`, `$rose`, `$fell`, `$stable` and `$changed`. "4-state" means 0, 1, the unknown value x and high impedance z. "Gated" means that only ticks at which the gate holds count as history. In the gated model, the default value of the declaration is fixed to 2-bit 1.

Internally, the evaluation of a sequence is converted to a finite state machine, and the evaluation of properties and functions on finite inputs to a table of the results for all combinations. The expression, widths and delay ranges are fixed for each model; this does not prove every SVA expression.

<a id="111ケースへの拡張で何が増えたか"></a>

## What did the extension to 111 cases add?

The check was extended from one representative example to varied combinations of delays and repetition counts. For example, `a ##[low:high] b` is checked for all 10 combinations with 0 ≤ low ≤ high ≤ 3. This includes the ends of the ranges: a delay of 0, equal lower and upper limits, and repetitions that contain an empty match.

Besides the `a ##[1:3] b` of Example 1, nearby values are used as follows. The expression of each row is checked with free 0/1 inputs. The same 10 combinations are also checked with `first_match`.

| low |Expressions checked|Count|Boundaries included|
| --- | --- | ---: | --- |
| 0 | `a ##[0:0] b`, `a ##[0:1] b`, `a ##[0:2] b`, `a ##[0:3] b` | 4 |Also a and b holding at the same tick|
| 1 | `a ##[1:1] b`, `a ##[1:2] b`, `a ##[1:3] b` | 3 |Only one tick later, and several possible ends|
| 2 | `a ##[2:2] b`, `a ##[2:3] b` | 2 |With a lower limit of 2, is an earlier b not counted?|
| 3 | `a ##[3:3] b` | 1 |Equal limits: only three ticks later is examined|

The "10 combinations" are **a number of expressions**, not 10 inputs tried on one expression. The [breakdown of the 111 cases](sva-formal-expansion-20261026.en.md#何を広げたか) also lists the values that were varied for the other operators.

In addition, the 188 directives of 38 tests of M2 and M3 were examined, and **127 sequence subexpressions in 91 directives of 28 tests** were mapped to verification models. Of the 111 cases, 24 correspond to subexpressions of actual tests; the other 87 are additional variants for nearby boundary values. The 97 directives that were not mapped are recorded too.

What was confirmed here is **how the matches of a sequence are counted after the input conditions have been judged as 0 or 1**. The result of a whole assertion, the types, 4-state operations and sampling of the judged expressions, `disable iff` and the execution of displays are not proved. The [details of the extension](sva-formal-expansion-20261026.en.md) list the counts for each operator, examples of the mapping, the evidence and the open points.

<a id="反例の具体例終わりのtickを一つ数え忘れる"></a>

## A concrete counterexample: the last tick is not counted

`within` means that the inner sequence matches inside the range of the outer sequence. In the following example, both end at tick 3.

|Matching interval| tick 0 | tick 1 | tick 2 | tick 3 |
| --- | --- | --- | --- | --- |
|Outer `a ##3 b`|a is 1: start|Continues|Continues|b is 1: end|
|Inner `x ##1 x`| — | — |x is 1: start|x is 1: end|

In the standard, **an inner sequence that ends at the same tick as the outer one also counts as a match inside the range**. An implementation with the mistaken rule "the inner sequence must end before the outer one" gives a different number of matches in this example. Formal verification can present an input that causes this difference as a counterexample.

Here too, a model that excludes a match at the right end gave a counterexample. The other mistakes detected are: merging sequences that end together, delaying an empty match by one tick, treating followed-by with an unmatched antecedent as a vacuous pass, and entering the current value into the gated history too early.

The results and counterexamples are in the [technical report](../tools/sva_reference/FORMAL_REVIEW.md), the [result JSON](../tools/sva_reference/fixtures/formal_symbolic_results.json), the [additional negative case for PDR](../tools/sva_reference/fixtures/formal_pdr_negative.json) and the [index of the counterexample VCDs](../tools/sva_reference/fixtures/formal_counterexamples/index.json). A VCD is a waveform file that stores signal values and times.

<a id="証明範囲の読み方"></a>

## Reading proof ranges

What was confirmed is that **the evaluator and a separate model of the clauses give the same results for the selected expressions and widths and a single clock**. It has the following boundaries.

- The inputs of sequences and properties are 2-state. Only the 4-state model of the sampled value functions handles x and z explicitly.
- The 16 property models and the 2 function models are checks on finite inputs. They do not prove properties over unbounded time in general.
- Several clocks, general scheduling of event regions, the queues of procedural assertions, arbitrary types, arithmetic and user functions, and VPI are outside this scope.

The RTL used for the comparison is also a model that an AI wrote from the standard. Agreement with a separate implementation is additional support, not a claim that every exception in the interpretation of the standard is covered. Yosys reads the verification circuits of the diagram; it does not process the original SVA syntax, which it does not support.

<details>
<summary>Technical note: the BMC depth and the number of samples are different</summary>

The BMC depth of sequences is 8 steps for finite patterns. It is 16 steps for the 5 patterns of the basic set with unbounded repetition and similar forms, and for the 12 goto and nonconsecutive cases of the additional set. This depth does not limit the input length of the PDR proofs of sequences. The numeric parameters are fixed in each model.

The property and function models with finite input are checked by expanding the whole sequence of samples into combinational logic. The SBY depth 2 in the result JSON is the number of solver steps; it does not mean that the input has only 2 samples. The number of samples is the `semantic_ticks` of each model.

</details>

<a id="再実行"></a>

## Rerun

<a id="準備"></a>

### Preparation

Run the commands from the root of the repository. The Python code uses only the standard library. The formal checks need the OSS CAD Suite with SBY, Yosys, Yices and ABC.

These results were obtained with OSS CAD Suite 20260816, Yosys 0.68+71, SBY 0.68, Yices 2.7.0 and ABC 1.01.

Set `SBY_BIN` to the `sby` executable of the suite and `FORMAL_RUN_DIR` to a new or empty output directory. The PATH of the tools is set only for the child processes, so the usual choice of simulators does not change.

<a id="現在のカタログを実行する"></a>

### Run the current catalog

Without `--case`, the whole current catalog is run. As of 2026-10-29 it has 267 cases and 583 jobs (267 BMC, 44 PDR, 267 cover and 5 deliberate mistakes). This differs from the 40 models and 71 jobs of the old set above. The suite has 272 formal tests, and each of them names a different case (the duplicate test that also named the case `fusion` was removed on 2026-11-11).

```sh
python3 tools/sva_reference/formal.py --sby "$SBY_BIN" \
  --timeout 300 --output-dir "$FORMAL_RUN_DIR"
```

The outputs are the generated RTL, the SBY settings, the logs, the VCDs of counterexamples and witnesses, and `results.json`. Existing results are not overwritten. The one additional negative case for PDR is not part of this default run.

For a rerun of the whole catalog, set the time limit of each job to 300 seconds. On 2026-10-29, `f43_push_nonoverlap_bmc` ended in TIMEOUT with the default of 30 seconds and passed in about 35 seconds with a longer limit. Do not treat a timeout as success, and run all jobs with the same limit of 300 seconds. The boundary-value set keeps the limit of 30 seconds.

<a id="境界値の拡張228ジョブを実行する"></a>

### Run the 228 boundary-expansion jobs

Set `SWEEP_RUN_DIR` to a new or empty output directory as well.

```sh
python3 tools/sva_formal_sweep.py --sby "$SBY_BIN" \
  --output-dir "$SWEEP_RUN_DIR"
```

This command runs BMC and PDR for each of the 111 cases, the cover jobs and the detection of mistakes, and also records the mapping to actual tests.

<a id="実例2だけを再実行する"></a>

### Rerun only example 2

Set `FORMAL_EXAMPLE_DIR` to a new or empty output directory. This runs the four jobs registered for this case: BMC, PDR, cover and the deliberate mistake.

```sh
python3 tools/sva_reference/formal.py --sby "$SBY_BIN" \
  --case first_match_tie --output-dir "$FORMAL_EXAMPLE_DIR"
```

The four expected log lines are as follows. They correspond to the result table above, including the FAIL at the end.

```text
first_match_tie_bmc: PASS (expected PASS)
first_match_tie_prove: PASS (expected PASS)
first_match_tie_cover: PASS (expected PASS)
first_match_tie_mutant_bmc: FAIL (expected FAIL)
```

The totals at the end are `{"ok": true, "counts": {"PASS": 3, "FAIL": 1}}`. To add other cases, add for example `--case gated_past`.

<a id="ツールを動かさず現在のカタログの生成rtlだけを見る"></a>

### View only the generated RTL of the current catalog, without running the tools

Set `FORMAL_RTL_DIR` to a new or empty directory as well.

```sh
python3 tools/sva_reference/formal.py --emit-only --output-dir "$FORMAL_RTL_DIR"
```

<a id="保存済み結果と現在のソースの対応を確かめる"></a>

### Check that the saved results match the current sources

This checks the `results.json` of a rerun. The check succeeds if the results correspond to the current sources and contain every required job.

The following commands do not rerun the solver. They check the hashes of the sources and that all required jobs are present.

```sh
python3 tools/sva_reference/formal.py \
  --check-results "$FORMAL_RUN_DIR/results.json"

python3 tools/sva_formal_sweep.py \
  --check-results "$SWEEP_RUN_DIR/results.json"

# Check the evidence saved in the repository.
python3 tools/sva_reference/formal.py \
  --check-results tools/sva_reference/fixtures/formal_symbolic_results.json
python3 tools/sva_formal_sweep.py \
  --check-results tools/sva_reference/fixtures/formal_expanded_results.json
```

For the basic set, the check detects changes of the Python sources in `tools/sva_reference/`. For the additional set, it also checks the code of the extension, the mapped tests and the hashes of the models and settings. Compare the results of a rerun with the old ones before updating the evidence. If an expected output does not match, examine the model, the inputs, the encoding and the end of the finite trace, and decide from the clauses. To correct an existing expected output or description, get approval and follow the [update procedure of the ledger](../coverage/README.en.md).

<a id="メタデータci網羅率との関係"></a>

## Relationship to metadata, CI and coverage

The basic set and the boundary-value set of 2026-10-26 did not change any `:oracle:` value. Agreement with the reference evaluator is not automatically counted as success of a simulator.

Since then, tests with `:type: formal` and `:formal_case:` have been registered in the suite (272 now), and the SymbiYosys results saved by `tools/run_sby.py` count as confirmed execution in the requirement ledger. This evidence is separate from matching simulator output. The runners of Icarus, Verilator, kirimasim, Lyra and Ghost skip formal tests even when they are named explicitly. See the [commands](../README.md#symbiyosys) and the [selection rules](runner-selection-20261028.en.md). There is no separate CI job for formal verification; Check runs unit tests that need no external solver and checks the consistency of the ledger.

In addition to the 10 regression checks of the basic set, 12 were added for the boundary values and the mapping to actual tests. They do not run external formal tools. They check the generation, the freedom of the inputs, the negative cases, the judgment of results, the consistency of the evidence and so on. At the time of the extension on 2026-10-26, all 205 unit tests, the comparison of the output of the 45 existing tests, the evidence checks of both sets and the existing consistency checks succeeded.

The recheck of 2026-10-29 passed all 263 unit tests and the output comparison of the 45 existing tests (10 of M2, 28 of M3 and 7 of M4). Apart from those 28 matches, the scan of all of M3 classifies `test_ch16_sim_prop_inherited_eventually.sv` and `test_dollar_cycle_delay_and_actual.sv` as `in_scope_unhandled` and exits with code 2. The execution of these two tests is not confirmed by this result.

An offline recheck on 2026-11-21 still matched the output comparisons for the 45 existing tests, and both saved result sets passed `--check-results` against the current sources (no solver was rerun). The whole scan of M3 classifies 15 tests as `in_scope_unhandled` and exits with code 2: 13 of the `gen/ch16/test_gen_cross_gendisable_*` tests added on 2026-11-02, `test_ch16_sim_prop_inherited_always.sv` and `test_dollar_cycle_delay_and_actual.sv`. The 129 unit tests of the SVA reference evaluator and the formal checks, and all 1,667 repository unit tests, passed as well.

<a id="m4-checker-cross-scope-2026-11-03"></a>

<a id="m4の対象範囲とcheckerクロス2026-11-03"></a>

## M4 scope and checker crosses (2026-11-03)

M4 covers individually audited single-clock static inputs and report protocols.
The two new spec-only `checker_assertion_sampling@1` cases use checker input substitution/output arguments and two clocks at ticks 8/12.
The existing adapter's scope is retained; source hashes, deferral reasons and separate verification evidence are registered in
[`m4_deferred.json`](../tools/sva_reference/fixtures/m4_deferred.json).
Changed inputs fail the hash check and return to unhandled until re-audited.

At the checker addition, the [M4 comparison](../coverage/interaction-qualification/checksample-m4.json), using validated existing input traces, records seven matches, 44 explicit deferrals and zero unhandled cases.
This is not a new simulator execution. The previous 42 deferrals and seven audited inputs are retained; the two checker cases are not added to matches.
A separate cross-specific model independently checks all 1,296 rows and runs five controls, seven injected faults and two known-difference replays on fixed Verilator.
That does not extend M4 support. See [cross design and execution scope](interaction-verification.en.md#checker-assertion-sampling).

<a id="m4-program-cross-scope-2026-11-03"></a>

<a id="m4の対象範囲とprogramクロス2026-11-03"></a>

## M4 scope and program crosses (2026-11-03)

Nine spec-only `program_assertion_attempts@1` cases need separate auditing of program port/output binding,
two clocks, pending next-cycle attempts and commutative sampled-value sums reported at a later tick.
The existing M4 evaluator and audited scope are retained.
[`m4_deferred.json`](../tools/sva_reference/fixtures/m4_deferred.json) adds nine explicit source-hashed deferrals;
all preceding 44 entries remain unchanged. Source changes return to unhandled until re-audited.

At the program addition, the [comparison](../coverage/interaction-qualification/progassert-m4.json), using validated existing input traces,
records seven matches, 53 deferrals and zero unhandled cases. This is not a new simulator execution or nine new matches.
Later, three tests that observe the scheduling regions (two of them through PLI callbacks) and one test that calls `$past` and `$rose` in a procedure were deferred as well. On 2026-11-21, `check.py --sampled` records seven matches, 57 deferrals and zero unhandled cases.
Separate cross-specific interpretation checks all 648 rows; six original controls, seven actual SV faults and two known-difference
replays remain separate from M4 support. See [design and runtime limits](interaction-verification.en.md#program-assertion-attempts).
