<a id="機能間クロス検証の補助証跡"></a>

# Auxiliary evidence for cross-feature verification

[English](README.en.md) / [日本語](README.md)

This directory keeps the records of selecting confirmation sources among the pinned releases, independent recalculation, minimal examples, fault injection and builds. For regression runs with the current inputs, see [`interaction-results/`](../interaction-results/); for what has been fulfilled, see the [interaction verification report](../../docs/interaction-coverage.en.md). The numbers of normal and fault conditions in this auxiliary evidence are not added to the passes of the suite or to the requirement coverage. A record whose input hash is out of date stays as history: it is not rewritten to the new hash, and a new check is recorded separately. "Latest" build means the latest at the time of each record, so check its commit and date.

<a id="current-evidence-checkpoint"></a>

## Current evidence checkpoint (2026-11-06 JST)

The selection now contains 115 models / 4,583 cases; for the model added last, see the [independent check of cycle delays and synchronous drives](#cycle-delay-drive-qualification).
[`handoff-ci-67321079-20261106.json`](handoff-ci-67321079-20261106.json) records successful Check/Nightly workflows and all jobs on baseline 67321079. Individual artifacts remain uninspected; retain the older detailed checkpoints below separately.
[`check-9c39d865-20261106.json`](check-9c39d865-20261106.json) confirms Check’s pinned comparisons/static checks for the preceding 86-model suite.
[`formal-ci-19cd790a-20261105.json`](formal-ci-19cd790a-20261105.json) records an 82-model formal Nightly/publish and 96 random passes; these are separate runs.
The new 36 cases have not run in Check/Nightly. The 252 cases added since generated loops remain outside this earlier artifact-reviewed Nightly.
These two sentences describe 2026-11-06. Nightly runs since 2026-11-15 use suites that contain all the models of their day, but no record in this directory reviews their individual artifacts. The execution check of each Nightly is in [Feature interaction execution](https://github.com/kurochan001/kirimasim-tests/blob/results/interaction-coverage.en.md) on the `results` branch.

<a id="checkpoint-9926160a"></a>

## Previous formal evidence (2026-11-04 JST)

[`formal-ci-9926160a-20261104.json`](formal-ci-9926160a-20261104.json) records successful Check and Nightly on suite `9926160a`,
including successful publication. All 2,922 finite selected cases on kirimasim `9113955914d8` retain the input fingerprints and statuses
of cross79: 2,389 pass, 529 unsupported and four config failures; 52 full-selection-pass models across 114 mapped chapter pairs.
All 96 random cases across thirteen profiles are valid passes, separately from fixed-suite evidence.
The record hashes the original artifacts and verifies all saved random outputs; independent saved-SV interpretation covers 14 array and eight package programs.
These are read-only checks of existing evidence, not new simulator executions or additional coverage.
The fixed suite also records five ordinary specify-condition tests improving from unsupported to pass;
their identities and unchanged input fingerprints are recorded separately from the finite selection and ratchet gate.
The [previous checkpoint](formal-ci-e8d991a9-20261104.json) remains unchanged.
See [that checkpoint](../../docs/nightly-results.en.md#checkpoint-9926160a) for versions, times and workflow links.

Random development evidence remains dated and separate:

- Extension records and actual replay manifests: [five](random-cross-five-profiles.json) / [manifest](random-cross-five-profiles-manifest.json),
  [seven](random-cross-seven-profiles.json) / [manifest](random-cross-seven-profiles-manifest.json),
  [nine](random-cross-nine-profiles.json) / [manifest](random-cross-nine-profiles-manifest.json),
  [eleven](random-cross-eleven-profiles.json) / [manifest](random-cross-eleven-profiles-manifest.json),
  [thirteen](random-cross-thirteen-profiles.json) / [manifest](random-cross-thirteen-profiles-manifest.json).
- [Thirteen-profile stabilization](random-stabilization-20261103.json): 1,152 local passes, 864 independently interpreted saved array/package programs;
  288 packed-write programs use the existing execution/reference comparison. See [scope and commands](../../docs/random-cross-verification.en.md#thirteen-profile-stabilization).
- Qualification records and saved stimuli of the additional profiles for explicit selection: [two packed profiles](random-packed-20261117/qualification.json) (2026-11-17),
  [integral power](random-power-20261119/qualification.json), [wide conditional and comparison](random-wide-values-20261119/qualification.json),
  [wide shift and cast](random-wide-bitops-20261119/qualification.json), [wide numeric format and scan](random-format-scan-20261119/qualification.json)
  and [wide bit queries](random-wide-queries-20261119/qualification.json) (all 2026-11-19).
  `seed-1/manifest.json` in each directory can be read with `--replay`. See [scope and results](../../docs/random-cross-verification.en.md#opt-in-packed-profiles) and the sections after it.

The finite models added on 2026-11-03 are [deferred arguments](deferarg.json), [generated enums](genenum.json),
[package NBA capture](pkgnba.json) and [package change observers](pkgwatch.json).
Each retains separate `*-build.json` and `*-fixed-replays.json` records in this directory.
Their designs, controls, fixed-release known differences and limits are in the [model guide](../../docs/interaction-verification.en.md).
Original failures and introduction-time uncommitted-build records below remain historical evidence.

<a id="固定リリースの確認元選別"></a>

## Choosing which fixed release confirms a result

`20261029-query/` contains the JSON of a preliminary check and reruns with Icarus Verilog 13.0. The first run executed the 132 cases of three additional models, and the next five runs the 60 cases of the bit-vector function model. The numbers of matches among these 60 cases were 54, 52, 55, 56, 53 and 54 in order; 51 cases matched in all six runs. The results varied for 9 cases of concatenation or replication wider than 64 bits whose argument width is not a multiple of 32.

No Icarus oracle is registered for these 9 cases. The 2-state cases that matched with both seeds of Verilator use Verilator as their confirmation source, and the others keep the expected value based on the standard. This record is not a reason to remove cases from the denominator of the model or to relax expected values.

Later, in the [Ubuntu 24.04 environment of Check](https://github.com/kurochan001/kirimasim-tests/actions/runs/40893253924), `$countones` also differed in 12 cases that had matched in the six local runs. An [excerpt of the failing lines](20261029-query-linux-check.log) is saved with the commit and the URL of the job. The argument widths of these 12 cases are 2, 33 and 34 bits. Together with the earlier 9, no Icarus oracle is registered for the 21 cases whose argument width after concatenation or replication is not a multiple of 32. The remaining 39 cases count as confirmed with Icarus. The 12 cases are classified as 4-state and are not checked with Verilator. They are not relabeled as confirmed with Verilator and stay standard-only.

The JSON keeps the input hashes from before the oracle metadata and the comments about the differences were added. It is not used for the current execution coverage. Results for the current sources are made by a new run and saved separately in [`interaction-results/`](../interaction-results/). Do not rewrite the hashes of the old JSON to the current values.

<a id="複合シフト代入の確認"></a>

## Checking compound shift assignments

[`20261030-compound-shift.json`](20261030-compound-shift.json) contains the upstream commit of kirimasim confirmed at the start of the run, the fingerprints of the binary before and after the build, the independent comparison method for the expected values, a fault injection that evaluates the index on the left-hand side twice, and the detailed output of two part-select cases of Verilator with both seeds. The source of the fault injection only confirms detection and is not used as a regression test. Do not add this file to the current number of passes. Repeat the check if the inputs change.

<a id="集合所属判定の確認"></a>

## Checking set membership

[`20261030-inside.json`](20261030-inside.json) is evidence of the build and binary fingerprint of kirimasim confirmed just before the run, a minimal 2/3-bit example that compares an array, individual enumeration and direct comparison, control conditions for bit/logic and signedness, and a fault injection that reads only the first element of the individual enumeration. The mismatch of the implementation and the detection of a fault by the checker are saved separately and are not added to the ordinary execution coverage. The current regression results are `interaction-results/cross27-*.json`.

[`20261030-inside-fc4cc356.json`](20261030-inside-fc4cc356.json) is a second check on the same day. It contains the build and binary fingerprint of upstream main `fc4cc356` confirmed just before the run, a rerun of the two minimal examples above, additional minimal examples with other values on the left and other numbers of elements, the same comparison evaluated as a constant, and the output of the handwritten test [`test_inside_array_set_mixed_sign_width`](../../tests/ch11/test_inside_array_set_mixed_sign_width.sv) with kirimasim and with seeds 1 and 73 of Verilator 5.052. In the additional examples, the result of the array form is wrong in opposite directions for `111` and `011` on the left, which shows that the signed elements of the array are sign-extended for the comparison. The comparison evaluated as a constant gives the expected value.

<a id="範囲指定の確認"></a>

## Checking range specifications

[`20261030-range.json`](20261030-range.json) is the confirmation record of `membership_range@1`. It contains the build and binary fingerprint of upstream main `f303beca` confirmed just before the run, the independent comparison method for the expected values, a small example of a range with `$` as an endpoint, and its output with kirimasim and with seeds 1 and 73 of Verilator 5.052. kirimasim gives the expected values; Verilator gives the same result with both seeds, and it differs from the expected value. For seven fault injections, each replacing one rule of the reference model with a wrong one, the number of cases whose output changes is recorded too. The fault injections confirm the power of detection and are not added to the ordinary suite or the execution coverage. The current regression results are `interaction-results/cross28-*.json`.

<a id="case-insideの確認"></a>

## Checking case inside

[`20261030-case-inside.json`](20261030-case-inside.json) is the confirmation record of `case_inside_selection@1`. It contains the build and binary fingerprint of upstream main `f303beca` confirmed just before the run, the independent comparison method for the expected values, a minimal 2/3-bit example that compares an item of a signed array with an item of the same value and its output with kirimasim, the output of kirimasim for the generated tests that did not match, and the fact that the minimal example could not be built with Verilator 5.052. For seven fault injections, each replacing one rule of the reference model with a wrong one, the number of cases whose observation changes is recorded too. The fault injections confirm the power of detection and are not added to the ordinary suite or the execution coverage. The current regression results are `interaction-results/cross29-*.json`.

<a id="イベントorとiffの確認"></a>

## Checking event OR and iff

[`20261031-event-iff.json`](20261031-event-iff.json) is the confirmation record of `event_or_iff@1`. With kirimasim `17b7192b4f05`, whose version was compared with upstream main, all 4 selected rows matched. All seven kinds of mistakes were detected as differences of the output: mixing up the conditions, applying a condition to both terms, dropping the right-hand term, waking up on a condition, rejecting a mix of known 1 and X, dropping a repeated trigger of a named event, and making the NBA immediate. The original generator, the checking tool, the fingerprints of the generated SV and expected values, and each change with its verdict are saved. Fault injections are not added to the number of tests of the ordinary suite or to the execution coverage.

To check again, fetch and build the latest upstream just before the run, confirm that the versions agree, and run the following. Specify a new file name and do not overwrite earlier evidence.

```sh
python3 tools/qualify_event_iff.py --kirimasim BIN --commit VERIFIED_COMMIT \
  --json coverage/interaction-qualification/NEW-event-iff.json
```

The ordinary saved runs are `interaction-results/cross30-kirimasim-17b7192b.json` and `interaction-results/event-or-iff-20261031-*.json`.

<a id="キュー要素の参照の確認"></a>

## Checking references to queue elements

[`20261031-queue-ref.json`](20261031-queue-ref.json) is the confirmation record of `queue_element_reference@1`. With kirimasim `29ad73153518`, whose build was compared with upstream main, the 4 selected positive controls matched, and eight kinds of mistakes were detected: selecting the wrong element, passing by value, replacing a method with an assignment of the whole queue, dropping a write, wrongly keeping a reference after an assignment of the whole queue, writing through a deleted reference into the current queue, dropping the capacity limit, and turning a logic input into bit. Syntax errors, unsupported features and abnormal termination do not count as detected faults. The build and the binary, the generator, the checking tool, the fingerprints of the SV and expected values, and the changes with their verdicts are saved. Fault injections are not added to the ordinary execution coverage.

After fetching and building the latest upstream and comparing the versions, this can be run again with a new output file.

```sh
python3 tools/qualify_queue_ref.py --kirimasim BIN --commit VERIFIED_COMMIT \
  --json coverage/interaction-qualification/NEW-queue-ref.json
```

The ordinary saved runs are `interaction-results/cross31-kirimasim-29ad7315.json` and `interaction-results/queue-ref-20261031-*.json`. [`20261031-queue-ref-verilator.json`](20261031-queue-ref-verilator.json) records a rerun of the pinned release with the same options for one case, an assignment of a concatenation to a bounded queue, which the ordinary runner had recorded as giving no output. The build succeeded, and both seeds ended with SIGBUS. The source code was not examined.

<a id="引数の結合と添字変更の確認"></a>

## Checking argument binding and index changes

[`20261031-binding.json`](20261031-binding.json) is the confirmation record of `argument_binding_index@1`. With kirimasim `a08e3489b8ab`, whose build was compared with upstream main, the 4 selected positive controls matched, and eight kinds of mistakes were detected: binding to the wrong element, passing ref by value, dropping a write to ref, passing const ref by value, turning input into a reference, dropping a later update of the parent, turning logic into bit, and corrupting guard elements. Syntax errors, unsupported features and abnormal termination do not count as detection; only a difference of the output after normal termination does. The fingerprints of the binary, the generator, the checking tool, the generated SV and the expected values, and each change with its verdict are saved. Fault injections are not added to the ordinary suite or the execution coverage.

After fetching and building the latest upstream and comparing the versions, this can be run again with a new output file.

```sh
python3 tools/qualify_binding.py --kirimasim BIN --commit VERIFIED_COMMIT \
  --json coverage/interaction-qualification/NEW-binding.json
```

The ordinary saved runs are `interaction-results/cross32-kirimasim-a08e3489.json` and `interaction-results/binding-20261031-*.json`.

<a id="mailboxのclassハンドルと別名経由の更新"></a>

## Mailbox class handles and updates through aliases

[`20261101-mailbox.json`](20261101-mailbox.json) is the auxiliary record of [`mailbox_class_alias`](../../docs/interaction-verification.en.md#mailboxのclassハンドルと別名経由の更新). With the pinned Verilator 5.052, the six mandatory cases with known values and typed mailboxes matched as normal controls, and 19 kinds of mistakes were detected as differences of the output after normal termination. They concern the FIFO order, shared handles, updates in both directions, capacity and null, the independence of separate mailboxes and so on. A compile error or abnormal termination alone does not count as a detected fault. Typeless mailboxes and X/Z are outside this fault injection.

[`20261101-mailbox-build.json`](20261101-mailbox-build.json) records the upstream commit, build and binary fingerprint of kirimasim confirmed just before the full regression, and that the inputs and result categories of the earlier 2,292 cases were kept. [`20261101-mailbox-prior-digests.json`](20261101-mailbox-prior-digests.json) records fingerprints showing that the earlier generated files, saved runs, model plans and totals did not change. Auxiliary records are not added to the ordinary number of passes.

```sh
python3 tools/qualify_mailbox.py --verilator verilator --seed 1 \
  --output coverage/interaction-qualification/NEW-mailbox.json
```

Specify a new output file that does not overwrite existing evidence.

<a id="イベント変数の再結合と登録済み待機の保持"></a>

## Rebinding of event variables and retention of registered waits

[`20261101-event-rebind-build.json`](20261101-event-rebind-build.json) is the record for [`event_rebinding`](../../docs/interaction-verification.en.md#イベント変数の再結合と登録済み待機の保持): the upstream version and the build of kirimasim agree, the binary did not change, the syntax and semantic analysis of the 27 cases succeeded, and the inputs and result categories of the earlier 2,328 cases were kept. [`20261101-event-rebind-prior-digests.json`](20261101-event-rebind-prior-digests.json) contains the fingerprints of the earlier 6,786 generated files, the plans of 54 models, 157 saved runs and the totals of the earlier models.

kirimasim does not support this behavior, and the pinned Icarus and Verilator fail to build it, so there is no record of a fault injection that ran in SystemVerilog. The sensitivity of the observations to 13 kinds of abstract mistakes, confirmed with the independent reference model, is not added to the number of faults detected in execution either.

<a id="dpiの書戻しとnbaの確認"></a>

## DPI copyback and NBA checks

[`dpi-nba.json`](dpi-nba.json) records independent bit-string/C ABI checks of all 144 rows, a passing control and four faults detected by output differences.
[`dpi-nba-build.json`](dpi-nba-build.json) records the latest kirimasim commit verified before execution, the binary fingerprint, 18 successful parses and the full cross-run location.
Both fixed Verilator seeds have 14 pass and 4 known; the 18 new cases need unsupported C loading in kirimasim. Partial successes are not merged, and auxiliary experiments are not added to normal pass counts.
See [scope and reproduction](../../docs/interaction-verification.en.md#dpi-copyback-and-nba-capture).

<a id="継承制約と失敗時の値の保持の確認"></a>

## Constraint inheritance and failure-retention checks

[`constraint-inheritance.json`](constraint-inheritance.json) records independent named-block composition/candidate enumeration for all 96 rows, two passing controls and five faults detected by output differences.
[`constraint-inheritance-build.json`](constraint-inheritance-build.json) records the verified latest upstream kirimasim commit, binary fingerprint, 13 successful parses and full-run location.
Both fixed Verilator seeds pass all 13 cases; randomize is unsupported in kirimasim. Auxiliary experiments are not added to normal pass counts.
See [scope and reproduction](../../docs/interaction-verification.en.md#constraint-inheritance-and-failure-retention).

<a id="clocking変数とアサーションの確認"></a>

## Clocking-input and assertion checks

[`clockassert.json`](clockassert.json) records an independent time/region-history comparison for all 288 rows, two passing controls and five faults detected by output differences.
[`clockassert-build.json`](clockassert-build.json) records the verified latest upstream kirimasim commit, binary fingerprint, 18 successful parses and full-run location.
Both fixed Verilator seeds pass all 18 cases; concurrent assertions are unsupported in kirimasim. Auxiliary experiments are not added to normal pass counts.
See [scope and reproduction](../../docs/interaction-verification.en.md#clocking-inputs-and-assertion-clocks).

<a id="dpi-open-arrayの形状と書戻しの確認"></a>

## DPI open-array shape and copyback checks

[`dpi-array.json`](dpi-array.json) records independent checks of all 168 rows, the real C helper against a test ABI for all rows at two output initialization poisons, one passing control and five output-difference faults.
The ABI stub uses separated elements and canaries; it does not verify simulator marshalling of dynamic arrays or queues.
[`dpi-array-20261112.json`](dpi-array-20261112.json) is the same check after the expected `svIncrement` of a dynamic array or queue of one element was corrected to -1 on 2026-11-12 (20.7, H.12.2): all 168 rows, both initialization poisons, the control and the five faults.
The [all-row record](dpi-array-all-rows-20261112.json) is one run of all 168 rows after the correction. Verilator 5.052 matches the 72 rows with a fixed-size actual and cannot build the other 96; kirimasim and Icarus Verilog 13.0 execute no row. It enters neither the fixed suite nor requirement coverage.
[`dpi-array-build.json`](dpi-array-build.json) records the latest-upstream-verified kirimasim version, binary fingerprint and all 30 parse outcomes.
The normal runner stops all 30 before execution for unsupported C loading; separate parsing accepts 24 and rejects 6 legal queue cases during type matching.
Both fixed Verilator seeds pass 18 static-array cases; 12 dynamic-array/queue cases have known build failures.
See [scope and reproduction](../../docs/interaction-verification.en.md#dpi-open-array-shape-and-copyback).

<a id="クラスの浅いコピーと配列の確認"></a>

## Class shallow-copy and array checks

[`class-array.json`](class-array.json) records an independent object-graph comparison for all 240 rows, two passing controls and six faults detected by output differences.
[`class-array-build.json`](class-array-build.json) records the latest-upstream-verified kirimasim version, binary fingerprint, 18 successful parses and full-run location.
Both fixed Verilator seeds pass all 18 cases; kirimasim passes 6 fixed-array cases and reports 12 unsupported dynamic-array/queue cases. Auxiliary experiments are not added to normal pass counts.
See [scope and reproduction](../../docs/interaction-verification.en.md#class-array-storage-and-shared-elements).

<a id="解決済み駆動強度の表示の確認"></a>

## Resolved-strength formatting checks

[`strength-format.json`](strength-format.json) records an independent drive-contribution/priority comparison for all 180 rows, three format-API controls and five faults detected by output differences.
[`strength-format-build.json`](strength-format-build.json) records the latest-upstream-verified kirimasim version, binary fingerprint, 31 successful parses and full-run location.
Fixed Icarus Verilog 13.0 passes all 31 cases. The addition-time unsupported-`%v` record for kirimasim `f2d9a1136576` is retained; current kirimasim `80859f34f0aa` passes all 31. Auxiliary experiments are not added to normal pass counts.
See [scope and reproduction](../../docs/interaction-verification.en.md#resolved-strength-formatting).

<a id="クラス内virtual-interfaceの再結合の確認"></a>

## Class-held virtual-interface rebinding checks

[`vif-class.json`](vif-class.json) records independent binding graphs for all 192 rows, three passing controls and six output-difference faults.
[`vif-class-build.json`](vif-class-build.json) records the latest-upstream-verified kirimasim version, binary fingerprint, 13 successful parses and full-run location.
Both fixed Verilator seeds pass all 13 cases; kirimasim reports unsupported class-held virtual-interface types. Auxiliary experiments are not added to normal pass counts.
See [scope and reproduction](../../docs/interaction-verification.en.md#class-virtual-interface-rebinding).

<a id="clocking-eventのiffとサンプル保持の確認"></a>

## Clocking-event iff and sample-retention checks

[`clockiff.json`](clockiff.json) records independent event queues for all 288 rows, three controls and six output-difference faults.
Two vector auxiliary controls use an explicit reduction-OR condition; their success is separate from the original cases.
[`clockiff-build.json`](clockiff-build.json) records the latest-upstream-verified kirimasim version, binary fingerprint, 12 successful parses and full-run location.
Each fixed Verilator seed passes 4 scalar-guard cases; 8 vector cases have known internal build errors. kirimasim reports unsupported guarded clocking events.
See [scope and reproduction](../../docs/interaction-verification.en.md#clocking-event-guards-and-held-samples).

<a id="連想配列問い合わせの独立検算"></a>

## Independent associative-query checks

[`assocquery.json`](assocquery.json) compares all 216 `associative_array_queries@1` rows with a separate entry list and boundary table.
Selected-case expectations distinguish six Python specification-model mutations. These are neither executed SystemVerilog faults nor successful simulator normal controls.
Both fixed Verilator seeds have output differences on all 18 cases; fixed Icarus rejects all 18 builds. No fixed oracle is added.
[`assocquery-build.json`](assocquery-build.json) records the latest kirimasim commit verified immediately before execution, build version, binary fingerprint and parse results.
All 18 parse successfully but encounter unsupported typed associative-array variables at runtime. Normal saved runs are `interaction-results/cross64-*.json`.
See [design and limits](../../docs/interaction-verification.en.md#associative-array-domains-and-allocation).

<a id="配列リダクション制約と補助対照"></a>

## Array-reduction constraints and auxiliary controls

[`randreduce.json`](randreduce.json) independently checks all 192 rows with literal endpoints and bit-serial arithmetic.
Four fixed-array auxiliary controls add an element-type cast only to the natural observation, preserving constraints and expected output. Seven faults produce output differences after normal termination.
These are neither original-case passes nor execution qualification of dynamic size retention. Both fixed Verilator seeds differ on all 13 original cases; fixed Icarus rejects the builds.
[`randreduce-build.json`](randreduce-build.json) records the upstream commit verified immediately before execution, build version, binary fingerprint and parsing.
All 13 parse: 8 fixed cases encounter unsupported randomize, and 5 dynamic cases encounter unsupported class-array operations. Normal saved runs are `interaction-results/cross65-*.json`.
See [design and limits](../../docs/interaction-verification.en.md#array-reduction-constraints-and-retention).

<a id="件数制限付きランダム比較の導入確認"></a>

## Bounded random comparison qualification

[`random-cross.json`](random-cross.json) records local validation on kirimasim `866abf4d86d1`, built after verifying upstream main immediately before execution.
Seeds 1/73 pass 96 cases each and seed 20261102 passes 256: 448 total. One saved-stimulus replay has byte-identical SV/expectations.
An intentional SV operator change terminates normally and is detected by output difference. Fixed Icarus Verilog 13.0 also matches 12 samples across the three profiles.
[`random-cross-manifest.json`](random-cross-manifest.json) retains the actual 96-case corpus.
Random runs, replay and fault injection do not increase fixed-suite counts or passing-model counts and are not successful GitHub Nightly execution.
See [scope, limits and replay](../../docs/random-cross-verification.en.md).

<a id="aggregate-event-lifetime-checks"></a>

<a id="構造体内イベントの寿命の独立検算"></a>

## Independent aggregate-event lifetime checks

[`eventlife.json`](eventlife.json) records independent interpretation of all 432 SV stimulus rows using objects, frames and an event queue, checked against expected output.
Eight source mutations produce interpreted output differences or stranded waits. These are not executed SV faults or successful runtime controls.
Fixed Icarus/Verilator reject all 18 builds; no oracle is added.
[`eventlife-build.json`](eventlife-build.json) records the upstream commit checked immediately before execution, build version, binary fingerprint, 18 successful parses and the full cross-run location.
kirimasim execution lacks event-value operations. See [design and limits](../../docs/interaction-verification.en.md#aggregate-event-lifetime).

<a id="sv-dpi-array-query-checks"></a>

<a id="svdpi配列問い合わせの独立検算と実行"></a>

## Independent SV/DPI array-query checks and execution

[`dpiquery.json`](dpiquery.json) records independent declaration/query checks for all 1,152 rows and 2,304 calls to the actual C probe through a test-owned ABI stub.
Synthetic shapes do not qualify simulator marshalling. Three original normalized-packed controls and six SV/C mutants all execute with exit zero; faults are detected through output differences.
These controls do not qualify offset-packed or open-packed execution. Normal fixed Verilator runs record 11 pass and eight known results.
[`dpiquery-v2.json`](dpiquery-v2.json) is the same check for model version 2 (2026-11-12): all 832 rows, 1,664 calls, three controls and six detected faults. Normal fixed Verilator runs record six pass and ten known results for its 16 cases.
The [all-row record](edgedpiquery-all-rows.json) is one run of all 4,032 rows of `edge_event_expression` version 2 and all 832 rows of this model, and enters neither the fixed suite nor requirement coverage. kirimasim and Icarus match every edge row. Only Verilator executes rows of this model: 176 match, 240 differ and 416 are rejected.
[`dpiquery-build.json`](dpiquery-build.json) records the build checked against latest upstream, binary fingerprint, 19 successful parses and full cross-run location.
The kirimasim runner classifies C-backed tests as unsupported before execution, leaving DPI execution unconfirmed.
See [design and limits](../../docs/interaction-verification.en.md#sv-dpi-array-queries).

<a id="sdf-conditional-path-checks"></a>

<a id="sdf条件付きパスの検算と実行"></a>

## SDF conditional-path checks and execution

[`sdfpath.json`](sdfpath.json) records independent parsing/event-heap checks for all 288 emitted specify/SDF/stimulus rows.
Three original plain/ABSOLUTE controls and six SV/SDF mutants execute on fixed Icarus with exit zero; faults are detected through output differences.
Three COND/CONDELSE/INCREMENT mutations are interpreted only and are kept separate from runtime fault detection.
Normal fixed Icarus runs record three pass and 15 known results; both fixed Verilator seeds record 18 known results.
[`sdfpath-build.json`](sdfpath-build.json) records the upstream commit checked immediately before execution, build version, binary fingerprint, 18 successful parses and full cross-run location.
kirimasim execution lacks conditional paths or $sdf_annotate. See [design and limits](../../docs/interaction-verification.en.md#sdf-conditional-paths).

<a id="checker-assertion-sampling-checks"></a>

<a id="checkerサンプリングの独立検算と実行"></a>

## Independent checker-sampling checks and execution

[`checksample.json`](checksample.json) records independent region-model checks of all 1,296 emitted connection/clocking/stimulus rows.
Five original controls and seven SV mutants all execute with exit zero; faults are detected through output differences.
Two separate known-difference replays are not counted as controls or detected faults. A one-bit-vector same-slot NBA makes checker and module reference record the same old live value.
Both fixed Verilator seeds record 25 pass and two known results; fixed Icarus rejects all 27 builds.
[`checksample-build.json`](checksample-build.json) records the build checked against latest upstream, binary fingerprint, 27 successful parses and full cross-run location.
kirimasim execution lacks checker instances. See [design and common-error detection](../../docs/interaction-verification.en.md#checker-assertion-sampling).

[`checksample-m4.json`](checksample-m4.json) records seven matches and 44 explicit deferrals using existing M4 input traces.
The two new checker candidates remain source-hashed, reasoned M4 deferrals, separate from cross-specific checks or simulator replays.

<a id="program-assertion-attempt-checks"></a>

<a id="programアサーション試行の独立検算と実行"></a>

## Independent program-assertion attempt checks and execution

[`progassert.json`](progassert.json) records independent interpretation of all 648 emitted connection/stimulus/property/action rows.
Six original plain/overlapped controls and seven actual SV faults execute with exit zero; output differences detect faults.
Two known nonoverlapped replays are not controls or detected faults.
Both fixed Verilator seeds record 18 pass and nine known results. In the two separate replays, program and module both count a success before the first
next-cycle attempt completes, so independent attempt-start/completion expectations supplement implementation comparison.
[`progassert-build.json`](progassert-build.json) records upstream fetched immediately before execution, revision, binary hash,
parsing and full cross-run results. See [design and limits](../../docs/interaction-verification.en.md#program-assertion-attempts).

[`progassert-m4.json`](progassert-m4.json) records seven matches and 53 deferrals using existing input traces.
Nine new candidates receive source-hashed deferral reasons, not M4 passes or new simulator executions.

<a id="container-coverage-sampling-checks"></a>

<a id="コンテナ更新とsampleの独立検算実行"></a>

## Independent container-mutation and sample checks

[`cgsample.json`](cgsample.json) records separate interpretation of storage, copies, mutations, sample order, arguments, guards and bin histories for all 1,056 rows.
Six original controls and seven actual SV faults execute with exit zero; output differences detect faults.
Both fixed Verilator seeds match all 33 cases. Use a singleton empty-container bin and set at_least directly on each coverpoint.
Single-coverpoint groups expose percentages; coverpoint-query APIs, ref outputs and group-default inheritance are outside scope.
[`cgsample-build.json`](cgsample-build.json) records upstream fetched immediately before execution, revision, binary hash, 33 successful parses and full cross results.
kirimasim covergroup execution remains unsupported. See [design and limits](../../docs/interaction-verification.en.md#container-coverage-sampling).

<a id="deferred-disable-report-checks"></a>

<a id="disableと遅延報告の独立検算再現"></a>

## Independent disable/deferred-report checks and replays

[`deferdis.json`](deferdis.json) records independent AST/control-flow/per-process queue and input-capture checks for all 720 rows.
Six fixed-Verilator controls, seven SV faults and three known replays all exit zero; known differences are not controls or detected faults.
Both normal seeds record 13 pass and 18 known results. These controls do not qualify label cancellation, outer flushing or Reactive timing.
[`deferdis-build.json`](deferdis-build.json) records latest-upstream build/parsing of all 31 inputs, 26 pass and five label-cancellation failures.
[`deferdis-native.json`](deferdis-native.json) records a fresh-fetch/build replay of all five output differences, with complete outputs.
Other sites and input-evaluation counts match; four inner/task/outer/live controls pass. Only stderr execution paths are replaced for publication.
A separate empty-target-report cover control does not establish successful label cancellation.
See [design and limits](../../docs/interaction-verification.en.md#deferred-disable-reports).

<a id="class-method-package-lookup-checks"></a>

## Class method/package lookup qualification

[`classimp-final.json`](classimp-final.json) independently interprets all 3,264 legal emitted programs using declared types,
lexical imports, object identities and integer value/X/Z planes. Four native controls and eight actual SV faults
all terminate normally; output differences detect every fault. These are auxiliary checks, not extra suite passes.
[`classimp-build-final.json`](classimp-build-final.json) records a latest-main fetch/configure/build, 34 successful parses and
one complete 2,956-case native run: 2,423 pass, 529 unsupported and four existing config failures.
All 34 additions pass; the preceding 2,922 inputs and statuses are unchanged. Matrices use this single local snapshot,
with 80 models / 115 chapter pairs and 53 full-selection-pass models; formal CI still covers the preceding selection.
[`classimp-fixed-replays-final.json`](classimp-fixed-replays-final.json) identifies pinned Verilator seeds 1/73 (18 pass, 16 known each)
and pinned Icarus 13.0 (34 known build rejections), along with driver/runtime executable fingerprints.
Only the 18 non-fourstate cases matching both fixed Verilator seeds gain its oracle; other expectations are unchanged.
See [design, limits and rerun commands](../../docs/interaction-verification.en.md#class-method-package-lookup).

[`classimp-metadata-correction.json`](classimp-metadata-correction.json) preserves eight required four-state input-tag corrections. SV bodies/expectations are unchanged; earlier snapshots retain their old fingerprints and are not merged into final successes.

<a id="generated-subroutine-qualification"></a>

## Generated subroutine/array binding qualification

[`gensub.json`](gensub.json) independently elaborates and interprets all 2,304 legal emitted programs.
Four native controls and nine real SV faults terminate normally, and all faults are detected by output differences.
Source, input and binary fingerprints are stable across qualification. [`gensub-build.json`](gensub-build.json) identifies
latest-main core `162222153c57`, 36 successful parses and a single complete 2,992-case run:
2,459 pass, 529 unsupported and four existing config failures. All 36 additions pass; the preceding 2,956 inputs/statuses are unchanged.
At that addition, matrices used this run: 81 models, 117 chapter pairs and 54 full-selection-pass models.
[`gensub-fixed-replays.json`](gensub-fixed-replays.json) records pinned Icarus 13.0 (36 pass) and Verilator 5.052 seeds 1/73 (11 pass, 25 known each).
All 36 receive Icarus oracles; two-state observations are not four-state qualification.
[`gensub-known-replays.json`](gensub-known-replays.json) retains full original-task outputs and an
[exact function control](gensub-function-control/) with unchanged expectations. Only retained results differ in the original task case;
Icarus and both Verilator seeds match the function control. These controls are outside the fixed suite and add no pass or coverage counts.
See [design, limits and rerun commands](../../docs/interaction-verification.en.md#generated-subroutine-binding).

<a id="class-selection-qualification"></a>

## Class conditional-return qualification

[`classsel.json`](classsel.json) independently interprets the actual SV for all 1,296 legal rows.
The interpreter follows static/virtual dispatch, typed returns, X/Z merging, control flow and handle identity without primary reference helpers.
Five native controls and nine real SV faults all exit normally, with every fault detected by output difference.
[`classsel-build.json`](classsel-build.json) records a fresh main fetch/configure/build on `162222153c57`, 36 successful parses and
one full 3,028-case snapshot: 2,495 pass / 529 unsupported / four existing config failures. All new cases pass; all preceding 2,992 inputs/statuses are unchanged.
There are 82 models / 119 mapped pairs / 55 full-selection-pass models; 8×12 maps only the 24 if/case cases.
[`classsel-fixed-replays.json`](classsel-fixed-replays.json) identifies pinned Icarus (36 known class-handle-comparison build rejections)
and Verilator seeds 1/73 (12 pass / 24 known each). Only known-input passes obtain Verilator oracles.
[`classsel-known-replays.json`](classsel-known-replays.json) retains unchanged expectations, representative X outputs for both seeds,
Z build diagnostics and an Icarus rejection. Two-state observations do not validate X/Z behavior; external four-state confirmation remains unverified.
These are local/auxiliary records, separate from formal CI, fixed requirement coverage and the thirteen random profiles.
See [design, commands and limits](../../docs/interaction-verification.en.md#class-conditional-return).

<a id="generated-loop-qualification"></a>

## Generated-loop qualification

[`genloop.json`](genloop.json) independently elaborates and executes the actual SV for all 6,912 legal rows.
Five normal native controls and nine executable source faults validate private arrays, transfer targets, accumulation, clock edges and guards.
[`genloop-build.json`](genloop-build.json) identifies freshly fetched/built core `50a897dee62a`, 36 successful parses and one complete 3,064-case run:
2,531 pass / 529 unsupported / four existing config failures. All additions pass; all preceding 3,028 inputs/statuses are unchanged.
At that checkpoint, totals were 83 models / 121 chapter pairs / 56 full-selection-pass models.
[`genloop-fixed-replays.json`](genloop-fixed-replays.json) records Icarus 13.0 at 31 pass / five known and Verilator seeds 1/73 at 12 pass / 24 known each.
[`genloop-known-replays.json`](genloop-known-replays.json) retains all five repeat-count-one build rejections and two independent count-three controls;
[control SV/expectations](genloop-repeat-controls/) stay outside fixed tests. No expected value or failure record is replaced.
See [design, scope and rerun commands](../../docs/interaction-verification.en.md#generated-process-loop-transfer).

<a id="interface-query-qualification"></a>

## Interface-query qualification

[`ifquery.json`](ifquery.json) independently interprets actual SV declarations, queries, typed calls and walks for all 4,608 rows.
Five normal controls and nine real source faults execute natively, all exit normally and every fault is detected by output difference.
[`ifquery-build.json`](ifquery-build.json) identifies freshly fetched/built `50a897dee62a`, 36 successful parses and one complete 3,100-case run.
It records 2,567 pass / 529 unsupported / four existing config failures; all additions pass and preceding 3,064 inputs/statuses are unchanged.
Totals are 84 models / 124 chapter pairs / 57 full-selection-pass models.
[`ifquery-fixed-replays.json`](ifquery-fixed-replays.json) identifies Icarus 13.0 (36 pass), Verilator 5.052 seed 1 (12 pass / 24 known) and seed 73 (13 pass / 23 known).
Only the twelve known-input cases matching both seeds obtain Verilator oracles. The incidental bit/X match at seed 73 does not validate four-state behavior.
All 36 retain Icarus oracles. See [design, scope and commands](../../docs/interaction-verification.en.md#interface-array-query-walk).

<a id="generated-expression-qualification"></a>

## Typed-constant/generate qualification

[`genexpr.json`](genexpr.json) independently interprets all 6,912 actual SV programs, including typed constants, branches, loops and continuous assignments.
Five normal controls and nine real source faults all exit normally; every fault is detected by output difference.
[`genexpr-build.json`](genexpr-build.json) identifies freshly fetched/built `92001039e896`, 36 successful parses and one full 3,136-case snapshot.
It records 2,603 pass / 529 unsupported / four existing config failures; additions pass and preceding 3,100 inputs/statuses are unchanged.
Totals are 85 models / 126 chapter pairs / 58 full-selection-pass models. [Pinned comparisons](genexpr-fixed-replays.json) distinguish Icarus’s 36 pass from each Verilator seed’s 12 pass / 24 known.
Existing inputs/expectations are unchanged; two-state results do not qualify X/Z behavior. See [design and commands](../../docs/interaction-verification.en.md#generated-constant-expression-shape).

<a id="formatted-scan-qualification"></a>

## Formatted-scan qualification

[`scansel.json`](scansel.json) independently interprets actual strings/formats, stopping points and typed partial writes for all 5,760 rows.
Six normal controls and nine faults exit normally; every fault is detected by output difference. The [build record](scansel-build.json) identifies one full 3,172-case run:
2,639 pass / 529 unsupported / four existing config failures. All 36 additions parse/pass and preceding 3,136 inputs/statuses are unchanged.
[Pinned comparisons](scansel-fixed-replays.json) distinguish Icarus’s 17 pass / 19 known from each Verilator seed’s 3 pass / 33 known.
Preserve [all nineteen original differences and three Verilator examples](scansel-known-replays.json), plus [twelve separate literal controls](scansel-literal-controls/);
seven control matches do not replace original results. Totals: 86 models / 128 chapter pairs / 59 full-selection-pass models.
See [design, limits and commands](../../docs/interaction-verification.en.md#formatted-scan-partial-write).

<a id="program-task-frame-qualification"></a>

## Program/task-frame qualification

[`progframe.json`](progframe.json) independently interprets all 3,456 actual SV programs using typed private frames and event queues.
Six normal controls and nine executable faults exit normally; every fault is detected by output difference.
The [build record](progframe-build.json) identifies freshly fetched/built `6f5c69841228`, 36 successful parses and one complete 3,208-case run.
Totals are 2,675 pass / 529 unsupported / four existing config failures; all additions pass and preceding 3,172 inputs/statuses are unchanged.
[Pinned comparisons](progframe-fixed-replays.json) record Icarus at 6 pass / 30 known and Verilator at 36 known for both seeds.
Preserve [all thirty Icarus diagnostics and representative Verilator replays](progframe-known-replays.json), retaining original expectations.
Totals are 87 models / 130 chapter pairs / 60 full-selection-pass models. See [design, limits and reruns](../../docs/interaction-verification.en.md#program-task-frame-lifetime).

<a id="package-query-qualification"></a>

## Package-query qualification

[`pkgquery.json`](pkgquery.json) independently interprets actual arrays, types, lexical lookup, queries and scans for all 3,456 rows.
Six normal controls and nine executable faults exit normally; every fault is detected by output difference.
The [build record](pkgquery-build.json) identifies freshly fetched/built `6f5c69841228`, 36 successful parses and one complete 3,244-case run.
All additions pass and preceding 3,208 inputs/statuses are unchanged: totals are 2,711 pass / 529 unsupported / four existing config failures.
[Pinned comparisons](pkgquery-fixed-replays.json) record Icarus at 36 known, Verilator seed 1 at 12 pass / 24 known and seed 73 at 13 pass / 23 known.
Retain [all thirty-six Icarus diagnostics and representative X/Z outputs at both seeds](pkgquery-known-replays.json); an incidental bit/X match does not qualify four-state behavior.
Totals are 88 models / 131 chapter pairs / 61 full-selection-pass models. See [design, limits and reruns](../../docs/interaction-verification.en.md#package-array-query-scope).

<a id="event-loop-qualification"></a>

## Event-loop qualification

[`eventflow.json`](eventflow.json) interprets all 2,016 actual programs with independent Active/NBA queues, loop transfers, waiting and cancellation.
Six normal controls and nine faulty SV programs exit normally; every fault is detected by output difference.
The [build record](eventflow-build.json) identifies one complete 3,280-case run on `6f5c69841228`: 2,747 pass / 529 unsupported / four existing failures.
All 36 additions pass and preceding 3,244 inputs/statuses are unchanged. Totals: 89 models / 132 chapter pairs / 62 full-selection-pass models.
[Pinned comparisons](eventflow-fixed-replays.json) record Icarus at 36 known and Verilator at 8 pass / 28 known for both seeds.
Retain [original diagnostics/outputs](eventflow-known-replays.json) and [four separate blocking-trigger controls](eventflow-blocking-controls/).
Their eight Verilator matches do not qualify original NBA cases. See [design and reruns](../../docs/interaction-verification.en.md#named-event-loop-transfer).

<a id="time-literal-gate-qualification"></a>

## Time-scope, literal and gate-array qualification

[`timescope.json`](timescope.json) checks all 8,064 rows, [`literal.json`](literal.json) all 6,552 and [`gatearray.json`](gatearray.json) all 4,464 by independent interpretation.
Normal controls are five, six and six; faulty SV programs are nine each, all detected by an output difference after a normal exit.
The [build record](timelitgate-build.json) identifies one complete 3,445-case run on `60c26d7c8113`: 2,912 pass / 529 unsupported / four existing failures.
All 165 additions pass and preceding 3,280 inputs/statuses are unchanged. Totals: 92 models / 151 chapter pairs / 65 full-selection-pass models.
[Pinned comparisons](timelitgate-fixed-replays.json) record Icarus 144 pass / 21 known and Verilator 38 pass / 127 known at both seeds.
[All Icarus differences and representative Verilator outputs](timelitgate-known-replays.json) are retained.
The [all-row record](timelitgate-all-rows.json) is one run of all 19,080 rows and enters neither the fixed suite nor requirement coverage. It also records the correction of the literal expectation.
See the [design and rerun](../../docs/interaction-verification.en.md#time-scope-delay).

<a id="macro-force-sense-qualification"></a>

## Macro, force/release and implicit-sensitivity qualification

[`macro.json`](macro.json) checks all 7,679 rows, [`force.json`](force.json) all 2,160 and [`sense.json`](sense.json) all 630 by independent interpretation.
Normal controls are nine, eight and nine; faulty SV programs are ten, ten and nine, all detected by an output difference after a normal exit.
The [build record](macroforcesense-build.json) identifies one complete 3,692-case run on `97d5b0001e7c`: 3,159 pass / 529 unsupported / four existing failures.
All 247 additions pass and preceding 3,445 inputs/statuses are unchanged. Totals: 95 models / 168 chapter pairs / 68 full-selection-pass models.
[Pinned comparisons](macroforcesense-fixed-replays.json) record Icarus 192 pass / 55 known and Verilator 179 pass / 68 known at both seeds.
[All Icarus differences and representative Verilator outputs](macroforcesense-known-replays.json) are retained.
The [all-row record](macroforcesense-all-rows.json) is one run of all 10,469 rows and enters neither the fixed suite nor requirement coverage. kirimasim has no difference.
See the [design and rerun](../../docs/interaction-verification.en.md#macro-expansion-context).

<a id="interface-loop-literal-qualification"></a>

## Interface-expression, loop-control and literal-format qualification

[`ifexpr.json`](ifexpr.json) checks all 2,940 rows, [`loopsched.json`](loopsched.json) all 165 and [`litfmt.json`](litfmt.json) all 1,778 by independent interpretation.
Normal controls are seven, six and nine; faulty SV programs are seven, six and nine, all detected by an output difference after a normal exit.
The [build record](ifexprloopfmt-build.json) identifies one complete 3,887-case run on `6e32b04ed6ec`: 3,404 pass / 479 unsupported / four existing failures.
All 195 additions pass, preceding 3,692 inputs are unchanged, and 50 cases moved from unsupported to pass. Totals: 98 models / 173 chapter pairs / 74 full-selection-pass models.
[Pinned comparisons](ifexprloopfmt-fixed-replays.json) record Icarus 134 pass / 61 known and Verilator 188 pass / 7 known at both seeds.
[All Icarus differences and representative Verilator outputs](ifexprloopfmt-known-replays.json) are retained.
The [all-row record](ifexprloopfmt-all-rows.json) is one run of all 4,883 rows and enters neither the fixed suite nor requirement coverage. kirimasim has no difference.
Icarus cannot parse interface ports, so all rows of the interface and loop models also ran once on Verilator.
See the [design and rerun](../../docs/interaction-verification.en.md#interface-member-expression).

<a id="param-assert-literal-qualification"></a>

## Parameter-override, assertion-query and literal-argument qualification

[`paramtype.json`](paramtype.json) checks all 252 rows, [`assertquery.json`](assertquery.json) all 450 and [`litarg.json`](litarg.json) all 472 by independent interpretation.
Normal controls are eight, six and eight; faulty SV programs are eight, six and eight, all detected by an output difference after a normal exit.
The parameter controls avoid the `defparam` rows that kirimasim gets wrong; those rows appear as failures of selected cases.
The [build record](paramassertlit-build.json) identifies one complete 4,023-case run on `eee8cd16ba1d` (3,536 pass / 479 unsupported / eight fail) and keeps the reasons of the four new failures.
Preceding 3,887 inputs and statuses are unchanged. Totals: 101 models / 177 chapter pairs / 76 full-selection-pass models.
[Pinned comparisons](paramassertlit-fixed-replays.json) record Icarus 111 pass / 25 known and Verilator 111 pass / 25 known at both seeds.
[All Icarus differences and representative Verilator outputs](paramassertlit-known-replays.json) are retained.
The [all-row record](paramassertlit-all-rows.json) is one run of all 1,174 rows and enters neither the fixed suite nor requirement coverage. kirimasim differs only on the 24 parameter rows.
To cover rows that Icarus does not accept, all rows of the parameter and literal-argument models also ran once on Verilator.
See the [design and rerun](../../docs/interaction-verification.en.md#parameter-override-type).

<a id="hier-array-qualification"></a>

## Hierarchical-process-control, %m and array-query-loop qualification

[`hierproc.json`](hierproc.json) checks all 252 rows, [`hiername.json`](hiername.json) all 177 and [`arrayloop.json`](arrayloop.json) all 440 by independent interpretation.
Each has seven normal controls and seven faulty SV programs, all detected by an output difference after a normal exit.
The [build record](hierloop-build.json) identifies one complete 4,170-case run on `28c6c1a1cb83` (3,683 pass / 479 unsupported / eight fail). All 147 additions pass.
Preceding 4,023 inputs and statuses are unchanged, and the failures are the same four config and four `defparam` cases as before. Totals: 104 models / 181 chapter pairs / 79 full-selection-pass models.
[Pinned comparisons](hierloop-fixed-replays.json) record Icarus 95 pass / 52 known and Verilator 136 pass / 11 known at both seeds.
[All Icarus differences and representative Verilator outputs](hierloop-known-replays.json) are retained. The one Icarus run that never ends is cut at 60 seconds and recorded so.
The [all-row record](hierloop-all-rows.json) is one run of all 869 rows and enters neither the fixed suite nor requirement coverage. kirimasim has no difference.
To cover rows that Icarus does not accept, all rows of the three models also ran once on Verilator.
See the [design and rerun](../../docs/interaction-verification.en.md#hierarchical-process-control).

<a id="delay-package-escape-qualification"></a>

## Delay-value, package-lookup and escaped-name qualification

[`delayval.json`](delayval.json) checks all 222 rows, [`pkglookup.json`](pkglookup.json) all 148 and [`escname.json`](escname.json) all 126 by independent interpretation.
Each has seven normal controls and seven faulty SV programs, all detected by an output difference after a normal exit.
The [build record](delaypkgesc-build.json) identifies one complete 4,296-case run on `28c6c1a1cb83` (3,809 pass / 479 unsupported / eight fail). All 126 additions pass.
Preceding 4,170 inputs and statuses are unchanged, and the failures are the same four config and four `defparam` cases as before. Totals: 107 models / 185 chapter pairs / 82 full-selection-pass models.
[Pinned comparisons](delaypkgesc-fixed-replays.json) record Icarus 126 pass, and Verilator 112 pass / 14 known at seed 1 and 109 pass / 17 known at seed 73.
Icarus has no difference, and the Verilator known results are only x and z delays read as two-state values, so the representative outputs in the [replay record](delaypkgesc-known-replays.json) are empty.
The [all-row record](delaypkgesc-all-rows.json) is one run of all 496 rows and enters neither the fixed suite nor requirement coverage. kirimasim and Icarus have no difference.
See the [design and rerun](../../docs/interaction-verification.en.md#delay-value-form).

<a id="scope-case-literal-qualification"></a>

## Scoped-class, case-literal and structure-literal qualification

[`scopeclass.json`](scopeclass.json) checks all 240 rows, [`casedigit.json`](casedigit.json) all 312 and [`agglit.json`](agglit.json) all 192 by independent interpretation.
Each has seven normal controls and seven faulty SV programs, all detected by an output difference after a normal exit. The normal controls are rows that kirimasim passes.
The [build record](scopecaselit-build.json) identifies one complete 4,416-case run on `f029ddd0eee1`, built from the latest main (3,915 pass / 487 unsupported / 14 fail). 106 of the 120 additions pass.
The six new failures are the class internal error, and the eight unsupported cases are structure localparams. Preceding 4,296 inputs and statuses are unchanged. Totals: 110 models / 189 chapter pairs / 83 full-selection-pass models.
[Pinned comparisons](scopecaselit-fixed-replays.json) record Icarus 29 pass / 91 known, and Verilator 63 pass / 57 known at both seeds 1 and 73.
The [replay record](scopecaselit-known-replays.json) keeps all 91 Icarus results and representatives of the Verilator differences on two-state inputs.
The [all-row record](scopecaselit-all-rows.json) is one run of all 744 rows and enters neither the fixed suite nor requirement coverage.
kirimasim matches every case item row; 30 class rows stop on an internal error and 48 structure localparam rows are unsupported. Verilator matches all 240 class rows.
See the [design and rerun](../../docs/interaction-verification.en.md#scoped-class-declaration).

<a id="simulation-end-qualification"></a>

## Independent check of where the run is ended and how it ends

[`simend.json`](simend.json) checks all 288 rows by an independent interpretation, which requires the same output and exit code in four runs with different process orders and different handling of the rest of the time step after `$finish`.
On kirimasim `afc7733c8167`, all six normal controls match and all ten faulty SV programs are detected by an output difference after a normal exit. The normal controls are rows whose exit code is 0.
The [single run](../interaction-results/full-20261114-kirimasim-afc7733c.json) of all 4,455 selected cases on `afc7733c8167` records 3,967 pass / 484 unsupported / 4 fail. All 42 additions pass, and the preceding 4,413 inputs are unchanged. Totals: 111 models / 191 chapter pairs / 86 full-selection-pass models.
Pinned comparisons record [Icarus](../interaction-results/simend-20261114-icarus13.json) 38 pass / 4 known, and Verilator 20 pass / 22 known at both [seed 1](../interaction-results/simend-20261114-verilator5052-seed1.json) and [seed 73](../interaction-results/simend-20261114-verilator5052-seed73.json).
The [all-row record](simend-all-rows-20261114.json) is one run of all 288 rows and enters neither the fixed suite nor requirement coverage. kirimasim matches every row, Icarus the 252 rows without `$exit`, and Verilator 90 rows.
See the [design and rerun](../../docs/interaction-verification.en.md#simulation-end-sources).

<a id="program-interface-qualification"></a>

## Independent check of the regions of writes and reactions between a program and an interface

[`progif.json`](progif.json) checks all 480 rows by an independent interpretation, which requires the same output in four runs with different orders of the events of one region and with or without a woken process interrupting at once.
On kirimasim `77c27531437c`, all six normal controls match and all nine faulty SV programs are detected by an output difference after a normal exit.
The [single run](../interaction-results/full-20261114-kirimasim-77c27531.json) of all 4,485 selected cases on `77c27531437c` records 3,997 pass / 484 unsupported / 4 fail. All 30 additions pass, and the statuses of the preceding 4,455 cases are unchanged. Totals: 112 models / 192 chapter pairs / 87 full-selection-pass models.
Pinned comparisons record [Icarus](../interaction-results/progif-20261114-icarus13.json) 6 pass / 24 known, and Verilator 20 pass / 10 known at both [seed 1](../interaction-results/progif-20261114-verilator5052-seed1.json) and [seed 73](../interaction-results/progif-20261114-verilator5052-seed73.json).
The [all-row record](progif-all-rows-20261114.json) is one run of all 480 rows and enters neither the fixed suite nor requirement coverage. kirimasim matches every row, Icarus 57 rows and Verilator 372 rows.
See the [design and rerun](../../docs/interaction-verification.en.md#program-interface-regions).

<a id="program-hierarchy-qualification"></a>

## Independent check of the ways of placing program instances in the hierarchy

[`progmod.json`](progmod.json) checks all 66 rows by an independent interpretation, which builds the hierarchy and requires the same output in two runs with the processes of one region in different orders.
On kirimasim `77c27531437c`, all five normal controls match and all seven faulty SV programs are detected by an output difference after a normal exit. The controls are rows of the placements that kirimasim matches.
The [single run](../interaction-results/full-20261114-kirimasim-77c27531-progmod.json) of all 4,509 selected cases on `77c27531437c` records 4,017 pass / 484 unsupported / 8 fail. 20 of the 24 additions pass; four are nested programs that kirimasim does not instantiate implicitly. Totals: 113 models / 193 chapter pairs / 87 full-selection-pass models.
Pinned comparisons record [Icarus](../interaction-results/progmod-20261114-icarus13.json) 24 known, and Verilator 5.054 24 known at both [seed 1](../interaction-results/progmod-20261114-verilator5054-seed1.json) and [seed 73](../interaction-results/progmod-20261114-verilator5054-seed73.json).
The [all-row record](progmod-all-rows-20261114.json) is one run of all 66 rows (Verilator 5.052) and enters neither the fixed suite nor requirement coverage. kirimasim matches 58 rows, and Icarus and Verilator match none.
See the [design and rerun](../../docs/interaction-verification.en.md#program-hierarchy-instances).

<a id="assertion-models-qualification"></a>

## Independent check of concurrent assertions and assertion control

[`assertquery-20261205.json`](assertquery-20261205.json) checks all 510 rows of `assertion_vector_query@2` by an independent interpretation, which evaluates a concurrent assertion with the values at the start of the time slot and reports in the reactive region. On kirimasim `c738e43d910d`, all seven normal controls match and all seven faulty SV programs are detected by an output difference after a normal exit.
[`assertctl.json`](assertctl.json) checks all 1,984 rows of `assertion_control@1` by an independent interpretation, which rewrites each task form as the `$assertcontrol` it equals and requires the same output in two runs that process events ready together in different orders. On kirimasim `c738e43d910d`, all eight normal controls match and all eight faulty SV programs are detected by an output difference after a normal exit.
The [single run](../interaction-results/full-20261205-kirimasim-c738e43d.json) of all 4,552 selected cases on `c738e43d910d` records 4,306 pass / 238 unsupported / 8 fail. 61 of the 63 changed or new cases pass; in the other two kirimasim reports `$countones` and `$countbits` in a concurrent assertion as not implemented. Totals: 114 models / 195 chapter pairs / 95 full-selection-pass models.
Pinned comparisons record [Icarus](../interaction-results/assertion-models-20261205-icarus13.json) 12 pass / 51 known, and Verilator 5.054 48 pass / 15 known at [seed 1](../interaction-results/assertion-models-20261205-verilator5054-seed1.json) and 46 pass / 17 known at [seed 73](../interaction-results/assertion-models-20261205-verilator5054-seed73.json).
[`assertquery-all-rows-20261205.json`](assertquery-all-rows-20261205.json) and [`assertctl-all-rows-20261205.json`](assertctl-all-rows-20261205.json) are one run of all 2,494 rows and enter neither the fixed suite nor requirement coverage. kirimasim matches every row of `assertion_control@1` and 486 rows of `assertion_vector_query@2`, Icarus 150 rows and Verilator 5.054 2,039 rows.
See the [design and rerun](../../docs/interaction-verification.en.md#assertion-control).

<a id="cycle-delay-drive-qualification"></a>

## Independent check of cycle delays and synchronous drives

[`cycledrive.json`](cycledrive.json) checks all 240 rows of `cycle_delay_drive@1` by an independent interpretation, which unrolls the loops, the fork branch and the task calls, schedules each step against the clock derived from the source, and applies the drives in the Re-NBA region. It runs every program under both readings of a drive with `##` executed between events (counting from the next event, or from the execution time) and requires the same output. On kirimasim `683c3126d60d`, all six normal controls match and all six faulty SV programs are detected by an output difference after a normal exit.
The [single run](../interaction-results/full-20261206-kirimasim-683c3126.json) of all 4,583 selected cases on `683c3126d60d` records 4,343 pass / 232 unsupported / 8 fail; all 31 new cases pass. Totals: 115 models / 197 chapter pairs / 97 full-selection-pass models.
Pinned comparisons record [Icarus](../interaction-results/cycledrive-20261206-icarus13.json) 31 known, and Verilator 5.054 31 pass at [seed 1](../interaction-results/cycledrive-20261206-verilator5054-seed1.json) and at [seed 73](../interaction-results/cycledrive-20261206-verilator5054-seed73.json).
[`cycledrive-all-rows-20261206.json`](cycledrive-all-rows-20261206.json) is one run of all 240 rows and enters neither the fixed suite nor requirement coverage. kirimasim and Verilator 5.054 (seed 1) match every row, and Icarus none. A separate run with Verilator seed 73 also matched every row.
See the [design and rerun](../../docs/interaction-verification.en.md#cycle-delay-drive).
