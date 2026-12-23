<a id="修正後の再レビュー2026-10-22"></a>

# Follow-up review after fixes (2026-10-22)

[English](test-content-review-followup-20261022.en.md) / [日本語](test-content-review-followup-20261022.md)

> These are the results of a review of the commits listed below.
> For the later fixes and the remaining work, see the [corrections derived from the Nightly](nightly-suite-corrections-20261027.en.md) and the [test-side fixes](test-side-fixes-20261028.en.md).

<a id="結果"></a>

## Result

Scope: `5859a575f0801c0a658a8851b37c2619f648ce02`. Compared fix commit `5c1104e` with previously reviewed `c118d54`.

**The corrections of the errors reported as F01–F11 in the previous review were confirmed. F12 is only partly resolved, and the following 3 points remain.** Test bodies are unchanged.

The primary source, as in the previous review, is the PDF of the specified IEEE Std 1800-2023 and the text extracted from it. This second review covers the corrections and related places; it does not repeat the manual review of all 3,801 tests or the full runs with both simulators.

<a id="残る指摘"></a>

## Remaining findings

<a id="r01-clocking出力の駆動前観測を削除したためoutput-skewを検証できなくなった"></a>

### R01: removing observations before clocking-output driving prevents verification of output skew

Scope:

- [test_program_clocking_output.sv:26](../tests/ch24/test_program_clocking_output.sv#L26)
- [test_program_clocking_default_skew.sv:30](../tests/ch24/test_program_clocking_default_skew.sv#L30)

Removing initialization of the receiving variable resolved the prohibited mixture of driving methods reported in the earlier F03. However, instead of giving the initial value at the driving side, the observation of `q` before the drive was removed. Both first observe `q` at time 8 and therefore cannot confirm that the clocking event at time 5 drives the value at time 7 after output skew #2.

**Reproduction:** made temporary copies of each source and replaced `output #2 q` with `output #0 q`, or `default input #1 output #2` with `default input #1 output #0`. With the original expected output unchanged, both were run with the existing runner for Verilator 5.052, and **both passed**. These tests pass even on implementations ignoring output delays.

**Rationale:** the behavior of output skew in **14.3 and 14.16**. Both test descriptions also identify this delay as a verification target. The test of the default skew still checks input sampling, but no longer checks the output delay.

**Proposed fix:** initialize the program-side output variable to 0 using a standard-compliant method, restoring the observations 0 at time 6 and 1 at time 8. Do not restore the initialization in the declaration of the receiving variable. If the driving side is not to be initialized, prepare another stimulus that produces a known output value before the observation starts.

<a id="r02-coverageが利用できない適合ケースを不合格にしてしまう"></a>

### R02: incorrectly fails a conforming case where coverage is unavailable

Test: [test_coverage_definition_control.sv:91](../tests/ch40/test_coverage_definition_control.sv#L91), line 94 in the same source.

The corrected version requires `start_u1 == SV_COV_OK && max_u1 > 0` and similar conditions. However, 40.3.2.1, Table 40-1 (p. 1158) specifies the cases where START returns NOCOV or PARTIAL. 40.3.2.2 and 40.3.2.3 also allow a query result of 0 when coverage is not available. These are different from ERROR. The test specifies no prerequisite to enable toggle coverage before running, and source lines 23–25 explicitly permit implementations without coverage.

**Reproduction:** in a temporary copy, replaced STOP / RESET with OK, START with NOCOV, and all queries with 0. This is a combination of return values meaning "no coverage" that Table 40-1 and the query API permit. Executing the remaining stimuli and checks with Icarus 13.0 gave 1 for the first 2 lines and **0** for the last 2 lines, which differs from the expected output.

**Proposed fix:** determine availability from the return value of CHECK or START, and distinguish NOCOV/PARTIAL from ERROR. Require actual changes in configurations supporting collection; mark behavioral verification as unperformed where collection is unavailable. If toggle coverage is always required, the runner must define how to enable it and the execution prerequisites, and the source description must agree.

<a id="r03-u2のcoverage照会が常にerrorでも依然として全判定が合格する"></a>

### R03: all checks still pass even if u2 coverage queries always return ERROR

Test: [test_coverage_definition_control.sv:63](../tests/ch40/test_coverage_definition_control.sv#L63), lines 69, 81, and 94 of the same file.

Comparing operation return values with OK resolved the previous false pass where all API could be ERROR. However, the test does not check that the queried value differs from ERROR, leaving a possible false positive from `-1 == -1` in the before/after comparison of u2.

**Reproduction:** in a temporary copy, set every control to OK and get_max to 8, replace the 6 queries of u1 successively with `1, 0, 0, 0, 0, 1`, and replace every query of u2 with `SV_COV_ERROR` (-1). Running with Icarus 13.0 gave **the original expected output, with all 4 lines still 1**. Although the coverage value for u2 has never been obtained correctly, the checks “reset does not change u2,” “both remain unchanged while the definition is stopped,” and “u2 remains stopped after starting u1” pass.

**Rationale:** in **40.3.2.2 and 40.3.2.3**, -1 indicates a query error, not a coverage value suitable for numeric comparison. It needs a treatment different from that of R02’s NOCOV / PARTIAL.

**Proposed fix:** check error values from all queries before comparison. In particular, check that a value is unchanged only after confirming that both values of c2/c2_after, u2_before/u2_after and x2_before/x2_after are valid. The return values of start_all and stop_all should also be checked, not just stored.

<a id="前回指摘の対応確認"></a>

## Follow-up on previous findings

- F01: moved procedural assign to a part-select into a ch10 negative test. The rejection that is required on line 25 agrees with the place of pyslang's diagnostic.
- F02: explicitly imported required names at the export source. Matched on both simulators.
- F03: removed output-destination initialization. The prohibited mixture is resolved. However, the test detects less than before (R01).
- F04: added to the program an initial that lives longer than the time of the observation.
- F05: renamed the reserved word before to value_before.
- F06: added an explicit clock to expect. The missing-clock diagnostic is resolved.
- F07: moved the return of fast_ok to 51, consistent with the failure at 42. A minor point: the comment on the final `#20 $finish` still says 60, but the actual end time is 71.
- F08: in 9 C files, the string is copied before the next call of vpi_get_str. The reproduction of module binding with a shared buffer now also gives 1 in all 3 expected lines.
- F09: changed sv_wait_level to automatic.
- F10: changed the time at which the setup notifier reports to 10.
- F11: corrected recrem/removal event ordering, SDF annotation targets, and expected values.
- F12: the false positive when every control returns ERROR is resolved. R02 and R03 remain.

<a id="確認結果と限界"></a>

## Findings and limits

- Executed corrected oracle-backed tests: Icarus 13.0 matched 3/3, and Verilator 5.052 matched 6/6.
- The checks of suite_stats, generated tests, suite_catalog, and coverage_depth were successful.
- Metadata validation: 3,801 total, 0 new, 378 known, 0 resolved.
- Analyzed 15 modified SV cases using pyslang 12.0.0. Verified expected negative-test diagnostics. As before, known checker-package-context clock-inference diagnostics are not reported as findings solely on this analyzer's diagnosis.
- The syntax check of all 208 C files gave 0 errors and 1 warning, for an unused variable that existed before.
- R01–R03 were reproduced with temporary copies; the tests in the repository were not changed.
- For advanced checkers, coverage API, SDF timing checks, and similar cases whose sole oracle is the standard, the fixes do not establish independent execution verification on the existing 2 simulators.
