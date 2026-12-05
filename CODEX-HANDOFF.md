# Codex handoff

[English](CODEX-HANDOFF.md) / [日本語](CODEX-HANDOFF.ja.md)

## Resume work

Open the repository root in Codex and resume from “Next steps” in `CODEX-HANDOFF.md`.

- The base on December 5 is the commit that adds the cross models for concurrent assertions and assertion control. Check the current commit with `git status --short --branch` and `git log -1 --oneline` before starting. Keep the untracked `coverage.dat` out of commits.
- The standing plan is to keep adding regression tests that aim at specification boundaries and combinations, each with a normal control. Report reproducible simulator defects to the simulator's tracker, and test, expectation or runner problems to kirimasim-tests. [Previous handoff](CLAUDE-HANDOFF.md)

## Current state

- The suite contains 23,099 tests, 15,258 of them generated. Tests cover all 12,332 IEEE 1800-2023 requirements (100.00%) by design. Recorded runs confirm 11,310 requirements (91.71%), of which public tools reproduce 6,460 (52.38%). [README](README.md) and [requirement coverage](docs/behavior-coverage-summary.en.md)
- Open suite issues:
  - #130 waits for kirimasim's Surfer integration (P13 M2 and M4).
  - #131 asks whether to report to Surfer that three names in its WCP greeting are not accepted by its own parser.
  - #132 to #134 were decided by the owner on December 5 (the recommended options) and closed; see the work done below.
- kirimasim `c738e43d910d` (main, 0.4.1, built with Z3) ran the 22,793 fixed simulation tests of `473402c9d`: 18,631 pass, 3,948 unsupported, 213 fail and one known difference. No test went from pass to fail. [Cross record](docs/cross-verification-followup.en.md#assertion-models-20261205)
- The cross selection now has 114 models and 4,552 cases. On `c738e43d910d` it records 4,306 pass, 238 unsupported and 8 fail.
  - The eight failures are four config resets (kirimasim #188) and four implicit instances of parameterized programs (kirimasim #132).
  - The 15 distribution cases (#180, #187), the 18 associative-array query cases (#151) and the eight calls through a virtual interface (#149) now pass. #149 is still open on GitHub.
- On `c738e43d910d`, 29 fixed tests changed from unsupported to fail:
  - nine kirimasim bugs, filed as kirimasim #190 to #194: sequence matches that end on the same tick are merged; a local variable does not flow out of `.triggered`; transition bins are not pruned by ignored and illegal transitions; `illegal_bins` with `default sequence` reports nothing; action controls affect attempts already executing.
  - 14 illegal tests that slang (and so kirimasim) accepts, recorded as kirimasim #195 with “(slang)”.
  - five tests suspected on the test side (#132, #133) and one contested reading (#134).
- Other kirimasim issues to keep in view: #186 (`always_comb` and `always_latch` accept virtual-interface components), #147 (escaped names in FST) and #196 (an evaluated x or z bin value, from #134) are open.
- The audited simulator (private build `932d5087f19e` in Nightly) passed 22,763 of 22,793 tests, with 27 unsupported and 3 fail: the VCD range test (private issue #4131) and the two recorded interpretation differences in the VPI structure of programs. Locally it matches 62 of the 63 new or changed cross cases. It reports `$countbits` in a concurrent assertion as unsupported and prints `fail` for `test_gen_cross_assertquery_countzero_two_concurrent_clocked_settled`; this was filed as private issue #4134.
- All 1,929 unit tests pass locally; 89 of them were skipped because the external simulators were not configured for that run. Icarus Verilog 13.0 matched all 10,574 compared tests in the last Check; 10,569 tests list `iverilog@13.0` now that the assertion model selection changed.
- Both Nightlies of December 5 on `473402c9d` (the manual [47454250154](https://github.com/kurochan001/kirimasim-tests/actions/runs/47454250154) and the scheduled [47464320001](https://github.com/kurochan001/kirimasim-tests/actions/runs/47464320001)) passed every job. In the manual run, Verilator master (`v5.054-531-gd246a9d5`) newly accepts the illegal `ch6/test_illegal_parameter_from_specparam`; this is recorded in the [differences](docs/simulator-differences.md#verilator-development-specparam-20261205) and not reported.

## Work done on 2026-12-05

- **The December 5 Nightly (item 1 of the previous steps):** all 19 negative timing tests passed on the audited simulator with the profile updated on December 4, and the SDF configuration file test passed. The 18 library map tests and the two separate compilation tests stay unsupported in the generic runner by design, so the Nightly cannot judge the fixes for private issues #4126 and #4128.
- **#129 (`2d59b9de8`):** the four requirements that lost their tests were mapped again.
- **#110 (`473402c9d`):** closed after the waveform tests were rechecked; the WCP part moved to #130 and the question about Surfer's command names to #131.
- **kirimasim `c738e43d910d` (item 3 of the previous steps):** built from a fresh clone in `../kirimasim-tests-work/kirimasim-main-c738e43d-20261205`, with slang at kirimasim's pin `1340a98f4` in `../kirimasim-tests-work/slang-1340a98f-20261205`. The full suite and the cross selection ran, the 29 new failures were triaged, and kirimasim #190 to #195 and kirimasim-tests #132 to #134 were filed.
- **Two cross models:** the waiting-list probes for assertion control and concurrent assertions now run on kirimasim, so `assertion_vector_query@2` adds concurrent assertions (510 legal rows, 32 cases) and the new `assertion_control@1` crosses Off, Kill, FailOff, PassOff and Lock with their forms, selections and four kinds of assertion (1,984 legal rows, 31 cases). Both independent checks match every row. Every legal row ran once: kirimasim matches all but the 24 concurrent rows with `$countones` and `$countbits`. Verilator 5.054 does not flush queued deferred reports on Kill and applies a levels-1 control to a child instance; both are recorded in the [differences](docs/simulator-differences.md#assertion-control-differences). [Design](docs/interaction-verification.en.md#assertion-control)
- **#132 to #134 (the owner chose the recommended options):**
  - #133: the error regex of `test_concurrent_assertion_names_and_control` accepts `error` and `file:59:` on one line in either order, and `test_default_sequence_catches_first_unmatched_transition` checks only that an error is reported (§20.10, §19.5.6).
  - #134: `test_coverpoint_distinguishes_literal_unknowns_from_evaluated_unknowns` keeps its expected output. A value written with x or z in the bin definition follows §19.5.4 (`===`), and a value that only evaluates to x or z follows §19.5.7 b) 3) (warning, dropped); the evaluated value now gets its x from `4'd1 / 4'd0`, so its text contains no x. The issue cited §19.5.1 by mistake; the rule is in §19.5.4.
  - #132: the four end-of-trace ch16 tests require that an evaluation still running at the end of the run executes no action statement (§16.12.21, §16.14.1 to §16.14.3, Annex F.5.3.2); the fourth was renamed `test_cover_property_negated_explicit_strong_runs_no_pass_at_end_of_trace`. A finite run cannot show the default strength of §16.12.2, so that requirement lost its three witnesses (design coverage 99.99%) and the tests now witness the action rules of §16.14.1 to §16.14.3.
  - kirimasim `c738e43d910d` now passes five of the seven tests (it still lacks the error of #193 and the §19.5.7 b) 3) warning); the audited simulator fails the four #132 tests, because it runs the action statements at the end of the run. The runs are saved as `coverage/results/issues-132-134-20261205-*.json`, together with the three tests that share their check groups.
- **Private issues #4134 and #4135, and a ch9 regression test:** #4134 is the `$countbits` case above. While checking a kirimasim #194 repro, the audited simulator turned out to run the next statement of a block when an event control or `wait` is satisfied, without waiting for a controlled statement that has its own timing control, and to crash on one such form (#4135). The new test `tests/ch9/test_statement_after_event_or_wait_control_finishes_before_the_next.sv` covers the forms, with delay controls as the controls; Icarus 13.0, Verilator 5.054 and kirimasim `c738e43d910d` pass it.

- **Follow-ups of #132 and #134 (requested by the owner):**
  - kirimasim #196: a bin value that only evaluates to x or z (`4'b1000 | UNKNOWN_BIT`) is kept as `1x00` and matched with `===`, without the warning of §19.5.7 b) 3).
  - Private issue #4136: after `$finish`, the audited simulator runs the fail statements of strong assertions and assumptions and the pass statement of a negated cover whose evaluation is still running. The issue explains how this differs from the closed #723, which was about a bounded delay that runs out during the run.
  - Three formal cases, `f531_implicit_assert`, `f531_implicit_assume` and `f531_implicit_cover` in `tools/sva_reference/formal_cases.py`, evaluate `a ##[1:$] b` without `strong` or `weak` on all 64 words of three ticks. A word with `a` and no `b` is a hold (`3f`) for assert and assume and pending (`4f`) for a cover attempt. SymbiYosys 0.68 passes BMC and cover for all three, and a cover reference changed to `3f` fails BMC. The tests `tests/ch16/test_formal_f531_implicit_*.sv` map §16.12.2 again as one check group, so design coverage is back to 100.00% (12,332/12,332) and execution coverage to 91.71% (11,310/12,332). The result is saved as `coverage/results/implicit-strength-20261205-sby.json`.

Earlier work is in the [history](docs/history.md) and in the Git history of this file.

## Next steps

1. **Check the next Nightly.** It is the first with the two assertion models (63 new or changed cross tests). kirimasim's Nightly build should match them as `c738e43d910d` does, except for the two concurrent `$countones` and `$countbits` cases that kirimasim reports as not implemented. The audited simulator is expected to fail the `$countbits` case above (#4134), the new ch9 test (#4135) and the four #132 tests (#4136); kirimasim should newly pass five of the #132 to #134 tests.
2. **Check the next kirimasim `main`.**
   - Build it in a separate directory and run the full suite and the cross selection, as on December 5.
   - Check kirimasim #190 to #196 with the tests listed in each issue, and #149, #186, #188, #132 and #147 when they are fixed.
   - Rerun the probes of the five items left in the [waiting list](docs/cross-verification-followup.en.md#models-waiting-for-kirimasim).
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
