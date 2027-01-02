# Codex handoff

[English](CODEX-HANDOFF.md) / [日本語](CODEX-HANDOFF.ja.md)

## Current work · 2026-12-30

Resume from [the README](README.md), the [runner and contributor reference](docs/suite-reference.md) and the [December 30 history](docs/history.md#2026-12-30). Earlier handoffs describe past runs and follow-up lists. The [owner’s rules](#rules-of-the-owner) still apply.

- The suite has 23,224 tests. With the December 30 reruns and Nightly evidence and the [tests corrected on January 2, 2027](docs/history.md#2027-01-02), the [coverage summary](docs/behavior-coverage-summary.en.md) records passes for 11,173 of 12,332 requirements. Icarus Verilog, Verilator or SymbiYosys confirmed 6,810 of them.
- The [chapter matrix](docs/chapter-cross-matrix.en.md#execution-policy) uses the full selection from kirimasim `b6266ce0efea`. All 4,583 selected cases passed. Check the suite revision on the [results branch](https://github.com/kurochan001/kirimasim-tests/tree/results) before comparing full runs.
- Exclude results of uncertain provenance from storage, coverage and publication. Revisit earlier comparisons using the standard and independent controls.
- [#130](https://github.com/kurochan001/kirimasim-tests/issues/130) tracks WCP and CDSP integration. [#131](https://github.com/kurochan001/kirimasim-tests/issues/131) needs owner review before any Surfer report. Keep [#137](https://github.com/kurochan001/kirimasim-tests/issues/137) open for future clarification. No external inquiry has been authorized.

## December 12–13, 2026 — Xezim, the kirimasim setup gate and negative timing checks

Claude Code worked on main from `875355f57` to `ddb90754d`, followed by this handoff. Every commit is pushed, and every Check from `9732ccaf4` on succeeded. The December 11 work on #135 and #136 was not continued; the next steps of that section still apply.

### Done

- **Xezim** (`ec1a98d14`): [Xezim](https://github.com/aionhw/xezim), an open-source simulator written in Rust with its own front end, is now a comparison simulator (`tools/run_xezim.py`). Like Lyra, it counts for requirement coverage and the cross tests, and the Nightly builds its latest `main` on every run. Nothing is filed upstream for Xezim.
- **Progress chart** (`9732ccaf4`): each simulator's row shows its version, commit and results time, with rules between the rows. `d7299b087` says that `--results` of the review tools is the `latest/` directory itself.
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

### Next steps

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

## December 11, 2026 — program/interface VPI follow-up

The owner approved implementing [#135](https://github.com/kurochan001/kirimasim-tests/issues/135) and [#136](https://github.com/kurochan001/kirimasim-tests/issues/136), and explicitly deferred the external standards submission in [#137](https://github.com/kurochan001/kirimasim-tests/issues/137). Keep #137 open as a future task; do not contact IEEE/Accellera or submit a Mantis issue without a new instruction. The implementation is [`7850faa3`](https://github.com/kurochan001/kirimasim-tests/commit/7850faa37f7562281d2752f1292a1e0cf730fb5a), pushed to main. [Check](https://github.com/kurochan001/kirimasim-tests/actions/runs/48734891334) was running when this handoff was written. No real simulator run of the new probes or new Nightly has been confirmed here.

### Implemented

- Retain the two original scalar/array diagram fixtures and expectations unchanged. Their unresolved ledger entries now explicitly designate interpretation-only scoring and independent companion probes. D means the exact diagram-oriented observation; O means the exact actual-owner-oriented observation. Neither is a normative pass. Incorrect data or ownership, a crash, timeout, or other unexpected output remains an error. Do not treat an unavailable capability as success.
- Add [`tests/ch37/program_vpi/scalar.sv`](tests/ch37/program_vpi/scalar.sv), [`array.sv`](tests/ch37/program_vpi/array.sv), their expected outputs and [shared C probe](tests/ch37/program_vpi/probe.c). They independently check named program Port and IODecl relations, interface-port type, LowConn/Expr → RefObj → Actual, canonical object identity with `vpi_compare_objects`, shared vs distinct actuals, physical module ownership, and indexed array elements. HDL values distinguish the actual and decoy; observe before the program's final initial process finishes. The existing illegal direct-instantiation and ownership tests are unchanged.
- [`tools/program_vpi_scope.py`](tools/program_vpi_scope.py), `results_history.py`, and `suite_progress.py` add the applicable normative test-count metric to both report languages and README SVGs. Preserve historical primary counts/denominators. The new denominator excludes just the designated interpretation-only tests and the explicitly documented Icarus-only `$simtime()` case on other tools, and includes the two independent supplemental probes; real unsupported cases stay applicable. Missing evidence withholds the rate. This is not requirement coverage. Other interpretation entries and the four disputed §37.9 requirements are unchanged.
- The companion fixtures intentionally live outside automatic `test_*.sv` discovery and run in the dedicated Nightly checker: no generated catalog churn, no change to existing generic runner hashes, and no unreviewed requirement mappings. The ordinary inventory remains 23,130. Promote these fixtures into automatic discovery only with the owner's intended inventory policy and all required regenerated reports/fingerprints. Do not certify an unexecuted witness.

### Next steps (required before closing #135 / #136)

1. Inspect the current main commit and the newest Check run. Run `python3 -m unittest discover -s tools -p 'test_program_vpi_scope.py' -v` and the full Check suite. Validate the VPI selectors against the public IEEE 1800-2023 definitions; do not assume tool-specific behavior is normative.
3. Run/inspect the next complete Nightly: check the per-simulator receipts, D/O/error/unsupported/missing counts, independent normative checks, historical counts and the new bilingual normative rate. Confirm both SVGs are valid and readable, missing rows remain missing, and the old history was not rewritten. For each supported simulator, compare the actual failed-check names and run the relevant negative controls (shared/decoy and array elements). Do not merge across builds or reuse an old receipt.
4. Review exact requirement IDs for the new normative probes before mapping them; the four disputed §37.9 obligations remain unresolved. Record targeted real-run evidence and the CI/Nightly links in #135/#136, then close only when their acceptance criteria are met. Report a simulator-side bug only after reproducing a normative violation with a fixed build, not for an empty program-side collection alone. Commercial-tool comparisons are optional and unmeasured here.

The prior December 6 handoff below is retained as historical context.

## Resume work

Open the repository root in Codex and resume from “Next steps” in `CODEX-HANDOFF.md`.

- The base on December 6 is the commit that adds the cross model for cycle delays and synchronous drives, reports negative timing tests as unsupported in the kirimasim runner and fixes two tests. Check the current commit with `git status --short --branch` and `git log -1 --oneline` before starting. Keep the untracked `coverage.dat` out of commits.
- The standing plan is to keep adding regression tests that aim at specification boundaries and combinations, each with a normal control. Report reproducible simulator defects to the simulator's tracker, and test, expectation or runner problems to kirimasim-tests. [Previous handoff](CLAUDE-HANDOFF.md)

## Current state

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
- All 1,942 unit tests pass locally; 89 of them were skipped because the external simulators were not configured for that run. `tools/test_nightly_diagnostics.py` now expects the negative cycle delay error on line 28 and also checks the new wording. Icarus Verilog 13.0 matched all 10,574 compared tests in the last Check; the 31 new cross cases list only `verilator@5.054`.
- The manual Nightly [47537912140](https://github.com/kurochan001/kirimasim-tests/actions/runs/47537912140) on `9bf0dd389` (December 6) passed every job.

## Work done on 2026-12-06

- **kirimasim `683c3126d60d`:** built from a fresh clone in `../kirimasim-tests-work/kirimasim-main-683c3126-20261206` (slang pin `1340a98f4` unchanged). The full suite and the cross selection ran, and the 27 tests that changed from unsupported to fail were triaged in `out/kirimasim-683c3126-20261206/TRIAGE.md`. The owner approved all four proposals: file kirimasim #200 and #201, gate negative timing tests in the runner, fix the two tests with the recommended options, and add the cycle delay model.
- **Runner:** `tools/run_kirimasim.py` returns unsupported for a test with `:negative_timing: enabled` before running it (unit test in `tools/test_runner_selection.py`). Because the runner hash changed, the 7,179 tests mapped to requirements that the runner selects ran again: [`kirimasim-mapped-witnesses-683c3126-20261206.json`](coverage/results/kirimasim-mapped-witnesses-683c3126-20261206.json) (5,441 pass, 1,587 unsupported, 150 fail, one known). Against the run before the change, only the 14 mapped negative timing tests (fail to unsupported) and the two fixed tests (fail to pass) differ. The cross selection ran again as well.
- **Document review:** the README progress diagram now shows the Nightly of December 6 (22,827 tests per simulator) and 100.00% / 91.71% requirement coverage; the formal test count is 272; the Nightly guide, the chapter matrix guide, the FAQ and the method guides carry the current figures; the two older handoffs point here. The slang reference ran again at kirimasim's pin `1340a98f` ([record](coverage/slang/slang-1340a98f-20261206.json), [summary](docs/slang-reference.en.md#results-of-2026-12-06)); its new findings are not triaged.

Earlier work is in the [history](docs/history.md) and in the Git history of this file.

## Next steps

2. **Check the next kirimasim `main`.**
   - Build it in a separate directory and run the full suite and the cross selection, as on December 6.
   - Check kirimasim #190 to #196, #200 and #201 with the tests listed in each issue, and #149, #186, #188, #132 and #147 when they are fixed.
   - Rerun the probes of the four items left in the [waiting list](docs/cross-verification-followup.en.md#models-waiting-for-kirimasim).
3. **Keep adding regression tests.** Choose an under-tested boundary and a matching normal control. The December 2 tests varied two axes.
   - **Where the variable is declared:** package, $unit, class (static and instance), interface, program
   - **What kind of value it holds:** queue, dynamic array, associative array, structure, string, real

## Open decisions

- **Draft slang issue:** a subnormal real literal gets a wrong warning, and an internal error in a Debug build. It is on hold until the user's open slang issue (#2159) and the queued streaming issue are handled.

## Procedure and cautions

- **Do not touch the tree during unit tests:** do not edit `coverage/` or `tests/`, or run `git stash`, while the unit tests read them.
- **Let one Check finish before stacking pushes:** a push cancels the long jobs (icarus, readme) of the previous Check, so let one complete Check finish first.
- **A package cannot refer to $unit:** a package shall not refer to items of the compilation-unit scope (§26.3). Declare structure types inside the package.
- **Waveform tests:** `tools/run_wave.py` needs pywellen. Keep its records in `coverage/wave/`; waveform tests are not mapped to requirements.
- **Changing a cross model:** work in this order:
  1. Fix the generator and run `generators/generate.py`.
  2. Record the oracles from the Icarus and Verilator results with `generators/record_oracles.py`.
  3. Run `tools/interaction_coverage.py --update`.
  4. Run the independent check with `tools/qualify_<model>.py --kirimasim BIN --output ...`.
  5. Run every legal row once.
  6. Run the whole selection on kirimasim once (under a minute with `-j 8`).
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
- `../kirimasim-tests-work/kirimasim-main-d9d77154-20261204/build/release/src/driver/kirimasim` is the binary used for the December 4 full run. For a rerun on a new build, record `kirimasim --version` and save the results separately.
- The three worktrees `dumpvars-vif-125-126-20261204`, `finish-diagnostic-123-20261204` and `portable-oracles-97-104-20261204` in `../kirimasim-tests-work/` are already in `main` (the last one folded into `3954447b3`). They can be removed.
- `../kirimasim-tests-work/tools-20261202/`: helper scripts
  - `missing_translations.py`: lists missing translations
  - `add_translation.py`: adds translations to a dictionary
  - `all_rows.py`: runs every legal row of a cross model (`-j` sets the jobs of each runner, 8 by default)
- `../kirimasim-tests-work/slang-issue-subnormal-20261201/`: the draft slang issue and its patch
