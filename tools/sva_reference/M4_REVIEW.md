<a id="m4シングルクロックサンプル関数2026-10-26"></a>

# M4: single-clock sampled functions (2026-10-26)

[English](M4_REVIEW.md) / [日本語](M4_REVIEW.ja.md)

The user selected sampled functions for the first M4 extension. All seven audited inputs match their existing expectations: 35 sampled ticks, six assertion action events and 39 output lines. No additional expected-output, test-source or oracle change was needed for M4. M2's ten and M3's 28 tests still match, including M3's separately approved corrections.

[`fixtures/m4_inventory.json`](fixtures/m4_inventory.json) accounts for all 20 legal spec-only candidates at the original M4 milestone that actually called one of these six functions. Seven were evaluated; 13 mixed-feature cases were deferred with source hashes, reasons and evidence. Deferred cases are not successful evaluations or a claim of full sampled-function support. Changed/new unaudited cases report a gap instead of disappearing or being classified from a parser failure.

<a id="2026-10-31-インベントリ更新"></a>

## Inventory update, 2026-10-31

The inventory of that day has 49 legal spec-only sampled-function candidates: the same seven audited matches and 42 explicit deferrals. The newly generated `assertion_sample_visibility` cross contributes 25 spec-only candidates; the other 11 have a fixed Verilator oracle and are outside this spec-only survey. The existing 17 deferrals remain, and each new deferral binds the current source hash and records why an input/report adapter audit is needed.

These crosses store sampled data, a sampled predicate and live data in both action branches, then report the saved fields later in a procedure. M4's approved action adapter handles its audited display/counter protocol; these later reports and interface contexts need a separate adapter and region/dependency audit. The cross generator and its independent timeline checks do not make these M4 matches or additional formal proofs. New/changed unaudited sources still report `unhandled`; the seven-output generation-before-comparison boundary is unchanged.

The integration regressions keep the exact seven generated outputs and matches, check all 42 deferrals, and separately verify that the new 25 are source-bound deferrals whose hash changes become `unhandled`.

Later deferrals are recorded in [`fixtures/m4_deferred.json`](fixtures/m4_deferred.json) as well: the two checker crosses and the nine program crosses of 2026-11-03, three tests that observe the scheduling regions (two of them through PLI callbacks) and one test that calls `$past` and `$rose` in a procedure. On 2026-11-21, `check.py --sampled` reports the same seven matches and 57 deferrals.

On 2026-11-24, M4 independently matched the sampled-expression test with explicitly empty clock arguments. Its stimulus trace and source audit identify one report that executes at 15, 25, 35 and 45. The global-clock test's future-dependent cover actions require a separate region and reporting audit. That run reported eight matches and 58 deferrals.

On 2026-11-29, M4 matched all 64 generated gated-history tests, bringing the totals to 72 matches and 59 deferrals. Each test has one procedural report on each of 12 rising edges. The data and the two gates change between edges, and the report counter only labels the output. Input-only Icarus 13.0 traces confirm the sampled and settled inputs agree at each edge. Source hashes bind the reports, explicit or inferred clocks, operands, depths and declaration defaults. The reference generates the reports before reading any expected output.

<a id="意味論と規範的チェック"></a>

## Semantics and normative checks

The implementation was written from 16.5.1 and 16.9.3 before opening these seven expectations. The supplied PDF was checked at PDF pages 394–395 and 415–419 (printed pages 393–394 and 414–418); declaration/type defaults use 6.8 Table 6-7 and 6.11 Table 6-8. The repository contains paraphrases and test vectors, not copied standard prose.

`sampled.History` evaluates static integral operands independently of property attempts and calls. `$sampled` selects this time step's sampled operand; `$past` selects a strictly earlier tick, filters by its gating expression, and falls back to recursively evaluated declaration/type defaults if history is insufficient. Omitting optional arguments retains their defaults. An explicit clock argument must resolve to the same scalar edge as this history.

`$rose` and `$fell` compare only the least significant bit; x/z to 1 is a rise, and x/z to 0 is a fall. `$stable` and `$changed` compare the whole four-state vector. At the first tick these functions compare against declaration/type defaults. A system-call operand retains its own width and sign before use in the surrounding expression.

The sequence/property engine calls the same history evaluator for Boolean atoms, property if/case selectors and supported sampled disable conditions. Action-only live names are evaluated from a separately audited current-value snapshot, while sampled calls still use the sampled history. An off-clock sampled disable is rejected without a time-step Preponed snapshot. History functions in disable conditions require an explicit clock; `$sampled` does not.

Sixteen normative regressions cover all 16 four-state LSB transitions, upper bit changes, defaults, gating/omissions, independent history, compound operands, signed widths, explicit clocks, action/current separation, temporal operands and failure boundaries. Seven integration regressions check generation before comparison, emit-only independence, projection, NBA snapshots, source/default provenance, keyword boundaries in clock arguments and missing audit entries.

<a id="監査入力と報告スケジュール"></a>

## Audited inputs and report schedules

Four tests call functions in clocked procedures:

- `ch16/test_past_gating_expression`: six ticks; integer input and gating bits change between edges. The tick counter only labels displays. The scalar literal gate array is projected to an indexed expression for Icarus.
- `ch16/test_rose_fell_lsb_four_state`: 18 ticks; the read-only literal vector array is projected to indexed expressions. Inputs change at falling edges, preserving the rising-edge Preponed samples. The counter is report-only.
- `ch16/test_value_change_first_tick`: two ticks; uninitialized/initialized static operands exercise their different default sampled values.
- `ch16/test_sampled_value_functions_with_clocking_event`: three captured ticks; only the source's displays at times 15 and 25 are emitted. Explicit clocks equal the procedural clock. No report changes stimulus or termination.

Three tests read live values in assertion actions:

- `ch16/test_sampled_in_action_block`: one tick, one failure; the NBA assignment has changed live `b` before the failure display, while `$sampled(b)` is 1.
- `ch16/test_sampled_without_clocking_event`: four ticks, four failure actions and a final counter display. Two NBA assignments update live `a`/`b`; the actions only increment a report counter and display values.
- `ch4/test_preponed_sample_observed_before_action`: one tick, one pass action; the selected Preponed `data` is 0 and the live NBA-updated value is 1.

For these exact three sources there are no Reactive writers, action feedback, Re-NBA updates or same-slot glitches of selected inputs. Their settled VCD values therefore equal the live values read by these actions. This is a source-bound scheduling audit, not a general event-region simulation claim. All reporting/action code is stripped before Icarus runs; no simulator assertion or sampled-function result is used by the evaluator.

Whole-source hashes in [`fixtures/m4_cases.json`](fixtures/m4_cases.json) bind these audits. Input caches also bind projected source, declaration types, default sampled values, selected signals, clock/edge and current-value mode. Refreshing all seven input caches with Icarus 13.0 stable reproduced them byte-for-byte. The three NBA/action-read sources were also projected and run with Verilator 5.052; every selected sampled and settled value agreed, with proportional clock timestamps allowing for VCD precision differences. [`fixtures/m4_verilator_input_audit.json`](fixtures/m4_verilator_input_audit.json) binds this input-only check to source/cache hashes. Outputs are all generated before comparison begins.

<a id="残りの境界と使用"></a>

## Remaining boundaries and use

The 13 inputs deferred at the original milestone combine sampled calls with global future functions, two clock histories/inference, automatic variables/const casts, event/sequence methods, procedural assertion queues, checker elaboration, or VPI assertion control. One also needs time-zero VCD edge discovery and user-function evaluation with a live free variable. The exact per-file list, with the later deferrals, is in [`fixtures/m4_deferred.json`](fixtures/m4_deferred.json). This extension does not silently approximate those features.

```sh
python3 tools/sva_reference/check.py --sampled
python3 tools/sva_reference/check.py --sampled --emit-only --json
python3 tools/sva_reference/check.py --sampled --output-dir "$M4_OUTPUT_DIR"
python3 tools/sva_reference/check.py --sampled --refresh-traces \
  --iverilog-bin "$IVERILOG13_BIN"
```

Offline runs use Python's standard library and cached inputs. `--emit-only` does not read expectations; a mismatch exits 1 and a gap/error exits 2. No simulator verification rate, oracle value or dedicated CI job was added.

Validation at the milestone: all 183 repository unittests passed, including 103 SVA reference tests. The README statistics, generated tests, catalog, coverage depth, metadata lint, behavior coverage/source audit and requirement-matching checks also passed. At that time the work was still in an isolated worktree, before its commit.
