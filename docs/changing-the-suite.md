<a id="スイートの変更手順"></a>

# Changing the suite

[日本語](changing-the-suite.ja.md) / [README](../README.md) / [Document index](README.md)

This guide lists what to update, and which checks to run, after a change to a test, a generator, a runner or a document. The rules for the test itself are in [Contributing](suite-reference.md#contributing), and [expected outputs](suite-reference.md#where-the-expected-outputs-come-from) explains how to decide the expected result.

![A changed test or generator is run on the fixed releases and its requirement mapping is reviewed. A changed document is updated in both languages. The reports are then regenerated and the checks run before the push.](diagrams/change-flow.en.svg)

<a id="変えたものから探す"></a>

## Start from what you changed

| You changed | Do this first | Then |
| --- | --- | --- |
| A new handwritten test | [Add it step by step](#add-a-handwritten-test) | All of the [updates](#regenerate-the-reports) |
| An existing handwritten test, even only its comment | [Review its mapping again](#change-a-mapped-test) if a requirement uses it | All of the updates |
| A generated test | Change its generator, never the files in `tests/gen/`. Run `python3 generators/generate.py`. For new or changed cases, run the fixed releases, record the matches with [`record_oracles.py`](../generators/record_oracles.py) and generate again. Then [review the mappings](#change-a-mapped-test) of the changed tests | All of the updates |
| A runner (`tools/run_*.py`), `tools/suite_results.py` or `tools/normalize_output.py` | Decide whether the change is worth new runs: it invalidates every saved result of that simulator, or of all simulators for the two shared files | Run the affected tests again, save the new results, then all of the updates |
| A handwritten document | Change both languages, with the same headings in the same order | `documentation_languages.py` with `--update`, `--record` and `--check` |
| A new document | Write both pages and register them in [`docs/languages.json`](languages.json) ([format](../tools/doc_locales/README.md#手書き文書の更新)) | The same three commands |
| A diagram in `docs/diagrams/` | If [`draw_diagrams.py`](../tools/draw_diagrams.py) draws it, change the script and run it with `--update`; add `--png DIR` for previews. Otherwise change `<name>.en.svg` and `<name>.ja.svg` together. Look at both | Nothing, unless a page changed too. The unit tests notice a stale drawing. `test-anatomy` shows a real test, so it also needs `--update` when that test changes |
| Generated reports, catalogs or README tables | Nothing by hand: change their source and run the tool | The tool that writes them |

<a id="手書きのテストを追加する"></a>

## Add a handwritten test

1. **Look for an existing test.** Read the [catalog](tests/README.md) and the candidates for the clause: `python3 tools/behavior_coverage.py --candidates 10.4.1`.
2. **Write the skeleton**, then the design, the comment and the expected output from the clauses.

   ```sh
   python3 tools/new_test.py ch10 test_my_rule --lrm "10.4.1"
   python3 tools/lint_metadata.py tests/ch10/test_my_rule.sv   # after writing the test
   ```

3. **Run it on the fixed releases.** Use two seeds with Verilator. A test path selects the test whatever its `:oracle:` says.

   ```sh
   T=tests/ch10/test_my_rule.sv
   python3 tools/run_icarus.py --iverilog-bin "$IVERILOG13_BIN" --json /tmp/icarus.json $T
   python3 tools/run_verilator.py --verilator "$VERILATOR" --seed 1 --json /tmp/seed1.json $T
   python3 tools/run_verilator.py --verilator "$VERILATOR" --seed 73 --json /tmp/seed73.json $T
   grep -E '"(status|reason)"' /tmp/icarus.json /tmp/seed1.json /tmp/seed73.json
   ```

   Read the status from the JSON. While `:oracle:` does not list the release, the summary line says `0/0 tests match` even when the test matches.

4. **Record the result in `:oracle:`.** Add a release only when it gives the expected result: `iverilog@13.0`, and `verilator@5.054` [while the pin moves](simulator-differences.md#verilator-5054-interim) from 5.052. The Verilator token needs a match with both seeds, and a test with `:fourstate: yes` never gets it. If a release disagrees with the clause, keep the expected result, say so in the comment and add the place to the [differences](simulator-differences.md).
5. **Translate the description.** The Japanese catalog needs a translation of `:description:` in `tools/doc_locales/ja.json`, under `translations`. The key is the description without the final "(IEEE 1800-2023 Section …)". Without it, `suite_catalog.py` stops with `missing ja documentation translation`.
6. **Map it to the requirements it checks** in [`coverage/behaviors.json`](../coverage/behaviors.json), with the observation, the evidence strings, the reviewer, the date and the digest below. A test without a mapping is valid, but no requirement counts it.

   ```sh
   python3 tools/behavior_coverage.py --test-digest tests/ch10/test_my_rule.sv
   ```

7. **Save the runs** of a mapped test with `--json`, one file per simulator and seed. [Saved results](#save-the-results) explains the rules.
8. **Update and check**: [regenerate the reports](#regenerate-the-reports), then [run the checks](#run-the-checks).

<a id="対応付けたテストを変える"></a>

## Change a mapped test

A mapping in `coverage/behaviors.json` holds the digest of the files that were reviewed. The digest covers every byte of the test and of the files it names: expected output, C code, sources and include files. A changed comment changes it too. Until the mapping is reviewed, `behavior_coverage.py` and `requirement_matching.py` stop with `stale reviewed mapping`, even with `--update`.

1. Say why the change is right, and cite the clause. An expected result is never changed to agree with a simulator.
2. Read the test again and check that the recorded observation and evidence strings still hold.
3. Replace `inputs_sha256` with the new digest, and update the reviewer and the date. Do this for every requirement that uses the test.
4. Run the test again and save the results. Results for the old digest no longer count.

<a id="実行結果を保存する"></a>

## Save the results

Execution coverage on `main` is measured from the JSON files in `coverage/results/`.

| Rule | Reason |
| --- | --- |
| Make the last edit first, `:oracle:` included, and then run | A result counts only while the digest of the test is the same |
| Name the file `<topic>-<date>-<simulator>.json`, with the version, commit or seed where it matters | The report names the runs it used |
| Save each run in a new file, also when a test fails or is unsupported | Earlier runs stay available for comparison |
| Never edit a digest or a status in a saved result | The file has to show what was run |
| Run every test of an AND group in the same run | Passes from different runs are [not combined](faq.en.md#q19-can-partial-successes-from-different-simulators-satisfy-an-and-group) |

<a id="報告を再生成する"></a>

## Regenerate the reports

After a change to tests, generators, mappings or saved results, run all of the tools in this order:

```sh
python3 tools/suite_stats.py --update
python3 tools/suite_catalog.py --update
python3 tools/coverage_depth.py --update
python3 tools/behavior_coverage.py --update
python3 tools/requirement_matching.py --update
python3 tools/interpretation_splits.py --update
python3 tools/sv2023_features.py --update
python3 tools/interaction_coverage.py --update
python3 tools/chapter_cross_matrix.py --update
python3 tools/chapter_cross_triage.py --update
python3 tools/combination_gaps.py --update
python3 tools/generator_catalog.py --update
python3 tools/documentation_languages.py --update
python3 tools/documentation_languages.py --record
```

Before recording the document digests, check the figures in both READMEs against [requirement coverage](../coverage/behavior-summary.json) and the [chapter matrix](chapter-cross-matrix.en.md). `suite_stats.py` updates only the marked tables. Move dated measurements to the [history](history.md).

Keep the order. At least two places depend on it: `interaction_coverage.py` comes before the two chapter tools, which read its summary. `--record` comes last, because `suite_stats.py` changes the README tables and the README is a recorded document.

| Tool | Writes |
| --- | --- |
| `suite_stats.py` | The tables in both READMEs |
| `suite_catalog.py` | The [catalog](tests/README.md) and the [cited clauses](tests/clauses.md) |
| `coverage_depth.py` | The [depth report](coverage-depth.md) |
| `behavior_coverage.py` | The [requirement summary](behavior-coverage-summary.en.md), the detailed report and their JSON |
| `requirement_matching.py` | The [matching inventory](test-requirement-matching.en.md) and `coverage/test-matching/` |
| `interpretation_splits.py` | The [contested readings](interpretation-splits.en.md) |
| `sv2023_features.py` | The [features added in 2023](sv2023-features.en.md) |
| `interaction_coverage.py` | The interaction report and its JSON |
| `chapter_cross_matrix.py`, `chapter_cross_triage.py` | The [chapter matrix](chapter-cross-matrix.en.md), the [triage](chapter-cross-triage.en.md) and their CSV files |
| `combination_gaps.py` | The [Issue #21 report](p1-combination-regressions-20261030.en.md) |
| `generator_catalog.py` | The [generator catalog](generators.md) |
| `documentation_languages.py` | `--update`: the [document index](README.md). `--record`: the digests in `docs/languages.json` |

<a id="検査を実行する"></a>

## Run the checks

The `readme` job of the [Check workflow](../.github/workflows/check.yml) runs these checks. The table shows what each one reports and how to correct it.

| Check | Fails when | Correct it with |
| --- | --- | --- |
| `suite_stats.py --check` | A README table is out of date | `--update`, then `documentation_languages.py --record` |
| `generators/generate.py --check` | `tests/gen/` differs from what the generators write | `python3 generators/generate.py` |
| `suite_catalog.py --check` | The catalog is out of date or a description has no translation | The translation, then `--update` |
| `coverage_depth.py --check --minimum-tests 2` | The report is out of date or a clause has fewer than two direct tests | `--update`, or another test |
| `behavior_coverage.py --check --require-source-reviewed` | A mapping is stale, a mapping was lost or the report is out of date | [The review](#change-a-mapped-test), then `--update` |
| `requirement_matching.py --check` | A mapping is stale or the inventory is out of date | The same |
| `interaction_coverage.py --check` | A model, a selected test or the report is out of date | `--update`; new runs for changed tests |
| `chapter_cross_matrix.py --check`, `chapter_cross_triage.py --check` | A CSV file or the interaction summary is out of date | `interaction_coverage.py --update` first, then their own |
| `combination_gaps.py --check` | A linked test or its report is out of date | The review of the link, then `--update` |
| `interpretation_splits.py --check`, `sv2023_features.py --check` | A ledger or its report is out of date | `--update` |
| `generator_catalog.py --check` | The generator catalog is out of date | `--update` |
| `documentation_languages.py --check` | A page changed in one language only, headings differ or a page is not registered | Both pages, then `--update` and `--record` |
| `review_sample.py check` | The ledger of the human review is not valid | The ledger entry |
| `file_sizes.py --check` | A tracked file exceeds 40 MiB | Split the file |
| `lint_metadata.py` | A test breaks a rule of the metadata or the form | The test |
| `run_random_cross.py --generate-only` | The same seed or a replay gives different files | The generator of the random comparison |
| `python3 -m unittest discover -s tools -p 'test_*.py'` | A tool does not behave as its tests require | The tool or its test |

The scripts are in `tools/` unless the table names another directory. The checks only read the repository and are independent of each other, so they can run at the same time. `interaction_coverage.py` takes the longest, several minutes. The unit tests also read the tests and the reports: do not edit files while they run.

The `icarus`, `verilator` and `verilator-5054` jobs run the tests on the fixed releases as well. Every test that lists the release in `:oracle:` has to match.

<a id="種類別に失敗する検査"></a>

### Which checks a change makes fail

These results come from a trial on December 23, 2026: one change in a fresh copy, then every check of the table except the last two. They show which checks notice a change before any update.

| Change in the copy | Checks that failed |
| --- | --- |
| A new handwritten test, with neither a translation nor a mapping | `suite_stats.py`, `suite_catalog.py`, `coverage_depth.py`, `behavior_coverage.py`, `requirement_matching.py` |
| One more line in the `.expected` file of a mapped test | `behavior_coverage.py`, `requirement_matching.py` |
| A comment in a mapped test | `behavior_coverage.py`, `requirement_matching.py` |
| One more line in a `.expected` file of `tests/gen/` | `generate.py`, `requirement_matching.py` |
| A comment in a generator that uses an interaction model | `interaction_coverage.py`, `chapter_cross_matrix.py`, `chapter_cross_triage.py` |
| A comment in a generator without such a model | None |
| A comment in `tools/run_icarus.py` | `behavior_coverage.py`, `combination_gaps.py`, `interaction_coverage.py`, `sv2023_features.py` |
| A sentence in one language of a guide | `documentation_languages.py` |
| A new pair of pages that is not registered | `documentation_languages.py` |

<a id="pushの前に確認する"></a>

## Before you push

- [ ] The expected result is explained by a clause, and no simulator output was copied to make a test pass.
- [ ] No commercial simulator output or diagnostic is in a file, a commit message or an issue ([policy](faq.en.md#q45-may-i-post-commercial-simulator-output-or-diagnostics-in-an-issue)).
- [ ] No text, figure or example code of the standard is copied.
- [ ] Both languages of every changed document say the same.
- [ ] The updates ran in order, and every check passes.
- [ ] Dated work and measurements are in the [history](history.md), not in the README.
