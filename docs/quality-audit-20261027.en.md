<a id="品質監査-2026-10-27"></a>

# Quality audit 2026-10-27

[English](quality-audit-20261027.en.md) / [日本語](quality-audit-20261027.md)

> The counts, percentages and hold states in this document are those at the time of each piece of work.
> For the current values, see the [generated summary](behavior-coverage-summary.en.md); for the approval history of the denominator and the interpretations,
> see the [results of the requirement extraction](requirement-extraction.en.md).

This is the record of a phase that put quality first, after 87.31% had been reached (Annex F completed). It audited whether the existing links are valid in meaning and how strong the evidence of runs is, and corrected the defects that could be corrected. No new requirements were added.

<a id="対象と方法"></a>

## Scope and method

- Ledger: 10,756 requirements / 13,214 links / 5,189 test files
- Mechanical checks: missing tests, evidence strings, excessive cross-chapter mappings and matching clause citations
- Semantic audit: stratified samples of 3 clusters (3 subagents)
- formal: automated audit of reference RTL, cover, and simple transcription across all 259 cases, plus manual review of 30 cases
- Execution: rerun previously unexecuted link targets with Verilator 5.052 (seed 1/73)

<a id="機械検査の結果"></a>

## Automated-check results

|Testing|Result|
|---|---:|
|Missing link end test| 0 |
|Mismatch in evidence `contains`| 0 |
|Tests with mappings across more than 4 chapters| 0 |
|Mismatch between `:lrm:` and the requirement clause| 0 / 13,214 |

Mechanical ledger consistency was preserved.

<a id="意味監査の結果"></a>

## Results of semantic audit

<a id="附属書imported80リンクの層化サンプル"></a>

### Annex/imported tests (stratified sample of 80 links)

|Decision|Number of cases|
|---|---:|
| supported | 67 |
| weak | 13 |
| wrong | 0 |
| unverifiable | 0 |

The main weak cases are `const svOpenArrayHandle` in I.3 (affecting 61 links) and tests that use only one alternative of the grammar in Annex A. The types and the argument order of the ABI are observed strongly, so the links are kept and the limit is recorded here.

<a id="vpidpiヘッダ22テスト1132リンクの全件"></a>

### VPI/DPI headers (all 1,132 links of 22 tests)

|Decision|Number of cases|
|---|---:|
| covered | 1,129 |
| partial | 3 |
| missing | 0 |

The partial ones are 2 tests of `36.7 INCLUDE-HEADERS` and 1 test of `36.12.2.1 BOUND-RETARGET`. Also found 15 missing links for existing mapped requirements (COMPATIBILITY-DEFINE 5, K.2–COMPATIBILITY 5, BOUND-RETARGET 5). Because the matching kit accepts only unmapped requirements, these cannot be added without changing ledger policy.

<a id="ch16シミュレーション50リンクの層化サンプル"></a>

### ch16 simulation (stratified sample of 50 links)

|Decision|Number of cases|
|---|---:|
| supported | 38 |
| weak | 12 |
| wrong | 0 |
| unverifiable | 0 |

The 12 weak mappings exercise only some of a requirement’s conditions. Examples include flushing matured deferred assertions, future sampled values, left-associative `and` / `intersect` chains, and both empty and nonempty branches of ranged sequences.

<a id="formal259ケース全件"></a>

### Formal (all 259 cases)

|Decision|Number of cases|
|---|---:|
| strong | 107 |
| acceptable | 134 |
| weak | 19 |
| broken | 0 |

The weak cases include 9 unsatisfiable covers, 14 constant references, and one lookup table of expected values (the categories overlap). There were 0 examples where reference RTL called the Python evaluator.

<a id="実施した修正"></a>

## Corrections made

1. Recorded evidence of nonvacuity for every formal case
   - Changed cover expressions to use values actually reachable in each model (sequence/property/table/nonvacuity/clocking).
   - The 9 unsatisfiable covers were resolved, and **a cover job was added to all 259 cases**. The result is 518 PASS plus 5 expected FAIL, with `ok: true`.
   - Updated formal-runner regression tests for the `task_plan` change.

2. Resolve partial mappings for VPI 36.7
   - Updated the C applications in `test_vpi_user_h_structure_constants` and `test_vpi_user_h_routine_declarations` to include both `vpi_user.h` and `sv_vpi_user.h`.
   - Confirmed unchanged output on Verilator 5.052 (seed 1/73), then rereviewed and updated the input digests for the 97 checks.

3. **New evidence of runs**
   - Saved Verilator reruns for previously unexecuted mapping targets.
   - Verified execution: 5,994 → 6,002 / 12,319 (48.72%) at that time.

<a id="残る弱点修正しないもの"></a>

## Remaining weaknesses (left as they are)

|Weakness|Scale|Reason|
|---|---:|---|
|Check of const types in I.3|61 mappings|const disappears from the C function type, so execution cannot distinguish it|
|Further links to requirements already mapped|15 cases|The matching kit accepts only unmapped requirements|
| Check of calls for BOUND-RETARGET | 1 link | Needs a VPI model with retargeting at run time |
|Formal cases with a constant reference|14 cases|Constant by definition, such as end-of-word or static graph analysis|
|Grammar alternatives in Annex A|6/23 mappings|Each test uses only one alternative, in a positive case|
|Partial stimulus in ch16|12/50 mappings|Additional control cases are needed|
| Tests with a spec-only oracle | 1,372 tests / 4,559 requirements | No simulator output recorded. No blanket approval |

<a id="実行確認率の構造"></a>

## Structure of the execution confirmation rate

Most of the 4,559 mapped requirements without execution are linked to “spec-only” tests, whose expected output is derived from the standard. To raise the verified-execution rate, each output has to be reviewed for conformity with the standard and then recorded as the expected value for each simulator. A batch rerun like this one does not raise it.

<a id="推奨"></a>

## Recommendations

1. To prioritize verified-execution rate, review spec-only tests chapter by chapter and record simulator expected values; do not bulk-process them.
2. To fill in the 15 missing links, add a command “append evidence to a mapped requirement” to the matching kit, with a review path separate from the one for unmapped requirements.
3. For weak cases in Annex A and ch16, adding one control case to each is the most cost-effective.
4. If retaining constant-reference formal links, explicitly state “constant by definition” in case-definition comments and this report, without overstating independent RTL.

<a id="追補-分母レビュー2026-10-27"></a>

## Addendum: denominator review (2026-10-27)

Whether the denominator can be approved was audited from 3 points of view: the 21 `interpretation_issue` rows, duplicate meanings, and the initial observation cases. The conclusion is that it **cannot be approved yet**.

- Interpretation conflicts: 19 issues across 21 rows. Of these, 6 rows require policy decisions and 15 await the standard's text; 0 rows can be resolved uniquely from the repository's text, tests, and docs alone.
- Even with denominator `approved`, no finalized values can be published. `summarize()` also requires section audits to be complete, but only 1,683/1,703 clauses (98.83%) are complete; 20 remain `in_progress`.
- Of the initial 104 rows, 92 lack `source_spans`. Their links to source blocks have not been restored.
- Duplicate meanings: the 3 groups of identical rows cannot be merged because they observe different things. The 20 pairs of an initial and an extracted row and the 5 `-TEXT` rows are candidates for merging, which leaves the denominator within **12,279–12,319**.

The accurate statement is therefore the following.

> 12,319 registered rows (provisional denominator) / design 87.3% / execution 48.7% / no confirmed values /
> the denominator after merging duplicates is 12,279–12,319.

The work remaining before publishing final values is to complete the audit of 20 clauses, make 6 policy decisions, restore the sources for 92 rows, and merge 25 duplicates.

<a id="追補-ch16の残り69件"></a>

## Addendum: the remaining 69 items of ch16

Classified 69 items into 31 reusing existing formal cases, 10 new formal items (8 cases), 15 requiring simulation, and 13 untestable items.

- 8 new cases: local flow, always with a range, right associativity of until/implies, adjoint ##1/##0, and the semantic leading clock with prefix, delay and inheritance.
- For reuse, integrated only 27 cases actually covering the requirement conditions. 4 items that are only similar in name (implicit strength, holds, clock set of implication, clock set of parens/not) were left out.
- Recorded stimulus, expected values, and reasons for 15 simulation cases and 13 untestable cases in the audit notes; they were not linked in this step.

<a id="追補-シミュレータ別期待値"></a>

## Addendum: expected values per simulator

`:expected_stdout_<simulator>:` was added, so each simulator can have its own expected output. If the common key is present as well, the simulator-specific key takes precedence. The input fingerprint includes every referenced expected-output file. Existing tests containing only `:expected_stdout:` continue to work as before.

The pilot ran 10 requirements and 19 tests for which the passing sets differ between Icarus and Verilator. Differences on the 6 requirements run by both tools came from deviations of the simulator from the standard (x/z converted to 2-state values, missing path delays, missing x/z in VPI, missing x propagation in relational operations) or from unsupported syntax, not from the display format. Therefore **no test was made to pass by adding an expected value**. The verified-execution rate is limited by the conformity of the simulators and by unsupported syntax, not by what the metadata can express.

<a id="最終値2026-10-27-深夜"></a>

## Final values (late on 2026-10-27)

The runner change made all the old execution evidence stale, so all of it was produced again with the pinned releases.

- Ran all 7,613 tests on Icarus Verilog 13.0 (Homebrew bottle, with the VPI include path corrected for the isolated prefix): 4,169 pass / 3,444 known.
- Ran 2,706 linked tests that had not been executed before with Verilator 5.052 seed 1: 1,023 passed.
- Reran 268 formal tests with covers: 268 pass.

Final values of this step: design 10,793 / 12,319 (87.61%), execution 6,117 / 12,319 (49.66%). The old value 6,002 was a union across different Icarus builds and past partial runs. The current value counts only evidence from the pinned releases.

<a id="追補-ch16の完了状況2026-10-28"></a>

## Addendum: ch16 completion status (2026-10-28)

The additional 16 tests linked 53 of the 69 remaining ch16 items (27 reusing existing formal tests, 10 new formal tests, and 16 simulation tests). The remaining 16 cases are classified as unsupported for the following reasons.

- Untestable (12): undefined behavior, a recommendation with `should`, syntax that the tools reject outright (`.triggered`, `$inferred_clock`, sequence-typed formals, multiclock, `strong`), or associativity / observation points left unspecified by the standard.
- Mappings withheld (4): implicit strength, holds, and clock sets for implication/parentheses. Existing cases with similar names did not cover the conditions of the requirements, so no wrong links were made.

Of 16 simulation cases, 10 passed with Verilator 5.052; 6 are spec-only because the tools do not support them (no execution evidence). Because Icarus 13.0 cannot execute concurrent assertions, the concurrent assertions in ch16 have evidence from Verilator alone.

Final values: design 10,809 / 12,319 (87.74%), execution 6,127 / 12,319 (49.74%).

<a id="追補-6章9章21章2026-10-28"></a>

## Addendum: Chapters 6, 9 and 21 (2026-10-28)

The 133 unmapped items of 3 chapters were audited in parallel, giving 26 new tests and candidates for reusing existing tests. Because of the quality guards of the matching kit (no standard-violation test for a normal requirement; the scope of an existing mapping is assessed again), only **35** were integrated.

- Chapter 6: 15 new tests and 27 candidates for reuse; mainly the new tests were integrated.
- Chapter 9: 7 new tests, 15 reused. Process API signatures and scheduling order are implementation-dependent or unspecified, so many entries were classified not_testable.
- Chapter 21: 4 new tests, 30 reused. The implementation-defined formats of VCD/EVCD are not fixed.

The quality guards consistently rejected proposals that observe a normal requirement with a standard-violation test. This follows from the policy that the condition of a requirement is observed with a positive stimulus, and it was accepted in order to avoid wrong links.

In parallel, evidence of the Ghost simulator was added. The official execution figure is 7,214/12,319 (58.56%), including Ghost; counting only Icarus/Verilator/SymbiYosys without Ghost gives 6,154/12,319 (49.96%). This audit targets the latter.

<a id="追補-37章38章-vpi2026-10-28"></a>

## Addendum: Chapters 37 and 38, VPI (2026-10-28)

196 VPI requirements were examined by auditing 330 existing VPI tests for reuse and by writing new VPI tests. The VPI object model exposed by Icarus 13.0 is limited, so 165 cases were marked not_testable for the following reasons.

- The object types themselves do not exist: attribute, assertion/property/sequence, typespec/nettype, modport/interface port, delay terminal, frame/thread.
- Unimplemented properties/routines: `vpiExpanded`, `vpiIsProtected`, `vpiSimNet`, `vpiDelayType`, `vpiResolvedNetType`, `vpi_get_value_array`, `vpi_put_value_array`, `vpi_get_data`, `vpi_put_data`.
- Protected objects, save/restart, bulk arrays, reset, SV object callbacks, cbStmt, timing checks, and primitives/UDP.

Only 9 links passed the quality guards (Chapter 37: 4; Chapter 38: 5). Many candidates for reusing VPI tests were rejected because they “observe only part of the requirement”, because “the standard does not define the value on error”, or because they “depend on an implementation-dependent iteration order or handle value”.

This follows the judgment that it is more accurate to show the limits of the tools than to raise the figures by hiding unsupported VPI cases.

<a id="追補-22章23章31章2026-10-28"></a>

## Addendum: Chapters 22, 23 and 31 (2026-10-28)

The 106 items on compiler directives, module rules and timing checks were audited in 3 parts. There were 35 new tests and 26 candidates for reuse; the **51** that passed the quality guards were integrated.

- Chapter 22: observe macro expansion, conditional compilation, `line`, keyword versions, `default_nettype`, and related behavior. Angle-bracket includes, macro recursion, and implementation-defined defaults are not_testable.
- Chapter 23: ANSI/non-ANSI ports, parameter overrides, bind, hierarchical names, uwire, and net collapse. Collapsing of nets of the same type cannot be distinguished by value, so the candidate for reuse was rejected.
- Chapter 31: timing events, negative setuphold/recrem limits and delayed data/reference, and fullskew active flags. Because Icarus explicitly states “Timing checks are not supported,” most violation-time, notifier-toggle, and negative-check internal-delay observations are not_testable.

The official figures are design 10,904/12,319 (88.51%) and execution 7,254 (58.88%, including Ghost); counting only Icarus/Verilator/SymbiYosys without Ghost gives 6,192 (50.26%).

<a id="追補-19章40章カバレッジ2026-10-28"></a>

## Addendum: Chapters 19 and 40, coverage (2026-10-28)

covergroup and the coverage API were probed with minimal examples.

- Icarus 13.0 rejects covergroup syntax (syntax errors at covergroup / coverpoint).
- Verilator 5.052 can execute covergroup, and `get_inst_coverage()` works.
- Neither tool implements Chapter 40’s coverage API. `$coverage_control` and similar routines report "reserved word not implemented"; the VPI coverage extension returns NULL.

For Chapter 19, integrated 9 links (8 new and 1 reused), and marked 43 items as not_testable. All 46 cases in Chapter 40 are not_testable. The rounding of coverage percentages, the number of automatic bins and the format of reports are implementation-defined, so 0/100 is an expected value only where the standard determines it uniquely.

The official figures are design 10,913/12,319 (88.59%) and execution 7,262 (58.95%, including Ghost); counting only Icarus/Verilator/SymbiYosys without Ghost gives 6,200 (50.33%).

<a id="追補-附属書ah35章36章2026-10-28"></a>

## Addendum: Annexes A and H, Chapters 35 and 36 (2026-10-28)

Audited: grammar (48 of Annex A), DPI (48 of Annex H and 43 of Chapter 35) and system tasks/VPI (26 of Chapter 36).

- Annex A: placed 16 new tests in the chapters that own the syntax, observing 24 requirements. 11 cases are unverifiable because tools lack library-map, bind instance-target, DPI-string or related support.
- Annex H / Chapter 35: 6 requirements are observed by new tests and 25 by existing tests, using DPI-C in Verilator. 60 cannot be tested because of ABI, undefined features, deprecated features (no svdpi_src.h), or internal errors in Verilator.
- Chapter 36: 11 requirements observe names of user-defined system tasks, VPI callbacks and the startup API. 15 cannot be tested because of vpi_get_data segfaults, missing compatibility headers or implementation discretion.

**70 links** passed the quality guards. Official figures: design 10,982 / 12,319 (89.15%); execution 7,325 (59.46%, including Ghost); and 6,264 (50.85%) for Icarus / Verilator / SymbiYosys alone, excluding Ghost.

<a id="追補-34章の境界と193536章の残り2026-10-28"></a>

## Addendum: Chapter 34 boundaries and remaining Chapter 19/35/36 items (2026-10-28)

Audited 215 cases in Chapter 34, converted only 5 into tests, classified 210 as not_testable, and documented the boundary in `docs/protected-envelope-boundary.md`.

- Icarus ignores every `` `pragma protect `` line and compiles plaintext inside the envelope unchanged.
- Verilator accepts only 12 of the 32 words and discards the base64 body. No decryption, key selection, digest matching, or visibility control is performed.
- The 5 cases that became tests also establish only that delimiters are accepted and data_block is excluded from analysis; they do not establish that protection works.

Of the remaining 48 cases of Chapter 19, one new test and 17 candidates for reuse were audited, but the quality guards rejected them mainly as “only part of the requirement” or “implementation-defined rate.” Integrated the remaining 46 requirements of Chapter 35/36 with 3 new and 4 reused cases.

The official figures are design 11,000/12,319 (89.29%) and execution 7,329 (59.49%, including Ghost); counting only Icarus/Verilator/SymbiYosys without Ghost gives 6,270 (50.87%).

<a id="分母レビュー完了2026-10-28"></a>

## Denominator review completed (2026-10-28)

Audited 21 interpretation rows, 25 potential duplicates and 92 unsourced rows, then approved the denominator. For more details, see `docs/denominator-review-20261028.md`.

- Interpretation: 11 from the main text, 9 by a choice of policy; 31.4.4 is limited by treating simultaneous edges as a violation of a precondition.
- Duplicates: merged 21 rows, retained 5 rows, and retained 6 exact-match rows.
- Sources: 89 rows have block-level citations; 3 rows have only section-level citations (6.24.3, 20.3.2, 20.14.2).
- Section: 1,703 / 1,703 Completed.
- Confirmed denominator: **12,298**; design **89.28% (10,980)**, execution **59.43% (7,309, including Ghost)**.
- The approval is a review by an AI, not an independent review and approval by a person.
