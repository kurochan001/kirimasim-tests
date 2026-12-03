# Codex handoff

[English](CODEX-HANDOFF.md) / [日本語](CODEX-HANDOFF.ja.md)

## Resume work

Open the repository root in Codex and resume from “Next steps” in `CODEX-HANDOFF.md`.

- The last verified code and test commit on December 3 was `0612af826`. All four Check jobs passed. Check the current commit with `git status --short --branch` and `git log -1 --oneline` before starting. Keep the untracked `coverage.dat` out of commits. [Check](https://github.com/kurochan001/kirimasim-tests/actions/runs/47109774398)
- The standing plan is to keep adding regression tests that aim at specification boundaries and combinations, each with a normal control. Report reproducible simulator defects to the simulator's tracker, and test, expectation or runner problems to kirimasim-tests. [Previous handoff](CLAUDE-HANDOFF.md)

## Current state

- The suite contains 23,066 tests. Tests cover all 12,332 IEEE 1800-2023 requirements by design, and recorded runs confirm 11,285 requirements (91.51%). [README](README.md) and [requirement coverage](docs/behavior-coverage-summary.en.md)
- Before the December 3 test fixes, kirimasim `main` (`27b94932bf48`) ran all 22,797 fixed simulation tests, with 18,026 pass, 4,507 unsupported, and 264 fail. Every test kept its verdict from the December 2 local run (`d40251c0b3d3`) and Nightly (`5ff8a0ed5f29`). The total includes 4,519 selected cross tests, with 4,047 pass, 411 unsupported, and 61 fail. See [Local materials](#local-materials) for the run records.
- Two new kirimasim bug issues are open. Calling blocking typed mailbox methods from a task triggers an internal error, and 27 related cross tests fail. For associative arrays with integer keys, `$right`, `$low`, and `$high` return incorrect bounds in 18 cross tests and one standalone test. Both issues contain minimal reproducers. [Mailbox #150](https://github.com/kurochan001/kirimasim/issues/150) and [associative arrays #151](https://github.com/kurochan001/kirimasim/issues/151)
- The virtual interface write bug also reproduces in eight cross tests and one standalone test on that build. Four implicit program instantiation cases and four config cases in the cross tests trace to slang. The FST issue for escaped names remains open. [Virtual interface #149](https://github.com/kurochan001/kirimasim/issues/149), [program #132](https://github.com/kurochan001/kirimasim/issues/132), [config triage](docs/cross-verification-followup.en.md#triage-of-the-eleven-failures), and [FST #147](https://github.com/kurochan001/kirimasim/issues/147)
- The December 2 morning run on the audited simulator had 104 failures that were individually triaged. A later build passed all ten tests related to private issues #4093 to #4098. Follow-up issues #4099 to #4109 are all closed. The latest December 3 local build passed the twelve corresponding tests, using the dedicated checker for #4105 and the corrected warning check for #4106. [Tests to rerun](#next-steps)
- Every job in the December 3 JST Nightly passed on suite `240091193`. The `$finish(2)` test for #106 matched on the audited simulator, and the Verilator job took about 185 minutes. The VPI and coverpoint tests failed in that Nightly. Both match locally with the December 3 test corrections. [Nightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/46917455636) and [history](docs/history.md#2026-12-03)
- Triage of the 264 failures produced 26 kirimasim reports for simulator defects and pinned slang behavior. All 49 test or invocation issues map to nine existing suite issues and the eight new suite issues #113 through #120. The local directory `out/kirimasim-triage-20261203/` contains the per-test evidence. [kirimasim #152](https://github.com/kurochan001/kirimasim/issues/152) through [#177](https://github.com/kurochan001/kirimasim/issues/177)
- The fixes for suite issues #113 through #120 bring the full kirimasim `27b94932bf48` rerun to 18,045 pass, 4,509 unsupported, and 243 fail. Of the 21 affected tests, 19 pass and two now report unsupported features. All 21 match on the audited simulator. Run records are in `out/test-issue-fixes-20261203/`. [#113](https://github.com/kurochan001/kirimasim-tests/issues/113) through [#120](https://github.com/kurochan001/kirimasim-tests/issues/120)
- With the Ghost runner fixes, the full run plus a rerun of the 17 inputs changed by the preceding checkpoint gives 22,727 pass, 20 unsupported, and 50 fail. The two stacktrace cases pass, and the 20 library cases report their setup requirements. [Run evidence](coverage/results/ghost-runner-revalidation-20261203.json) and [rerun of the 17 changed inputs](coverage/results/ghost-runner-rebased-inputs-20261203.json)
- The kirimasim runner now compares the same stacktrace observations and checks the ordered frames. On `27b94932bf48`, the two stacktrace tests were the only verdicts that changed in the 22,797-test rerun. It recorded 18,047 pass, 4,509 unsupported, and 241 fail. [#96](https://github.com/kurochan001/kirimasim-tests/issues/96) · [Run evidence](coverage/results/kirimasim-stacktrace-revalidation-20261203.json)
- The Ghost runner records four fixtures' dedicated setup and the Icarus-specific `$simtime` fixture as unsupported. The interactive Icarus cases, the keyword checker, and all four Slang include controls matched. The Icarus extension fixture also matched. [#93](https://github.com/kurochan001/kirimasim-tests/issues/93), [#94](https://github.com/kurochan001/kirimasim-tests/issues/94), [#100](https://github.com/kurochan001/kirimasim-tests/issues/100) · [Ghost run evidence](coverage/results/ghost-specialized-setup-20261203.json)
- On kirimasim `e8812898f6c5` without Z3, 44 legal runs that require the solver now report unsupported. The illegal solve-parentheses fixture still fails. The full run gave 18,097 pass, 4,438 unsupported, 261 fail and one known difference. Seven reproducible simulator defects in this build were filed separately. [Suite #121](https://github.com/kurochan001/kirimasim-tests/issues/121) · [Run evidence](coverage/results/kirimasim-solver-setup-e8812898-20261203.json) · [kirimasim #178](https://github.com/kurochan001/kirimasim/issues/178) through [#184](https://github.com/kurochan001/kirimasim/issues/184)

## Work done on the evening of 2026-12-03

- Of 91 skipped unit tests, 89 required optional tools or other local dependencies. The other two lost their test input when the requirement ledger became fully mapped. Those two checks now create an unmapped requirement in the test. Commit `0612af826` also regenerates the matching index whose update was missed after a rebase. The commit is on `main`. [kirimasim-tests #122](https://github.com/kurochan001/kirimasim-tests/issues/122)
- With external tools enabled, 1,891 of 1,908 unit tests passed, 16 failed, and one skipped. These results precede the audited simulator fixes. The skip was `test_load_cumulative_values_of_both_covergroup_types` because the first run did not write the selected database.
- The end-of-run save fix for private issue #4112 is on the audited simulator's `main`. Both the filename selection and cumulative load checks in kirimasim-tests passed on that fix. #4123, which restores cross and multi-instance coverage, subsequently landed on `main`.
- At the final check on December 3, all 14 private issues #4110 through #4123 were closed. The simulator's S495 record reports that 14 dedicated regressions and 29 relevant kirimasim-tests checks passed. On macOS arm64, 1,475 C++ unit tests passed. The broad CTest run had the same one failure and six skips before and after the fixes. The full 1,908-test rerun with the integrated build remains pending.
- The generic `$finish(2)` oracle can pass when the tool's generic exit trailer contains CPU and memory figures and the task diagnostic omits them. The test-side issue is open. [kirimasim-tests #123](https://github.com/kurochan001/kirimasim-tests/issues/123)
- kirimasim's `main` was at `9a7a8f6d` at the final check. #181, which concerns inherited randomization callbacks, is closed. The full-run counts above remain measurements of their stated earlier revisions. [kirimasim #181](https://github.com/kurochan001/kirimasim/issues/181)

## Work done on 2026-12-01 and 2026-12-02

- **Waveform read-back (#110):** `tools/run_wave.py` reads VCD and FST back with wellen. There are 13 waveform tests; the [waveform test note](docs/wave-tests-20261201.md) has a section for the results of 2026-12-02.
- **Cross model:** `program_interface_regions` got a virtual interface route (version 2, 40 cases from 640 legal rows). The full run of 4,519 cases on kirimasim main records 4,019 pass, 484 unsupported and 16 fail; the eight new failures are kirimasim#149. Seven candidates remain on the waiting list. [Follow-up record](docs/cross-verification-followup.en.md#program-interface-virtual-route-20261202)
- **Thirteen regression tests:** they check boundaries that Ghost or kirimasim got wrong. Verilator 5.054 reproduces ten of them and Icarus Verilog 13.0 one. [History](docs/history.md)
  - ch18: priority of a narrow function argument
  - ch39: scoped assertion controls
  - ch25: subroutine calls through a virtual interface; built-in methods on interface variables (three tests)
  - ch26: initializers in packages and $unit; package structures with dynamic members
  - ch8: initializers of class properties; string containers; element types of queues
  - ch6: static containers in automatic subroutines; string methods on array elements
- **Also recorded:** the differences of Verilator 5.054 and Icarus 13.0 are in [simulator-differences](docs/simulator-differences.md).
- Commit `750f6ef49` corrected four tests covering a negative clocking cycle delay, the argument to `$isunbounded`, and two DPI task calls. Commit `240091193` corrected the drive-strength setup in 34 tests and regenerated and verified the 25 selected UDP cross tests. [History](docs/history.md#2026-12-02)

## Next steps

1. **Rerun unit tests with the updated audited simulator.** Build the current private `main` and record the commit and binary. In `tools/`, set `GHOST_SIMULATOR` and run `python3 -m unittest -v test_ghost_covergroup_report` first. Then run the 1,908 tests in the eight shards listed under [Local materials](#local-materials) and compare each of the 16 earlier failures and one skip. Use a Python environment with pywellen and set `GHOST_INCLUDE`, `SVDPI_INCLUDE`, `VPI_INCLUDE`, `SLANG_EXECUTABLE`, `IVERILOG_BIN`, `KIRIMASIM_EXECUTABLE`, and `LIBFST_SRC` for the local setup.
2. **Address suite issue #123.** Compare `$finish(1)` and `$finish(2)` or isolate the task's diagnostic so a generic exit trailer cannot satisfy the resource-statistics check. The issue contains a transcript that changes the verdict by adding only a generic exit summary. [kirimasim-tests #123](https://github.com/kurochan001/kirimasim-tests/issues/123)
3. **Check the next Nightly.** Compare the VPI, coverpoint and #113 through #120 results with the local rerun. Check the two stacktrace verdicts on Ghost and kirimasim and the 20 library setup verdicts on Ghost.
4. **Recheck the earlier audited simulator regressions.** The December 3 local run passed the following tests for private issues #4099 to #4109.
   - #4099: `ch26/test_package_variable_initializers_of_containers_and_structures`
   - #4100: `ch8/test_class_property_initializers_of_containers_and_structures`
   - #4101: `ch6/test_static_locals_of_automatic_functions_keep_containers_between_calls`
   - #4102: `ch25/test_interface_variable_methods_through_instance_names_and_ports`, `ch25/test_interface_subroutines_change_and_query_interface_queues`, `ch25/test_interface_variable_array_and_string_methods`
   - #4103: `ch26/test_package_structures_with_dynamic_members_take_their_initializers`
   - #4104: `ch8/test_class_property_string_containers_hold_full_strings`, `ch8/test_class_property_queue_initializers_keep_element_types`
   - #4105: run `ch20/test_stacktrace_resumed_task_context` with `tools/run_stacktrace.py`.
   - #4106: `ch19/test_coverpoint_distinguishes_literal_unknowns_from_evaluated_unknowns`
   - #4107: `gen/ch24/test_gen_cross_progif_module_virtual_direct_blocking_comb_module`
   - #4108: `ch25/test_interface_subroutines_change_and_query_interface_queues`
   - #4109: `ch25/test_interface_variable_array_and_string_methods`
5. **Verify kirimasim fixes.** Start with the minimal reproducer and related tests for #181 on the current `main`. For #150 and #151, run their minimal reproducers and then `tests/gen/ch15/test_gen_cross_mailbox_*.sv`, `tests/gen/ch20/test_gen_cross_assocquery_*.sv`, and `tests/ch20/test_associative_array_query_functions.sv`. Verify #149 with the eight `program_interface_regions` cases and `ch25/test_virtual_interface_subroutine_calls_reach_the_assigned_instance`. Use the waveform runner for #147. New builds can also rerun the probes. [Waiting list](docs/cross-verification-followup.en.md#models-waiting-for-kirimasim)
6. **Triage the remaining test-side work.** When adding regressions, choose an under-tested boundary and a matching normal control. The December 2 tests varied two axes.
   - **Where the variable is declared:** package, $unit, class (static and instance), interface, program
   - **What kind of value it holds:** queue, dynamic array, associative array, structure, string, real

## Open decisions

- Open suite issues are #97–#99, #101–#104, #110, and #123. #98, #99 and #102 concern required diagnostics for illegal tests. #110 tracks the follow-up waveform work for P13 M2 and M4. [Waveform results](docs/wave-tests-20261201.md#results-2026-12-03)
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

- `out/skip-followup-20261203/configured-summary.json` records the 1,908 unit test outcomes before the simulator fixes. The `configured-shard-*.log` files beside it are private. Use `out/codex-suite-continuation-20261202/unit-shards.json` for the eight module lists.
- The private repository's `docs/bug_sessions/S494.md` and `S495.md` record the database repair and the verification of all 14 related fixes.
- `out/nightly-followup-20261203/` contains the December 3 Nightly artifacts, the full kirimasim `27b94932bf48` run, the FST rerun, and local verification.
- `out/kirimasim-failures-d40251c0-20261202/` contains the December 2 `full.json` and `full.log`, plus `mailbox_task.sv` for #150 and `assoc_right.sv` for #151.
- `../kirimasim-tests-work/kirimasim-main-27b94932-20261203/build/release/src/driver/kirimasim` is the binary used for the December 3 full run. For a rerun on a new build, record `kirimasim --version` and save the results separately.
- `out/ghost-full-20261202/` and `out/ghost-bug-triage-20261202/` contain the audited simulator's full runs and reproductions (private).
- `out/kirimasim-full-20261202/` holds the earlier run from `7881392117fa`, and `../kirimasim-tests-work/kirimasim-main-20261202/` is the corresponding build.
- `../kirimasim-tests-work/ghost-triage-20261202/TRIAGE.md`: the verdict and reproduction of each of the 104 failures (private)
- `../kirimasim-tests-work/tools-20261202/`: helper scripts
  - `missing_translations.py`: lists missing translations
  - `add_translation.py`: adds translations to a dictionary
  - `all_rows.py`: runs every legal row of a cross model
- `../kirimasim-tests-work/new-tests-20261202/`: drafts of today's tests
- `../kirimasim-tests-work/slang-issue-subnormal-20261201/`: the draft slang issue and its patch

An example command that reruns a few tests on Ghost. Replace the paths with local ones.

```sh
python3 tools/run_ghost.py --simulator /path/to/simulator \
  --include /path/to/simulator/include --profile /path/to/profile.json -j 4 \
  --json out/ghost-recheck.json \
  tests/ch25/test_interface_variable_methods_through_instance_names_and_ports.sv \
  tests/ch8/test_class_property_queue_initializers_keep_element_types.sv
```
