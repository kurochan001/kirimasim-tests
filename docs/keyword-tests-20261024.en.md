<a id="予約語の規格違反テストの生成2026-10-24"></a>

# Generating standard-violation tests for reserved words (2026-10-24)

[English](keyword-tests-20261024.en.md) / [日本語](keyword-tests-20261024.md)

> The counts, percentages and hold states in this document are those at the time of each piece of work.
> For the current values, see the [generated summary](behavior-coverage-summary.en.md); for the approval history of the denominator and the interpretations,
> see the [results of the requirement extraction](requirement-extraction.en.md).

[Current aggregates](behavior-coverage-summary.en.md) / [requirement extraction and re-examination of the ledger](requirement-extraction.en.md) / [Differences between simulators and the standard](simulator-differences.md)

The 2026-10-24 ledger review reworked reserved-word rows into requirements to detect rejection when each word is used as an unescaped identifier. The tests that verify these requirements were created with a generator script.

<a id="集計"></a>

## Totals

|Item|Before|After|
| --- | ---: | ---: |
|Mapped requirements (provisional requirement coverage by test design)| 3,889 (31.569121%) | **4,386 (35.603539%)** |
|Requirements with recorded passes for current inputs (provisional verified-execution rate)| 2,396 (19.449631%) | **2,893 (23.484049%)** |
| Mapped requirements of the main text (Clauses 1–40, 9,486 rows) | 2,779 (29.30%) | 3,028 (31.92%) |
| Number of tests (generated tests) | 3,986 (812) | 4,482 (1,308) |

- Mapped 248 rows from Annex B, 248 edition-specific reservation rows for 22.14.2–22.14.8, and 1 VERSION-SET row from 22.14.2 (497 rows in total).
- VERSION-SET of 22.14.2 (all reserved keywords in 1364-1995) is an AND collective witness, satisfied only when all 102 tests pass in one run.
- VERSION-SET rows for other versions are not mapped because no tests exercise earlier versions’ reserved words in those versions.
- 22.14.9 is also excluded (1800-2017 and 1800-2023 add no reserved words).
- Final values for both design and execution remain unconfirmed.

<a id="生成器"></a>

## Generator

`generators/keywords.py` writes 496 illegal-design tests to `tests/gen/`.

- `tests/gen/ch5/test_gen_kw_2023_<word>` (248 tests): each reserved word in Annex B.
- `tests/gen/ch22/test_gen_kw_<version>_<word>` (248 tests): reserved words added in each edition from 22.14.2 through 22.14.8.

Each test declares `reg <word>;` between `begin_keywords "version"` and its end, and requires an error on that line through `:expected_stderr_regex:`. `begin_keywords` is there because the set of keywords without it depends on the implementation (22.14).

`generators/common.py` was extended so that it can also generate standard-violation tests. Cases with `should_fail_because` do not have expected-output files. Derive the error line from the body line ending in `// illegal`.

The list of reserved words was built from the tables of 22.14 as the words that each version adds. The generator checks that their union equals the 248 words of Annex B.

<a id="確認方法"></a>

## Verification method

- An independent verification agent separately extracted the reserved-word list from the tables of the PDF in 2 ways. The generator's per-version lists (102, 21, 1, 97, 23, 4 words) and the 248 words in Annex B both matched exactly.
- Confirmed that the bodies of all 496 tests contain only 5 lines (`begin_keywords`, module, `reg <word>;`, endmodule, `end_keywords`). Checks also confirmed that the only error source is the reserved-word declaration and that the `:expected_stderr_regex:` line number matches the `// illegal` line.
- All 497 proposed mappings were accepted.
  - Correcting generator-comment wording changed error line numbers in 190 Annex B cases.
  - For those 190 cases, the line recorded as the grounds was changed to the new line number, and the original decision to accept was carried over.

<a id="実行証跡"></a>

## Execution evidence

|Run|Result|
| --- | --- |
| `coverage/results/keyword-tests-20261024-icarus13.json` (Icarus Verilog 13.0, v13_0-dirty) | 496 pass |
| `coverage/results/keyword-tests-20261024-verilator-seed1.json` (Verilator 5.052, seed 1) | 493 pass, 3 known |
| `coverage/results/keyword-tests-20261024-verilator-seed73.json` (Verilator 5.052, seed 73) | 493 pass, 3 known |

- Following generated-test conventions, `:oracle:` records only Icarus 13.0 (`spec iverilog@13.0`).
- Verilator 5.052 accepted the following 3 declarations.
  - `global` under `begin_keywords "1800-2023"` and `"1800-2009"`
  - `ifnone` under `begin_keywords "1364-1995"`
- Icarus 13.0 ignores `"1800-2017"` and `"1800-2023"` as unknown versions and uses the default keyword set. The default keyword set reserves the same words as Annex B, so the 248 tests for Annex B match. However, Icarus results do not establish the effect of `begin_keywords "1800-2023"` itself.
- Both differences were recorded in [Differences between simulators and the standard](simulator-differences.md).

<a id="確かめていない範囲"></a>

## What was not verified

- The test only checks that the word is reserved in the specified version.
- Two things were not checked: that the given version does not reserve any other word, and that `begin_keywords` takes effect instead of the default set. These are separate requirements (the excluded words of 22.14.4 and the rows of 22.14).
