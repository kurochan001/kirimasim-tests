# Claude Code handoff

[English](CLAUDE-HANDOFF.md) / [日本語](CLAUDE-HANDOFF.ja.md)

> **Earlier handoff.** This file records the state of November 30, 2026 and is no longer updated. The current handoff is [CODEX-HANDOFF.md](CODEX-HANDOFF.md).

## Resume work

Open this repository root in Claude Code and ask it to read `CLAUDE-HANDOFF.md` and continue verifying Ghost fixes and adding tests.

- As of November 30, 2026 JST, `git pull --ff-only` confirmed that `main` matches `origin/main` at `06bd12b50`. Recheck with `git status --short --branch` and `git log -1 --oneline`. Exclude the existing untracked `coverage.dat` from staging. [Commit](https://github.com/kurochan001/kirimasim-tests/commit/06bd12b50ff46439f4919ff42128515afd7c9b40)
- The user wants continued additions of regression tests that exercise specification boundaries and combinations, followed by runs on Ghost. Report reproducible simulator defects to the simulator's tracker and test, expectation, or runner problems in kirimasim-tests. [Existing handoff](HANDOFF.md#ghost-triage)

## Verified baseline

- The Ghost full run of suite `cd8e5b5dc` on simulator build `9b87bdaa8` recorded 22,602 passes and 157 failures across 22,759 simulations. All 3,936 recently added tests passed with these revisions.
- The follow-up replay assigned 32 of the 38 previously unclassified failures to 25 private simulator bug issues (#4049–#4073) and six failures to four kirimasim-tests issues (#106–#109). Of the 157 total failures, 38 correspond to new simulator reports, 15 relate to earlier reports, and 104 concern test expectations, execution setup, or behavior allowed by the standard. [Findings and issues by case](docs/ghost-followup-20261130.json)
- Tests map to all 12,332 IEEE 1800-2023 requirements. Saved execution evidence covers 11,204 requirements, including 6,462 reproducible with public tools. [Requirement coverage summary](coverage/behavior-summary.json)

## Next steps

1. Replay cases with reported fixes on the latest available Ghost build. Record the suite and simulator commits and the binary and profile hashes. Compare outcomes for identical inputs against the baseline. Check existing issues for regressions and report new differences with a minimal reproducer and the applicable standard clause. [Comparing run snapshots](docs/nightly-results.en.md#compare-run-snapshots)
2. Review the suite-side fixes for finish diagnostic matching in #106, checker code and map handling in #107 and #95, the legacy VPI property in #108, and the same-time event ordering in #109. [#106](https://github.com/kurochan001/kirimasim-tests/issues/106) · [#107](https://github.com/kurochan001/kirimasim-tests/issues/107) · [#95](https://github.com/kurochan001/kirimasim-tests/issues/95) · [#108](https://github.com/kurochan001/kirimasim-tests/issues/108) · [#109](https://github.com/kurochan001/kirimasim-tests/issues/109)
3. Add regression cases for boundaries the existing tests do not exercise and include passing controls. Run the applicable runners, update the affected generated reports, and check documentation and metadata. [Test workflow and verification commands](HANDOFF.md#verification-commands)

## Local reproduction

The original workspace holds the full results at `out/ghost-full-20261130/full.json` and the 38 case replays and controls in `out/ghost-unconfirmed-20261130/`. Git ignores `out/`. Use links to tests and independent reproducers in public issues. Keep private runtime settings and raw diagnostic logs local. [Posting policy](docs/faq.en.md#q45-may-i-post-commercial-simulator-output-or-diagnostics-in-an-issue)

This command reproduces the baseline failures for #4050 and #4057. Change the `--simulator` and `--json` paths for comparison against a patched build. In a workspace without the local artifacts, supply paths to the matching binary, headers, and runtime profile.

```sh
python3 tools/run_ghost.py \
  --simulator /path/to/simulator \
  --include /path/to/simulator/include \
  --profile out/gc-20261126/ghost-profile.json -j 2 \
  --json out/claude-handoff-baseline.json \
  tests/ch20/test_finish_diagnostic_one.sv \
  tests/ch32/test_sdf_interconnect_uses_trailing_transition_pulse_limits.sv
```
