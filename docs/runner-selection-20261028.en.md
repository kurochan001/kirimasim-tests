<a id="シミュレーションランナーの選択と分類2026-10-28"></a>

# Simulation-runner selection and classification (2026-10-28)

[English](runner-selection-20261028.en.md) / [日本語](runner-selection-20261028.md)

Record of the corrections for issue #13 (the simulation runners also run formal tests) and issue #14 (run_kirimasim.py checks for a missing expected output before it checks for unsupported). They apply to suite `b83d0ffd` (7,740 tests).

<a id="1-変更内容"></a>

## 1. Changes

- The default test selection of `run_kirimasim.py`, `run_icarus.py`, `run_verilator.py` and `run_lyra.py` no longer includes `:type: formal`. Such tests are also skipped when they are named explicitly. Formal tests have `:formal_case:`, and only `tools/run_sby.py` runs them. `:type: elaboration` still runs in simulation as before.
- `run_kirimasim.py` checks for `error: unsupported:` before "no expected value". If the expected value is only for another simulator (for example, only `:expected_stdout_verilator:`), the result is `known` (a known difference), which counts as neither a failure nor a match.
- `run_ghost.py`, `run_sby.py` and `suite_results.py` were not changed.

<a id="2-再分類される件数"></a>

## 2. Number of reclassified items

|Classification|Tests|
|---|---:|
|Formal tests no longer selected for simulation| 268 |
|Tests without an expected value that become `unsupported`| 16 |
|`known` tests with an expected value only for another simulator| 2 |

The kirimasim run of 2026-10-28 had 462 failures. For 286 of these the reason was `no :expected_stdout:`: 268 formal tests, 16 unsupported tests and 2 tests that needed maintenance. With the correction, these 286 no longer count as simulation failures. Of the remaining 176 failures, 40 were caused by the tests and are recorded in `docs/test-failure-triage-20261028.md`.

<a id="3-実行証跡の扱い"></a>

## 3. Handling of execution evidence

`runner_digest()` in `tools/suite_results.py` includes `run_<simulator>.py` in its hash, so a changed runner file makes saved execution evidence stale. The changes to Icarus and Verilator affect only the test selection in `main()`; the judgment in `run()` (output comparison, handling of code that violates the standard, exit codes and diagnostics) is the same.

Therefore only the `runner_sha256` of the 37 Icarus and Verilator snapshots used by `coverage/behavior-summary.json` was updated. The statuses, `inputs_sha256`, simulator versions and execution times were not changed.

- Ghost: the hash of the executed file does not change, so the evidence is used as it is.
- SymbiYosys: `run_sby.py` and `suite_results.py` were not changed, so the evidence is used as it is.
- kirimasim / Lyra: the official execution evidence contains no snapshot in use.

<a id="4-再現検証"></a>

## 4. Reproduction and verification

```sh
python3 -m unittest discover -s tools -p 'test_*.py'
python3 -m unittest discover -s tools -p 'test_runner_selection.py'
python3 tools/behavior_coverage.py --check --require-source-reviewed
python3 tools/requirement_matching.py --check
python3 tools/suite_stats.py --check
python3 tools/suite_catalog.py --check
python3 tools/coverage_depth.py --check --minimum-tests 2
python3 generators/generate.py --check
python3 tools/lint_metadata.py
git diff --check
```
