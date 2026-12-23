<a id="既存テストの要求照合代入系の続行結果2026-10-23"></a>

# Existing-test requirement mapping: assignment continuation results (2026-10-23)

[English](existing-test-matching-review-20261023.en.md) / [日本語](existing-test-matching-review-20261023.md)

> The counts, percentages and hold states in this document are those at the time of each piece of work.
> For the current values, see the [generated summary](behavior-coverage-summary.en.md); for the approval history of the denominator and the interpretations,
> see the [results of the requirement extraction](requirement-extraction.en.md).

[Current coverage](behavior-coverage-summary.en.md) / [Matching ledger of all tests](test-requirement-matching.en.md) / [Findings from previous rounds](existing-test-matching-review-20261022.en.md)

This document records the matching of assignments at the point of 680 tests and 574 requirement rows. For what followed, see [Subroutine continuation results](existing-test-matching-subroutines-20261023.en.md) and, most recently, [Continued expression and arithmetic results](existing-test-matching-expressions-20261023.en.md).

<a id="対応登録の進捗"></a>

## Mapping-registration progress

Compared the existing stimulus and expected output against the supplied IEEE 1800-2023 text, focusing on assignments, NBA, delays, procedural continuous assignments, initialization, assignment patterns, and unpacked array concatenation.

- Tests with registered mappings: increased from 637 to 680 (added 43 of the 3,912 total tests).
- Mapped requirement rows: from 533 to 574 (41 added). There are 76 new mapping rationales.
- Execution-verified requirements: 483 → 509 rows.
- Provisional requirement coverage (test design): 4.66% (574/12,319). Provisional verified-execution rate: 4.13% (509/12,319).
- Confirmed values: both design and execution are still undetermined. Denominator approval, semantic deduplication and resolution of interpretation issues remain outstanding.
- Tests without even one registered mapping: 3,232. The mapping based on the verification content of all tests is not complete.

The registered test count is the number of tests with at least one observation mapped to a requirement. It does not mean that all observations and requirements of the 680 tests were examined closely. Of the 41 added rows, 15 have no record of an acceptable pass result, so only their design mappings are registered.

Test bodies, expected values, citations, runners and requirement definitions were not changed this time. Compared the saved execution results for Icarus 13.0 / Verilator 5.052 against the current input hashes. This does not report a new run of the simulators, and known mismatches and unsupported cases are not counted as successes.

<a id="登録した主な観測"></a>

## Main registered observations

- Capture of the old right-hand side in NBA, pre-update values, continued procedural execution during delay/event waits, and scheduling order for the same update time.
- Stimulus that changes the index after scheduling distinguishes NBA target capture from target evaluation when a blocking delayed assignment resumes.
- Event waits resume within the same time step after an NBA update.
- Procedural assign overrides ordinary assignments; after deassign, the value persists, stops following inputs, and ordinary assignments resume.
- Short-pulse cancellation by inertial delay, composition of net/driver delays, and net delays from module outputs.
- Declaration initialization is not a continuous driver; initial values at procedural start; sign/zero extension.
- The assignment context of a function return, a static cast, and pattern items other than default.
- Array-concatenation item expansion order, empty concatenations, context differences between string and array concatenation, and expansion of typed array items.

For net-delay requirements, 2 tests covering a continuous-assignment driver and a module-output driver were used as set-level evidence. Require both to succeed in the same run; one succeeding alone does not make the entire row execution-verified. Requirements with set-level evidence total 13 rows.

<a id="m09論理値だけでは駆動強度を検証できない"></a>

## M09: logical values alone do not verify drive strength

Tests: [test_strength_ops.sv](../tests/ch10/test_strength_ops.sv), [test_strength_edge_cases.sv](../tests/ch10/test_strength_edge_cases.sv).

Although strong/weak/pull and similar strengths are specified, each net has one driver and observations cover only logical 0/1. For example, a wrong implementation that treats weak as strong gives the same output. Either drivers of different strengths have to compete on the same net, or the strength itself has to be observed. highz0 / strong1 in strength_ops also observes only an input of 1 and does not check that the result becomes z when given 0. They were not mapped to the whole of the requirements that verify the meaning of strengths.

<a id="m10テスト名表示と実際に検査する代入動作の違い"></a>

## M10: the test name and display differ from the assignment behavior actually tested

T18 in [test_ct_assignment_complex.sv](../tests/ch10/test_ct_assignment_complex.sv) displays `packed NBA`, but the actual statement is the blocking assignment `nba_packed = 16'hBEEF`. To verify NBA, use `<=` and separately observe values before and after updating. This finding concerns T18 only and does not question the other NBA scenarios of the same file.

[test_nba_complex_lhs_extended.sv](../tests/ch10/test_nba_complex_lhs_extended.sv) uses variable index idx but does not change it between scheduling and update. An incorrect implementation that evaluates the index at update time writes to the same location. The observation is therefore registered only for the legal LHS form, not as confirmation of when the target is captured.

Multiple NBA to nonoverlapping slices in [test_nba_part_select.sv](../tests/ch10/test_nba_part_select.sv) and [test_nba_complex_lhs.sv](../tests/ch10/test_nba_complex_lhs.sv) also give the same final value when update order is reversed. Mapped preservation of ordering to the same destination using another test with overlapping updates.

<a id="m11明示deassign後の再接続はassignによる暗黙の置換を実行しない"></a>

## M11: reconnecting after an explicit deassign does not exercise implicit replacement by assign

Tests: [test_assign_deassign_2.sv](../tests/ch10/test_assign_deassign_2.sv), [test_assign_proc.sv](../tests/ch10/test_assign_proc.sv).

Both explicitly deassign before a new assign. To test 10.6.1's rule that assign releases/replaces an existing assign, apply a new assign while the old one remains active, then change both right-hand sides and verify that the old connection is broken. Keep this distinct from valid observations of retention after explicit deassign and resumption of ordinary assignment.

<a id="m12値や時刻を観測しないシナリオの扱い"></a>

## M12: handling scenarios that observe neither values nor times

Test7 and Test10 in [test_assign_edge_cases.sv](../tests/ch10/test_assign_edge_cases.sv) display fixed PASS after repeatedly changing the inputs or selector, without reading the output value. The same expected output can be produced without implementing the propagation in these 2 scenarios. Output after each change must be checked directly.

The delay1 check in [test_continuous_assign_2.sv](../tests/ch10/test_continuous_assign_2.sv) observes only the old value at #0 and the new value at #2. This cannot confirm a delay of exactly one unit. The timed transition sequence of another rise/fall delay test was registered with the requirements for propagation delay and cancellation of short pulses.

Likewise, a test that reads the net after waiting #1 after release was not taken as complete evidence that the net returns immediately. Also recorded that driving only one alias side does not verify bidirectionality, and not changing the right-hand side during force does not verify continuous reevaluation.

<a id="保留理由と検査"></a>

## Reasons for deferral and checks

This round added 38 decisions with a limited scope for 37 tests, bringing the [ledger of review decisions](../coverage/test-matching-reviews.json) to 94 decisions for 90 tests. It keeps evidence strings and input hashes for partial observations, compound requirements, insufficient citations, and related issues. Deferred decisions are not added to coverage or counted as completed reviews of entire files.

Verified that 12,319 requirement definitions, the denominator identifier, and standard-material hashes are unchanged. Checks also cover 74 tests of the management tools, consistency between mapping rationales and execution evidence, and consistency of generated files and metadata.
