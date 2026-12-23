<a id="既存テストと規格要求の照合"></a>

# Comparison of existing tests with the standard requirements

[English](test-requirement-matching.en.md) / [日本語](test-requirement-matching.md)

[Requirement-coverage aggregation](behavior-coverage-summary.en.md) / [Comparison ledger for all tests](../coverage/test-matching/) / [Content check errors](existing-test-matching-review-20261022.en.md)

The reference candidates are listed from the citation section for all 23178 tests. The test which has registered the demand response based on stimulus and expected result is 7487 tests, and the test which is not registered is 15691 tests.

The mapping based on the verification content of all tests is not complete. The list of candidates is an automatic process and does not represent approval of the match. The number of registered units is the number of units that correspond to at least one requirement, and not the number of completed verification of each test. Multiple observations of one test and the response of another test verifying the same requirement are recorded in sequence.

<a id="台帳の読み方"></a>

## Reading the daisho

- `registered_requirement_ids`: requirement registered by verifying stimulus and expected result. The evidence and reviewer and date are in `checks` of `behaviors.json`.
- `collective_requirement_ids`: Participation in a request that is shared by multiple tests. The test alone does not verify the entire requirement, but requires all successes of the specified group.
- `unapproved_candidate_ids`: candidates that match the citation section and the distinction of normal system/standard violation. The name and quotation are not supported.
- `interpretation_pending_ids` : Interpretation reserved for the quoted section. The authorization objects are separated from the coverage.
- `different_case_kind_ids`: Items that agree in the citation section but have different distinctions of normal system/standard violation. If the request line contains multiple conditions, it will also check whether the request needs to be split.
- `broader_citations`: The subsection of the citation section is also required. Even if there is no direct candidate, the test is not considered irrelevant.
- `inputs_sha256` : The identifier of the input that created the match candidate. If the test, expected value, and auxiliary file change, the reference is re-established.

Do not treat a requirement without a candidate or an unregistered test as evidence that the test does not exist. Tests that only observe a part of the complex requirements, tests that lack the required boundary conditions, tests that have errors in the expected values, and tests that give stimuli that violate the specifications, do not meet the entire requirements as they are.

<a id="対応を保留した理由"></a>

## Reasons for retention of response

1493 The range and judgment of the present paper were recorded in [Review judgement table](../coverage/test-matching-reviews.json). This is a record of the scope-limited judgments, not the number of completed reviews of the whole test. This information is not used as information for the corresponding registration or to increase the operation coverage rate. Checks the input hash, the string base, and the request ID, preventing the reuse of the decision after the change.

- `citation_refinement` : 192 item.
- `compound_requirement` : 176 item.
- `oracle_issue` : 240 item.
- `partial_observation` : 2292 item.

<a id="章別の登録状況"></a>

## Registration status by chapter

- ch3 : All 166 tests, registered 101 tests, unregistered 65 tests.
- ch4 : All 487 tests, registered 134 tests, unregistered 353 tests.
- ch5 : All 533 tests, registered 349 tests, unregistered 184 tests.
- ch6 : All 1881 tests, registered 475 tests, unregistered 1406 tests.
- ch7 : All 2573 tests, registered 365 tests, unregistered 2208 tests.
- ch8 : All 648 tests, registered 266 tests, unregistered 382 tests.
- ch9 : All 775 tests, registered 187 tests, unregistered 588 tests.
- ch10 : All 1353 tests, registered 169 tests, unregistered 1184 tests.
- ch11 : All 3773 tests, registered 425 tests, unregistered 3348 tests.
- ch12 : All 440 tests, registered 125 tests, unregistered 315 tests.
- ch13 : All 813 tests, registered 178 tests, unregistered 635 tests.
- ch14 : All 205 tests, registered 79 tests, unregistered 126 tests.
- ch15 : All 218 tests, registered 64 tests, unregistered 154 tests.
- ch16 : All 897 tests, registered 642 tests, unregistered 255 tests.
- ch17 : All 145 tests, registered 90 tests, unregistered 55 tests.
- ch18 : All 307 tests, registered 212 tests, unregistered 95 tests.
- ch19 : All 260 tests, registered 190 tests, unregistered 70 tests.
- ch20 : All 1091 tests, registered 155 tests, unregistered 936 tests.
- ch21 : All 1296 tests, registered 191 tests, unregistered 1105 tests.
- ch22 : All 1332 tests, registered 1159 tests, unregistered 173 tests.
- ch23 : All 624 tests, registered 216 tests, unregistered 408 tests.
- ch24 : All 235 tests, registered 43 tests, unregistered 192 tests.
- ch25 : All 289 tests, registered 104 tests, unregistered 185 tests.
- ch26 : All 273 tests, registered 59 tests, unregistered 214 tests.
- ch27 : All 295 tests, registered 48 tests, unregistered 247 tests.
- ch28 : All 423 tests, registered 262 tests, unregistered 161 tests.
- ch29 : All 148 tests, registered 62 tests, unregistered 86 tests.
- ch30 : All 74 tests, registered 72 tests, unregistered 2 tests.
- ch31 : All 94 tests, registered 83 tests, unregistered 11 tests.
- ch32 : All 83 tests, registered 48 tests, unregistered 35 tests.
- ch33 : All 112 tests, registered 61 tests, unregistered 51 tests.
- ch34 : All 59 tests, registered 59 tests, unregistered 0 tests.
- ch35 : All 492 tests, registered 191 tests, unregistered 301 tests.
- ch36 : All 105 tests, registered 90 tests, unregistered 15 tests.
- ch37 : All 304 tests, registered 285 tests, unregistered 19 tests.
- ch38 : All 278 tests, registered 169 tests, unregistered 109 tests.
- ch39 : All 51 tests, registered 43 tests, unregistered 8 tests.
- ch40 : All 46 tests, registered 36 tests, unregistered 10 tests.

<a id="更新検査"></a>

## Update and check

```sh
python3 tools/requirement_matching.py --update
python3 tools/requirement_matching.py --check
```

`--check` detects the age of the table by changing the input and correspondence. The fact that an unregistered item remains does not in itself fail.
