# Archived README and chapter matrix notes · 2026-12-30

[日本語](readme-records-20261230.ja.md) · [README](../README.md) · [Documentation](README.md)

These records come from the [earlier README](https://github.com/kurochan001/kirimasim-tests/blob/0adf0549b9af596b8d394f77253c6059410346a5/README.md) and the corresponding chapter guide. Counts, support and tool behavior describe the runs named below. Use the [current inventory](../README.md#contents), [chapter matrix](chapter-cross-matrix.en.md) and [history](history.md) to compare revisions.

## Nightly example from December 17

**Reading the chart.** The [2026-12-17 snapshot](diagrams/suite-progress.en.svg) illustrates how the three denominators differ.

- **Requirements.** Tests mapped to 12,327 of 12,332 requirements (99.96%). In this run, 10,004 requirements (81.12%) had passing evidence from at least one environment. The [saved evidence report](behavior-coverage-summary.en.md) draws on multiple runs.
- **Simulation results.** Removing 272 formal-only tests from the 23,135 entries leaves 22,863. kirimasim `00e538d1` recorded 19,174 matches, 10 differences, one known difference and 3,678 unsupported cases.
- **Normative test match rate.** Exclude two contested tests and tool-specific cases that do not apply, then add two independent VPI probes. For kirimasim this gives 19,174 / 22,862. [Results and breakdown for this run](https://github.com/kurochan001/kirimasim-tests/blob/d70e16d4bd08727667e824d031750d21d0b2a387/README.md)

<a id="interaction-comparison"></a>

## December 17 and 19 on the same selection

**Comparing the same 4,583 cases on kirimasim.** Each row counts test IDs from the [selection plan](../coverage/interaction-summary/plan.json) in a single run. The last column counts models for which every selected case matched.

| Run (JST) | kirimasim | Match | Differ | Unsupported | All selected cases passed |
| --- | --- | ---: | ---: | ---: | ---: |
| [2026-12-19 local run](../coverage/interaction-results/full-20261218-kirimasim-9559fb63.json) used by the chapter CSVs at that time | `9559fb63b20e` | 4,415 | 0 | 168 | 101 / 115 |
| [2026-12-17 Nightly](https://github.com/kurochan001/kirimasim-tests/blob/d70e16d4bd08727667e824d031750d21d0b2a387/latest/kirimasim.json) on suite `08796c26` | `00e538d1f030` | 4,369 | 0 | 214 | 100 / 115 |

The December 17 Nightly counts the 64 selected cases with DPI-C code as unsupported, because the runner did not run them then. In the local run, 46 of them match and 18 are unsupported. All ten differences in that full Nightly were outside this selection. The [Nightly interaction report](https://github.com/kurochan001/kirimasim-tests/blob/results/interaction-coverage.en.md) counts all available cases for each model, including those outside the focused selection.

All 31 selected cases for [cycle delays and synchronous drives](interaction-verification.en.md#cycle-delay-drive) matched in the December 17 Nightly. See the [December 6 analysis](cross-verification-followup.en.md#cycle-delay-drive-20261206) for the original test design.

## Results when individual models were introduced

Named events and loop transfers (Chapters 12×15) select 36 of 2,016 legal representative combinations.
Check same-slot registration, blocking/NBA triggers and break/continue through received words, retention and loop completion.
kirimasim passes all 36. See [design, examples and pinned differences](interaction-verification.en.md#named-event-loop-transfer).

Package array queries and name lookup (Chapters 20×26) select 36 of 3,456 legal combinations.
Function-local imports and qualified references determine query operands; check widths, bounds and directions through actual scans and full-width accumulation.
kirimasim passes all 36. See [design, independent checks and pinned comparisons](interaction-verification.en.md#package-array-query-scope), including local namesakes.

Program termination and automatic tasks (Chapters 13×24 and 12×24) select 36 of 3,456 legal combinations.
Check private overlapping calls, normal-return copyout, cancellation without copyout and a surviving peer program.
kirimasim passes all 36; pinned Icarus records 6 pass / 30 known and Verilator 36 known. See [design, independent checks and scope](interaction-verification.en.md#program-task-frame-lifetime).

Formatted scanning and partial writes (Chapters 11×21 and 20×21) select 36 of 5,760 legal representative combinations.
Observe every full storage word to check writes before a stopped conversion, later-output retention and successful followup scans.
kirimasim passes all 36; pinned Icarus records 17 pass / 19 known. See [design, independent checks and pinned differences](interaction-verification.en.md#formatted-scan-partial-write).

Constant expressions and generate (Chapters 11×27 and 20×27) select 36 of 6,912 legal combinations.
Separate operand signs, context width and result declaration sign; observe actual branches, generated counts, element widths and full-width data.
kirimasim and pinned Icarus pass all 36. See [design, independent checks and pinned comparisons](interaction-verification.en.md#generated-constant-expression-shape).

Interface-local array queries (Chapters 7×25, 20×25 and 13×20) select 36 of 4,608 legal combinations.
Queries determine the scan start, count and direction; observe an order-sensitive full-width checksum and retention of the other instance after calls.
kirimasim and pinned Icarus pass all 36. See [design, independent checks and pinned-release comparisons](interaction-verification.en.md#interface-array-query-walk).

Generated processes and loop transfers (Chapters 12×27 and 9×27, also 7×27) select 36 of 6,912 legal combinations.
Check scope-local break/continue, every array element and result, rearming after input changes and retention after falling edges/idle.
kirimasim passes all 36; pinned Icarus records 31 pass / 5 known, and each Verilator seed records 12 pass / 24 known.
See [design, independent checks and repeat-count-one differences](interaction-verification.en.md#generated-process-loop-transfer).

Class selection and early return (Chapters 8×11 and 8×12) select 36 of 1,296 legal combinations.
They distinguish direct/virtual/nonvirtual calls, if/case versus X/Z conditional merging,
receiver-only updates, typed-result extension and retained aliases after handle rebinding.
All 36 pass on kirimasim; pinned Verilator seeds 1/73 each give 12 pass and 24 known.
See [design, independent checks and limits](interaction-verification.en.md#class-conditional-return).

Generated subroutines and array state (Chapters 13×27 and 7×27, also 7×13) select 36 of 2,304 legal combinations.
They check default-argument reevaluation, local types/constants, function returns versus task copy-out,
array bounds and independent scopes after every call. kirimasim and pinned Icarus 13.0 pass all 36;
both pinned Verilator seeds record 11 pass and 25 known results.
See [design, independent checks and saved differences](interaction-verification.en.md#generated-subroutine-binding).

Class methods and package imports (Chapters 8×26) select 34 of 3,264 legal combinations.
They check method-local versus enclosing lookup, typed function/task results, shared package state,
object aliases and handle rebinding. All 34 pass on kirimasim; both fixed Verilator seeds record
18 pass and 16 known results, and fixed Icarus rejects all 34 builds.
See [design, independent checks and limits](interaction-verification.en.md#class-method-package-lookup).

Disable and deferred reports (Chapters 9×16) select 31 of 720 combinations. Check cancellation scope, input capture/side effects, live action data and ordinary control transfer. kirimasim matches all 31 cases, retaining sibling reports, captured-input side effects and settled history. Both fixed Verilator seeds record 13 pass and 18 known results. See [scope and complete-output replays](interaction-verification.en.md#deferred-disable-reports).

Deferred report arguments (Chapters 13×16) select 29 of 368 legal combinations, checking input capture, static references, width/signedness conversion and input-evaluation side effects. All 29 pass on kirimasim. Both fixed Verilator seeds record 29 known results; fixed Icarus rejects all 29 builds. Common expectations remain unchanged. See [design, independent checks and limits](interaction-verification.en.md#deferred-argument-capture).

Package change observers (Chapters 9×26 and 11×26) select 36 of 2,592 legal combinations. They check event/wait fanout, always_comb sensitivity through function reads, whole-word versus low-bit changes, X conditions, retained wake history, repeated writes and independent neighbors/packages. All 36 pass on kirimasim. See [design, independent checks and limits](interaction-verification.en.md#package-change-observers).

Package variables and NBA (Chapters 10×26) select 36 of 1,296 legal combinations, checking shared state across modules, captured values/indices, reservation order within one initial thread, delay and state conversion. All 36 pass on kirimasim. Both fixed Verilator seeds pass the 12 known-value cases; 24 requiring X/Z observations remain known two-state differences. See [design, independent checks and limits](interaction-verification.en.md#package-nba-capture).

Enums and generate (Chapters 6×27) select 36 of 1,056 legal combinations, checking per-element width/signedness/tables, next/prev navigation and held copies. All 36 pass on kirimasim. Both fixed Verilator seeds record 18 pass and 18 known results; fixed Icarus records 36 known. See [design, independent checks and limits](interaction-verification.en.md#generated-enum-navigation).

Clocking inputs and named-event waiters (Chapters 14×15) select 24 of 192 combinations. Check sample retention, live values, notification counts, fanout and rearming. kirimasim matches all 12 `#1step` and all 12 `#0` cases. Fixed Verilator seeds each record 12 pass and 12 known nonblocking-notification differences. See [design, controls and limits](interaction-verification.en.md#clocking-named-event).

<a id="previous-matrix-notes"></a>

## Previous chapter matrix measurements

The following entries track changes to the selection. The final comparison here uses kirimasim `9559fb63b20e`. The [latest CSVs](chapter-cross-matrix.en.md#execution-policy) use a later build.

The 2026-11-08 mapping contains 110 models and 4,416 selected cases across 189 unordered off-diagonal pairs. The [complete kirimasim f029ddd0eee1 local run](../coverage/interaction-results/cross110-kirimasim-f029ddd0-scopecaselit.json) records 3,915 pass, 487 unsupported and 14 failures; 83 models passed their entire selection.
On 2026-11-12 two models were revised so that they select no equal cases. The mapping now contains 110 models and 4,413 selected cases across the same 189 pairs. The [complete kirimasim 7de185f776a1 local run](../coverage/interaction-results/full-20261112-kirimasim-7de185f7-dpi-array.json), saved again the same day after one expected value of the model `dpi_openarray_shape` was corrected, records 3,915 pass, 484 unsupported and 14 failures; 83 models passed their entire selection.
On 2026-11-14 a model for where the run is ended and how it ends was added. The mapping now contains 111 models and 4,455 selected cases across 191 pairs. The [complete kirimasim afc7733c8167 local run](../coverage/interaction-results/full-20261114-kirimasim-afc7733c.json) records 3,967 pass, 484 unsupported and 4 failures; 86 models passed their entire selection.
On the same day a model for the regions of writes and reactions between a program and an interface was added. The mapping now contains 112 models and 4,485 selected cases across 192 pairs. The [complete kirimasim 77c27531437c local run](../coverage/interaction-results/full-20261114-kirimasim-77c27531.json) records 3,997 pass, 484 unsupported and 4 failures; 87 models passed their entire selection.
On the same day a model for the ways of placing program instances in the hierarchy was added. The mapping now contains 113 models and 4,509 selected cases across 193 pairs. The [complete kirimasim 77c27531437c local run](../coverage/interaction-results/full-20261114-kirimasim-77c27531-progmod.json) records 4,017 pass, 484 unsupported and 8 failures; 87 models passed their entire selection.
On 2026-12-02 a virtual interface route was added to the model of the regions between a program and an interface. The mapping now contains 113 models and 4,519 selected cases across the same 193 pairs. The [complete kirimasim 7881392117fa local run](../coverage/interaction-results/full-20261202-kirimasim-78813921.json) records 4,019 pass, 484 unsupported and 16 failures; 86 models passed their entire selection. The eight new failures call an interface task or function through a virtual interface ([kirimasim#149](https://github.com/kurochan001/kirimasim/issues/149)).
On 2026-12-05 concurrent assertions were added to the model of bit vector functions in assertions, and a model for assertion control was added. The mapping now contains 114 models and 4,552 selected cases across 195 pairs. The [complete kirimasim c738e43d910d local run](../coverage/interaction-results/full-20261205-kirimasim-c738e43d.json) records 4,306 pass, 238 unsupported and 8 failures; 95 models passed their entire selection.
On 2026-12-06 a model for cycle delays and synchronous drives was added. The mapping now contains 115 models and 4,583 selected cases across 197 pairs. The [complete kirimasim 683c3126d60d local run](../coverage/interaction-results/full-20261206-kirimasim-683c3126.json) records 4,343 pass, 232 unsupported and 8 failures; 97 models passed their entire selection.

[Check on baseline 67321079](https://github.com/kurochan001/kirimasim-tests/actions/runs/42120289584) passed pinned comparisons/static checks on the preceding 88-model suite.
[Nightly on the same baseline](https://github.com/kurochan001/kirimasim-tests/actions/runs/42136599265) and all its jobs succeeded; individual artifacts remain uninspected. Later additions are outside both runs.
The CSVs used the [2026-12-19 JST local run](../coverage/interaction-results/full-20261218-kirimasim-9559fb63.json) of kirimasim `9559fb63b20e`. Of 4,583 selected cases, 4,415 matched, none differed and 168 were unsupported. All selected cases matched in 101 of 115 models. The [Nightly comparison](#interaction-comparison) is reported separately. Each matrix uses one run.
The thirteen random profiles and their 96 Nightly passes do not enter these matrices.

- **12×15, event-loop transfers:** map the 24 skip/stop cases, adding one registered and one full-selection-pass model. Full-model success requires all 36, including twelve all-flow controls, in one saved run. See [design and independent evidence](interaction-verification.en.md#named-event-loop-transfer).

- **20×26, package queries:** map all 36 cases, adding one registered model and one full-selection-pass model. Full-model success requires all 36 in the same saved run. See [design and independent evidence](interaction-verification.en.md#package-array-query-scope).

- **13×24 and 12×24, program/task lifetime:** map all 36 cases to 13×24 and the eight early-return cases to 12×24; each has one model and one full-selection-pass model. Full-model success requires all 36 together. See [design and independent evidence](interaction-verification.en.md#program-task-frame-lifetime).

- **11×21 and 20×21, formatted scanning:** map the 24 part-select cases to 11×21 and the twelve runtime-format cases to 20×21. This model passes its full selection for both pairs. The literal formatting model also passes for 11×21. Full-model success still requires all 36 together. See [design and independent evidence](interaction-verification.en.md#formatted-scan-partial-write).

- **11×27 and 20×27, constant-expression/generate shape:** one model and one full-selection-pass model each, mapping all 36 cases. See [design and independent evidence](interaction-verification.en.md#generated-constant-expression-shape).

- **7×25, 20×25 and 13×20, interface array queries:** all 36 cases pass for this model. The simulation termination model also passes for 13×20. See [design and independent evidence](interaction-verification.en.md#interface-array-query-walk).

- **12×27 and 9×27, generated process loops:** one model and one full-selection-pass model each, mapping all 36 cases and strengthening 7×27. See [design and independent evidence](interaction-verification.en.md#generated-process-loop-transfer).

- **8×11 and 8×12, class selection/early return:** one model and one full-selection-pass model each. The former maps all 36 cases; the latter maps the 24 if/case cases. A full model pass still requires all 36 together. Observe dynamic/static dispatch, X/Z selection, typed returns, receiver updates, aliases and dead effects. See [design and independent evidence](interaction-verification.en.md#class-conditional-return).

- **13×27 and 7×27, generated subroutine/array binding:** all 36 subroutine cases map to both pairs. 13×27 has one full-selection-pass model; 7×27 now has two including generated loops. The existing **7×13** mapping gains this fourth model. Observe per-scope widths/ranges, default reevaluation, function/task results, neighbor retention and repeated calls. See [design and independent evidence](interaction-verification.en.md#generated-subroutine-binding).

- **8×26, class method/package lookup:** one model and one full-selection-pass model. All 34 cases check lexical import scope, typed function/task results, object identity and state retention through aliasing/rebinding. See [design, independent checks and limits](interaction-verification.en.md#class-method-package-lookup).

- **14×15, clocking inputs and named-event waiters:** one model. All 12 `#1step` and 12 `#0` cases passed in the December 19 run. Both fixed Verilator seeds record 12 pass and 12 known nonblocking-notification differences; fixed Icarus rejects all 24 builds. See [design, controls and limits](interaction-verification.en.md#clocking-named-event).
- **9×16, deferred reports:** all 31 cases pass. The other model, bit-vector functions in assertions, has unsupported cases. One of the two models therefore passes its full selection. No selected case differs in the December 19 run: the two `inside` cases and the four configuration parameter resets that failed on earlier builds now pass. See [triage and historical repair-build identities](cross-verification-followup.en.md).

- **7×18, reduction constraints:** all 13 cases in this model are unsupported. Seven call `sum` and six call `product` in a constraint. Both fixed Verilator seeds have output differences on all 13 original cases; auxiliary controls remain separate. See [design/evidence](interaction-verification.en.md#array-reduction-constraints-and-retention).
- **7×20, associative-array queries:** both models pass their full selections, with 18 associative-array queries and 40 array query loop cases. For the 18 associative-array cases, both fixed Verilator seeds produce 18 output differences and fixed Icarus rejects all 18 builds. See [design/evidence](interaction-verification.en.md#associative-array-domains-and-allocation).
- **9×14, clocking iff:** the cycle delay and synchronous drive model passes its full selection. The other model has 12 unsupported guarded clocking events. Each fixed Verilator seed has 4 passes and 8 known internal build errors. See [design/evidence](interaction-verification.en.md#clocking-event-guards-and-held-samples).
- **8×25, class virtual interfaces:** all 13 cases in the single model pass. Both fixed Verilator seeds pass all 13 cases. See [design/evidence](interaction-verification.en.md#class-virtual-interface-rebinding).
- **21×28, strength formatting:** one model and one all-selection-pass model. Current kirimasim and fixed Icarus Verilog 13.0 pass all 31 cases. See [design/evidence](interaction-verification.en.md#resolved-strength-formatting).
- **7×8, class arrays:** all 18 cases in the single model pass, including six fixed-array cases and 12 dynamic-array or queue cases. Both fixed Verilator seeds pass all 18 cases. See [design/evidence](interaction-verification.en.md#class-array-storage-and-shared-elements).
- **7×35, DPI open arrays:** one model, zero all-selection-pass models. The 18 static-array cases pass, and the 12 dynamic-array or queue cases are unsupported. Both fixed Verilator seeds pass 18 static-array cases; 12 dynamic-array/queue cases have known build failures. See [design/evidence](interaction-verification.en.md#dpi-open-array-shape-and-copyback).
- **14×16, clocking/assertion:** the clock specification used in this model is unsupported in all 18 concurrent assertion cases. Both fixed Verilator seeds pass all 18 cases. See [design/evidence](interaction-verification.en.md#clocking-inputs-and-assertion-clocks).
- **8×18, inherited constraints:** all 13 cases in the single model pass. Both fixed Verilator seeds pass all 13 cases. See [design/evidence](interaction-verification.en.md#constraint-inheritance-and-failure-retention).
- **10×35, DPI/NBA:** one model and one all-selection-pass model. All 18 cases pass. The 14 fixed Verilator passes are counted separately. See [design/evidence](interaction-verification.en.md#dpi-copyback-and-nba-capture).
- **6×15, event rebinding:** one registered model, zero all-selection-pass models. Its 27 cases combine rebinding before calls, before registration and after registration with input/ref/direct controls. All parse and type-check, but event-value operations are unsupported. See [design/evidence](interaction-verification.en.md#イベント変数の再結合と登録済み待機の保持).
- **8×15, mailbox/class handles:** one model, zero all-selection-pass models. All 36 cases combine FIFO, peek/get, capacity, null and bidirectional alias writes. Of the 36 cases, 27 pass and the nine using untyped mailboxes are unsupported. Fixed Verilator partial success is not added to kirimasim success. See [design/evidence](interaction-verification.en.md#mailboxのclassハンドルと別名経由の更新).
- **25×26 and 6×26, interface header import:** one model and one all-selection-pass model for each. The former maps all 36 cases; the latter maps 24 X/Z cases. Observations cover header type/function/default binding, formal conversion before operations and target-only overrides. See [design/evidence](interaction-verification.en.md#interfaceヘッダのimportとpackage関数の型変換).
- **27×29 and 6×29, sequential UDP generation:** one model and one all-selection-pass model per pair. The former maps all 36 cases, the latter 24 X/Z storage cases. Initialization, shared/partial clocks, guard retention/later capture and conversion order are observed. See [design/evidence](interaction-verification.en.md#generateで生成した逐次udpの状態と入力変換).
- **28×29, UDP arrays/strength:** one model and one all-selection-pass model. All 25 cases cover strength, other drivers, instance/packed ranges and shared versus distributed inputs. Independent and contended outputs and all four-state input pairs are observed; hierarchical indexing of individual primitive instances is excluded. See [design/evidence](interaction-verification.en.md#udpの配列接続と駆動強度の解決).
- **23×33 and 27×33, config/generate:** one model and one all-selection-pass model per pair. All 41 cases map to both pairs. Four of them, which kept defparam values after a global reset on earlier builds, now pass. Scope covers generated width/count/if/case structure under ordinary module-hierarchy configuration, not direct configuration inside generate. See [design/differences](interaction-verification.en.md#configのパラメータ設定とgenerateの形状).
- **4/6/10×24, program regions:** the program region model passes its full selection for each pair. The program/interface model also passes for 4×24. For the region model, chapter 4×24 maps all 36 cases, 6×24 maps 24 X/Z cases, and 10×24 maps six program-NBA output cases. Observations distinguish early module values, completed NBA chains, reservations, capture context and old values immediately after reservation.
- **25×27 and 6×25, generated interfaces:** one model and one all-selection-pass model each; all 36 cases and 24 X/Z storage cases respectively. Checks cover per-element widths, if/case structure, whole/modport connections, target/guard data/tags and storage conversion.
- **6×22 and 22×23, default_nettype:** one model and one all-selection-pass model each. All 40 cases cover default net types, explicit wires, port forms, widths, multi-driver resolution and another module after restoring settings.
- **9×24 and 15×24, program termination:** one model and one all-selection-pass model each. The former maps all 18 cases; the latter six named-event-wait cases. Checks cover natural termination, direct/task `$exit`, initial-process count, child/grandchild cancellation, another program's wakeup and implicit overall termination.
- **6×21, memory files:** both the memory file model with eight enum cases and the literal formatting model pass their full selections. **7×21** has two models and two all-selection-pass models including file monitoring. The memory model's 36 cases cover conversion, element values, explicit bounds/direction and untouched out-of-range elements.
- **23×26, package import:** one model and one all-selection-pass model; all 39 cases. Inputs, outputs and samples distinguish visibility, local declarations, defaults and import leakage into another parent scope.
- **10×28 and 6×28, continuous-assignment delay:** one model and one all-selection-pass model each. The former maps all 63 cases; the latter 28 bit-storage X/Z cases. Values, transition times and counts check scalar/vector delay selection, conversion and pending-update cancellation.
- **4×15, 13×15, 15×25 and 15×26, event arguments:** one model and one all-selection-pass model each. The 4/13×15 mappings use all 13 cases, interface uses five and package uses four; all 13 in the model pass. Chapter 10×15 also maps one model. Wakeup region/value, argument-mediated synchronization identity and independent events/instances are observed.
- **13×23 and 23×25, default arguments:** the model passes all 36 cases, with 15 interface cases mapped to 23×25. The hierarchical process control model also passes for 13×23. Checks identify default-expression declaration context and called instance. **13×25** has four models that pass their full selections, covering default arguments, implicit processes, interface member expressions and program/interface regions.
- **10×27, 23×27 and 26×27, generate:** one model and one all-selection-pass model each. All 36 cases observe type/constant selection, hierarchy, genvar constants and per-element continuous assignments.
- **9×25 and 13×25, implicit processes:** one mapped model with full-selection success, using seven interface cases and four interface-function cases respectively; the complete model's 36 cases pass. **9×13** also maps nine function cases checking sensitivity through function bodies.
- **10×12 and 10×25, loop assignments:** one model and one all-selection-pass model each. Chapter 10×25 maps seven interface assignments; all 36 model cases pass.
- **12×13 and 13×26, function return:** all 36 cases pass, including 12 package function cases mapped to 13×26. The package name lookup model also passes for 13×26.
- **6×8 and 8×13, class methods:** the single model has 34 passes. Two cases that pass a class property as a task’s `ref` argument are unsupported, so neither cell gains a fully passing model.
- Assertions map **4/6/10/11/25×16**, with zero all-selection-pass models for these five pairs because unsupported cases remain.
- **7×9, container waits:** one model and one all-selection-pass model.
- **4/6/10/25×14, clocking inputs:** all 36 selected cases pass. For 4×14 the cycle delay and synchronous drive model also passes its full selection, bringing the total to two.

Deferred report arguments map **13×16** with one model and one all-selection-pass model.
All 29 cases compare registration-time input capture, action-time static-reference reads, formal width/signedness conversion and input-evaluation side effects.
See [design and evidence](interaction-verification.en.md#deferred-argument-capture) for selection targets and exclusions.

Enum/generate maps **6×27** with one model and one all-selection-pass model. All 36 cases compare per-generated-element widths, tables, signedness, declaration-order navigation, wraparound and held state. See [design and evidence](interaction-verification.en.md#generated-enum-navigation) for targets and exclusions.

The package-NBA model itself maps **10×26, 4×26 and 7×26** and passes its entire selection. The first two map all 36 cases; 7×26 maps 24 array cases. Observations cover shared-object references, Active/NBA ordering, captured indices and retained neighbors/other packages. See [design, evidence and limits](interaction-verification.en.md#package-nba-capture).

Package observers add **9×26 and 11×26**, each with one model and one all-selection-pass model. The former maps all 36 cases, the latter the 12 logic X/Z cases. Existing 4×26 and 7×26 now each have two models and two all-selection-pass models including package NBA; the new array mapping uses 24 cases. Observations distinguish sensitivity, notifications, wake history, live data and retained values. See [design, evidence and limits](interaction-verification.en.md#package-change-observers).

## Earlier SVA checks

The [SVA reference evaluator](../tools/sva_reference/README.md) independently
reproduces 45 selected test outputs from sampled input traces. An optional
Yosys/SymbiYosys suite additionally compares its semantics with separately
written RTL models under unconstrained inputs. The catalogue passed 267 BMC
checks and 44 unbounded streaming PDR proofs on 2026-10-29, and its 267 cases
passed again on SymbiYosys 0.68 on 2026-11-24. It then had 272 cases; the five
added since passed when they were added. The
[boundary sweep](sva-formal-expansion-20261026.en.md) passed BMC and PDR for
all 111 cases, with bindings to 127 sequence fragments in 28 suite tests.
These sets overlap; the bindings cover Boolean sequence calculations, not
whole assertions or simulator behavior. Both sets include reachability
witnesses and deliberate-error counterexamples. They do not change oracle
metadata or simulator execution coverage. The
[SVA verification guide](sva-reference-formal-verification.en.md)
explains the scope, results and reproduction commands; the
[technical report](../tools/sva_reference/FORMAL_REVIEW.md) links the saved evidence.

## C code in the kirimasim runner

**Tests with C code.** The [suite runner](../tools/run_kirimasim.py) compiles the C code of `:dpi_c:` and `:vpi_c:` into a shared library and loads it with `-sv_lib` or `--vpi=`. It uses kirimasim's own `svdpi.h`, `vpi_user.h` and `sv_vpi_user.h`, which it finds from the executable in an installation or a source build; `--include DIR` names another directory. C code that does not compile fails the test, as with the other runners. This happens when these headers do not declare a name that the test uses. kirimasim tracks the missing names in issues [#265](https://github.com/kurochan001/kirimasim/issues/265) to [#272](https://github.com/kurochan001/kirimasim/issues/272) and [#283](https://github.com/kurochan001/kirimasim/issues/283). Nightly results up to 2026-12-18 count all 1,306 tests with C code as unsupported, because the runner did not run them.

## Earlier speed comparisons

For earlier measurements, see the [0.1.1 speed improvements on Mac (2026-11-17)](simulation-speed-20261117.md), the [archived speed comparison](readme-records-20261101.md#simulation-speed) and the [history](history.md).

## Project list at the earlier baseline

[kirimasim's diagram](https://github.com/kurochan001/kirimasim#related-repositories) shows how the projects relate. [Revisions run together](https://github.com/kurochan001/kirimasim/blob/main/docs/COMPATIBILITY.md) lists tested combinations. [kirima-meta](https://github.com/kurochan001/kirima-meta) tracks [11 repositories](https://github.com/kurochan001/kirima-meta/blob/main/manifest.toml), including this suite. [Baseline `2026.12.1`](https://github.com/kurochan001/kirima-meta/blob/b0da79695d9199122cf5a9d8840fe8ccd28cb1c6/manifest.lock.json) awaits integration testing.

| Repository | What it is |
| --- | --- |
| [kirimasim](https://github.com/kurochan001/kirimasim) | The SystemVerilog simulator |
| [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) | Conformance tests of IEEE 1800-2023 for simulators (this repository) |
| [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) | Conformance tests of IEEE 1800.2-2020 (UVM) for simulators |
| [kirimasim-unr](https://github.com/kurochan001/kirimasim-unr) | Searches for and replays coverage witnesses and checks proofs of unreachability |
| [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress) | Regression testing from a verification plan, with Excel reports |
| [kirimasim-bench](https://github.com/kurochan001/kirimasim-bench) | Speed comparisons of SystemVerilog simulators by one written method |
| [kirimaspice](https://github.com/kurochan001/kirimaspice) | The sister project: a SPICE circuit simulator |
| [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams) | The VPI bridge for mixed-signal simulation with kirimaspice |
| [kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi) | An FMI 3 co-simulation master |
| [kirima-meta](https://github.com/kurochan001/kirima-meta) | Cross-repository management of the series: it records the revisions of the repositories, this one included, builds them in dependency order and runs read-only reviews |
| [lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook) | A handbook of LSI verification whose runnable examples also check kirimasim |
| [kurochan001/slang](https://github.com/kurochan001/slang) | The fork of slang that kirimasim builds its front end from |

Outside the manifest, [kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests) compares [kirimasim-formal](https://github.com/kurochan001/kirimasim-formal) and [kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native) and replays counterexamples. [kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode) displays saved verification results.
