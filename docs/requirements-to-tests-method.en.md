<a id="ieee-1800-2023のpdfから要求を抽出しテストで検証する手順"></a>

# Extracting requirements from the PDF of IEEE 1800-2023 and verifying them with tests

[English](requirements-to-tests-method.en.md) / [日本語](requirements-to-tests-method.md)

This document describes the procedure that starts from the PDF of the standard, builds a requirement ledger, adds verification by matching existing tests and writing new ones, and measures the coverage. It records the method used from 2026-10-22 to 24 (extraction of all requirements, matching and new tests that raised the coverage from 20% to 52.2%, and the review of the ledger) so that someone else can reproduce the results. The work is still in progress; what is unfinished is listed under [Known limits and unfinished work](#12-known-limits-and-unfinished-work).

Related documents: [Results of requirement extraction](requirement-extraction.en.md) / [Record of interpretations and re-examinations](requirement-extraction-notes.en.md) / [Measurement rules and update procedure](../coverage/README.en.md) / [Test format](../README.md#test-format) / [Generalization to semiconductor specifications](spec-to-verification-method.en.md) / [SVA reference evaluator and formal verification](sva-reference-formal-verification.en.md)

<a id="1-前提と原則"></a>

## 1. Premises and principles

- **Do not reproduce the text of the standard.** Keep the PDF and the extracted text outside the repository. In the ledger, tests and comments, write requirements in your own words and cite the clause number and the source block ID. Facts that are the interface itself, such as the names and values of header constants and the reserved words, may be used.
- **Decide the expected value from the standard first.** Do not copy simulator output into the expected value. Simulators are used only to confirm the expected value and to record `:oracle:`.
- **Separate authors from reviewers.** A reviewer other than the author checks proposed mappings and new tests for counterexamples in the standard and for oversights. Only those that pass go into the ledger. Reject anything uncertain.
- **A review by an AI is not approval by a person.** Always say so in the `reviewer` field of the ledger and in the documents.
- **Prefer correct totals to preserving a number.** Withdraw a mapping that turns out to be wrong, and rewrite the baseline with a reason.

<a id="2-全体の流れ"></a>

## 2. Overall flow

![Index the source and extract the requirements (A–B). Review the ledger (C), then match existing tests (D), write new tests (E) or generate table cases (E′). Independently review the mappings (F), then integrate, measure and record the results (G).](diagrams/requirements-flow.en.svg)

The products of each stage are the ledgers in `coverage/` and the documents in `docs/`. They are checked together when they are integrated in stage G.
The source index records locations and hashes. The extracted requirements and source audit are stored in `coverage/behaviors.json` and `coverage/requirement-audit.json`.

<a id="3-準備"></a>

## 3. Preparation

<a id="31-資料"></a>

### 3.1 Source material

- Put the PDF of the standard and the text extracted with `pdftotext -layout` (`out/lrm_pdftotext_layout.txt`) in one source directory. The default location is `DEFAULT_SOURCE` in `tools/requirement_source.py`.
- The SHA-256 of the PDF and of the extracted text are pinned in `coverage/standard-sections.json` and `coverage/requirement-source-index.json`. Use `python3 tools/behavior_coverage.py --check --verify-source <source-dir>` to confirm that your copies are the same edition.

<a id="32-シミュレータ"></a>

### 3.2 Simulators

Use the same releases as the saved execution evidence. Results from another release are treated as a separate run.

|Simulator|Release|Purpose|
| --- | --- | --- |
| Icarus Verilog | 13.0 (the saved results show `Icarus Verilog version 13.0 (stable) (v13_0)` from 2026-11-07, and most earlier ones `(v13_0-dirty)`, built with the macOS change below) |First choice for confirmation. `iverilog@13.0`|
| Verilator | 5.052 (5.054 for tests added from 2026-11-14 until the pin moves) |When Icarus does not follow the standard or cannot compile the test. If the output matches with both seed 1 and seed 73, record `verilator@5.052` (`verilator@5.054` for a test checked with 5.054; see [the interim pin](simulator-differences.md#verilator-5054-interim))|

Build Icarus 13.0 from the `v13_0` tag. On macOS, two things are needed.

- Use the bison of Homebrew (`PATH=/opt/homebrew/opt/bison/bin:$PATH`).
- In `driver/main.c`, after `#include "ivl_alloc.h"`, add `#if defined(__APPLE__)` `#include <mach-o/dyld.h>` `#endif`.

The build finds its libraries relative to the executable, so it still works after it is moved. Select it with `run_icarus.py --iverilog-bin <dir>/bin`. Verilator builds faster with `OBJCACHE=ccache`.

<a id="33-リポジトリのツール"></a>

### 3.3 Repository tools

|Tool|Role|
| --- | --- |
| `tools/requirement_source.py --show <clause>` |Shows the text of a clause with its block IDs (the text is not written to the repository)|
| `tools/import_standard_sections.py` |Imports and checks the clause ledger|
| `tools/behavior_coverage.py` |Checks of the ledger, measurement, baseline, history and generated reports|
| `tools/requirement_audit.py` |Two-way comparison of the source audit and the ledger (called from `behavior_coverage`)|
| `tools/requirement_matching.py` |Ledger of the cited clauses, mappings and hold decisions of all tests (`coverage/test-matching/`)|
| `tools/run_icarus.py`, `tools/run_verilator.py` |Run and judge tests. With `--json`, they write results with the hashes of the inputs and of the runner|
| `tools/run_sby.py` |Checks the `:formal_case:` of `:type: formal` tests with SymbiYosys. The simulation runners skip these tests|
| `tools/new_test.py` |Template for a new test|
| `tools/lint_metadata.py` |Checks metadata and format|
| `tools/suite_stats.py`, `suite_catalog.py`, `coverage_depth.py` |Tables of the README, test catalog and depth of the citations|
| `tools/review_sample.py` |Draws tests without a fixed-release oracle at random per stratum, records a person's verdicts in `coverage/human-review.json` and bounds the error rate of each stratum ([human review of a sample](review-sample.en.md))|
| `tools/interpretation_splits.py` |The ledger of tests that follow one of two readings of the standard, `coverage/interpretation-splits.json`, and its report ([tests with contested readings](interpretation-splits.en.md))|
| `tools/sv2023_features.py` |The ledger of the features added by 1800-2023 and the tests that use them, `coverage/sv2023-features.json`, and its report ([tests of the features added by 1800-2023](sv2023-features.en.md))|
| `tools/metamorphic.py` |Compares the normalized outputs of one simulator before and after a transform that keeps the meaning; no expected output is used ([metamorphic checks](metamorphic.en.md))|
| `generators/` |Generated tests that cover requirements given in tables|

<a id="34-照合キットtoolsmatching_kit"></a>

### 3.4 Matching kit (`tools/matching_kit/`)

These helper scripts mechanize the acceptance of proposed mappings, the verdicts of the reviewers and the integration. The [README of the kit](../tools/matching_kit/README.md) explains how to use them. Proposals, verdicts and notes are kept as append-only JSONL in a working directory outside the repository. Only `merge.py` changes the repository.

|Script|Role|
| --- | --- |
| `partition.py` |Divides the unmapped requirements into one file per range without splitting a clause. Requirements with tests that cite them go to `p..` (match these first). Requirements without candidates go to `g..` / `a..` / `h..` (search the existing tests further and write new ones if needed). The absence of a candidate alone does not mean that no existing test covers the requirement.|
| `propose.py` |`req` (requirement, sources, candidate tests, existing holds), `test` (header, input files and links of a test), `scope` (progress in a range), `add` / `group` / `hold` (append a proposed mapping), `verdict` / `testverdict` (verdicts of the reviewer). When a proposal is added, it is checked against the same conditions as in `behavior_coverage.validate()`: the clause is cited, a positive or standard-violation test matches the kind of the requirement, the anchors and the input files exist, and there is no existing hold, withdrawn pair (`withdrawn-20261023.json`) or prohibited test.|
| `merge.py` |Takes only the proposals whose latest verdict is `accept`, checks them again against the ledger just before the integration, and merges them into `behaviors.json` and `test-matching-reviews.json`. The input digest is calculated at that time. Proposals already merged are skipped. The name of the reviewer and the date are given as arguments.|
| `runsim.py` |Runs a test on Icarus 13.0 and Verilator 5.052 (seeds 1 and 73) and shows which ones match. While the pin moves to 5.054, give a 5.054 build with `--verilator` for new tests.|
| `workflows/*.js` |Scripts for the Workflow tool of Claude Code that run an author and a reviewer for each range (section 10). Their prompts contain the criteria for the decisions. No script passes `--verilator` to `runsim.py`, and the prompt of `gap.js` tells the writer to add `verilator@5.052` to new tests, so while the pin moves, apply the 5.054 rule of section 7.1 instead.|

`tools/test_matching_kit.py` verifies the main conditions of these checks in CI.

<a id="4-段階ab要求の抽出と出典監査"></a>

## 4. Stages A and B: Requirement extraction and source audit

The detailed rules are in [Results of requirement extraction](requirement-extraction.en.md) and [Measurement rules](../coverage/README.en.md). The main points are as follows.

1. **Source index**: for all 1,740 clauses, record the positions of the pages and lines in the PDF, the boundaries of the source blocks and the SHA-256 of each block (`requirement-source-index.json`, without the text).
2. **Clause ledger**: for each clause, record whether it is normative or informative, its state (`unreviewed` → `in_progress` → `complete` / `no_behavior`) and the review notes (`standard-sections.json`).
3. **Requirement rows** (`behaviors.json`): one row is one condition or one unit of observation.
   - Each row has `id`, `clause`, `kind` (`normal` / `error` / `boundary`), `modality`, `behavior`, `acceptance`, `source_note`, `source_spans` (clause and block IDs) and `checks`.
   - `checks: []` means unmapped.
4. **Source audit** (`requirement-audit.json`): classify every block as `requirements`, `heading`, `informative`, `example` or `reference`. For `requirements`, record which requirements the block corresponds to. This is compared with `source_spans` in both directions.
5. **Interpretation holds**: keep a statement that is inconsistent within the standard as a row with `interpretation_issue`, and set the clause to `in_progress`. No test can be mapped to such a row.
6. **Denominator**: all registered rows form the denominator of the provisional value. `denominator_review.state` stays `pending` until the denominator is approved after duplicates in meaning are merged and the holds are resolved (in this suite it became `approved` on 2026-10-28).

Rules for the extraction (learned from the review):

- **Write in an observable form.** That a word "is reserved" can be observed only by its rejection when it is used as an identifier. Write such a row as `kind: error` from the start.
- **Do not mix positive tests and standard-violation tests in one row.** Split "X is accepted and Y is rejected" into two rows, because the matching tools refuse to map a standard-violation test to a positive row.
- **Fix implementation-dependent assumptions in the acceptance criteria.** For example, the set of keywords without `begin_keywords` is implementation-dependent, so write the test inside a region that names the version.
- **Separate rules of use (obligations of the application) and the meaning of values from rows about header declarations.** Examples: "the member that corresponds to each value format", "users must not include it directly". Declarations belong in the declaration rows and rules of use in their own rows.
- **Do not add rows that repeat the meaning of existing rows.** They inflate the denominator and make it harder to approve a confirmed value.

<a id="5-段階c台帳の見直し"></a>

## 5. Stage C: Ledger review

<a id="51-観測可能な形への組み替え"></a>

### 5.1 Restating requirements in an observable form

Keep the requirement ID and `source_spans`, rewrite `kind`, `behavior` and `acceptance`, and append the date and reason of the change to `source_note`. Because the content of a requirement changes, rewrite the baseline with a reason.

```sh
python3 tools/behavior_coverage.py --write-baseline --update --require-source-reviewed \
  --history coverage/behavior-history --reason 'the specific reason'
```

This changes the SHA-256 of the denominator. When comparing percentages before and after the change, state the denominators.

<a id="52-解釈保留の解消"></a>

### 5.2 Resolving pending interpretations

The standard has no official list of errata, so decide by the following criteria.

- **Resolve**: there are decisive grounds inside the standard.
  - The spelling in the text differs from a normative header (Annexes I/K/M) or from the definition of an API, a syntax or a table, and the definitions are consistent.
  - An error in an expression can be corrected in only one way from the text or from other expressions that define the same concept.
- **Keep the hold**: normative statements really conflict, so that choosing one discards the other, or the grounds are only a guess.

On 2026-10-28, the denominator review resolved 19 outstanding questions covering 21 rows. For conflicting normative statements, the review recorded which interpretation it adopted and why. The review closed the interpretation holds then in the registry. These choices are project decisions. [Decisions and limits](denominator-review-20261028.en.md)

Procedure:

1. For each question, the analyst writes down the decision, its grounds (clause and block ID), the rewritten requirement and the review note of the clause.
2. Another reviewer looks for counterexamples in the standard and for oversights.
3. For the questions that were accepted, remove `interpretation_issue` from the rows and append the adopted interpretation to `source_note`.
4. If the clause has no other hold left, set it to `complete` in both `standard-sections.json` and `requirement-audit.json`.
5. For the questions still on hold, write what is missing for a decision in the [record of interpretations and re-examinations](requirement-extraction-notes.en.md).

Also confirm that a rewritten requirement does not newly mix positive and standard-violation cases (section 4).

<a id="6-段階d既存テストとの照合"></a>

## 6. Stage D: Matching with existing tests

<a id="61-候補と制約"></a>

### 6.1 Candidates and constraints

- Candidates are limited to tests that cite the clause of the requirement in `:lrm:` (a constraint of `behavior_coverage.validate()`).
- A requirement that demands the detection of a violation (`kind: error`) can only be mapped to standard-violation tests with `:should_fail_because:`.
- Rows on interpretation hold, pairs with an existing hold decision, withdrawn pairs and prohibited tests cannot be used.

<a id="62-対応を登録する基準"></a>

### 6.2 Criteria for registering mappings

1. Read the `behavior`, `acceptance` and `source_spans` of the requirement and the text, figures and tables of the clause.
2. Read the `.sv` of the test, the C helpers (`:vpi_c:` / `:dpi_c:`), the includes and the expected output.
3. Register the mapping only if the question "would the expected output change if this behavior were implemented wrongly?" can be answered with specific values, times, types and objects.
4. The following is not evidence for a whole requirement.
   - The cited clause, the test name, the description or the fact that an API was called, by themselves
   - A check only for non-NULL, a check that passes even if the value is always 0, or a comparison whose inputs only ever make it true
   - A check that assigns to another type, so that the original type is no longer visible
   - A check of only a count or type that does not look at which object it is
   - An observation that depends on an evaluation whose order the standard does not define (such as the order of function calls within one expression)
5. Do not register a test that observes only some of several independent conditions. If several tests together cover all conditions, use `check_groups` (AND inside a group, OR between groups).
6. In `checks`, record the test, a Japanese description of what is observed and how it distinguishes a wrong implementation, the date, the reviewer, the input digest and `evidence` (string anchors of the stimulus lines and the expected-output lines).

<a id="63-保留判断"></a>

### 6.3 Decisions to hold mappings

When the reason for not registering a mapping will help later work, record it in `test-matching-reviews.json`.

- The categories are `partial_observation` / `oracle_issue` / `citation_refinement` / `compound_requirement`.
- Start each description with a serial number (M01, M02, …).
- A test whose expected value contradicts the standard, or a positive test that contains syntax violating the standard, is `oracle_issue`. This work does not correct the test itself.

<a id="64-実績"></a>

### 6.4 Results

Matching alone covered only 8 to 35 requirements per range (about 6 to 15% of the unmapped requirements). The main reason is that no existing test stimulates the condition of the requirement in the first place. Check the existing tests first, and fill what is missing with new tests.

<a id="7-段階e新規テストの作成"></a>

## 7. Stage E: Creating new tests

<a id="71-共通の規則"></a>

### 7.1 Common rules

Follow the README sections "Test format", "Metadata", "How a test is judged", "Tests with C code", "Where the expected outputs come from" and "Contributing". The main points are as follows.

- Create a template with `tools/new_test.py chNN test_<content> --lrm "clause ..."`. The test goes into the directory of the chapter of the first cited clause. `:lrm:` must include the clause of every requirement that the test is mapped to.
- If simulators print the expected output in different formats, add `:expected_stdout_icarus:`, `:expected_stdout_verilator:`, `:expected_stdout_kirimasim:` or `:expected_stdout_lyra:`, and keep the common `:expected_stdout:`. The field for a simulator takes precedence. This is allowed only when the outputs differ in a format that the standard leaves to the tool, such as the spaces of `%p`, and both conform to the standard. Record both outputs from actual runs, and explain the difference in a comment of the test and in the work notes. If the standard does not define the order of execution, do not fix an order as the expected value of one simulator; observe a result that does not depend on the order. All referenced files with expected values are part of the input hash, so a change to any of them invalidates the execution evidence.
- One test verifies one requirement, or a few closely related ones, completely. Include contrasting cases so that the output changes with a wrong implementation (true and false, both sides of a boundary, both x and z for requirements about x/z). Print only values that the standard defines, and print the actual values.
- Write the expected value first and check it with `runsim`. If it does not match, first recheck your expected value against the standard. If the simulator is wrong, describe it in `docs/simulator-differences.md` and in a comment of the test (do not record unsupported syntax).
- How to set `:oracle:`:
  - If Icarus 13.0 matches, add `iverilog@13.0`.
  - If Verilator matches with both seed 1 and seed 73, add `verilator@5.052`. Tests added from 2026-11-14 until the pin moves to 5.054 are checked with 5.054 and get `verilator@5.054` ([the interim pin](simulator-differences.md#verilator-5054-interim)).
  - If neither matches, use only `spec`.
  - Do not record results of kirimasim, Lyra or Ghost in `:oracle:`. They are used for comparison, to add support for the expected values (they run in Nightly).
  - Set `:fourstate:` and `` `timescale `` to what the test really uses.
- Use standard-violation tests only for `kind: error` requirements. Include exactly one intended violation, and specify valid diagnostic positions and the required content of the diagnostic in `:expected_stderr_regex:`. If several positions are valid, allow all of them. Do not mistake an unsupported-syntax error for the detection of a violation.
- When the standard leaves the result of a prohibited input undefined and makes diagnosis optional, use an execution profile scoped to the requirement. Check the legal control output and confirm that execution reaches the operation with the prohibited input. Record any diagnostics and return values as observations.
- Do not start a comment line with the word "Verilator" (it causes BADVLTPRAGMA). Avoid tests that run for several seconds or more or that use a large amount of memory.

<a id="72-vpidpiのテスト"></a>

### 7.2 VPI and DPI tests

- Write the C code so that it compiles as both C and C++. Use `extern "C" {` and its closing `}` inside `#ifdef __cplusplus`, so that they apply only when it is compiled as C++ (Verilator compiles it as C++).
- Verilator cannot call system tasks registered with `vpi_register_systf`. Print output that should also work with Verilator from a callback such as `cbStartOfSimulation` or from `vlog_startup_routines`.
- Include only standard headers (`vpi_user.h`, `sv_vpi_user.h`, `svdpi.h`, and the C library).
- For an `:oracle: spec` test that runs on neither simulator, confirm that it compiles as both C and C++ against the standard headers of 1800-2023 (`vltstd`, included with Verilator).

<a id="73-ヘッダの規定を検証する技法"></a>

### 7.3 Techniques for verifying the rules for headers

These techniques were used for the requirements on constants and declarations in headers, such as those of Annexes I/K/L/M.

- **Constants**: enclose them in `#ifdef`, so that the output line is missing if a constant is not defined. Use the value as an `enum` initializer, so that compilation stops unless it is an integer constant expression. Also stop on values outside the range of int with `1 / (INT_MIN <= c && c <= INT_MAX)`, and then print the number.
- **Types and declarations**: compare the type of an unevaluated expression for an exact match with `SAME_TYPE(e, T)`. It uses `_Generic` in C, and `decltype` with a self-written `same<A,B>` template in C++ (`<type_traits>` cannot be used). Because functions are not linked, even the declaration of a function that the simulator does not implement can be checked.
- **Structures**: confirm the order of the fields by comparing their `offsetof`. Confirm that a type is a union by the equal `offsetof` of all members. Confirm a typedef name by the match of pointer types.
- **Guards**: define the guard macro and another type in the application first, and confirm that the header then omits its type definition (otherwise a duplicate definition stops the compilation). Including two headers in sequence is another way to confirm this. To check double inclusion, redefine a macro to another value, include the header again and confirm that the value is kept.
- **Values of macros**: `#if` treats an undefined name as 0, so also check `defined()`, or evaluate the value in a C constant expression and compare that. If the standard defines the expression itself, convert the result of the expansion to a string and compare it.
- **Self-check**: compile and run the tests natively against reference headers restored from the source in the standard, and confirm that they give the expected output.

<a id="74-表形式の要求は生成器で作る"></a>

### 7.4 Requirements in tables are covered with a generator

For requirements where one row is one cell of a table (reserved words, constants and so on), write a generator in `generators/`.

- Build the reference model from the tables of the standard. Check inside the generator that the tables agree with each other (for example, that the additions of all versions add up to Annex B).
- Write a standard-violation case as `Case(should_fail_because=...)`, and end its error line with "`// illegal`". `common.render` creates `:expected_stderr_regex:` from the number of that line.
- Record `:oracle:` in `generators/oracles.txt` from the results of a run, and rewrite the tests with `generate.py`. `record_oracles.py` adds or removes only the marks of the simulators you give it, for the tests in their results (since 2026-11-21).
- Changing a comment of a generator can change the numbers of error lines. Correct the anchors of the proposed mappings as well.

<a id="8-段階f独立レビュー"></a>

## 8. Stage F: Independent review

Reviewers do not take the author's explanation on trust. They read the text of the standard and the test themselves and look for counterexamples and oversights.

- **Verdict on a test** (`testverdict`): derive every line of the expected output from the standard yourself and compare. Also confirm conformance to the standard, determinism, metadata, lint, and that `:oracle:` agrees with the actual results. A test whose expected value cannot be derived from the standard is `defective`.
- **Verdict on a proposed mapping** (`verdict`): give `accept` only if the stimulus produces every condition of the requirement and the expected output distinguishes a wrong implementation. Give `reject` if the test is `defective` or if anything is uncertain.
- **Confirming detection by fault injection**: make one place of a correct header or input wrong at a time, and confirm that the output changes or the build stops (mutation testing).
- **Large numbers of mechanical proposals**: these may be judged together by a script, based on a comparison with values extracted independently (for example, a list taken from the tables of the PDF by another method).
- **Looking for the same defect elsewhere**: when a reviewer finds a certain kind of defect, all accepted work is inspected for it. On 2026-10-24, three tests were defective because of `input int`. The inspection that followed found the same form in one accepted test and seven existing tests.
- **Results**: in the 13 ranges of 2026-10-24, 30 of 624 new tests (about 5%) were defective, and 166 of 2,215 proposed mappings (about 7%) were rejected. Four of the 30 defects were a wrong expected value. The others were output of values that the standard does not define (7), designs that did not conform to the standard (7), error lines of standard-violation tests (6), metadata (5) and an unfinished test (1).

Holes found in the reviews so far (a checklist for avoiding the same kinds of mistakes from the start):

|Finding|Countermeasure|
| --- | --- |
|An `(int)` cast cannot distinguish a floating-point definition|Use the value as an `enum` initializer|
|A value outside the range of int is truncated and matches|Make the range check divide by 0|
|That a type is a union is not confirmed|Check that all members have the same `offsetof`|
|A guard is checked only for whether a definition exists|Define the guard first and confirm that the header omits the definition|
|`#if` treats an undefined name as 0|Use `defined()` as well, or evaluate it in a C constant expression|
|A check depends on undefined behavior (for example, a shift by 32 bits)|Do not register the mapping|
|Only part of a compound requirement is observed (only the z side, no shrinking case, only one direction)|Add the contrasting case or form an AND set|
|Only the number is checked, not which objects they are|Match the names and values of the objects|
|The result depends on the evaluation order inside one `$display`|Do not observe anything whose order the standard does not define|
|The `:expected_stderr_regex:` of a standard-violation test points to a legal line before or after the violation|Compare it with the “`// illegal`” line and confirm that a correct implementation reports the error on that line|
|A standard-violation test contains another violation besides the intended one (for example, a hierarchical reference to an item of an automatic task)|Use one violation, and confirm that the design without it has no error|
|An ANSI input port without a port kind uses a type that a net cannot have (a 2-state type such as `input int`, or a virtual interface)|Add `var`, as in `input var int` (23.2.2.3, 6.7.1)|
|An explanatory comment on the line of the violation is itself a violation (22.12 forbids a comment on the same line as `` `line ``)|Do not put a comment on a directive line|
|A test prints strengths or tri-state values but has `:fourstate: no`|A test with strength syntax has `:fourstate: yes`|
|A value that the standard does not define is printed, such as `$bits` of an unsized value, the order of events at the same time, or the iteration order and element names of VPI|Do not print it, or change it to a form that the standard defines|
|Deleting spaces from a macro expansion merges `< <` with `<<` and also hides an indirect alias definition.|Preserve token boundaries. A row requiring the definition itself needs the original replacement list; an expansion alone is incomplete evidence ([finite counterexample](../coverage/qualification/signed-macro-token-audit-20261120.json)).|

<a id="9-段階g統合計測記録"></a>

## 9. Stage G: Integration, measurement and recording

1. Remove `defective` tests and tests without a verdict, or move them outside the repository. The generated files are made from all of `tests/`, so do not regenerate them while unreviewed tests are in the working tree.
2. Run the lint on the remaining tests, and confirm in a trial run that `:oracle:` agrees with the actual results. Also use `coverage_depth.py --check --minimum-tests 2` to confirm that no new test is the only one that cites a clause: every cited clause needs at least two tests. If a clause is cited only as background, remove it from `:lrm:`.
3. Do the final run for the record, and save it as `coverage/results/<name>-<date>-icarus13.json`, `-verilator5.052-seed1.json` and `-verilator5.052-seed73.json` (the name includes the Verilator release; results up to 2026-10-31 use the form `-verilator-seed1.json`, and results run with 5.054 while the pin moves are named like `-verilator5.054-seed1.json`). Save results of kirimasim for comparison as `-kirimasim-<commit>.json`. Do not overwrite the results of a full run, and do not merge the results of partial runs into them.
4. Integrate the accepted proposals. Only unmapped requirements are accepted. The input digest is calculated at this time, so finish the tests first.

   ```sh
   python3 tools/matching_kit/merge.py <work>/proposals/<wave> \
     --reviewer '<model name> (AI); not an independent human review' --date YYYY-MM-DD
   ```

5. Update the generated files.

   ```sh
   python3 tools/behavior_coverage.py --update --require-source-reviewed --history coverage/behavior-history
   python3 tools/requirement_matching.py --update
   python3 tools/suite_stats.py --update
   python3 tools/suite_catalog.py --update
   python3 tools/coverage_depth.py --update
   python3 tools/interpretation_splits.py --update
   python3 tools/sv2023_features.py --update
   ```

   The report of `sv2023_features.py` reads the input digests of the tests in its ledger and the saved results in `coverage/results/`, so regenerate it also when tests or saved results change. The report of `interpretation_splits.py` is made from its ledger.

   If you corrected a test after the integration, do the following.
   - Rerun the corrected test and save the result under another name, such as `coverage/results/<name>-refinement-<date>-*.json`.
   - Recalculate `inputs_sha256` in the ledger from the new inputs.
   - This differs from the baseline, so record the reason with `behavior_coverage.py --update --require-source-reviewed --write-baseline --reason '<reason>'`.
   - Use `--history` only once, at the end of the work. Each use adds one entry to the history.

6. Update the documentation: the results report (new) and its link from the [history](history.md), the current figures in the README (the README holds current information only; dated progress goes to the history), the result file list in `coverage/README.md`, the cumulative findings documents, and `docs/simulator-differences.md`.
7. Commit after all checks pass. The readme job of Check (`.github/workflows/check.yml`) runs all of these except `--verify-source` and `git diff --check`.

   ```sh
   python3 -m unittest discover -s tools -p 'test_*.py'
   python3 tools/behavior_coverage.py --check --require-source-reviewed --verify-source <source-dir>
   python3 tools/requirement_matching.py --check
   python3 tools/review_sample.py check
   python3 tools/interpretation_splits.py --check
   python3 tools/sv2023_features.py --check
   python3 tools/suite_stats.py --check
   python3 tools/suite_catalog.py --check
   python3 tools/coverage_depth.py --check --minimum-tests 2
   python3 generators/generate.py --check
   python3 tools/generator_catalog.py --check
   python3 tools/interaction_coverage.py --check
   python3 tools/chapter_cross_matrix.py --check
   python3 tools/chapter_cross_triage.py --check
   python3 tools/combination_gaps.py --check
   python3 tools/documentation_languages.py --check
   python3 tools/lint_metadata.py
   git diff --check
   ```

8. After the push, confirm in the first Nightly (or a manual run) that the jobs of all simulators (for Lyra: `lyra-build`, the four `lyra-shards` and the merging `lyra`) ran to the end, because a new test can make a simulator run away. On 2026-10-24, Verilator recursed without end on a cycle of sequences that violates the standard, used up the memory of the runner and stopped the job. The jobs of Verilator, each Lyra shard and Ghost now limit the address space of each process to 6 GB.

<a id="計測の読み方"></a>

### Reading the measures

- **Provisional value**: every registered row has the same weight. For the constants and reserved words of the annexes, one item is one row, so these rows move the value a lot. Next to the total, always give the value for the body of the standard (Clauses 1 to 40) and the breakdown by clause.
- **Confirmed execution**: only `pass` results with matching hashes of the inputs and the runner count. `known`, `unsupported`, `fail` and old inputs do not. For requirements that demand the detection of a violation, only results of simulators with a fixed-release token in `:oracle:` count. An AND set counts only if all tests of the group succeed in the same run of the same simulator.
- **Confirmed value**: not published until the denominator is approved (duplicates in meaning merged and interpretation holds resolved). An AI review approved the denominator of this suite on 2026-10-28, so the current totals are confirmed values (`whole_standard_status` is `confirmed` in `behavior-summary.json`).

<a id="10-並列化と費用"></a>

## 10. Parallelization and cost

The large-scale matching and writing of tests was done in parallel, with ranges of about 220 requirements in the order of the clauses.

|Setup|Work|Result|
| --- | --- | --- |
|Matcher and reviewer|Match requirements that have tests citing them|About 500,000 to 650,000 tokens per pair. 8 to 35 requirements accepted|
|Test author and reviewer|Write new tests for requirements that matching could not cover|10 to 76 tests per author, and from dozens to more than 200 proposed mappings|
|One agent for matching and writing|Use an existing test if it is sufficient, otherwise write one|In ranges without tests citing the clauses, this is effectively writing tests|
|Review only|Review the existing proposals and tests|About 150,000 to 400,000 tokens per agent|

- Decide the number of agents that run at the same time from the load of the machine (simulator builds). This time, the load average was about 6 to 9 on 18 cores.
- **Stopping and resuming**: keep the proposed mappings, the verdicts and the list of tests in append-only files. When stopping, move unreviewed tests outside the repository. When resuming, first do only the reviews, and continue writing if something is still missing.
- **Cost**: reviewing the annex headers took about 1.3 million tokens in three rounds, reviewing 46 interpretation holds about 1.1 million, and reviewing the generated tests of the reserved words about 150,000. The review alone of 13 ranges (2,215 proposed mappings and 624 new tests, 2026-10-24) took about 5.6 million tokens, or about 430,000 per range.

<a id="11-再現性のために固定するもの"></a>

## 11. What is fixed for reproducibility

- Sources: the SHA-256 of the PDF, of the extracted text and of the source index.
- Ledger: the SHA-256 of the denominator (`behavior-summary.json`), the baseline (with the reason in `behavior-baseline.json`), the history (`behavior-history/`) and the version of the measurement rules (`metric_policy_version`).
- Tests: the input digest (the test itself, expected values, C code, includes and `:files:`), the SHA-256 of the runner, and the version and seed of the simulator.
- Decisions: the JSONL of proposed mappings and verdicts, the identifier of the reviewer, the date, the person in charge and the prompts used (Workflow scripts).
- Generated tests: the `VERSION` of the generator and `oracles.txt`.

Each snapshot's `executed` list is stored in full only at its first occurrence
in the history. Later occurrences use `{"same_as_sha256": "<SHA-256>"}`.
The digest is computed from the UTF-8 bytes of the list serialized as JSON with
`ensure_ascii=False` and separators `(",", ":")`.
`expand_history_lists(data)` in `tools/behavior_coverage.py` restores an
independent list in each snapshot. An unknown reference is an error and leaves
the history file untouched. This format applies to main and to the results
history when Nightly runs a commit containing this change. A format conversion
must round-trip to the complete original content, without changing counts,
percentages or the denominator. Earlier git commits are not rewritten.

<a id="12-既知の限界と未完了"></a>

## 12. Known limits and unfinished work

- As of 2026-12-06 the requirement coverage (test design) is 100.00% (12,332/12,332). The execution coverage is 52.38% (6,460/12,332) from the evidence of Icarus Verilog, Verilator and SymbiYosys, which anyone can reproduce, and 91.71% (11,310/12,332) with the results of Ghost and kirimasim added. The figures change, so see the [Summary of the aggregate](behavior-coverage-summary.en.md) for the current values, the 1,022 requirements without a recorded pass and the evidence. Earlier lists of candidate tests are the [Gap investigation](coverage-gap-recommendations-20261029.en.md) (2026-10-29) and the [triage of the requirements without tests](unmapped-requirements-20261120.en.md) (2026-11-20).
- All 253 requirements of Annex F have mappings and recorded passes. This result applies to the registered models and conditions; it does not prove arbitrary SVA or the whole implementation of a simulator.
- Clauses 34 and 40, VPI, DPI and the timing checks still have requirements that cannot be observed with the available tools. [Boundary of protected envelopes](protected-envelope-boundary.en.md) and [Gap investigation](coverage-gap-recommendations-20261029.en.md#8-追加しない方がよい領域) record their range and the reasons. They also stay in the denominator.
- The registry counts 12,332 requirements, including the 34 rows from the November 14 and 15 splits. Five requirements remain on interpretation hold. Four concern program/interface ownership and one concerns [duplicate cell definitions](portable-fixtures-20261216.en.md#bindings). See the [program/interface interpretation note](vpi-program-interface-port-interpretation.en.md). The independent review and approval by humans is not carried out. [Limits of denominator reviews](denominator-review-20261028.en.md#6-限界) also remain, including 3 rows with only clause-level sources.
- For a test with only `:oracle: spec`, no reproduction of the expected result with a fixed simulator release is recorded. This does not always mean that no simulator runs it: a development version or another tool may match. An AI compared the expected values with the standard; a person has not confirmed them.
- Lyra, added for comparison on 2026-10-24, gives only limited independent support. Lyra and kirimasim share slang as their front end, so their agreement on parsing and elaboration is not independent support. nvc, added at the same time, was removed on 2026-10-25, because it supported little SystemVerilog (1,611 of 6,009 tests passed) and could not run DPI and VPI tests.
- The expected value of `test_readmemh_address_range`, found in the comparison, was corrected to follow the standard, and its `:oracle:` is now only `spec`. The test was kept. See [the correction and the results of each tool](simulator-differences.md#a-test-whose-expected-output-followed-both-releases-rather-than-the-standard).
- The Workflow scripts of the matching kit assume the Workflow tool of Claude Code. In other environments, use their prompts with the same criteria.
- The script that generated the 24 tests of the annex headers was for one-time use and is not in the repository. The committed tests and the techniques of section 7.3 are the reference.
