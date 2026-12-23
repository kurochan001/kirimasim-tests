<a id="テスト側の失敗と-issue-619-の修正2026-10-28"></a>

# Test-side failures and fixes for Issues #6 to #19 (2026-10-28)

[English](test-side-fixes-20261028.en.md) / [日本語](test-side-fixes-20261028.md)

> The counts, percentages and hold states in this document are those at the time of each piece of work.
> For the current values, see the [generated summary](behavior-coverage-summary.en.md); for the approval history of the denominator and the interpretations,
> see the [results of the requirement extraction](requirement-extraction.en.md).

This records corrections to test-side failures whose assessment was recorded by `docs/test-failure-triage-20261028.md`, based on the clauses of IEEE 1800-2023. The runner-side #13 / #14 is in `docs/runner-selection-20261028.md`.

<a id="1-修正した-issue"></a>

## 1. Fixed issues

| Issue |Target|Primary fixes|
|---:|---|---|
| #6 |5 checker tests|Initialize the checker variable at declaration, and move the `initial` assignment to `assign`/`always_comb`/`always_ff`. Move `int acc;` to the checker body|
| #7 |Deferred assertions: 3 tests|Replace the assignment in the action with a call of a `void` function in the checker body (16.4.1)|
| #8 |Severity / clocking: 5 tests|Change the regex to accept severity words either before or after the filename and line number|
| #9 |`$readmemh` 1 test|Changed expected values to the standard's behavior: warn for out-of-range start/finish and leave memory unchanged. `:oracle: spec`|
| #10 |specparam / program / checker delays: 3 tests|Move specparam to generate conditions, access program signals through output ports, and change checker delay displays to `final`|
| #11 |VPI C: 1 file|Correct `%s` in `vpi_printf` to `%d`|
| #12 |3 VCD tests|The index range of `$var` is optional; type and size are checked strictly, and the range may only be absent or as declared|
| #15 |Grammar: 6 tests|Rewrite `matches` using the standard's correct `cond_predicate` form; correct the word order in `wildcard bins`; avoid the reserved word `cell`|
| #16 |9 tests|Change multiclock to `\|->`/`##0`; rand constraints, quoted includes, modports, modules inside interfaces, a packed union for `$bits`, and `extern virtual`|
| #17 |6 tests|Move `$future_gclk` into a property expression; `local` formal, virtual interface port, `out`→`output`, and soft packed union|
| #18 |4 tests|Remove real / shortreal / event from array queries (outside 20.7's scope)|
| #19 |1 test|Remove empty-matching `1'b1[*]` from the property|

Changed 46 test files in total (#11 changes C only). No tests were added or removed. The expected output changed for #9, #12, the ch6 test of #16, and `test_sequence_local_formal_assignment` of #17. In the other tests the design was corrected to code that is legal under the standard, and the expected values stayed the same.

<a id="2-検証"></a>

## 2. Verification

- `python3 tools/lint_metadata.py`: 7,740 tests, 0 new issues (396 known).
- Executed 46 modified tests with locally built Icarus Verilog 13.0: 8 pass and 38 known (because `:oracle:` is not 13.0, or Icarus does not implement checkers or related features). 0 failed.
- Ran all 7,472 tests with Verilator 5.052: all 2,171 tests with a Verilator oracle passed. The remaining 5,301 are known; 0 failed.
- For grammar cases #15 / #16 / #17, a subagent also confirmed the absence of syntax and semantic errors with pyslang 12.1.0 `--std 1800-2023`.
- The actual test of #11 still ends with a different exit 139 while the unreleased simulator enumerates VPI typedefs. The part corrected for `%s` is resolved; what remains is an existing defect of the simulator.

<a id="3-実行証跡とカバレッジ"></a>

## 3. Execution evidence and coverage

Existing execution evidence becomes stale because the changed tests have new input hashes. Reran the 46 modified tests on Icarus 13.0 and Verilator 5.052, and added the following evidence.

- `coverage/results/issues-20261028-icarus13.json` (46 tests)
- `coverage/results/issues-20261028-verilator.json` (all 7,472 tests)

Aggregate result (`coverage/behavior-summary.json`):

|Metric|Before|After|
|---|---:|---:|
|Register line (denominator)| 12,298 | 12,298 |
|Requirement mappings| 10,980 | **10,979** |
|Unsupported| 1,318 | **1,319** |
|Verified execution| 7,309 | **7,324** |
|Test mapping rate across the standard| 89.28% | **89.27%** |
|Verified-execution rate across the standard| 59.43% | **59.55%** |
|Snapshot of adoption| 39 | **41** |

The requirement mapping count decreased by one row because the mapping for `SV2023-A.10-EXTRACT-FOOTNOTE-30` (matches binds more tightly than `&&` / `||`) was removed. `matches` is `cond_pattern` and cannot be an expression operand, so this claim cannot be expressed in a standard-compliant test. Added evidence from the full Verilator run increases execution-verified requirements by 15 rows net. The evidence of Ghost from before the change has become stale for the changed tests, and Ghost has not been rerun.

<a id="4-台帳の来歴更新"></a>

## 4. Updating ledger provenance

The following ledgers were updated because the inputs of the tests changed.

- `coverage/behaviors.json`: updated `inputs_sha256` in 118 checks, the evidence anchors in 40 and the observation in 2. One mapping of A.10 was removed.
- `coverage/test-matching-reviews.json`: updated `inputs_sha256` in 16 reviews and the evidence anchors in 2. The explanations for `$readmemh` and for the local formal of a sequence were revised to match the new observations.
- `coverage/behavior-baseline.json`: the reason for the changes above is recorded in `reason`.

Replaced evidence anchors in `behaviors.json` with strings actually present in the modified tests. The only changes to the meaning of a mapping (its observation target) were the A.10 above, removal of real in 20.7, the packed union in 6.24.1, and the expected-value change in `$readmemh`.

<a id="5-残る限界"></a>

## 5. Remaining limitations

- The simulator-side VPI defect in #11 (139 termination during typedef traversal) is a separate issue.
- No available simulator supports the checkers/SVA of ch16, the interfaces of ch25 or the tagged/soft unions of ch6/ch7; their expected values are spec-only, derived from the standard.
- For #16, changed ch22 to a quoted include plus `:incdirs:` because the search locations for angle-bracket includes are implementation-dependent. This test does not observe whether the angle-bracket form itself is accepted.
- For #6, `output int y2` now consistently uses declaration initializer 6; the "+1 from 5" of the old test is no longer observed. The form in which an output port is initialized in its declaration is kept.
- An independent review by a person has still not been carried out.

<a id="6-関連"></a>

## 6. Related

- [Coverage Gap Survey and Additional Test Candidates](coverage-gap-recommendations-20261029.en.md)
