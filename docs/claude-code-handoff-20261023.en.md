<a id="claude-codeへのハンドオフ2026-10-23"></a>

# Handoff to Claude Code (2026-10-23)

[English](claude-code-handoff-20261023.en.md) / [日本語](claude-code-handoff-20261023.md)

> **Historical record**
> The text records the state of each work period. The current denominator, mappings and evidence of runs are in the
> [generated summary](behavior-coverage-summary.en.md); for the latest handoff and the remaining work, see the
> [handoff updated on 2026-10-29](handover-20261028.en.md).

<a id="最初に把握すること"></a>

## What to understand first

This document hands over the matching of existing tests against the requirements of IEEE 1800-2023 and the management of requirement coverage. It records the state when 20% was reached; the later work toward 50% and further matching are in the [handoff for the work toward 50%](claude-code-handoff-20261023-50percent.en.md). For current values, the box at the top and [`coverage/behavior-summary.json`](../coverage/behavior-summary.json) are authoritative; read the figures in the text as the history of their dates.

The work reaching 10% and 20% has since been committed and pushed (this document was also added in `a30cddb`). The working tree does not have to be kept.

- Working directory: the root of this repository
- Branch: `main`
- HEAD when the material was written: `f9436fadc025540e5aedf113d5bee96a2b9b23e5` (`Match compiler directive tests to IEEE requirements`)
- origin: `https://github.com/kurochan001/kirimasim-tests.git`
- Dates and times are in the Asia/Tokyo time zone. The figures below are those of the local working tree when this document was written.
- The user-specified instruction is `@RTK.md`, equivalent to `AGENTS.md`. The actual files are absent from the current workspace; checked `@RTK.md` in `~/.claude/CLAUDE.md` and `RTK.md` in the same directory. Normal command rewriting for RTK is configured to be handled by Claude Code's hook.

<a id="ユーザーの目的と完了範囲"></a>

## User's goal and scope of completion

The user initially requested review of every test, beyond uncommitted work, with findings recorded in Markdown. After that, the user asked for extraction of all requirements of the standard, matching with the existing tests, addition of missing tests, and measurement and management of requirement coverage. Provisional and confirmed values are to be given side by side.

According to the ledger, the source review and requirement extraction of all 1,740 clauses and 15,846 source blocks are complete. However, duplicate meanings and interpretation holds remain, and the denominator is not approved. **A source review of 100% means neither 100% coverage by tests nor a finished content review of all tests.** Codex (an AI) did this work; it is not treated as approval by an independent person.

Work toward 20% compared existing test stimulus/expected values and with the registered mapping rationales and the hold decisions. No new SystemVerilog/C tests, input changes, or reruns were made; saved execution evidence is checked instead.

<a id="20到達時点の計測値2026-10-23履歴"></a>

## Measurements when 20% was reached (2026-10-23, historical)

The authoritative source is [`coverage/behavior-summary.json`](../coverage/behavior-summary.json). The figures below are from the time when 20% was reached; see the box at the top for current values.

- Fixed denominator: 12,319 requirement rows.
- Mapped: 2,465 requirements. The provisional requirement coverage (test design) is 20.009741050409936% (normally displayed as 20.01%).
- Requirements with valid recorded passes: 1,292. Provisional verified-execution rate: **10.487864274697621%** (normally displayed as 10.49%).
- Confirmed values: both design and execution are `null` (undetermined). `denominator_reviewed` is `false`.
- All tests: 3,938 tests. 1,386 tests have at least one mapping; 2,552 are unregistered.
- AND set-level evidence: 126 requirements.
- Ledger of holds: 406 tests, 546 decisions.
- Interpretation holds: 49 requirement rows, 46 questions, 42 clauses. They are not excluded from the denominator.
- The measurement rule is `metric_policy_version = 3`.

Work toward 20% started at 1,242/12,319 (10.081987%), with 754 requirements having recorded pass results. 1,296 mapping rationales from 418 tests were added, increasing mapped requirements by 1,223 and requirements with recorded pass results by 538. 42 hold decisions were added. The mapped-test count is not the number of files whose complete review is finished.

Denominator SHA-256: `d9e94724b317c8668673f4f4883c4923bf94caad46d79ba7c79e1fd16302e6ac`

SHA-256 of the source index (`source_audit.source_index_sha256` in the summary): `15a9aed7738bec626841dbdf20c4c8da3488bbd80b07f0d0328b9492026f5eaa`

With a denominator of 12,319, 2,464 requirements are needed to exceed 20%. The current figure is one requirement above that. If a mapping turns out to be wrong and has to be withdrawn, correct counting has priority over keeping the figure.

<a id="読む順序と正本"></a>

## Reading order and authoritative sources

1. [Reaching 20%: results, M65–M97, final audit](existing-test-matching-20percent-20261023.en.md)
2. [Overall aggregate summary](behavior-coverage-summary.en.md)
3. [Existing-test mapping status](test-requirement-matching.en.md)
4. [Cumulative issues and pending reasons (since M01)](existing-test-matching-review-20261022.en.md)
5. [VPI mapping results when 10% was reached](existing-test-matching-vpi-20261023.en.md)
6. [Measurement rules and updating procedures](../coverage/README.en.md)
7. [results of the requirement extraction](requirement-extraction.en.md) and [Notes on interpretation and extraction](requirement-extraction-notes.en.md)

Ledger roles are as follows.

- `coverage/behaviors.json`: requirement definitions and approved `checks` / `check_groups`. `checks: []` means unmapped.
- `coverage/test-matching-reviews.json`: target IDs, reasons, evidence and input hashes of mappings on hold.
- `coverage/test-matching.json`: generated file that combines the citations of all tests, the mapped IDs, the unapproved candidates and the hold decisions.
- `coverage/standard-sections.json`, `requirement-source-index.json`, `requirement-audit.json`: sources and audit of the extraction.
- `coverage/behavior-baseline.json`: baseline for detecting regressions of requirements, mappings and AND sets.
- `coverage/behavior-history.json`: history of each measurement. Intermediate values are kept as well.
- `coverage/results/*.json`: evidence of full runs and partial reruns. Each run is kept separately.
- `docs/behavior-coverage.md`: large per-requirement generated report. Read only the clause you need first.

<a id="規格資料"></a>

## Standard material

User-provided materials are outside the repository.

- Directory: `IEEE_1800-2023_SystemVerilog` beside the repository (`tools/requirement_source.py` can also be set through environment variable `IEEE1800_SOURCE`)
- PDF: `IEEE_Std_1800-2023_SystemVerilog.pdf`
- Extracted text: `out/lrm_pdftotext_layout.txt`

To read the text of a source, run the following in the root of the repository.

```sh
python3 tools/requirement_source.py --show 6.20.4 6.21 11.5.1
python3 tools/behavior_coverage.py --candidates 11.5.1
```

If needed, regenerate the text cache outside the repository. Visually inspect figures/tables in PDF as necessary. Do not add the standard text, PDF or the cache of extracted text to Git.

```sh
python3 tools/requirement_source.py --cache /tmp/claude-requirement-source.json
```

<a id="当時の未コミットの変更履歴"></a>

## Changes not committed at the time (history)

Just before this handoff was written, the following 12 tracked files had been changed. They have since been committed and pushed.

```text
README.md
coverage/behavior-baseline.json
coverage/behavior-history.json
coverage/behavior-summary.json
coverage/behaviors.json
coverage/test-matching-reviews.json
coverage/test-matching.json
docs/behavior-coverage-summary.md
docs/behavior-coverage.md
docs/existing-test-matching-review-20261022.md
docs/nightly-results.md
docs/test-requirement-matching.md
```

The untracked documents are the following 2; with this handoff there are 3.

```text
docs/existing-test-matching-vpi-20261023.md
docs/existing-test-matching-20percent-20261023.md
docs/claude-code-handoff-20261023.md
```

The difference from HEAD also includes progress to 10% before 20% work began. Do not restore files from HEAD to discard changes present at the start. For the 20% work, it was checked that the requirement definitions, existing checks/AND sets, hold decisions and history of the starting point were preserved. Changes to `tests/`, `tools/`, `generators/`, `.github/`, the standard index, and requirement definitions were outside the scope of this work.

<a id="対応を登録するときの判断基準"></a>

## Criteria for registering mappings

1. Read the requirement's `behavior`, `acceptance`, and `source_spans` plus the relevant clause's text, figures, and tables.
2. Read the main SV file, the C helpers for VPI/DPI, includes and input data, and the expected stdout/stderr.
3. Use concrete values, times, types, and targets to check whether incorrect implementation of this behavior would change expected output.
4. Check for existing hold decisions on the same test/requirement, and examine the whole file's conformance and oracle issues.
5. Leave mappings pending when they cover only part of multiple independent conditions. If separate tests can cover all conditions collectively, use an AND set.
6. Record the input digest, text anchors for the stimulus and the expected result, observation, date, and reviewer in `checks`.

Cited clauses, test names, or the mere fact that an API is called are not sufficient for registration. Relations checked only for non-NULL, coverage checks passing even when always 0, relational operators with only true-producing inputs, and checks that hide the original return type by assigning to another type are also insufficient evidence for the whole requirement.

`check_groups` uses AND within groups and OR between groups. For requirements configured this way, every check must belong to a group. Execution success requires every group member to succeed on the same simulator and snapshot; do not combine partial successes from separate runs. OR is for several checks each of which satisfies the whole requirement alone; do not confuse it with a collection of partial observations.

Count success only for `pass` with matching input and runner hashes. `known`, `unsupported`, `fail`, old inputs, and old runners do not count as successes. In a standard-violation test, do not take a syntax error caused by an unsupported feature for detection of the intended violation.

<a id="最終監査で取り下げた対応と再登録時の注意"></a>

## Mappings withdrawn in the final audit and cautions for reregistration

In the audit just before 20% was reached, 20 provisional mappings for 16 requirements were withdrawn because the existing reasons for holding them remained unresolved. After adding 20 mappings for 17 requirements from other existing tests, the final value is 2,465. Do not treat interim aggregate 2,464 as the final result.

- 6.16.2 `NO-RESIZE` in `ch6/test_string_putc`: valid indices alone do not verify that out-of-range/zero writes have no effect.
- 6.16.3 `SIGNATURE` in `ch6/test_string_getc_is_byte`: return width and signedness are observed, but the index formal's int type remains unchecked.
- 7.12.2 `SORT` / `RSORT`: comparing every element for plain sort but only endpoints and the first element for with sort does not prove that all elements are ordered by the projected key (M38).
- 8.7 `PROPERTY-INITIALIZATION`: defaults observed only after new do not prove initialization before the constructor body.
- 8.14 `VIRTUAL-OVERRIDE-DISPATCH`: virtual behavior alone does not provide a control against nonvirtual static binding (M33).
- `ch26/test_std_package_access`: an oracle problem that fixes a successful try_get to 1 (M04). The 5 new mappings from this file were excluded.
- 37.29 `VIRTUAL-INITIALIZER`, 37.30 `INTERFACE-TYPE-PARENT`: the helper's `none` does not distinguish a NULL handle from the NULL name of a non-NULL handle.
- 37.58 `VECTOR-USES`: per-kind counts alone do not rule out incorrect same-kind targets or duplicates (M60).
- 37.72 `DIAGRAM-002/003` in `ch37/test_vpi_case_loop_force_stmts`: an existing issue where the helper also makes inappropriate Lhs queries on other statements (M64).
- `ch7/test_tagged_union_packed`: the standard's basis for tag encoding 00/01/10 for a 3-member type remains unresolved (M84). Deferred new mappings from this file, including width and placement.

For 13.3.1 `TASK-LOCAL-LIFETIME-OVERRIDE`, which still overlaps with the ledger of holds, is confirmed by AND of the static local in the automatic task of `ch13/test_task_static` and the automatic local in the static task of `ch6/test_automatic_variable_in_static_subroutine`. M16, which pointed out that the original test alone is not enough, is kept.

The final format mapping (21.2.1.1) observes concrete conversions. It does not mean that uppercase aliases were stimulated separately. When the requirement rows are split more finely, aliases and compound conditions should be audited again. Successful automated checks do not automatically approve semantic validity.

<a id="続行する場合の候補と既知の不足"></a>

## Continuation candidates and known gaps

The following are starting points for investigation, not approved mappings. Do not register entries while again ignoring previously recorded pending reasons.

- 6.20.2: types and member reads of aggregate parameters, integral selects, and type inference including signedness and range. Check `ch6/test_param_value_2`, `test_parameters_edge_cases`, and `test_parameter_override_types` and others against the text of the standard and the oracle.
- 6.20.4: localparam in the port list and continuation of the localparam keyword; local context in generate/package/class/unit. Indirect dependencies are already registered through `test_localparam_from_parameters`.
- 6.21: automatic blocks and subroutines, the default static lifetime, hierarchical references, and lifetimes with fork and its enclosing scope. Candidates are `test_program_automatic_lifetime`, `test_vpi_lifetime_properties`, and `test_static_initializer_runs_once`. Explicit automatic locals are already registered.
- 11.5.1: ascending declaration ranges, non-0-based index labels, invalid part-select reads/writes, and self-determined base-expression evaluation. Do not map a whole compound row with an ordinary descending range or with a comparison that only turns part of the value into x.
- Chapter 21: unmapped I/O, format and scan rows remain. Prioritize tests comparing concrete inputs and strings / byte / return values.
- 9.7: the await row that includes the error for awaiting itself is unmapped. Timing/state-specific resume/suspend rules and kill of all descendants are also insufficiently covered.
- 20.15.5: existing q_exam primarily covers code 1/3 and does not establish code 2/4/5/6.
- Assignment patterns of 10.9: the existing named field/default tests alone do not check the precedence of a type key.
- 6.19.5.2: although 3/1/6 in enum is nonmonotonic, last equals the maximum, so the test does not distinguish an incorrect implementation that returns the maximum for last (M95).
- VPI: check for NULL, for the identity and value of the correct object, and for the order of a callback and its side effect. Tests that check only a count or a type are a different matter.

If the user again requests missing tests, these pending reasons can serve as stimulus/oracle design constraints. Derive expected values from the standard and independent observations rather than simulator acceptance alone.

<a id="更新検証の再開手順"></a>

## Resuming updates and validation

First check `git status --short` and authoritative values, save the current uncommitted state, then edit. Run the following from the root of the repository.

Artifact updates after adding mappings:

```sh
python3 tools/behavior_coverage.py --update --require-source-reviewed
python3 tools/requirement_matching.py --update
```

`--update` incorporates straightforward additions of requirements, mappings, and completed investigations into the baseline. If a justified mapping withdrawal or requirement correction requires a baseline update, record the diff and standard rationale and use `--write-baseline --reason '<specific reason>'`. Do not revert to an old baseline just to pass checks. Keep the existing history.

In the final state, with 20% reached, all of the following checks succeeded.

```sh
python3 -m unittest discover -s tools -p 'test_*.py'
python3 tools/behavior_coverage.py --check --require-source-reviewed \
  --verify-source ../IEEE_1800-2023_SystemVerilog
python3 tools/requirement_matching.py --check
python3 tools/suite_stats.py --check
python3 tools/suite_catalog.py --check
python3 tools/coverage_depth.py --check --minimum-tests 2
python3 generators/generate.py --check
python3 tools/lint_metadata.py
git diff --check
```

74 unit tests succeeded. The metadata lint covers 3,938 tests with 0 new and 378 known problems. Pass the directory of the documents to `--verify-source` instead of the PDF file. `--require-complete` fails while unmapped requirements or requirements without recorded passes remain; do not use it as an ordinary check requiring success. The denominator was approved on 2026-10-28. There is no need to rerun all original SV/C tests for this handoff.

Together with the generated files, update the README, the document of the latest results, the cumulative progress and the summary of main in nightly-results. Do not rewrite historical descriptions in Nightly with current values. The saved results of main are not the same as the current run's results produced by Nightly on the results branch. This handoff does not consult the latest execution status on GitHub.

<a id="一時ファイルについて"></a>

## Temporary files

The following remain in the original environment but are not required for handoff. Apart from the text of the standard, all authoritative files are in the repository.

- `/tmp/kirimasim-twentypercent-start-20261023.json`: comparison snapshot of uncommitted state when 20% work began.
- `/tmp/kirimasim-twenty-final-audit.py` / `.json`: Saved comparison with the start and final count.
- `/tmp/kirimasim-twenty-withdrawn-conflicts.json`: 20 provisional mappings withdrawn in the final audit.
- `/tmp/kirimasim-twenty-helper.py` etc.: editing helpers for this session only. Do not run a batch again that has already been registered.

These are untracked by Git and may disappear. The final-audit script is specific to this session and assumes the 20% target and the file set at that time; do not apply it unchanged to future work. Record a new starting state for subsequent work.

<a id="claude-codeへ渡す開始メッセージ"></a>

## Opening message for Claude Code

```text
From the root of this repository, read
docs/claude-code-handoff-20261023.md and
docs/claude-code-handoff-20261023-50percent.md to understand the situation.
For the latest denominator, requirement mappings, and verified execution results, see
coverage/behavior-summary.json and docs/behavior-coverage-summary.md.
The 75% target has been achieved. For current outstanding work and the approach to follow, see docs/handover-20261028.md.
Treat coverage/behavior-summary.json as authoritative, and carry forward the deferred decisions, evidence for AND sets, and procedures for checking the source materials.
The next specific work instructions will be provided separately.
```
