<a id="分母レビュー-2026-10-28"></a>

# Denominator review 2026-10-28

[English](denominator-review-20261028.en.md) / [日本語](denominator-review-20261028.md)

> The counts, percentages and holds in this document are records from the time of each piece of work.
> For the current values, see the [generated summary](behavior-coverage-summary.en.md). For how the denominator and the interpretations were approved,
> see [Results of requirement extraction](requirement-extraction.en.md).

This records the approval of the requirement ledger of IEEE 1800-2023 as "a denominator that is unique in meaning". **It was a review by an AI, not an independent review or approval by a person.**

<a id="入力の同一性"></a>

## Input identity

- PDF: `IEEE_Std_1800-2023_SystemVerilog.pdf`
  - SHA-256 `43d042a2…d1a14` (matching `pdf_sha256` in `requirement-audit.json`)
- Extracted text: `lrm_pdftotext_layout.txt`
  - SHA-256 `ee84b2d1…56dc` (matches `text_sha256`)
- Clauses: 1,740 (1,703 normative, 37 no_behavior)
- Registered rows: 12,319 → 12,298

<a id="1-解釈の解決21行19論点"></a>

## 1. Resolved interpretations (21 rows, 19 points)

|Classification|Rows|Content|
|---|---:|---|
|Resolved from the text| 11 |The normative text of the clause allows only one reading|
|Choice of policy| 9 |Conflicts between normative statements were decided in favor of the specific rule and of "shall"|
|Left open| 1 → 0 |31.4.4 was resolved by reading it as "simultaneous edges violate a precondition of the standard"|

Main choices:

- **9.3.4**: "all variables are static" is a rule about default storage. The automatic of 6.21 remains as an exception.
- **9.4.2**: only a bare reference to a chandle is an exception to 6.14.
- **16.13.2**: the strength follows the default rule of 16.12.2 (assert/assume are weak).
- **19.5.7**: literal 4-state bins use the `===` of 19.5.4. Only x/z that come from an expression are removed with a warning.
- **19.11.1**: the denominator of an enum is its number of values (not limited by `auto_bin_max`).
- **20.4.3**: `units_number` is -15..2, and `precision_number` is a number of decimal places.
- **28.12.2**: between two ambiguous values, the ranges are always combined.
- **33.4.3**: `use #()` is accepted as a reset of all parameters.
- **N.2**: a fixed width of 32 bits, modulo 2^32.
- **31.4.4**: applies only to pulses at different times; simultaneous edges are a precondition violation.

The citations were checked mechanically as substrings of the extracted text. Figures (such as 37.80) were rendered from the PDF at 400 dpi and checked by eye.

<a id="2-重複の統合25候補"></a>

## 2. Merged duplicates (25 candidates)

|Decision|Candidates|Rows|
|---|---:|---:|
|Merged| 21 |21 rows deleted, 20 rows updated|
|Kept| 4 |5 rows (kind or source differs)|
|Exact duplicates kept|3 groups|6 rows (the observed objects differ)|

- Rows were merged only if they had the same clause, kind and obligation and the information of the old row could be moved to the `source_spans` and `checks` of the surviving row.
- The initial rows have no `source_spans`, so no source is lost.
- Examples of rows that were kept: `7.8.6` (boundary and normal differ), `19.7 CROSS-RETAIN` (combines normal and error), `34.5.12.2` / `34.5.25.2` (encryption and decryption have different obligations).
- The two identical rows of `37.85` were kept, with the open task of stating in behavior how the observations of `vpiRegArray` and `vpiMemory` differ.

<a id="3-出典の復元92行"></a>

## 3. Restored sources (92 rows)

|Decision|Rows|
|---|---:|
|`source_spans` restored in blocks| 89 |
|Clause only (no block defines the obligation)| 3 |

The three unresolved rows:

- `SV2023-6.24.3-ARRAY-TO-BITS` (the text does not give the packing order of a fixed-size unpacked array)
- `SV2023-20.3.2-STIME-ROUNDING` (no explicit text about rounding to $stime)
- `SV2023-20.14.2-UNIFORM-SINGLETON` (no block defines the singleton at equal bounds)

These three rows were not deleted; they stay with a clause as their only source. The claim that the denominator is "unique in units of blocks" does not include them.

<a id="4-承認"></a>

## 4. Approval

`denominator_review` of `coverage/behaviors.json`:

- `state`: `approved`
- `reviewer`: `DeepSeek V4.1 Flash (AI); not an independent human review`
- `reviewed_on`: `2026-10-28`
- Clauses audited: **1,703 / 1,703**
- Registered rows: **12,298**
- Confirmed values: **design 89.28% (10,980 / 12,298)**
- Execution: **59.44% (7,310 / 12,298, with Ghost)**; without Ghost **50.83% (6,251)**

<a id="5-再現手順"></a>

## 5. Reproduction procedure

```sh
python3 tools/behavior_coverage.py --update --require-source-reviewed \
  --write-baseline --reason 'denominator review'
python3 tools/requirement_matching.py --update
python3 tools/suite_stats.py --update
python3 tools/suite_catalog.py --update
python3 tools/coverage_depth.py --update
python3 tools/behavior_coverage.py --check --require-source-reviewed
python3 tools/requirement_matching.py --check
python3 tools/suite_stats.py --check
python3 tools/suite_catalog.py --check
python3 tools/coverage_depth.py --check --minimum-tests 2
python3 generators/generate.py --check
```

<a id="6-限界"></a>

## 6. Limits

- The approval is an AI review, not independent approval by a person.
- Three rows have no source in blocks.
- 31.4.4 includes a choice of policy that treats simultaneous edges as a precondition violation.
- Four candidates (5 rows) were kept without merging. For `37.85`, a witness still has to be added.
- The Ghost evidence was added by parallel work and is outside this review.
