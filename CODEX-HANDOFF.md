# Codex handoff

[English](CODEX-HANDOFF.md) / [日本語](CODEX-HANDOFF.ja.md)

## Current work · 2026-12-30

Resume from [the README](README.md), the [runner and contributor reference](docs/suite-reference.md) and the [December 30 history](docs/history.md#2026-12-30). Earlier handoffs describe past runs and follow-up lists. The [owner’s rules](#rules-of-the-owner) still apply.

- `main` at [0adf0549b](https://github.com/kurochan001/kirimasim-tests/commit/0adf0549b9af596b8d394f77253c6059410346a5) has 23,223 tests. The VCD reader and PLA vectors were strengthened, and six tests gained Icarus 13.0 evidence. After rerunning mapped tests, the [coverage summary](docs/behavior-coverage-summary.en.md) records 11,349 requirements with passing evidence out of 12,332.
- The [chapter matrix](docs/chapter-cross-matrix.en.md#execution-policy) uses the full selection from kirimasim `b6266ce0efea`. All 4,583 selected cases passed. Check the suite revision on the [results branch](https://github.com/kurochan001/kirimasim-tests/tree/results) before comparing full runs.
- [#130](https://github.com/kurochan001/kirimasim-tests/issues/130) tracks WCP and CDSP integration. [#131](https://github.com/kurochan001/kirimasim-tests/issues/131) needs owner review before any Surfer report. Keep [#137](https://github.com/kurochan001/kirimasim-tests/issues/137) open for future clarification. No external inquiry has been authorized.

## December 19–20, 2026 — tests with C code, Lyra in the Nightly and Ghost differences

Claude Code worked on main from after `b199412ec` to `dd3aacc44`. Every commit is pushed and every Check succeeded. This section and its Japanese version were uncommitted when written. What cannot be public (the private issues, how to build and run Ghost, local paths) is outside the repository in `../kirimasim-tests-work/handoff-20261220/HANDOFF-PRIVATE.md`. **Read it before any work.**

### Done

- **C code on kirimasim** (`073df3790`): the runner now builds and runs the 1,306 tests with C code. It used to count them as unsupported without running them. The saved records were taken again on kirimasim `9559fb63b20e`. Names missing from its headers are kirimasim [#283](https://github.com/kurochan001/kirimasim/issues/283).
- **Causes of 63 differences** (`c4e6f66d7`): these are the tests whose C code builds but whose result differs. 57 stop at unimplemented features with open issues. The new causes were filed as kirimasim [#286](https://github.com/kurochan001/kirimasim/issues/286), [#287](https://github.com/kurochan001/kirimasim/issues/287) and [#288](https://github.com/kurochan001/kirimasim/issues/288). Two ch35 tests rest on a contested reading and are now in the [ledger](docs/interpretation-splits.en.md).
- **Nightly [50405477718](https://github.com/kurochan001/kirimasim-tests/actions/runs/50405477718)** on `c4e6f66d7` (December 19): only `lyra-build` failed. The runner received a `uvm-1.2.tar.gz` with a wrong checksum, as on December 16. kirimasim gave 19,698 matches, 733 differences, 2,431 unsupported and one known difference, the same as the local run for every test.
- **Retried downloads of Lyra** (`dd3aacc44`): `lyra-build` first downloads the sources with `bazelisk build --nobuild`, in up to five attempts, and then builds once. This was tried with a small Bazel project, **not yet with Lyra itself.**
- **Ghost differences**: four issues were filed in the private repository (#4212, #4213, #4441, #4442). The first two are fixed.

### State at 09:35 JST on December 20, 2026

- Nightly [50546960610](https://github.com/kurochan001/kirimasim-tests/actions/runs/50546960610) on `dd3aacc44` is running. icarus, verilator and ghost have finished; kirimasim, lyra-build and xezim-build are queued.
  - Icarus and Verilator gave the same result as the run before for every test.
  - Ghost went from 7 to 11 differences; see step 2 below.
- Daily benchmark [50551174471](https://github.com/kurochan001/kirimasim-tests/actions/runs/50551174471) is measuring. The one before, [50412417997](https://github.com/kurochan001/kirimasim-tests/actions/runs/50412417997), was cancelled at case 19 of 25 and is recorded as `infrastructure_failed`. Who cancelled it is not known.
- kirimasim `main` is `18b858aad742`. #286 and #287 are closed; #283 and #288 are open.
- The open issues of this repository are #130, #131 and #137. Each waits for others or for a decision of the owner.

### Next steps

1. **Check the results of Nightly 50546960610.**
   - **Lyra:** do "Download the sources of Lyra" and "Build Lyra" of `lyra-build` succeed, and are the results of the four shards and the merge complete? A retry prints `Bazel could not prepare Lyra; trying again` in the log.
   - **kirimasim:** compare with the 19,698 / 733 / 2,431 of the last run. Do the tests of #286 and #287 pass now (`force` of an array element, `==?` on handles)?
   - **publish and the daily benchmark:** do they finish?
2. **Prepare reports of four Ghost regressions.** The tests have not changed since November 14. Locally, all four pass on an older Ghost build and fail on a newer one. Reduce them, write drafts and **show them to the owner** before filing in the private repository.
   - `ch18/test_disable_soft_size_inline_queue`: after `disable soft`, `q.size()` is 5 and 4 instead of 2 and 3.
   - `ch6/test_nettype_unpacked_union_struct_array_data`: the resolved array of unions is 0.25 and 1.00 instead of 0.75 and 4.00.
   - `ch6/test_user_nettype_resolution_forms`: the line of the shortreal array shows arrays of zeros instead of `0.75 3.00`.
   - `ch9/test_process_control_wait_disable_parentage`: the last line, `20 p2 child done`, is missing.
3. **Done: the test corrections that waited for the next re-save of Ghost's results.** An edit makes stale the evidence of requirements that rest on a Ghost pass, so each corrected test was recorded alone and no evidence was lost.
   - `ch35/test_dpi_open_array_pointer_and_size_distinguish_native_and_packed`, `ch37/test_vpi_property_instance_links` and three ch38 tests were corrected on December 26 ([history](docs/history.md), [record](coverage/results/test-fixes-20261226-ghost.json)).
   - `ch37/test_vpi_variable_driver_load_arrays` was corrected on December 23 ([record](coverage/results/test-fix-20261223-ghost.json)). Do not apply the earlier patches from `../kirimasim-tests-work/` again.
   - Look for other items that wait for the same occasion, such as added clause citations, in the [history](docs/history.md) and the earlier handoffs.
4. **Follow the kirimasim fixes.** When #283, #288 and #265 to #274 are fixed, build `main` and run the tests with C code again. Ask the owner when to take the saved records again.
5. **Four tests of December 23 fail on Ghost until private issue #4513 is fixed.** They are `ch16/test_inferred_disable_property_operand` and `ch17/test_checker_inferred_{clock_in_procedure,disable_in_procedure,disable_operand}`. The Nightly will show them as Ghost differences. After the fix, run them again and save the record as a new file.

### Rules of the owner

- Commit and push only when asked. An approval covers one batch. Fetch before a push, and rebase if needed.
- File an issue only after the owner has seen its text and approved it. Add comments to a filed issue only when asked.
- Never write the real name of Ghost, or output of a commercial simulator, in a public file, commit or issue.
- File nothing upstream for Icarus, Verilator, Xezim, Lyra or slang; record it in the [differences](docs/simulator-differences.md). Do not contact IEEE or Accellera (#137).
- The owner decides on test corrections that make saved evidence stale. The `file:line:` rule of the illegal tests is not relaxed.
- A change to a runner makes all its saved records stale. Do not edit `tools/suite_results.py`. After a change to `tools/run_kirimasim.py`, run the mapped tests and the cross tests again.
- The order of the updates and the checks for each kind of change are in [changing the suite](docs/changing-the-suite.md).
- Dated records go to `docs/history.md` and `docs/history.ja.md`, not to the README. Change both languages of a document, then run `tools/documentation_languages.py --record` and `--update`.
- The 63 untracked files (`coverage.dat`, `tests/*.sdf` and others) were there before. Neither commit nor delete them.

### Cautions learned

- **A new difference may come from a changed test:** look at `git diff <previous suite> <this suite> -- tests` first. The ch19 and ch38 differences of Ghost on December 19 appeared because `b199412ec` made the tests stricter.
- **Building Ghost:** the build only warns when its parser is too old. Check the required version first.
- **VPI reproductions:** a startup routine (`vlog_startup_routines`) can register only the callback reasons listed in 36.10.2. Register time callbacks inside `cbStartOfSimulation`.
- **Editing tests or coverage and running the unit tests:** never do both at the same time.

## December 12–13, 2026 — Xezim, the kirimasim setup gate and negative timing checks

Claude Code worked on main from `875355f57` to `ddb90754d`, followed by this handoff. Every commit is pushed, and every Check from `9732ccaf4` on succeeded. The December 11 work on #135 and #136 was not continued; the next steps of that section still apply.

### Done

- **Xezim** (`ec1a98d14`): [Xezim](https://github.com/aionhw/xezim), an open-source simulator written in Rust with its own front end, is now a comparison simulator (`tools/run_xezim.py`). Like Lyra, it counts for requirement coverage and the cross tests, and the Nightly builds its latest `main` on every run. Nothing is filed upstream for Xezim.
- **Progress chart** (`9732ccaf4`): each simulator's row shows its version, commit and results time, with rules between the rows. `d7299b087` says that `--results` of the review tools is the `latest/` directory itself.
- **Nightly [48961672846](https://github.com/kurochan001/kirimasim-tests/actions/runs/48961672846)** on `d7299b087` (December 12): every job passed, including publish. Passing tests: Icarus 12,494, Verilator 11,803, Lyra 19,687, Ghost 22,853, kirimasim 0.6.1 `29098508a262` 18,906 (238 fail, with the runner before the two changes below) and Xezim 0.11.7 `22a8ad2f6ca8` 16,835 on its first run (5,994 fail, 29 unsupported).
- **Setup gate** (`7b14dedcd`): `tools/run_kirimasim.py` reports 21 tests as unsupported without running them (`DEDICATED_SETUP`). They are 17 library map tests, 2 tests of separately compiled cells, and one test each for resuming after `$stop`, the standard include location and selecting a default keyword set. They were 21 of the 238 kirimasim failures. The options were requested as kirimasim [#231](https://github.com/kurochan001/kirimasim/issues/231), [#232](https://github.com/kurochan001/kirimasim/issues/232) and [#233](https://github.com/kurochan001/kirimasim/issues/233).
- **Negative timing checks** (`59e06cdf1`): kirimasim 0.6.0 added `--negative-timing-checks=on` (§31.9).
  - **Qualification:** the runner first runs a control with nets as terminals (`NEGATIVE_TIMING_PROBE`). By default both delays must stay at 10. With the option, the setup delay must be above 10 and below the recovery delay.
  - **Runs:** a qualified build runs the 19 `:negative_timing: enabled` tests with the option. Builds without the option report them as unsupported.
  - **Two readings of the delay:** kirimasim delays by the size of the limit plus one unit of precision (Figure 31-6 in 31.9.2; kirimasim's O14). The tests followed the example in 31.9.1, which delays by the size of the limit. The owner chose to accept both readings, so eight ch31 tests now use `timescale 1ns/100ps`, with a comment that cites both texts.
  - **Results on `883908cef85f`:** 13 pass, and 4 are unsupported because their timing check terminals are variables ("not implemented yet"). Two fail:
    - `test_negative_timing_adjusts_all_check_categories` stops with an internal error when a terminal port is connected to a net of the parent: kirimasim [#234](https://github.com/kurochan001/kirimasim/issues/234).
    - In `test_specify_output_waits_for_longer_negative_timing_delay`, the output does not wait for a longer delayed timing check signal unless the model reads that signal. kirimasim's P6 proposal reads 31.9.1 that way. The owner kept the test and had the difference reported as kirimasim [#235](https://github.com/kurochan001/kirimasim/issues/235).
- **Relaxation order** (`484d4b36b`): 31.9.1 sets "the smallest negative limit value" to 0 and recalculates.
  - `test_inconsistent_negative_timing_recalculates_after_each_relaxation` took the smallest limit among the checks that still conflict. kirimasim takes it among all the checks.
  - With the owner's approval, the limits are now -7, -2 / -5, -3. Under both readings this relaxes -7 and then -5, so `y_rise=23`.
- **Warning regex** (`ddb90754d`): the `:expected_stderr_regex:` of the two inconsistent limit tests also matched the module name `test_inconsistent_...` in any warning. Its words are now matched whole, and it accepts kirimasim's wording ("have no delays that meet them").
- **Evidence:**
  - **After each runner change:** the 7,179 mapped tests and the 4,583 cross tests ran again on `683c3126d60d` ([mapped tests](coverage/results/kirimasim-mapped-witnesses-683c3126-20261212-negative-timing.json), [cross tests](coverage/interaction-results/full-20261212-kirimasim-683c3126-negative-timing.json)).
  - **Negative timing records:** [Ghost](coverage/results/ghost-negative-timing-qualified-20261213.json) passes 20 of 20. The [kirimasim record](coverage/results/kirimasim-negative-timing-883908ce-20261213.json) holds the `883908cef85f` results above.
  - **Coverage:** requirement coverage is unchanged: 100.00% by design, 91.71% confirmed by runs and 52.38% without Ghost.
  - **Unit tests:** all 1,979 pass locally; 89 of them are skipped.

### Next steps

1. **Check the next Nightly.** It is the first with the setup gate and the negative timing option.
   - **kirimasim:** the 21 tests should move from fail to unsupported. If the build qualifies, the negative timing tests should give 13 pass, 4 unsupported and 2 fail (#234, #235), as on `883908cef85f`.
   - **Ghost:** it should keep 20 of 20.
   - **Xezim:** look at its second run.
2. **Check the next kirimasim `main`.** Recheck #231 to #235 and the older open issues, such as #206 to #216.
   - **Variable terminals:** when kirimasim accepts variables as timing check terminals, the four unsupported negative timing tests will run. The two inconsistent limit tests will then also check the warning.
   - **Setup options:** when an option of #231 to #233 arrives, take its tests out of `DEDICATED_SETUP` and pass the option in the runner.
3. **#135 and #136:** follow the next steps of the December 11 section below. The December 12 Nightly ran the focused checker in its jobs, but nobody has inspected its receipts (Nightly artifacts) yet.
4. **#138** (SDF fixtures) is still open.

### Cautions learned

- **Readings that differ by a unit of precision:** give the test a precision finer than its time unit and print `$time`, cite both texts in a comment, and run a simulator of each reading.
- **Changing a test:** do all of the following.
  - Run the dated records that contain the test again, as new files named with the date of the run.
  - Re-review its mappings: date, reviewer, `inputs_sha256` and anchors.
  - If a collective witness changes, run `tools/behavior_coverage.py --update --write-baseline --reason "..."`.
  - Run `tools/requirement_matching.py --update`.
- **A stderr regex:** try it on the whole message stream of real runs, with and without the option the test needs. Its words can also match test or module names.

### Local materials

- `../kirimasim-tests-work/kirimasim-main-883908ce-20261212/build/release/src/driver/kirimasim`: kirimasim 0.6.1 `883908cef85f`, the first build run with `--negative-timing-checks=on`.
- `../kirimasim-tests-work/kirimasim-683c3126-rebuild-20261212/build/release/src/driver/kirimasim`: the rebuild of `683c3126d60d` used for the reruns after the runner changes.
- `out/issue-continuation-20261204/candidate-simulator` with `candidate-negative-profile.json`: the Ghost build (`d6a13b60`) and profile of the negative timing records (private).

## December 11, 2026 — program/interface VPI follow-up

The owner approved implementing [#135](https://github.com/kurochan001/kirimasim-tests/issues/135) and [#136](https://github.com/kurochan001/kirimasim-tests/issues/136), and explicitly deferred the external standards submission in [#137](https://github.com/kurochan001/kirimasim-tests/issues/137). Keep #137 open as a future task; do not contact IEEE/Accellera or submit a Mantis issue without a new instruction. The implementation is [`7850faa3`](https://github.com/kurochan001/kirimasim-tests/commit/7850faa37f7562281d2752f1292a1e0cf730fb5a), pushed to main. [Check](https://github.com/kurochan001/kirimasim-tests/actions/runs/48734891334) was running when this handoff was written. No real simulator run of the new probes or new Nightly has been confirmed here.

### Implemented

- Retain the two original scalar/array diagram fixtures and expectations unchanged. Their unresolved ledger entries now explicitly designate interpretation-only scoring and independent companion probes. D means the exact diagram-oriented observation; O means the exact actual-owner-oriented observation. Neither is a normative pass. Incorrect data or ownership, a crash, timeout, or other unexpected output remains an error. Do not treat an unavailable capability as success.
- Add [`tests/ch37/program_vpi/scalar.sv`](tests/ch37/program_vpi/scalar.sv), [`array.sv`](tests/ch37/program_vpi/array.sv), their expected outputs and [shared C probe](tests/ch37/program_vpi/probe.c). They independently check named program Port and IODecl relations, interface-port type, LowConn/Expr → RefObj → Actual, canonical object identity with `vpi_compare_objects`, shared vs distinct actuals, physical module ownership, and indexed array elements. HDL values distinguish the actual and decoy; observe before the program's final initial process finishes. The existing illegal direct-instantiation and ownership tests are unchanged.
- [`tools/run_program_vpi.py`](tools/run_program_vpi.py) runs the four focused probes in the same Nightly jobs/builds. Its receipts are `results/program-vpi/<simulator>.json` (separate from the primary JSON glob). Primary hash, suite commit, runner/checker and input fingerprints are checked; Ghost also checks the private executable/profile hashes. Do not disclose raw private diagnostics, paths, or identity. The existing kirimasim/Lyra runners explicitly skip C VPI; the focused capability verdict is derived only from their same-run original-probe skips, not falsely reported as an executed test.
- [`tools/program_vpi_scope.py`](tools/program_vpi_scope.py), `results_history.py`, and `suite_progress.py` add the applicable normative test-count metric to both report languages and README SVGs. Preserve historical primary counts/denominators. The new denominator excludes just the designated interpretation-only tests and the explicitly documented Icarus-only `$simtime()` case on other tools, and includes the two independent supplemental probes; real unsupported cases stay applicable. Missing evidence withholds the rate. This is not requirement coverage. Other interpretation entries and the four disputed §37.9 requirements are unchanged.
- The companion fixtures intentionally live outside automatic `test_*.sv` discovery and run in the dedicated Nightly checker: no generated catalog churn, no change to existing generic runner hashes, and no unreviewed requirement mappings. The ordinary inventory remains 23,130. Promote these fixtures into automatic discovery only with the owner's intended inventory policy and all required regenerated reports/fingerprints. Do not certify an unexecuted witness.

### Next steps (required before closing #135 / #136)

1. Inspect the current main commit and the newest Check run. Run `python3 -m unittest discover -s tools -p 'test_program_vpi_scope.py' -v` and the full Check suite. Validate the VPI selectors against the public IEEE 1800-2023 definitions; do not assume tool-specific behavior is normative.
2. Use the same frozen build and primary artifact to run the focused checker. For example, `python3 tools/run_program_vpi.py --simulator icarus --bin /path/to/iverilog/bin --primary results/icarus.json --output results/program-vpi/icarus.json --suite-commit "$(git rev-parse HEAD)"`. For Verilator use `--simulator verilator --exe /path/to/verilator --seed 1`; for Ghost use `--simulator ghost --exe <private executable> --profile <private profile> --include <private include directory>`. The primary must belong to the exact checkout and build/profile. Retain sanitized verdicts and actual fingerprints. Investigate any unsupported, failure or timeout without altering expectations merely to improve the score.
3. Run/inspect the next complete Nightly: check the per-simulator receipts, D/O/error/unsupported/missing counts, independent normative checks, historical counts and the new bilingual normative rate. Confirm both SVGs are valid and readable, missing rows remain missing, and the old history was not rewritten. For each supported simulator, compare the actual failed-check names and run the relevant negative controls (shared/decoy and array elements). Do not merge across builds or reuse an old receipt.
4. Review exact requirement IDs for the new normative probes before mapping them; the four disputed §37.9 obligations remain unresolved. Record targeted real-run evidence and the CI/Nightly links in #135/#136, then close only when their acceptance criteria are met. Report a simulator-side bug only after reproducing a normative violation with a fixed build, not for an empty program-side collection alone. Commercial-tool comparisons are optional and unmeasured here.
5. Keep #137 deferred. Maintain the current confidentiality policy, and do not add identifying information about Ghost to public artifacts or issue comments.

The prior December 6 handoff below is retained as historical context.

## Resume work

Open the repository root in Codex and resume from “Next steps” in `CODEX-HANDOFF.md`.

- The base on December 6 is the commit that adds the cross model for cycle delays and synchronous drives, reports negative timing tests as unsupported in the kirimasim runner and fixes two tests. Check the current commit with `git status --short --branch` and `git log -1 --oneline` before starting. Keep the untracked `coverage.dat` out of commits.
- The standing plan is to keep adding regression tests that aim at specification boundaries and combinations, each with a normal control. Report reproducible simulator defects to the simulator's tracker, and test, expectation or runner problems to kirimasim-tests. [Previous handoff](CLAUDE-HANDOFF.md)

## Current state

- The suite contains 23,130 tests, 15,289 of them generated. Tests cover all 12,332 IEEE 1800-2023 requirements (100.00%) by design. Recorded runs confirm 11,310 requirements (91.71%), of which public tools reproduce 6,460 (52.38%). [README](README.md) and [requirement coverage](docs/behavior-coverage-summary.en.md)
- Open suite issues:
  - #130 waits for kirimasim's Surfer integration (P13 M2 and M4).
  - #131 asks whether to report to Surfer that three names in its WCP greeting are not accepted by its own parser.
- kirimasim `683c3126d60d` (main, 0.5.0, built with Z3) ran the 22,826 fixed simulation tests of `9bf0dd389`: 18,767 pass, 3,824 unsupported, 235 fail and one known difference, before the runner change below. No test went from pass to fail. [Cross record](docs/cross-verification-followup.en.md#cycle-delay-drive-20261206)
- The cross selection now has 115 models and 4,583 cases. On `683c3126d60d` it records 4,343 pass, 232 unsupported and 8 fail.
  - The eight failures are four config resets (kirimasim #188) and four implicit instances of parameterized programs (kirimasim #132).
  - Six clocking cases through a virtual interface now pass, and all 31 cases of the new cycle delay model pass.
- On `683c3126d60d`, 27 fixed tests changed from unsupported to fail:
  - 15 tests with `:negative_timing: enabled`. kirimasim has no negative timing check option (§31.9) and uses a negative limit as 0, so the kirimasim runner now reports these tests as unsupported without running them.
  - one kirimasim bug, filed as kirimasim #201: an internal error when an interface net is the destination of a module path in one module and the source of a module path in another.
  - nine illegal specify and timing check tests that slang also accepts, filed as kirimasim #200 with “(slang)”.
  - two tests fixed on the test side with the owner's approval: the negative cycle delay test also accepts `below zero` and `less than zero`, and the edge descriptor test ignores notifier changes at time 0.
- Other kirimasim issues to keep in view: #190 to #196 (filed on December 5), #186, #147 and #149 are open.
- The audited simulator (private build `4761beb63148` in Nightly 47537912140) passed 22,796 of 22,827 tests, with 27 unsupported and 4 fail. The failures are the VPI test of the thread identity on resume (private issue #4137, a regression from the fix of #4135), a ch18 randomization cross case that timed out only in CI (17 s locally), and the two recorded interpretation differences in the VPI structure of programs. Private issues #4131, #4134, #4135 and #4136 are fixed there.
- Locally the audited simulator fails 4 of the 31 new cycle delay cases (32 of the 240 legal rows): it rejects an automatic variable in `##(k)` on the right side of a synchronous drive, and `##0` between edges inside fork-join does not wait. Both were filed on December 6 as private issues #4138 and #4139; #4139 also covers a `join` that does not wait for a branch that is a single `##N` statement, which the suite does not test yet.
- All 1,942 unit tests pass locally; 89 of them were skipped because the external simulators were not configured for that run. `tools/test_nightly_diagnostics.py` now expects the negative cycle delay error on line 28 and also checks the new wording. Icarus Verilog 13.0 matched all 10,574 compared tests in the last Check; the 31 new cross cases list only `verilator@5.054`.
- The manual Nightly [47537912140](https://github.com/kurochan001/kirimasim-tests/actions/runs/47537912140) on `9bf0dd389` (December 6) passed every job.

## Work done on 2026-12-06

- **Nightly 47537912140 (run manually at the owner's request):** every job passed. The new failure of the audited simulator was bisected to the fix of #4135 and filed, with the owner's approval, as private issue #4137. The randomization timeout is to be rechecked in the next scheduled Nightly.
- **kirimasim `683c3126d60d`:** built from a fresh clone in `../kirimasim-tests-work/kirimasim-main-683c3126-20261206` (slang pin `1340a98f4` unchanged). The full suite and the cross selection ran, and the 27 tests that changed from unsupported to fail were triaged in `out/kirimasim-683c3126-20261206/TRIAGE.md`. The owner approved all four proposals: file kirimasim #200 and #201, gate negative timing tests in the runner, fix the two tests with the recommended options, and add the cycle delay model.
- **Runner:** `tools/run_kirimasim.py` returns unsupported for a test with `:negative_timing: enabled` before running it (unit test in `tools/test_runner_selection.py`). Because the runner hash changed, the 7,179 tests mapped to requirements that the runner selects ran again: [`kirimasim-mapped-witnesses-683c3126-20261206.json`](coverage/results/kirimasim-mapped-witnesses-683c3126-20261206.json) (5,441 pass, 1,587 unsupported, 150 fail, one known). Against the run before the change, only the 14 mapped negative timing tests (fail to unsupported) and the two fixed tests (fail to pass) differ. The cross selection ran again as well.
- **Two test fixes:** `tests/ch14/test_illegal_clocking_cycle_delay_negative_integer.sv` (regex wording; `file:line:` kept) and `tests/ch31/test_timing_edge_descriptors_all.sv` (time-0 notifier changes ignored, expected output unchanged). The audited simulator passes both; Icarus and Verilator stay known ([records](coverage/results/test-side-fixes-20261206-ghost.json)). The ten requirement mappings of the two tests have new hashes, reviewer and date, and the regex evidence of the ch14 mapping follows the new line.
- **Cross model `cycle_delay_drive@1`:** `generators/interaction_cycledrive.py`, `tools/qualify_cycledrive.py` and `tools/test_interaction_cycledrive.py`; 31 cases in `tests/gen/ch14/` from 240 legal rows. The expectations follow §14.11, §14.16 and §14.16.2. kirimasim, Verilator 5.054 and the audited simulator count `##1` or `##(k)` on the right side of a drive executed between events from the execution time, while §14.16 has the drive act as if executed at the next event; the 60 rows that depend on this accept both readings (`$strobe` once both have matured). kirimasim and Verilator 5.054 (seeds 1 and 73) match all 240 rows. [Design](docs/interaction-verification.en.md#cycle-delay-drive)
- **Document review:** the README progress diagram now shows the Nightly of December 6 (22,827 tests per simulator) and 100.00% / 91.71% requirement coverage; the formal test count is 272; the Nightly guide, the chapter matrix guide, the FAQ and the method guides carry the current figures; the two older handoffs point here. The slang reference ran again at kirimasim's pin `1340a98f` ([record](coverage/slang/slang-1340a98f-20261206.json), [summary](docs/slang-reference.en.md#results-of-2026-12-06)); its new findings are not triaged.

Earlier work is in the [history](docs/history.md) and in the Git history of this file.

## Next steps

1. **Check the next Nightly.** It is the first with the cycle delay model (31 new cross tests), the runner change and the two test fixes. kirimasim's Nightly build should pass the 31 cases and report the 15 negative timing tests as unsupported. The audited simulator is expected to fail four of the 31 cases (#4138, #4139) and the #4137 test; recheck whether the randomization cross case still times out.
2. **Check the next kirimasim `main`.**
   - Build it in a separate directory and run the full suite and the cross selection, as on December 6.
   - Check kirimasim #190 to #196, #200 and #201 with the tests listed in each issue, and #149, #186, #188, #132 and #147 when they are fixed.
   - Rerun the probes of the four items left in the [waiting list](docs/cross-verification-followup.en.md#models-waiting-for-kirimasim).
3. **Keep adding regression tests.** Choose an under-tested boundary and a matching normal control. The December 2 tests varied two axes.
   - **Where the variable is declared:** package, $unit, class (static and instance), interface, program
   - **What kind of value it holds:** queue, dynamic array, associative array, structure, string, real

## Open decisions

- **#130:** waits for kirimasim P13 M2 and M4. On December 5 the 13 waveform tests gave 12/13 on kirimasim `402f217b` (#147), 13/13 on the audited simulator and 8/13 on Icarus 13.0. [Waveform results](docs/wave-tests-20261201.md#results-2026-12-05)
- **Draft slang issue:** a subnormal real literal gets a wrong warning, and an internal error in a Debug build. It is on hold until the user's open slang issue (#2159) and the queued streaming issue are handled.

## Procedure and cautions

- **Adding a test:**
  1. Write the test, its metadata and its `.expected`, and pass `tools/lint_metadata.py`. The first clause of `:lrm:` must belong to the test's chapter, and `:lrm:` must list every clause the test is mapped to.
  2. Run each runner with `--json` and save the results as `coverage/results/<topic>-<date>-<simulator>.json`: kirimasim, Icarus 13.0, Verilator 5.054 (seeds 1 and 73, with `--all`) and Ghost (with the private runtime profile). Without `--all`, the Verilator runner counts only tests that list `verilator@5.052`.
  3. Map the test to requirements in `coverage/behaviors.json`. The evidence must include a line of the test's `.sv`. A requirement with `check_groups` can take the test only inside a group.
  4. Add the translations: test descriptions go into `tools/doc_locales/ja.json`, observations into `tools/doc_locales/en.json`.
  5. Run every `--update` listed in the README, then `tools/documentation_languages.py --record` and `--check`. Pass the unit tests (about 10 minutes), then commit and push.
- **Do not touch the tree during unit tests:** do not edit `coverage/` or `tests/`, or run `git stash`, while the unit tests read them.
- **Let one Check finish before stacking pushes:** a push cancels the long jobs (icarus, readme) of the previous Check, so let one complete Check finish first.
- **Rerun the evidence after changing a runner:** a new runner hash makes the saved run records stale, and the `readme` job fails. On the evening of December 3, the 4,519 cross tests and the dedicated checker records were rerun on kirimasim and Ghost for this reason.
- **A package cannot refer to $unit:** a package shall not refer to items of the compilation-unit scope (§26.3). Declare structure types inside the package.
- **Waveform tests:** `tools/run_wave.py` needs pywellen. Keep its records in `coverage/wave/`; waveform tests are not mapped to requirements.
- **Changing a cross model:** work in this order:
  1. Fix the generator and run `generators/generate.py`.
  2. Record the oracles from the Icarus and Verilator results with `generators/record_oracles.py`.
  3. Run `tools/interaction_coverage.py --update`.
  4. Run the independent check with `tools/qualify_<model>.py --kirimasim BIN --output ...`.
  5. Run every legal row once.
  6. Run the whole selection on kirimasim once (under a minute with `-j 8`).
- **Private information:** never put Ghost's name, runtime profile or raw logs in public files. Refer to private issues by number only.
- **Rule for illegal tests:** the `file:line:` condition of illegal tests and the exit code of the kirimasim runner stay as they are.
- **kirimasim builds:** the local release build of kirimasim may come from a work branch. Build main in a separate directory for issues and full runs.

## Local materials

These are outside the repository or ignored by Git.

- `out/kirimasim-683c3126-20261206/` holds the December 6 runs on kirimasim `683c3126d60d`: `full.json` (the full run before the runner change), `new-fails.txt` and `TRIAGE.md` (the triage of the 27 tests). Its binary is `../kirimasim-tests-work/kirimasim-main-683c3126-20261206/build/release/src/driver/kirimasim`.
- `out/kirimasim-c738e43d-20261205/` holds the December 5 runs on kirimasim `c738e43d910d`.
  - `full.json`, `interactions.json`: the full run and the 4,519-case cross run before the new models
  - `TRIAGE.md`: the triage of the 29 tests that changed from unsupported to fail
  - `models/`: the runs of the two assertion models and `pipeline.sh`, which reran them after the selection changed
- `../kirimasim-tests-work/kirimasim-main-c738e43d-20261205/build/release/src/driver/kirimasim` is the binary of the December 5 runs, and `../kirimasim-tests-work/slang-1340a98f-20261205/bin/slang` the slang driver at kirimasim's pin.
- `out/issue-continuation-20261204/` holds the December 4 runs.
  - `kirimasim-d9d-full.json`: the full run on kirimasim `d9d771544d55`
  - `ghost-latest-full.json`: the full run on the audited simulator (private)
  - `icarus-final-suite.log`: the full run on Icarus 13.0
  - `candidate-negative-profile.json`: the profile with the negative timing arguments (private). This is what the `GHOST_PROFILE` secret holds since December 4. Changing the secret needs the owner's approval.
  - `surfer-headless/`: the WCP check with Surfer 0.7.0
- `out/ghost-differ59-20261204/`: reruns, controls and minimal reproducers for the 59 Differ results (private)
- `../kirimasim-tests-work/kirimasim-main-d9d77154-20261204/build/release/src/driver/kirimasim` is the binary used for the December 4 full run. For a rerun on a new build, record `kirimasim --version` and save the results separately.
- The three worktrees `dumpvars-vif-125-126-20261204`, `finish-diagnostic-123-20261204` and `portable-oracles-97-104-20261204` in `../kirimasim-tests-work/` are already in `main` (the last one folded into `3954447b3`). They can be removed.
- `out/codex-suite-continuation-20261202/unit-shards.json` lists the modules for running the unit tests with external tools in eight shards. Use a Python environment with pywellen and set `GHOST_SIMULATOR`, `GHOST_INCLUDE`, `SVDPI_INCLUDE`, `VPI_INCLUDE`, `SLANG_EXECUTABLE`, `IVERILOG_BIN`, `KIRIMASIM_EXECUTABLE`, and `LIBFST_SRC` for the local setup.
- `../kirimasim-tests-work/tools-20261202/`: helper scripts
  - `missing_translations.py`: lists missing translations
  - `add_translation.py`: adds translations to a dictionary
  - `all_rows.py`: runs every legal row of a cross model (`-j` sets the jobs of each runner, 8 by default)
- `../kirimasim-tests-work/slang-issue-subnormal-20261201/`: the draft slang issue and its patch

An example command that reruns a few tests on Ghost. Replace the paths with local ones.

```sh
python3 tools/run_ghost.py --simulator /path/to/simulator \
  --include /path/to/simulator/include --profile /path/to/profile.json -j 4 \
  --json out/ghost-recheck.json \
  tests/ch25/test_interface_variable_methods_through_instance_names_and_ports.sv \
  tests/ch8/test_class_property_queue_initializers_keep_element_types.sv
```
