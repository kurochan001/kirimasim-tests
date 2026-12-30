<a id="履歴"></a>

# History

[日本語](history.ja.md) / [README](../README.md)

The [README](../README.md) describes the suite as it is now. Records of earlier
work, earlier measurements and the results of earlier checks have moved here.
The figures on this page are those of their dates, not current values; for
those, see the README and the generated reports (the
[behavior summary](behavior-coverage-summary.en.md), the
[depth report](coverage-depth.md) and the [catalog](tests/README.md)).

The [archived README and chapter notes](readme-records-20261230.md) preserve the December 17 and 19 comparisons, older matrix results, SVA checks and project list. For the current procedures use the [suite reference](suite-reference.md).

## 2026-10-21

- The [inventory](inventory-20261021.md) records what the suite had before
  the extension work of 2026-10-21, its plan, and the tests added after its
  report.
- An [audit](https://github.com/kurochan001/kirimasim/blob/main/docs/review/oracle_audit.md)
  in kirimasim ran the 1466 tests of its P1 population, taken from this
  repository at `c983cf7`, with both releases, Verilator with four random
  seeds for the initial values. Every expected output that lists a release was
  reproduced by that release, and none was found to record a deviation of a
  release from the standard; the deviations that the runs showed are in that
  file.

## 2026-10-22

- The [extension](coverage-strengthening-20261022.en.md) adds distinct cases for
  all 187 clauses that previously had one test.

## 2026-10-23

The updates are documented in the
[matching progress and findings](existing-test-matching-review-20261022.en.md),
the [matching result exceeding 20% provisional design coverage](existing-test-matching-20percent-20261023.en.md),
the [VPI review and 10.08% milestone](existing-test-matching-vpi-20261023.en.md),
the [compiler-directive review](existing-test-matching-preprocessor-20261023.en.md),
the [11 expression gap tests](expression-gap-tests-20261023.en.md),
the [15 associative-array gap tests](associative-gap-tests-20261023.en.md) and the
[header and VPI model tests with further matching](header-vpi-tests-and-matching-20261023.en.md),
which add 24 tests of the C headers of Annexes I, K, L and M and 24 VPI tests of
clause 37.

## 2026-10-24

- The [requirement extraction](requirement-extraction.en.md) recast the
  keyword-reservation rows as error cases and resolved 27 interpretation
  issues.
- The [generated keyword tests](keyword-tests-20261024.en.md) add 496 illegal
  designs that use a reserved keyword as a name.
- The [gap tests](gap-tests-20261024.en.md) then add 594 independently verified
  tests for requirements that had none, and their
  [second run](gap-tests-2-20261024.en.md) adds 933 more.
- Simulation speed: a run with the releases Icarus Verilog 13.0 and
  Verilator 5.050, and nvc 1.23.0, which could not analyse the designs and is
  no longer compared, is kept in kirimasim's raw data.

## 2026-10-25

- The [first pass over the unregistered tests](existing-test-matching-unregistered-20261025.en.md)
  linked 45 tests to 99 requirements: six new tests written for stimuli that
  the existing tests lacked, and 23 imported from the CTest suite of the
  simulator repository.
- Simulation speed: in the [2026-10-25 archived run](readme-records-20261101.md#simulation-speed), kirimasim took
  1.08–1.14 times as long on the first four designs as at `8a8607690aa6` in a
  run earlier that day; kirimasim traces the change to `b17234e420b6`.

<a id="2026-10-2526"></a>

## 2026-10-25 and 2026-10-26

- The remaining ranges of that work were verified and merged (p01, p05, p07,
  p09, p10, p12, p13 and p15, the annex and gap ranges, and the grammar tests
  of Annex A), tests were added for the K.2, I.3 and N.2 headers and
  algorithms, assertion control, coverage, checkers and 1364 VPI
  compatibility, Icarus Verilog 13.0 was recorded as the oracle of 277
  standard-only tests that it reproduces, and a further pass over the existing
  tests in twelve ranges linked 341 more requirements.

## 2026-10-26

- The basic SVA formal set had 40 models. It is included in the current
  267-case catalogue.

## 2026-10-27

- The [Nightly test corrections and oracle review](nightly-suite-corrections-20261027.en.md)
  record the corrections made up to then.

## 2026-10-28

- The requirement ledger was reviewed as the denominator: 21 duplicate rows
  were merged into others, leaving 12,298 requirements, and the
  [denominator review](denominator-review-20261028.en.md) approved them. The
  reviewer was an AI, not an independent human.

## 2026-10-29

- **Manual verification:** [Check](https://github.com/kurochan001/kirimasim-tests/actions/runs/40805455107)
  succeeded, and [Nightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/40805499579)
  completed all five simulator jobs and published the
  [results snapshot](https://github.com/kurochan001/kirimasim-tests/blob/22e410125bba56d3783dd9f8a884dac332239ec7/README.md)
  for suite [`a594d659`](https://github.com/kurochan001/kirimasim-tests/commit/a594d659b947a7321ce5e252660ea6d376d813b3)
  at 12:55 JST (03:55 UTC). Lyra was built from
  [`ed9515d8eec1`](https://github.com/hankhsu1996/lyra/commit/ed9515d8eec105fdf74eecbd6abf83de268c1fe9).
  Matching tests / recorded results:
  - Icarus Verilog: **4,607 / 7,476**.
  - Verilator: **4,779 / 7,476**.
  - kirimasim: **5,076 / 7,476**.
  - Lyra: **5,501 / 7,476**.
  - Ghost: **6,095 / 7,744**.

  `differ`, `known difference` and `unsupported` results remain in the
  denominator. The first four runners exclude the 268 formal tests; Ghost
  selects the full catalogue.

## 2026-10-31

- The [archived README records](readme-records-20261101.md) retain the
  verified Nightly snapshot for this date, dated speed measurements, and
  the subsequent mailbox/event-rebinding additions and handoff references.

- `tools/run_ghost.py` now leaves out `:type: formal` tests, like the other
  simulation runners (issue #22). Earlier Ghost results count the 268 formal
  tests as failures. As the runner's fingerprint changed, the Ghost results
  saved earlier in `coverage/results/` no longer count as execution evidence
  for requirement coverage.
- Before the test corrections of issues #22 to #28 and #36 to #39 (as of
  2026-10-30), design coverage was 89.33% (10,986/12,298), execution coverage
  59.60% (7,330/12,298), or 51.00% (6,272/12,298) counting only Icarus
  Verilog, Verilator and SymbiYosys, and clauses 1 to 40 were at 87.40%
  (8,272/9,465) design coverage.

## 2026-11-01

- Paired all repository Markdown documentation in English and Japanese, including
  generated reports, test catalogs and historical handoffs. The
  [documentation index](README.md) provides both language links; the chapter
  exports also have English CSV counterparts.
- Replaced the README's dated run narratives and manual generator enumeration
  with current scope and links to the [archived records](readme-records-20261101.md)
  and the complete [generated catalog](generators.md).
- Added offline translation dictionaries and checks for paired publication,
  language links, technical literals and missing translations. See the
  [maintenance guide](../tools/doc_locales/README.md) for update procedures and
  translation provenance. Test inputs, expectations and saved simulator results
  were retained.
- Extended Nightly publication to generate English/Japanese result reports,
  coverage exports and charts from the same recorded execution data.

- Added the chapter 10×35 DPI/NBA P1 model: 144 legal rows reduced to 18 cases, 81 pairs, 48 targeted triples and four anchors. All 144 reference rows and the C ABI were checked independently; four faults were detected. Fixed Verilator seeds each have 14 pass and 4 known build failures. Latest kirimasim `1144b2acab1e` has 2,170 pass, 197 unsupported and the existing 6 fail across 2,373 cases; the preceding 2,355 outcomes and fingerprints are unchanged. See the [model and saved evidence](interaction-verification.en.md#dpi-copyback-and-nba-capture).

- Added the chapter 8×18 constraint-inheritance P1 model: 96 legal rows reduced to 13 cases, retaining 70 pairs, 40 targeted triples and four anchors. Independent named-block checks cover all 96 rows, with two passing controls and five detected faults. Both fixed Verilator seeds pass all 13 tests. Latest kirimasim `1144b2acab1e` records 2,170 pass, 210 unsupported and the existing 6 fail across 2,386 cases; the preceding 2,373 outcomes/fingerprints are unchanged. See [model and evidence](interaction-verification.en.md#constraint-inheritance-and-failure-retention).

- Added the chapter 14×16 clocking/assertion P1 model: 288 legal rows reduced to 18 cases, retaining 109 pairs, 50 targeted triples and four anchors. Independent timelines cover all 288 rows; two controls pass and five faults are detected. Both fixed Verilator seeds pass all 18 tests. Latest kirimasim `1144b2acab1e` records 2,170 pass, 228 unsupported and the existing 6 fail across 2,404 cases; the preceding 2,386 outcomes/fingerprints are unchanged. See [model and evidence](interaction-verification.en.md#clocking-inputs-and-assertion-clocks).

- Added the chapter 7×35 DPI open-array P1 model: 168 legal rows reduced to 30, retaining 100 pairs, 72 targeted triples and four anchors. Independent expectations and the real C helper against a test ABI agree on all rows at two output initialization poisons; one fixed-tool control passes and five faults are detected. Both fixed Verilator seeds pass 18 static-array cases; 12 dynamic-array/queue cases have known build failures. Latest kirimasim `f2d9a1136576` records 2,170 pass, 258 unsupported and the existing 6 fail across 2,434 cases, preserving all previous 2,404 records. Separate parsing accepts 24 new cases and rejects 6 queue cases during type matching. All registered P1 candidates have moved into finite models; unreviewed pairs remain. See [model and evidence](interaction-verification.en.md#dpi-open-array-shape-and-copyback).

- Added the chapter 7×8 class-array P2 model: 240 legal rows reduced to 18, retaining 108 pairs, 60 targeted triples and four anchors. Independent object graphs agree on all rows; two controls pass and six faults are detected. Both fixed Verilator seeds pass all 18 cases. Latest kirimasim `f2d9a1136576` records 2,176 pass, 270 unsupported and the existing 6 fail across 2,452 cases, preserving all previous 2,434 records. All new cases parse successfully; 6 fixed-array cases pass and 12 dynamic-array/queue cases encounter unsupported operations. See [model and evidence](interaction-verification.en.md#class-array-storage-and-shared-elements).

- Added the chapter 21×28 strength-format P2 model: 180 legal rows reduced to 31, retaining 87 pairs, 78 targeted triples and four anchors. Independent drive-resolution tables agree on all rows; three API controls pass and five faults are detected. Fixed Icarus Verilog 13.0 passes all 31 cases. Latest kirimasim `f2d9a1136576` records 2,176 pass, 301 unsupported and the existing 6 fail across 2,483 cases, preserving all previous 2,452 records. All new cases parse successfully but encounter unsupported `%v`. See [model and evidence](interaction-verification.en.md#resolved-strength-formatting).

- Added the chapter 8×25 class/virtual-interface P2 model: 192 legal rows reduced to 13, retaining 96 pairs, 48 targeted triples and four anchors. Independent binding graphs agree on all rows; three controls pass and six faults are detected. Both fixed Verilator seeds pass all 13 cases. Latest kirimasim `80859f34f0aa` records 2,207 pass, 283 unsupported and the existing 6 fail across 2,496 cases. All preceding 2,483 inputs are unchanged; 31 strength-format cases improve from unsupported to pass and the other 2,452 outcomes are unchanged. All new cases parse but encounter unsupported class-held virtual-interface types. There are 93 chapter pairs and 47 models with their full selection PASS. See [model and evidence](interaction-verification.en.md#class-virtual-interface-rebinding).

- Added the chapter 9×14 clocking-iff P2 model: 288 legal rows reduced to 12, retaining 109 pairs, 44 targeted triples and four anchors. Independent event queues agree on all rows; three auxiliary controls pass and six faults are detected. Each fixed Verilator seed passes 4 scalar-guard cases; 8 original vector cases have internal build errors. Two auxiliary vector controls use explicit reduction OR, separate from original-case results. Latest kirimasim `80859f34f0aa` records 2,207 pass, 295 unsupported and the existing 6 fail across 2,508 cases, preserving all preceding 2,496 records. The new cases parse but encounter unsupported guarded clocking events. See [model and evidence](interaction-verification.en.md#clocking-event-guards-and-held-samples).

## 2026-11-02

- Added 18 cases in the chapter 7×20 P2 associative-query model, retaining all 93 pairs, 54 targeted triples and four anchors from 216 legal rows. Independent calculations agree on all 216 rows, and selected expectations distinguish six Python specification-model mutations; these are not executed SV faults. Both fixed Verilator seeds have output differences on all 18 cases; fixed Icarus rejects the builds. Every oracle remains spec. Latest kirimasim `80859f34f0aa` records 2,207 pass, 313 unsupported and the existing 6 fail across 2,526 cases; all 2,508 preceding records are unchanged. All new cases parse but use unsupported typed associative-array variables. There are 95 chapter pairs and 47 models passing their full selection. See [model and evidence](interaction-verification.en.md#associative-array-domains-and-allocation).

- Added 13 cases in the chapter 7×18 P2 reduction-constraint model, retaining all 96 pairs, 40 targeted triples and four anchors from 192 legal rows. Independent calculations agree on every row; four fixed-array auxiliary controls and seven output-difference faults are verified. Controls add an element-type cast only to the observation assignment, and are neither original-case passes nor dynamic-size-retention qualification. Both fixed Verilator seeds differ on all 13 original cases; fixed Icarus rejects the builds. Latest kirimasim `80859f34f0aa` records 2,207 pass, 326 unsupported and the existing 6 fail; all 2,526 preceding records are unchanged. All new cases parse: 8 fixed cases encounter unsupported randomize, and 5 dynamic cases use unsupported class-array operations. Totals are 65 models, 2,539 cases and 96 chapter pairs, with 47 models passing their full selection. See [design and evidence](interaction-verification.en.md#array-reduction-constraints-and-retention).

- Retained Check's fixed regressions and added three-profile, default-96-case model-based random comparisons to Nightly. A dedicated artifact retains seeds, actual stimuli, SV/expectations/output, commits and code fingerprints for single-case replay. Latest-verified build `866abf4d86d1` passes 448 samples and one saved-stimulus replay; an intentional wrong operator is detected by output difference after normal termination. Fixed Icarus 13.0 matches 12 samples. These do not increase fixed-suite counts, chapter pass counts or requirement coverage, and are distinct from execution success in CI. See [usage and scope](random-cross-verification.en.md).

## 2026-11-03

- Expanded the fixed suite to 10,672 tests, including 4,235 generated cases from 88 generators. Finite interactions reached
  79 models, 2,922 selected cases and 114 mapped chapter pairs. Triage was M114 / E3 / C2 / N117 / R584.
  The [follow-up record](cross-verification-followup.en.md) retains the inside and approved label-cancellation repairs,
  unchanged expectations and the original 11→9→4 failure history. On upstream `a682e19e`, 2,389 cases pass, 529 are unsupported
  and four config parameter-reset cases still fail; 52 models pass their full selection.
- Extended bounded random comparisons to thirteen profiles, preserving explicit legacy selections' reproducibility and the default 96-case budget.
  Retained immutable saved replay, optional exact-completed-job exploration admission, reference-drift reporting and same-stimulus comparisons.
  The [random guide](random-cross-verification.en.md) records the scope, saved manifests, code/build identities and failure-to-regression procedure.
  Array reduction reference qualification corrected singleton Z handling while retaining the original five prototype failures and separate replays.
- Paused profile additions and deepened four profiles across three seeds and 32 vectors/operations per case:
  [1,152 local passes](../coverage/interaction-qualification/random-stabilization-20261103.json), including 864 independently interpreted
  array/package programs. The other 288 packed-write programs used the existing execution/reference comparison.
  Local validation passed 901 tool tests and 13 consistency checks. Exploration found no new discrepancy to promote to fixed regression.
- [Check 41649940180](https://github.com/kurochan001/kirimasim-tests/actions/runs/41649940180) and
  [Nightly 41650010801](https://github.com/kurochan001/kirimasim-tests/actions/runs/41650010801) succeeded on suite `e8d991a9`,
  including all five Nightly simulator jobs and publication. Results were checked on 2026-11-04 JST.
  The formal kirimasim `d73d8922dfa2` run confirms all 2,922 finite inputs/statuses and separately records 96 valid random passes
  with seed `41650010801`. See the [dated checkpoint](nightly-results.en.md#previous-verified-checkpoint) for full fixed-suite outcomes,
  build fingerprints and the immutable published snapshot. Random results remain outside fixed counts and coverage.

## 2026-11-04

- [Check 41718590448](https://github.com/kurochan001/kirimasim-tests/actions/runs/41718590448) and
  [Nightly 41743702063](https://github.com/kurochan001/kirimasim-tests/actions/runs/41743702063) succeeded on suite `9926160a`;
  all five Nightly simulator jobs and publication succeeded. The report was generated at 03:25 UTC (12:25 JST).
- On kirimasim `9113955914d8`, the fixed suite recorded 7,868 pass, 2,403 unsupported and 133 fail.
  Five ordinary Chapter 30 specify-condition tests improved from unsupported to pass; the other statuses and all 10,404 input fingerprints were unchanged.
  Those five tests are outside the finite selection, whose 2,922 inputs and statuses remain 2,389 pass, 529 unsupported and four fail.
  The mapping remains 79 models / 114 chapter pairs, with 52 full-selection-pass models; the chapter CSV source remains the saved cross79 run.
- Thirteen-profile random comparisons actually executed 96 cases with new seed/run ID `41743702063`, all valid passes on separately rebuilt core
  `9113955914d878437074f0e3b86a8dca38438080`. Saved-SV independent checks cover 14 array and eight package programs from this run.
  The [new verification record](../coverage/interaction-qualification/formal-ci-9926160a-20261104.json) retains artifact/build fingerprints and fixed status observations;
  the previous record is unchanged. These documentation checks read saved evidence without executing a simulator again or adding coverage.

- Added the previously unassessed Chapters 8×26 [class method/package lookup model](interaction-verification.en.md#class-method-package-lookup):
  34 cases preserve 244 pairs, 110 targeted triples and six anchors from 3,264 legal rows. Independent interpretation agrees on all rows;
  four native controls and eight actual SV faults terminate normally, and every fault is detected by output difference.
  Latest-main kirimasim `9113955914d8` passes all 34 additions in one full 2,956-case run, with no changes to the preceding 2,922 inputs/statuses.
  Totals are 80 models, 115 chapter pairs and 53 full-selection-pass models; triage is M115 / E3 / C2 / N117 / R583.
  Fixed Verilator seeds 1/73 each record 18 pass and 16 known; fixed Icarus rejects all 34 builds. Only the 18 two-seed non-fourstate matches gain Verilator oracles.
  The suite now has 10,706 tests, including 4,269 generated by 89 generators. All 916 tool tests pass, including 15 new focused tests.
  The core is unchanged; new cases remain separate from formal CI, random profiles and requirement bindings.

## 2026-11-05

- Added the [generated-subroutine/array model](interaction-verification.en.md#generated-subroutine-binding) for previously unassessed Chapters 13×27 and 7×27,
  also strengthening 7×13. All 2,304 rows are legal; 36 selected tests retain 228 pairs, 112 targeted triples and six anchors.
  Independent elaboration/interpretation agrees on all rows; four native controls and nine real SV faults exit normally, with every fault detected by output difference.
- A fresh upstream-main fetch/configure/build on kirimasim `162222153c57` passes all 36 additions in one full 2,992-case cross run.
  All preceding 2,956 input fingerprints and statuses are unchanged. Totals are 81 models / 117 chapter pairs / 54 full-selection-pass models;
  native outcomes are 2,459 pass, 529 unsupported and four existing config failures. Triage is M117 / E3 / C2 / N117 / R581.
- Pinned Icarus 13.0 matches all 36 and supplies their oracles. Pinned Verilator seeds 1/73 each record 11 pass and 25 known,
  including one known-value signed task-copy-out difference. Full-output original and function-control replays preserve the same expectation;
  both tools match the function counterpart. No simulator source was inspected or expectation weakened.
- The suite has 10,742 tests, including 4,305 generated cases from 90 generators. All 932 tool tests pass, including 16 new focused tests.
  Check on baseline `fd140002` passed before this addition; the new cases remain outside formal Check/Nightly.
  Random profiles, requirement bindings and core source are unchanged.

- Added the [class conditional-return model](interaction-verification.en.md#class-conditional-return) for unreviewed 8×11 and 8×12.
  All 1,296 rows are legal; 36 cases retain 183 pair targets, 135 targeted triples and six anchors. Independent SV interpretation agrees on all rows;
  five normal native controls and nine real source faults validate the observations. The 8×12 mapping uses only 24 if/case cases.
- A fresh upstream `162222153c57` build passes all 36 in one complete 3,028-case run. The preceding 2,992 input fingerprints/statuses are unchanged.
  Totals are 82 models / 119 mapped pairs / 55 full-selection-pass models; 2,495 pass, 529 unsupported and four existing config failures.
  Triage is M119 / E3 / C2 / N117 / R579. Suite totals are 10,778 tests and 4,341 generated cases from 91 generators.
- Fixed Verilator seeds 1/73 each give 12 pass and 24 known; only the known-input passes receive oracles. Icarus rejects all 36 class-handle comparisons.
  Representative full X outputs, Z diagnostics and unchanged expectations are preserved. External four-state verification of the X/Z inputs is unconfirmed.
  Random profiles, requirement bindings, old tests and core source remain unchanged; formal Check/Nightly for the new cases have not run.

- Added generated-process loop transfers for previously unreviewed 12×27 and 9×27, strengthening 7×27.
  All 6,912 rows are legal; 36 retain 293 pairs, 160 targeted triples and six anchors. Independent actual-SV interpretation agrees on all rows;
  five native controls and nine source faults exit normally and every fault is detected by output difference.
- A fresh main `50a897dee62a` build records 2,531 pass / 529 unsupported / four existing config failures in one 3,064-case run.
  All 36 additions parse/pass, and preceding 3,028 inputs/statuses are unchanged. Totals: 83 models / 121 pairs / 56 full-selection-pass models;
  M121 / E3 / C2 / N117 / R577. Suite: 10,814 tests, including 4,377 generated tests from 92 generators.
- Fixed Icarus matches 31, including 19 X/Z cases; five repeat-count-one inputs retain build rejections. Both independently interpreted count-three controls match.
  Verilator seeds 1/73 each give 12 pass / 24 known. Register 31 Icarus oracles and retain 12 matching known-input Verilator oracles.
- Verified formal Check/Nightly/publish on baseline 19cd790a: fixed 7,975 pass / 2,402 unsupported / 133 fail; all preceding 3,028 finite outcomes match cross82;
  all 96 random cases are valid passes on separately refreshed core 50a897dee62a. New loop cases have not run in formal CI.
  Core source, existing tests/expectations, requirement bindings and thirteen random profiles remain unchanged.
  All 964 tool tests pass, including 16 new focused tests.

- Added the [interface array-query model](interaction-verification.en.md#interface-array-query-walk) for unreviewed 7×25, 20×25 and 13×20.
  All 4,608 rows are legal; 36 retain 274 pairs, 96 targeted triples and six anchors. Independently interpret every row;
  five normal controls and nine real source faults exit normally, with every fault detected by output difference.
- Freshly fetched/configured/built main `50a897dee62a` executes one full 3,100-case snapshot: 2,567 pass / 529 unsupported / four existing config failures.
  All 36 additions parse/pass, and preceding 3,064 inputs/statuses are unchanged. Totals: 84 models / 124 chapter pairs / 57 full-selection-pass models;
  triage M124 / E3 / C2 / N117 / R574.
- Pinned Icarus matches all 36, including X/Z, and supplies their oracles. Both Verilator seeds match the twelve known-input cases.
  Overall, seed 1 records 12 pass / 24 known and seed 73 13 pass / 23 known. The incidental extra bit/X match does not validate four-state behavior or obtain a Verilator oracle.
- Suite totals are 10,850 tests, including 4,413 generated cases from 93 generators. Existing regressions/expectations, requirement bindings, core code and thirteen random profiles are unchanged.
  Verified formal Check/Nightly baseline remains 19cd790a; the combined 72 generated-loop/interface-query cases have not run in formal CI.
  All 980 tool tests pass, including sixteen new focused tests.

- Added the [typed-constant/generate model](interaction-verification.en.md#generated-constant-expression-shape) for unreviewed 11×27 and 20×27.
  All 6,912 rows are legal; 36 retain 297 pairs, 132 targeted triples and six anchors. All independent interpretations agree;
  five normal controls and nine actual SV faults exit normally and every fault is detected by output difference.
- Freshly fetched/configured/built main `92001039e896` executes one full 3,136-case snapshot: 2,603 pass / 529 unsupported / four existing config failures.
  All 36 additions parse/pass; preceding 3,100 inputs/statuses are unchanged. Totals: 85 models / 126 chapter pairs / 58 full-selection-pass models;
  triage M126 / E3 / C2 / N117 / R572.
- Pinned Icarus matches all 36 including X/Z and supplies their oracles. Verilator seeds 1/73 each give 12 pass / 24 known; only twelve known-input cases obtain its oracles.
- Suite totals are 10,886 tests, including 4,449 generated cases from 94 generators. Existing inputs/expectations, requirement bindings, core code and thirteen random profiles are unchanged.
  Verified successful Check on baseline 8df0dde9. Formal Nightly remains 19cd790a; the new 36 cases have not run in Check/Nightly.
  All 997 tool tests pass, including seventeen new focused tests.

- Added [formatted scanning/partial writes](interaction-verification.en.md#formatted-scan-partial-write) for 11×21 and 20×21.
  Select 36 of 5,760 legal representatives, retaining 292 pairs, 142 targeted triples and six anchors. Validate independent interpretation, six normal controls and nine real SV faults.
- One full 3,172-case run on freshly fetched/built `6f5c69841228` records 2,639 pass / 529 unsupported / four existing config failures.
  All additions parse/pass and preceding 3,136 inputs/statuses are unchanged. Totals: 86 models / 128 chapter pairs / 59 full-selection-pass models;
  triage M128 / E3 / C2 / N117 / R570.
- Pinned Icarus gives 17 pass / 19 known; both Verilator seeds give 3 pass / 33 known. Retain original differences and separate same-stimulus literal controls without weakening expectations/classification.
  Map 24 part-select cases to 11×21 and twelve runtime-format cases to 20×21; full-model success requires all 36 together.
- Suite totals: 10,922 tests, including 4,485 generated cases from 95 generators. Requirement bindings, existing regressions, core code and thirteen random profiles are unchanged.
  The new 36 cases have not run in formal Check/Nightly.
  All 1,014 tool tests pass, including seventeen new focused tests.
  Verified successful Check on baseline d98d6e4c; the new 36 cases are outside that run.

### 2026-11-06

- Added 36 program-termination/automatic-task cases, independently interpreting all 3,456 actual SV programs and executing six normal controls plus nine source faults.
- One complete 3,208-case run on freshly fetched/built `6f5c69841228` records 2,675 pass / 529 unsupported / four existing config failures.
  Preceding 3,172 inputs/statuses are unchanged. Totals: 87 models / 130 chapter pairs / 60 full-selection-pass models; triage M130/E3/C2/N117/R568.
- Pinned Icarus records 6 pass / 30 known; Verilator records 36 known at both seeds. Only six matching Icarus cases obtain its oracle.
  Prior evidence/expectations/requirement bindings and thirteen random profiles are unchanged. Suite totals: 10,958, including 4,521 generated cases from 96 generators.
- Verified successful Check on baseline 9c39d865, covering the preceding 86-model suite's pinned comparisons/static checks.
  The new 36 cases have not run in formal Check/Nightly. See [design and evidence](interaction-verification.en.md#program-task-frame-lifetime).

### 2026-11-06 (package-query addition)

- Added 36 Chapter 20×26 cases, independently interpreting all 3,456 legal SV programs and executing six normal controls plus nine source faults.
- One complete 3,244-case run on freshly fetched/built `6f5c69841228` records 2,711 pass / 529 unsupported / four existing config failures.
  Preceding 3,208 inputs/statuses are unchanged. Totals: 88 models / 131 chapter pairs / 61 full-selection-pass models; triage M131/E3/C2/N117/R567.
- Pinned Icarus records 36 known; Verilator seed 1 records 12 pass / 24 known and seed 73 records 13 pass / 23 known.
  Only twelve known-input matches at both seeds obtain its oracle; accidental bit/X agreement does not qualify four-state behavior.
- Suite totals: 10,994, including 4,557 generated cases from 97 generators. Existing inputs/expectations/evidence/requirement bindings and thirteen random profiles are unchanged.
  These 36 cases have not run in formal Check/Nightly. See [design and evidence](interaction-verification.en.md#package-array-query-scope).

### 2026-11-06 (event-loop addition)

- Added Chapter 12×15, selecting 36 of 2,016 legal representative rows and independently interpreting saved SV with six normal controls and nine source faults.
- One complete 3,280-case run on `6f5c69841228` records 2,747 pass / 529 unsupported / four existing config failures. All additions pass; preceding 3,244 inputs/statuses are unchanged.
- Totals: 89 models / 132 pairs / 62 full-selection-pass models; triage M132/E3/C2/N117/R566.
  Pinned Icarus records 36 known; Verilator records 8 pass / 28 known at both seeds. Separate blocking-control matches do not count as original NBA passes.
- Suite totals: 11,030, including 4,593 generated cases from 98 generators. Requirement coverage and thirteen random profiles are unchanged; 1,068 tool tests pass.
  These additions have not run in formal Check/Nightly. See [design and evidence](interaction-verification.en.md#named-event-loop-transfer).

### 2026-11-07 (time-scope, literal and gate-array addition)

- Added the first models whose primary chapters are 3 and 5, and a gate-array model for chapter 28. 165 cases come from 19,080 legal rows, and 19 chapter pairs moved from R to M.
- One complete 3,445-case run on `60c26d7c8113`, built from the latest main, records 2,912 pass / 529 unsupported / four existing config failures. All 165 additions pass; preceding 3,280 inputs/statuses are unchanged.
- Totals: 92 models, 151 chapter pairs, 65 full-selection-pass models; triage M151/E3/C2/N117/R547.
  Pinned Icarus has 144 pass / 21 known and Verilator 38 pass / 127 known at both seeds.
- The literal expectation was wrong once; a run of all legal rows revealed it and it was corrected from the clause. The method now includes the all-row run.
- The suite has 11,193 tests, 4,758 generated from 101 generators. Requirement coverage and thirteen random profiles are unchanged.
  This addition has not run in formal Check/Nightly. See the [design and evidence](interaction-verification.en.md#time-scope-delay).

### 2026-11-07 (Issues #48 to #57)

- Five of the ten issues were mistakes in the tests and were fixed; the other five change no test. A script search found the mistake of #56 in seven more illegal-design tests.
- Design coverage stays at 10,980/12,298 and execution at 9,537/12,298. One requirement left the execution count until Ghost runs its changed test, and the time-format requirement joined it. The suite stays at 11,193 tests.
  These fixes have not yet run in Nightly. See the [decisions](issues-48-57-review-20261107.en.md).

### 2026-11-07 (macro, force/release and implicit-sensitivity addition)

- Added models for macro expansion, force and release, and implicit sensitivity. 247 cases come from 10,469 legal rows, and 17 chapter pairs moved from R to M.
- One complete 3,692-case run on `97d5b0001e7c`, built from the latest main, records 3,159 pass / 529 unsupported / four existing config failures. All 247 additions pass; preceding 3,445 inputs/statuses are unchanged.
- Totals: 95 models, 168 chapter pairs, 68 full-selection-pass models; triage M168/E3/C2/N117/R530.
  Pinned Icarus has 192 pass / 55 known and Verilator 179 pass / 68 known at both seeds.
- The suite has 11,440 tests, 5,005 generated from 104 generators. Requirement coverage and thirteen random profiles are unchanged.
  This addition has not run in formal Check/Nightly. See the [design and evidence](interaction-verification.en.md#macro-expansion-context).

### 2026-11-07 (interface-expression, loop-control and literal-format addition)

- Added models for interface members, loop control and scheduling regions, and literal forms and display formats. 195 cases come from 4,883 legal rows, and five chapter pairs moved from R to M.
- One complete 3,887-case run on `6e32b04ed6ec`, built from the latest main, records 3,404 pass / 479 unsupported / four existing config failures. All 195 additions pass; preceding 3,692 inputs are unchanged, and 50 cases moved from unsupported to pass.
- Totals: 98 models, 173 chapter pairs, 74 full-selection-pass models; triage M173/E3/C2/N117/R525.
  Pinned Icarus has 134 pass / 61 known and Verilator 188 pass / 7 known at both seeds.
- The suite has 11,635 tests, 5,200 generated from 107 generators. Requirement coverage and thirteen random profiles are unchanged.
  This addition has not run in formal Check/Nightly. See the [design and evidence](interaction-verification.en.md#interface-member-expression).

### 2026-11-07 (parameter-override, assertion-query and literal-argument addition)

- Added models for parameter overrides and types, bit vector functions in assertions, and literal arguments and conversion. 136 cases come from 1,174 legal rows, and four chapter pairs moved from R to M.
- One complete 4,023-case run on `eee8cd16ba1d`, built from the latest main, records 3,536 pass / 479 unsupported / eight fail. Of the 136 additions, the four where `defparam` gets the type and range wrong fail; preceding 3,887 inputs and statuses are unchanged.
- Totals: 101 models, 177 chapter pairs, 76 full-selection-pass models; triage M177/E3/C2/N117/R521.
  Pinned Icarus has 111 pass / 25 known and Verilator 111 pass / 25 known at both seeds.
- The suite has 11,771 tests, 5,336 generated from 110 generators. Requirement coverage and thirteen random profiles are unchanged.
  Concurrent assertions were added to the [candidates waiting for kirimasim](cross-verification-followup.en.md#models-waiting-for-kirimasim). This addition has not run in formal Check/Nightly. See the [design and evidence](interaction-verification.en.md#parameter-override-type).

### 2026-11-08 (hierarchical-process-control, %m and array-query-loop addition)

- Added models for process control through hierarchical names, hierarchical names printed by %m, and array query functions and loops. 147 cases come from 869 legal rows, and four chapter pairs moved from R to M.
- One complete 4,170-case run on `28c6c1a1cb83`, built from the latest main, records 3,683 pass / 479 unsupported / eight fail. All 147 additions pass; preceding 4,023 inputs and statuses are unchanged.
- Totals: 104 models, 181 chapter pairs, 79 full-selection-pass models; triage M181/E3/C2/N117/R517.
  Pinned Icarus has 95 pass / 52 known and Verilator 136 pass / 11 known at both seeds.
- The suite has 11,920 tests, 5,483 generated from 113 generators. Requirement coverage and thirteen random profiles are unchanged.
  The four [candidates waiting for kirimasim](cross-verification-followup.en.md#models-waiting-for-kirimasim) are still unimplemented. This addition has not run in formal Check/Nightly. See the [design and evidence](interaction-verification.en.md#hierarchical-process-control).

### 2026-11-08 (delay-value, package-lookup and escaped-name addition)

- Added models for how a delay value is written, package name lookup and escaped identifier binding. 126 cases come from 496 legal rows, and four chapter pairs moved from R to M.
- One complete 4,296-case run on `28c6c1a1cb83` records 3,809 pass / 479 unsupported / eight fail. All 126 additions pass; preceding 4,170 inputs and statuses are unchanged.
- Totals: 107 models, 185 chapter pairs, 82 full-selection-pass models; triage M185/E3/C2/N117/R513.
  Pinned Icarus has 126 pass; Verilator has 112 pass / 14 known at seed 1 and 109 pass / 17 known at seed 73.
- The suite has 12,046 tests, 5,609 generated from 116 generators. Requirement coverage and thirteen random profiles are unchanged.
  This addition has not run in formal Check/Nightly. See the [design and evidence](interaction-verification.en.md#delay-value-form).

### 2026-11-08 (scoped-class, case-literal and structure-literal addition)

- Added models for classes declared in modules and generate blocks, case item literal digits and structure literal keys. 120 cases come from 744 legal rows, and four chapter pairs moved from R to M.
- One complete 4,416-case run on `f029ddd0eee1`, built from the latest main, records 3,915 pass / 487 unsupported / 14 fail. 106 of the 120 additions pass, six fail on a kirimasim internal error and eight are unsupported; preceding 4,296 inputs and statuses are unchanged.
- Totals: 110 models, 189 chapter pairs, 83 full-selection-pass models; triage M189/E3/C2/N117/R509.
  Pinned Icarus has 29 pass / 91 known; Verilator has 63 pass / 57 known at both seeds 1 and 73.
- The suite has 12,166 tests, 5,729 generated from 119 generators. Requirement coverage and thirteen random profiles are unchanged.
  Cycle delays with synchronous drives, and clocking inputs bound to expressions, were added to the candidates waiting for kirimasim.
  This addition has not run in formal Check/Nightly. See the [design and evidence](interaction-verification.en.md#scoped-class-declaration).

<a id="2026-11-08-lyra-host-compiler"></a>

### 2026-11-08 (Lyra host compiler)

- The Lyra job of the Nightly runs on [2026-11-07](https://github.com/kurochan001/kirimasim-tests/actions/runs/42313961551) and [2026-11-08](https://github.com/kurochan001/kirimasim-tests/actions/runs/42422374691) reached the 6-hour limit. Since Lyra `4872d420`, almost every test failed with "compiling 'sv_esc_std.cpp' failed", and each test built the std package again. Lyra's own CI passed at those commits, and the run of 2026-11-06 on `3ee7454c` had no such failure.
- A [first diagnosis](https://github.com/kurochan001/kirimasim-tests/actions/runs/42461858263) on the cached builds found the C++ compiler's error: Lyra's runtime uses `std::expected`, which the runner's clang 18 does not find in libstdc++ 13. The 6 GB address-space limit of the job made no difference (peak memory about 380 MB).
- A [second diagnosis](https://github.com/kurochan001/kirimasim-tests/actions/runs/42462621481) ran the 200 tests of chapter 10 on `b9c9a061` with the runner's GCC 13.3 and with clang 20, the release Lyra's own CI installs. Both gave 185 matches, six failures and nine unsupported, the same tests as on 2026-11-06.
- The Nightly job now gives `--cxx c++` to `tools/run_lyra.py`, which passes it on to `lyra run` and records the compiler and its version in the results. When Lyra cannot compile what it generated, the reason of the failure also gives the first error of the C++ compiler. The diagnosis workflow was removed.

### 2026-11-08 (string replication operand)

- kirimasim `8ed1c0d5` reads 11.4.12.2 as converting an int operand of a string replication to string and accepts `{2{s, k}}`, which Table 6-9 in 6.16 makes an error; Icarus 13.0 and Verilator 5.052 accept it too.
  A test cannot accept both a compile error and a pass, so `ch6/test_illegal_string_replication_int_operand`, which tested this rule alone, was removed and the disagreement recorded in the [simulator differences](simulator-differences.md#string-replication-int-operand).
- `SV2023-6.16-EXTRACT-REPLICATION-OPERANDS` lost its only witness and its mapping was withdrawn. Design coverage becomes 10,979/12,298 (89.27%), and clauses 1 to 40 8,267/9,465 (87.34%).
  Execution coverage is 9,535/12,298 (77.53%); the README had kept 9,537 since 89df6e9b, which had already changed it.
- The suite has 12,165 tests and 1,929 illegal designs.

### 2026-11-08 (slang regression on program subroutine calls)

- kirimasim `f029ddd0` updates slang from `d02b7cda` to `6fbb158f`, and since then accepts a module that calls a program task, which 24.5 makes an error; `33b93822` still reports it. `ch24/test_illegal_module_calls_program_task` keeps its expectation, and the regression is recorded in the [simulator differences](simulator-differences.md#slang-program-subroutine-call).

### 2026-11-08 (Nightly run after the Lyra fix)

- A [manual Nightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/42477954992) ran on `36ba5dd1`. kirimasim `33cee3fa2f0d`, built with GCC 13.3, matches 9,417 of 11,897 tests. The six scoped-class cases end with exit code 3 there too, as they do on macOS ([details](interaction-verification.en.md#scoped-class-declaration)).
- The first attempt of the Lyra job found no cached build of Lyra `ed6c62dc` and stopped when Bazel timed out downloading `bazel-lib` from GitHub. The re-run of that job built Lyra in 85 minutes and ran the suite with GCC 13.3 in 4 hours 20 minutes, using 5 hours 47 minutes of the job's 6-hour limit.
- Lyra matches 9,674 of 11,897 tests, with 1,600 unsupported and 623 failures. Of the 10,723 tests also run on 2026-11-06 (`3ee7454c`), every test that passed then passes now, and 143 more pass (135 unsupported and 8 failing before).
- Because the Lyra job was re-run, the publish job ran twice, and the results history lists this run twice; the second row includes Lyra.

### 2026-11-09 (execution coverage without Ghost)

- An external review found that 3,271 of the 9,535 executed requirements rest on Ghost's results alone. Ghost is a private build, so third parties cannot reproduce them.
- `tools/behavior_coverage.py` now also counts the requirements that pass on Icarus Verilog, Verilator or SymbiYosys, as a whole and by chapter: 6,264/12,298 (50.94%). The summary, the detailed report, the README and the FAQ show it beside the union over every environment. Which figure leads is still to be decided, so the existing figures stay as they are.

### 2026-11-09 (review candidates for expected results)

- The same review asked for a list of the tests whose expectations rest only on the reading of the standard. `tools/review_candidates.py` reads the latest results of Icarus Verilog, Verilator, kirimasim, Lyra and Ghost and lists spec-only tests failing on Ghost, kirimasim and Lyra; spec-only tests passing on kirimasim alone; other spec-only tests passing nowhere; tests with a release oracle failing on both Ghost and Lyra; and clauses whose citing tests are all spec only.
- The publish job of the Nightly writes the list to the results branch. [Review candidates](review-candidates.en.md) explains it, the order of review and how reviews are recorded. On the results of 2026-11-08 the five counts are 30, 21, 92, 41 and 196 (with Lyra's re-run, 30, 15, 92, 75 and 196).

### 2026-11-09 (results of a simulator without a runner)

- The results branch still held the results of a simulator that is no longer compared and whose results are not to be published: one file in `latest/`, its entries in six runs of `history.json`, and two execution snapshots in `behavior-history.json`.
- `tools/results_history.py` now keeps only the simulators that have a runner and those in `RETIRED` (nvc): `update` and `render` drop any other from `history.json` and `latest/`. `tools/behavior_coverage.py` drops their execution snapshots from the behavior history and records how many in the run's `dropped_snapshots`, leaving its counts as they were measured.
- A commit of the results branch removed the existing records. The branch's earlier commits were not rewritten.

### 2026-11-09 (review of spec-only tests)

- The 30 spec-only tests failing on Ghost, kirimasim and Lyra and the 21 spec-only tests passing on kirimasim alone were checked against the standard; the [review](spec-only-review-20261109.en.md) records each finding. 45 expectations are right. Six tests were fixed:
  - `ch10/test_syntax_assignment_pattern_forms`: 10.9 allows an assignment pattern on one side of an assignment only when the other side has a self-determined type, so the right sides of its two lvalue patterns are now typed; 6.21 needs `static` on `tr`. The expected output is unchanged.
  - `ch16/test_deferred_flush_points`: by 9.2.2.2.1 and 9.2.2.3 an always_latch does not resume on its own write of `lq`, so its check now reads a continuous copy of `lq` and the block resumes and flushes (16.4.2). The expected output is unchanged.
  - `ch16/test_syntax_deferred_immediate_assertions`: by 16.4 a deferred assertion evaluates its expression and by-value action arguments when it is reached; the test assumed later evaluation and was rewritten.
  - `ch23/test_syntax_port_expression_and_explicit_ports`: a variable driven through an input port cannot have an initializer (10.3.2, 6.5), and `%h` of an 8-bit value prints two digits (21.2.1.3), so the expected line is now `explicit: hi=0a lo=05 low=3`.
  - `ch20/test_array_query_types_and_invalid` and `ch33/test_config_declaration_grammar_forms`: the standard disagrees with itself on `$dimensions(string)` (20.7, 6.16) and on parameter assignments in a use clause (Syntax 33-4 and A.1.5 against the examples of 33.4.3). Both constructs were left out and recorded in the [simulator differences](simulator-differences.md#dimensions-of-string-type).
- The 28 requirement mappings that rest on these tests have new quoted strings, observations and input digests. The requirement coverage figures do not change.

### 2026-11-09 (requirement mappings of chapters 4, 14, 24, 25, 33 and 40)

- The external review asked to finish mapping existing tests for chapters 4, 14, 24 and 25 (scheduling, clocking blocks, programs, interfaces), which UVM builds on, to add tests for what remains, and to sort out chapters 33 and 40.
- 52 requirements were mapped to existing tests, and 50 more to 56 new tests (33 legal, 23 illegal) in chapters 4, 14, 15, 24, 25, 33 and 40. Design coverage rises from 89.27% to 90.10% (11,081/12,298), execution coverage from 77.53% to 78.00% (9,592/12,298), and execution coverage without Ghost from 50.94% to 51.11% (6,285/12,298). By chapter, design coverage is now 82.2% for chapter 4 (was 74.8%), 96.6% for 14 (67.8%), 86.2% for 24 (55.2%), 84.1% for 25 (68.3%), 63.5% for 33 (47.6%) and 95.3% for 40 (64.1%).
- AI reviews independent of the authors found one wrong new test, seven contested and one doubtful. The wrong one and three contested ones were fixed and the other five left out. The new and changed tests ran on Icarus Verilog 13.0, Verilator 5.052 (seeds 1 and 73) and kirimasim `33cee3fa`: `coverage/results/weak-chapters-20261109-*.json`.
- Six existing ch14 tests were fixed. The four illegal tests of clocking block placement never declared `clk`, so an undeclared-identifier error fell on the expected line. `test_clocking_input_skew_fractional` used the real number 2.5 as a skew, which 14.3 does not allow; it is now `2.5ns`. `test_clocking_input_step_skew` described 1step as sampling in the Observed region and could not tell the two apart; 1step takes the value at the end of the previous time step, and `d` now also changes in the time step of the edge.
- Left for later: requirements that existing tests observe but whose clause they do not cite (citing it changes their inputs, which would make Ghost's saved results stale), and five run-time errors (put, get and try_get with a negative count, a missing extern forkjoin definition, a null virtual interface). Their new tests are in the suite, but their requirement rows are of the error kind, which maps only to illegal-design tests.
- The three new chapter 4 tests of region order use `$sampled` outside the single-clock static model of the SVA reference evaluator, so its M4 inventory defers them with a reason.
- [Clauses 33 and 40](clauses-33-40-testability-20261109.en.md) records what the standard fixes and what it leaves to tools, and which requirements this suite's format can test.
- kirimasim `33cee3fa` differs from the standard in two new tests: slang gives a nested module no default clocking from its enclosing module (14.12), and a call through a modport import uses the definition's default argument instead of the prototype's (25.7).

### 2026-11-09 (tests for IEEE 1800-2023 additions)

- The external review counted few tests for some additions of IEEE 1800-2023. 47 tests were added, 23 legal and 24 illegal: triple-quoted strings in macros (2 legal, 2 illegal), `$stacktrace` (2, 1), restricted type parameters (2, 2), `map()` (2, 2), `ref static` (4, 4), `solve ... before` with an array's size (2, 3), `disable soft` with an array's size (2, 2), `rand real` (2, 2), tolerance ranges (3, 3) and `covergroup extends` (2, 3). Each of these additions now has at least three legal tests and two illegal tests.
- The expectations come from the standard, and a second AI review, independent of the author, found all 47 right. Verilator 5.052 reproduces 7 of them with seeds 1 and 73, which now list `verilator@5.052`; the results are `coverage/results/additions2023-20261109-*.json`.
- kirimasim `33cee3fa` matches 29, does not support 15 and fails 3: it prints the stack for `void'($stacktrace)`, rejects a member of a static unpacked structure as a `ref static` actual, and stops with an internal error (exit code 3) on a range in a `unique` list.
- The four new tests in `tests/ch22` change the input digest of the include tests there, whose digest covers the include directory. The eleven mapped ones were rerun on Icarus Verilog 13.0 and Verilator 5.052 (`coverage/results/ch22-rehash-20261109-*.json`), which also adds two requirements to the execution coverage without Ghost: 6,287/12,298 (51.12%).

<a id="2026-11-09-lyra-build-job"></a>

### 2026-11-09 (Lyra build job)

- In the [Nightly of 2026-11-09](https://github.com/kurochan001/kirimasim-tests/actions/runs/42532762726) on `9eab9bf2`, the Lyra job found no cached build of Lyra `927308a2` and built it in 1 hour 32 minutes. The fixed tests then took 1 hour 50 minutes, and the job reached its 6-hour limit while running the generated tests of `tests/gen/ch8`. That run has no Lyra results; Icarus, Verilator, kirimasim and Ghost were recorded.
- The build now has a job of its own, `lyra-build`, which resolves Lyra's main, builds an uncached commit and saves it in the cache. The `lyra` job restores that build and runs the tests with the same SHA, so they keep the whole 6-hour limit. How results are collected and recorded does not change.

### 2026-11-09 (Verilator differences of the new tests)

- The tests added on 2026-11-09 were checked against Verilator 5.052 with seeds 1 and 73. 18 of them show a departure from the standard and are listed in the [simulator differences](simulator-differences.md#tests-added-20261109): ten whose results differ and eight illegal designs that it accepts.
- Four others were left out: the two illegal `map()` designs of chapter 7 and the null virtual interface of chapter 25 report their error in a place or form that the standard leaves to tools, and `ch14/test_illegal_clocking_clockvar_continuous_assign` passes.

### 2026-11-09 (report of the listed differences)

- `tools/differences_status.py` paired backticks one by one, so a code span such as `` `define `` made it miss the test names after it on the same line. It now reads code spans as Markdown does. Twelve tests that the list names now count: `ch22/test_undefineall`, nine other chapter 22 tests of compiler directives and two chapter 6 tests of implicit nets. They now appear in the [report on master](https://github.com/kurochan001/kirimasim-tests/blob/results/differences-on-master.md); none drops out.

### 2026-11-09 (execution coverage without Ghost first)

- The README, the FAQ (Q16) and the generated behavior summary now lead with the execution coverage from the tools anyone can reproduce (Icarus Verilog, Verilator and SymbiYosys), 51.12% (6,287/12,298), and give the union with Ghost, 78.00% (9,592/12,298), beside it. The figures and how they are counted do not change.

### 2026-11-09 (run-time error requirements)

- Five requirements whose errors are reported while the design runs had the error kind, which maps only to illegal designs with `:should_fail_because:`: a negative key count of a semaphore's put, get and try_get (15.3.2, 15.3.3, 15.3.4), a call of an extern forkjoin task with no definition (25.7.4), and a reference through a null virtual interface (25.9). They are now normal requirements, like 6.24.2, 8.16 and 19.5.6, whose run-time errors are tested with `:expected_stderr_regex:`.
- Each is now mapped to its test added and reviewed on 2026-11-09. The baseline of `coverage/behaviors.json` was written again with this reason, as the kind is part of each requirement's contract, so the denominator digest changes; the 12,298 rows do not.
- Design coverage rises from 90.10% to 90.14% (11,086/12,298), and 88.47% (8,374/9,465) for clauses 1 to 40. Execution coverage does not change: no saved run of a pinned release passes these tests yet.

<a id="2026-11-09-slang-reference"></a>

### 2026-11-09 (slang reference)

- `tools/run_slang.py` runs the slang driver on the tests of the suite. The driver is built from the commit that kirimasim pins, `6fbb158f` for kirimasim `2b05349e`. Its verdicts help to diagnose and are not counted anywhere: kirimasim and Lyra share slang, so it is not an oracle. See the [slang reference](slang-reference.en.md).
- The record of 2026-11-09 is `coverage/slang/slang-6fbb158f-20261109.json`. slang rejects 1,833 of the 1,976 illegal tests at the marked line and accepts 143. It rejects 53 of the 9,525 legal tests without `:vpi_c:`, and 351 of the 499 with it, mostly at a system task that their C code registers.
- On the illegal tests, kirimasim `2b05349e` exits with code 3 on two that slang rejects at the line, rejects seven that slang accepts with checks of its own, and accepts 48 that slang accepts.
- The 53 legal tests were checked against the standard. One test is wrong: `ch3/test_compilation_unit_shared_across_files` takes a tool-specific choice of 3.12.1 as a rule. slang is stricter than the standard for 48, and 4 are unclear. No test was changed.

### 2026-11-11 (use model of the compilation-unit test)

- `ch3/test_compilation_unit_shared_across_files` took "all files of one command line form one compilation unit" as a rule. 3.12.1 leaves the choice to the tool and requires both use models: a) one unit for all files of a command line, b) one unit for each file. The test now says `:compilation_unit: single`: it holds when use model a) is chosen. Its expected output does not change.
- `:compilation_unit:` is a new optional metadata field; `tools/lint_metadata.py` accepts only `single`. Icarus Verilog and Verilator take use model a) by default. `tools/run_slang.py` gives slang `--single-unit` for such a test. The runners of kirimasim, Lyra and Ghost are not changed and pass no option for it.
- The change makes the saved results of this test stale, and those of `ch3/test_include_text_joins_compilation_unit`, whose inputs include the files of `tests/ch3`. Both were run again on Icarus Verilog 13.0 and Verilator 5.052 (seeds 1 and 73) and pass; the results are `coverage/results/compilation-unit-20261111-*.json`. kirimasim, Ghost and slang were not run again.
- The figures do not change: design coverage 90.14% (11,086/12,298), execution coverage 51.12% (6,287/12,298), and 78.00% (9,592/12,298) with Ghost.

### 2026-11-11 (repository review: documents and report tools)

- A review of the repository found statements that later changes had made untrue, and they were corrected in both languages. The Nightly has seven jobs. The results history keeps only what `RETIRED` in `tools/results_history.py` names. The README lists `tools/run_slang.py`, `tools/review_candidates.py`, their documents, `coverage/slang/` and the metadata fields `:issue:` and `:combination_gap:`. The chapter CSVs come from the cross110 run, not cross89.
- Dated statements left the README and the head of the Nightly results page, which hold current information only. They said: the checkpoint checked on 2026-11-06 was the [Check](https://github.com/kurochan001/kirimasim-tests/actions/runs/42120289584) and the [Nightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/42136599265) on `67321079`, with the preceding 88-model suite and its record `coverage/interaction-qualification/handoff-ci-67321079-20261106.json` covering workflow and job conclusions only; and the latest verified Nightly of the random comparisons recorded 96 valid passes on kirimasim `50a897dee62a` with seed `41941310616`.
- The generated behavior summary gave one confirmed value with Ghost only; it now gives 51.12% without Ghost first and 78.00% with Ghost beside it. One English sentence had its two numbers swapped ("12268 of 5400 tests") and is corrected.
- Tools: `tools/differences_status.py` reads a runner's `--json` file, which has `generated_at` instead of `time`. The upper bound of the test-count chart follows the data (it was fixed at 12,000 for 12,268 tests). The generators fail on a test name that two of them produce. `tools/lint_metadata.py` reports an empty field, an `:expected_stderr_regex:` that does not compile and a `:name:` used twice; the seven existing pairs of equal names are recorded as known. The expected-output file `tests/ch17/test_checker_declaration_scopes.expected`, which never had a test, was removed. Two links that pointed outside the repository are plain text.

### 2026-11-11 (repository review: Nightly workflow)

- The Ghost job fetched its private sources with the checkout action, which masks the secret values but printed what it derived from them to the public log: the commit, the default branch and the number of files. Both fetches are now git commands whose output stays in a file on the runner.
- The test step of the Lyra job stops after 345 minutes and fails, so that the partial log is still uploaded; a job that reaches its own 360-minute limit is cancelled and uploads nothing.
- A simulator's job fails when its runner ends with a status above 1 or without its results file; before, `|| true` hid this and the publish job left the simulator out silently. A test that does not match still does not fail a job.
- The kirimasim job treats a failed `apt-get update` as a warning like the other jobs, the Icarus Verilog and Verilator jobs check the commit they resolve, and an unused variable is gone.
- The Ghost fetches and the step limit cannot be tried outside the workflow; the first Nightly after this change shows whether they work.

### 2026-11-11 (duplicate tests)

- A review found tests that differ from another test in the name and the header only. Three of them were removed: the suite has 12,265 tests (it had 12,268), 5,728 of them generated (5,729). Design coverage stays at 90.14% (11,086/12,298), and execution coverage at 51.12% without Ghost and 78.00% with it, because no removed test was mapped to a requirement.
- `tests/ch8/test_illegal_weak_reference_non_class.sv` was removed and `test_illegal_weak_reference_scalar_type.sv` kept. The kept test is the one mapped to the requirement of 8.30.1, and its `:oracle:` is `spec`; the removed test listed Icarus Verilog 13.0, although its own comment said that the error of that release does not count. The record in `coverage/test-matching-reviews.json` that withheld a mapping from the removed test for this reason went with it.
- `tests/ch16/test_formal_fusion.sv` was removed and `test_formal_f5_fusion.sv` kept. Both ran the formal case `fusion`; the kept test is the one mapped to the requirement of F.5.2.
- The `strength` generator drew the same bufif0 gate with the same two strengths twice, so `test_gen_strength_bufif0_05` equalled `test_gen_strength_bufif0_03`. The generator now leaves out a repeated draw. Only that test went away; the names and contents of the other generated tests did not change.
- Six pairs of generated cross tests stay. For width 1 the `lsb` and `msb` expressions of the model `edge_event_expression` select the same bit (five pairs), and for rank 3 with single-element dimensions the `down` and `mixed` bounds of `sv_dpi_array_queries` give the same ranges (one pair). All twelve tests are selected cases. Removing one needs a change of the model, which changes the selection (17 of the 64 cases of the edge model) and then needs a new complete kirimasim run of the selection.
- `tests/ch6/test_illegal_variable_referenced_before_declaration.sv` and `test_illegal_variable_used_before_declaration.sv` have the same code but cite different clauses and expect different messages; both stay.

### 2026-11-12 (runner fixes and re-saved evidence)

- The runners of Icarus Verilog, Verilator, kirimasim and Lyra changed. A run that a signal ends fails, even when it printed the expected output. On Icarus Verilog and Verilator, a compiler that a signal ends fails an illegal test; before, it counted as a rejection. An empty error output with a non-zero exit no longer raises an exception, and an error of a runner fails only the test it happened in. The VPI build and the compilation of Icarus Verilog have a limit of 300 seconds, and the build of Verilator 900 seconds.
- The reasons in the result files name no directory of the machine. A file of the repository is named relative to it; the temporary directory, the directory of the simulator and the home directory appear as `<tmp>`, `<icarus>` (or `<verilator>`, `<kirimasim>`, `<lyra>`) and `<home>`; a directory name that a simulator cut short appears as `<path>`. The runners of Ghost and SymbiYosys, `tools/suite_results.py` and `tools/normalize_output.py` did not change, so their saved results stay valid.
- Absolute paths were replaced in the strings of 43 tracked JSON files under `coverage/` (5,151 places on 5,050 lines): 31 in `results`, 3 in `interaction-results` and 9 in `interaction-qualification`. Statuses, hashes, versions and times did not change. Twelve files were left as they are, because other records hold their SHA-256: `interaction-results/cross25` to `cross29` for Verilator (10 files) and `interaction-qualification/formal-ci-*.json` (2 files). They name only a temporary directory or the checkout of the CI runner, no user name.
- The runner hashes changed, so all earlier results of Icarus Verilog, Verilator and kirimasim became stale. They were saved again on 2026-11-12: `coverage/results/full-20261112-*.json` (11,998 tests), `coverage/interaction-results/full-20261112-*.json` (4,416 selected cases on kirimasim `7de185f776a1`; 4,690 available cases on Icarus Verilog 13.0 and Verilator 5.052 seeds 1 and 73) and `coverage/combination-results/issue21-20261112-*.json` (88 tests). The earlier files stay and count nowhere. The chapter CSVs now come from the kirimasim run `full-20261112-kirimasim-7de185f7.json`.
- Compared with the latest earlier result of each test on the same simulator, no test changed from pass to fail. No test that passed before ends by a signal; the reasons "crashed" and "timed out" appear only on tests that were already known differences (38 on Icarus Verilog, 4 on Verilator seed 1). On Icarus Verilog, four tests `gen/ch20/test_gen_cross_query_*` changed from known to pass: their output on Icarus Verilog differs from run to run, and their `:oracle:` does not list it. On Verilator, `ch18/test_rand_uniform_full_range` changed from fail to pass (the earlier record was made with 5.050), and two tests changed from known to pass because the tests had changed since their last run. On kirimasim, 40 tests changed from unsupported to pass and 4 from fail to pass; the earlier records were made with older builds. The 4,416 selected cases have the same statuses as in the run on `f029ddd0eee1`.
- On macOS, `OBJCACHE=ccache` made one Verilator build fail: a cached precompiled header named the temporary directory of another build. The local runs therefore passed only Verilator's own runtime library through ccache, in a cache of their own. On a sample of 196 tests the results equal those of a run without ccache.
- Design coverage stays at 90.14% (11,086/12,298). Execution coverage is 51.29% (6,308/12,298) without Ghost; it was 51.12% (6,287). With every environment it is 78.68% (9,676/12,298); it was 78.00% (9,592). No requirement lost its execution evidence. Without Ghost, 21 requirements gained it: 8 from the Icarus Verilog run and 13 from the Verilator runs. For most of them the tests had changed after their last run, or the tests of one requirement had passed only in different files; a full run holds them together. The requirement of 18.4.1 had failed with Verilator 5.050, and one test of 24.3.1 had no result in `coverage/results`. With every environment, 84 requirements gained evidence; 67 of them rest only on the full kirimasim run, which is new in `coverage/results`.

### 2026-11-12 (oracle tokens of illegal tests)

- An illegal test may list `iverilog@13.0` or `verilator@5.052` in `:oracle:` only when that release rejects the design at the marked line for the reason the test means. Many illegal tests listed Icarus Verilog 13.0 although it fails there only on syntax it does not know. Every illegal test that listed a fixed release ran on that release, and legal counterparts were tried where the message did not settle the question. The [record](oracle-token-review-20261112.en.md) has the details.
- 254 `iverilog@13.0` tokens and 6 `verilator@5.052` tokens were removed from 259 tests. Of the 253 reviewed tokens of Icarus Verilog, 249 were removed, 3 stay and one test no longer exists; 5 more tokens of Icarus Verilog and the 6 of Verilator were found outside the reviewed set. No test changed its code or its expected result. Comments were reworded in 12 tests: 9 now say what the release reports and why it does not count, and the 3 kept tests say that Icarus Verilog diagnoses the rule. The comment of `ch17/test_illegal_checker_in_function` no longer says that a checker cannot be instantiated in procedural code, which contradicted 17.3.
- 6,397 tests now list `iverilog@13.0` (6,651 before), 2,243 list `verilator@5.052` without it (2,246) and 3,625 have `spec` alone (3,368).
- The input digests of 273 tests changed. They and 73 tests that share a check group with one of them ran again on Icarus Verilog 13.0, Verilator 5.052 (seeds 1 and 73) and kirimasim `7de185f776a1`: `coverage/results/oracle-tokens-20261112-*.json`. No status changed. The digests of 263 checks in `coverage/behaviors.json` and of 31 records in `coverage/test-matching-reviews.json` were refreshed, and the baseline was written again because 99 of the requirements have check groups.
- Design coverage stays at 90.14% (11,086/12,298). Execution coverage is 50.27% (6,182/12,298) without Ghost; it was 51.29% (6,308). With the results of Ghost and of kirimasim added it is 77.65% (9,550/12,298); it was 78.68% (9,676). 126 requirements lost their execution evidence, all of the kind error: 43 in chapter 16, 17 in 6, 10 in 18, 9 in 7, 8 each in 10 and 12, 6 each in 8 and 25, 5 in 11, 3 each in 23 and 33, 2 each in 9 and 22, and 1 each in 13, 14, 20 and 35.
- Not checked yet: 296 illegal tests that list `iverilog@13.0` and whose error on the marked line is not a syntax error, and 4 doubtful tokens (three config tests of chapter 33 on Icarus Verilog and `ch35/test_35_rest_dpi_class_formal` on Verilator).

### 2026-11-12 (cross models without duplicate cases)

- Two cross models took rows as different that give the same design, so each selected equal tests: five pairs in `edge_event_expression` and one pair in `sv_dpi_array_queries` (entry of 2026-11-11, duplicate tests). Both models are now version 2 and make such rows illegal. No expected output of a remaining row changed.
- `edge_event_expression`: at width 1 the expression `msb` is illegal, because `source[0]` is both the least and the most significant bit. The model has 4,032 legal rows (4,096 before) and 259 factor pairs (260); the 152 targeted triples stay. It still selects 64 cases; 17 were removed and 17 added.
- `sv_dpi_array_queries`: a value of `bounds` is legal only when no other value declares the same ranges. With one-element dimensions and a normalized packed range only `down` is legal. With one-element dimensions and an offset packed range `mixed` is illegal, and so it is with one unpacked dimension and a normalized packed range. The model has 832 legal rows (1,152 before), 176 factor pairs (177) and 63 targeted triples (66). It selects 16 cases (19 before); 10 were removed and 7 added. One mandatory case changed its name from `1_mixed_pos_one_4_open_normal_same_literal` to `1_down_pos_one_4_open_normal_same_literal`; its design is the same.
- The suite has 12,262 tests (12,265 before), 5,725 of them generated (5,728). No test outside the two models changed. The headers of all 80 tests of the two models name version 2, so the input digests of the 56 kept tests changed too. No generated test now equals another one in its body and expected output, and no two legal rows of either model give the same design.
- Every legal row of both models ran once, outside the suite; the record is `coverage/interaction-qualification/edgedpiquery-all-rows.json`. kirimasim `7de185f776a1` and Icarus Verilog 13.0 match all 4,032 rows of the edge model. The kirimasim runner does not load C code and Icarus Verilog 13.0 rejects every row of the array-query model, so its 832 rows also ran on Verilator 5.052 (seed 1): 176 rows match, 240 rows with an offset packed range differ at C dimension 0, and 416 rows with an open packed formal are rejected. Both differences were known for version 1. The independent check of this model was repeated for the 832 rows (`coverage/interaction-qualification/dpiquery-v2.json`).
- The selected cases ran again. kirimasim `7de185f776a1` ran all 4,413 selected cases in one run (`coverage/interaction-results/full-20261112-kirimasim-7de185f7-edgedpiquery.json`): 3,915 pass, 484 unsupported and 14 fail. It was 3,915, 487 and 14 for 4,416 cases; the three cases less are unsupported array-query cases. The statuses of the 4,333 cases of the other models did not change. The 80 cases of the two models ran on Icarus Verilog 13.0 and Verilator 5.052, seeds 1 and 73 (`coverage/interaction-results/edgedpiquery-20261112-*.json`). Edge model: 64 pass on kirimasim and on Icarus Verilog; 16 pass and 48 known on Verilator with both seeds. Array-query model: 16 unsupported on kirimasim, 16 known on Icarus Verilog, 6 pass and 10 known on Verilator with both seeds.
- `generators/oracles.txt` follows these runs. The 17 new edge cases list `iverilog@13.0`, as the 17 removed ones did. Six array-query cases list `verilator@5.052` (11 before). In the suite 2,238 tests list `verilator@5.052` without `iverilog@13.0` (2,243 before) and 3,627 have `spec` alone (3,625).
- The totals are 110 models, 4,413 selected cases, 189 chapter pairs and 83 models whose whole selection passes. Only the number of selected cases changed. The triage of the chapter pairs did not change: 189 registered, 3 with existing tests, 2 candidates, 117 out of scope and 509 for later review.
- The figures did not change: design coverage 90.14% (11,086/12,298), execution coverage 50.27% (6,182/12,298) without Ghost and 77.65% (9,550/12,298) with Ghost and kirimasim. No requirement is mapped to a test of the two models, so `coverage/behaviors.json` did not change and no requirement moved. The saved results of the tests of the two models in `coverage/results` are stale and were not replaced: those of the full runs of 2026-11-12, and those of Ghost's run of 2026-10-31, which holds the edge model only. No figure uses them.
- The README named the run `cross110-kirimasim-f029ddd0-scopecaselit.json` on kirimasim `f029ddd0eee1` as the latest complete cross run (3,915 pass, 487 unsupported and 14 fail for 4,416 cases; 106 of the 120 additions of 2026-11-08 passed). It now names the run of this entry.

### 2026-11-12 (observations of Icarus Verilog)

- The [list of differences](simulator-differences.md#observations-20261112) has a new section for observations that are not differences of a release. Its test names are in code blocks, so the report of the listed differences on master does not count them.
- Development version: in the Nightly of 2026-11-11 (`s20260301-948-gbd5af291`), `ch23/test_vpi_ansi_port_inheritance` stopped matching. VPI reports a port declared with `var` as a net. Six other tests fail only on master and match on Icarus Verilog 13.0. These are observations of nightly runs, not reproduced locally.
- Icarus Verilog 13.0: for eight illegal tests the compiler reports the right error at the marked line and then crashes, six with a segmentation fault and two on a failed internal assertion. The driver exits with an ordinary failure status, so the runner sees a rejection. The tokens stay.
- `gen/ch20/test_gen_cross_query_*`: 2,250 runs on Icarus Verilog 13.0 on macOS arm64 showed no varying output. The 21 cases without an Icarus oracle stay as they are, because the saved log from Ubuntu shows the difference.

### 2026-11-12 (oracle tokens of illegal tests, second pass)

- A second pass checked the tokens that the first pass of the same day had left. The [record](oracle-token-review-20261112.en.md#second-pass) has the details.
- Icarus Verilog 13.0: all 918 illegal tests with `iverilog@13.0` are checked now. These are 299 tests whose error is not a syntax error, 120 hand-written tests with a syntax error (each with a legal counterpart), all 496 generated keyword tests and the three config tests of chapter 33. The tokens of the three config tests are right. Nothing remains unchecked on this side.
- Verilator 5.052: the 422 tokens whose error is neither a syntax error nor marked as unsupported were checked. For 18 of them a legal counterpart was run. The other 404 were judged from the text of the message alone.
- 11 tokens were removed from 10 tests: 8 `iverilog@13.0` and 3 `verilator@5.052`. In each case the release reports the same rejection for a legal use. No test changed its code or its expected result. Eight tests got a short comment and two had a comment reworded.
- 6,389 tests now list `iverilog@13.0` (6,397 before), 2,241 list `verilator@5.052` without it (2,238) and 3,632 have `spec` alone (3,627).
- The 10 tests and one test that shares a check group with one of them ran again on Icarus Verilog 13.0, Verilator 5.052 (seeds 1 and 73) and kirimasim `7de185f776a1`: `coverage/results/oracle-tokens-2-20261112-*.json`. No status changed. The digests of 9 checks of 7 requirements were refreshed, and the baseline was written again because 2 of the requirements have check groups.
- Design coverage stays at 90.14% (11,086/12,298). Execution coverage is 50.24% (6,178/12,298) without Ghost; it was 50.27% (6,182). With the results of Ghost and of kirimasim added it is 77.62% (9,546/12,298); it was 77.65% (9,550). Four requirements of the kind error lost their execution evidence, one each in 10.9, 21.4, 23.11 and 35.5.4.

### 2026-11-12 (report and lint tools)

- `tools/lint_metadata.py`: the baseline was keyed by test and rule, so a new problem of a rule was hidden in a test that already had a known problem of that rule. `tools/lint_baseline.txt` now holds the number of known problems for each test and rule, and more than that number is reported. The file was migrated with the counts of this date: 409 entries, 179 of them with more than one problem. `--update-baseline` with TEST arguments is refused, because it would drop the entries of the other tests.
- `tools/results_history.py`: `update --time` with an earlier time appended the run at the end, so it became the latest run, replaced `latest/<simulator>.json` and was compared with a newer run. The history is now kept in time order and such a run is neither compared nor made the latest. A `--time` that is not a time is refused, and one without a UTC offset is read as UTC. The history of the results branch (34 runs, already in time order) renders to the same report and charts as before.
- Text files are read and written as UTF-8 in the tools whose source is not part of saved evidence. With `LC_ALL=C` and Python's UTF-8 mode off, `behavior_coverage.py --check`, `coverage_depth.py --check` and `requirement_matching.py --check` stopped on a decoding error before and pass now. The runners, `suite_results.py`, `normalize_output.py`, `interaction_coverage.py`, `run_slang.py`, `run_random_cross.py`, `random_cross_*.py`, `qualify_*.py`, `sva_formal_*.py` and `tools/sva_reference/` were not changed, because saved evidence records their digests.
- `tools/behavior_coverage.py`: several `check_groups` of one requirement are alternatives, so one group whose members all pass is sufficient, as the FAQ (Q19) and the glossary say. A comment and a unit test now state this; the counting did not change. 17 requirements have more than one group.
- `tools/run_fst.py`: a simulator that exits with a code above 0 now fails unless `:expected_exit:` allows it, a failing normalizer fails the test, and `--json` records the fingerprints. No test uses this runner yet and no evidence of it is saved.
- The runners and `suite_results.py` were examined and not changed. No figure moved: design coverage 11,086/12,298, execution coverage 6,178 without Ghost and 9,546 with Ghost and kirimasim.

### 2026-11-12 (oracle tokens of illegal tests, third pass)

- A third pass ran a legal counterpart for every illegal test that still listed `verilator@5.052`. The [record](oracle-token-review-20261112.en.md#third-pass) has the details.
- All 541 tests ran on Verilator 5.052 with a legal counterpart. For 421 the marked line was edited into a legal form. For 111 the marked line was removed, because a legal form stays in the file; 36 of these were kept on the writing pattern of the suite, and their files were not read one by one. The second pass had judged 404 tokens from the text of the message alone; that no longer holds.
- 9 `verilator@5.052` tokens were removed from 9 tests. In three tests the legal form gets the same message. In three tests every legal form of the construct is reported as unsupported. In two tests the legal form ends in an internal error, so the rejection cannot be told apart, and in one test the message is about another rule. No test changed its code or its expected result. Eight tests got a short comment and one had a comment reworded.
- 6,389 tests list `iverilog@13.0` as before, 2,234 list `verilator@5.052` without it (2,241 before) and 3,639 have `spec` alone (3,632).
- The 9 tests and 4 tests that share a check group with one of them ran again on Icarus Verilog 13.0, Verilator 5.052 (seeds 1 and 73) and kirimasim `7de185f776a1`: `coverage/results/oracle-tokens-3-20261112-*.json`. No status changed. The digests of 8 checks of 7 requirements were refreshed, and the baseline was written again because 3 of the requirements have check groups.
- Design coverage stays at 90.14% (11,086/12,298). Execution coverage is 50.20% (6,174/12,298) without Ghost; it was 50.24% (6,178). With the results of Ghost and of kirimasim added it is 77.59% (9,542/12,298); it was 77.62% (9,546). Four requirements of the kind error lost their execution evidence, one each in 16.10, 16.12, 25.7 and 29.3.4. The test of 29.3.4 still lists `iverilog@13.0`, but the other test of its check group lists only `verilator@5.052`, so no single release confirms both.

### 2026-11-12 (tests that no simulator passes)

- Two reviews compared with IEEE 1800-2023 the 148 tests that pass on no simulator. The [record](pass-nowhere-review-20261112.en.md) has the verdicts, every correction with its clause, and what waits for a decision. Verdicts: 91 right, 9 wrong, 10 flawed, 17 contested, 21 cannot run anywhere. Both reviews were made by an AI.
- 21 tests changed: 17 of the 19 wrong or flawed tests, and 4 tests outside the 148 that have the same fault. Five tests have a new expected output (`ch16/test_ch16_sim_multiclock_init`, `ch17/test_checker_assertion_placement`, `ch19/test_covergroup_bins_and_range_forms`, `ch35/test_a2_5_dpi_open_array_packed_dimension` and `ch37/test_vpi_struct_and_tagged_patterns`), and so have four generated cases and `ch38/test_vpi_put_value_udp_array_errors`. The others changed their design, their C code or their message pattern and keep the expected output.
- `ch18/test_illegal_constraint_function_cycle` is now the run-time test `ch18/test_constraint_function_cycle_runtime_error`. The suite has 12,262 tests as before; 1,974 are illegal designs (1,975 before).
- The cross model `dpi_openarray_shape` expected `svIncrement` 1 for a dynamic array or queue of one element; 20.7 and H.12.2 give -1. The generator and the independent check were corrected. 32 of the 168 legal rows and four of the 30 selected cases changed their expected output. The rows, the selection and the designs did not change, so the model stays version 1 and no other generated test changed.
- Every legal row of the model ran once (`coverage/interaction-qualification/dpi-array-all-rows-20261112.json`): Verilator 5.052 matches the 72 rows with a fixed-size actual and cannot build the other 96; kirimasim and Icarus Verilog 13.0 execute none. The independent check was repeated (`coverage/interaction-qualification/dpi-array-20261112.json`). kirimasim `7de185f776a1` ran all 4,413 selected cases in one run (`coverage/interaction-results/full-20261112-kirimasim-7de185f7-dpi-array.json`): 3,915 pass, 484 unsupported and 14 fail, as before. The 30 cases of the model ran on Icarus Verilog 13.0 (30 known) and Verilator 5.052 with seeds 1 and 73 (18 pass and 12 known each), as before (`coverage/interaction-results/dpi-array-20261112-*.json`). `generators/oracles.txt` did not change.
- The 21 tests and one test that shares a check group with one of them ran again on Icarus Verilog 13.0, Verilator 5.052 (seeds 1 and 73) and kirimasim `7de185f776a1`: `coverage/results/test-fixes-20261112-*.json`. No status changed: 22 known on each pinned release and 22 unsupported on kirimasim. All 21 tests list `spec` alone, so no `:oracle:` token changed: 6,389 tests list `iverilog@13.0`, 2,234 list `verilator@5.052` without it and 3,639 have `spec` alone.
- The ledger has new input digests for the checks of 51 requirements; 15 of them have a rewritten observation, and so has one check group. The baseline was written again.
- Design coverage is 90.14% (11,085/12,298); it was 11,086. The requirement of 18.5.11 has the kind error, and the ledger accepts only an illegal-design test for such a row, so its mapping was withdrawn when its test became a run-time test. The reason is in `coverage/test-matching-reviews.json`. Clauses 1 to 40 alone are at 88.46% (8,373/9,465); they were at 88.47% (8,374).
- Execution coverage without Ghost stays at 50.20% (6,174/12,298). With the results of Ghost and of kirimasim added it is 77.57% (9,540/12,298); it was 77.59% (9,542). Two requirements of 37.16 lost their evidence: their test `ch37/test_vpi_net_bits_constant_select` passed in Ghost's saved runs, and its C code changed. Ghost's saved results were not replaced.
- Two differences of the pinned releases were recorded in the [list](simulator-differences.md#icarus-increment-dynamic-20261112): Icarus Verilog 13.0 gives 0 for `$increment` of a one-element dynamic array, and Verilator 5.052 reports no error for the cycle of 18.5.11.
- Not changed, waiting for a decision: `ch4/test_illegal_final_deferred_action_schedules_event`, `ch18/test_illegal_randsequence_negative_weight` and the 17 contested tests.
- The README named the run `full-20261112-kirimasim-7de185f7-edgedpiquery.json` as the latest complete cross run. It now names the run of this entry.

### 2026-11-12 (run-time error requirement of 18.5.11)

- The requirement of 18.5.11 that a circular dependency of the implicit function-argument ordering is an error had the error kind, which maps only to illegal designs with `:should_fail_because:`. The ordering exists among the constraints that are active when `randomize()` is called, so the error may be reported while the design runs. With the owner's approval it is now a normal requirement, like the five run-time error requirements of 2026-11-09, whose errors are tested with `:expected_stderr_regex:`.
- It is mapped to `ch18/test_constraint_function_cycle_runtime_error`, reviewed on 2026-11-12 by an AI. The record of the withdrawn mapping was removed from `coverage/test-matching-reviews.json`. The baseline of `coverage/behaviors.json` was written again with this reason, as the kind is part of the requirement's contract, so the denominator digest changes; the 12,298 rows do not.
- Design coverage returns to 90.14% (11,086/12,298), and to 88.47% (8,374/9,465) for clauses 1 to 40. Execution coverage does not change: 50.20% (6,174/12,298) without Ghost and 77.57% (9,540/12,298) with Ghost and kirimasim. No saved run passes the test: both pinned releases have a known mismatch and kirimasim does not support it.

### 2026-11-12 (run-time error requirements, second set)

- Ten requirements of the error kind that had no mapped test were read against the standard again. Seven of them are errors that only the run can find, because the value, size, tag or message type comes from a variable: an invalid `$cast` called as a task (6.24.2), a size mismatch of a bit-stream cast with a dynamically sized type (6.24.3), a negative size of `new[]` (7.5.1), a dynamic array or queue copied to a fixed-size array of another size (7.6), a tagged union member read or assigned against the current tag (11.9), and `get` and `peek` on a typeless mailbox with a variable of another type (15.4.5, 15.4.7). Like the requirements of 2026-11-09 and the one of 18.5.11, they are now normal requirements, tested with `:expected_stderr_regex:`. Their behaviour and acceptance text did not change.
- Ten tests were added: nine run-time tests and the illegal test `ch15/test_illegal_mailbox_get_unpacked_array`. The requirements of 7.6 and 11.9 each have a check group of two tests, one for each source kind (dynamic array, queue) and one for each access (read, assignment). The requirement of 15.4.5 that the destination of `get` is a singular left-hand expression is a rule of the source text: it keeps the error kind and is mapped to the illegal test, which checks only that the destination is singular.
- An author and an independent reviewer worked separately, both AI. The author wrote the tests and the proposals for the ledger from the standard. The reviewer derived each expectation from the standard again, and found all ten derivable. The edits the reviewer asked for were comments only: three tests now say that their last expected line assumes that the run goes on after the run-time error, which the standard does not state in so many words (it fixes the state: destination unchanged, no operation), and the test of 6.24.2 says that it follows the example of the clause, which calls a value outside the enumeration an invalid cast, while the defining sentence speaks of cast-compatible types.
- Two rows were left as they are: 20.14.2 (the arguments of the distribution functions shall be greater than 0) and 7.8.4 (an index with x or z is invalid). The standard states no error for either: Annex N gives a warning and the value 0, and 7.8.6 gives a warning. Whether these rows should have the error kind is a question for the denominator, not for this change.
- The ten tests ran on Icarus Verilog 13.0, Verilator 5.052 (seeds 1 and 73) and kirimasim `7de185f776a1`: `coverage/results/runtime-errors-20261112-*.json`. Icarus has 10 known, Verilator 1 pass and 9 known on both seeds, kirimasim 1 pass and 9 unsupported. `ch6/test_cast_task_enum_value_runtime_error` matches on Verilator 5.052 and lists `verilator@5.052`; the other nine list `spec` alone. `ch7/test_dynamic_array_new_negative_size_runtime_error` matches on kirimasim. No simulator runs the tests of 7.6, 11.9, 15.4.5 and 15.4.7 to the error, and none passes the test of 6.24.3.
- Three differences of the pinned releases were recorded in the [list](simulator-differences.md#negative-new-size-20261112): Verilator 5.052 reports no error for `new[n]` with a negative `n`, Icarus Verilog 13.0 ends that run abnormally without a message of its own, and Icarus Verilog 13.0 reports the size mismatch of the bit-stream cast and then does not end the run.
- The baseline of `coverage/behaviors.json` was written again, as the kind is part of a requirement's contract, so the denominator digest changes; the 12,298 rows do not. The suite has 12,272 tests: 6,389 list `iverilog@13.0`, 2,235 list `verilator@5.052` without it and 3,648 have `spec` alone.
- Design coverage is 90.21% (11,094/12,298); it was 90.14% (11,086). For clauses 1 to 40 it is 88.56% (8,382/9,465); it was 8,374. Execution coverage without Ghost is 50.21% (6,175/12,298); it was 6,174: the requirement of 6.24.2 is executed through Verilator 5.052. With the results of Ghost and of kirimasim added it is 77.59% (9,542/12,298); it was 9,540: the requirement of 7.5.1 is executed through kirimasim only.

### 2026-11-12 (external review: the formal share, and document fixes)

- An external review of `5705c9b8` counted the tests, the syntax kinds and the distribution of supporting results again with its own scripts. Its counts and its classification agree with a recalculation here from the same Nightly results.
- The README gave 268 tests with `:type: formal`; it is 267 now. The number had stayed after one test was removed as a duplicate.
- The fixed Japanese text of the test catalog, the clause list and the coverage depth page is corrected: 131 entries of `tools/doc_locales/ja.json`. Chapter titles and notes were mistranslated or were still machine-translation drafts. The translations of the test descriptions (`:description:`) are not part of this change.
- The review suggested that the rules for functions in 16.6 and 18.5.11 might be recommendations (should). The standard says "shall" in both. The three tests and the ledger row are unchanged.
- A formal check runs no simulator. The summary and the README now say how many of the executed rows are confirmed by a simulator and how many by formal checks alone. Of the 6,175 rows without Ghost, 5,885 are from simulators and 290 from formal checks alone. Of the 9,542 rows with Ghost and kirimasim, 9,252 are from simulators and 290 from formal checks alone. The denominator and the percentages so far do not change.
- The review counted 54 illegal tests that neither the public tools nor slang reject. All 54 were matched against the earlier verdicts: 20 were found right in the [review of the tests that no simulator passes](pass-nowhere-review-20261112.en.md), 21 are recorded as deviations of kirimasim in an issue or in the list of differences, six are contested, one is flawed, and one was reviewed independently when it was added. The other five are rejected by Ghost alone and were read against the standard now: 14.16.2, 16.8, 21.3.4.3 (two tests) and 7.8.1 each state the rule with "shall", so the expectations are right. No test was changed.

### 2026-11-13 (check of the test-side issues #58 to #72)

- The 15 open test-side issues were compared with the current tests. Eleven of them (#58, #59, #61 to #64, #66 to #69 and #72) had already been fixed by the reviews of 2026-11-09 and 2026-11-12.
- `ch31/test_31_extra_fullskew_active_flag` of #60 is corrected. `clkn` started at 0, so the input net of the cell went from x to 0 at time zero. 31.5 names that change as a negedge, and the result depended on whether it counts as a data event. `clkn` now starts at 1, and only `clkn` changes at 10. By 31.4.3 the window that the posedge of `clk` starts at 5 ends in a violation at 7, and the window that the negedge of `clkn` starts at 10 ends in a violation at 13. By Table 31-13 of 31.6 each notifier changes twice, so the expected output stays `t=20 n=00`. The old comment gave as the reason that the pinned releases do not run the check. It now explains the result from the clauses.
- A simulator that does not run the check also prints `00`. What this test confirms is that a design with a constant expression as the flag builds and runs.
- This test ran again on Icarus Verilog 13.0, Verilator 5.052 (seeds 1 and 73) and kirimasim `7de185f776a1`: `coverage/results/test-fix-20261113-*.json`. No status changed. Both pinned releases pass, and kirimasim does not support it. Ghost's saved result for this test is now stale. The saved result was a mismatch. Design coverage and execution coverage are unchanged.
- `ch37/test_vpi_attribute_ports_params` of #65 is unchanged. Detail 4 of 37.28 says that `vpiLhs` of a param assign is the overridden parameter. But the diagram of 37.83 lists param assign, and not parameter, among the objects that have attributes, and detail 3 of 37.32 speaks of the param assign of a parameter without an explicit value. Whether a parameter that the instance does not override has a param assign can be read both ways.
- The 15 tests of #71 are unchanged. The rule that an error line must carry `file:line:` stays, as decided for #27. #70 is about the settings used to run Ghost and is not a change to a test.

### 2026-11-13 (review of the tests that only Ghost passes: Clause 37)

- In the Nightly of 2026-11-12, 756 tests match their expectation on Ghost alone. Two reviews, independent of each other, compared the 193 tests of Clause 37 with the standard. Where the verdicts differ, or depend on the arrows of a diagram, the diagrams of the standard decided. The record is the [review of the tests that only Ghost passes: Clause 37](ghost-only-review-ch37-20261113.en.md).
- The verdicts: 142 expectations are right, 4 are wrong, 26 tests are flawed, 4 depend on a gap in the standard and 17 rest on a contested reading.
- The four wrong tests expect the type `vpiBitSelect` for a bit of a net or of a variable. By 37.16 and 37.17 these are a net bit and a var bit.
- The gap in the standard: the header of Annex M has no constant for the tag `vpiNetTypedef` that 37.10 and 37.85 show.
- No test was changed. The 30 wrong or flawed tests will be corrected when Ghost's results are saved again. The coverage figures are unchanged.

### 2026-11-13 (review of the tests that only Ghost passes: Clause 16)

- The 90 tests of Clause 16 that match their expectation on Ghost alone were compared with the standard by two reviews, independent of each other, with the method used for Clause 37. The record is the [review of the tests that only Ghost passes: Clause 16](ghost-only-review-ch16-20261113.en.md).
- The verdicts: 85 expectations are right and 5 rest on a contested reading. None is wrong or flawed.
- Three of the five ask whether a sequence without a match can be written in a `cover sequence` (16.12.22 and 16.14.3). One is about the number of calls written inside `first_match` (16.9.8 and 16.11), and one about writing back an assignment to a `local input` formal (16.8.1 and 16.8.2).
- No test was changed. The coverage figures are unchanged.

### 2026-11-13 (review of the tests that only Ghost passes: Clauses 36, 38, 39 and 40)

- The 141 tests of Clauses 36, 38, 39 and 40 that match their expectation on Ghost alone were compared with the standard by the same method. The record is the [review of the tests that only Ghost passes: Clauses 36, 38, 39 and 40](ghost-only-review-vpi-20261113.en.md).
- The verdicts: 108 expectations are right, 3 are wrong, 19 tests are flawed and 11 rest on a contested reading.
- One wrong test expects `cbAssertionKill` for `$assertkill` with arguments. Table 20-8 of 20.11 gives `cbAssertionReset` and `cbAssertionDisable`. The other two pass the path of an instance as a string for the coverage scope. By the NOTE of Table 40-2 in 40.3.2.1 a string is a definition name.
- Ten of the 19 flawed tests use, from the startup routine, a routine or a callback reason that 36.10.2 does not allow.
- No test was changed. The coverage figures are unchanged.
- So far 424 of the 756 tests that pass on Ghost alone are reviewed (193 of Clause 37, 90 of Clause 16, 141 of Clauses 36, 38, 39 and 40). Seven are wrong, 45 are flawed, 4 depend on a gap in the standard and 33 rest on a contested reading.

### 2026-11-13 (review of the tests that only Ghost passes: the remaining clauses)

- The remaining 332 tests that match their expectation on Ghost alone were compared with the standard. To limit the usage, each test was read by one review. For every verdict other than "right", the text, the syntax or the figure of the standard that it rests on was checked again. The record is the [review of the tests that only Ghost passes: the remaining clauses](ghost-only-review-rest-20261113.en.md).
- The verdicts: 289 expectations are right, 19 tests are flawed and 24 rest on a contested reading. No expectation is wrong.
- Among the 19 flawed tests, five designs are not legal, three print a different set of lines depending on a change at time 0 or on the order of updates in one time step, two check statistics, and two generated tests use `$fread` in a way the standard does not define.
- Five of the 24 contested tests come from the conflict about `#( )` in a use clause of a config, which is already recorded.
- No test was changed. The coverage figures are unchanged.
- All 756 tests that pass on Ghost alone are now reviewed. 624 expectations are right, 7 are wrong, 64 tests are flawed, 4 depend on a gap in the standard and 57 rest on a contested reading.

### 2026-11-13 (suite-wide search for the defect patterns found in the review)

- The three kinds of defect found in the review of the tests that only Ghost passes were searched for in the whole suite. The record is the [suite-wide search for the defect patterns found in the review](defect-pattern-scan-20261113.en.md).
- Six tests use two results of `vpi_get_str` together. Five were recorded in the Clause 37 review, and `ch37/test_vpi_struct_and_tagged_patterns` is new. These six replace the rough figure of "29 C files" in the Clause 37 record.
- Sixteen tests call, from a startup routine, a routine or a reason that 36.10.2 does not allow. Ten were recorded and six are new. Three of the new ones also pass on Icarus or Verilator.
- No test besides the two already recorded prints a different result of a timing check because of a change at time 0.
- The seven new tests will be corrected together with the other defects when Ghost's results are saved again. No test was changed. The coverage figures are unchanged.

### 2026-11-14 (cross model for where the run is ended and how it ends)

- The cross model `simulation_end_sources` was added for chapters 9 x 20, which were under review ([design and results](interaction-verification.en.md#simulation-end-sources)). It calls `$finish`, `$fatal` and `$exit` from an initial or always procedure, a forked child, a task or a function, in the top module, a child instance or a nested program, and checks the end time, the writes scheduled before and after the end, and the exit code. 42 cases were selected from 288 legal rows, and chapters 20 x 24 moved from R to M as well.
- `$exit` from a module thread is left out of the model, since 20.2 makes it an implicit `$finish` after every program completes and 24.7 ignores it.
- The expectations come from 20.2, 20.10, 24.7, 24.3 and 9.2.3. The independent check (`tools/qualify_simend.py`) interprets all 288 rows with four combinations of process order and of the handling after `$finish`, and every row matches its expectation. On kirimasim the six normal controls match and all ten faults are detected.
- One run of all 4,455 cases on kirimasim `afc7733c8167`, built from the latest main, records 3,967 pass, 484 unsupported and 4 fail. All 42 additions pass, and the preceding 4,413 inputs are unchanged. The four `defparam` type and range cases and the six class cases in generate blocks, which failed on the previous build, now pass, so the only failures are the four existing config cases. Totals: 111 models, 191 chapter pairs, 86 full-selection-pass models.
- Pinned Icarus 13.0 matches 38 cases and cannot run the four `$exit` cases. Pinned Verilator 5.052 matches 20 cases at both seeds, rejects a nested program and does not run the final procedures after `$fatal`. Both differences were already recorded. The 38 cases get the oracle `iverilog@13.0`; the four `$exit` cases rest on the standard alone.
- Every one of the 288 legal rows ran once (`coverage/interaction-qualification/simend-all-rows-20261114.json`). kirimasim matches every row, Icarus the 252 rows without `$exit`, and Verilator 90 rows.
- The six candidates waiting for kirimasim are still not implemented on `afc7733c8167`.
- The suite now has 12,314 tests, 5,767 of them generated. The coverage percentages are unchanged.

### 2026-11-14 (cross model for the regions of writes and reactions between a program and an interface)

- The cross model `program_interface_regions` was added for chapters 24 x 25, which were under review ([design and results](interaction-verification.en.md#program-interface-regions)). A program or a module writes an interface variable with a blocking or nonblocking assignment, directly, from an interface task, from a task that writes after `#0`, from a void function or through its own task, reaching it through a port, a modport or a hierarchical name, and the order against an always, always_comb, continuous-assignment or nonblocking reaction in the interface or in a module that takes it is checked. 30 cases were selected from 480 legal rows.
- The expectations come from 24.3.1, 24.3.2, 24.5, 4.4.2, 4.5 and 4.7. Program code, and the subroutines a program calls, run in the reactive region set, and the design reaction comes after. For a blocking write from a module, a blocking reaction runs before `#0` resumes. The read of y right after a write from a module is not placed, since the interruption of 4.7 leaves its value undetermined.
- The independent check (`tools/qualify_progif.py`) interprets all 480 rows four ways, with the events of one region in either order and with or without a woken process interrupting at once, and every row matches its expectation. On kirimasim the six normal controls match and all nine faults are detected.
- The virtual interface route is left out, since kirimasim has not implemented it, and is the seventh of the [candidates waiting for kirimasim](cross-verification-followup.en.md#models-waiting-for-kirimasim).
- One run of all 4,485 cases on kirimasim `77c27531437c`, built from the latest main, records 3,997 pass, 484 unsupported and 4 fail. All 30 additions pass, and the statuses of the preceding 4,455 cases are unchanged from `afc7733c8167`. Totals: 112 models, 192 chapter pairs, 87 full-selection-pass models.
- Pinned Icarus 13.0 matches 6 cases, and pinned Verilator 5.052 matches 20 at both seeds. Every difference is either a recorded one or a construct that stops the compile. The oracle is `iverilog@13.0` for 6 cases and `verilator@5.052` for 14; 10 rest on the standard alone.
- Every one of the 480 legal rows ran once (`coverage/interaction-qualification/progif-all-rows-20261114.json`). kirimasim matches every row, Icarus 57 rows and Verilator 372 rows.
- The six candidates waiting for kirimasim are still not implemented on `77c27531437c`.
- The suite now has 12,344 tests, 5,797 of them generated. The coverage percentages are unchanged.

### 2026-11-14 (Verilator 5.054 while the pin moves)

- The local Verilator is now 5.054. The pin moves from 5.052 to 5.054 together with the next saved run of Ghost, because rewriting the `:oracle:` of about 3,000 tests changes their input digests and would make 2,277 saved Ghost passes stale ([the interim pin](simulator-differences.md#verilator-5054-interim)).
- Until then, tests added are checked with 5.054 and get `verilator@5.054`. `tools/lint_metadata.py`, `tools/suite_stats.py`, `tools/coverage_depth.py`, `tools/suite_catalog.py` and `tools/behavior_coverage.py` handle both releases, and the new Check job `verilator-5054` runs the tests that list `verilator@5.054` with 5.054. An illegal test counts toward the execution coverage only with a run of the release that its `:oracle:` names.
- The runners (`tools/run_verilator.py` and the others) are unchanged, so the saved results stay valid. The coverage figures are unchanged.
- One run on 5.054 at seed 1 of the tests recorded with 5.052 (3,060, work in progress included) matched 3,047. The other 13 are decided from their clauses at the migration. Three of them come from the warning for an overflowing bounded queue, which 7.10.5 requires and 5.054 prints on standard output; at the migration the Verilator runner will drop Verilator's run-time warning lines from the comparison.

### 2026-11-14 (tests for requirements without tests)

- Of the requirements without tests, 45 were taken up: 12.4.2.1 and 12.5.3 (violation reports of unique and priority), 9.7 and 13.4 (process control and functions), and 3.13, 10.8 and 20.10.1 (name spaces, assignment-like contexts and elaboration-time severity tasks), with three agents writing tests and three independent agents verifying them. The expectations come from the clauses, and the verifiers derived every test again from the standard.
- 41 tests were written (23 legal, 18 illegal). The first verification rejected four proposals; they were resolved by strengthening the tests (a function that returns an inline enum, and untyped patterns for inout and output unpacked arrays) and by holds. No test was found defective.
- 31 requirements are now mapped. The requirement about the contexts where a function with writable formals cannot be called is held for three tests, because an illegal test cannot show that the `const ref` exemption is accepted. The other 13 are out of scope: they only leave something to the tool, their diagnostics are worded by the tool, they can be detected only at run time, or their reading is contested.
- Design coverage goes from 90.21% (11,094/12,298) to 90.46% (11,125/12,298), reproducible execution coverage from 50.21% (6,175) to 50.32% (6,188), and execution coverage with Ghost and kirimasim from 77.59% (9,542) to 77.77% (9,564).
- Verilator ran as 5.054 under [the interim pin](simulator-differences.md#verilator-5054-interim): 17 tests list `verilator@5.054` and 7 `iverilog@13.0`; 21 rest on the standard alone. kirimasim `77c27531437c` matches 31, does not support 10, and fails 1 (a test that uses a virtual interface). The results are `coverage/results/reqgap-20261114-*.json`.
- New files in `tests/ch3` changed the input digest of `ch3/test_include_text_joins_compilation_unit`, whose inputs include that directory. The test itself is unchanged; it was rerun on Icarus Verilog 13.0 and its mapping refreshed. Its saved Ghost pass stays stale until the next re-save.
- Two differences of Icarus Verilog 13.0 (a constant function in an elaboration-time severity task, and accepting a reused definition name) and the differences of Verilator 5.054 are recorded in the [differences list](simulator-differences.md).

### 2026-11-14 (illegal tests that put a virtual interface component in a sensitivity list)

- 25.9 forbids using a component reached through a virtual interface in a sensitivity list. Only the illegal test of a continuous assignment existed, so two illegal tests were added that put it in the event control at the head of always and of always_ff. An independent verifier found both right.
- A test that reads the component in always_comb was written as well, but the verification found it defective and it was left out: the implicit sensitivity of always_comb is made of the longest static prefixes of what it reads (9.2.2.2.1, 11.5.3), and a member select through a virtual interface is not a static prefix, so the list can be read to hold the variable rather than the component.
- The acceptance of the requirement `SV2023-25.9-EXTRACT-VIRTUAL-SENSITIVITY-TEXT` also asks for always_comb to be rejected, so the requirement stays unmapped, and holds are recorded for the two tests. The coverage figures are unchanged.
- Icarus Verilog 13.0 does not accept the virtual interface declarations, Verilator 5.054 accepts both designs, and kirimasim `77c27531437c` does not support them. `:oracle:` is `spec` alone.

### 2026-11-14 (cross model for the ways of placing program instances in the hierarchy)

- The cross model `program_hierarchy_instances` was added for chapters 23 x 24, which were under review ([design and results](interaction-verification.en.md#program-hierarchy-instances)). Program instances are placed as the implicit instance of a nested program, an instance of a nested program, an instance in the top or in a child module, and the implicit instance of a top-level program, and the model checks parameter defaults, values given by the instance and defparam, writes through a hierarchical name or the name of the parent, the read of the other program, a nested program with ports being ignored, and the implicit `$finish` at the end of the last program. 24 cases were selected from 66 legal rows.
- The expectations come from 24.3, 23.4, 23.6, 23.9, 23.10 and 21.2.1.5. The independent check (`tools/qualify_progmod.py`) builds the hierarchy and interprets all 66 rows, and every row matches its expectation. On kirimasim the five normal controls match and all seven faults are detected.
- The ref port route is left out, since kirimasim has not implemented it, and is the eighth of the [candidates waiting for kirimasim](cross-verification-followup.en.md#models-waiting-for-kirimasim).
- One run of all 4,509 cases on kirimasim `77c27531437c` records 4,017 pass, 484 unsupported and 8 fail. 20 of the 24 additions pass; the other four are nested programs with parameters and without ports, which kirimasim does not instantiate implicitly. The statuses of the preceding 4,485 cases are unchanged. Totals: 113 models, 193 chapter pairs, 87 full-selection-pass models.
- Pinned Icarus 13.0 and Verilator 5.054 match none of the 24: they do not support nested programs and go on running after every program has ended; the latter is recorded in the [differences list](simulator-differences.md#program-hierarchy-differences). The 24 cases rest on the standard alone.
- Every one of the 66 legal rows ran once (`coverage/interaction-qualification/progmod-all-rows-20261114.json`, Verilator 5.052). kirimasim matches 58 rows, and Icarus and Verilator match none.
- The suite now has 12,411 tests, 5,821 of them generated.

### 2026-11-14 (tests for requirements without tests in clauses 6, 7, 8, 9 and 11)

- 140 requirements without tests in clauses 6, 7, 8, 9 and 11 were taken up, with one writing agent and one independent verifying agent for each clause. The expectations come from the clauses, and the verifiers derived every test again from the standard. The session restarted on the way and the work directory was lost; the proposals and verdicts were restored by replaying the commands recorded in the agents' transcripts.
- 60 tests were added and 41 requirements are now mapped (16 in clause 6, 2 in 7, 3 in 8, 6 in 9 and 14 in 11). Tests found defective were left out, except one clause 11 test whose format was fixed and verified again. The clause 7 test of the context of the size expression of `new[]` was left out, since the standard does not settle one reading.
- Two clause 6 tests (the equivalence of anonymous types, and the bin tuples of `$`) are not included this time: they are being fixed and will be added after they are verified again.
- The requirements left out only leave something to the tool, have an undefined or unspecified result, depend on a time the standard does not fix (such as garbage collection), can be shown only by detecting a violation while they are registered as normal requirements, or can be detected only at run time.
- Design coverage goes from 90.46% (11,125/12,298) to 90.80% (11,166/12,298), reproducible execution coverage from 50.32% (6,188) to 50.39% (6,197), and execution coverage with Ghost and kirimasim from 77.77% (9,564) to 77.86% (9,575).
- Verilator ran as 5.054 under [the interim pin](simulator-differences.md#verilator-5054-interim). kirimasim `d1d8a1782d0a` matches 36, does not support 20 and fails 4. The four failures are the extent of the sensitivity of always_comb (two tests), rejecting an interconnect declaration written with a type, and treating an always procedure without a timing control as a deadlock error; each is a place where kirimasim (slang) departs from the standard. The results are `coverage/results/reqgap2-20261114-*.json`.
- The verifiers pointed out that the existing `ch9/test_always_comb_longest_static_prefix_and_locals` and `ch9/test_star_sensitivity_contexts_and_exclusions` also use left-justified formats (`%-9s`, `%-6s`) that the standard does not define. They will be fixed at the next re-save of Ghost's results, so that the saved Ghost results do not go stale.
- The eight candidates waiting for kirimasim are still not implemented on `d1d8a1782d0a`.
- The suite now has 12,471 tests.

### 2026-11-14 (requirements that could be shown only by a rejected design)

- With the owner's approval, the ledger rows that the two gap rounds of 2026-11-14 had left out because their kind did not fit were made observable, following [the stage C rule](requirements-to-tests-method.en.md#51-観測可能な形への組み替え): requirement IDs and source spans stay, `kind`, `behavior` and `acceptance` are rewritten, and `source_note` records the date and the reason. The baseline was rewritten with that reason.
- 21 rows changed from normal to error, because the standard shows them only as an error: the void return types of nine methods (realtoa, putc, the queue methods insert, delete, push_front and push_back, delete of dynamic and associative arrays, and the ordering methods), the footnotes of 7.3, a declaration initializer and a procedural assign that conflict with a continuous assignment, timing controls in a constructor, nonconstant parameters through super and through an interface class handle, the virtual keyword of an interface method implementation, two name conflicts of interface classes, two specparam rules of 6.20.5, whole associative arrays in expressions, and the one-way compatibility of enums. Parts that other rows of the same clause already cover were left to those rows and named in `source_note`.
- 7 rows that mixed an accepted and a rejected form were split into two rows each: reverse() and shuffle() and their with clauses, const class handles and the members they reach, value parameters through an object handle and their use as constants, local and protected members and their access from outside, and the contexts of functions with writable arguments and the const ref exemption. The denominator goes from 12,298 to 12,305.
- `SV2023-6.20.1-EXTRACT-NO-IMPLICIT-INSTANTIATION` changed from error to normal, since the design is legal and the rule shows only as a missing implicit top-level instance. `SV2023-6.19-EXTRACT-POST-CAST-ENCODING` was narrowed to the name value and the next increment; the uniqueness check stays with `SV2023-6.19-EXTRACT-UNIQUE-ENCODINGS`.
- Three rows stay as they are: 6.18 `INCOMPLETE-BEFORE-DEFINITION` and 6.3.1 `EVENT-NO-VALUE-STORAGE`, whose consequence the standard does not settle, and 8.20 `VIRTUAL-PROTOTYPE`, which overlaps the error rows of 8.20 on argument and return types.
- No test or mapping changed. Design coverage is now 90.74% (11,166/12,305), reproducible execution coverage 50.36% (6,197), and execution coverage with Ghost and kirimasim 77.81% (9,575). Tests for the changed rows will be added next.

### 2026-11-14 (tests for the ledger rows changed the same day)

- The 41 rows of clauses 6, 7, 8 and 13 that [the ledger change of the same day](#2026-11-14-requirements-that-could-be-shown-only-by-a-rejected-design) made observable were taken up, with one writing agent and one independent verifying agent for each of clause 6, clause 7, and clauses 8 and 13.
- 48 tests were added (40 illegal and 8 legal, two of them VPI tests), and 39 requirements are now mapped (10 in clause 6, 13 in clause 7, 16 in clauses 8 and 13); 5 of them use existing tests only or with new ones. The verifiers found no test defective. Each illegal test has one violation, and a requirement with several forms, such as the four footnotes of 7.3 or the three places of 13.4, is a group of one test per form.
- Two rows stay unmapped: 6.22.3 `INTEGRAL-COMPATIBILITY`, whose accepted part another row already covers and whose rejected part is the error row `DIRECTIONAL-COMPATIBILITY`, and 8.26.1 `INTERFACE-BODY-LOCALPARAM`, since clauses 36 to 41 do not say how interface classes appear through VPI and an override error does not fit a normal row.
- Design coverage goes from 90.74% (11,166/12,305) to 91.06% (11,205/12,305), reproducible execution coverage from 50.36% (6,197) to 50.48% (6,211), and execution coverage with Ghost and kirimasim from 77.81% (9,575) to 77.94% (9,590); the change of `ch18/test_inline_local_scope_binding` made the same day leaves three of its requirements unconfirmed until the next run.
- Verilator ran as 5.054 under [the interim pin](simulator-differences.md#verilator-5054-interim). The differences of Icarus Verilog 13.0 and Verilator 5.054 are recorded. kirimasim `d1d8a1782d0a` matches 44, does not support 3 and fails 1: it accepts a value parameter read through super as a bound of a packed dimension (8.15), a place where kirimasim (slang) departs from the standard. The results are `coverage/results/reqgap3-20261114-*.json`.
- The suite now has 12,519 tests.

### 2026-11-14 (the row on integral assignment compatibility)

- With the owner's approval, `SV2023-6.22.3-EXTRACT-INTEGRAL-COMPATIBILITY` was narrowed to its accepted part: all integral types are assignment compatible with each other, and the conversion can truncate. The restriction on enum destinations is left to the error row `SV2023-6.22.3-EXTRACT-DIRECTIONAL-COMPATIBILITY`. The baseline was rewritten with that reason.
- `ch6/test_integral_types_assignment_compatible_without_cast` assigns integral types that differ in width, signedness and the number of states to each other without a cast and checks the converted values, derived from 10.7 and 6.11.2. An independent verifier derived every value again, and the row is now mapped.
- Design coverage is 91.07% (11,206/12,305), reproducible execution coverage 50.48% (6,212), and execution coverage with Ghost and kirimasim 77.94% (9,591). The results are `coverage/results/intcompat-20261114-*.json`.
- The suite now has 12,520 tests.

### 2026-11-14 (slang reference on the new pin)

- kirimasim moved its slang pin from 6fbb158f to 8ffdcdd8 on 2026-11-13, so the slang driver of that commit was built from the sources of a kirimasim build and run on the whole suite. The record is `coverage/slang/slang-8ffdcdd8-20261114.json`; as before, it is a diagnostic aid and is not counted anywhere.
- No test with unchanged inputs got another verdict. Two legal tests that slang rejected are now clean because the tests changed. Of the tests added since 2026-11-09, slang accepts 5 illegal designs and rejects 8 legal ones, the same places where kirimasim departs from the standard. [The slang reference](slang-reference.en.md#results-of-2026-11-14) lists them.

### 2026-11-14 (VPI and DPI requirements without tests)

- The requirements without tests in clauses 35, 37 and 38 and Annex H were taken up in five parts, with one writing agent and one independent verifying agent for each, and the two clause 6 tests left out earlier the same day were reworked and verified again.
- 31 tests were added, most of them VPI and DPI tests, and 32 requirements are now mapped (2 in clause 6, 4 in clause 35 and Annex H, 6 in clause 37 and 20 in clause 38). Most VPI tests cannot run on Icarus Verilog 13.0 or Verilator 5.054, whose headers lack constants of Annex M or which do not register the system tasks of a VPI application, so their expectations rest on the standard alone and the verifiers derived every line and every call again from the clauses and the headers of Annex K and Annex M.
- Two tests were found defective and left out: one expected `vpi_get_value_array` to fail on arrays that 38.16 does not list, and one read the expression of a virtual interface initialized with null in a way that 37.29 does not settle. Ten proposals were rejected, three of them because the requirement also holds a part that an illegal test cannot show (35.7 EXPORT-TYPES, 35.5.6.1 OPEN-IMPORT-ONLY and 35.5.2 PURE-SIGNATURE); those three tests stay in the suite without a mapping.
- About 210 requirements were left out: run-time VPI errors that no illegal design can show, protected objects, `$save`/`$restart` of Annex D, delay models and values left to the tool, constants missing from Annex M, and places where a diagram and its details disagree.
- The verifiers also found that the existing `ch38/test_vpi_array_get_errors` relies on readings of 38.16 that the standard does not fix; it will be relaxed or fixed at the next re-save of Ghost's results.
- Design coverage goes from 91.07% (11,206/12,305) to 91.33% (11,238/12,305), reproducible execution coverage from 50.48% (6,212) to 50.51% (6,215), and execution coverage with Ghost and kirimasim from 77.94% (9,591) to 77.98% (9,595). The results are `coverage/results/vpidpi-20261114-*.json`, and the differences of Icarus Verilog 13.0 and Verilator 5.054 are recorded.
- The suite now has 12,551 tests.

### 2026-11-14 (requirements without tests in clauses 3 to 5, 8 to 13, 16 to 22, 30, 31 and 33)

- The requirements without tests in clauses 3 to 5, 8 to 13, 16 to 18, 19 and 20, 21 and 22, and 30, 31 and 33 were taken up in six parts, each with a writing agent and an independent verifying agent. Tests and proposals that a verifier rejected for a fixable reason were fixed by the writer and verified again.
- 79 tests were added and 74 requirements are now mapped; 12 more decisions record why a candidate test does not cover a requirement. Two tests found defective were left out: an illegal test for the negative sum of the limits of `$recrem`, which 31.3.6 does not make an error without the negative-timing-check option, and a test of the left associativity of `##` whose added `or` can be read as the property `or`, which makes a cover property illegal.
- About 330 requirements were left out: behavior that depends on garbage collection or on values the standard leaves open, tool options such as negative timing checks, pulse limits and library map files, compile steps that one run cannot show, errors detectable only at run time, and rows whose kind does not fit the only way to observe them (for example the "No" columns of Tables 19-2 and 19-4, and error rows that also hold a legal case).
- The new files in tests/ch3, tests/ch5 and tests/ch22 change the input digests of 13 existing tests that read their whole directory. They were run again on Icarus Verilog 13.0, Verilator 5.054 and kirimasim, and their mappings were refreshed; the baseline was rewritten with that reason. Ghost's saved results for them wait for the next re-save.
- The verifiers found that the existing `ch33/test_config_instance_over_cell` relies on a precedence of an instance clause over a cell clause that 1800-2023 does not state, and that the existing `ch31/test_illegal_setuphold_negative_sum` expects a rejection that 31.3.3 does not require without the negative-timing-check option. Both wait for the next re-save of Ghost's results.
- Design coverage goes from 91.33% (11,238/12,305) to 91.93% (11,312/12,305), reproducible execution coverage from 50.51% (6,215) to 50.75% (6,245), and execution coverage with Ghost and kirimasim from 77.98% (9,595) to 78.25% (9,629). The results are `coverage/results/reqgap5-20261114-*.json`. kirimasim `d1d8a1782d0a` accepts the illegal nonblocking assignment in a constant function (13.4.3) and gives different `$typename` strings to two variables of one anonymous struct declaration (20.6.1).
- The suite now has 12,630 tests.

### 2026-11-15 (requirements left out because their kind did not fit)

- With the owner's approval, the 82 ledger rows that the gap rounds of 2026-11-14 had left out because the kind of the row did not fit its only observation were made observable, following [the stage C rule](requirements-to-tests-method.en.md#51-観測可能な形への組み替え): requirement IDs and source spans stay, `kind`, `behavior` and `acceptance` are rewritten, and `source_note` records the date and the reason. AI agents drafted a decision for each row from the text of the standard, and Claude Opus 5.5 (AI) reviewed them; this is not an independent human review. The baseline was rewritten with that reason.
- 27 rows changed kind. 24 changed from normal to error because the standard shows them only as an error. 17 of them are the entries marked "No" in Tables 19-2 and 19-4: the option structures of 19.10 have no member for those syntactic levels, so an assignment there is read as an error. 3 rows changed from error to normal: the size and keys of a randomized associative array, the count of a `repeat` production, and the field width of a format specification, whose error side is a run-time value or is already covered by another row.
- 26 rows were narrowed to the part they can show. The other part is left to an existing row, which `source_note` names; for 15 of these rows that row is in another clause, as for 7.8 and 6.22.3 on 2026-11-14. 3 of the narrowed rows changed from error to normal.
- 27 rows that mixed an accepted and a rejected form were split into two rows each, so the denominator goes from 12,305 to 12,332.
- Two rows stay as they are: 3.12 `PRE-SIMULATION-ERROR`, a rule on every compile-time error that no single illegal test shows, and 8.20 `VIRTUAL-PROTOTYPE`, which overlaps the error rows of 8.20 on argument and return types.
- The acceptance of `SV2023-19.7-EXTRACT-CROSS-RETAIN-SCOPE-TEXT` now names the new error row for the coverpoint level; its content is unchanged.
- No test or mapping changed. Design coverage is now 91.73% (11,312/12,332), reproducible execution coverage 50.64% (6,245), and execution coverage with Ghost and kirimasim 78.08% (9,629). Tests for the changed rows will be added next.

### 2026-11-15 (holds made obsolete by the ledger change)

- 32 scoped holds on existing tests were lifted, with the owner's approval. Each said that the test did not observe a part of the requirement that the ledger change of the same day removed from the row or moved to another row, such as the rejection side of a row now narrowed to its accepted forms. The 112 holds on the changed rows were classified by an AI agent and checked by Claude Opus 5.5 (AI); this is not an independent human review.
- 80 holds stay: their reason still applies to the rewritten row, the test no longer fits the kind of the row, or the hold is about the expected output or the oracle. One hold on `SV2023-9.2.2.3-EXTRACT-LATCH-COMB-RULES` stays because the part it names was dropped from the row without a row to take it over.
- The lifted holds, with their old explanation and the reason, are recorded in `tools/matching_kit/lifted-holds-20261115.json`. Lifting a hold adds no link; the tests are linked only after an independent verifier accepts them.

### 2026-11-15 (tests for the ledger rows changed the same day)

- The rows rewritten by the ledger change of the same day, and the rows split from them, were taken up in five parts for clauses 3 to 10, 13, 30 and 35, 16 to 18, 19 and 20, and 21 and 22, each with a writing agent and an independent verifying agent. The rows of Tables 19-2 and 19-4 are left to a generator and will follow separately.
- 80 tests were added and 84 requirements are now mapped, 28 of them by existing tests alone; two more decisions record why a candidate test does not cover a requirement. The verifier of clauses 13, 30 and 35 found that the two illegal tests for an unnamed formal counted simulators whose errors cannot be told apart from the rule, since they reject an unnamed formal in a prototype as well; their `:oracle:` was set to spec before they were accepted.
- Four rows were left out: 8.20 `INITIAL-EXTENDS-EXCLUSIVE`, which no design can break without breaking another rule of 8.20 at the same line, and 20.6.3 `ISUNBOUNDED`, 20.16 `PLA-OUTPUT-VARIABLE` and 20.6.2 `BITS-DYNAMIC-RESTRICTIONS`, whose candidate tests keep holds about the oracle that a new test would meet as well.
- The new files in tests/ch3, tests/ch5 and tests/ch22 change the input digests of 13 existing tests that read their whole directory. They were run again on Icarus Verilog 13.0, Verilator 5.054 and kirimasim, and their mappings were refreshed; the baseline was rewritten with that reason.
- Three existing tests are to be fixed with the next re-save of Ghost's results: `ch6/test_illegal_chandle_event_control` rejects the bare chandle reference that the denominator review of 2026-10-28 allows by 9.4.2, and `ch13/test_illegal_const_ref_formal_written` and `ch17/test_illegal_checker_dollar_actual` each have a second violation beside the intended one.
- Design coverage goes from 91.73% (11,312/12,332) to 92.41% (11,396/12,332), reproducible execution coverage from 50.64% (6,245) to 50.96% (6,284), and execution coverage with Ghost and kirimasim from 78.08% (9,629) to 78.44% (9,673). The results are in `coverage/results/c2tests-20261115-*`, and the differences of the releases are listed in [the simulator differences](simulator-differences.md#verilator-5054-interim).
- The suite now has 12,710 tests.

### 2026-11-15 (coverage option levels and instance names)

- Added 20 tests and linked 19 requirements: the 17 No cells of Tables 19-2 and 19-4, instance renaming through `set_inst_name`, and its restriction to covergroups. The generator checks the tables against the implicit option structures of 19.10. Codex independently reviewed the tests and mappings written by another AI; this is not independent human review. All 19 illegal designs have one intended violation, and removing that line makes each pass Verilator 5.054 lint. Diagnostic patterns identify those lines.
- The 17 generated tests retain `spec` only: Icarus rejects unsupported covergroups rather than the intended rule, while Verilator accepts them with warnings. Only the two illegal `set_inst_name` calls reproduce their pinned negative oracle, at both Verilator seeds 1 and 73. Their AND group confirms one additional executed requirement. The legal name-reading test has standard-derived expectations; kirimasim does not support it.
- Design coverage rises from 92.41% (11,396/12,332) to 92.56% (11,415/12,332). Reproducible execution coverage is 50.96% (6,285, up from 6,284); including Ghost and kirimasim it is 78.45% (9,674, up from 9,673). Clauses 1 to 40 alone have 91.60% design coverage (8,701/9,499). The suite has 12,730 tests, including 5,838 generated tests. Results are saved as `coverage/results/ch19-tables-20261115-*.json`; release differences are in [simulator differences](simulator-differences.md#verilator-5054-interim).

### 2026-11-15 (duplicate lists in requirement coverage history)

- With the owner's approval, main and results use the same reference format for history. An identical `executed` list is retained only at its first occurrence; later occurrences use `same_as_sha256`. The 59 existing main runs shrink from 58,393,684 to 18,669,334 bytes, and compression followed by expansion reproduces the complete original content. Counts, percentages, the denominator and earlier git commits are unchanged.
- The 30 results runs were also checked for exact restoration after conversion from 28,250,188 to 22,752,020 bytes. The saved results file will be converted when Nightly runs a commit containing this change. Unknown references fail before writing and preserve the original file. Three regression tests cover duplicate lists, removal of the snapshot holding the first full list, and an unknown reference.

### 2026-11-15 (gate strengths and event-array indices)

- Added six tests and mapped six previously unmapped requirements. A new generator checks the applicable categories of Table 28-1 against Table 28-2, exercises asymmetric strength pairs on nand, or, xnor and xor, and checks default strengths of all 14 permitted gate types, including the pull-source exception. A separate event-array test changes the waiting expression's index without triggering either event, then uses explicit triggers to prove that both waiters are live.
- A separate Codex verifier independently derived every expected line and reviewed all mappings. This is AI review, not independent human review. A dynamic-array size-context draft was excluded because the assumed propagation of longint width into intermediate arithmetic could not be unambiguously established from 7.5.1, 10.8 and 11.8.2. Existing tests and scoped holds were left unchanged; all 5,799 previously linked test input digests remain current.
- The five strength tests list Icarus Verilog 13.0 as their pinned oracle; the event test lists Verilator 5.054, reproduced at seeds 1 and 73. Saved results in `coverage/results/strength-events-20261115-*.json` record Icarus 5 pass/1 known, Verilator 1 pass/5 known at each seed, and kirimasim `d1d8a1782d0a` 6 pass.
- Design coverage is 92.61% (11,421/12,332), reproducible execution coverage is 51.01% (6,291/12,332), and execution including Ghost and kirimasim is 78.49% (9,680/12,332). Clauses 1 to 40 alone have 91.66% design coverage (8,707/9,499). The suite has 12,736 tests, including 5,843 generated tests. The denominator is unchanged.

### 2026-11-15: Complete inherited keyword sets

- Added 804 generated rejection tests for inherited reserved words in five `begin_keywords` modes, including the complete 1364-2001-noconfig set. Together with 145 unchanged edition-addition tests, they cover all 123, 113, 221, 244 and 248 words required by 22.14.3, 22.14.4 and 22.14.6–22.14.8. Five AND groups require all members to pass in one saved run. The requirement definitions and denominator are unchanged.
- A separate AI verifier independently reconstructed the sets from the standard tables, checked every generated case and accepted all five mappings. This is not independent human review; `:spec_check: ai` remains. Existing held single-keyword tests were excluded and their holds remain.
- The [saved evidence](../coverage/README.en.md) records 949 pass with Icarus Verilog 13.0 and kirimasim `d1d8a1782d0a`, and 947 pass / 2 known with Verilator 5.054 at each of seeds 1 and 73. Verilator accepts `global` in the 2009 and 2012 modes. Its unsupported-feature diagnostics on three new `include` cases are excluded from oracle registration. Expectations come from the standard; no existing test or oracle pin was changed.
- The suite now has 13,540 tests (6,647 generated). Design coverage is 11,426/12,332 (92.65%); execution confirmed by reproducible tools is 6,296/12,332 (51.05%).

### 2026-11-15: Primitive-array boundaries and ambiguous strength unions

- Added 81 generated regressions: 56 rejected primitive-array terminal widths, five legal boundary/broadcast designs, 16 H/L strength pairs and four bounded known-value strength combinations. The latter use both X and Z controls, isolated source observations, and unambiguous strong0/supply0 contrasts. Twenty strength tests form one complete AND mapping; the other 61 expand regression coverage without counting incomplete observations as requirement mappings. Requirement definitions, denominator and existing holds remain unchanged.
- A separate AI verifier independently derived every expected line from the standard. All 25 legal designs detected an input mutation, and repairing only the width mismatch made each of the 56 illegal designs compile. This is not independent human review; `:spec_check: ai` remains.
- [Saved runs](../coverage/README.en.md) record 81 pass with Icarus Verilog 13.0 and kirimasim `d1d8a1782d0a`; Verilator 5.054 records 39 pass / 42 known at each of seeds 1 and 73. Twenty are accepted illegal output-width connections; the other 22 need four-state/strength observations. Existing tests and oracle pins are unchanged.
- The suite now has 13,621 tests (6,728 generated). Design coverage is 11,427/12,332 (92.66%); execution confirmed by reproducible tools is 6,297/12,332 (51.06%).

### 2026-11-15: Function-result ranges and VPI array identity

- Added 24 direct function-result selection regressions across six ranges (nonzero, both directions, negative, singleton and 65 bits), signed/unsigned return types, and package calls/nonnull class chains. Direct endpoint/slice selection, range queries and direct-call decimal printing preserve declared labels and signing. These reproduce their expectations with Verilator 5.054 at both seeds and with kirimasim.
- Added 15 VPI gate/switch/UDP-array cases across five ranges. They observe actual bounds, cardinality, sorted indices, parent/by-index handle identity and per-element terminal values; a scalar control has no array index. Element names and iterator order remain unconstrained. The unnamed sampling blocks contain no local declarations, so 37.12 keeps the caller scope at the module for the relative lookup. The 15 cases form one complete AND mapping for the instance-range requirement. The function-result row also states null-access restrictions, so its new tests are regression additions only. Requirement definitions, denominator, existing tests and holds are unchanged.
- A separate AI verifier independently derived all 384 expected lines. Independent standard-header mock graphs matched in C11/C++17, and detected 664 graph faults; all 24 private function-input mutations changed the actual Verilator output. Mock success is not simulator execution or an oracle. The fixed releases do not build the VPI cases and kirimasim cannot load C code, so the new AND mapping remains unconfirmed by execution. See [saved evidence](../coverage/README.en.md). This is not independent human review; `:spec_check: ai` remains.
- The suite now has 13,660 tests (6,767 generated). Design coverage is 11,428/12,332 (92.67%); reproducible execution coverage remains 6,297/12,332 (51.06%).

### 2026-11-15: Function formal dataflow and constant-call contexts

- Added 60 legal generated regressions across widths 1, 8, 32, 33 and 65, signed and unsigned. Thirty runtime cases compare output/inout/ref updates with input-only calls that preserve their actuals; caller values before/after and independent return values are printed. Thirty constant cases cover module, package and static-class functions, parameter/literal actuals, arithmetic shifts and folded/runtime contrasts. Nested constant calls receive parameters, never function-local actuals. No error requirement is mapped by these legal tests.
- A separate AI verifier independently derived all 570 expected lines and checked four saved runs. All 60 private source mutations were detected by actual Verilator runs. Verilator 5.054 matches all 60 at seeds 1 and 73, kirimasim `d1d8a1782d0a` matches all 60, and Icarus Verilog 13.0 matches the 20 module/package constant cases; its other 40 are unsupported. See [saved evidence](../coverage/README.en.md). This is not independent human review; `:spec_check: ai` remains.
- The suite now has 13,720 tests (6,827 generated). Requirement definitions, mappings, denominator, holds and existing test inputs remain unchanged: design coverage is 11,428/12,332 (92.67%), and reproducible execution coverage remains 6,297/12,332 (51.06%).

### 2026-11-15 (Nightly parser checkout failure)

- [Nightly on `ed5ded9a`](https://github.com/kurochan001/kirimasim-tests/actions/runs/43651437455) failed before Ghost's build or tests, at its parser checkout. The other six jobs, including the random comparisons and publish, succeeded. The preceding Nightly passed the same checkout code; no repository secret changed between the two runs. Raw checkout output was kept private and is unavailable in the saved run, so the underlying cause cannot be determined from it.
- Parser fetches now retry at most three times, waiting 5 and 10 seconds. Fixed diagnostic categories distinguish a missing revision, authentication or repository access, network or remote service, and an unclassified fetch failure without printing private values or derived data. Setup and checkout failures stay separate, and exhaustion still fails the job. Seven regression tests execute the workflow step with a fake Git executable to check recovery, bounded failures, invalid paths, default ref handling and output privacy. The simulator was not run, and recovery in Nightly remains unverified.

### 2026-11-15 (isolated diagnosis of the Nightly checkouts)

- Added a manual `Parser checkout diagnostic` workflow so the current checkout can be checked before another full Nightly. It executes the private simulator and parser checkout scripts extracted directly from Nightly with the same repository secrets, read-only permissions and runner image. It builds and runs no simulator, uploads no raw logs and does not touch the results branch.
- Regression tests execute the diagnostic wrapper with injected Git failures, check recovery on the third attempt and propagation of a persistent failure, compare isolated-token and anonymous authentication, and check that private values stay out of public output. A successful real diagnostic establishes present checkout availability, not the underlying cause of the past failure or the result of the next full Nightly.
- The normal checkout diagnostic, the isolated-token diagnostic and the anonymous diagnostic of 2026-11-15 all failed after three parser fetch attempts with the fixed category “authentication or repository access”; their run links are in the [Nightly checkpoint](nightly-results.en.md#latest-verified-checkpoint). Retrying has not restored access, and the repository configuration and access need further investigation. No simulator was built or run.

### 2026-11-15 (correct the parser repository and its read credentials)

- The dependency configuration and an isolated SSH identity check exposed a mismatch between the CI parser repository setting and the current dependency. The repository setting was corrected, and the parser now uses its own read-only deploy key instead of the token scoped to the suite repository. The parser ref and checkout path were preserved.
- The key grants read access to one dependency repository. The parser checkout keeps the pinned GitHub host key, uses noninteractive authentication and a mode-0600 key file, removes the key on every exit, and preserves bounded retries and private raw logs. The diagnostic can report whether the SSH key authenticates and matches the configured repository without revealing either value.
- Both [corrected checkout diagnostics](nightly-results.en.md#latest-verified-checkpoint) passed on `20114a39`. No simulator was built or run. Fourteen repository checks and the full tools unit suite of 1,483 tests passed; the additional identity-probe case passed in the focused ten-test run. Parser shellcheck passed and workflow lint has no new findings. The full Nightly remains to be verified separately.

### 2026-11-15 (dynamic and associative array element references)

- Added 80 generated regressions: widths 1/8/32/33/65, signed/unsigned elements and eight update operations. Dynamic grow/shrink-copy, same-value whole-array assignment and delete/recreate, and associative held-key deletion/reinsertion and delete-all, outdate the reference. Updating a different dynamic element or deleting a different associative key preserves it. A prewrite and a caller dump check immediate aliasing before invalidation. Separate times 0/1/2/3/4 and a blocking join order the mutation, held-reference writes and full-container observations without a race.
- Another AI verifier independently derived all 1,370 expected lines and accepted all 80 tests. A separate cell/scheduler model detects 240 wrong-behavior variants. Sixteen successful baseline cases were each mutated twice and run on real Verilator: all 32 source mutations compiled and were detected by output differences. The mock/model counts do not count as simulator results. All four final snapshots and their 320 input fingerprints and runner hashes were checked. This is not an independent human review; `:spec_check: ai` remains.
- [Saved results](../coverage/README.en.md) record 16 pass/64 known at both Verilator 5.054 seeds, 50 pass/30 unsupported on kirimasim, and 80 known on Icarus Verilog 13.0. Verilator's 34 observable differences consist of 24 outdated writes reaching replacement storage and 10 wide-reference prewrites not reaching the caller. Its other 30 cases reject associative-element ref actuals. Only 16 new cases list Verilator as their oracle.
- The suite has 13,800 tests (6,907 generated). No requirement definition, denominator, mapping or hold changed, and all 6,644 existing mapped-test input hashes remain unchanged. Design coverage stays 11,428/12,332 (92.67%); reproducible execution stays 6,297/12,332 (51.06%).

## 2026-11-16

- [Mac speed comparison](simulation-speed-20261116.md): kirimasim 0.1.0 versus the Icarus 14.0 devel snapshot retrieved at campaign start, using twelve unchanged release benchmarks plus one standard-derived X/Z design. All thirteen passed the output checks over five repetitions. The geometric mean incremental-time ratio is 1.065 (kirimasim/Icarus), with per-design ratios and raw samples retained. The later [WSL2 result](simulation-speed-wsl2-20261116.md) was received and retained as provisional evidence under concurrent load.

- [Performance investigation](simulation-speed-analysis-20261116.md) identifies bit-at-a-time wide operations and repeated VM type lookup. Separate prototypes reduce wide time by about 74%, gates/UDP by 19% and memory by 15%; they remain adoption proposals, with full simulator CI and WSL2 validation pending.

- [WSL2 follow-up](simulation-speed-wsl2-followup-20261116.md) arrived at `ee544e7f`: 286 rerun and 176 prototype invocations recalculated, with all thirteen outputs/counter sets matching release and Mac. Linux prototype reductions are 51.4% wide, 15.7% gates, 14.2% memory, 18.6% NBA and 14.0% waits. Release rerun geometric mean is 1.220, retained as a second provisional record because external ctest/UVM activity overlapped.

### Wide-value boundary regressions

- Extended `wide_paths` with widths 255, 256, 257, 511, 512 and 513, adding 42 tests: six assignment/conversion cases, twelve packed-select cases, twelve expression cases and twelve subroutine cases. The existing reference model and all 12,441 previously generated files remain unchanged. The suite contains 13,842 tests, of which 6,949 are generated.
- Expectations follow IEEE 1800-2023 6.11.2, 7.4.1/7.4.5, 10.7, 11.4/11.5.1 and 13.3–13.5.2. The cases observe complete values across word boundaries, signed and X/Z extension, truncation, writes that preserve surrounding bits, shifts by 63/64/65 and at/past the width, concatenation, comparison and argument/result transport. New expectations are derived by the existing standard-based model; simulator output is used only for verification.
- [Saved runs](../coverage/README.en.md) record Icarus Verilog 13.0 at 30 pass/12 known and Verilator 5.054 at 18 pass/24 known for each of seeds 1 and 73. Their successful sets cover all 42 tests. Unmodified kirimasim 0.1.0 (`cfa2ccd75989`) matches all 42 on four runs. Each test also has a private source mutation for lost high words, wrong signed extension or a wrong cross-word write: all 42 original controls pass and all 42 mutants are detected by output differences ([qualification](../coverage/qualification/wide-boundaries-20261116.json)). This is AI review, not independent human review; `:spec_check: ai` remains.
- No requirement definitions, denominator, mappings or existing expectations changed. Design coverage stays 11,428/12,332 (92.67%); reproducible execution coverage remains 6,297/12,332 (51.06%).

## 2026-11-17

- Added opt-in `packed_bounds_sequence` and `packed_field_sequence` random profiles: clipped/unknown-address packed reads and writes, and packed field copies/updates/whole shifts. Fifteen profiles are selectable; the default thirteen and Nightly's 96-case allocation remain unchanged. Three previous-default manifests and materialized corpora retain their hashes. See [scope, qualification and replay](random-cross-verification.en.md#opt-in-packed-profiles).
- All 288 cases across three seeds (eight operations each) match freshly built kirimasim `c152d237ac8d` and Icarus Verilog 13.0. The published 96-case saved corpus replays successfully on both without reference drift. Eight source fault mutations are detected on both; original controls pass. Separate declared-label and A/B-plane checks qualify the references. Random runs remain separate from the fixed suite's 13,842 tests and 92.67% requirement design coverage.

## 2026-11-19

- Added 48 generated bit-vector query regressions at 32/33, 64/65 and 128/129 bits: known and X/Z histograms, sequential updates, onehot/unknown predicates, signed function results, packed records, wide variable controls and constant-expression type widths. The character-count reference follows 20.9; existing tests and expected outputs are unchanged. The fixed suite now has 13,890 tests, including 6,997 generated tests.
- Four [saved runs](../coverage/README.en.md) cover all 48 new tests each: Icarus Verilog 13.0 has 45 pass/3 known; Verilator 5.054 has 18 pass/30 known at seeds 1 and 73; kirimasim 0.1.1 `441dddbd0fcd` has 48 pass. The 45 Icarus successes and three Verilator-only successes qualify all 48 tests against fixed releases. Four-state cases do not list Verilator as an oracle. The three direct-function-result differences are [documented](simulator-differences.md#bitvector-queries-20261119).
- [Finite observability checks](../coverage/qualification/bitquery-20261119.json) run eight successful 65-bit originals and 16 one-edit source mutations. Every mutant compiles and runs, then differs from the unchanged expected output. These are finite fault examples, not exhaustive proof or independent human review. No requirement mapping, denominator, hold or baseline changes; design coverage remains 11,428/12,332 (92.67%) and reproducible execution coverage 6,297/12,332 (51.06%). Standard checking is by AI.

- Added 60 array-shape query regressions at 32/33, 64/65 and 128/129 bits: packed and unpacked dimension ordering, nested typedef expansion, negative/offset/singleton bounds, constant type widths, invalid dimensions, and dynamic-array/queue changes. Runtime `$bits` of containers is isolated in 12 cases so its lack of support cannot hide geometry observations. The suite now has 13,950 tests, including 7,057 generated tests; existing tests and expectations are unchanged.
- Independent AI review derived all 714 output lines from the actual sources and primary clauses before inspecting the expected files. Seven saved runs cover 60 cases each: Icarus 13.0 has 60 known differences; Verilator 5.054 has 30 pass / 30 known at each of seeds 1 and 73; kirimasim 0.1.1 `441dddbd0fcd` has 48 pass / 12 unsupported in each of four runs. Only the 30 matching Verilator cases gain its fixed-release oracle; the other 30 remain spec-only. See the [differences](simulator-differences.md#array-shape-queries-20261119) and [saved evidence](../coverage/README.en.md).
- [Finite source-mutation checks](../coverage/qualification/array-shape-20261119.json) cover eight successful 65-bit geometry controls and 16 one-edit programs that compile and exit normally but differ from the unchanged expected output. The 12 runtime container `$bits` cases are not claimed as successful executions or mutation controls. This is AI review and finite observability validation, not independent human review or an exhaustive proof. Requirement bindings, denominator, holds and baseline are unchanged: design 11,428/12,332 (92.67%), reproducible execution 6,297/12,332 (51.06%).

- Added 96 streaming boundary regressions at 63/64/65 and 127/128/129 bits in both directions. They cover right padding of wider targets, signed ordinary-assignment controls, inverse unpack across fields, consumption of an oversized source, typed/default slice sizes, nested streams, packed-record X/Z and descending fixed arrays. Expected values compose the existing clause-based permutation with size and aggregate rules. The fixed suite now has 14,046 tests, including 7,153 generated tests; existing tests and expectations are unchanged.
- Seven saved runs cover 96 cases each: Icarus Verilog 13.0 records 96 known, Verilator 5.054 records 61 pass / 35 known at each of seeds 1 and 73, and kirimasim 0.1.1 `441dddbd0fcd` passes all 96 in each of four runs. Only the 61 matching Verilator cases gain its oracle; the other 35 remain spec-only. Independent AI review derived all 540 output lines before opening expected files or writer models. See [differences](simulator-differences.md#stream-boundaries-20261119a) and [saved evidence](../coverage/README.en.md).
- [Finite source-mutation qualification](../coverage/qualification/stream-boundaries-20261119a.json) records 16 successful 65-bit controls and 32 one-edit programs that compile and exit normally but differ from unchanged expected outputs. This finite validation and AI review are not exhaustive proof or independent human review. Requirement bindings, denominator, holds and baseline are unchanged: design 11,428/12,332 (92.67%), reproducible execution 6,297/12,332 (51.06%).

- Added 192 nested packed-lane regressions at 32/33, 64/65 and 128/129 bits, both directions of both dimensions, and offset-inner ranges paired with zero-origin controls. Bit writes, overlapping 17-bit window copies, whole-array versus lane signing, clipped X/Z writes and invalid-index recovery observe the complete bank and selected values. The coordinate reference follows declared labels rather than a simulator's storage layout. The suite now has 14,238 tests, including 7,345 generated tests; all earlier tests and expectations remain unchanged.
- Seven [saved runs](../coverage/README.en.md) cover 192 cases each: Icarus Verilog 13.0 records 192 known; Verilator 5.054 records 144 pass / 48 known at seeds 1 and 73; kirimasim 0.1.1 `441dddbd0fcd` records 50 pass / 142 fail in each of four runs. The offset set has 2 pass / 94 fail; the zero-origin set has 48 pass / 48 fail. Only the 144 matching two-state Verilator cases gain its oracle. Independent AI review checks 3,456 output lines in two separately sealed source-derived sets: the original 96 before their expected/model comparison, then the additional 96 zero-origin controls before their own expected/model comparison. The reviewer had seen the original model before reviewing the second set. See [differences](simulator-differences.md#packed-lanes-20261119b).
- [Finite mutation checks](../coverage/qualification/packed-lanes-20261119b.json) cover eight successful 65-bit zero-origin controls with descending inner bounds and 16 one-edit programs that compile and exit normally but differ from unchanged expectations. This scope does not claim successful execution of the offset or ascending-inner cases. AI review and finite mutations are not human review or exhaustive proof. No new requirement bindings: design 11,428/12,332 (92.67%), reproducible execution 6,297/12,332 (51.06%); holds, baselines and denominator remain unchanged.

- Added 72 runtime wide division/remainder regressions at 63/64/65, 127/128/129 and 255/256/257 bits, signed and unsigned. Small divisors, powers of two, extrema, fixed-width overflow and compound array updates are checked against integer division truncated toward zero and a dividend-signed remainder. The recorded `+nonce=1` argument affects both operands; complete operands/results, the one-time index counter, neighboring guard and direct scalar controls are observed. The suite now has 14,310 tests, including 7,417 generated tests; earlier test sources and expected values remain unchanged.
- Seven [saved runs](../coverage/README.en.md) cover 72 cases each: Icarus Verilog 13.0 records 63 pass / 9 known; Verilator 5.054 records 71 pass / 1 known at each of seeds 1 and 73; kirimasim 0.1.1 `441dddbd0fcd` passes all 72 in four runs. The 63 Icarus matches and nine Verilator-only matches qualify every case against a fixed release. Independent AI review derived all 1,410 output lines from actual sources and primary clauses before inspecting expected files or the writer model. See [differences](simulator-differences.md#division-boundaries-20261119c).
- [Finite source-mutation checks](../coverage/qualification/division-boundaries-20261119c.json) record 16 successful controls across four forms, both signs and widths 65/257, plus 32 one-edit programs that compile and exit normally but differ from unchanged expectations. This is finite observability validation and AI review, not human review or exhaustive proof. No new requirement bindings, changed baseline, holds or denominator: design 11,428/12,332 (92.67%), reproducible execution 6,297/12,332 (51.06%).

- Added 54 four-state boundary regressions at 63/64/65, 127/128/129 and 255/256/257 bits. Complete-vector truth, bitwise operators, reductions, equality and right-sided wildcards, conditional merging and signed shifts place X/Z at and around storage-word edges. Known controls and separate pre-operation/final two-state conversions expose controlling-bit and conversion-order errors. Shift amounts retain all 65 bits, including a known high bit at position 32 and unknown bits at 32/64. The suite now has 14,364 tests, including 7,471 generated tests; earlier tests and expectations remain unchanged.
- Seven [saved runs](../coverage/README.en.md) cover 54 cases each: Icarus Verilog 13.0 records 45 pass / 9 known; Verilator 5.054 records 54 known at each of seeds 1 and 73; kirimasim 0.1.1 `441dddbd0fcd` passes all 54 in four runs. Only the 45 matching Icarus cases gain its oracle. All cases are four-state and none uses Verilator as an oracle. Independent AI review derived all 14,651 output lines from the actual corrected sources before inspecting expected files or writer models. See [differences](simulator-differences.md#fourstate-boundaries-20261119d).
- [Finite source-mutation checks](../coverage/qualification/fourstate-boundaries-20261119d.json) record 12 successful controls across six forms and widths 65/257, with 24 one-edit programs that compile and exit normally but differ from unchanged expected outputs. These are finite fault examples and AI review, not exhaustive proof or independent human review. No requirement bindings, baseline, holds or denominator change: design 11,428/12,332 (92.67%), reproducible execution 6,297/12,332 (51.06%).

- Added 90 runtime arithmetic-context regressions at 63/64/65, 127/128/129 and 255/256/257 bits, with both left-operand signs. Multiplication, carry, borrow, unary negation and mixed signing compare direct double-width results, narrow captures, typedef casts, self-determined concatenations and explicit signed/unsigned controls. The stored `+nonce=1` affects both operands. Every input, intermediate and high word is observed, together with expression widths. The suite now has 14,454 tests, including 7,561 generated tests; earlier tests and expectations remain unchanged.
- Seven [saved runs](../coverage/README.en.md) cover 90 cases each: Icarus Verilog 13.0, Verilator 5.054 at seeds 1 and 73, and kirimasim 0.1.1 `441dddbd0fcd` in four runs all pass all 90. The fixed-release oracle uses the 90 Icarus successes. Independent AI review derives all 7,380 stdout lines from actual source using a separate typed expression interpreter before inspecting expected files or writer helpers. See [context controls](simulator-differences.md#arithmetic-context-20261119e).
- [Finite source-mutation checks](../coverage/qualification/arithmetic-context-20261119e.json) record 20 successful controls across five forms, both signs and widths 65/257, with 40 one-edit programs that compile and exit normally but change a full result or narrow capture. These finite examples and AI review are not exhaustive proof or human review. No requirement binding, baseline, holds or denominator changes: design 11,428/12,332 (92.67%), reproducible execution 6,297/12,332 (51.06%).

- Added 72 runtime integral-power regressions at 63/64/65, 127/128/129 and 255/256/257 bits, with signed/unsigned bases. Positive and negative exponents, complete 65-bit exponent values and explicit X/Z operands compare direct double-width results, captured narrow words and final two-state conversion. Known low-bit updates use the recorded `+nonce=1` while preserving every other supplied X/Z bit. The suite now has 14,526 tests, including 7,633 generated tests; earlier tests and expectations remain unchanged.
- Seven [saved runs](../coverage/README.en.md) cover 72 cases each: Icarus Verilog 13.0 records 54 pass / 18 known; Verilator 5.054 records 36 pass / 36 known at each of seeds 1 and 73; kirimasim 0.1.1 `441dddbd0fcd` passes all 72 in four runs. Only the 54 Icarus matches gain its oracle. The 36 negative/unknown cases are four-state and carry no Verilator oracle. Independent AI review derives all 3,924 stdout lines before opening expected files or writer helpers. See [differences](simulator-differences.md#power-boundaries-20261119f).
- [Finite source-mutation checks](../coverage/qualification/power-boundaries-20261119f.json) record 16 successful controls across four forms, both signs and widths 65/257, plus 32 one-edit programs that compile and exit normally but corrupt a narrow result or final conversion. These are finite observation examples and AI review, not exhaustive proof or human review. No requirement binding, baseline, holds or denominator changes: design 11,428/12,332 (92.67%), reproducible execution 6,297/12,332 (51.06%).

- Added 180 wide numeric-text regressions at 32/33, 64/65, 128/129 and 255/256/257 bits, with signed and unsigned destinations. Decimal/binary/hex/octal scans, exact formatting, round trips, maximum field widths and invalid-input guards observe all values and assignment counts. Ninety original string `putc` updates are paired with ninety equivalent direct-index controls; both record `+digit=1`. Prepared input text is independent of simulator formatting. The fixed suite now has 14,706 tests, including 7,813 generated tests; earlier sources and expectations are unchanged.
- Seven [saved runs](../coverage/README.en.md) cover 180 cases each: Icarus 13.0 records 36 pass / 144 known; Verilator 5.054 records 20 pass / 160 known at seeds 1 and 73; kirimasim 0.1.1 `441dddbd0fcd` passes all 180 in four runs. Fixed-release oracles cover 36 Icarus direct-index controls and ten original two-state Verilator cases; 134 cases remain spec-only. Independent AI review derived 5,688 output lines in two separately sealed sets: original ninety before their expected/model comparison, then direct-index ninety before their own comparison. The original model was already known for the second set. See [differences](simulator-differences.md#wide-scan-20261119g).
- [Finite observability checks](../coverage/qualification/wide-scan-20261119g.json) cover twenty successful signed controls across all five forms, both string edits and widths 65/257, plus forty one-edit programs that compile and exit normally but change scanned values or invalid-input guards. This is AI review and finite validation, not human review or exhaustive proof. No new requirement bindings, baseline, holds or denominator changes: design 11,428/12,332 (92.67%), reproducible execution 6,297/12,332 (51.06%).

- Added 192 static-destination nonblocking-assignment regressions at 63/64/65, 127/128/129, 255/256/257 and 511/512/513 bits. Whole words, boundary-crossing 17-bit slices, ordered overlaps and fixed arrays combine bit/logic storage with immediate and intra-assignment-delayed updates. Inputs and runtime coordinates change after scheduling, while observations distinguish Active, the next time's Active and completed updates. The fixed suite now has 14,898 tests, including 8,005 generated tests; earlier sources and expectations are unchanged.
- Seven [saved runs](../coverage/README.en.md) cover 192 cases each: Icarus Verilog 13.0 passes all 192; Verilator 5.054 records 192 known at seeds 1 and 73; kirimasim 0.1.1 `441dddbd0fcd` passes all 192 in four runs. Every case observes X/Z input values even when its destination is bit storage, so none lists Verilator as an oracle. Independent AI review derived all 5,280 expected lines from actual sources and primary scheduling/type clauses before inspecting expected files or writer helpers. See [differences and scope](simulator-differences.md#nba-boundaries-20261119h).
- [Finite observability checks](../coverage/qualification/nba-boundaries-20261119h.json) cover 32 successful controls across four forms, both states, both timings and widths 65/513, plus 64 one-edit programs that compile and exit normally but change deferred-update timing or lose a captured source. This is AI review and finite validation, not human review or exhaustive proof. No new requirement bindings, baseline, holds or denominator changes: design 11,428/12,332 (92.67%), reproducible execution 6,297/12,332 (51.06%).

- Added opt-in `integral_power_context` random exploration, reusing the fixed integral-power reference while varying arbitrary known/X/Z operands, base/exponent signs and widths, destination context and final storage. Sixteen profiles are selectable; the default thirteen and Nightly's 96-case allocation are unchanged. Nine previous profile-selection/seed corpora preserve their materialized hashes. Fixed-suite counts and requirement coverage do not increase.
- Three seeds supply 288 distinct eight-vector programs. Four actual CLI runs per seed pass all 1,152 kirimasim executions on the freshly isolated, resolved `a6222f0656d4` build. Icarus 13.0 has 240 pass / 48 known; Verilator 5.054 passes all 23 known-only programs at both initialization seeds, excluding 265 four-state programs per seed. [Qualification and replay](random-cross-verification.en.md#opt-in-power-profile) distinguish 2,016 outcome records from 1,486 actual simulator invocations. Non-pass comparisons retain nonzero CLI exits and all evidence.
- Independent AI review checks 18,432 lines in three sealed source-derived sets, with prior fixed-power model knowledge disclosed. Thirteen new unit checks cover arithmetic boundaries, repeated squaring, validation and immutable replay/drift; sixteen successful controls and 32 compiled mismatch mutants check finite observation liveness. No human-review or exhaustive-proof claim; no old fixed inputs, random artifacts, requirement mappings, denominator, holds or baseline changed.

- Added 138 typed memory-file regressions at 255/256/257 and 511/512/513 bits. They reuse the existing source and reference logic across 23 frozen configurations: plain/enum bit/logic words, binary/hex text, known/X/Z data, full/middle/single source ranges, declaration directions and forward/reverse target loads with untouched guards. Independent canonical input prevents a matching writer/reader mistake from being the only observation. The suite now has 15,036 fixed tests, including 8,143 generated tests; prior sources, expectations and finite-model rows/bindings remain unchanged.
- Seven [saved runs](../coverage/README.en.md) cover 138 cases each: Icarus Verilog 13.0 records 90 pass / 48 known, Verilator 5.054 records 138 known at each of seeds 1 and 73, and kirimasim 0.1.1 `a6222f0656d4` passes all 138 in four runs. Only the matching 90 Icarus cases gain its oracle. Independent AI review derived 12,654 lines from corrected v3 sources before inspecting expected files or writer helpers. The prior private v2 scanner defect and its correction are preserved; all 138 expectations are unchanged. See [differences and scanner scope](simulator-differences.md#memory-file-boundaries-20261119k).
- [Finite qualification](../coverage/qualification/memory-file-boundaries-20261119k.json) records 46 successful 257/513-bit controls and 92 compiled, normally exiting mutations: restoring the overlapping-comment scanner bug or losing a loaded word. The shared [wide literal formatter](../generators/wide_literals.py) only splits exact-width source constants; all generated SV/expected bytes stayed identical when extracted from the new wrapper. This is finite validation and AI review, not human review or exhaustive proof. Requirement mappings, denominator, holds and baseline remain unchanged: design 11,428/12,332 (92.67%), reproducible execution 6,297/12,332 (51.06%).

- Added 16 focused negative integral-power regressions from our saved random-power findings. Bases zero, one, signed minus-one and unsigned three combine with signed exponent widths 3/8/32/65 and negative bounds/neighbors. Runtime `+nonce=1` supplies the base and flips a known exponent bit; 4 zero-base X cases remain separate from 12 known-only cases. The fixed suite now has 15,052 tests, including 8,159 generated tests. Prior test/support bytes and requirement mappings remain unchanged.
- Seven [saved runs](../coverage/README.en.md) record Icarus 13.0 with 16 known, Verilator 5.054 with 12 pass / 4 known at each seed 1 and 73, and kirimasim 0.1.1 `a6222f0656d4` with 16 pass in each of four runs. Only the matching 12 known-only Verilator cases gain its oracle. Independent AI source-first review derives 564 output lines; [finite qualification](../coverage/qualification/negative-power-controls-20261119l.json) records 16 passing originals and 32 compiled, normally exiting corruptions. See [scope and observed differences](simulator-differences.md#negative-power-controls-20261119l). Design coverage stays 11,428/12,332 (92.67%); reproducible execution stays 6,297/12,332 (51.06%).

- Added 312 conditional/comparison regressions at 255/256/257 and 511/512/513 bits: 32 frozen conditional and 20 comparison configurations per width. The existing clause-based sources/references and wide-literal formatter are reused without changing old finite-model rows or requirement bindings. The fixed suite reaches 15,364 tests, including 8,471 generated tests; all prior test/support bytes are preserved.
- Seven [saved runs](../coverage/README.en.md) record Icarus 13.0 with 300 pass / 12 known, Verilator 5.054 with 120 pass / 192 known at each seed 1 and 73, and kirimasim 0.1.1 `a6222f0656d4` with 312 pass in each of four runs. Only the 300 matching Icarus cases gain its oracle; the 12 Z-merge differences remain spec-only. Independent AI derives 1,344 lines from actual sources before reading expected files or writer helpers. [Finite qualification](../coverage/qualification/wide-values-20261119m.json) records 104 successful 257/513-bit originals and 208 compiled, normally exiting result-observation corruptions. See [differences and limits](simulator-differences.md#wide-values-20261119m). Design coverage remains 11,428/12,332 (92.67%) and reproducible execution 6,297/12,332 (51.06%).

- Added 16 paired constant/runtime negative integral-power regressions, independently checking typed localparam and runtime values against Table 11-4 before case-equality comparison. They preserve the previous focused runtime mechanisms, including required `+nonce=1`, with four zero-base X cases separate from twelve known-only cases. The fixed suite is now 15,380 tests, including 8,487 generated tests; earlier test/support bytes and mappings stay unchanged.
- Seven [saved runs](../coverage/README.en.md) record Icarus 13.0 with 16 known, Verilator 5.054 with 12 pass / 4 known at each seed 1 and 73, and kirimasim 0.1.1 `a6222f0656d4` with 16 pass in each of four runs. Additional Icarus captures show all 304 constant result observations match, while 247 runtime result observations differ and 57 match; all 76 paired equality lines differ. This isolates an observed constant/runtime path difference without identifying an internal cause or granting an oracle to whole failing cases. Independent AI derives 1,172 lines. [Finite qualification](../coverage/qualification/constant-power-20261119n.json) records 16 passing originals and 32 compiled, normally exiting corruptions of either path. See [scope](simulator-differences.md#constant-power-20261119n). Design coverage remains 92.67% and reproducible execution 51.06%; no new requirement bindings, holds or baseline changes.

- Added two opt-in random wide conditional/comparison profiles, making eighteen selectable while keeping thirteen defaults, all previous sixteen profile streams and fixed-suite inputs unchanged. Three independently reviewed corpora contain 288 programs / 2,304 vectors / 4,608 lines; kirimasim `a6222f0656d4` passes all 1,152 executions. Icarus records 281 pass / 7 known. Across two initialization seeds, Verilator records 266 pass / 26 known / 284 four-state exclusions; 26 known-only wildcard build failures remain explicit. [Methods and qualification](random-cross-verification.en.md#opt-in-wide-value-profiles) include fourteen unit checks, 32 passing finite controls / 64 compiled corruptions, saved replay and old-profile preservation. No fixed test, requirement mapping, baseline, hold or old history/evidence changed.

- Added192wide shift regressions at255/256/257 and511/512/513bits, using32 frozen configurations perwidth and the existing positional reference. All four shifts cover counts0/1/W-1/W/W+1/X/Z at everywidth with signs, destination contexts and bit/logic conversion. Runtime `+nonce=1` supplies a cleared known middle sourcebit; all final inputs, results and natural/count/destination widths are observed. Prior tests and finite-model rows/bindings remain unchanged. The suite now has15,572fixed tests, including8,679generated tests.
- Seven [saved runs](../coverage/README.en.md) record Icarus13.0 with192pass, Verilator5.054 with120pass/72known at seeds1/73, and kirimasim0.1.1 `a6222f0656d4` with192pass in each of four runs. All192gain an Icarus oracle; no Verilator token is added. Independent AI derives768lines before reading expectations/writer helpers and checks a separate bit-plane calculation. [Finite qualification](../coverage/qualification/wide-shifts-20261119p.json) records64passing originals and128compiled, normally exiting high/low result-bit corruptions. See [scope and limits](simulator-differences.md#wide-shifts-20261119p). No new requirement mappings, denominator, holds or baseline changes; design92.67% and reproducible execution51.06% remain unchanged.

- Added180explicit-cast regressions at255/256/257 and511/512/513bits, using30frozen configurations perwidth and the existing clause reference. Size/signing/typed bit/typed logic casts expose intermediate values before optional signed addition and final bit/logic storage. Runtime `+nonce=1` supplies a known middle inputbit; full input/intermediate/final values and widths remain visible. The fixed suite reaches15,752tests, including8,859generated tests; earlier inputs and finite-model rows/bindings remain unchanged.
- Seven [saved runs](../coverage/README.en.md) record Icarus13.0 with180pass, Verilator5.054 with60pass/120known at seeds1/73 and kirimasim `a6222f0656d4` with180pass in each of four runs. All180gain Icarus tokens only. Two independent AI source calculations derive900lines before expectations or writer/helper reads. [Finite qualification](../coverage/qualification/wide-casts-20261119q.json) records60passing257/513-bit originals and120compiled, normally exiting corruptions of the separately observed intermediate/final results. See [scope](simulator-differences.md#wide-casts-20261119q). No new requirement bindings, denominator, holds or baseline changes; design92.67% and reproducible execution51.06% remain unchanged.

- Added 108 force/release regressions at 255/256/257 and 511/512/513 bits, retaining 18 frozen configurations per width and the existing deterministic phase model. Variable, continuously driven variable, procedural-continuous, net, guarded-net-slice and wired-or targets preserve distinct release behavior. Unknown-force query cases also print every bit; guarded slices retain two bits at each end. The fixed suite reaches 15,860 tests, including 8,967 generated tests. Earlier inputs and finite-model rows/bindings remain unchanged.
- Seven [saved runs](../coverage/README.en.md) record Icarus 13.0 with 96 pass/12 known build failures, Verilator 5.054 with 72 pass/36 known at seeds 1/73 and kirimasim `a6222f0656d4` with 108 pass in each of four runs. Oracle tokens are Icarus for 96, Verilator for 6 and spec-only for 6. Independent AI derives 816 lines from actual source before expectations or the writer/reference. [Finite qualification](../coverage/qualification/wide-forces-20261119r.json) records 36 passing controls and 72 compiled, normally exiting forced-value/post-release-update corruptions. See [scope](simulator-differences.md#wide-forces-20261119r). No new requirement mappings, denominator, holds or baseline changes; design 92.67% and reproducible execution 51.06% remain unchanged.

- Added 36 constant/runtime function regressions at 255/256/257 and 511/512/513 bits across module, package and static-class scopes and both signednesses. Legal constant calls retain literal or predeclared parameter actuals; runtime variable actuals depend on `+nonce=1`. Full inputs remain visible after direct input-copy leaf calls, alongside folded/runtime wrapper results, signed decimal values and declared result widths. The fixed suite reaches 15,896 tests, including 9,003 generated tests. Original helpers and inputs remain unchanged.
- Seven [saved runs](../coverage/README.en.md) record Icarus 13.0 with 24 pass/12 known class-form build failures, Verilator 5.054 with 36 pass at seeds 1/73 and kirimasim `a6222f0656d4` with 36 pass in four runs. Oracle tokens are 24 Icarus and 12 Verilator. Independent AI derives all 720 lines before expectations or writer/helper reads, using two source-only calculations. [Finite qualification](../coverage/qualification/wide-constant-calls-20261119s.json) records 12 successful controls and 48 compiled, normally exiting corruptions of folded, runtime-wrapper, direct-leaf and caller-retention observations. See [scope](simulator-differences.md#wide-constant-calls-20261119s). No new requirement mappings or denominator/hold/baseline changes; design 92.67% and reproducible execution 51.06% remain unchanged.

- Added two opt-in wide shift/cast random profiles, making twenty selectable while preserving thirteen defaults and every previous eighteen-profile stream. Three saved corpora contain 288 programs / 2,304 vectors / 5,760 independently derived lines. Twelve real CLI invocations record 1,152 kirimasim passes, 288 Icarus passes and 300 Verilator passes / 276 four-state exclusions before compilation; 1,740 runtimes and 588 comparator builds remain separate. [Methods and qualification](random-cross-verification.en.md#opt-in-wide-bit-operation-profiles) include fifteen unit checks, immutable replay, 32 successful finite controls / 64 compiled corruptions and preservation hashes. No fixed input, mapping, denominator, baseline, hold or old history/evidence changes.

- Added 36 known-only runtime argument-passing controls at 255/256/257 and 511/512/513 bits across output/inout/ref and both signs. A separate ref witnesses the same automatic local after the editable formal is changed but before return. Full before/inside/after/return fields distinguish immediate alias updates from copy-out; an input-formal control checks caller retention. Four-word packed returns, signed decimals, outer caller values and widths are visible. The fixed suite reaches 15,932 tests, including 9,039 generated tests; old inputs/helpers remain unchanged.
- Seven [saved runs](../coverage/README.en.md) record Icarus 13.0 with 36 known build failures, Verilator 5.054 with 36 pass at seeds 1/73 and kirimasim `a6222f0656d4` with 36 pass in four runs. All 36 receive Verilator tokens. [Review provenance](simulator-differences.md#wide-runtime-aliases-20261119u) explicitly rejects private drafts with a reserved formal name: corrected legal v3 retains all 648 expected lines, and both independent methods recompute them after prior expectation/model knowledge. [Finite qualification](../coverage/qualification/wide-runtime-aliases-20261119u.json) records 12 successful controls and 36 compiled, normally exiting pass-mode/return mutations. No new mappings, denominator, holds or baseline changes; design 92.67% and reproducible execution 51.06% remain unchanged.

- Added 36 known-only format/scan round trips at 255/256/257 and 511/512/513 bits, with both signs and binary/hexadecimal/decimal formats. Runtime-dependent inputs expose complete source values, minimum-width text and length, parsed values, successful-conversion counts and unchanged sources separately. Only hexadecimal needs explicit lowercase normalization. The fixed suite reaches 15,968 tests, including 9,075 generated tests; earlier inputs/helpers remain unchanged.
- Seven [saved runs](../coverage/README.en.md) record Icarus 13.0 with 24 pass/12 known hex build failures, Verilator 5.054 with 24 pass/12 known decimal output differences at seeds 1/73, and kirimasim `a6222f0656d4` with 36 pass in four runs. Oracle tokens are 24 Icarus and 12 Verilator. Two source-first AI methods derive 504 lines; a later identity refinement removes redundant lowercase calls only from binary/decimal sources without changing expected bytes. [Finite qualification](../coverage/qualification/wide-format-roundtrips-20261119v.json) records 12 successful controls and 36 compiled formatting-input/parsed-bit/conversion-count changes. See [scope](simulator-differences.md#wide-format-roundtrips-20261119v). No new mappings or denominator/hold/baseline changes; design 92.67% and reproducible execution 51.06% remain unchanged.

- Added 96 read-only packed-array controls at 255/256/257 and 511/512/513 bits. Separate row/bit programs cross both directions of both packed dimensions and zero/nonzero inner origins. Literal and runtime array reads are checked against independently addressed flat-vector controls, with runtime-dependent payload/indices and complete before/after values. No element writes follow whole-array initialization. The fixed suite reaches 16,064 tests, including 9,171 generated tests; old inputs/reference helpers remain unchanged.
- Seven [saved snapshots](../coverage/README.en.md) retain Icarus 13.0 with 48 row passes/48 known bit-build failures, Verilator 5.054 with 96 passes at seeds 1/73, and kirimasim `a6222f0656d4` with 60 pass/36 runtime output differences in every one of four runs. Oracle tokens are 48 Icarus and 48 Verilator; no kirimasim failure is suppressed. Independent AI derives 1,728 lines before expectations/writer/helper reads. [Finite Verilator qualification](../coverage/qualification/packed-read-controls-20261119w.json) records 32 successful controls and 64 compiled, normally exiting observation changes. [Scope](simulator-differences.md#packed-read-controls-20261119w) also separates a four-run recheck of 192 existing packed-lane cases on `a6222f0656d4` (50 pass/142 output differences each; zero new cases). No new mappings, denominator, holds or baseline changes; design 92.67% and reproducible execution 51.06% remain unchanged.

- Added the opt-in wide numeric format/scan profile, twenty-one selectable profiles with thirteen unchanged defaults, 288 saved programs and 2,304 vectors. [Methods](random-cross-verification.en.md#opt-in-wide-format-scan-profile) retain 7,200 independently derived lines, 1,152 kirimasim passes, Icarus 185 passes/103 known build failures and Verilator 398 passes/178 known runtime mismatches. The 1,913 runtimes and 864 comparator builds (103 failed) stay distinct. Fifteen unit checks and 24 controls/72 compiled corruptions supplement immutable replays. Fixed tests, mappings, histories and earlier corpora are preserved. The Check documentation job receives 60 minutes after observed 45-minute job-limit cancellations, with every check retained.

- Added 72 positive numeric field-width controls, making 16,136 fixed tests / 9,243 generated tests. Source widths 255/256/257 and 511/512/513 cover both signs, three radices and fields 3/W+2 through the unchanged round-trip fixture. [Scope](simulator-differences.md#wide-format-fields-20261119y) records Icarus 24 pass/24 binary runtime differences/24 hex build failures; Verilator each 48 pass/24 decimal runtime differences; kirimasim four times 72 pass. Two independent AI methods derive 1,008 lines; finite checks contain 24 controls/72 compiled corruptions. Old inputs/history/ledgers are preserved; no new mappings and design 92.67% / reproducible execution 51.06% remain unchanged.

- Added 48 query boundary controls using unchanged eight-form fixtures at 255/256/257 and 511/512/513 bits. The suite reaches 16,184 fixed / 9,291 generated tests. [Scope](simulator-differences.md#wide-bitvector-queries-20261119z) retains Icarus 48 pass, kirimasim four times 48 pass, and Verilator each 18 pass/6 known build failures/24 known runtime differences. Independent AI derives 276 lines by two methods; a six-comment accuracy correction preserves all bodies/expectations. Finite checks add 16 controls/32 compiled corruptions. Old inputs/history and protected ledgers are unchanged, with no new mappings; design92.67% / reproducible execution51.06% remain unchanged.

- Added the opt-in wide bit-query profile: twenty-two selectable profiles and thirteen unchanged defaults. The saved 288 programs / 2,304 vectors have 9,504 independently derived lines. [Methods](random-cross-verification.en.md#opt-in-wide-bitquery-profile) retain 1,152 kirimasim passes, 288 Icarus passes and Verilator 0 passes / 262 known build failures / 314 four-state exclusions. The 1440 runtimes, 550 comparator builds and 262 failed builds stay separate. Fifteen unit checks, immutable replays and 16 controls / 32 compiled corruptions supplement the evidence. Fixed counts, ledgers, history and earlier corpora remain unchanged.

- Added 60 wide array-shape controls through unchanged ten-form fixtures, reaching 16,244 fixed / 9,351 generated tests. [Scope](simulator-differences.md#wide-array-shapes-20261119ab) records Icarus 12 build failures / 36 exit-1 runtime failures / 12 exit-0 mismatches; Verilator each 30 pass / 30 known; kirimasim four times 48 pass / 12 explicit unsupported. Two AI methods derive 714 lines; finite checks retain 16 controls / 32 compiled corruptions. Four separate current-core runs of 756 unchanged earlier cases all pass, adding no test counts or mappings. CI adds unittest verbosity only, retaining every check and the inherited 60-minute allowance. Old inputs/history/ledgers are preserved; design 92.67% and reproducible execution 51.06% remain unchanged.

- Store the generated test-matching JSON without indentation or optional separator spaces: 57,281,277 to 45,439,021 bytes (54.63 to 43.33 MiB). Every parsed field, record, schema value and input fingerprint is identical; the existing Markdown views remain unchanged. This addresses the observed GitHub file-size warning for the current working file. Earlier Git blobs, functional history, source inputs, ledgers, holds and baselines remain intact; no history rewrite, Git LFS migration, new cases or mappings are introduced.

- Resolve each registered test path once within a coverage execution call, reusing its ID alongside the existing per-call input digests. The complete real 493-snapshot comparison retains exactly 273 eligible / 220 ignored snapshots and all 9,686 executed requirements; full return objects match byte-canonically. ID resolutions fall from 4,107,012 to 6,644. Freshness, runner, oracle, status and collective-group checks remain unchanged. The full copied coverage fixture, all five integration invocations and every unit assertion are retained. This removes a measured scaling cost without claiming a simulator-speed change or proving every earlier CI timeout cause. No new cases, mappings, data/history changes, or extra skips are introduced.

## 2026-11-20

### Requirements without tests in clauses 2, 7, 14, 15, 23 to 29, 32, 39 and 40 and Annexes A, I, L, M and N

- The 158 requirements without tests in the clauses that the work of 2026-11-14 and 11-15 did not take up (clauses 2, 7, 14, 15, 23 to 29, 32, 39 and 40 and Annexes A, I, L, M and N) were taken up as one part, with a writing agent and an independent verifying agent. Clauses 34 to 38 and Annexes C, G, H, J and K were not included.
- 27 tests were added and 36 requirements are now mapped, by new tests, by existing tests, and by groups of both. The verifier found all 27 tests correct and rejected 2 of the 38 proposals: for the argument checks of `$dist_chi_square` and `$dist_erlang`, a degree of freedom or stage count of 0 or below draws no random number even without the check, so the value and the seed cannot tell whether the check exists; only the number of warnings can.
- 97 requirements were left out: values the standard leaves open, rows that only permit, recommend or warn, rows whose kind does not fit the only way to observe them, contested readings, and rows that need library map files or SDF configuration files. 23 more, such as the VPI assertion rows of clause 39 and the SDF INTERCONNECT rows of clause 32, were deferred because none of the available simulators implements them.
- `ch20/test_dist_nonpositive_shape_argument_warns_keeps_seed` is the first test with `:expected_stdout_icarus:`. The standard fixes neither the wording nor the destination of a warning, and Icarus Verilog 13.0 writes the warnings to the standard output, so the test has an expected output for Icarus that includes the warning lines.
- `ch14/test_illegal_clocking_skew_real_constant` follows the text of 14.3 and makes the skew `#1.5`, which has no time unit and whose value is not an integer, a violation. Verilator 5.054 accepts it; the fixed kirimasim build `a6222f0656d4` does not support clocking input skews other than `#1step` yet.
- Design coverage goes from 92.67% (11,428/12,332) to 92.96% (11,464/12,332), reproducible execution coverage from 51.06% (6,297) to 51.20% (6,314), and execution coverage with Ghost and kirimasim from 78.54% (9,686) to 78.70% (9,705). The results are in `coverage/results/reqgap6-20261120-*.json`, and the differences of Icarus Verilog 13.0 and Verilator 5.054 are recorded. kirimasim `a6222f0656d4` passes 16 of the 27 tests and does not support 11; none fails.
- The suite now has 16,271 tests.

### The virtual interface port of a VPI test in ch37

- `ch37/test_vpi_io_decl_scope_typespec_ports` used `input var virtual tids_bus vif` as a module port. 25.9 forbids a virtual interface as a port, so the legal test held a violation. This was found when reviewing why Ghost rejected the design in the Nightly of 2026-11-19; kirimasim's slang front end rejects the port as well.
- The virtual interface formal moved to the argument `tv` of the task `t`, which 25.9 allows. The C code prints that the expression of the io declaration `tv` is a `vpiVirtualInterfaceVar`, and the expected output drops the port `vif` and renumbers the port indices.
- The interface port `b`, which has no modport, is now connected with the modport `bi.dev` (25.5), so that the test tells whether `vpiPortType` follows the declaration rather than the connection (37.14). The expected output does not change.
- An independent verifier checked the fixed test and the 12 updated mappings. `SV2023-37.13-EXTRACT-IO-REFERENCE` now also observes the virtual interface argument, and `SV2023-37.14-EXTRACT-PORT-FORMAL-TYPE` the connection of `b`. The results are in `coverage/results/vpi-io-decl-refinement-20261120-*.json`; Icarus Verilog 13.0, Verilator 5.054 and kirimasim cannot run this test.
- The input digest changed, so the saved match of Ghost is outdated, and execution coverage with Ghost and kirimasim goes from 78.70% (9,705) to 78.60% (9,693). Design coverage stays at 92.96% and reproducible execution coverage at 51.20%.

### Lyra Nightly suite partitioning

- The Lyra test step of [Nightly 44540686011](https://github.com/kurochan001/kirimasim-tests/actions/runs/44540686011) reached its 345-minute limit. Its log was retained, but the runner writes JSON only after finishing, so that night has no Lyra results.
- `lyra-shards` now runs four disjoint parts, selected by the SHA-256 of portable test ids, with the build resolved by `lyra-build`. Each keeps its own step limit and artifact. The `lyra` merge job validates all four parts against this checkout, preserving verdicts and rejecting missing, duplicate, partial, stale or differently configured results. Only the combined full suite enters `results-lyra`.
- Regression tests cover full assignment, portable partitioning, formal exclusion, complete union, rejected evidence and preservation of an existing output on failure. No SystemVerilog expectation or requirement mapping changed.
- The first verified four-part Nightly completed all 11 jobs, including publish. The combined Lyra result covered all 16,004 simulation tests and preserved every verdict and reason. The four suite steps took 4,278, 5,508, 4,824 and 4,101 seconds. [Nightly 44631823505](https://github.com/kurochan001/kirimasim-tests/actions/runs/44631823505) · [Verification record](../coverage/qualification/lyra-nightly-shards-20261120.json)

<a id="language-gap-second-pass-20261120"></a>

### Second pass over 269 remaining language requirements

- Revisited the 269 unmapped requirements in clauses 3–6, 8–13, 16–22, 30, 31 and 33. Separate AI writers and verifiers checked the standard and the complete observations. Twenty new tests and one unchanged existing test support fourteen new requirement mappings. Remaining items retain their individual investigation reasons; this does not make optional diagnostics or unspecified behavior mandatory.
- Three AND groups cover the four independent conditions of untyped and typed LHS assignment patterns and the two independent conditions of a typed pattern's RHS. New stimuli separate bit-stream type, assignment compatibility and bit count; the old scoped holds remain intact. A packed-integral width-only counterexample prevents an array-shape error from standing in for the width check.
- Four cases cover sequence-method clock inference across port/call contexts, checker variable models, covergroup construction-time filtering/distribution, and guarded versus unguarded foreach constraints. Three EVCD/PLA cases and an automatic nettype resolver complete further observations. The existing global-precision step test gains a mapping without changing its inputs.
- Independent verification excluded two IO candidates that fixed a diagnostic format or required an unproven EVCD command record, and three constant-function candidates whose nested actual might violate a separate constant-expression rule. Four report candidates were also withdrawn because the reporting mechanism is tool-specific. None enters the suite or coverage. All verification is by AI, not independent human approval.
- Recorded runs are `coverage/results/reqgap7-20261120-*.json`. Icarus Verilog 13.0 records ten nominal negative passes from unsupported LHS syntax and eleven known differences; those ten have no approved Icarus oracle and do not count for execution coverage. Verilator 5.054 at seeds 1 and 73 each records nine pass and twelve known; four passes are likewise unsupported untyped syntax and have no approved oracle. The fixed kirimasim `a6222f0656d4` records five pass and sixteen unsupported, with no fail.
- Design coverage is 93.07% (11,478/12,332), reproducible execution coverage 51.22% (6,316), and execution coverage including Ghost and kirimasim 78.70% (9,705). The suite has 16,291 tests. The input fingerprints of existing tests are unchanged.

<a id="dpi-vpi-gap-second-pass-20261120"></a>

### DPI/VPI gaps and a macro-token mapping correction

- Investigated all 216 remaining requirements in clauses 35, 37, 38 and Annex H. Seven new tests support eight mappings after separate AI specification reviews. The other 208 retain individual reasons for remaining unmapped; optional, undefined or application-only behavior is not assigned a mandatory output.
- New object-model observations distinguish call-site context from an argument's declaration scope, packed from unpacked interconnect arrays, interface/modport references from null constants, and the owning resolved class specialization of a virtual-interface declaration. Names, bounds, parameter values and object identity replace count-only or non-NULL observations. Original diagrams were visually checked; existing scoped holds on older test/requirement pairs remain intact.
- The API cases cover five delay-buffer counts crossed with all four min/typ/max and pulse-rejection flag combinations, propagation suppression followed by ordinary propagation, and two live thread identities across delay/event/wait resumes. All 36 expected lines across the seven tests were independently derived from the standard before comparison with the author's expectations. Private contract fixtures and fault injections check the readers; they are not simulator oracles.
- Fresh `coverage/results/reqgap8-20261120-*.json` records contain 28 results: Icarus 13.0 has one pass and six known unsupported cases; Verilator 5.054 at seeds 1 and 73 each has seven known unsupported cases; the fixed kirimasim `a6222f0656d4` has seven unsupported cases. Only the call-site case gains an Icarus oracle; the other six stay `spec`. No expectation is changed to match a tool.
- Withdrawn one older mapping, `SV2023-I.3-EXTRACT-SIGNED-TEXT`, and added scoped hold M130. Its unchanged helper removes spaces from expanded macro text, so even a header with the shift token split into two less-than tokens produces the old expected output. Separate C11 and C++17 controls compile an ordinary numerical invocation only with the correct header. The [finite qualification](../coverage/qualification/signed-macro-token-audit-20261120.json) records native helper executions, not fresh simulator passes. This decisive wrong-token example does not depend on deciding whether an equivalent alias definition is allowed.
- The old test, its oracle, expectations and saved results remain intact; they no longer establish that one textual requirement. Requirement definitions, the denominator and the printed bit-N expression are unchanged. The baseline records the specific withdrawal reason.
- Net design coverage is 93.13% (11,485/12,332); clauses 1–40 are at 92.21% (8,759/9,499). Reproducible execution remains 51.22% (6,316), with 6,026 simulator-confirmed rows and 290 formal-only rows. Including Ghost and kirimasim remains 78.70% (9,705). The suite has 16,298 tests, and all 16,291 existing test input graphs are unchanged. These are AI reviews, not independent human approval.

## 2026-11-21

### Stage 1 of the review: sampled human review, contested readings and the features added by 1800-2023

- Since no test has been checked by a person, `tools/review_sample.py` was added. It divides the tests without a fixed-release oracle into four strata (passing nowhere, on Ghost alone, on kirimasim and Ghost alone, or on a reference simulator) and writes review sheets drawn at random per stratum. A person's verdicts go to `coverage/human-review.json`, and the tool gives a one-sided 95% upper bound on the error rate of each stratum (3/n without errors, Clopper–Pearson otherwise). It changes neither tests nor `:spec_check:`. The first sample of 60 tests (8, 32 and 20) went to the owner with empty verdicts. [How to use it](review-sample.en.md).
- The 74 tests that the reviews of 2026-11-12 and 11-13 found to read two ways, and the 4 that rely on a gap in the standard, are now the ledger `coverage/interpretation-splits.json`, with both readings, the reading the expectation follows and the source. All 78 are unresolved. `tools/interpretation_splits.py` writes [the list](interpretation-splits.en.md), and the Nightly review candidates show their results apart; no count changes.
- The ledger `coverage/sv2023-features.json` and `tools/sv2023_features.py` cover 20 features added by 1800-2023: the 18 items of the DVCon tutorial and `ref static`, real coverpoints and type parameter restrictions. Whether these three are new in 2023 cannot be confirmed from the text of the standard alone. The tests of the ledger were checked by reading their code: 39 candidates of the regular expressions were left out and 12 tests they missed were added.
- 28 tests, all found correct by an independent verifier, were added for 11 thin features. `type(this)` and the `:initial`/`:extends`/`:final` of constraints, which lacked legal uses, now have four each, and every feature has three legal tests and, where the standard defines an illegal form, an illegal one. 13 are reproduced by Verilator 5.054 and carry `verilator@5.054`. Four tests of the ifdef expressions are held back: in tests/ch22 they would change the input digests of 11 existing include tests that read the whole directory, so the saved results of Ghost would go stale; they wait for the next re-save of Ghost's results.
- All new tests check requirement rows that already have a test. The matching kit adds no second check to such rows, so the coverage figures do not change. The results are in `coverage/results/sv2023-thin-20261121-*.json`. kirimasim `a6222f0656d4` rejects `a.find(, pos)`, which leaves out the iterator and gives only the index argument, although Syntax 7-5 of 7.12 allows it.
- The suite now has 16,326 tests. Design coverage 93.13% (11,485/12,332), reproducible execution coverage 51.22% (6,316) and execution coverage with Ghost and kirimasim 78.70% (9,705) are unchanged.

### Stage 1 of the review: triage and new tests for requirements without tests, metamorphic checks

- The 847 rows without tests were sorted into 245 that one run can observe, 279 that need setup and 323 out-of-scope candidates (an AI classification). [The triage](unmapped-requirements-20261120.en.md). The denominator is unchanged.
- Two writers wrote tests for the 51 rows marked observable in clauses 33, 38, 31, 35, 20 and 21, which have priority. An independent verifier found 12 of the 15 tests correct, and 2 of the 7 proposals are mapped (`SV2023-35.5.3-EXTRACT-OPTIMIZATION-BARRIER` and `SV2023-20.6.2-EXTRACT-BITS-DYNAMIC-RESTRICTIONS`). Three clause-38 tests were left out: they expected results for writes and registrations on objects that the standard only declares out of scope, without defining the outcome.
- On a closer look most of the other rows cannot be observed. 13 rows of clauses 38 and 35 can be reached only by a run-time misuse in C, but their kind is error, so no legal test can be mapped to them; the 6 rows of 20.10.1 depend on elaboration output, which the runners do not compare, and also have a mismatched kind; the 2 rows of 31.3.3 need the option for negative timing checks. Changing those kinds waits for the owner.
- `$set_coverage_db_name` and `$load_coverage_db` get no test: the database is saved after the run, and loading needs one that an earlier run wrote, so one run cannot show either.
- The 21 system tasks and functions used by one test only got a second test (seven tests), and two of the 39 clauses without a test with a fixed-release oracle, 4.9.2 and 10.10.3, got a test that Verilator 5.054 reproduces. The other 37 need syntax neither fixed release supports, or Verilator departs from the standard there.
- `tools/metamorphic.py` compares the outputs of a test and a transformed copy on one simulator, with three transforms: renaming, white space and comments, and a larger time unit. On Icarus Verilog 13.0 and kirimasim no transform changed an output. The known nondeterministic `$countones` of Icarus (20.9) appeared and now also varies on macOS. [Metamorphic checks](metamorphic.en.md).
- Design coverage goes from 93.13% (11,485/12,332) to 93.15% (11,487/12,332), clauses 1 to 40 to 92.23% (8,761/9,499), reproducible execution coverage stays at 51.22% (6,316 to 6,317), and execution coverage with Ghost and kirimasim goes from 78.70% (9,705) to 78.71% (9,706). The results are in `coverage/results/reqgap7-20261121-*.json`.
- The suite now has 16,338 tests.

### Documentation review

The README describes only the current state, so the following text of README.md and README.ja.md moved here.

- Requirement denominator: the [denominator review](denominator-review-20261028.en.md) approved 12,298 requirements after duplicate rows were merged. With the owner's approval, 34 rows that mixed an accepted and a rejected form were then split (7 on 2026-11-14 and 27 on 2026-11-15), and 76 rows got the kind or wording their observation needs (23 and 53): rows that could be shown only by a rejected design, and error rows that also stated a legal behavior.
- Simulation speed: the [2026-11-17 speed-improvement record for 0.1.1](simulation-speed-20261117.md) separates the full thirteen-input measurement at 7f5a9134 (ten inputs faster than Icarus) from the final three-input comparison at 1745b8fc. In that direct comparison only proc_wait had a smaller median time than Icarus; gate_udp and mem_rw were slower. Concurrent-CI limitations and all samples are recorded. The [2026-11-16 Mac/WSL2 comparison and countermeasure investigation](simulation-speed-20261116.md) records kirimasim 0.1.0 versus Icarus 14.0 devel, raw samples, data quality and measured prototype effects. The two WSL2 measurements have concurrent-load limitations, and the Linux prototype checks and timings are recorded too.
- Feature interactions: the failure count recorded in the [follow-up record](cross-verification-followup.en.md) went 11→9→4.

### Repository review

- Five AI reviewers read the repository as of `82b5713f`. No tool made a saved result or a published figure wrong; one test does, `ch23/test_vpi_port_kind_defaults`, whose `input int` port is a net of a type that a net cannot have. [The review record](repo-review-20261121.en.md) lists what was fixed and what waits.
- Fixed without invalidating saved results: the review sample tool (bare statuses of the results branch, one count per test, `contested` out of n, samples per frame), the illegal mark of the 1800-2023 features ledger, the wording "with Ghost and kirimasim" in the generated summary, four defects of the matching kit, a crash that the Lyra runner recorded as unsupported, three lint rules (`stderr-location`, `duplicate-field`, `lrm-clause`), duplicated history records after a rerun of the Nightly, the directory check of the private parser, the triggers of Check, and `generators/record_oracles.py`, which, run as documented, would have damaged 1,041 lines of `oracles.txt`.
- Fixes of existing tests (about 50) wait for the next re-save of Ghost's results, and eight runner defects for the next change of the runners; the list of tests is `docs/measurements/2026-11-21/repo-review-deferred.json`.
- The coverage figures do not change.

### Decisions after the repository review

- The kirimasim ratchet of the Nightly now also fails when a test that matched in the previous results becomes unsupported (`tools/results_ratchet.py`, owner's decision). A change to a known difference still does not fail it.
- The three files that were growing toward GitHub's limits are split (owner's decision): the coverage history `coverage/behavior-history.json` (29.9 MB) into one file a day under `coverage/behavior-history/`, the interaction summary `coverage/interaction-summary.json` (51.3 MB) into `coverage/interaction-summary/` (the plan and the runs of each simulator), and the matching inventory `coverage/test-matching.json` (45.6 MB) into `coverage/test-matching/` (one file per test directory). Each was reassembled and compared with the original before the original was removed. The Nightly's history on the results branch moves to daily files at its next publication. `tools/file_sizes.py --check` in Check fails on a tracked file over 40 MiB; the largest now is `coverage/behaviors.json` (29.7 MiB).

## 2026-11-22

- The sequence test now terminates, and the VPI test checks that `vpiInstance` returns the module that instantiated the interface. One of the 78 entries in the interpretation ledger was resolved, leaving 77 open. [Test corrections](https://github.com/kurochan001/kirimasim-tests/commit/67b4acd9) · [Ledger](interpretation-splits.en.md)

## 2026-11-23

- All 16,071 simulations matched in strict LRM mode on Ghost. Later that day the timeout for the 33-bit dynamic array product constraint test rose from 90 to 180 seconds. The eight-worker rerun matched all 16,071 cases, with the product test finishing in 66.78 seconds. [Run log](../coverage/results/ghost-local-20261123-strict-timeout180.log)

## 2026-12-01

- Six [waveform tests](wave-tests-20261201.md) and `tools/run_wave.py` read the VCD and FST dumps back with wellen, the reader of the Surfer viewer, for kirimasim's P13 ([Issue #110](https://github.com/kurochan001/kirimasim-tests/issues/110)). kirimasim `6703a5b0` and Icarus Verilog 13.0 matched five each; kirimasim writes an escaped instance name in FST with the white space that ends it.
- The waveform tests grew to twelve. A later Ghost build, after fixes for the private issues filed from them, matches nine of the twelve; its FST still declares net kinds and `time` variables as `wire` and merges a generate block with the instance inside it ([results](wave-tests-20261201.md#results-2026-12-01)).

## 2026-12-02

- A Ghost build after the fixes for the two remaining FST problems matches all twelve [waveform tests](wave-tests-20261201.md#results-2026-12-01) in both formats.
- A thirteenth waveform test checks that `$dumpon` dumps values written while dumping was off through a hierarchical name or a hierarchical task call; kirimasim `4133d0df` and Icarus Verilog 13.0 match it ([results](wave-tests-20261201.md#results-2026-12-02)).
- kirimasim `7881392117fa` runs virtual interfaces, so the cross model of the regions between a program and an interface gets the virtual interface route (`program_interface_regions@2`, 40 cases from 640 legal rows); it was the seventh of the [candidates waiting for kirimasim](cross-verification-followup.en.md#program-interface-virtual-route-20261202). The complete run of 4,519 cases records 4,019 pass, 484 unsupported and 16 fail; the eight new failures call an interface task or function through the virtual interface, filed as [kirimasim#149](https://github.com/kurochan001/kirimasim/issues/149).
- Thirteen regression tests probe boundaries that the audited simulator or kirimasim got wrong today: function-argument priority for narrow arguments (18.5.11), scoped assertion pass-action and off/on controls (39.5.1), interface subroutines called through a virtual interface (25.9), initializers of package, compilation-unit and class containers and structures (26.2, 8.7, 8.9), static containers in automatic subroutines (6.21), built-in methods on interface variables (25.7), string containers and queue element types in class properties, and string methods on array elements. Verilator 5.054 reproduces ten of them and Icarus Verilog 13.0 one; the failures of the audited simulator were reported privately, and the virtual interface calls as [kirimasim#149](https://github.com/kurochan001/kirimasim/issues/149).
- Corrected four existing tests. The negative cycle-delay test requires the source location and reason on the same error line in either order. The positive `$isunbounded` test now uses parameter names throughout. The two DPI fixtures call exported tasks through imported context tasks and use `int` task return types in C.
- Corrected the drivers in 34 tests that used continuous assignments with explicit strengths on vectors or `supply0` and `supply1` nets. Generator `interaction_udp@2` uses a tri-state buffer array for contention. kirimasim `91df496c` and the audited simulator matched all 34 tests, including the 25 selected UDP cases. [UDP model and validation](interaction-verification.en.md#array-connections-and-drive-strength-resolution-in-udps)

## 2026-12-03

- Every Nightly job passed. The `$finish(2)` diagnostic test matched on the audited simulator, and the Verilator job finished in about 185 minutes. [Nightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/46917455636) and [test-side issue #106](https://github.com/kurochan001/kirimasim-tests/issues/106)
- Corrected a VPI size callback test for §38.36.1. The test reads the old string with VPI inside the size callback and reads the new string after assignment. It also checks the sizes reported on growth and shrinkage of dynamic arrays, queues, and associative arrays. [VPI test](../tests/ch37/test_vpi_size_callbacks_precede_value_callbacks_and_report_new_size.sv)
- The coverpoint test still requires a warning for an expression that evaluates to X/Z. A sampling check verifies that the bin retains an explicit X/Z literal. The latest local build of the audited simulator matched both checks. [Coverpoint test](../tests/ch19/test_coverpoint_distinguishes_literal_unknowns_from_evaluated_unknowns.sv)
- Configured compilation units and FST output in the kirimasim runner and corrected fixtures for assertions, modports, interconnect, processes, and diagnostics. On kirimasim `27b94932bf48`, 19 of the 21 affected tests passed and two reported unsupported features. The audited simulator matched all 21. These 21 tests account for every verdict change in the full 22,797-test simulation run. [#113](https://github.com/kurochan001/kirimasim-tests/issues/113) through [#120](https://github.com/kurochan001/kirimasim-tests/issues/120)
- The Ghost runner now compares the observed `$stacktrace` frames in order and records missing library setup as unsupported. On the same build, the two stacktrace cases changed from fail to pass. Eighteen failures and two passes in the library cases changed to unsupported. Both precompiled-cell fixtures passed separate binding and missing-artifact controls through the dedicated checker. [Library maps #95](https://github.com/kurochan001/kirimasim-tests/issues/95), [stacktrace #96](https://github.com/kurochan001/kirimasim-tests/issues/96), and [precompiled cells #105](https://github.com/kurochan001/kirimasim-tests/issues/105)
- Revalidated the execution evidence after the Ghost runner changed. The current runs newly confirm 101 requirements. For 26 requirements, earlier confirmations need fresh evidence. The aggregate confirms 11,284 of 12,332 requirements, including 6,464 reproducible with public tools. [Coverage summary](behavior-coverage-summary.en.md)
- The kirimasim runner also compares the ordered stacktrace observations. On `27b94932bf48`, both cases changed from fail to pass, including the resumed task context. All other verdicts stayed the same in the full run. [#96](https://github.com/kurochan001/kirimasim-tests/issues/96) · [Run evidence](../coverage/results/kirimasim-stacktrace-revalidation-20261203.json)
- Scoped generic Ghost verdicts to its available setup. The interactive resume and compiler setup fixtures and the Icarus `$simtime` extension are reported as unsupported. The dedicated controls and the Icarus extension check matched. [#93](https://github.com/kurochan001/kirimasim-tests/issues/93), [#94](https://github.com/kurochan001/kirimasim-tests/issues/94), [#100](https://github.com/kurochan001/kirimasim-tests/issues/100)
- On kirimasim `e8812898f6c5` without Z3, the runner recategorized 44 legal cases that require the solver. The illegal solve-parentheses fixture still reports a failure. Seven confirmed simulator defects were filed with independent reproducers. [Suite #121](https://github.com/kurochan001/kirimasim-tests/issues/121) · [kirimasim #178](https://github.com/kurochan001/kirimasim/issues/178) through [#184](https://github.com/kurochan001/kirimasim/issues/184)

## 2026-12-05

- Mapped the four requirements left without tests by the December 4 fixes, so design coverage is back to 100.00% (12,332/12,332). A new VCD test reads the bits of a descending `[7:4]` and an ascending `[2:5]` net back under their declared indices, whether the dump declares each net as one vector or bit by bit (§21.7.2.3). Icarus Verilog 13.0 and kirimasim `402f217b` match it. The audited simulator renumbers every range to `[N-1:0]`, which was filed as private issue #4131. A new SDF test checks that naming an empty configuration file annotates the same delays as leaving `config_file` out (§32.9). The mappings of the scale-factor and scale-type requirements now state that the override of a configuration file's own directives is not checked portably, because §32.9 defines no grammar for the file; [`tools/run_sdf_config_override.py`](../tools/run_sdf_config_override.py) checks that part. [#129](https://github.com/kurochan001/kirimasim-tests/issues/129) · [Coverage summary](behavior-coverage-summary.en.md)
- Reran the 13 [waveform tests](wave-tests-20261201.md#results-2026-12-05): kirimasim `402f217b` matches 12 (kirimasim #147 remains), the audited simulator 13, and Icarus Verilog 13.0 8. With Surfer 0.7.0, the WCP commands worked on macOS and under Xvfb on Linux, while Surfer panics without a display; three names in its greeting are not accepted by its parser ([Surfer and WCP](wave-tests-20261201.md#surfer-wcp-2026-12-05)). Issue #110 was closed, and its part that waits for kirimasim P13 M2 and M4 moved to [#130](https://github.com/kurochan001/kirimasim-tests/issues/130).
- kirimasim `c738e43d910d` (0.4.1), built from the latest main, ran the 22,793 fixed simulation tests: 18,631 pass, 3,948 unsupported, 213 fail and one known difference. Of the 29 tests that changed from unsupported to fail, nine kirimasim bugs were filed as [kirimasim#190](https://github.com/kurochan001/kirimasim/issues/190) to [#194](https://github.com/kurochan001/kirimasim/issues/194) and 14 illegal tests that slang does not diagnose as [kirimasim#195](https://github.com/kurochan001/kirimasim/issues/195); five tests suspected on the test side and one contested reading are recorded in [#132](https://github.com/kurochan001/kirimasim-tests/issues/132) to [#134](https://github.com/kurochan001/kirimasim-tests/issues/134).
- Concurrent assertions and assertion control run on the same build, so the cross models `assertion_vector_query@2` (concurrent assertions added, 32 cases from 510 legal rows) and `assertion_control@1` (31 cases from 1,984 legal rows) were added. The cross selection now has 114 models, 4,552 cases and 195 chapter pairs, with 4,306 pass, 238 unsupported and 8 fail on kirimasim `c738e43d910d`. The December 2 run on `91df496c2005` that the README showed until then (113 models, 4,519 cases, 4,047 pass, 411 unsupported, 61 fail) stays in the [follow-up record](cross-verification-followup.en.md). [Added models](cross-verification-followup.en.md#assertion-models-20261205) · [Verilator 5.054 differences](simulator-differences.md#assertion-control-differences)
- A new ch9 test checks that a statement controlled by an event control or a `wait` finishes, including its own delays, event controls, `repeat` loop and `fork`...`join`, before the next statement of the block runs (§9.3.1, §9.4, A.6.5); a delay after a delay and an event control after a delay are the controls. Icarus Verilog 13.0, Verilator 5.054 (seeds 1 and 73) and kirimasim `c738e43d910d` match it. The audited simulator runs the next statement when the control is satisfied and crashes on one form; this was filed as private issue #4135, together with #4134 for `$countbits` in a concurrent assertion. [Test](../tests/ch9/test_statement_after_event_or_wait_control_finishes_before_the_next.sv)
- The owner decided [#132](https://github.com/kurochan001/kirimasim-tests/issues/132) to [#134](https://github.com/kurochan001/kirimasim-tests/issues/134) with the recommended options. #133: two runtime error regexes ask only for what §20.10 and §19.5.6 fix (an error on the line of the assertion, in either order; an error from the default sequence bin). #134: a bin value written with x or z follows §19.5.4 and a value that only evaluates to x or z follows §19.5.7 b) 3); the test now gets that x from a division by zero, and its expected output is unchanged. #132: the four end-of-trace ch16 tests require that an evaluation still running at the end of the run executes no action statement (§16.12.21, §16.14.1 to §16.14.3, Annex F.5.3.2), and the fourth was renamed `test_cover_property_negated_explicit_strong_runs_no_pass_at_end_of_trace`. The action statements of a finite run cannot show the default strength of §16.12.2, so that requirement has no witness now: design coverage is 99.99% (12,331/12,332) and execution coverage 91.70% (11,309/12,332). kirimasim `c738e43d910d` passes five of the seven tests; the audited simulator fails the four #132 tests.
- Followed up #132 and #134 at the owner's request. kirimasim's handling of a bin value that only evaluates to x or z (kept as `1x00`, matched with `===`, no §19.5.7 b) 3) warning) was filed as [kirimasim#196](https://github.com/kurochan001/kirimasim/issues/196), and the action statements that the audited simulator runs after `$finish` for evaluations still running as private issue #4136. Three new formal cases evaluate `a ##[1:$] b` without `strong` or `weak` as an assert, an assume and a cover attempt on every word of three ticks: a word with `a` and no `b` holds (`3f`) for assert and assume and is pending (`4f`) for cover (§16.12.2, Annex F.5.3.2). SymbiYosys 0.68 proves them, so §16.12.2 is mapped again and design coverage is back to 100.00% (12,332/12,332), with execution coverage at 91.71% (11,310/12,332). [Formal tests](../tests/ch16/test_formal_f531_implicit_cover.sv)

## 2026-12-06

- A manual Nightly on `9bf0dd389` passed every job ([run](https://github.com/kurochan001/kirimasim-tests/actions/runs/47537912140)). The audited simulator newly failed the VPI test of the thread identity on resume, a regression reported privately, and one randomization cross case that timed out only in CI.
- kirimasim `683c3126d60d` (0.5.0), built from the latest main, ran the fixed simulation tests: 27 changed from unsupported to fail. 15 need the negative timing check option of §31.9, which kirimasim does not have, so the kirimasim runner now reports a test with `:negative_timing: enabled` as unsupported without running it. An internal error for an interface net used by the module paths of two modules was filed as [kirimasim#201](https://github.com/kurochan001/kirimasim/issues/201), and nine illegal specify and timing check tests that slang also accepts as [kirimasim#200](https://github.com/kurochan001/kirimasim/issues/200). With the owner's approval, the negative cycle delay test also accepts a diagnostic that names the value, and the edge descriptor test ignores notifier changes at time 0. The tests mapped to requirements ran again on the same build after the runner change ([record](../coverage/results/kirimasim-mapped-witnesses-683c3126-20261206.json)).
- Cycle delays and synchronous drives run on the same build, so the cross model `cycle_delay_drive@1` (31 cases from 240 legal rows) was added. The rows whose first drive runs between events with `##` on its right side accept both readings of §14.16. The cross selection now has 115 models, 4,583 cases and 197 chapter pairs, and records 4,343 pass, 232 unsupported and 8 fail on kirimasim `683c3126d60d` ([follow-up record](cross-verification-followup.en.md#cycle-delay-drive-20261206)).
- Locally the audited simulator fails four of the 31 new cases: it rejects an automatic variable in `##(k)` on the right side of a synchronous drive, and `##0` between edges inside fork-join does not wait. Both were filed as private issues #4138 and #4139.
- The documents were reviewed: the README progress diagram shows the Nightly of December 6, the formal test count is 272, and the Nightly, chapter matrix, FAQ and method guides carry the current figures. The slang reference ran again at kirimasim's pin `1340a98f`: of the tests whose inputs are unchanged since 2026-11-14, 47 verdicts moved to the expected one and two away from it ([results](slang-reference.en.md#results-of-2026-12-06)).

## 2026-12-12

- [Xezim](https://github.com/aionhw/xezim), an open-source simulator in Rust
  with its own front end, joined the comparison (`tools/run_xezim.py`). Like
  Lyra it counts in behavioral and interaction coverage, and Nightly builds
  the latest `main` in each run. A local run of `d79a26a4` (0.11.7, macOS)
  matched 16,834 of the 22,858 non-formal tests, with 29 unsupported. Among
  the others, 3,784 printed different output, 1,164 illegal designs were
  accepted, 282 errors named no `file:line`, 282 VPI applications did not
  build against Xezim's headers (constants such as `vpiAttribute` are
  missing), 123 DPI tests did not build (`SV_CANONICAL_SIZE` is missing from
  its `svdpi.h`) and 4 runs timed out. All four program VPI checks fail as
  well.
- The README's series table lists [kirima-meta](https://github.com/kurochan001/kirima-meta),
  which records the revisions of the series' repositories, this one included.
- The kirimasim runner reports 21 tests as unsupported without running them
  (`DEDICATED_SETUP` in `tools/run_kirimasim.py`), because they need a setup
  that kirimasim has no option for: 17 library map tests, 2 tests of cells
  compiled separately, and one test each for a resume after `$stop`, the
  standard include location and a selected default keyword set. They were 21
  of kirimasim's 238 failures in the Nightly of December 11. The options were
  requested as kirimasim [#231](https://github.com/kurochan001/kirimasim/issues/231), [#232](https://github.com/kurochan001/kirimasim/issues/232) and [#233](https://github.com/kurochan001/kirimasim/issues/233).
  Because the runner changed, the 7,179 tests mapped to requirements and the
  4,583 cross tests ran again on the same build, `683c3126d60d`
  ([record](../coverage/results/kirimasim-mapped-witnesses-683c3126-20261212.json),
  [cross tests](../coverage/interaction-results/full-20261212-kirimasim-683c3126-dedicated-setup.json)).
  Only those 21 tests changed, from fail to unsupported.
- kirimasim 0.6.0 added `--negative-timing-checks=on` (§31.9). The kirimasim
  runner now runs the 19 tests with `:negative_timing: enabled` with it, once
  a control shows that the build has the option and that only the option
  delays the references of negative limits. The control is that of the Ghost
  runner with nets as the timing check terminals, which kirimasim requires.
  Builds without the option still report these tests as unsupported. The
  example in 31.9.1 delays the reference by the size of the limit, while the
  delays of Figure 31-6 in 31.9.2 keep the delayed reference a unit of
  precision inside the windows, as kirimasim does. Seven tests whose expected
  times depended on this now use a precision of 100 ps, finer than their time
  unit of 1 ns, so that `$time` gives the same times under either reading.
  Ghost, which delays by the size of the limit, still matches all 20 of its
  negative timing tests on the same build and profile
  ([record](../coverage/results/ghost-negative-timing-qualified-20261212.json)).
  On `883908cef85f`, 13 of the 19 match, 4 are unsupported (a timing check
  terminal that is not a net) and 2 fail
  ([record](../coverage/results/kirimasim-negative-timing-883908ce-20261212.json)).
  One stops with an internal error when a timing check terminal is connected to
  a net ([kirimasim #234](https://github.com/kurochan001/kirimasim/issues/234)).
  In the other, a module path output does not wait for the longer delay of the
  clock, because kirimasim reads that rule of 31.9.1 as met only when the
  model reads the delayed signal. Because the runner changed
  again, the tests mapped to requirements and the cross tests ran again on
  `683c3126d60d`, which has no such option. The results did not change
  ([record](../coverage/results/kirimasim-mapped-witnesses-683c3126-20261212-negative-timing.json),
  [cross tests](../coverage/interaction-results/full-20261212-kirimasim-683c3126-negative-timing.json)).

## 2026-12-13

- The kirimasim reading of the output rule of 31.9.1, under which a module
  path output waits for a longer delayed timing check signal only when the
  model reads that signal, was reported as
  [kirimasim #235](https://github.com/kurochan001/kirimasim/issues/235). The
  test stays as it is.
- `test_inconsistent_negative_timing_recalculates_after_each_relaxation`
  relaxed the inconsistent limits in an order that only one reading of 31.9.1
  gives. It set to 0 the smallest negative limit among the checks that still
  conflict (-7, then -2), while kirimasim takes the smallest negative limit of
  all the checks (-7, -4, then -2). The limits are now -7, -2 / -5, -3. With
  them, both readings relax -7 and then -5 and delay `y` by 3. The precision
  is now 100 ps, as in the seven tests of December 12. Ghost still matches all
  20 negative timing tests. kirimasim `883908cef85f` still matches 13 of its
  19; this test stays unsupported there because its terminals are variables,
  and a copy with nets as terminals matches. The two records of December 12
  were written again
  ([Ghost](../coverage/results/ghost-negative-timing-qualified-20261212.json),
  [kirimasim](../coverage/results/kirimasim-negative-timing-883908ce-20261212.json)).
- The two inconsistent negative limit tests check the warning of 31.9.1 with
  `:expected_stderr_regex:`. The words of that regex also matched the name of
  the test module, `test_inconsistent_...`, so any warning that named the
  module counted, even a timing violation in a run without negative timing
  checks. The words are now matched whole, and the regex also takes
  kirimasim's wording ("have no delays that meet them"). The warnings of
  Ghost and of kirimasim with `--negative-timing-checks=on` match; runs
  without the option no longer do. The results did not change: Ghost matches
  all 20 negative timing tests and kirimasim `883908cef85f` 13 of its 19
  ([Ghost](../coverage/results/ghost-negative-timing-qualified-20261213.json),
  [kirimasim](../coverage/results/kirimasim-negative-timing-883908ce-20261213.json)).

## 2026-12-19

- The kirimasim runner now runs the 1,306 tests with C code. It had reported
  them as unsupported without running them, although kirimasim loads DPI-C
  libraries with `-sv_lib` and VPI applications with `--vpi=`. The runner
  compiles the C code with kirimasim's own headers. C code that does not
  compile fails the test, as with the other runners. The
  [program/interface VPI check](../tools/run_program_vpi.py) also tries its
  probes on kirimasim.
- One run of the whole suite on kirimasim `9559fb63b20e` (0.6.2, macOS) gave
  19,698 matches, 2,431 unsupported, 733 that differ and one known difference
  among 22,863 tests. Of the 1,306 tests with C code, 521 match, 55 are
  unsupported and 730 differ. In 667 of the 730, the C code does not compile:
  666 use a name that kirimasim's headers do not declare, and one defines a
  type that the header defines as well. Most of these names were already in
  kirimasim issues [#265](https://github.com/kurochan001/kirimasim/issues/265) to [#272](https://github.com/kurochan001/kirimasim/issues/272). The others, such as
  `SV_CANONICAL_SIZE` and `s_vpi_arrayvalue`, were filed as
  [#283](https://github.com/kurochan001/kirimasim/issues/283). Among the tests without C code, seven changed from the
  Nightly of December 18 on `795504b5c558`: they no longer differ, three match
  and four are unsupported.
- Because the runner changed, the records that count for coverage were taken
  again from that run. The 7,177 tests mapped to requirements gave 5,933
  matches, 668 unsupported, 575 that differ and one known difference
  ([record](../coverage/results/kirimasim-mapped-witnesses-9559fb63-20261218.json)). Requirements confirmed by a simulator or a formal check went from 11,076 to
  11,087 of 12,332 (89.90%). Of the 4,583 selected cross cases, 4,415 match,
  none differ and 168 are unsupported, and 101 of 115 models pass their whole
  selection ([cross tests](../coverage/interaction-results/full-20261218-kirimasim-9559fb63.json)). Of the 64
  cross cases with DPI-C code, 46 match. The other 18 pass an open array that
  kirimasim does not support yet.
- The 63 tests whose C code compiles but whose result differs on kirimasim were
  traced to their causes. 57 stop at a feature that an open kirimasim issue
  already covers ([#266](https://github.com/kurochan001/kirimasim/issues/266) to [#269](https://github.com/kurochan001/kirimasim/issues/269) and [#271](https://github.com/kurochan001/kirimasim/issues/271) to [#274](https://github.com/kurochan001/kirimasim/issues/274)). Three causes
  were new: a force of an array element ([#286](https://github.com/kurochan001/kirimasim/issues/286)), `==?` on handles ([#287](https://github.com/kurochan001/kirimasim/issues/287)), and
  a refused VPI registration that hides the errors of the design ([#288](https://github.com/kurochan001/kirimasim/issues/288)). Two
  tests depend on a contested reading of 35.9 and 9.6.2 and are now in the
  [ledger](interpretation-splits.en.md), which has 85 entries
  ([the two readings](dpi-function-disable-interpretation.en.md)). One test,
  [`test_dpi_open_array_pointer_and_size_distinguish_native_and_packed`](../tests/ch35/test_dpi_open_array_pointer_and_size_distinguish_native_and_packed.sv),
  requires a null pointer where H.12.3 lets a simulator give access. It is to
  accept both when its saved results are next recorded.

## 2026-12-20

- The [Nightly of December 19](https://github.com/kurochan001/kirimasim-tests/actions/runs/50405477718) has no results of Lyra. The runner received
  a `uvm-1.2.tar.gz` whose checksum differs from the one Lyra pins, so Bazel
  stopped before the build. The [run of December 16](https://github.com/kurochan001/kirimasim-tests/actions/runs/49758407983) had failed in the same
  way, with another checksum. The `lyra-build` job now downloads the sources
  in a step of its own, with `bazelisk build --nobuild`, and tries up to five
  times before it builds once. In a trial with a small Bazel project, a server
  that damaged its first two answers was asked three times and the build then
  downloaded nothing; a server that always damaged them failed the step after
  five attempts.
- In the [December 20 Nightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/50546960610),
  the new download step succeeded on the first attempt with Lyra `e6606db171b9`.
  The build and all four shards succeeded. The Nightly merge and a local merge
  agreed on all 22,863 tests, with 19,763 matches, 1,043 mismatches and 2,057 unsupported.
  [Seven tests newly differed](simulator-differences.md#lyra-nightly-20261220).
  Two had matched and five had been unsupported in the previous complete Lyra run.
- kirimasim 0.7.0 (`bbabd4ab5d5e`) gave the same results in that Nightly and on
  macOS for all 22,863 tests. There were 20,711 matches, 731 mismatches, 1,420
  unsupported tests and one known difference. All 19,698 matches from December 19
  still matched. The 1,013 new matches include 1,011 previously unsupported tests
  and two previous mismatches involving [force on an array element](https://github.com/kurochan001/kirimasim/issues/286)
  and [wildcard equality of handles](https://github.com/kurochan001/kirimasim/issues/287).
- We gave the inner default in [the nested array pattern](../tests/ch10/test_nested_default_assignment_pattern.sv)
  the row type, as in [#152](https://github.com/kurochan001/kirimasim-tests/issues/152).
  Under 10.9.1 the outer default now matches each row. The original expected
  output matched on kirimasim, Ghost and Verilator 5.052 and 5.054. In two
  local runs of all 22,863 tests on kirimasim `ff40ec38f617`, only this test
  changed, from a mismatch to a match. The second run had 21,044 matches,
  731 mismatches, 1,087 unsupported tests and one known difference.
- The [kirimasim recheck list](../coverage/qualification/kirimasim-recheck-20261220.csv)
  contains 646 distinct mismatches from that run. Start with the 12 rows
  marked `probe=1`, then use `priority` to select a group. Group 1 covers
  [#265](https://github.com/kurochan001/kirimasim/issues/265),
  [#266](https://github.com/kurochan001/kirimasim/issues/266) and
  [#267](https://github.com/kurochan001/kirimasim/issues/267) alone (443 tests).
  Group 2 covers [#283](https://github.com/kurochan001/kirimasim/issues/283)
  and [#271](https://github.com/kurochan001/kirimasim/issues/271) alone (151).
  Group 3 needs both groups (24). Group 4 also involves other issues (28).
  For one issue, match its number as a whole word in `issues`. The `primary`
  column records only the first obstacle. Pass the paths in `test` to
  `tools/run_kirimasim.py`. Of the 646, 615 failed to build the C code and
  31 differed after the build. All 646 gave the same verdicts and reasons
  when run separately. The 492 rows with `mapped=1` belong to the saved
  set of 7,177 requirement witnesses.

## 2026-12-21

- For [#162](https://github.com/kurochan001/kirimasim-tests/issues/162) we restored
  the untyped inner pattern in [the nested array test](../tests/ch10/test_nested_default_assignment_pattern.sv).
  Under 10.9 and 10.9.1 the outer default descends to each `int`, where the
  inner pattern fills all 32 bits with the low bit of 7. The expected line
  is now `a: -1 -1 -1`. The lines for `b` and `data` are unchanged.
  kirimasim `ff40ec38f617` matched all three lines. Ghost and
  [Verilator 5.052 and 5.054](simulator-differences.md#verilator-5052) printed
  `a: 7 7 7`. Icarus Verilog 13.0 rejected the syntax. The test now records
  the standard alone as the source of its expected output.
- In a [follow-up to #162](simulator-differences.md#nested-default-162),
  Lyra `e6606db171b9` matched all three lines. Xezim 0.11.8 `5b13f04931ea`
  printed `a: 7 7 7`. Icarus Verilog 14.0 devel `eb2f75a2` printed the
  same values for `a` in isolation and rejected `b` and `data` in the full test.

## 2026-12-22

- [Four-state enum membership](composition.md#enum) (suite #163). We kept
  the expected values and compared all 144 tests with plain case statements
  in three execution modes. [kirimasim #335](https://github.com/kurochan001/kirimasim/issues/335)
  tracks the 72 mismatches on declared X/Z values.
- [Composition checks](composition.md#focused) added 18 examples and ran
  them with seven existing controls. The two new collective checks require
  both the legal and illegal examples for a structure member initializer
  and a typed sequence actual. The [division reductions](composition.md#division)
  retain both seeds and check the full quotient and remainder with Python.
- The [width checker](composition.md#widths) recorded 1,512 assertion
  observations and 64 one-bit updates per mode. [Eleven more examples](composition.md#targets)
  exercise the targets from step T and two arithmetic conversions.
  [Header probes](composition.md#macro-values) check values across 33 widths
  independently of the preprocessor tests.
- [Rechecking enum membership](composition.md#enum) after kirimasim #335
  gave 864 matches at `76cc86356` with identical inputs. The
  [division check](composition.md#division) now covers two more seeds,
  comparing a continuous quotient with procedural evaluation.
- [Rechecking 22,893 simulations](composition.md#recheck) at `c0d876873`
  gave 75 more matches than at `e7a1e0c8e`. Each mode passed all 1,576
  observations in the width check.
- [Typed arguments](composition.md#arguments) now distinguish cast compatibility
  from support for sampling a queue. We corrected one rejection test and
  added seven controls. The 44-test run at `efc4dcdb1` had 39 matches, two
  unsupported samples and three differences in DPI macro tokens.
- [DPI output direction](composition.md#open-output) now has a working C
  control and separate dynamic array and queue rejections. At `112ca85b5`
  both assertion queue checks passed. We filed kirimasim #342 for the two
  accepted DPI calls.
- [The 22,902-test comparison](composition.md#fixed-revisions) found 159
  additional matches and no lost passes between `e7a1e0c8e` and `c4081323f`.
  The [random comparison](composition.md#random-checkpoint) records
  112,080 seeds, 82,104 model cases and 58 Icarus rechecks.

## 2026-12-23

- All 22,902 tests ran on kirimasim `053feadaa250` (0.7.1): 21,511 match,
  421 differ, 969 are unsupported and one is a known difference. That is 95
  more matches than `c4081323f` on the same inputs, with no lost pass. Open
  kirimasim issues, mostly for unimplemented features, cover 408 of the
  differences. New defects were filed for value change callbacks on class
  variables ([#346](https://github.com/kurochan001/kirimasim/issues/346)), `vpiArrayMember` of instance arrays
  ([#347](https://github.com/kurochan001/kirimasim/issues/347)) and empty arguments of system tasks ([#348](https://github.com/kurochan001/kirimasim/issues/348)).
- Two ch25 tests name a component of a virtual interface in the event control
  at the head of an `always` or `always_ff` procedure. The "sensitivity lists"
  of 25.9 can be read in two ways, so both tests are now in the
  [ledger](interpretation-splits.en.md), which has 87 entries
  ([the two readings](virtual-interface-event-control-interpretation.en.md)).
  The tests and their expectations stay as they are.
- [`test_vpi_variable_driver_load_arrays`](../tests/ch37/test_vpi_variable_driver_load_arrays.sv) forced a
  bit-select of a variable, which 10.6.2 forbids. The bit-select of the
  structure now has a continuous assignment as its driver, and the structure
  whose member is forced is unpacked. The expected line for the bit-select
  names `svb[0]`. The corrected test was recorded alone
  (`coverage/results/test-fix-20261223-*.json`): Ghost passes, Icarus Verilog
  13.0 and Verilator 5.054 stay known, and kirimasim still lacks
  `vpiDecompile` ([#266](https://github.com/kurochan001/kirimasim/issues/266)). The four requirements of 37.21 that rest on
  this test were reviewed again, and requirement coverage is unchanged.
- Four new tests leave a formal to its default `$inferred_disable` or
  `$inferred_clock` (16.14.7, 17.4) and use it outside a `disable iff` and the
  clock of an assertion: as an operand in a
  [property](../tests/ch16/test_inferred_disable_property_operand.sv) and in the
  [assertions of a checker](../tests/ch17/test_checker_inferred_disable_operand.sv),
  and in an `always_ff` procedure of a checker as the
  [reset](../tests/ch17/test_checker_inferred_disable_in_procedure.sv) and as the
  [clock](../tests/ch17/test_checker_inferred_clock_in_procedure.sv). Each test
  has an instance with explicit arguments as its control. No simulator passes
  them yet (`coverage/results/inferred-formals-20261223-*.json`): Icarus Verilog
  13.0, Verilator 5.054 and kirimasim 0.7.1 do not support the constructs, and
  Ghost is right only in the controls. The expected output of the same tests
  with every argument written out was confirmed on Ghost. Requirement coverage
  is unchanged.
- New documentation: [changing the suite](changing-the-suite.md) lists what to
  update and which check notices each kind of change, taken from a trial with
  one change per copy. Six diagrams in two languages show the
  [whole suite](../README.md#how-the-suite-fits-together), the
  [choice of the oracle](../README.md#where-the-expected-outputs-come-from),
  [requirement coverage and the match rate](faq.en.md#q15-is-the-nightly-match-rate-requirement-coverage),
  [one real test](faq.en.md#q49-read-a-real-test), a
  [random comparison](random-cross-verification.en.md#verification-process) and the
  [steps of a change](changing-the-suite.md). New tables compare the
  [runners](../README.md#running-the-suite), Check with Nightly, the result
  statuses, the measures of coverage and the formal jobs.
  [`draw_diagrams.py`](../tools/draw_diagrams.py) draws the six diagrams in
  both languages from one geometry. No test, expected result or saved run
  changed.
- 259 English headings in 44 translated pages and 41 dictionary entries for
  the headings of six generated reports were rewritten where the machine
  translation was wrong or unnatural. The anchors in the Japanese pages and
  the links in this repository follow the new headings.
- The body text of translated English pages was checked against the Japanese
  source, and about 2,200 lines in 50 pages were corrected where the machine
  translation was wrong or unnatural. These are the guides, such as
  [creating verification items and test scenarios from specifications](spec-to-verification-method.en.md),
  [from requirements to tests](requirements-to-tests-method.en.md),
  [requirement extraction](requirement-extraction.en.md) and its
  [notes](requirement-extraction-notes.en.md), the
  [SVA reference evaluator and formal verification](sva-reference-formal-verification.en.md) and
  [interaction verification](interaction-verification.en.md), and the dated
  records of October and November. The figures and decisions of the records are unchanged.
  The text of the generated reports (`behavior-coverage`,
  `interaction-coverage`, `p1-combination-regressions` and others) is still
  machine translated and was not revised.
- In 11 Japanese pages, 104 lines, mostly table rows, were corrected where the
  change to two languages on 2026-11-01 had wrongly translated English terms,
  tool output or reasons. Terms and quoted output are as in the original text again.

## 2026-12-24

- Eight Japanese pages that had been translated from English by machine were
  checked against the English source, and about 1,100 lines were corrected: the [list of simulator differences](simulator-differences.md),
  the [inventory of 2026-10-21](inventory-20261021.md), the
  [FST tests](fst-tests-20261029.md), the
  [matching kit](../tools/matching_kit/README.md) and the four pages of the
  [SVA reference evaluator](../tools/sva_reference/README.md).
- The translations in the generated reports were revised in
  `tools/doc_locales/`: 3,236 entries from Japanese to English and 10,993 from
  English to Japanese. The English of `interaction-coverage`,
  `p1-combination-regressions-20261030`, `chapter-cross-triage`,
  `test-requirement-matching` and the coverage summary was rewritten where it
  was wrong. In the two largest sets, the [requirement coverage](behavior-coverage.en.md)
  and the [Japanese test catalog](tests/README.ja.md), only recurring sentences
  and terms were corrected. In random samples taken afterwards, 23 of 60
  English sentences of the requirement coverage and 34 of 100 Japanese
  sentences of the two were still wrong or unreadable. Where a translation is
  unclear, use the page in the other language.
- The report generator now converts the Japanese punctuation in lists of
  literals in English pages, and no longer takes two compiler directives in a Japanese list for one code
  span. No test, expected result, count or saved run changed.

## 2026-12-25

- 43 handwritten tests were added for rules that the suite checked only in
  another combination of features, or only with an illegal design. The ideas
  come from a review of regression cases that are kept outside this repository.
  Each test was written anew from the cited clauses. A case was left out when an
  existing test already checks it, when the standard can be read in two ways, or
  when it depends on a feature of one tool. Examples of what is new are
  [an associative array in the set of `inside`](../tests/ch11/test_inside_associative_array_values.sv),
  [continuous assignments to package variables](../tests/ch10/test_continuous_assignment_to_package_variables.sv),
  [`disable` of a task that waits for a mailbox, a semaphore or a process](../tests/ch9/test_disable_task_waiting_for_mailbox_semaphore_process.sv),
  [sampled operands of `inside`, `<->` and `$size`](../tests/ch16/test_sampled_operands_of_inside_equivalence_and_queries.sv),
  [a sum that wraps around in a constraint](../tests/ch18/test_constraint_sum_wraps_at_expression_width.sv) and
  [arrays of `supply0` and `supply1` nets](../tests/ch28/test_supply_net_arrays_resolve_each_element.sv).
- Icarus Verilog 13.0 matches 4 of the 43 tests and Verilator 5.054, with the
  seeds 1 and 73, the same 24. For 18 tests no fixed release gives the whole
  output, so the oracle is the standard alone. For these, equivalent designs
  that avoid the construct were run where one could be written. The disagreements
  are in the [list of simulator differences](simulator-differences.md#external-regressions-20261225).
- kirimasim 0.7.3 `87178d30c5f9` matches 18 of the 43, differs in 15 and does not
  support 10 ([record](../coverage/results/external-regressions-20261225-kirimasim-87178d30.json)). It was a local build with
  GCC 13.3 at `-O1` that linked the Z3 5.3.3 library of the `z3-solver` package.
- 42 of the tests are mapped to a requirement. All of these requirements had a
  test before, so the design coverage does not change. The requirements that Icarus Verilog,
  Verilator or SymbiYosys confirms grew from 3,577 to 3,595 of 12,332. The test
  of `disable` is not mapped, because its requirement counts a fixed group of
  tests.

## 2026-12-26

- Five tests that were stricter than the standard, or illegal, were corrected.
  - [`test_dpi_open_array_pointer_and_size_distinguish_native_and_packed`](../tests/ch35/test_dpi_open_array_pointer_and_size_distinguish_native_and_packed.sv) required a null
    pointer and size 0 for an open array of packed elements. H.12.3 lets a
    simulator give pointer access to such an array, so the test now also accepts a
    pointer when the addresses of the elements agree with the address and the
    size of the whole array.
  - [`test_vpi_property_instance_links`](../tests/ch37/test_vpi_property_instance_links.sv) had a concurrent
    assertion without a clock, which 16.16 f) forbids. The assertion now names its clock.
  - [`test_vpi_bulk_array_rejects_delay_and_unknown_flags`](../tests/ch38/test_vpi_bulk_array_rejects_delay_and_unknown_flags.sv),
    [`test_vpi_bulk_array_rejects_unsupported_and_inconsistent_formats`](../tests/ch38/test_vpi_bulk_array_rejects_unsupported_and_inconsistent_formats.sv) and
    [`test_vpi_refuses_force_release_disable_callbacks_on_variable_bits`](../tests/ch38/test_vpi_refuses_force_release_disable_callbacks_on_variable_bits.sv)
    required the lines of `vpi_printf` on the standard error too. 38.30 sends them to
    the output of the tool, and the expected standard output already checks them.
    The line of the last test now says `vpi-error=1`, as the C code checks that error.
- The five tests were recorded alone (`coverage/results/test-fixes-20261226-*.json`).
  Ghost passes all five. kirimasim 0.7.3 `3776daf69ea6` passes three; for the
  other two its headers lack `vpiProperty` ([#267](https://github.com/kurochan001/kirimasim/issues/267)) and
  `cbRelease` ([#266](https://github.com/kurochan001/kirimasim/issues/266)). They stay known differences on Icarus Verilog 13.0
  and Verilator 5.054. The nine requirements that rest on these tests were
  reviewed again, and requirement coverage is unchanged.
- The [Nightly of 26 December](https://github.com/kurochan001/kirimasim-tests/actions/runs/51864256984) has no result
  of Lyra either: `uvm-1.2.tar.gz` arrived damaged in all five attempts that
  the change of 20 December makes, as on 22 December. Another attempt does not
  help, so the `lyra-build` job now keeps a file with the right checksum in the
  cache and gives it to Bazel with `--distdir`. Without a cached file it asks
  accellera.org and, if that file is damaged, takes the same file from the
  Internet Archive. Only the checksum that Lyra pins decides whether a file is
  used. Both sources gave the right file, and a small Bazel project built with
  such a copy although its server returned damaged files. The change has not run
  in a Nightly yet.

## 2026-12-27

- Twelve tests that were stricter than the standard, or broke one of its rules,
  were corrected.
  - `test_matches_precedes_boolean_and_or` put `matches` under `&&` and `||` in the
    condition of an `if`. Footnote 30 of A.10 gives that precedence only to the select
    expressions of a cross; the condition of an `if` joins its terms by `&&&`
    (12.6.2, A.6.6). The test is now [`test_matches_with_a_boolean_condition`](../tests/ch12/test_matches_with_a_boolean_condition.sv),
    and the requirement of the footnote rests on
    [`test_cg_cross_matches_binds_before_or`](../tests/ch19/test_cg_cross_matches_binds_before_or.sv) ([#164](https://github.com/kurochan001/kirimasim-tests/issues/164)).
  - [`test_deferred_assertion_flush`](../tests/ch16/test_deferred_assertion_flush.sv) changed variables in the action of an
    `assert final`, which runs in the Postponed region. It prints a line instead ([#165](https://github.com/kurochan001/kirimasim-tests/issues/165)).
  - [`test_expect_action_control`](../tests/ch16/test_expect_action_control.sv) fixed the order of the severity and the file name in a
    message, which 20.10 leaves open ([#166](https://github.com/kurochan001/kirimasim-tests/issues/166)).
  - [`test_vpi_other_transient_objects`](../tests/ch37/test_vpi_other_transient_objects.sv) read an automatic variable of the caller through
    the arguments of the call. It now walks the calling frames and their `vpiAutomatics` ([#172](https://github.com/kurochan001/kirimasim-tests/issues/172)).
  - [`test_associative_key_uses_queue_and_string_values_structurally`](../tests/ch7/test_associative_key_uses_queue_and_string_values_structurally.sv) printed the
    `int` result of `exists` with `%b` and required one digit ([#174](https://github.com/kurochan001/kirimasim-tests/issues/174)).
  - [`test_weak_reference_null_referent_no_warning`](../tests/ch8/test_weak_reference_null_referent_no_warning.sv) forbade the letters `warn` anywhere in a
    message, so its own file name matched. It now looks for the separate word ([#175](https://github.com/kurochan001/kirimasim-tests/issues/175)).
  - [`test_coverage_control_bad_arguments`](../tests/ch40/test_coverage_control_bad_arguments.sv) and
    [`test_coverage_root_hierarchy`](../tests/ch40/test_coverage_root_hierarchy.sv) printed the result of a conditional operator on two
    string literals with `%s`, where the shorter literal is padded. They use the type
    `string` now. The two other tests of [#176](https://github.com/kurochan001/kirimasim-tests/issues/176) are not changed yet.
  - [`test_dimensions_of_types_without_dimensions`](../tests/ch20/test_dimensions_of_types_without_dimensions.sv) no longer calls `$dimensions` for a
    `real` or a `shortreal` variable or for an unpacked structure, since 20.7 describes the
    functions for arrays, integral types and strings. Icarus Verilog 13.0 and Verilator 5.054
    now give the whole output, so both are named as oracles.
  - [`test_vpi_pattern_constraint_properties`](../tests/ch37/test_vpi_pattern_constraint_properties.sv) accepts 0 and 1 as `vpiVirtual` of a pure
    constraint, because 37.34 does not define the value.
  - [`test_std_package_system_types`](../tests/ch26/test_std_package_system_types.sv) called `process::self()` in the initializer of a static
    variable, before any process exists.
  - [`test_supply_net_arrays_resolve_each_element`](../tests/ch28/test_supply_net_arrays_resolve_each_element.sv) gave a drive strength to a continuous
    assignment to a supply net, which 10.3.4 forbids. A buffer with a strength drives the
    element now.
- The corrected tests were recorded alone, together with the test in ch19 and six tests that
  share a requirement with them (`coverage/results/test-fixes-20261227-*.json`). Of the twelve,
  Ghost passes ten and differs in the tests of ch28 and of the transient VPI objects.
  kirimasim 0.7.4 `73b756fcd3ae` passes all twelve. The eleven other than the test of
  ch20 stay known differences on Icarus Verilog 13.0 and Verilator 5.054. The 23
  requirements that rest on these tests were reviewed again. Requirement coverage is
  unchanged, and the requirements that Icarus Verilog, Verilator or SymbiYosys confirms
  grew from 3,595 to 3,598.
- The 165 tests whose result depends on what the DPI function `svDimensions` counts are now in
  the [ledger of contested readings](interpretation-splits.en.md), which has 261 entries with the
  nine of the next item. H.12.2 does not settle whether the packed dimension counts too
  ([the two readings](svdimensions-interpretation.en.md)). Three tests with the same question were
  in the ledger before. Lyra counts the packed dimension since
  [#2787](https://github.com/hankhsu1996/lyra/commit/a0a0d6d7559d), so all 168 differ in the
  [Nightly of December 27](https://github.com/kurochan001/kirimasim-tests/actions/runs/52020793986).
  The tests and their expectations stay as they are.
- Nine tests that write an empty `#()` in the use clause of a configuration are in the same ledger
  now. The examples of 33.4.3 have this form, but Syntax 33-4 and A.1.5 do not
  ([the recorded conflict](simulator-differences.md#config-use-parameter-form)). Four tests with
  the same form were in the ledger before. In this Nightly, Xezim rejects the form in all 13
  tests; six of them passed in the previous Nightly. The tests and their expectations stay as
  they are.
- The 30 tests whose use clause has parameters in the same form, such as `#(.W(8))`, are in the
  ledger now for the same reason. It has 291 entries.
  [`test_config_cell_parameter`](../tests/ch33/test_config_cell_parameter.sv), with the same form,
  was there before. Eight tests of illegal configurations use the form too, but they are errors
  under both readings, so they are not in the ledger. The tests and their expectations stay as
  they are.

## 2026-12-30

- The [kirimasim runner](../tools/run_kirimasim.py) now selects the options needed by #184–#188. All 15 cases matched on kirimasim 0.7.5 `b6266ce0efea` with explicit permission for the two reviewed `$system` inputs. With the default settings those two are reported as unsupported. The remaining 13 matched. The interactive controls stop at each suspension independently and compare the default diagnostic with levels 0, 1 and 2.
- For #167–#169, #171, #173 and #177–#180, the VPI tests preserve temporary strings, use the specified handle relations, and distinguish frame origins from thread origins. Reclaim registrations use an object or typespec. The callback probe recognizes the two null statements following delays. The UDP tests observe errors through `vpi_chk_error` regardless of whether a diagnostic is printed.
- For #176 and #181–#183, the tests keep coverage queries outside the measured hierarchy, toggle after time zero, iterate over rows before columns and use module ports as timing-check terminals. The [legal memory slice](../tests/ch21/test_readmem_slice_before_unspecified_dimension.sv) and [slice followed by an index](../tests/ch21/test_illegal_readmem_higher_range.sv) are checked together. Icarus Verilog 13.0 and Verilator 5.054 rejected both forms. Neither rejection alone establishes the rule in §21.4.
- For #189 and #190, the delayed input changes at 13 and 25 while the adjacent input changes at 10 and 20. The path delay layout test has a connected output. The [separate probe](../tools/probe_kirimasim_delays.py) reproduces the rejected operations with a direct variable connection, an end-of-compile callback, disabled delay writes or an unconnected top output.
- For #192 and #193, the DPI test compares tokens and checks the type without evaluating a negative left shift. VPI output and assertion callback registration run at simulation start. The legacy mode passed. The three DPI header checks, three recent compatibility mode checks and virtual interface argument direction still differed in the 76 selected cases.
- The [full simulation run](../coverage/results/full-20261230-kirimasim-b6266ce0.json) had 22,847 matches, 35 failures, 67 unsupported and one known difference. All [4,583 interaction tests](../coverage/interaction-results/full-20261230-kirimasim-b6266ce0.json) matched. Of the [88 tests for #21](../coverage/combination-results/issue21-20261230-kirimasim-b6266ce0.json), 79 matched and nine were unsupported. The other runs in `coverage/results/test-fixes-20261230-*.json` cover the selected cases and their companion tests.
- [#191](https://github.com/kurochan001/kirimasim-tests/issues/191) split [scalar load identity](vpi-continuous-load-interpretation.en.md#scalar-load) from assignment bit offsets. The interpretation ledger records both scalar readings. A two-bit assignment now checks the parent and offsets 1 and 0 for the §37.21 bit load. Both tests matched on [kirimasim](../coverage/results/vpi-loads-20261230-kirimasim-b6266ce0.json) and [Ghost](../coverage/results/vpi-loads-20261230-ghost.json). Neither test built on Icarus Verilog 13.0 or Verilator 5.054.
- The review of tests backed only by the standard added [Icarus Verilog 13.0 evidence](../coverage/results/spec-review-20261230-icarus13.json) for six tests in clauses 3, 5, 8, 10, 21 and 23. This brought the count from 8,966 after #191 to 8,960. Verilator also matched at seeds 1 and 73 for clauses 3 and 23 on 5.052 and clause 5 on 5.054. For §8.19, Icarus rejected the second assignment on line 24 and accepted both controls with one assignment removed.
- The [PLA test](../tests/ch20/test_pla_async_array_plane.sv) adds inputs 011 and 110. Its five inputs distinguish replacing any of the three ignored positions with 0 or 1. The [VCD reader controls](../tools/test_vcd_scope_reader.py) cover three valid headers and nine malformed or misplaced declarations. The review also corrected the clause 6 references and aligned the [interpretation ledger](interpretation-splits.en.md) with row reductions and the two VPI startup callbacks. All 11 selected tests, including three controls, matched on [kirimasim](../coverage/results/spec-review-20261230-kirimasim-b6266ce0.json) and [Ghost](../coverage/results/spec-review-20261230-ghost.json).
- Separated the current [README](../README.md), [reference](suite-reference.md) and [archived measurements](readme-records-20261230.md). The [chapter matrix](chapter-cross-matrix.en.md) now documents the run used by the CSVs. All 115 models passed their full selections across 197 chapter pairs. The [December 29 Nightly](nightly-results.en.md#latest-verified-checkpoint) used a different suite revision with 23,221 tests.

- Reran mapped tests with the current runners. The 12,332 requirements, mappings, expectations and verdict rules stayed unchanged. [Execution coverage](behavior-coverage-summary.en.md) rose from 11,094 (89.96%) to **11,349 (92.03%)**. Icarus, Verilator or SymbiYosys confirmed **6,558 (53.18%)**, up from 3,606 (29.24%). Verilator accounted for 213 of the 255 additional requirements, Ghost for 30, Icarus for eight and Xezim for four. Of the 978 mapped requirements without a pass, 658 concern error conditions and 320 concern normal behavior. Five more await interpretation.
- All [185 pinned Icarus 13.0 tests](../coverage/results/mapped-20261230-icarus13.json) passed. Both seeds (1 and 73) passed the [307](../coverage/results/unconfirmed-20261230-verilator5.052-seed1.json) and [790](../coverage/results/reproducible-20261230-verilator5.052-seed1.json) tests on Verilator 5.052 and the [71](../coverage/results/unconfirmed-20261230-verilator5.054-seed1.json) and [79](../coverage/results/reproducible-20261230-verilator5.054-seed1.json) on 5.054. In a separate sample of 105 standard-only tests, the same 59 matched and 46 showed known differences on 5.054 with seeds [1](../coverage/results/spec-sample-20261230-verilator5.054-seed1.json) and [73](../coverage/results/spec-sample-20261230-verilator5.054-seed73.json). A separate [Icarus 13.0 selection](../coverage/results/spec-sample-20261230-icarus13.json) showed known differences for all 55 tests. Pinned oracle labels stayed unchanged.
- Dedicated checks covered [library maps](../coverage/results/libmap-20261230-verilator5.054-seed1.json), [DPI binary compatibility](../coverage/results/dpi-binary-compatibility-20261230-ghost.json) and [VPI compatibility scope](../coverage/results/vpi-compatibility-scope-20261230-ghost.json), among others. Of three SDF tests, 1 passed on Xezim [0.11.7](../coverage/results/sdf-20261230-xezim-d79a26a4.json) and 3 on [0.11.8](../coverage/results/sdf-20261230-xezim-f82cf0c9.json). A requirement that needs a group of tests counts only when every member passes in one run.

- Additional runs raised [execution coverage](behavior-coverage-summary.en.md) from 11,349 (92.03%) to **11,356 (92.09%)**. The seven new requirements cover four [SDF cases](../coverage/results/sdf-20261230-ghost.json), [loading](../coverage/results/database-load-20261230-ghost.json) and [naming](../coverage/results/database-name-20261230-ghost.json) a coverage database, and [VPI option files](../coverage/results/vpi-option-files-20261230-ghost.json). Of 971 mapped requirements without a pass, 658 concern error conditions and 313 concern normal behavior. Five others await interpretation.
- Public tools confirmed **6,784 requirements (55.01%)**, up from 6,558 (53.18%). On macOS, [Icarus 14 at `3d9bdcc7`](../coverage/results/mapped-20261230-icarus14-3d9bdcc7.json) matched 67 of 68 selected tests. Verilator 5.055 at `cc0cb5ce` matched the same 74 of 85 tests with seeds [1](../coverage/results/mapped-20261230-verilator5.055-cc0cb5ce-seed1.json) and [73](../coverage/results/mapped-20261230-verilator5.055-cc0cb5ce-seed73.json). Together these runs confirmed 216 distinct requirements that previously lacked public evidence.
- The [Linux Nightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/52649079950) on suite `677d252b7` used the same simulator revisions and added 10 more requirements after deduplication. We verified the published SHA-256 digests of the ZIP files and matched all 22,951 verdicts per simulator for [Icarus](../coverage/results/nightly-52649079950-icarus.json) and [Verilator](../coverage/results/nightly-52649079950-verilator.json) against [`87b03fc36`](https://github.com/kurochan001/kirimasim-tests/tree/87b03fc36402bda39605765f177a6d53411947c8/latest) on `results`. Stale inputs were excluded. When a requirement needs multiple tests, all must pass in one run. Tests, mappings and verdict rules stayed unchanged.
- In the [first Annex J library loading run](../coverage/results/dpi-loading-20261230-ghost.json), a relative `TMPDIR` caused the C build to fail before simulation in all four tests. Both reruns with an absolute path passed all four tests. The [saved rerun](../coverage/results/dpi-loading-retry-20261230-ghost.json) confirmed 14 requirements, including 10 new ones. Execution coverage reached **11,366 (92.17%)** overall. Public tools still covered 6,784 (55.01%). The 961 mapped requirements without a pass comprise 658 error conditions and 303 normal behaviors.
- We recorded Verilator 5.054 on 24 rejection tests, reducing the standard-only count from 8,960 to 8,936. After checking the [diagnostic locations and controls](verilator-rejection-review-20261230.md), we ran the 24 tests and one existing companion with [seed 1](../coverage/results/rejection-review-20261230-verilator5.054-seed1.json) and [seed 73](../coverage/results/rejection-review-20261230-verilator5.054-seed73.json). Before refreshing the input hashes, we checked both members of each pair together in each run. Section 6.8 needs the struct and union tests, and §19.6.1.2 needs the zero and negative `matches` counts.
- The 26 additional requirements brought execution coverage to **11,392 (92.38%)** across all environments and **6,810 (55.22%)** with public tools. Of the 935 mapped requirements without a pass, 632 concern error conditions and 303 concern normal behavior. The denominator remains 12,332, including five pending interpretations.
