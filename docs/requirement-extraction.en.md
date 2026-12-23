<a id="ieee-1800-2023-全要求の洗い出し結果"></a>

# IEEE 1800-2023: results of extracting every requirement

[English](requirement-extraction.en.md) / [日本語](requirement-extraction.md)

On 2026-10-22, the review of every clause of the supplied standard and the registration of its requirements were completed. Statements that are inconsistent within the standard were recorded as well, and the re-examinations of 2026-10-24 and 2026-10-28 resolved the interpretation holds. On 2026-10-28, 21 duplicate rows were merged and the denominator was approved. Mapping tests to all requirements continues.

<a id="確認範囲と結果"></a>

## Scope and results

- Clauses 1–41 and Annexes A–Q: **1,740/1,740 clauses (100%)**.
- Normative part: **1,703/1,703 clauses (100%)**. The 37 informative clauses have been reviewed too.
- Source blocks: **15,846/15,846 (100%)**, classified as requirements, headings, explanations, examples or references to other clauses.
- Registered: **12,332 rows (approved denominator)**. The extraction ended with 12,319 rows: 12,214 added to the initial 105. The denominator review merged 21 duplicate rows, giving 12,298. Rows that mixed an accepted and a rejected form were then split: 7 on 2026-11-14 and 27 on 2026-11-15.
- Interpretation holds: **0**. Of the initial 46 questions (42 clauses, 49 rows), 27 were resolved on 2026-10-24 and the remaining 19 (20 clauses, 21 rows) on 2026-10-28. See the [record of interpretations and re-examinations](requirement-extraction-notes.en.md).
- Normative clauses without an interpretation hold: **1,703/1,703 clauses (100%)**.
- Approval of the denominator: `approved` (2026-10-28, AI review; not an independent review or approval by a person). See the [grounds and limits of the approval](denominator-review-20261028.en.md).

The scope also includes the introductory text of parent headings, footnotes, the alternatives and omission conditions of the grammar, table values, the relations and multiplicities of VPI diagrams, the types and return values of APIs, the boundaries of formulas, and C headers and algorithms. Places that could be misread from the text alone, such as formulas, figures and tables, were also compared with images of the PDF, and the method of checking is recorded in the audit ledger. Clause 41 was confirmed to describe only a removed feature, with no current behavior. The informative Annexes D, E, O, P and Q are not in the denominator of normative requirements. For Annex C, the overview and the text differ on whether it is normative; the text, which says normative, was followed.

<a id="2026-10-24の台帳見直し"></a>

## Ledger review of 2026-10-24

Rows that had been registered in a form that tests cannot observe were changed to an observable form without changing their meaning. The requirement IDs and source blocks stayed the same, so the number of rows (12,319) did not change. Because the text and kind of requirements changed, the identifier of the denominator (SHA-256) was updated, and the baseline was rewritten with a reason.

- **503 rows on reserved words**: 248 rows of Annex B, 248 rows on the words reserved in each edition in 22.14.x, and 7 rows on the set of each edition (6 VERSION-SET rows and NOCONFIG-BASE).
  - That a word "is reserved" can be observed only by its rejection when the spelling is used as an unescaped identifier. The kind was therefore changed from a positive case to a standard-violation test (5.6).
  - The set of keywords without `begin_keywords` is implementation-dependent (22.14), so these rows are written as a rejection inside a region that names the edition.
  - The second half of the Annex B rows (the rules for naming an edition and for escaped identifiers) overlaps existing rows of 5.6.1 and 22.14 and is left to those rows.
  - The row of 22.14.9 that says "1800-2017 and 1800-2023 add no new reserved words" was not changed, because it contains a condition that is hard to observe.
- **46 questions on interpretation hold**:
  - 27 were judged to have decisive grounds inside the standard and were resolved. The grounds are normative headers (Annexes I/K/M), definitions of APIs, syntax and tables, and formulas that can be restored consistently with the text or with other expressions that define the same concept.
  - The requirements of the resolved questions were rewritten with the adopted interpretations, and 22 clauses were completed.
  - An analysis agent made each decision, and a separate verification agent tried to refute it. These are not official corrections or interpretations by IEEE.
  - At this point, 19 questions where normative statements really conflict stayed on hold. The decision at the time on each question is kept in the [record of interpretations and re-examinations](requirement-extraction-notes.en.md).

<a id="2026-10-28の分母レビュー"></a>

## The denominator review of 2026-10-28

The interpretation of the remaining 19 questions (21 rows) was resolved from the grounds in the text or by an explicit choice of policy. 21 duplicate rows were merged, sources in blocks were restored for 89 of the initial rows, and the 12,298 requirements were approved as the denominator. Three rows are kept with a clause as their only source. The adopted interpretations, the possible duplicates that were kept and the limits of the sources are described in the [denominator review](denominator-review-20261028.en.md).

The 100% above is the share of the clauses and blocks of the standard that have been read and classified. It does not mean 100% test coverage of all behavior in the standard.

The rows include repeated occurrences of the same requirement in other clauses, verification items for separate conditions, and specific observation cases from the first phase. The 12,319 rows at the time of the extraction were a provisional count. The approved denominator is 12,332 rows: the 12,298 rows left after duplicates were merged, plus the 34 rows from the splits of 2026-11-14 and 2026-11-15. All of the 12,214 rows added by the extraction are linked with source blocks in both directions. Of the initial 105 rows, 92 had only a clause as their source; they were checked in the denominator review described above.

The `denominator_review.state` of `coverage/behaviors.json` is `approved`. Reading every clause does not by itself approve the denominator of the behavioral coverage of the whole standard. If a new interpretation hold arises, stop approving mappings for its row and return the clause to `in_progress`. The states of the source review, the approval of the denominator, the test mappings and the confirmed execution are shown separately.

When the extraction was finished, before more existing tests were matched, 94 rows had test mappings and 85 had recorded passes for the current inputs. An unconfirmed mapping does not mean that no existing test contains the case. This work added no tests. See the [current design coverage and confirmed execution by environment](behavior-coverage-summary.en.md).

<a id="保存先と更新"></a>

## Where the results are kept, and how to update them

- [Requirement ledger](../coverage/behaviors.json): stable IDs, behavior, acceptance criteria, whether normative, sources and test mappings.
- [Source audit](../coverage/requirement-audit.json): classification of all clauses and blocks, their mapping to requirements, and how figures and tables were checked.
- [Source index](../coverage/requirement-source-index.json): hashes of the original, of each clause and of each block, with physical pages and line positions.
- [Clause ledger](../coverage/standard-sections.json): normative or informative, the state of each clause and the grounds of the review.
- [Record of interpretations and re-examinations](requirement-extraction-notes.en.md): sources and effects of the 46 questions, and a guide to the decisions of 2026-10-24 and 2026-10-28.
- [Management procedure](../coverage/README.en.md): how to map tests, update evidence and manage the denominator.

The original is `IEEE_Std_1800-2023_SystemVerilog.pdf` in a source directory outside the repository (by default `IEEE_1800-2023_SystemVerilog` next to the repository; the environment variable `IEEE1800_SOURCE` changes it). Positions refer to the 1,354 pages of the PDF. No cache of the text of the standard is copied into the repository.

Commands for the check:

```sh
python3 tools/behavior_coverage.py --check --require-source-reviewed \
  --verify-source ../IEEE_1800-2023_SystemVerilog
python3 tools/import_standard_sections.py ../IEEE_1800-2023_SystemVerilog --check
python3 -m unittest discover -s tools -p 'test_behavior_coverage.py'
python3 -m unittest discover -s tools -p 'test_requirement_audit.py'
```

CI also requires that every clause has been reviewed, and uses the baseline to detect a change that drops a reviewed clause. `--require-complete` demands all of these: interpretations, denominator, test mappings and successful execution. The interpretations and the denominator are approved, but requirements without a mapping or a recorded pass remain, so it currently fails as intended. The audit was done by an AI. A successful mechanical check proves neither that the interpretation of the standard is correct nor that an independent person approved it.
