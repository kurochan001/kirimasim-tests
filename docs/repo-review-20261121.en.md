# Repository review (2026-11-21)

[English](repo-review-20261121.en.md) / [日本語](repo-review-20261121.md)

Five AI reviewers read the repository as of `82b5713f`, each in its own area: judging and the runners; the coverage tools, the ledgers and the matching kit; the generators and the random comparisons; CI and repository hygiene; and a mechanical scan of every test. Each reviewer returned only the findings it had checked itself, with the file and line and the steps that reproduce them.

- No tool made a saved result or a published figure wrong. One test does (the first row of [fixes of existing tests](#tests)).
- The fixes that do not invalidate saved results were made in this review ([fixed](#fixed)).

<a id="fixed"></a>

## Fixed

| Where | What happened | The fix |
| --- | --- | --- |
| `tools/review_sample.py` | `latest/<simulator>.json` of the results branch has no input digest per test, so a test changed after the Nightly was placed in a stratum by its old result. A test reviewed by several people counted once per reviewer in n, `contested` counted in n, samples drawn from a chapter were pooled with samples drawn from all chapters, for n of three or less finding an error could lower the bound, and `check` failed on a review of a renamed or removed test. | A result without digests is used only when git shows no change to the test's input files after the `suite_commit` of the run. A test counts once, a test only found `contested` is left out of n, and samples are counted per sampling frame. The bound never falls below 3/n. A review of a test that is gone counts as stale. |
| `tools/sv2023_features.py`, `coverage/sv2023-features.json` | The illegal mark was checked one way only, and `ch18/test_illegal_unique_real_and_int` was counted as legal. | The mark and `:should_fail_because:` are checked both ways. The ledger is fixed and the table regenerated (rand real: 5 legal and 5 illegal become 4 and 6). |
| `tools/matching_kit/` | `merge.py`: when one merge added a standalone check and an AND group for the same requirement, the test that was enough on its own was kept only inside the group. `propose.py`: an anchor in a simulator-specific expected-output file was accepted and then stopped the merge at its final validation. `runsim.py`: the versions run were not printed. `partition.py`: only the saved inventory was read, so new tests were no candidates. | A test that satisfies the requirement on its own keeps a standalone group next to any group. Anchors must be in the common `:expected_stdout:` file. Each run's version is printed first. New tests are added as in `propose.py`. |
| `tools/run_lyra.py` | A crash was recorded as unsupported when a "not yet supported" line was printed. | A run that a signal ended is "crashed" first. No Lyra results are saved, so no saved result becomes stale. |
| `tools/lint_metadata.py` | It did not check that the `:expected_stderr_regex:` of an illegal design names the place of the error, that no field is written twice, or that the clauses of `:lrm:` are sections of the standard. | New rules `stderr-location`, `duplicate-field` and `lrm-clause`. Only `lrm-clause` finds problems in the current tests, three, listed as known ([fixes of existing tests](#tests)). |
| `README.md`, `README.ja.md` | The definition of `:fourstate:` read as if `$isunknown` or `casex`/`casez` alone made a test `yes`. | Whether the result depends on x or z decides; the lint checks only x and z literals. |
| `tools/results_history.py`, `tools/behavior_coverage.py`, Nightly | Rerunning failed jobs of a Nightly added the same run to the history twice, and the second record, compared with the first, showed no change. A rerun of the kirimasim job compared it with the first attempt of the same run. A night on which the results branch could not be fetched skipped the comparison silently. | A record with the same `--run-url` is replaced, and the run before the first attempt, kept in `latest/previous/`, is the one compared with. The coverage history replaces the entry of the same run too. On a rerun the regression check compares with `latest/previous/`, and a failed fetch gives a warning. |
| Nightly, `check.yml`, `benchmark.yml`, `.gitignore` | The private parser's directory could be `results/` or another directory that the run publishes. A commit that changed only `nightly.yml` started no Check. The `apt-get update` of the benchmark had no fallback, and a comment gave the wrong version of an action. `out/`, which the README suggests for output, was not ignored. | The directories the run uses or publishes are refused. Check also starts on `nightly.yml` and `parser-checkout.yml`. The same fallback as in the other workflows, and the comment says v7.0.2. `/out/` is ignored. |
| `generators/record_oracles.py` | Run as documented, even with a correct full result of Icarus it damaged 1,041 lines of `oracles.txt`: 1,007 lines with both releases lost the Verilator token, cases that the generator does not register got a token, and comment lines were lost. | Only the tokens of the simulators given are added or removed, and only for the tests in their results. A test that both releases reproduce keeps both. The Verilator token comes from the version of the results. A case that its generator marks as no evidence (`Case.unregistered`) gets no token. Comments and order are kept. Results of another simulator or release, or with tests changed after the run, are refused. With the current full result of Icarus no line changes. |
| `generators/generate.py` | Lines of `oracles.txt` that name no case or a case twice, and Verilator tokens on cases that depend on x or z, went unnoticed. | They stop the run. There are none now. |
| `generators/wide_scan.py`, `generators/interaction_litfmt.py` | For the leftmost, partial hexadecimal or octal digit the case of x and z could be wrong (`%h` of `14'bx01010` is `xxXa` in the example of 21.2.1.3). | The leftmost digit is decided by the bits there are. No current test is affected, and the generated tests do not change. |

<a id="tests"></a>

## Test review

| Kind | Tests | Example | Fix |
| --- | ---: | --- | --- |
| An ANSI `input` without a port kind has a type that a net cannot have (a two-state type, real, string, a struct of two-state types). Such an input is a net (23.2.2.3), and a net cannot have these types (6.7.1). Every simulator and slang accept it as a variable, so the output is that of `var`. | 24 legal tests (9 generated), one helper file | `ch23/test_port_data_types_and_ref_share`; `input bit clk` from the generator `interaction_assertion.py` | Write `input var <type>`, and add the check to the lint. |
| The width of an unsized value is printed as 32, while 5.7.1 says only "at least 32 bits". | 6 | `$bits(r ? 1 : 2)` in `ch11/test_real_operator_result_and_condition` | Compare with `>= 32`, or give a size. |
| An illegal design has another violation, or its regex also accepts a line that is legal. | 5 | line 29 of `ch17/test_illegal_checker_enclosing_references`; lines 30–31 of `ch23/test_illegal_mixed_positional_named_connections` | Keep one violation and fix the lines of the regex; check the oracle of the two ch23 tests again. |
| The output shows strength or x, but `:fourstate: no`. | 7 | `ch28/test_wired_logic_strength` (%v) | `:fourstate: yes`. |
| `:lrm:` cites a clause that the standard lacks (6.12.2, 6.3.3); listed as known lint problems. | 3 | `ch6/test_cast_shortreal_round_vs_bit_pattern` | 6.12.1 and 6.9.2. |
| `verilator@5.052`, but the current inputs have only results of 5.054. The two illegal ones count through their Icarus pass, so the figures do not change. | 8 | `ch22/test_22_extra_include_syntax` | Fix with the move to 5.054, or run and save with 5.052 again. |

Also, 29 generated tests with `spec` alone get their expected output from Verilator 5.054 with both seeds; they are candidates for `verilator@5.054` when the pin moves.

<a id="runners"></a>

## With the next change of the runners

`tools/suite_results.py`, `tools/normalize_output.py` and each `tools/run_<simulator>.py` are part of the digest of that simulator's saved results. These fixes wait, with the four left by the review of 2026-11-12, for the next change of the runners.

- A test whose `:files:` names an `.svh` puts its whole directory in its input digest (19 tests). The inputs of `ch22/test_include_nested`, for example, are 228 files, and any change in ch22 makes it stale. Only the candidate paths of each `` `include `` name should be hashed.
- Icarus compiles and Verilator builds in the caller's directory, not in the temporary one; iverilog looks for a relative `` `include `` there first.
- With a space in the repository path, the patterns (`\S+`) that remove the `$finish` and severity-task lines do not match.
- The kirimasim runner does not pass `--single-unit` for `:compilation_unit: single`.
- The FST runner: the `:fst_expected:` file is not in the input digest, and the version and reasons can hold machine paths (no test uses this runner yet).

<a id="decisions"></a>

## Waiting for the owner

- The kirimasim regression check did not count a change from pass to unsupported. Decided on 2026-11-21: it counts now.
- Decided on 2026-11-21: split (the coverage history is now `coverage/behavior-history/`, one file a day, the interaction summary `coverage/interaction-summary/` and the matching inventory `coverage/test-matching/`, and Check checks the sizes). At the time, the history files kept growing: `coverage/behavior-history.json` on main is 29.9 MB (about 1.9 MB a day), `behavior-history.json` on the results branch 30.9 MB, `coverage/interaction-summary.json` 51.3 MB and `coverage/test-matching.json` 45.6 MB. GitHub warns at 50 MiB and refuses a push of a file over 100 MiB; at the current rate the history on main reaches 100 MiB around the end of December (an estimate). The recommendation is to move or drop the run lists of old runs, split the large files, and check the sizes in Check.
- The history on the results branch has two pairs of records of one run (runs 44656954132 and 42477954992). The fix prevents new pairs only; the two stay.
- Ten files `coverage/interaction-results/cross25`–`cross29` hold paths of a local macOS temporary directory (not a home path or a name). Replacing them means rewriting the `coverage/interaction-qualification/*-prior-digests.json` records of their SHA-256.
- The Actions cache is over its 10 GB limit (111 entries), because each Nightly saves about 930 MB of ccache under a new key. The four Lyra shards fail without their cache, so an evicted Lyra cache can drop that night's Lyra. Fixed on 2026-11-21: deleted the 71 entries nothing can restore, from 10.27 GB to 3.63 GB (inventories in `docs/measurements/2026-11-21/actions-cache-before.json` and `actions-cache-after.json`). Added `cache-cleanup.yml`, which runs daily (15:17 JST) and keeps, per key family, the two newest ccache and benchmark entries and the newest commit-keyed build, and never touches the Lyra or tag-keyed caches.
- Check builds the reference simulators from tags and does not verify the commits the tags point to (they are right now).
- `generate.py --check` does not watch the hand-written C files that decide expectations (three in `tests/ch35`, one in `tests/ch28`).

<a id="checked"></a>

## Checked and found sound

- The 3,060 illegal designs were run on Icarus and kirimasim, and the 907 with `verilator@5.054` on Verilator 5.054. None passed on a warning or an unsupported line, and no regex accepts a line number it does not name.
- The 160 tests with `:expected_exit:` or a run-time `:expected_stderr_regex:` were run on the three local simulators. The only differences are the five ch23 uwire and ch33 tests deferred on 2026-11-12.
- Generation is deterministic (the 9,351 tests are the same for any `PYTHONHASHSEED`). The 6,222 generated tests with a fixed-release token all match on Icarus. With a new seed, kirimasim matched all 220 cases of the 22 random profiles.
- Coverage: an illegal design counts through a fixed-release token only when the version string matches it; `check_groups` are AND within a group and OR across groups; the runner digests cover every file the runners read.
- No transform of `tools/metamorphic.py` was found to change the meaning of a test.
