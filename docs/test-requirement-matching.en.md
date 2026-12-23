<a id="既存テストと規格要求の照合"></a>

# Mapping of the existing tests to the standard's requirements

[English](test-requirement-matching.en.md) / [日本語](test-requirement-matching.md)

[Summary of requirement coverage](behavior-coverage-summary.en.md) / [Matching ledger of all tests](../coverage/test-matching/) / [Problems found by the content review](existing-test-matching-review-20261022.en.md)

For all 23178 tests, candidate requirements were listed from the clauses that each test cites. 7487 tests have a registered mapping that is based on their stimulus and expected result; 15691 tests have none.

The mapping of all tests on the basis of what they verify is not complete. The candidates are listed automatically. A candidate is not an approved mapping. The number of registered tests counts tests that are mapped to at least one requirement. It is not the number of tests whose whole content has been reviewed. Further observations of the same test, and further tests that verify the same requirement, are recorded step by step.

<a id="台帳の読み方"></a>

## Reading the ledger

- `registered_requirement_ids`: requirements mapped after the stimulus and the expected result were checked. The evidence, the reviewer and the date are in `checks` of `behaviors.json`.
- `collective_requirement_ids`: the test takes part in a requirement that several tests cover together. Such a test alone does not verify the whole requirement; every test of the given group has to pass.
- `unapproved_candidate_ids`: candidates whose clause is cited by the test and whose kind (positive or standard violation) is the same. Nothing is counted as mapped on the basis of a name or a citation alone.
- `interpretation_pending_ids`: requirements of the cited clauses whose interpretation is on hold. They are kept apart from the candidates for approval.
- `different_case_kind_ids`: requirements of the cited clauses whose kind (positive or standard violation) differs from that of the test. If a requirement row contains several conditions, check also whether it has to be split.
- `broader_citations`: cited clauses that also have requirements in their subclauses. Even without a direct candidate, this does not mean that the test is irrelevant.
- `inputs_sha256`: the identifier of the inputs from which the candidates were made. If the test, the expected output or a helper file changes, the test is matched again.

Do not take a requirement without a candidate, or a test without a mapping, as evidence that no test exists. A test is not mapped to a whole requirement if it observes only part of a compound requirement, lacks a necessary boundary condition, has a wrong expected value or gives a stimulus that violates the standard.

<a id="対応を保留した理由"></a>

## Reasons for deferred mappings

For 1493 tests, the range that was checked and the decision are recorded in the [ledger of review decisions](../coverage/test-matching-reviews.json). These are decisions about a limited range, not the number of tests that have been reviewed completely. They are not used to register a mapping or to raise the coverage. The input hashes, the quoted rationale and the requirement IDs are checked, so that a decision cannot be reused after a change.

- `citation_refinement`: 192 tests.
- `compound_requirement`: 176 tests.
- `oracle_issue`: 240 tests.
- `partial_observation`: 2292 tests.

<a id="章別の登録状況"></a>

## Registered mappings by chapter

- ch3: 166 tests in all, 101 with a registered mapping, 65 without one.
- ch4: 487 tests in all, 134 with a registered mapping, 353 without one.
- ch5: 533 tests in all, 349 with a registered mapping, 184 without one.
- ch6: 1881 tests in all, 475 with a registered mapping, 1406 without one.
- ch7: 2573 tests in all, 365 with a registered mapping, 2208 without one.
- ch8: 648 tests in all, 266 with a registered mapping, 382 without one.
- ch9: 775 tests in all, 187 with a registered mapping, 588 without one.
- ch10: 1353 tests in all, 169 with a registered mapping, 1184 without one.
- ch11: 3773 tests in all, 425 with a registered mapping, 3348 without one.
- ch12: 440 tests in all, 125 with a registered mapping, 315 without one.
- ch13: 813 tests in all, 178 with a registered mapping, 635 without one.
- ch14: 205 tests in all, 79 with a registered mapping, 126 without one.
- ch15: 218 tests in all, 64 with a registered mapping, 154 without one.
- ch16: 897 tests in all, 642 with a registered mapping, 255 without one.
- ch17: 145 tests in all, 90 with a registered mapping, 55 without one.
- ch18: 307 tests in all, 212 with a registered mapping, 95 without one.
- ch19: 260 tests in all, 190 with a registered mapping, 70 without one.
- ch20: 1091 tests in all, 155 with a registered mapping, 936 without one.
- ch21: 1296 tests in all, 191 with a registered mapping, 1105 without one.
- ch22: 1332 tests in all, 1159 with a registered mapping, 173 without one.
- ch23: 624 tests in all, 216 with a registered mapping, 408 without one.
- ch24: 235 tests in all, 43 with a registered mapping, 192 without one.
- ch25: 289 tests in all, 104 with a registered mapping, 185 without one.
- ch26: 273 tests in all, 59 with a registered mapping, 214 without one.
- ch27: 295 tests in all, 48 with a registered mapping, 247 without one.
- ch28: 423 tests in all, 262 with a registered mapping, 161 without one.
- ch29: 148 tests in all, 62 with a registered mapping, 86 without one.
- ch30: 74 tests in all, 72 with a registered mapping, 2 without one.
- ch31: 94 tests in all, 83 with a registered mapping, 11 without one.
- ch32: 83 tests in all, 48 with a registered mapping, 35 without one.
- ch33: 112 tests in all, 61 with a registered mapping, 51 without one.
- ch34: 59 tests in all, 59 with a registered mapping, 0 without one.
- ch35: 492 tests in all, 191 with a registered mapping, 301 without one.
- ch36: 105 tests in all, 90 with a registered mapping, 15 without one.
- ch37: 304 tests in all, 285 with a registered mapping, 19 without one.
- ch38: 278 tests in all, 169 with a registered mapping, 109 without one.
- ch39: 51 tests in all, 43 with a registered mapping, 8 without one.
- ch40: 46 tests in all, 36 with a registered mapping, 10 without one.

<a id="更新検査"></a>

## Update and check

```sh
python3 tools/requirement_matching.py --update
python3 tools/requirement_matching.py --check
```

`--check` detects a ledger that is out of date because inputs or mappings have changed. Tests without a mapping do not make the check fail.
