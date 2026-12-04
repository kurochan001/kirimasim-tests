# Codex handoff

[English](CODEX-HANDOFF.md) / [日本語](CODEX-HANDOFF.ja.md)

## Resume work

Open the repository root in Codex and resume from “Next steps” in `CODEX-HANDOFF.md`.

- The base on December 4 is `231f8cec4`. The Check rerun on that commit passed all four jobs. Check the current commit with `git status --short --branch` and `git log -1 --oneline` before starting. Keep the untracked `coverage.dat` out of commits. [Check](https://github.com/kurochan001/kirimasim-tests/actions/runs/47244967502)
- The standing plan is to keep adding regression tests that aim at specification boundaries and combinations, each with a normal control. Report reproducible simulator defects to the simulator's tracker, and test, expectation or runner problems to kirimasim-tests. [Previous handoff](CLAUDE-HANDOFF.md)

## Current state

- The suite contains 23,062 tests. Tests cover all 12,332 IEEE 1800-2023 requirements (100.00%) by design; the four that lost their mapping in the December 4 fixes were mapped again on December 5 (item 2 of [Next steps](#next-steps)). Recorded runs confirm 11,310 requirements (91.71%), of which public tools reproduce 6,459 (52.38%). [README](README.md) and [requirement coverage](docs/behavior-coverage-summary.en.md)
- The only open suite issue is #130. It waits for kirimasim's Surfer integration (P13 M2 and M4). #110 was closed on December 5 after its first two parts were done, and its last part moved to #130. [#130](https://github.com/kurochan001/kirimasim-tests/issues/130)
- kirimasim `d9d771544d55`, built with Z3, ran the 22,791 fixed simulation tests: 18,162 pass, 4,392 unsupported, 236 fail and one known difference. The total includes the 4,519 selected cross tests, with 4,103 pass, 367 unsupported and 49 fail. [Cross record](docs/cross-verification-followup.en.md)
- The 49 cross failures break down as follows.
  - 15 distribution cases: kirimasim #180 and #187 are closed. Recheck them on a build with the fixes.
  - 18 associative-array query cases: kirimasim #151 was closed after the build used for this run. Recheck them on a build with the fix.
  - Still open: four config reset cases (#188, slang), eight calls through a virtual interface (#149), and four implicit instantiations of a parameterized program (#132, slang)
- Other kirimasim issues to keep in view:
  - #186, where `always_comb` and `always_latch` accept virtual-interface components, is open.
  - #147, on escaped names in FST, is open. It accounts for the only one of the 13 waveform tests that does not match.
  - #150, on typed mailboxes, is closed, and the 27 related cross tests pass.
- The audited simulator (private build `bab5ba40edd9`) passed 22,762 of 22,791 tests, with 27 unsupported and 2 fail. The two are recorded interpretation differences in the VPI structure of programs. Private issues #4125 to #4128 and #4130 are closed, and the related tests pass on a local build with the fixes.
- Icarus Verilog 13.0 matched all 10,574 compared tests. All 1,913 unit tests passed with no skips.
- Every job in the December 4 JST Nightly (`79f38ec40`) passed, but that run predates the December 4 changes below. The December 5 Nightly is the first to run `231f8cec4`. [Nightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/47193526969)

## Work done from the evening of 2026-12-03 to 2026-12-04

- **The 59 Differ results of the audited simulator in Nightly:** a rerun on the current build gave 4 pass, 23 that the generic runner could not set up, and 32 mismatches. Private issues #4125 to #4128 report the simulator defects: no option to enable negative timing checks, no library map support, `$sdf_annotate` ignoring its configuration file, and separately compiled cells that cannot be reused. #4130 reports the loading order of DPI libraries. All five are closed.
- **#125 and #126 (`6a2c2eff1`):** the VCD test now copies the selected bit into a named scalar and passes that to `$dumpvars`. The virtual interface tests now separate a read on a real clock from the rejection of an implicit sensitivity list entry. kirimasim accepts both rejection tests, which is filed as kirimasim #186.
- **#123 (`a0b15ac3a`, `87c4ba782`):** the `$finish(2)` resource diagnostic is compared with a `$finish(1)` control, so the simulator's generic exit statistics alone cannot pass it.
- **#97 to #99, #101 to #104 and #128 (`3954447b3`):**
  - Reference cases specific to one simulator are separated from the portable tests.
  - Optional features are judged only after their run conditions are confirmed.
  - The argument order of `$recrem` is fixed (#128).
  - The Ghost runner passes the private profile's `negative_timing_arguments` to tests marked `:negative_timing: enabled`. A test that gets a diagnostic restricting selects of a `vectored` net is recorded as unsupported (§6.9.2).
  - The SDF configuration file override is checked by the dedicated checker `tools/run_sdf_config_override.py`.
- **Evidence refresh (`f7619b0e3`, `ffc5ebe39`, `231f8cec4`):** the dedicated checker and cross records that the runner changes made stale were rerun on both simulators. From the cross run on kirimasim `d9d771544d55`, kirimasim #187 (Z3 selects zero-weight values) and #188 (`defparam` survives a config reset) were filed.
- **README progress diagram (`fc03ef00b`):** both READMEs now open with a diagram of requirement coverage and each simulator's Nightly results (`docs/diagrams/suite-progress.*.svg`).
- **Prerequisite for #130:** `surfer server` in Surfer 0.7.0 only serves a waveform file and does not speak WCP. On December 5, the WCP commands worked with the Surfer window on macOS and under Xvfb on Linux; without a display, Surfer panics at start-up. Three names in Surfer's greeting are not accepted by its parser. A WCP integration test needs Xvfb or a screen, and kirimasim P13 M2. [Surfer and WCP](docs/wave-tests-20261201.md#surfer-wcp-2026-12-05)

Earlier work is in the [history](docs/history.md) and in the Git history of this file.

## Next steps

1. **Check the December 5 Nightly.** It is the first Nightly with the December 4 changes.
   - On the audited simulator, look at the 16 library map tests, the two separate compilation tests and the SDF configuration file test. They show whether the fixes for private issues #4126 to #4128 work in the Nightly build.
   - Look at the 19 negative timing tests and the control with the checks disabled. With the owner's approval, `negative_timing_arguments` was added to the `GHOST_PROFILE` secret at 23:24 JST on December 4. Check that the tests pass the control and get a verdict.
   - Compare the kirimasim results with the local full run on `d9d771544d55`.
2. **Done on December 5: the four requirements that lost their mapping are mapped again** ([#129](https://github.com/kurochan001/kirimasim-tests/issues/129)).
   - `SV2023-21.7.2.3-EXTRACT-INDIVIDUAL-NET-BITS` and `-VAR-COMMAND` map `tests/ch21/test_vcd_vector_net_bits_keep_declared_indices.sv`. Icarus Verilog 13.0 and kirimasim `402f217b` pass it. The audited simulator fails it because it writes every vector range as `[N-1:0]` (private issue #4131); check the fix there when it lands.
   - `SV2023-32.9-EXTRACT-SDF-CONFIG-FILE` maps the new `tests/ch32/test_sdf_empty_config_file_annotates_like_an_omitted_one.sv`, which the audited simulator passes. `-SDF-SCALE-FACTORS` and `-SDF-SCALE-TYPE` map `test_sdf_scale_type_members.sv`, `test_sdf_mtm_spec.sv` (scale factors only) and the new test again. Their observations state that the override of a configuration file's own directives is not checked portably, because §32.9 defines no grammar for the file; `tools/run_sdf_config_override.py` checks that part.
3. **Check the next kirimasim `main`.**
   - kirimasim's P5 work is about to land on `main` (v0.4.1). Once it does, build it in a separate directory and run the full suite and the cross selection.
   - Check the fix for #151 (`d1659190`) with the 18 tests `tests/gen/ch20/test_gen_cross_assocquery_*.sv` and `tests/ch20/test_associative_array_query_functions.sv`.
   - Check #180 and #187 with the 15 distribution cross tests.
   - When the open issues #149, #186, #188, #132 and #147 are fixed, check them with their tests.
   - Rerun the probes of the waiting list. [Waiting list](docs/cross-verification-followup.en.md#models-waiting-for-kirimasim)
4. **Keep adding regression tests.** Choose an under-tested boundary and a matching normal control. The December 2 tests varied two axes.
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
  - `all_rows.py`: runs every legal row of a cross model
- `../kirimasim-tests-work/slang-issue-subnormal-20261201/`: the draft slang issue and its patch

An example command that reruns a few tests on Ghost. Replace the paths with local ones.

```sh
python3 tools/run_ghost.py --simulator /path/to/simulator \
  --include /path/to/simulator/include --profile /path/to/profile.json -j 4 \
  --json out/ghost-recheck.json \
  tests/ch25/test_interface_variable_methods_through_instance_names_and_ports.sv \
  tests/ch8/test_class_property_queue_initializers_keep_element_types.sv
```
