# Cross-verification failures and follow-up priorities

[English](cross-verification-followup.en.md) / [日本語](cross-verification-followup.md)

Updated on 2026-12-06 JST, retaining the repair records from 2026-11-03. Preserve fixed regressions, formal Nightly, existing expectations
and selected models while addressing known failures, inventorying unsupported mechanisms
and reviewing unexamined chapter pairs, in that order.

The complete selection of 115 models and 4,583 cases records 4,343 passes, 232 unsupported cases and 8 failures on kirimasim `683c3126d60d`, built from the latest main with Z3 enabled. The failures are the four config resets and the four implicit parameterized program instances. Cycle delays and synchronous drives now run, so a model was added. [Current run](../coverage/interaction-results/full-20261206-kirimasim-683c3126.json) · [Added model](#cycle-delay-drive-20261206)

On 2026-12-05 the complete selection of 114 models and 4,552 cases recorded 4,306 passes, 238 unsupported cases and 8 failures on kirimasim `c738e43d910d`. Concurrent assertions and assertion control ran there, so two models were added. [That run](../coverage/interaction-results/full-20261205-kirimasim-c738e43d.json) · [Added models](#assertion-models-20261205)

Over the 4,519 cases before the models were added, 131 cases changed from unsupported to passing and 41 from failing to passing since `d9d771544d55`. The unsupported-to-pass changes are 28 concurrent-assertion sample values, 21 program assertion attempts, 33 container coverage samples, 18 generate default disables, 13 class-held virtual interfaces and 18 clocking inputs and named events. The fail-to-pass changes are 18 associative-array queries, 15 distribution expressions and eight calls through virtual interfaces. [kirimasim#149](https://github.com/kurochan001/kirimasim/issues/149) is still open on GitHub.

Before that, the complete selection of 113 models and 4,519 cases recorded 4,103 passes, 367 unsupported cases and 49 failures on kirimasim `d9d771544d55`, built with Z3 enabled by default. All input hashes match the run on `e8812898f6c5` with Z3 disabled. All 27 typed mailbox cases and four constraint cases now pass. Eight distribution-expression cases changed from unsupported to failing. [Current run](../coverage/interaction-results/full-20261204-kirimasim-d9d77154-z3.json) · [Comparison run](../coverage/interaction-results/full-20261204-kirimasim-e8812898-vectored-setup.json) · [Mailbox fix](https://github.com/kurochan001/kirimasim/issues/150)

The 15 distribution-expression failures include successful randomization with all weights zero and selection of zero-weight values when positive-weight values are available. The remaining failures cover 18 associative-array queries, four configuration resets, eight calls through virtual interfaces and four implicit parameterized program instances. [All weights zero](https://github.com/kurochan001/kirimasim/issues/180) · [Z3 selects zero-weight alternatives](https://github.com/kurochan001/kirimasim/issues/187) · [Array queries](https://github.com/kurochan001/kirimasim/issues/151) · [Configuration reset](https://github.com/kurochan001/kirimasim/issues/188) · [Virtual interfaces](https://github.com/kurochan001/kirimasim/issues/149) · [Program instances](https://github.com/kurochan001/kirimasim/issues/132)

The December 2 run on kirimasim `91df496c2005` recorded 4,047 pass, 411 unsupported and 61 failures. All 25 UDP cases match after the driver correction. Among the cases with identical inputs that were previously unsupported, 28 pass and 45 fail. The 45 failures cover 27 typed mailbox cases and 18 associative-array query cases. [Complete local selection](../coverage/interaction-results/full-20261202-kirimasim-91df496c-udp-strength.json)

The previous 4,519-case run on kirimasim `7881392117fa` recorded 4,019 pass, 484 unsupported and 16 failures. These were four config cases, four nested programs with parameters that kirimasim does not instantiate implicitly, and eight interface subroutines called through a virtual interface. [Saved run](../coverage/interaction-results/full-20261202-kirimasim-78813921.json) · [Virtual interface route](#program-interface-virtual-route-20261202) · [kirimasim#149](https://github.com/kurochan001/kirimasim/issues/149)

The one before it ([run](../coverage/interaction-results/full-20261114-kirimasim-77c27531-progmod.json)) has 113 models and 4,509 cases, run on kirimasim `77c27531437c`: 4,017 pass, 484 unsupported and 8 failures. A model for the ways of placing program instances in the hierarchy was added on 2026-11-14; see [its section](#program-hierarchy-instances-20261114).

The one before that has 112 models and 4,485 cases ([run](../coverage/interaction-results/full-20261114-kirimasim-77c27531.json)): 3,997 pass, 484 unsupported and 4 failures. A model for the regions between a program and an interface was added the same day; see [its section](#program-interface-regions-20261114).

The one before it has 111 models and 4,455 cases ([run](../coverage/interaction-results/full-20261114-kirimasim-afc7733c.json) on kirimasim `afc7733c8167`): 3,967 pass, 484 unsupported and only the four config failures. A model for where the run is ended was added the same day; see [its section](#simulation-end-sources-20261114).

The selection before it, the [complete local selection](../coverage/interaction-results/full-20261112-kirimasim-7de185f7-dpi-array.json) of 110 models and 4,413 cases, ran on kirimasim `7de185f776a1`: 3,915 pass, 484 unsupported and the same 14 failures. Two models were revised on 2026-11-12 so that they select no equal cases; see the [section on them](#cross-models-without-duplicate-cases). The same day one expected value of the model `dpi_openarray_shape` was corrected and the selection ran again; see [that section](#dpi-array-increment-20261112).

The preceding [complete local selection](../coverage/interaction-results/cross110-kirimasim-f029ddd0-scopecaselit.json) had 110 models and 4,416 cases, run on kirimasim `f029ddd0eee1`, built from the main of that day:
3,915 pass, 487 unsupported and 14 failures: the four config failures, the four `defparam` failures and six where kirimasim stops with an internal error on a class in a generate block. Against the [previous complete run](../coverage/interaction-results/cross107-kirimasim-28c6c1a1-delaypkgesc.json), preceding 4,296 inputs and statuses are unchanged.
The previous 126 cases passed the pinned comparisons in [Check on `c229a05f`](https://github.com/kurochan001/kirimasim-tests/actions/runs/42435564931) and have not run in Nightly; these 120 cases passed the pinned comparisons in [Check on `a9c8a8eb`](https://github.com/kurochan001/kirimasim-tests/actions/runs/42461618429) and have not run in Nightly either.

[Check on baseline 67321079](https://github.com/kurochan001/kirimasim-tests/actions/runs/42120289584) passed pinned comparisons/static checks on the preceding 88-model suite.
[Nightly on the same baseline](https://github.com/kurochan001/kirimasim-tests/actions/runs/42136599265) and all its jobs succeeded; individual artifacts remain uninspected. Later additions are outside both runs.
Nightly runs since 2026-11-15 use suites that contain all 113 models (for example [Nightly 44631823505](https://github.com/kurochan001/kirimasim-tests/actions/runs/44631823505), the first verified four-part run, on suite `03b2e107`). The statements above that cases have not run in Nightly or are outside both runs describe the time of each record. The execution check of each Nightly is in [Feature interaction execution](https://github.com/kurochan001/kirimasim-tests/blob/results/interaction-coverage.en.md) on the `results` branch.
The historical uncommitted builds below explain the repair process; they do not describe the current upstream state.
One successful kirimasim-tests Nightly is separate from the core repository's seven-consecutive-Nightly condition.

The 2026-11-04 fixed-suite checkpoint recorded five ordinary Chapter 30 specify-condition tests improving from unsupported to pass.
They are outside this finite selection; its 12 state-dependent specify-path and six SDF-annotation unsupported cases retain their statuses.
The [current verification record](../coverage/interaction-qualification/formal-ci-9926160a-20261104.json) lists the five test identities and confirms unchanged fixed inputs.

<a id="triage-of-the-eleven-failures"></a>
<a id="不一致11件の切り分け"></a>

## Triage of the original eleven failures

- **Two inside comparisons: integrated repair and confirmed PASS.** The existing kirimasim
  branch commit `b16163c7` already contained the fix and mechanism matrix. They were applied
  to the then-current main working tree in the 2026-11-03 integration snapshot. Array members extend by the common comparison type's sign,
  rather than their own. `Lowerer::memberMatch` and `Lowerer::propagate` implement the rule;
  ordinary inside, array members and case inside share that path. No separate new algorithm was created.
- **Five deferred assertions: approved and repaired.** The maintainer approved the contract
  on 2026-11-03. The core now shares one statement identity across its action wrappers and cancels
  only still-pending reports. Sibling reports, evaluated side effects and settled history remain.
  Core `docs/notes/deferred-label-cancellation.md` documents implementation and scope.
- **Four config cases: localized to pinned slang.** Parameter queries without front, SIR or VM
  disagree on the same four of 41 inputs. A separate diagnostic dependency patch makes all 41 queries
  match. It is not applied to the production dependency or kirimasim. See core
  `docs/notes/config-reset-dependency-gap.md`.

The [original full selection](../coverage/interaction-results/cross75-kirimasim-f3ea0379.json)
records 2,245 pass, 529 unsupported and 11 fail.
The [selection after the inside repair](../coverage/interaction-results/cross75-kirimasim-26a3e5a3-insidefix.json)
records **2,247 pass, 529 unsupported and 9 fail**. All 2,785 input fingerprints are unchanged;
the only status transitions are those two fail→pass cases.
[Complete-output replays of the eleven inputs](../coverage/interaction-qualification/cross-failures-20261103.json) are retained.

The recorded inside-repair binary used local main `26a3e5a3` plus uncommitted changes, not an upstream-main release.
Consult the [revision, reused fix, source and binary record](../coverage/interaction-qualification/insidefix-build.json).
The mechanism matrix compares 120 output lines in each of four initial/task/always/fork inputs;
12 related checks pass. Full core local CI also passes. This does not update formal Nightly
or the required seven consecutive Nightly runs.

The subsequent approved-label implementation uses upstream main `7654825d` plus local changes
and the updated unmodified slang pin `d02b7cda`. Its [full selection](../coverage/interaction-results/cross75-kirimasim-7654825d-labelcancel-final.json)
records **2,252 pass, 529 unsupported and four fail**. Only the five label failures change
relative to the inside-repair snapshot; all inputs remain identical. All 31 deferred-disable
cases pass. The [build record](../coverage/interaction-qualification/labelcancel-build.json)
and [five complete-output replays](../coverage/interaction-qualification/labelcancel-replays.json)
identify the actual implementation and binary. Twenty new core suite inputs and focused
37 checks pass; full core local CI passes all 21 steps (11,827 tests each in dev/ASan/UBSan; 11,828 in release). Formal Nightly remains separate.

## Inventory of the 529 unsupported cases

The [fingerprinted inventory of all cases and 19 mechanisms](../coverage/interaction-qualification/unsupported-triage-20261103.json)
classifies one snapshot. It is neither a new skip list nor a PASS count. Main families are:

- Concurrent assertions: 99; checkers: 27.
- Randomize: 52; covergroups: 33.
- DPI runner prechecks: 67, distinguished from actual runtime unsupported diagnostics.
- Event values: 45; mailboxes: 36.
- Set array members: 26; tolerance ranges: 16; side effects in set members: 8.
- Clocking zero skew: 18; guards: 12; virtual interfaces: 19.
- Typed associative arrays: 18.
- Class array properties: 11; property references: 6; ref actuals: 18.
- State-dependent specify paths: 12; SDF annotation: 6.

SDF annotation is the first candidate for a detailed contract review. It includes three cases
with registered fixed Icarus oracles; [the new Icarus 13.0 run](../coverage/interaction-results/cross-followup-sdf-icarus13.json)
also matches those three. The other three increment cases remain known differences; their oracles
and expectations are unchanged. The current core specify contract explicitly excludes SDF,
so establish the standard scope and specification amendment first. Case counts and simulator
majorities alone determine neither implementation priority, correctness nor P1 completion.

## Unexamined pairs and future test additions

At the initial review, two R pairs were reviewed and 590 remained unassessed.

- **Chapters 13×16: E at review, now M.** An existing deferred-action argument test observes registration-time
  pass-by-value and post-NBA reference values in the same stimulus and expectation. Source and
  expectation were reviewed and [re-executed on the latest local build](../coverage/interaction-results/cross-followup-subroutine-kirimasim-26a3e5a3-insidefix.json).
  That individual replay added no finite-model chapter mapping or complete label-cancellation PASS claim.
  The subsequent [deferred-argument model](interaction-verification.en.md#deferred-argument-capture)
  explicitly crosses width, signedness, passing, formal width, routine, report queue and update mode in 29 new cases.
  All 29 passed in the single 2,814-case snapshot at that addition, moving Chapters 13×16 to M.
- **Chapters 11×33: C.** Configuration expression width and signedness versus generated shape
  is a candidate. Retain the existing model's name-resolution and precedence checks; consider
  word boundaries, expression types, signedness, operators and conditional expressions as future
  independent factors. First establish legal expressions and positive dimensions and repair the
  known config reset difference.

The current triage is M193, E3, C2, N117 and R505. See the
[pair rationales and fingerprints](chapter-cross-triage.en.md). Reuse existing regression matrices
and extend confirmed mechanisms with boundaries, operation sequences and fault controls.
No parallel-purpose runner or addition of random outcomes to fixed requirement coverage was introduced.

The subsequent [enum/generate model](interaction-verification.en.md#generated-enum-navigation) reviews the previously unassessed Chapters 6×27 pair and registers it as M. All 36 additions pass in the single complete 2,850-case run on upstream `7554bb47`; the remaining four config failures and 529 unsupported cases are unchanged. That addition left 589 R pairs. Earlier counts in this record describe their dated review checkpoints.

The subsequent [package-NBA model](interaction-verification.en.md#package-nba-capture) moves previously unassessed Chapters 10×26, 4×26 and 7×26 to M. All 36 additions pass in one 2,886-case run on upstream `7554bb47`; existing config failures and unsupported cases are unchanged. The array mapping uses 24 cases and the full-model PASS still requires all 36. That checkpoint left 586 R pairs.

The subsequent [package-observer model](interaction-verification.en.md#package-change-observers) moves previously unassessed Chapters 9×26 and 11×26 to M. The former maps all 36 cases; the latter maps the 12 logic X/Z cases. It also adds observations to existing Chapters 4×26 and 7×26 mappings. All 36 additions pass in the single complete 2,922-case run on upstream `a682e19e3238`; all preceding 2,886 inputs and statuses are unchanged. That checkpoint left 584 R pairs; it did not claim verification of every remaining pair.

The [class method/package model](interaction-verification.en.md#class-method-package-lookup) on 2026-11-04 moves the previously unassessed Chapters 8×26 pair to M.
All 34 additions pass in one complete 2,956-case run on upstream `9113955914d8`; all preceding 2,922 inputs and statuses are unchanged.
At that addition there were 80 models, 115 chapter pairs and 53 full-selection-pass models, with 2,423 pass, 529 unsupported and four config failures.
That checkpoint left 583 R pairs. This local result is separate from formal Check/Nightly and does not establish complete class/package coverage.

The 2026-11-05 [generated-subroutine model](interaction-verification.en.md#generated-subroutine-binding) moves Chapters 13×27 and 7×27 from R to M and strengthens existing 7×13.
All 36 additions pass in one complete 2,992-case run on upstream `162222153c57`; all preceding 2,956 input fingerprints and statuses are unchanged.
There are 81 models, 117 chapter pairs and 54 full-selection-pass models; 581 pairs remain R. Pinned Icarus matches all 36,
while pinned Verilator seeds 1/73 each record 11 pass and 25 known. Preserve the signed task-copy-out difference and its function control;
this comparison does not change expectations, the regression ratchet, random profiles or requirement bindings.

The next 2026-11-05 [class-selection model](interaction-verification.en.md#class-conditional-return) moves 8×11 and 8×12 from R to M.
All 36 additions pass in one complete 3,028-case run on upstream `162222153c57`; all preceding 2,992 inputs/statuses are unchanged.
There are 82 models, 119 chapter pairs and 55 full-selection-pass models, with 2,495 pass / 529 unsupported / four existing config failures.
Triage now leaves 579 R pairs. All 1,296 legal programs agree under independent interpretation; five native controls and nine source faults validate the observations.
Pinned Verilator seeds 1/73 each give 12 pass / 24 known; pinned Icarus rejects all 36 class-handle comparisons.
The unchanged X/Z expectations and [full known-outcome replays](../coverage/interaction-qualification/classsel-known-replays.json) remain separate from native passes and four-state oracle claims.

The generated-loop addition reviews 12×27 and 9×27 and strengthens 7×27. Its 36 cases preserve 293 pairs, 160 targeted triples and six anchors from 6,912 legal rows.
Freshly built `50a897dee62a` passes all 36 in one full 3,064-case run; the preceding 3,028 fingerprints/statuses are unchanged.
Totals are 83 models / 121 pairs / 56 full-selection-pass models; triage is M121 / E3 / C2 / N117 / R577.
Icarus matches 31 inputs; five repeat-count-one cases retain build rejections and independently interpreted count-three controls.
All 6,912 source interpretations agree; five native controls and nine real source faults validate observations.
Baseline 19cd790a now has successful formal Check/Nightly and 96 valid random passes; the new finite cases remain local evidence.
See [design and complete records](interaction-verification.en.md#generated-process-loop-transfer).

## Interface query-driven walks (2026-11-05)

Added the [7×25, 20×25 and 13×20 model](interaction-verification.en.md#interface-array-query-walk).
Select 36 of 4,608 legal combinations; independently interpret every row and validate five normal controls and nine executable SV faults.
Freshly fetched/built `50a897dee62a` runs all 3,100 cases together: all 36 additions parse/pass, and preceding 3,064 inputs/statuses are unchanged.
Pinned Icarus matches all 36 including X/Z; both Verilator seeds match the twelve known-input cases. Incidental two-state matches do not validate four-state behavior or obtain oracles.
Requirement bindings, thirteen random profiles, existing regressions and core source are unchanged.

- Added [formatted scanning/partial writes](interaction-verification.en.md#formatted-scan-partial-write) for 11×21 and 20×21.
  Select 36 of 5,760 legal representatives, retaining 292 pairs, 142 targeted triples and six anchors. Validate independent interpretation, six normal controls and nine real SV faults.
- One full 3,172-case run on freshly fetched/built `6f5c69841228` records 2,639 pass / 529 unsupported / four existing config failures.
  All additions parse/pass and preceding 3,136 inputs/statuses are unchanged. Totals: 86 models / 128 chapter pairs / 59 full-selection-pass models;
  triage M128 / E3 / C2 / N117 / R570.
- Pinned Icarus gives 17 pass / 19 known; both Verilator seeds give 3 pass / 33 known. Retain original differences and separate same-stimulus literal controls without weakening expectations/classification.
  Map 24 part-select cases to 11×21 and twelve runtime-format cases to 20×21; full-model success requires all 36 together.
- Suite totals: 10,922 tests, including 4,485 generated cases from 95 generators. Requirement bindings, existing regressions, core code and thirteen random profiles are unchanged.
  The new 36 cases have not run in formal Check/Nightly.

## Time scopes, literals and gate arrays (2026-11-07)

- Chapters 3 and 5, which had no model, now have [time-scope](interaction-verification.en.md#time-scope-delay) and [literal](interaction-verification.en.md#literal-context-extension) models. [Gate arrays](interaction-verification.en.md#gate-array-connection) also review chapters 7, 11, 23 and 4 x 28.
- 19 chapter pairs moved from R to M: chapter 3 x 5, 9, 10, 13, 20, 21, 22, 23, 25 and 26; chapter 5 x 6, 10, 11, 20 and 22; chapters 4, 7, 11 and 23 x 28.
- One complete 3,445-case run on kirimasim `60c26d7c8113` records 2,912 pass, 529 unsupported and four existing config failures. All 165 additions pass. Totals: 92 models, 151 chapter pairs, 65 full-selection-pass models.
- Class-property NBAs and `$assertoff` were candidates too, but kirimasim has not implemented them and the pinned releases give no comparison, so they were left out. Chapter 8 x 10 and 16 x 20 stay under review. See [candidates waiting for kirimasim](#models-waiting-for-kirimasim).
- The literal expectation was wrong once; a run of all legal rows revealed it and it was corrected from the clause. See the [history](interaction-verification.en.md#literal-context-extension).

<a id="models-waiting-for-kirimasim"></a>

## Candidates waiting for kirimasim

The four items below were left out because kirimasim has not implemented them. They have no tests yet, so no result changes when the feature arrives, and only a check reveals it.
When a full cross run uses a new kirimasim build, try the programs below. When one no longer reports `not implemented yet`, add the model or observation.
The 484 existing unsupported cases (in the full run of 2026-11-14) are not listed: they have tests, and their results change once the feature is implemented.
Add anything else left out for this reason here, and remove an item once it is added. The status is from kirimasim `33cee3fa2f0d` on 2026-11-08; all six are unchanged since `f029ddd0eee1`, and all six are still not implemented on `afc7733c8167` and `77c27531437c` of 2026-11-14. The seventh, the virtual interface, and the eighth, the ref port, were added on 2026-11-14 with `77c27531437c`. All eight are still not implemented on `d1d8a1782d0a` of the same day. On 2026-12-02 the virtual interface worked on `7881392117fa` and its route was added (see [that section](#program-interface-virtual-route-20261202)); the other seven were still not implemented there. On 2026-12-05 assertion control and concurrent assertions worked on `c738e43d910d`, and both were [added as models](#assertion-models-20261205); the other five are still not implemented there. On 2026-12-06 cycle delays and synchronous drives worked on `683c3126d60d` and were [added as a model](#cycle-delay-drive-20261206); the other four are still not implemented there.

Take expectations from the standard, and check them by [running every legal row once](interaction-verification-method.en.md#run-every-legal-row-once).

### Nonblocking assignment to a class property (new model, chapter 8 x 10)

10.4.2 evaluates a class handle or index in the left side together with the right side, so the update goes to the object chosen at scheduling.
After scheduling, reassign or null the handle and change an index, include intra-assignment delays, and read both objects before and after the update.
Pinned Verilator 5.052 rejects it as an automatic variable, and pinned Icarus 13.0 rejected an indexed property in a probe.

```systemverilog
class C; logic [7:0] x; endclass
module top;
  C h = new;
  initial begin h.x <= 8'h5a; #1 $display("%h", h.x); $finish; end
endmodule
```

### `$printtimescale` in a package (added observation for `time_scope_delay`)

20.4.2 defines printing the unit and precision of the current scope.
Print it in the task of [`interaction_timescope.py`](../generators/interaction_timescope.py), raise `VERSION` and refresh the evidence. The selected inputs change, so a full cross rerun is needed too.

```systemverilog
package pk; timeunit 1ns / 1ps; task automatic t; $printtimescale; endtask endpackage
module top; timeunit 1ns / 1ps; initial begin pk::t; $finish; end endmodule
```

### Clocking inputs bound to expressions (new model, chapters 7 x 14 and 11 x 14)

kirimasim reports a concatenation as `unsupported: noncontiguous clocking source`, and a sum, a structure member or an array element as `unsupported: clocking source without static packed storage`, not implemented yet.
In 14.5, a clocking signal can be bound to any expression legal as a connection to an input port, slices and concatenations included, and 14.13 samples the value of that expression.
Bind inputs to concatenations, part-selects, structure members, array elements and hierarchical names, change each part around the clock edges and read after `@(cb)`.
Pinned Icarus 13.0 does not accept clocking blocks, and pinned Verilator 5.052 prints `e` for the program below.

```systemverilog
module top;
  bit clk;
  logic [3:0] a = 4'h1, b = 4'h2;
  clocking cb @(posedge clk);
    input #1step v = {a[1:0], b[1:0]};
  endclocking
  initial begin
    #1 clk = 1;
    #1 a = 4'h3; clk = 0;
    #1 clk = 1;
    @(cb) $display("%h", cb.v);
    $finish;
  end
endmodule
```

### A ref port route (a route added to `program_hierarchy_instances`)

kirimasim reports ref ports of modules and programs as `unsupported: ref port`, not implemented yet.
In 23.3.3.2, references to a ref port are treated as hierarchical references to the variable connected to it.
Once it is implemented, put the ref port back among the ways of writing of [`interaction_progmod.py`](../generators/interaction_progmod.py) (the variable of the top passed to a program through a ref port, and passed on through the ref port of a child module), raise `VERSION` and refresh the evidence. The selected inputs change, so the full cross run is needed too.
Pinned Icarus 13.0 does not support ref ports (sorry), and Verilator 5.054 prints `total=5` for the program below.

```systemverilog
module sub(ref int t);
  initial #1 t += 5;
endmodule
module top;
  int total = 0;
  sub s(.t(total));
  initial #2 $display("total=%0d", total);
endmodule
```

## Macro expansion, force and release, implicit sensitivity (2026-11-07)

- Added models for [macro expansion](interaction-verification.en.md#macro-expansion-context), [force and release](interaction-verification.en.md#force-release-visibility) and [implicit sensitivity](interaction-verification.en.md#implicit-sensitivity-update).
- 17 chapter pairs moved from R to M: chapters 7, 8, 9, 10, 11, 12, 13, 20, 21, 25, 26 and 27 x 22; chapter 10 x 20 and 21; chapter 4 x 6, 7 and 11.
- One complete 3,692-case run on kirimasim `97d5b0001e7c` records 3,159 pass, 529 unsupported and four existing config failures. All 247 additions pass. Totals: 95 models, 168 chapter pairs, 68 full-selection-pass models.
- Over all 10,469 legal rows there is no kirimasim difference, and no expectation changed. Each difference from Icarus was judged against the clause to be on the Icarus side.
- What `final` sees after `$finish` (chapter 9 x 20) was left out, because the standard does not define pending NBAs or other processes at that time. This is not a matter of kirimasim's implementation.

## Interface expressions, loop control, literal display (2026-11-07)

- Added models for [interface members](interaction-verification.en.md#interface-member-expression), [loop control and scheduling regions](interaction-verification.en.md#loop-control-scheduling) and [literal forms and display formats](interaction-verification.en.md#literal-format-display).
- Five chapter pairs moved from R to M: 11 x 25, 12 x 25, 4 x 12, 12 x 21 and 5 x 21.
- One complete 3,887-case run on kirimasim `6e32b04ed6ec` records 3,404 pass, 479 unsupported and four existing config failures. All 195 additions pass. Totals: 98 models, 173 chapter pairs, 74 full-selection-pass models.
- Preceding 3,692 inputs are unchanged. kirimasim's implementation of `inside`, ranges and `case inside` moved 50 cases from unsupported to pass, and `membership_container`, `membership_range` and `case_inside_selection` now pass their entire selection.
- Over all 4,883 legal rows there is no kirimasim difference, and no expectation changed. Each difference from Icarus and Verilator was judged against the clause to be on that simulator's side.
- The three [candidates waiting for kirimasim](#models-waiting-for-kirimasim) still report `not implemented yet` on `6e32b04ed6ec`.

## Parameter overrides, bit vector functions in assertions, literal arguments (2026-11-07)

- Added models for [parameter overrides and types](interaction-verification.en.md#parameter-override-type), [bit vector functions in assertions](interaction-verification.en.md#assertion-vector-query) and [literal arguments and conversion](interaction-verification.en.md#literal-argument-conversion).
- Four chapter pairs moved from R to M: 11 x 23, 7 x 23, 16 x 20 and 5 x 13.
- One complete 4,023-case run on kirimasim `eee8cd16ba1d` records 3,536 pass, 479 unsupported and eight failures. 132 of the 136 additions pass. Totals: 101 models, 177 chapter pairs, 76 full-selection-pass models.
- The four new failures override a parameter without a type or range, or with `signed` alone, by `defparam`. kirimasim keeps the type and range of the value before the `defparam` and cuts the value to them.
  Over all rows 24 of 252 rows differ; pinned Icarus matches the standard's expectations on 20 of them, and pinned Verilator on the 12 without `#()`. No expectation changed.
- kirimasim has no difference on all 922 rows of the assertion and literal-argument models.
- Concurrent assertions are not implemented in kirimasim, so they were added to the [candidates waiting for kirimasim](#models-waiting-for-kirimasim). The other three are still unimplemented on `eee8cd16ba1d`.
- The simulator sources of `eee8cd16ba1d` are the same as those of `6e32b04ed6ec`, and preceding 3,887 inputs and statuses do not change.

## Process control through hierarchical names, %m, array query functions and loops (2026-11-08)

- Added models for [process control through hierarchical names](interaction-verification.en.md#hierarchical-process-control), [hierarchical names printed by %m](interaction-verification.en.md#hierarchical-name-display) and [array query functions and loops](interaction-verification.en.md#array-query-loop).
- Four chapter pairs moved from R to M: 9 x 23, 15 x 23, 21 x 23 and 12 x 20.
- One complete 4,170-case run on kirimasim `28c6c1a1cb83` records 3,683 pass, 479 unsupported and eight failures. All 147 additions pass. Totals: 104 models, 181 chapter pairs, 79 full-selection-pass models.
- kirimasim has no difference on all 869 legal rows, and no expectation changed. Every difference from Icarus and Verilator, including six rows where two-state Verilator cannot hold x, was judged against the clauses to be on the side of that simulator.
- The front end of `28c6c1a1cb83` changed since `eee8cd16ba1d`, but preceding 4,023 inputs and statuses do not change. The four `defparam` cases still fail.
- The four [candidates waiting for kirimasim](#models-waiting-for-kirimasim) still report `not implemented yet` on `28c6c1a1cb83`.

## Delay values, package name lookup, escaped identifiers (2026-11-08)

- Added models for [how a delay value is written](interaction-verification.en.md#delay-value-form), [package name lookup](interaction-verification.en.md#package-name-lookup) and [escaped identifier binding](interaction-verification.en.md#escaped-name-binding).
- Four chapter pairs moved from R to M: 5 x 9, 12 x 26, 5 x 23 and 5 x 27.
- One complete 4,296-case run on kirimasim `28c6c1a1cb83` records 3,809 pass, 479 unsupported and eight failures. All 126 additions pass. Totals: 107 models, 185 chapter pairs, 82 full-selection-pass models.
- kirimasim has no difference on all 496 legal rows, and no expectation changed. Pinned Icarus 13.0 matches all rows too. Verilator differs only where it reads x and z delays as two-state values and on unsupported z delays.
- For package name lookup, the 28 combinations that 26.3 makes illegal are left out, and the independent interpretation reports each of them as an error.

## Classes in modules and generate blocks, case item literals, structure literals (2026-11-08)

- Added models for [classes declared in a module or a generate block](interaction-verification.en.md#scoped-class-declaration), [case item literal digits](interaction-verification.en.md#case-literal-wildcard) and [structure literal keys](interaction-verification.en.md#aggregate-literal-key).
- Four chapter pairs moved from R to M: 8 x 23, 8 x 27, 5 x 12 and 5 x 7.
- One complete 4,416-case run on kirimasim `f029ddd0eee1`, built from the latest main, records 3,915 pass, 487 unsupported and 14 failures. 106 of the 120 additions pass. Totals: 110 models, 189 chapter pairs, 83 full-selection-pass models.
- The six new failures are rows where a class in an if or case generate block has a static property. kirimasim stops with an internal error on a class with a static property, and a variable of its type, in the branch that is not instantiated; 30 of the 240 rows. Pinned Verilator 5.052 matches the standard's expectations on every row. No expectation changed.
- The eight structure literal localparam cases are unsupported, because kirimasim has not implemented a localparam of an unpacked structure.
- kirimasim has no difference on all 312 case item literal rows.
- `f029ddd0eee1` includes a slang update, but preceding 4,296 inputs and statuses do not change. The four `defparam` cases still fail.
- Cycle delays with synchronous drives, and clocking inputs bound to expressions, are not implemented in kirimasim, so they were added to the [candidates waiting for kirimasim](#models-waiting-for-kirimasim). The other four still report `not implemented yet` on `f029ddd0eee1`.

<a id="cross-models-without-duplicate-cases"></a>

## Cross models without duplicate cases (2026-11-12)

- The models `edge_event_expression` and `sv_dpi_array_queries` took rows as different that give the same design, and selected six pairs of equal tests. Both are now version 2.
- At width 1 the edge model allows only the LSB of the two bit-select expressions. It has 4,032 legal rows (4,096 before) and still selects 64 cases; 17 of them are new.
- The array-query model allows a direction value only when no other value declares the same ranges. It has 832 legal rows (1,152 before) and selects 16 cases (19 before).
- One complete 4,413-case run on kirimasim `7de185f776a1` records 3,915 pass, 484 unsupported and 14 failures. Totals: 110 models, 189 chapter pairs, 83 full-selection-pass models. The statuses of the 4,333 cases of the other models do not change.
- Every legal row of both models ran once. kirimasim and pinned Icarus Verilog 13.0 match all 4,032 rows of the edge model. No expectation changed.
- See the sections on [event-expression edges](interaction-verification.en.md#event-expression-edge-classification-xz-transitions-and-update-timing) and [array queries](interaction-verification.en.md#sv-dpi-array-queries).

<a id="dpi-array-increment-20261112"></a>

## `svIncrement` of a one-element dynamic array or queue (2026-11-12)

- The model `dpi_openarray_shape` expected `svIncrement` 1 for a dynamic array or queue of one element. 20.7 gives -1 for every queue or dynamic array dimension, and H.12.2 follows it. The expectation is now -1.
- 32 of the 168 legal rows and four of the 30 selected cases changed their expected output. The rows, the selection and the designs did not change; the model stays version 1.
- Every legal row ran once and the independent check was repeated. Verilator 5.052 matches the 72 rows with a fixed-size actual. No simulator of the three executes a row with a dynamic array or queue.
- One complete 4,413-case run on kirimasim `7de185f776a1` records 3,915 pass, 484 unsupported and 14 failures, as before. Totals: 110 models, 189 chapter pairs, 83 full-selection-pass models.
- See the section on the [open array shape model](interaction-verification.en.md#dpi-open-array-shape-and-copyback).

<a id="simulation-end-sources-20261114"></a>

## Where the run is ended and how it ends (2026-11-14)

- Chapters 9 x 20 and 20 x 24, which were under review, moved from R to M with the [model for where the run is ended](interaction-verification.en.md#simulation-end-sources). Chapter 13 x 20 is reinforced.
- `$finish`, `$fatal` and `$exit` are called from an initial or always procedure, a forked child, a task or a function, in the top module, a child instance or a nested program. 42 cases were selected from 288 legal rows.
- `$exit` from a module thread is left out of the model, since 20.2 and 24.7 treat it differently.
- One complete 4,455-case run on kirimasim `afc7733c8167` records 3,967 pass, 484 unsupported and 4 failures. All 42 additions pass, and the 10 cases that failed before now pass. Totals: 111 models, 191 chapter pairs, 86 full-selection-pass models.
- Every one of the 288 legal rows ran once. kirimasim matches every row. Pinned Icarus 13.0 cannot run the 36 `$exit` rows, and pinned Verilator 5.052 rejects a nested program and does not run the final procedure after `$fatal`.

<a id="program-interface-regions-20261114"></a>

## Regions of writes and reactions between a program and an interface (2026-11-14)

- Chapter 24 x 25, which was under review, moved from R to M with the [program and interface region model](interaction-verification.en.md#program-interface-regions). Chapters 4 x 24, 4 x 25 and 13 x 25 are reinforced.
- A program or a module writes an interface variable with a blocking or nonblocking assignment, directly, from an interface task, from a task that writes after `#0`, from a void function or through its own task, reaching it through a port, a modport or a hierarchical name. 30 cases were selected from 480 legal rows.
- The virtual interface route is left out, since kirimasim has not implemented it, and is added to the [candidates waiting for kirimasim](#models-waiting-for-kirimasim).
- One complete 4,485-case run on kirimasim `77c27531437c` records 3,997 pass, 484 unsupported and 4 failures. All 30 additions pass, and the statuses of the preceding 4,455 cases are unchanged from `afc7733c8167`. Totals: 112 models, 192 chapter pairs, 87 full-selection-pass models.
- Every one of the 480 legal rows ran once. kirimasim matches every row. Pinned Icarus 13.0 cannot compile an interface port or a modport import and matches 57 rows; pinned Verilator 5.052 runs a program in the same regions as a module and matches 372 rows. Both are [recorded differences](simulator-differences.md#program-interface-differences).

<a id="program-hierarchy-instances-20261114"></a>

## Ways of placing program instances in the hierarchy (2026-11-14)

- Chapter 23 x 24, which was under review, moved from R to M with the [model for placing program instances in the hierarchy](interaction-verification.en.md#program-hierarchy-instances). Chapter 21 x 24 is reinforced.
- The implicit instance of a nested program, an instance of a nested program, instances in the top or in a child module, and the implicit instance of a top-level program are crossed with parameter defaults, values given by the instance and defparam, writes through a hierarchical name or the name of the parent, the read of the other program, and a nested program with ports that is left out or not. 24 cases were selected from 66 legal rows.
- The ref port route is left out, since kirimasim has not implemented it, and is added as the eighth of the [candidates waiting for kirimasim](#models-waiting-for-kirimasim).
- One complete 4,509-case run on kirimasim `77c27531437c` records 4,017 pass, 484 unsupported and 8 failures. 20 of the 24 additions pass, and the statuses of the preceding 4,485 cases are unchanged. Totals: 113 models, 193 chapter pairs, 87 full-selection-pass models.
- The other four use a nested program with parameters and without ports. 24.3 instantiates a nested program without ports once, implicitly, but kirimasim does not when it has parameters (a nested module with parameters shows the same). The expectations are unchanged. Whether to file an issue is left to the user.
- Every one of the 66 legal rows ran once. kirimasim matches 58 rows. Pinned Icarus 13.0 and Verilator (5.052 for all rows, 5.054 for the 24 selected cases) match none: they do not support nested programs and go on running after every program has ended. See the [pinned-release differences](simulator-differences.md#program-hierarchy-differences).

<a id="program-interface-virtual-route-20261202"></a>

## A virtual interface route for the program and interface regions (2026-12-02)

- kirimasim `7881392117fa` runs the probe of the [waiting list](#models-waiting-for-kirimasim) for a virtual interface, so the route was added to [`program_interface_regions@2`](interaction-verification.en.md#program-interface-regions): the caller declares `virtual bus_if v`, assigns the interface instance of the top module before time 5, and reaches the interface through `v` (25.9). 40 cases are selected from 640 legal rows, 10 of them new virtual-interface cases.
- The independent check reads virtual interface variables (a null one stops the run, as 25.9 requires) and matches all 640 rows. It has two more controls and two more faults: the virtual interface holding another instance of the interface, and an old value written through it.
- One complete 4,519-case run on kirimasim `7881392117fa` records 4,019 pass, 484 unsupported and 16 failures. The statuses of the other 4,499 cases do not change. 12 of the 20 changed or new cases pass; the other eight write through an interface task or function called through the virtual interface, which in kirimasim does not reach the instance ([kirimasim#149](https://github.com/kurochan001/kirimasim/issues/149)). Totals: 113 models, 193 chapter pairs, 86 full-selection-pass models.
- Every one of the 640 legal rows ran once. kirimasim matches 496 rows: all 144 others take the virtual interface route, 128 of them through an interface subroutine and 16 a direct nonblocking write, which kirimasim reports as not implemented. Pinned Icarus 13.0 does not accept a virtual interface and matches 57 rows; Verilator 5.054 matches 502 rows, its differences being those already recorded for the other routes.

<a id="assertion-models-20261205"></a>

## Concurrent assertions and assertion control (2026-12-05)

- kirimasim `c738e43d910d` runs the probes of the [waiting list](#models-waiting-for-kirimasim) for assertion control and concurrent assertions, so two models were added. [`assertion_vector_query@2`](interaction-verification.en.md#assertion-vector-query) adds the concurrent `assert property` to the kinds of assertion and selects 32 cases from 510 legal rows. The new [`assertion_control@1`](interaction-verification.en.md#assertion-control) applies Off, Kill, FailOff, PassOff and Lock, in the task and `$assertcontrol` forms and selecting by everything, scope, levels, name and assertion_type, to four kinds of assertion, and selects 31 cases from 1,984 legal rows.
- The independent check evaluates a concurrent assertion with the values at the start of the time slot and reports in the reactive region, and applies an assertion control after rewriting a task form as the `$assertcontrol` it equals. All 2,494 rows of the two models match their expectations. `assertion_vector_query@2` has seven controls and seven faults, `assertion_control@1` eight of each, and every fault is detected.
- The mandatory concurrent-assertion row uses `$onehot` rather than `$countones`, which kirimasim reports as not implemented. The expectations come from the standard and were not fitted to kirimasim's results.
- In one complete 4,552-case run on kirimasim `c738e43d910d`, 61 of the 63 changed or new cases pass. The other two use `$countones(v) == 2` and `$countbits(v, '0) == 2` in a concurrent assertion, which kirimasim reports as a `sampled operand of this form` not implemented yet. The statuses of the other 4,489 cases do not change. Totals: 114 models, 195 chapter pairs, 95 full-selection-pass models.
- Every one of the 2,494 legal rows ran once. kirimasim matches all 1,984 rows of `assertion_control@1` and 486 rows of `assertion_vector_query@2`; the other 24 are the rows with `$countones` and `$countbits` in a concurrent assertion. Pinned Icarus 13.0 matches only the 150 immediate-assertion rows. Verilator 5.054 matches 2,039 rows, and its assertion control differences are recorded in the [list of differences](simulator-differences.md#assertion-control-differences).
- The whole fixed simulation suite also ran on the same build, and the 29 tests that changed from unsupported to failing were examined. The kirimasim bugs are [kirimasim#190](https://github.com/kurochan001/kirimasim/issues/190) to [#194](https://github.com/kurochan001/kirimasim/issues/194), the 14 illegal tests that slang does not diagnose are [kirimasim#195](https://github.com/kurochan001/kirimasim/issues/195), and the five tests suspected on the test side and the one contested reading are [#132](https://github.com/kurochan001/kirimasim-tests/issues/132) to [#134](https://github.com/kurochan001/kirimasim-tests/issues/134).

<a id="cycle-delay-drive-20261206"></a>

## Cycle delays and synchronous drives (2026-12-06)

- kirimasim `683c3126d60d` (0.5.0) runs the cycle delay and synchronous drive program of the [waiting list](#models-waiting-for-kirimasim) (`a 5`, `b 15`, `o 9`), so the new model [`cycle_delay_drive@1`](interaction-verification.en.md#cycle-delay-drive) was added. It crosses `##0`, `##1` and `##(expression)` in begin-end, `for`, `repeat`, fork-join and an automatic task, started after a clocking block event or between edges, with synchronous drives with and without a `##` on the right side and output skews of 0 and 2. It selects 31 cases from 240 legal rows.
- The expectations come from 14.11, 14.16 and 14.16.2. Running every legal row once showed that kirimasim and Verilator 5.054 count a `##1` or `##(k)` on the right side of a drive executed between events from the execution time, while 14.16 has such a drive act as if executed at the next event. The 60 rows that depend on this print o once, at the time by which both readings have matured, so either reading passes. The other expectations were not fitted to any simulator's results.
- The independent check runs all 240 programs under both readings and requires the same output. It has six controls and six faults, and kirimasim detects every fault by an output difference.
- In the one run of all 240 rows, kirimasim and Verilator 5.054 (seeds 1 and 73) match every row; pinned Icarus 13.0 matches none, because it does not accept clocking blocks.
- Ghost matches 208 of the 240 rows. It rejects an automatic variable in `##(k)` on the right side of a synchronous drive (the 24 rows with `##(k)` on the right side in `for` and in the task), and `##0` between edges inside fork-join does not wait (8 rows). Both were filed as private issues #4138 and #4139 on 2026-12-06.
- In one complete 4,583-case run on kirimasim `683c3126d60d`, all 31 new cases pass, and the other 4,552 have the statuses of the run of the same build before the runner change below. Totals: 115 models, 197 chapter pairs, 97 full-selection-pass models.
- The kirimasim runner now reports a test with `:negative_timing: enabled` as unsupported without running it, as the Ghost runner does without a qualified option: kirimasim has no negative timing check option (31.9) and uses a negative limit as 0. 15 tests went from failing to unsupported. Because the runner changed, the 7,179 tests mapped to requirements that the runner selects ran again on the same build and were saved as [one record](../coverage/results/kirimasim-mapped-witnesses-683c3126-20261206.json).
- In the fixed suite, 27 tests changed from unsupported to failing between `c738e43d910d` and `683c3126d60d`. Besides the 15 above, an internal error for an interface net used by the module paths of two modules is [kirimasim#201](https://github.com/kurochan001/kirimasim/issues/201), and nine illegal specify and timing check tests that slang also accepts are [kirimasim#200](https://github.com/kurochan001/kirimasim/issues/200). Two tests were changed with the owner's approval: the negative cycle delay test also accepts a diagnostic that names the value (`below zero`, `less than zero`), and the edge descriptor test ignores notifier changes at time 0, because the standard does not say whether a port net taking its driver's value at time 0 is a transition that timing checks see.
