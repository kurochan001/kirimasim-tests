<a id="全テスト内容レビュー2026-10-22"></a>

# Review of all test contents (2026-10-22)

[English](test-content-review-20261022.en.md) / [日本語](test-content-review-20261022.md)

> These are the results of a review of the commits listed below.
> For the later fixes and the remaining work, see the [follow-up review](test-content-review-followup-20261022.en.md),
> the [corrections derived from the Nightly](nightly-suite-corrections-20261027.en.md) and the [test-side fixes](test-side-fixes-20261028.en.md).

<a id="結果"></a>

## Result

Identified 12 groups of problems requiring fixes in 24 distinct tests. They include illegal code treated as a positive case, expected output inconsistent with stimuli, C code failing even with conforming VPI implementations, and checks that accept an API failure as a pass. Some of these problems cannot be found by agreement with the existing oracles alone.

This review did not change test bodies, expected values or metadata.

<a id="対象と方法"></a>

## Scope and method

- Commit: `c118d54d6be3e9bbc85ebf60c9b545caf4649739`. The review was not limited to uncommitted changes; it covered all 3,801 tests under `tests/`.
- Breakdown: 3,629 positive cases and 172 negative cases requiring errors. 812 generated tests are included.
- 2,526 cases use Icarus as an oracle and 944 use Verilator (171 belong to both); 502 rely on the standard alone.
- Checked the metadata, expected output, additional sources, 208 C files for DPI / VPI, and the generator's expected-value model and execution/evaluation procedures.
- Performed syntax, semantic, and procedural analysis of every case in SystemVerilog 2023 mode (pyslang 12.0.0, including additional sources, includes, defines, and top specifications). All 208 C files were also syntax-checked with warnings enabled.
- In addition to sites with diagnostics, manual comparison against the standard focused on tests using only the standard as an oracle, scheduling, 4-state values, types/widths/signedness, assertions, checkers, timing checks, SDF, DPI / VPI, and coverage.
- Diagnostics were not automatically treated as defects. The findings below are supported by the standard text, derivation from stimulus or small reproductions. This is not a formal proof that every test conforms to the standard.

The primary sources are the designated IEEE Std 1800-2023 PDF (`IEEE_Std_1800-2023_SystemVerilog.pdf`) and the text extracted from the same PDF (`out/lrm_pdftotext_layout.txt`), both in the materials directory outside the repository. The following clause numbers apply to this edition. Page numbers shown alongside citations are printed page numbers.

<a id="指摘"></a>

## Findings

<a id="f01-procedural-assigndeassign-の左辺にpart-selectを使っている"></a>

### F01: uses a part-select on the left-hand side of procedural assign/deassign

Test: [line 28 of test_sched_procedural_assign_part_select.sv at that time](https://github.com/kurochan001/kirimasim-tests/blob/a77a826cd89ad478617ac82b18be9df7d99e3571/tests/ch4/test_sched_procedural_assign_part_select.sv#L28), and line 36 of the same file. Because the code was removed by the fix, links point to the commit at the time of the finding.

The test treats `assign q[3:0] = d[3:0]` and `deassign q[3:0]` as correct behavior under the standard and expects the override to be suppressed for a part of the variable. However, **10.6.1 (p. 257)** does not allow a bit-select or part-select of a variable on the left-hand side of a procedural continuous assignment. This is neither an ordinary continuous assignment to a net nor force/release.

**Impact:** a positive test requires code that a conforming implementation rejects. That Icarus 13.0 and Verilator 5.052 match the expected values does not change this restriction. pyslang also detected the illegal left-hand side.

**Proposed fix:** make the part-select a negative case that has to be rejected. To test override suppression as positive behavior, use assign/deassign on an independent whole variable and update the description and expected values.

<a id="f02-wildcard-importの候補を実際にimportされた名前として再exportしている"></a>

### F02: re-exports wildcard import candidates as if they had been imported

Scope:

- [test_package_export_all.sv:28](../tests/ch26/test_package_export_all.sv#L28)
- [test_package_export_named_wildcard.sv:35](../tests/ch26/test_package_export_named_wildcard.sv#L35)

The former `mid_pkg` refers only to `import base_pkg::*; export *::*;`, and does not refer to `base_x` or `twice`. The latter `ew_mid` also performs `export ew_g::*;` without referencing `ga`, `gb`, or `gsum`.

The wildcard export of **26.6 (p. 815)** applies to declarations that were actually imported and does not expose import candidates that were never referenced. An export that names an identifier has a rule that causes an import, but that rule cannot be applied to a wildcard export. Therefore code using these names in downstream modules is invalid. pyslang also reports an undeclared name; acceptance by Verilator does not establish conformance.

**Proposed fix:** explicitly import required names in the exporting package, then test wildcard export. Also provide a separate negative case showing that an unreferenced candidate is not re-exported. Also change the description claiming 26.5 specifies export to 26.6.

<a id="f03-outputで駆動される接続先変数に宣言時の手続き的初期化がある"></a>

### F03: a connected variable driven by an output also has a procedural initialization in its declaration

Scope:

- [test_timeunit_program.sv:33](../tests/ch3/test_timeunit_program.sv#L33)
- [test_program_clocking_output.sv:36](../tests/ch24/test_program_clocking_output.sv#L36)
- [test_program_clocking_default_skew.sv:43](../tests/ch24/test_program_clocking_default_skew.sv#L43)
- [test_checker_output_actual.sv:33](../tests/ch17/test_checker_output_actual.sv#L33)

Variables initialized with `logic q = 0` or `logic [1:0] qv = 0` are also connected to program/checker outputs. 6.5 (pp. 90–91) also counts declaration initialization as procedural assignment, rejecting its mixture with implicit continuous assignments from output connections. Continuous assignment from checker outputs to actual arguments is also explicit in 17.3.

**Impact:** a positive test combines prohibited driving methods. In particular, for the 2 program clocking-output cases, initializing the receiver with 0 does not set the uninitialized output formal to 0, so the expected value before the first drive is also invalid. pyslang also diagnoses the mixed assignments.

**Proposed fix:** remove destination initialization and provide required initial values at the driver. In the checker case, the internal `delay` is already initialized to 0, so the receiving side does not need initialization for the observed `qv[1]`.

<a id="f04-programの終了でモジュール側の観測より先にシミュレーションが終わる"></a>

### F04: the end of the program ends the simulation before the module's observation

Scope:

- [test_timeunit_program.sv:27](../tests/ch3/test_timeunit_program.sv#L27)
- [test_coverage_control_program_scope.sv:24](../tests/ch40/test_coverage_control_program_scope.sv#L24)

**24.3 (p. 776)** specifies that when programs have initial blocks, simulation ends through implicit `$finish` after all threads originating from all program initial blocks terminate. This rule does not wait for remaining waiting threads in modules.

In the former, the program's `#1` is 10 ns, so the program ends at 10 ns before reaching the module's `$display` at 10.5 ns. In the latter case, the program ends at time 2, so the module never reaches its coverage query at time 5.

**Proposed fix:** put into the program a procedure that lives until the required observation, or make the observation itself in the program. The former also requires correcting F03.

<a id="f05-予約語-before-を変数名にしている"></a>

### F05: uses reserved word `before` as a variable name

Test: [test_coverage_save_after_stop.sv:25](../tests/ch40/test_coverage_save_after_stop.sv#L25), lines 33 and 39 in the same file.

`before` in `int stopped, before, after, saved, merged;` is a SystemVerilog reserved word in 5.6 and Annex B. Because it is not an escaped identifier either, it causes a syntax error even in an implementation supporting coverage API. The syntax diagnostics of pyslang and Verilator also confirm this.

**Proposed fix:** change to `value_before` or a similar form. Distinguish inability to execute due to unsupported API from syntax errors in the source itself.

<a id="f06-クロックを決定できない-expect-がある"></a>

### F06: contains `expect` whose clock cannot be determined

Test: [test_vpi_statement_control_kinds.sv:38](../tests/ch37/test_vpi_statement_control_kinds.sv#L38).

`expect (en);` has no explicit clock, no default clocking, and no clock that can be inferred from the procedural context. By 16.15(f) and 16.17, the property of an expect needs a single leading clock. `expect` is not an immediate assertion.

**Impact:** the positive source used to inspect VPI objects is itself illegal. Never calling the task does not waive clock-resolution constraints. pyslang procedural analysis also reports the missing clock.

**Proposed fix:** give an explicit clock, for example `expect (@(posedge en) en);`. The task is never called, so this still provides the expect object without executing it.

<a id="f07-checker-2が失敗するクロックエッジが刺激に存在しない"></a>

### F07: the stimulus lacks the clock edge at which checker 2 would fail

Test: [test_checker_package_context.sv:64](../tests/ch17/test_checker_package_context.sv#L64), [Expected output](../tests/ch17/test_checker_package_context.expected).

The posedges of `fast_clk` are at 6, 18, 30, 42 and 54. `fast_ok` is 0 only from time 31 inclusive to 40 exclusive, so no posedge samples 0. Nevertheless, the expected output requires `checker 2 at 42: sig low`.

According to 16.5.1, 17.3, and 17.4, `fast_ok` is already 1 at 42, so this failure message does not appear. The reset deassertion time 24 does not change this. The checker 1 failure at time 15 agrees with the stimulus.

**Proposed fix:** if 42 is intended to observe checker 2 failing, move the return of `fast_ok` to 1 until after 42. To keep the present stimulus, delete the checker 2 line from the expected output.

<a id="f08-vpi_get_str-の共有一時バッファを複数の文字列として保持している"></a>

### F08: keeps the shared temporary buffer of `vpi_get_str()` as if it were several strings

Target C files (each affects the same-named SV test):

- [test_vpi_module_binding_properties.c:27](../tests/ch33/test_vpi_module_binding_properties.c#L27)
- [test_vpi_assertion_objects.c:82](../tests/ch37/test_vpi_assertion_objects.c#L82) (same as 110 and later)
- [test_vpi_task_function_properties.c:65](../tests/ch37/test_vpi_task_function_properties.c#L65)
- [test_vpi_ref_obj_actual.c:44](../tests/ch37/test_vpi_ref_obj_actual.c#L44)
- [test_vpi_io_decl_ref_objs.c:55](../tests/ch37/test_vpi_io_decl_ref_objs.c#L55) (same as 116 and later)
- [test_vpi_virtual_interface_vars.c:44](../tests/ch37/test_vpi_virtual_interface_vars.c#L44)
- [test_vpi_iterators_time_queue_events.c:177](../tests/ch37/test_vpi_iterators_time_queue_events.c#L177)
- [test_vpi_nettype_declarations.c:44](../tests/ch37/test_vpi_nettype_declarations.c#L44)
- [test_vpi_typespec_relations.c:142](../tests/ch37/test_vpi_typespec_relations.c#L142)

**38.11 (p. 1097)** specifies that `vpi_get_str()` returns a pointer into a temporary buffer shared by all calls, and instructs callers to copy it if it must survive a later call. The above cases either save multiple returned pointers before using them or make multiple calls within the arguments of the same `printf`-family call. The `str()` and `name_of()` wrappers do not copy either. Fixing C/C++ argument evaluation order does not resolve buffer overwriting.

For example, the first file retrieves name, library, cell, and config before comparing name. The name can already be overwritten in the last config string, so the correctly existing `u` is lost. A reproduction that included the original C file unchanged and connected a VPI stub that uses one shared buffer for 4 properties printed **`u not found`** instead of the expected 3 lines.

**Impact:** a VPI implementation that reuses the temporary buffer, as the standard allows, fails wrongly. A particular implementation that returns separate, stable buffers can hide the problem.

**Proposed fix:** copy each `vpi_get_str()` result into owned storage before the next call, and compare/format only the copied strings. Do not pass several borrowed results to a single formatted-output call.

<a id="f09-再入するdpi-exported-taskの引数がstaticで共有される"></a>

### F09: the arguments of a re-entered DPI exported task are static and shared

Test: [test_dpi_import_task_reentrant_wait.sv:35](../tests/ch35/test_dpi_import_task_reentrant_wait.sv#L35).

`task sv_wait_level(input int n); wait (level >= n); endtask` is a static task in a module, so concurrent calls share argument `n` (13.3.1, 13.3.2). 35.5.1.5, which permits reentry of an imported DPI task, is not a rule that makes the exported SV task automatic.

`c_visit(1)` and `c_visit(2)`, starting at time 0, overwrite the same `n` with 1 or 2. Therefore, the expectation of returning at the individual times 5 and 10 is not guaranteed. In a reproduction starting the same task from pure SV, with call 1 at time 0 and call 2 at time 1, confirmed that both return at time 10 on Icarus 13.0.

**Proposed fix:** use `task automatic sv_wait_level(input int n);`. This preserves the original purpose: sharing C-side static variables while keeping SV-side wait conditions independent.

<a id="f10-setup違反をクロックより前のデータ変更時刻で報告するとしている"></a>

### F10: expects setup violations to be reported at the data-change time before the clock

Test: [test_sdf_separate_setup_hold.expected:1](../tests/ch32/test_sdf_separate_setup_hold.expected#L1), [Source description and stimulus](../tests/ch32/test_sdf_separate_setup_hold.sv#L13).

SDF sets the setup limit to 4; data changes at time 7, and the reference event posedge clk occurs at time 10. In 31.3.1, Table 31-1 (p. 898), the data event is the timestamp event and the reference event is the timecheck event, so the violation is determined at time 10. Expecting the notifier to change at time 7, before the future reference event has occurred, is incorrect. SDF changes limits; it does not reverse the roles of timing-check events (32.4.2).

**Proposed fix:** change the first line to `10: setup=1 hold=0` and correct the comment describing time 7 as the setup-violation reporting time. The hold violation at time 12 and the final notifier value do not change with this fix.

<a id="f11-recremのイベント順序と独立したremoval-checkへの注釈の期待が誤っている"></a>

### F11: incorrect RECREM event ordering and expected annotation of an independent removal check

Test: [test_sdf_recrem_limits.sv:13](../tests/ch32/test_sdf_recrem_limits.sv#L13), lines 27–28 and 46 of the same file, and [Expected output](../tests/ch32/test_sdf_recrem_limits.expected).

In the stimulus, `d`, which plays the role of an asynchronous control, changes at 7 and 12 and the clock at 10; the SDF is `(RECREM d (posedge clk) (4) (3))`. The SV, however, has the reverse order, `$recrem(posedge clk, d, ...)`. In 31.3.6 (pp. 903–904), the first event of recrem is the release of the asynchronous control and the second is the clock. The equivalent examples of `$recrem(posedge clear, posedge clk, ...)` and `$recovery` / `$removal` in the standard confirm this.

Furthermore, 32.4.2, Table 32-2 (p. 926) specifies that RECREM is annotated not only onto matching `$recrem`, but also onto `$recovery` and `$removal`. The description/expectation that an independent `$removal` for the same event retains limit 1 does not hold.

**Proposed fix:** change both SV checks to `(d, posedge clk, ...)` to match the intended stimulus. Rebuild expected values assuming limit 3 also applies to `$removal` on the same event. Under this configuration, the recovery violation is evaluated at 10 and the removal violation at 12; the latter also changes an independent removal notifier. Use a check on another event as the control for an unannotated check. Also correct metadata `31.4.6` to `31.3.6`, which specifies recrem.

<a id="f12-coverage制御がすべてerrorでも全判定が合格する"></a>

### F12: every check passes even if all coverage controls return ERROR

Test: [test_coverage_definition_control.sv:68](../tests/ch40/test_coverage_definition_control.sv#L68), lines 80–94 of the same file.

With the conditions `reset_u1 != SV_COV_OK || ...`, `stop_def != SV_COV_OK || ...`, and `start_u1 != SV_COV_OK || ...`, a failure of the operation is itself a condition for passing. In **40.3.2.1, Table 40-1**, `SV_COV_ERROR` indicates operation failure. The test does not distinguish `NOCOV` and similar results, which mean that there is no coverage, from errors of the API implementation.

A copy of the test was run in which all `$coverage_control`, `$coverage_get`, and `$coverage_get_max` were replaced with `(-1)` (`SV_COV_ERROR`) and all other stimulus and checks were kept; on Icarus 13.0, **all 4 expected lines were still 1 and matched**. This test passes even without implementing RESET / STOP / START or instance selection. A comment in the source also describes this as an implication in the case of failure, but the behavior named in the test description is not verified.

**Proposed fix:** check the return value of each operation and query, and treat ERROR as a failure. If NOCOV and similar are allowed, mark them explicitly as unverified; where collection works, require that the operation succeeds and that the coverage really changes. Even checking only the validity of the return values first prevents this false positive with ERROR everywhere.

<a id="実行した確認"></a>

## Checks performed

- `tools/suite_stats.py --check` : Success.
- `generators/generate.py --check` : Success.
- `tools/suite_catalog.py --check` : Success.
- `tools/coverage_depth.py --check` : Success.
- `tools/lint_metadata.py`: 3,801 cases, 0 new issues, 378 known issues, 0 resolved issues. Known presentation issues are excluded from this review's 12 findings.
- Icarus Verilog 13.0: all 3,801 tests were given to the runner; of the tests with an oracle, **2,526/2,526 matched**. The other 1,275 count as known differences. Including 50 of these that actually matched, the JSON has 2,576 passes.
- Verilator 5.052: all 944/944 oracle-target cases agree. Neither Icarus nor Verilator had a new mismatch on existing oracle-backed cases, but this does not rule out discrepancies with the standard such as F01–F04.
- pyslang 12.0.0: the analysis of all 3,801 tests was completed. Some diagnostics come from unsupported features and the like, so the number of diagnostics is not treated as the number of problems.
- C11 syntax check (`-Wall -Wextra -Wformat=2 -Wuninitialized`): 0 compile errors across 208 files. Warnings: 1 unused variable. F08 is an API buffer-lifetime issue not detected by compiler warnings.
- Additional reproduction: confirmed the shared buffer of F08, the shared static arguments of F09, and the false positive of F12 when everything returns ERROR.

Commands to rerun the main existing checks (in the root of the repository):

```sh
python3 tools/suite_stats.py --check
python3 generators/generate.py --check
python3 tools/suite_catalog.py --check
python3 tools/coverage_depth.py --check
python3 tools/lint_metadata.py
python3 tools/run_icarus.py --iverilog-bin /opt/homebrew/Cellar/icarus-verilog/13.0/bin -j 6 --json /tmp/kirimasim-review-icarus.json
python3 tools/run_verilator.py -j 4 --json /tmp/kirimasim-review-verilator.json
```

<a id="診断と規格を照合して指摘から除外した例"></a>

## Examples excluded from findings after checking diagnostics against the standard

Rejection by the additional analyzer alone was not taken as a violation of the standard. For example, whole-UDN force/release (6.6.7), narrow associative-array traversal arguments (7.9.8), nettype aliases and type identity (6.22.6), interconnect connections to primitive terminals (23.3.3.7.2), and configuration selection from sources containing config (33.5.4) were left out of these findings after the text of the standard had been found to permit them.

The 502 standard-only cases have not had their positive expected values reproduced independently on the 2 existing simulators. In particular, advanced VPI, checkers, SDF timing checks, and coverage API were evaluated mainly through comparison with the standard's text and local reproductions.
