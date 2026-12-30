<a id="nightly-resultsの更新時刻と見方"></a>

# Nightly results: update times and interpretation

[日本語](nightly-results.md) / [README charts](../README.md#nightly-results) / [Published results](https://github.com/kurochan001/kirimasim-tests/tree/results#readme) / [Workflow runs](https://github.com/kurochan001/kirimasim-tests/actions/workflows/nightly.yml)

<a id="read-a-result-row"></a>

## Start with one result row

1. Read its date, suite commit and simulator version. Before comparing dates or current main, check that versions and test populations match.
2. Read the green workflow indicator separately from Match/Differ columns. [Why Differ can coexist with green](faq.en.md#q11-why-can-nightly-be-green-with-differ-results) uses the saved run below as a concrete example.
3. For individual mismatches or unsupported tests, follow [statuses to per-test JSON and logs](faq.en.md#q9-what-do-match-differ-known-difference-and-unsupported-mean) in the same workflow run.
4. Interpret chapter percentages using [the 8/10 example](faq.en.md#q12-what-percentage-does-by-chapter-show), and verified requirements using [requirement numerators/denominators](faq.en.md#q16-how-do-design-and-execution-coverage-differ).

<a id="latest-verified-checkpoint"></a>

## Latest verified checkpoint

![Nightly runs on main. The independent simulator jobs and the Lyra build, four test shards and merge supply result JSON to the publication job.](diagrams/nightly-flow.en.svg)

The Nightly runs on `main` every night with icarus, verilator, kirimasim, lyra-build, lyra-shards (four parts), lyra (merge), xezim-build, xezim, ghost and publish.
The [published report](https://github.com/kurochan001/kirimasim-tests/tree/results#readme) tracks the most recent results. To reproduce the comparison below, open the [December 29 report](https://github.com/kurochan001/kirimasim-tests/blob/d8bd723173c4c7c5542dea6478ea34b117a0f072/README.md) for [run 52433672528](https://github.com/kurochan001/kirimasim-tests/actions/runs/52433672528). The suite revision was `6b2105298`. Subtracting 272 formal tests from 23,221 leaves **22,949 simulation tests** per simulator.

| Measure for this run | Result | What it counts |
| --- | ---: | --- |
| kirimasim `47050bf6049c` | 22,817 / 22,949 | 60 differences, one known difference and 71 unsupported |
| kirimasim normative matches | 22,819 / 22,948 | Two independent probes replace two contested tests. One other-tool expectation is excluded. |
| [Requirements with passing evidence](https://github.com/kurochan001/kirimasim-tests/blob/d8bd723173c4c7c5542dea6478ea34b117a0f072/behavior-coverage-summary.en.md) | 10,003 / 12,332 | Union of confirmed requirements across that run’s simulators |

The [current suite](../README.md#contents) and the [saved evidence on main](behavior-coverage-summary.en.md) have different inputs and execution scopes. Use the suite commit to compare like with like.

### Earlier published runs and infrastructure changes

Xezim appears in the published history from the [2026-12-12 UTC run](https://github.com/kurochan001/kirimasim-tests/actions/runs/48961672846). The [2026-12-17 run](https://github.com/kurochan001/kirimasim-tests/actions/runs/49946259230) reported results for all six simulators on suite `08796c26`. Of 23,135 entries, 272 were formal-only, leaving 22,863 simulation tests. The [progress chart for this run](diagrams/suite-progress.en.svg) identifies each build and the two match rates.
The results of the latest run are in the [report on the `results` branch](https://github.com/kurochan001/kirimasim-tests/tree/results#readme).

In the [2026-12-06 JST run](https://github.com/kurochan001/kirimasim-tests/actions/runs/47537912140), started manually on suite `9bf0dd389`, every job passed. The suite contained 23,099 tests, and each simulator reported on the same 22,827 simulation cases; the other 272 were formal-only tests. Ghost in strict LRM mode matched 22,796, reported 27 unsupported and differed on 4. kirimasim `214df8c530d0` matched 18,761, differed on 235, reported 3,830 unsupported and had one known difference. Lyra matched 19,432 and differed on 1,185, with 2,210 unsupported.

Before that, in the [2026-11-23 run](https://github.com/kurochan001/kirimasim-tests/actions/runs/45088300638) on suite `c3179844`, the suite contained 16,338 tests. Each simulator reported on 16,071 simulation cases. The other 267 were formal-only tests. Ghost in strict LRM mode matched all 16,071. kirimasim matched 13,160, differed on 293 and reported 2,618 unsupported.

Before partitioning, the most recent successful Nightly was the [run](https://github.com/kurochan001/kirimasim-tests/actions/runs/44217725110) of 2026-11-18, on suite `befffe90`.
The [run of 2026-11-19](https://github.com/kurochan001/kirimasim-tests/actions/runs/44540686011), on suite `68ce2bc2`, passed six jobs including Ghost, but lyra's test step reached its 345-minute limit. It has no Lyra result JSON; the other simulators' results were published.
To address that timeout, Lyra's tests now run in four parts selected by the SHA-256 of each test id. They are combined only when all assigned tests, input and runner fingerprints, versions and compiler settings agree. Shard artifacts are separate from the publishable `results-*` artifacts.

The first verified four-part run used suite `03b2e107` and published results after all 11 jobs finished successfully. Lyra covered all 16,004 simulation tests. Its longest test step took 91.8 minutes. The combined result preserved 13,384 passes, 1,735 unsupported verdicts and 885 failures. The verification checked every assigned test, the input and runner fingerprints, the shared build and settings, and the verdict and reason for each test. [Nightly 44631823505](https://github.com/kurochan001/kirimasim-tests/actions/runs/44631823505) · [Verification record](../coverage/qualification/lyra-nightly-shards-20261120.json)

The [run of 2026-11-15](https://github.com/kurochan001/kirimasim-tests/actions/runs/43651437455), on suite `ed5ded9a`, failed while checking out Ghost's parser, before its build or tests. The other six jobs, including kirimasim's random comparisons and publish, succeeded. The original run did not preserve the underlying Git diagnostic. Subsequent checkout-only runs reproduced the access failure and exposed a mismatch between the CI repository setting and the current dependency configuration.
For resuming development, see the [current handoff](../CODEX-HANDOFF.md). The records below in this section are from earlier checkpoints.

The manual [Parser checkout diagnostic](https://github.com/kurochan001/kirimasim-tests/actions/workflows/parser-checkout.yml) runs the two checkout scripts taken directly from Nightly, using the same repository secrets and runner image. Parser access uses a dedicated read-only deploy key. The optional `check_identity` input checks key authentication and repository scope after a failure, reporting only fixed labels. No simulator is built or run, raw logs are not uploaded, and no results are published. This verifies checkout separately from the rest of Nightly.

Before correction, the [normal HTTPS diagnostic](https://github.com/kurochan001/kirimasim-tests/actions/runs/43701395419), [isolated-token diagnostic](https://github.com/kurochan001/kirimasim-tests/actions/runs/43702092207), and [anonymous diagnostic](https://github.com/kurochan001/kirimasim-tests/actions/runs/43702094330) all exhausted three parser fetch attempts with the fixed category “authentication or repository access.” After adding a dependency-specific SSH key, the [identity check](https://github.com/kurochan001/kirimasim-tests/actions/runs/43705154602) confirmed that the configured repository did not match the repository that the key could read. These historical HTTPS comparison modes have been removed.

The CI repository setting now matches the dependency configuration, and parser authentication uses a dedicated read-only deploy key instead of the job-scoped token. A job token cannot read another private repository, as the [checkout documentation](https://github.com/actions/checkout/blob/main/README.md#checkout-multiple-repos-private) explains. The parser ref and checkout path were preserved. The [first corrected diagnostic](https://github.com/kurochan001/kirimasim-tests/actions/runs/43705412434) and [second corrected diagnostic](https://github.com/kurochan001/kirimasim-tests/actions/runs/43705457958), both on `20114a39`, passed. Checkout recovery is verified. Ghost's checkout, build and tests passed in the Nightly of 2026-11-19, while the full run failed at the Lyra timeout described above.

### Earlier artifact-reviewed details

[Check on suite `9c39d865`](https://github.com/kurochan001/kirimasim-tests/actions/runs/42051092628) passed all pinned Icarus, Verilator and readme jobs.
Its [verification record](../coverage/interaction-qualification/check-9c39d865-20261106.json) covers pinned comparisons/static checks for the preceding 86-model suite, separately from native Nightly.
[Nightly on suite `19cd790a5f639348ad67fd63959dce9811d3ab56`](https://github.com/kurochan001/kirimasim-tests/actions/runs/41941310616) also passed all five simulators and publish.
The [Nightly record](../coverage/interaction-qualification/formal-ci-19cd790a-20261105.json) retains artifact hashes and input/result checks. Formal Nightly numbers below belong to 19cd790a.

- Fixed suite: 10,778 registered tests; excluding 268 formal tests leaves 10,510 simulations. kirimasim `50a897dee62a` (GNU 13.3.0) recorded 7,975 pass / 2,402 unsupported / 133 fail. See [Q11](faq.en.md#q11-why-can-nightly-be-green-with-differ-results) for what green means.
- Finite selection: the preceding 82 models / 3,028 cases recorded 2,495 pass / 529 unsupported / four config failures. Every input fingerprint/status matches cross82; 119 pairs and 55 full-selection-pass models.
- Random comparisons: all 96 cases across thirteen profiles are valid passes. Seed `41941310616` is the workflow run ID; the separately refreshed/built core revision is `50a897dee62af605c02f5ddcee10f25645abc77d`, binary SHA-256 `666c1f8cf1432a5789b32090e7d40d934b0a9a72801d50233024337dbf2b737a`. These do not enter fixed counts.

<a id="latest-local-addition"></a>

### Earlier additions to the local selection

The change on 2026-12-06 adds 31 cases for [cycle delays and synchronous drives](interaction-verification.en.md#cycle-delay-drive), totaling 115 models / 4,583 cases.
The [single run](../coverage/interaction-results/full-20261206-kirimasim-683c3126.json) on `683c3126d60d`, built from `main` at the time, records 4,343 pass / 232 unsupported / 8 fail. All 31 new cases pass, and the statuses of the other 4,552 cases are those of the run of the same build before the runner change. These cases had not run in Check or Nightly when this was recorded.

The change before it, on 2026-12-05, adds concurrent assertions to [bit vector functions in assertions](interaction-verification.en.md#assertion-vector-query), whose selection becomes 32 cases, and adds 31 cases for [assertion control](interaction-verification.en.md#assertion-control), totaling 114 models / 4,552 cases.
The [single run](../coverage/interaction-results/full-20261205-kirimasim-c738e43d.json) on `c738e43d910d`, built from `main` at the time, records 4,306 pass / 238 unsupported / 8 fail. 61 of the 63 changed or new cases pass; the other two use `$countones` and `$countbits` in a concurrent assertion, which kirimasim reports as not implemented. The statuses of the other 4,489 cases are unchanged. These cases had not run in Check or Nightly when this was recorded.

The one before that, on 2026-12-02, adds a virtual interface route to [the regions of writes and reactions between a program and an interface](interaction-verification.en.md#program-interface-regions): its selection becomes 40 cases, totaling 113 models / 4,519 cases.
The [single run](../coverage/interaction-results/full-20261202-kirimasim-78813921.json) on `7881392117fa`, built from `main` at the time, records 4,019 pass / 484 unsupported / 16 fail. 12 of the 20 changed or new cases pass; the other eight call an interface task or function through the virtual interface, which in kirimasim does not reach the instance ([kirimasim#149](https://github.com/kurochan001/kirimasim/issues/149)). The other 4,499 inputs and statuses are unchanged. These cases had not run in Check or Nightly when this was recorded.

The addition before that is 24 cases for [the ways of placing program instances in the hierarchy](interaction-verification.en.md#program-hierarchy-instances), totaling 113 models / 4,509 cases.
The [single run](../coverage/interaction-results/full-20261114-kirimasim-77c27531-progmod.json) on `77c27531437c`, built from `main` at the time, records 4,017 pass / 484 unsupported / 8 fail. 20 of the 24 additions pass; the other four are nested programs that kirimasim does not instantiate implicitly. The preceding 4,485 inputs and statuses are unchanged. These 24 cases ran in the successful [Check of `5871523d`](https://github.com/kurochan001/kirimasim-tests/actions/runs/43555973796) (they rest on the standard alone, so no case has to match a pinned release) and had not run in Nightly when this was recorded.
The 30 and 42 cases below ran in the Nightly of 2026-11-14 (suite `aef04b93`).
Each "have not run in Nightly" in this section is the state when that addition was recorded. In the Nightly of 2026-11-20 (suite `7e233e9`), all five simulators ran all 4,509 cases of the 113 models (`latest/<simulator>.json` of the `results` branch).

The addition before it is 30 cases for [the regions of writes and reactions between a program and an interface](interaction-verification.en.md#program-interface-regions), totaling 112 models / 4,485 cases.
The [single run](../coverage/interaction-results/full-20261114-kirimasim-77c27531.json) on `77c27531437c` records 3,997 pass / 484 unsupported / 4 fail. All 30 additions pass; the preceding 4,455 inputs are unchanged. These 30 cases passed the pinned comparisons in [Check on `aef04b93`](https://github.com/kurochan001/kirimasim-tests/actions/runs/43525301976) and have not run in Nightly.

The one before that is 42 cases for [where the run is ended and how it ends](interaction-verification.en.md#simulation-end-sources), totaling 111 models / 4,455 cases.
The [single run](../coverage/interaction-results/full-20261114-kirimasim-afc7733c.json) on `afc7733c8167`, built from `main` at the time, records 3,967 pass / 484 unsupported / 4 fail. All 42 additions pass; the preceding 4,413 inputs are unchanged. These 42 cases passed the pinned comparisons in [Check on `f9abbdbf`](https://github.com/kurochan001/kirimasim-tests/actions/runs/43473484110) and have not run in Nightly.

The one before that is 120 cases for [classes declared in modules and generate blocks](interaction-verification.en.md#scoped-class-declaration), [case item literal digits](interaction-verification.en.md#case-literal-wildcard) and [structure literal keys](interaction-verification.en.md#aggregate-literal-key), totaling 110 models / 4,416 cases.
Since the revision of two models on 2026-11-12 the selection has 110 models / 4,413 cases; the [single run](../coverage/interaction-results/full-20261112-kirimasim-7de185f7-dpi-array.json) on `7de185f776a1`, saved again after one expected value of the model `dpi_openarray_shape` was corrected the same day, records 3,915 pass / 484 unsupported / 14 fail.
The [single run](../coverage/interaction-results/cross110-kirimasim-f029ddd0-scopecaselit.json) on `f029ddd0eee1`, built from `main` at the time, records 3,915 pass / 487 unsupported / 14 fail. 106 of the 120 additions pass, six fail and eight are unsupported; preceding 4,296 inputs and statuses are unchanged. These 120 cases passed the pinned comparisons in [Check on `a9c8a8eb`](https://github.com/kurochan001/kirimasim-tests/actions/runs/42461618429) and have not run in Nightly.

The one before that is 126 cases for [delay values](interaction-verification.en.md#delay-value-form), [package name lookup](interaction-verification.en.md#package-name-lookup) and [escaped identifiers](interaction-verification.en.md#escaped-name-binding), totaling 107 models / 4,296 cases.
The [single run](../coverage/interaction-results/cross107-kirimasim-28c6c1a1-delaypkgesc.json) on `28c6c1a1cb83` records 3,809 pass / 479 unsupported / eight fail. All 126 additions pass; preceding 4,170 inputs and statuses are unchanged. These 126 cases passed the pinned comparisons in [Check on `c229a05f`](https://github.com/kurochan001/kirimasim-tests/actions/runs/42435564931) and have not run in Nightly.

An earlier addition is 147 cases for [process control through hierarchical names](interaction-verification.en.md#hierarchical-process-control), [%m](interaction-verification.en.md#hierarchical-name-display) and [array query loops](interaction-verification.en.md#array-query-loop), totaling 104 models / 4,170 cases.
The [single run](../coverage/interaction-results/cross104-kirimasim-28c6c1a1-hierloop.json) on `28c6c1a1cb83`, built from `main` at the time, records 3,683 pass / 479 unsupported / eight fail. All 147 additions pass; preceding 4,023 inputs and statuses are unchanged. These 147 cases passed the pinned comparisons in [Check on `b091fd3a`](https://github.com/kurochan001/kirimasim-tests/actions/runs/42424091234) and have not run in Nightly.

A still earlier addition is 136 cases for [parameter overrides](interaction-verification.en.md#parameter-override-type), [assertion bit vector functions](interaction-verification.en.md#assertion-vector-query) and [literal arguments](interaction-verification.en.md#literal-argument-conversion), totaling 101 models / 4,023 cases.
The [single run](../coverage/interaction-results/cross101-kirimasim-eee8cd16-paramassertlit.json) on `eee8cd16ba1d`, built from `main` at the time, records 3,536 pass / 479 unsupported / eight fail. Four `defparam` additions fail; preceding 3,887 inputs and statuses are unchanged. These 136 cases passed the pinned comparisons in [Check on `76cb9785`](https://github.com/kurochan001/kirimasim-tests/actions/runs/42386486773) and have not run in Nightly.

An earlier addition is 195 cases for [interface members](interaction-verification.en.md#interface-member-expression), [loop control](interaction-verification.en.md#loop-control-scheduling) and [literal display](interaction-verification.en.md#literal-format-display), totaling 98 models / 3,887 cases.
The [single run](../coverage/interaction-results/cross98-kirimasim-6e32b04e-ifexprloopfmt.json) on `6e32b04ed6ec`, built from `main` at the time, records 3,404 pass / 479 unsupported / four fail. All 195 additions pass; preceding 3,692 inputs are unchanged, and 50 cases moved from unsupported to pass. These 195 cases passed the pinned comparisons in [Check on `b81077b0`](https://github.com/kurochan001/kirimasim-tests/actions/runs/42377388671) and have not run in Nightly.

An earlier addition is 247 cases for [macro expansion](interaction-verification.en.md#macro-expansion-context), [force and release](interaction-verification.en.md#force-release-visibility) and [implicit sensitivity](interaction-verification.en.md#implicit-sensitivity-update), totaling 95 models / 3,692 cases.
The [single run](../coverage/interaction-results/cross95-kirimasim-97d5b000-macroforcesense.json) on `97d5b0001e7c`, built from `main` at the time, records 3,159 pass / 529 unsupported / four fail. All 247 additions pass; preceding 3,445 inputs/statuses are unchanged. These 247 cases passed the pinned comparisons in [Check on `6a0f260c`](https://github.com/kurochan001/kirimasim-tests/actions/runs/42352682135) and have not run in Nightly.

An earlier addition is 165 cases for [time scopes](interaction-verification.en.md#time-scope-delay), [literals](interaction-verification.en.md#literal-context-extension) and [gate arrays](interaction-verification.en.md#gate-array-connection), totaling 92 models / 3,445 cases.
The [single run](../coverage/interaction-results/cross92-kirimasim-60c26d7c-timelitgate.json) on `60c26d7c8113`, built from `main` at the time, records 2,912 pass / 529 unsupported / four fail. All 165 additions pass; preceding 3,280 inputs/statuses are unchanged. These 165 cases have not run in formal Check/Nightly.

The addition before it is [36 event-loop cases](interaction-verification.en.md#named-event-loop-transfer), totaling 89 models / 3,280 cases.
The [single run](../coverage/interaction-results/cross89-kirimasim-6f5c6984-eventflow.json) on freshly fetched/built `6f5c69841228` records 2,747 pass / 529 unsupported / four fail.
The [2026-11-07 rerun](../coverage/interaction-results/cross89-kirimasim-1e840ea3-assignwait.json) on a saved build of `1e840ea322cc` records the same totals.
All 36 additions pass; preceding 3,244 inputs/statuses are unchanged. These new cases have not run in formal Check/Nightly.
The 252 cases added since generated loops lie outside the verified 82-model formal Nightly above. Records below describe earlier checkpoints.

<a id="checkpoint-9926160a"></a>

## Previous verified checkpoint (2026-11-04 JST)

For suite commit `9926160a1397f514cdd09f84384392c832de2cc5`, both
[Check 41718590448](https://github.com/kurochan001/kirimasim-tests/actions/runs/41718590448)
and [Nightly 41743702063](https://github.com/kurochan001/kirimasim-tests/actions/runs/41743702063)
completed successfully. Check's readme, pinned Icarus 13.0 and Verilator 5.052 jobs succeeded;
Nightly's five simulator jobs and `publish` succeeded.
The [published snapshot](https://github.com/kurochan001/kirimasim-tests/blob/d86edcb61af0d54b0a8cff910a8757cc67c257bf/README.md)
was generated on 2026-11-04 at 03:25 UTC (12:25 JST).
This is a dated verification checkpoint, not a guarantee for later commits or upstream builds.

- **Fixed suite:** 10,672 registered tests, including 268 formal tests; the simulator runs selected 10,404.
  kirimasim `9113955914d8` recorded **7,868 pass, 2,403 unsupported and 133 fail**.
  The existing pass→fail ratchet succeeded; CI success does not mean every fixed test passed.
  Compared with the preceding Nightly, five ordinary Chapter 30 specify-condition tests changed from unsupported to pass;
  all other fixed statuses and all 10,404 input fingerprints are unchanged. Those five tests are outside the finite interaction selection.
- **Finite interaction selection:** all 2,922 selected inputs in 79 models are present in that single kirimasim run.
  Input fingerprints and status categories match the [saved cross79 snapshot](../coverage/interaction-results/cross79-kirimasim-a682e19e-pkgwatch.json):
  **2,389 pass, 529 unsupported and four config failures**; 52 models pass their full selection.
  The mapping has 114 chapter pairs. The CSVs still identify their original saved snapshot;
  the formal run is a separate confirmation, not a merge of partial results.
- **Random comparisons:** all **96 cases across thirteen profiles pass**, with valid, complete evidence.
  Seed `41743702063` is the workflow run ID; the separately recorded random build is
  kirimasim `9113955914d878437074f0e3b86a8dca38438080` (GNU 13.3.0), fetched and built again before comparison.
  Its binary SHA-256 is `b348f74d38baa8da4e0d9fdb87c40966b3f6397328408bb340aec477a47f3852`.
  Fixed and random phases happened to use the same core revision in this run; they need not do so in future runs.

The [verification record](../coverage/interaction-qualification/formal-ci-9926160a-20261104.json)
identifies workflow conclusions, artifact fingerprints, the full-selection comparison and independent checks of saved random SV.
The random evidence remains in `random-cross-kirimasim`, outside fixed history and coverage.
Profile additions remain paused at thirteen; next work is targeted exploration, independent checks and confirmed failure-to-regression follow-up.

### At the preceding local addition (2026-11-05)

The class/package addition subsequently entered [Check on fd140002](https://github.com/kurochan001/kirimasim-tests/actions/runs/41852637183), which passed.
Generated-subroutine tests were committed at `b80dcff3`; [its Check](https://github.com/kurochan001/kirimasim-tests/actions/runs/41912438985) was in progress when checked for this update.
The working tree now adds 36 [class-selection cases](interaction-verification.en.md#class-conditional-return),
bringing the suite to 10,778 tests and the finite selection to 82 models / 3,028 cases.
The [single complete local run](../coverage/interaction-results/cross82-kirimasim-16222215-classsel.json) on latest-built `162222153c57`
records 2,495 pass, 529 unsupported and four fail; all preceding 2,992 inputs/statuses are unchanged.
The new class-selection cases have not run in formal Check/Nightly. The verified formal Nightly at that time was `9926160a` above,
which predates the class/package, generated-subroutine and class-selection additions.

<a id="previous-verified-checkpoint"></a>

### Previous checkpoint (suite e8d991a9)

The preceding [Check 41649940180](https://github.com/kurochan001/kirimasim-tests/actions/runs/41649940180) and
[Nightly 41650010801](https://github.com/kurochan001/kirimasim-tests/actions/runs/41650010801) also succeeded, including publication.
On kirimasim `d73d8922dfa2`, the fixed suite recorded 7,863 pass, 2,408 unsupported and 133 fail;
the finite selection recorded 2,389 pass, 529 unsupported and four fail, and random comparisons recorded 96 valid passes with seed `41650010801`.
The [original verification record](../coverage/interaction-qualification/formal-ci-e8d991a9-20261104.json) and
[published snapshot](https://github.com/kurochan001/kirimasim-tests/blob/6722914378e3758387157e8c5f5eb31cdcd3d7cf/README.md)
remain unchanged. These are observations of the earlier run, not results from the latest build.

<a id="日本時間ではいつ更新されるか"></a>

## When results update in Japan

The [Nightly schedule](../.github/workflows/nightly.yml) is 19:23 UTC daily, or **04:23 JST the following day**. Publication has no fixed time: GitHub scheduling delays, queued runs, simulator builds and tests can delay it.

`publish` runs after the six Icarus, Verilator, kirimasim, Lyra, Ghost and Xezim jobs finish. Ghost is a pre-release simulator participating under an alias, using the same tests while its identity and source remain private. An executable hash identifies its build; download locations, internal diagnostics and build logs are not published. nvc joined on 2026-10-24 and was removed on 2026-10-25 for limited SystemVerilog support; its old results remain in `history.json` but are not plotted.

Lyra's build job (`lyra-build`) resolves upstream main once per run and passes that SHA to the `lyra-shards` jobs, which run the tests; the SHA is used consistently for source checkout, cache identity and result metadata. Only an identical commit can reuse a build; uncached revisions are rebuilt in `lyra-build`, so the test jobs spend no time on the build (see [history](history.md#2026-11-09-lyra-build-job)). `lyra-build` first downloads the sources and tries up to five times when a download fails or does not match its checksum; it then builds once. `lyra-shards` is four parallel jobs, each running a disjoint part of the tests selected by the SHA-256 of the test id; each test step stops after 345 minutes. Only when all four shards succeed does the `lyra` job check the assigned tests, the input and runner fingerprints, the version and the compiler settings and combine them into one `lyra.json`. Previous GitHub runner builds took 40–90 minutes. Lyra builds each test with the runner's GCC (`--cxx c++`): the runner's clang 18 cannot compile Lyra's runtime since Lyra `4872d420`, which stopped the Lyra job on 2026-11-07 and 2026-11-08 (see [history](history.md#2026-11-08-lyra-host-compiler)). Xezim works the same way: its build job (`xezim-build`) resolves upstream main once per run and passes that SHA to the `xezim` job, using it for source checkout, cache identity and result metadata. An uncached commit is built with `cargo build --release` in `xezim-build`, which caches the executable and the C headers of `include/` that the VPI tests are built with. Only main runs publish; manually running another branch retains artifacts without publishing. When `publish` pushes history, charts and the report to results, README-linked charts update. Pushing main is a separate operation.

To include local execution in published charts, saving evidence on main is insufficient: update results history/charts/tables with `tools/results_history.py update --source local`, specifying actual execution time and suite commit and linking the JSON, then push results. The public report and chapter table use each simulator's latest result, identifying its time, suite and `nightly`/`local` source. Earlier execution is not presented as part of a newer run. The history is kept in time order: a run imported with an earlier time than a simulator's latest recorded run goes to its place by time, is not compared with another run and does not replace that simulator's latest result.

`Latest run` and `Recent runs` display **UTC**. They record when `tools/results_history.py update` generated the report, not workflow start. Add nine hours for JST, including date rollover. The `workflow run` link shows start, queue and completion status.

<a id="最新のmainで手動実行する"></a>

## Starting a new run on current main

Start a new execution targeting main to use current suite and workflow sources:

```sh
gh workflow run check.yml --repo kurochan001/kirimasim-tests --ref main
gh workflow run nightly.yml --repo kurochan001/kirimasim-tests --ref main
```

[GitHub Re-run uses the original commit and ref](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs). A new `workflow_dispatch` on main uses its tip when dispatched. Lyra resolves its upstream main in the `lyra-build` job of the run and records the SHA actually executed; re-running only the `lyra-shards` jobs also uses the SHA that `lyra-build` resolved in that run. Likewise, re-running only the `xezim` job uses the SHA that `xezim-build` resolved in that run.

<a id="random-comparisons"></a>

<a id="追加のランダム比較"></a>

## Additional random comparisons

The kirimasim job executes a default 96 [model-based random comparison](random-cross-verification.en.md) cases separately from the fixed suite.
After the fixed suite, it fetches/builds upstream main again before comparison. The GitHub run ID is the seed, and actual values/operation sequences are also saved.
Every case must be a valid pass; differences, unsupported features, timeouts or changed evidence fail the step.

The dedicated `random-cross-kirimasim` artifact contains results, replay manifest, SV, expectations and output. Its English report also enters Step Summary.
This artifact is outside fixed-suite `results-*` publication and does not increase public graphs, chapter match counts or requirement coverage.
Local success and successful execution of this GitHub step must be checked separately.

<a id="2026-11-02の公開処理失敗と対策"></a>

## Publication failure on 2026-11-02

[Run 41359514776](https://github.com/kurochan001/kirimasim-tests/actions/runs/41359514776), targeting suite `4e9c89c4`,
completed all five simulator jobs successfully but failed while generating requirement-coverage documents in `publish`.
The kirimasim random comparisons also had 96 valid passes on revision `2c81a591105b` with seed `41359514776`.
Successful fixed-suite jobs do not imply that every test matched.

The cause was treating the latest Verilator version string as prose requiring a cached translation.
The unseen form `Verilator 5.055 devel rev v5.054-25-g1b275150` stopped localization.
Replaying subsequent processing with the same artifacts also exposed a missing translation for an Annex B negative requirement
whose test was mapped but execution remained unconfirmed.

The fix renders versions, execution timestamps, clause identifiers and requirement kinds as literal Markdown code,
translating only the requirement-state prose. This removes dictionary entries specific to individual versions, times or clauses
while retaining checks for untranslated prose.
A negative test matching a development build still receives `unreviewed_oracle` when it lacks an approved fixed-version oracle.
Expectations, oracles, verdicts and coverage measurement rules are unchanged.

The fix was verified locally by generating history, detailed and summary requirement coverage in both languages,
and interaction reports in both languages from the failed run's five result JSON files.
Report generation is distinct from simulator execution and GitHub publication.
The subsequent [verified Nightly checkpoint](#latest-verified-checkpoint) completed publication successfully.
For later changes, start a new Nightly using [current-main dispatch](#starting-a-new-run-on-current-main).
Re-running the original failed execution uses the suite and tools from before the fix.

<a id="確認例2026年10月31日の公開"></a>

## Recorded example: publication on 2026-10-31

On 2026-11-01, all five simulator jobs and publish were confirmed successful for [run 41141958886](https://github.com/kurochan001/kirimasim-tests/actions/runs/41141958886), along with its [published snapshot](https://github.com/kurochan001/kirimasim-tests/blob/a587ba92e91e4fe2217710c7408614c6649d84e7/README.md).

- Suite: [`73af6e95`](https://github.com/kurochan001/kirimasim-tests/commit/73af6e954828221c3c7447dd13cd3a271ae5bb55), 9,203 tests.
- Report generated: 2026-10-31 11:16 JST (02:16 UTC).
- Each simulator selected 8,935 tests, excluding 268 formal tests; Ghost also excluded formal tests in this run.
- Matches: Icarus 5,701; Verilator 5,265; kirimasim 6,468; Lyra 6,933; Ghost 8,036.
- kirimasim revision: `17b7192b4f05`; Lyra revision: `e13a017966a5`.

This is evidence for that commit, not current suite counts or another cross-run revision. Use the [live report](https://github.com/kurochan001/kirimasim-tests/tree/results#readme) for subsequent publication. Workflow success and every test matching are different claims.

<a id="確認例2026年10月24日の手動実行"></a>

## Recorded example: manual execution on 2026-10-24

This was the first publication after expanding to five participants, manually dispatched on main.

- [Run 40084390631](https://github.com/kurochan001/kirimasim-tests/actions/runs/40084390631), `workflow_dispatch`.
- Started: 2026-10-24 19:03:26 JST (10:03:26 UTC).
- Report generated: 21:44:13 JST (12:44:13 UTC). The first Lyra build made total time about 2 hours 40 minutes.
- Displayed timestamp: `Latest run: 2026-10-24 12:44 UTC`.
- [Suite `0073c69`](https://github.com/kurochan001/kirimasim-tests/commit/0073c6947bc210d7b928d0d651ef34d5095b5999): 6,009 tests.
- [Results update](https://github.com/kurochan001/kirimasim-tests/commit/71908d7e3482f16c25dfad95ff52478faa6f040d).
- Matches: Icarus 4,018; Verilator 4,023; kirimasim 4,235; nvc 1,611; Lyra 4,607.

<a id="確認例2026年10月22日の更新"></a>

## Recorded example: update on 2026-10-22

GitHub Actions and public history were checked at 2026-10-23 07:17 JST. The latest publication then was [run 39686633157](https://github.com/kurochan001/kirimasim-tests/actions/runs/39686633157).

- Started: 2026-10-22 07:27:34 JST (2026-10-21 22:27:34 UTC).
- Report generated: 07:46:03 JST (2026-10-21 22:46:03 UTC).
- Displayed timestamp: `Latest run: 2026-10-21 22:46 UTC`.
- [Suite `4752cea`](https://github.com/kurochan001/kirimasim-tests/commit/4752cea52e9dc0d24ef58240eddee11ef055c673): 3,719 tests.
- [Results update](https://github.com/kurochan001/kirimasim-tests/commit/2a5c1cf9af6e55b8b42c4887aa7fda80206e3dc5).

The report does not display the 07:27 start. The 07:46 update appears under the previous UTC date. This describes that observation, not today's latest report; check live results and runs for current status.

<a id="所要時間の目安"></a>

## Historical duration estimates

These times were measured on a manually dispatched branch run with 6,009 tests on 2026-10-24.

| Job | Duration |
| --- | --- |
| Icarus | 1–3 minutes |
| kirimasim | 7–8 minutes |
| Verilator | About 14 minutes with effective ccache |
| Lyra | 35–70 minutes of tests with a cached build; an uncached revision added 42–89 minutes to build |

Lyra determined the full-run time, about 40 minutes to 1 hour 15 minutes. These measurements do not guarantee durations for current counts, revisions or cache conditions. The first main Lyra build on October 24 took about 2 hours 40 minutes (89 minutes building and 70 testing). The four-job run on October 23 took about 42 minutes.
In the [run of November 8, 2026](https://github.com/kurochan001/kirimasim-tests/actions/runs/42477954992) (11,897 tests), the first since Lyra builds each test with GCC, Lyra's tests took 4 hours 20 minutes and an uncached build 85 minutes, 5 hours 47 minutes of the job's 6-hour limit.
In the [run of November 9, 2026](https://github.com/kurochan001/kirimasim-tests/actions/runs/42532762726) (12,165 tests), a new Lyra commit took 1 hour 32 minutes to build and the job stopped at the limit while running the generated tests, so that run has no Lyra results. The build has run in a job of its own since then.
In the [run of November 19, 2026](https://github.com/kurochan001/kirimasim-tests/actions/runs/44540686011), Lyra's test step reached its 345-minute limit even with the separate build. Since then, Lyra's tests run in four parts. In the first verified four-part run (suite `03b2e107`), the longest test step took 91.8 minutes ([above](#latest-verified-checkpoint)).

The Verilator job limits each process's address space to 6 GB with `ulimit -v`; each Lyra shard, the Ghost job and the Xezim job have the same limit. An illegal cyclic named-sequence test, `tests/ch16/test_illegal_sequence_cycle_through_bodies.sv`, otherwise recursively exhausted the runner's 16 GB memory and GitHub terminated the job. With the limit, that test alone fails.

<a id="現在のテスト数とnightlyの本数が違う場合"></a>

## When current and Nightly test counts differ

Use the [README statistics](../README.md#contents) and [catalog](tests/README.md) for current counts; use the report's `tests` and `suite commit` for its execution. The 9,203, 6,009 and 3,719 examples above belong to different commits. Formal and other selection rules also make whole-suite and runner totals differ. New tests appear only after a run includes their commit and publication finishes.

The Match percentage counts matching tests for that simulator. It is not coverage of every IEEE 1800-2023 behavior; requirement coverage requires reviewed stimulus/expectation links to the registry.

<a id="compare-run-snapshots"></a>

### Comparing results before and after a simulator fix

![Compare the before and after JSON files by test ID, input hash, runner and settings. Read verdict changes for comparable cases and record changed or missing cases separately.](diagrams/run-comparison.en.svg)

1. Run the same test selection on both builds. Save each run to a separate `--json` file and record the suite commit and each simulator revision. Hold the runner, launch settings and any seeds constant. For Ghost, `configuration.profile_sha256` identifies the runtime profile and `configuration.binary_sha256` identifies the executable.
2. In both JSON files, compare `runner_sha256` and the test entries under `tests`. For each common test ID, require the same `inputs_sha256`. Exclude results if `runner_changed` or `inputs_changed` is true. The input fingerprint covers the design, expected outputs and related inputs such as includes. List missing entries and changed inputs separately before comparing results.
3. Count `fail` → `pass` and `pass` → `fail` among the comparable cases. Report the tested selection and its size alongside the counts. For a targeted replay, keep the full Nightly results as a separate record.

The handoff records an added-test run of 3,936 cases and the two issues that account for its 58 failures. [Ghost failure triage](../HANDOFF.md#ghost-triage)

<a id="要求カバレッジを確認する場所"></a>

## Where to find requirement coverage

- [Main summary](behavior-coverage-summary.en.md) aggregates saved `coverage/results/` evidence. Read its generated values, denominator and test scope; matching current inputs and recorded versions is separate from Nightly match rates. Historical progress: after the [second gap-test batch](gap-tests-2-20261024.en.md) on October 24, design coverage was 59.59% (7,341 requirements); merging p01/p05/p07/p12 on October 25 brought it to 63.21% (7,787, 6,294 tests). On October 26, the remaining p09/p10/p13/p15, annex/gap and Annex A grammar ranges and tests were merged; 277 standard-only tests gained Icarus 13.0 oracle tokens and existing-test review added 341 requirements. On October 28, interpretation holds were resolved and 21 duplicate rows merged into the approved 12,298-requirement denominator. That approval was AI review, not independent human approval. On November 14 and 15, with the owner's approval, 34 rows in all were split in two, making the denominator 12,332 requirements. Confirmed design and execution figures now use that denominator.
- Nightly's publish job generates a summary using only that run's results, at `behavior-coverage-summary.md` in [results](https://github.com/kurochan001/kirimasim-tests/tree/results). Lyra joined this aggregation on October 24. Requirements involving illegal-design detection count only Icarus/Verilator results with fixed-release oracle tokens.
- [Registry procedure](../coverage/README.en.md) defines denominators, provisional/confirmed values, fingerprints and collective witnesses.
- The [mapping inventory](test-requirement-matching.en.md) and [gap review](coverage-gap-recommendations-20261029.en.md) identify mapping progress and the candidate additions as of 2026-10-29. The [triage of the requirements without tests](unmapped-requirements-20261120.en.md) sorts the rows without tests as of 2026-11-20 by whether one run can observe them.

For feature interactions, publish separately writes `interaction-coverage.md` and `interaction-coverage.json` to results. It checks pairs, selected triples and anchors per simulator, excluding unsupported, known and unrun cases from success and never merging partial successes across runs. See [saved main results](interaction-coverage.en.md) and the [guide](interaction-verification.en.md).

Publication generates `README.md` in English and `README.ja.md` in Japanese, with matching English/Japanese charts. The three coverage Markdown reports use Japanese `.md` and English `.en.md` filenames with language-switch links. Both versions use the same recorded results; publication does not rerun a simulator or change the raw JSON. These additional files appear on the public branch after publication using the updated tools completes.

Main includes fixed-release runs, partial reruns, local full-suite Ghost results and local kirimasim runs; Nightly executes development versions. Commits, scope and versions differ, so their percentages are not results under identical conditions. Set-level evidence requires every member in the same run.

<a id="更新されていないときの確認順"></a>

## Troubleshooting missing updates

1. Check whether the workflow started or remains queued; passing 04:23 JST does not rule out scheduling delay.
2. Inspect the simulator jobs (icarus, verilator, kirimasim, lyra-build, the four lyra-shards, lyra and ghost) and publish.
3. After successful publish, check timestamp, suite commit and counts in the report.
4. If charts alone look stale, inspect the public report and results branch history too.

A simulator failing before producing output can be absent from that run. Known, unsupported and build failures are not success, and old results are not filled in as new execution. Because `latest/<simulator>.json` is the last result per environment, these files can originate from different runs.

Charts and reports show only simulators with a current `tools/run_<simulator>.py`. nvc, removed on October 25, 2026, retains history.json/latest data without being plotted.
The results of a simulator with no runner that is not in `RETIRED` of `tools/results_history.py` are not kept in history.json or latest/. Every `publish` drops them, and drops its execution records from the requirement-coverage history (`behavior-history/`, one file a day) too; each run records the number dropped in `dropped_snapshots`.

<a id="differをバグとして調べるとき"></a>

## Investigating Differ as a defect

Differ counts failing tests, including output mismatch, compile failure, accepted illegal source and diagnostic/exit-code mismatch. Diagnosis needs individual logs, legal test source, standard-derived expectations and correct diagnostic locations/content. One implementation issue may affect many files, and tests can themselves be wrong. The [2026-10-27 review](nightly-suite-corrections-20261027.en.md) revisited 27 diagnostic-location cases and one legal packed-union case among kirimasim's 174 Differ results.

<a id="保存クロス実行との比較"></a>

## Comparing saved cross runs

[Saved cross runs](interaction-verification.en.md#保存実行の概要) execute selections from registered finite models, a different scope from each Nightly runner's full selection. Even on the same date, check suite revision, simulator commit/fixed release and selection. Fixed-release oracle confirmation does not certify a Nightly development build.

Job success, test match rates and cross fulfillment are separate judgments. Target/anchor success is evaluated per record with matching input, expectation and runner fingerprints. Minimal examples and mutation controls do not add ordinary passes; partial successes across runs are not merged. See [evidence policy](../coverage/README.en.md#機能間クロスの計画と証跡).
