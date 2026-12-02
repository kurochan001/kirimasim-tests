# Codex handoff

[English](CODEX-HANDOFF.md) / [日本語](CODEX-HANDOFF.ja.md)

## Resume work

Open the repository root in Codex and ask it to read `CODEX-HANDOFF.md` and continue adding tests and verifying Ghost fixes.

- At this handoff (2026-12-02 JST), `main` matches `origin/main` at `c87530f5f`, and the [Check](https://github.com/kurochan001/kirimasim-tests/actions/runs/46830936636) of that push succeeded in every job. Recheck with `git status --short --branch` and `git log -1 --oneline` before starting. Do not commit the untracked `coverage.dat`.
- The standing plan is to keep adding regression tests that aim at specification boundaries and combinations, each with a normal control. Report reproducible simulator defects to the simulator's tracker, and test, expectation or runner problems to kirimasim-tests. [Previous handoff](CLAUDE-HANDOFF.md)

## Current state

- The suite has a little over 23,000 tests, and every one of the 12,332 IEEE 1800-2023 requirements has a test. The latest figures are in the [README](README.md) and the [requirement coverage](docs/behavior-coverage-summary.en.md).
- The full suite ran on the Ghost build of 2026-12-02 morning, and each of its 104 failures was triaged. The seven simulator defects (private issues #4093 to #4098) were fixed by Ghost the same day; a later build matches all ten related tests. The other 97 failures are test-side problems, run-setup problems or contested readings of the standard (see [Open decisions](#open-decisions)).
- Private issues #4099 to #4104 were filed that afternoon and are all still open.
- Open in kirimasim: [#149](https://github.com/kurochan001/kirimasim/issues/149) (subroutine calls through a virtual interface do not write the instance) and [#147](https://github.com/kurochan001/kirimasim/issues/147) (escaped names in FST keep the ending white space). A full suite run on kirimasim main (`7881392117fa`) changes no status against the Nightly of 2026-12-02 (`5ae30099`).
- The next Nightly (2026-12-03, 04:23 JST) is the first to use the Ghost runtime profile updated on 2026-12-01. It removes the Location and Statistics lines from Ghost's output, so the remaining mismatch of #106 should go away.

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

## Next steps

1. **Check the Nightly of 2026-12-03.** See whether Ghost now matches #106, how each simulator does on today's tests, and whether the Verilator job stays within its 360-minute limit.
2. **Verify Ghost fixes.** When private issues #4099 to #4104 close, run the related tests on the latest build:
   - #4099: `ch26/test_package_variable_initializers_of_containers_and_structures`
   - #4100: `ch8/test_class_property_initializers_of_containers_and_structures`
   - #4101: `ch6/test_static_locals_of_automatic_functions_keep_containers_between_calls`
   - #4102: `ch25/test_interface_variable_methods_through_instance_names_and_ports`, `ch25/test_interface_subroutines_change_and_query_interface_queues`, `ch25/test_interface_variable_array_and_string_methods`
   - #4103: `ch26/test_package_structures_with_dynamic_members_take_their_initializers`
   - #4104: `ch8/test_class_property_string_containers_hold_full_strings`, `ch8/test_class_property_queue_initializers_keep_element_types`
3. **Check each new kirimasim build.** Run the probes of the [waiting list](docs/cross-verification-followup.en.md#models-waiting-for-kirimasim). When one no longer says `not implemented yet`, add its model or observation. When #149 is fixed, eight cases of `program_interface_regions` should turn to pass.
4. **Keep adding tests.** The most productive method on 2026-12-02 was to look for boundaries by varying two axes:
   - **Where the variable is declared:** package, $unit, class (static and instance), interface, program
   - **What kind of value it holds:** queue, dynamic array, associative array, structure, string, real

## Open decisions

- **Test-side errors (no issue yet):** fixing them would mean saving the existing evidence again, so they are untouched.
  - 34 strength tests: they put drive strength on vector or supply nets, against §10.3.4.
  - `ch20/test_system_isunbounded`: `$isunbounded(100)` is illegal by the syntax of §20.6.2.
  - `ch35/test_dpi_export_task_result` and `ch35/test_dpi_export_task_and_result`: they call an exported task from an imported function (illegal by §35.8).
  - `ch37/test_vpi_size_callbacks_precede_value_callbacks_and_report_new_size`: §38.36.1 excludes strings from cbValueChange.
  - `ch14/test_illegal_clocking_cycle_delay_negative_integer`: its regular expression assumes the order of location and message (the same kind as #112).
- **Existing test-side issues:** #93 to #105, except #92, wait for a decision. #98, #99 and #102 conflict with the rule for illegal tests (required diagnostics).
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

- `out/ghost-full-20261202/`: Ghost's full run and a copy of its build
- `out/kirimasim-full-20261202/`: the full run on kirimasim main
- `../kirimasim-tests-work/ghost-triage-20261202/TRIAGE.md`: the verdict and reproduction of each of the 104 failures (private)
- `../kirimasim-tests-work/tools-20261202/`: helper scripts
  - `missing_translations.py`: lists missing translations
  - `add_translation.py`: adds translations to a dictionary
  - `all_rows.py`: runs every legal row of a cross model
- `../kirimasim-tests-work/new-tests-20261202/`: drafts of today's tests
- `../kirimasim-tests-work/kirimasim-main-20261202/`: a build of kirimasim main
- `../kirimasim-tests-work/slang-issue-subnormal-20261201/`: the draft slang issue and its patch

An example command that reruns a few tests on Ghost. Replace the paths with local ones.

```sh
python3 tools/run_ghost.py --simulator /path/to/simulator \
  --include /path/to/simulator/include --profile /path/to/profile.json -j 4 \
  --json out/ghost-recheck.json \
  tests/ch25/test_interface_variable_methods_through_instance_names_and_ports.sv \
  tests/ch8/test_class_property_queue_initializers_keep_element_types.sv
```
