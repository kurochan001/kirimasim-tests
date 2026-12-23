<a id="p1組合せの不足の具体例2026-10-30"></a>

# P1: concrete examples of missing combinations (2026-10-30)

[English](p1-combination-gaps-20261030.en.md) / [日本語](p1-combination-gaps-20261030.md)

Scope: main `51cda3143aed9db377b4ea570f6b8ec0bf8bc513`. This is the record of an investigation that makes “8. Missing combinations” of the earlier description of remaining work concrete. Large independent areas such as classes, VPI, specify, FST and `%p`/`%v` are handled separately. The specification, the existing expected values and the pass conditions of P1 are not changed.

See [Issue #21 support matrix and execution results](p1-combination-regressions-20261030.en.md) for subsequent regression integration. Mapped 74 new and 14 existing cases to 20 items, separately recording interpretation holds and areas not verified with the native API. The following text and measurement JSON record the initial investigation of `51cda3143aed`. Do not read these observations as the latest state of feature support.

<a id="kirimasim-testsでの初期取り込み方針配置当時"></a>

## Initial intake policy at kirimasim-tests (when this document was placed)

This document brings over the inputs and observation records created on the kirimasim side for use in future regression tests. Links to the implementation and the specification are fixed to the kirimasim commit that was observed. The JSON keeps the original observation records.

- First check whether existing tests have the same stimuli/observations, then map reusable tests and cases needing additions.
- The `unsupported` diagnostics show the state of the implementation at that time. Do not fix them as the expected value of a valid positive test. Derive correct values, times, update targets, lifetimes and so on from the standard and an independent model.
- Rejection by the parser alone does not show that every such input is illegal. When designing positive and negative tests, distinguish between prohibitions of the standard, legal out-of-range operations and strict diagnostics of the implementation.
- Placing this document did not change `tests/`, generators, expectations, requirement mappings, the existing population or denominator. Counts of observations from 34 inputs are not added to suite pass counts or requirement coverage.
- The comparison with the range supported by Icarus and the check of the grounds in the standard are left to the later test design. When adding tests, see the [rules for :lrm:, :oracle: and related fields](../README.md#metadata).

For design and registration procedures, see [Feature-interaction verification method](interaction-verification-method.en.md) and [From requirements to tests](requirements-to-tests-method.en.md).

<a id="1-組合せの不足とは"></a>

## 1. Meaning of missing combinations

Even when each feature runs on its own, the code that converts or retains a value may not be connected for a combination of type, storage lifetime, argument passing, scheduled update and event region.

For example, an automatic scalar event and an event member of a static structure work, but an event member in an automatic structure is unsupported. Ordinary delayed NBA and ref arguments also work separately, but delayed NBA through `ref static` is unsupported.

These categories provide an overview of the work. One cause may block several forms, so the number of items is not the number of PRs needed, the implementation effort or the number of mandatory P1 features.

<a id="2-今回の確認範囲"></a>

## 2. Scope checked in this round

Using `kirimasim 0.0.0 (commit 51cda3143aed)` built from the current source, 34 inputs written for this purpose were checked with `parse` and `--dump-sir`. For 6 inputs that successfully generated SIR, also verified normal execution.

- **25 inputs: the conversion to executable SIR is unsupported.** `parse` returns 0, and `--dump-sir` reports `unsupported` and returns 2.
- **5 inputs: control examples that run normally.** Events, ordinary delayed NBA, a fixed packed parent, a monitor of a queue, and so on.
- **1 input: a scope is missing in the waveform.** Execution succeeds, but the signals of the program and the interface do not appear in the VCD.
- **3 inputs: rejected by the frontend.** They are not counted among the gaps of the native implementation.

Sources, exit codes, diagnostics, and control stdout for all inputs are saved in the [measurement JSON](measurements/2026-10-30/p1-combination-gaps.json). `probe` in the text is the `id` in that JSON. The complete source of each code fragment is in the same JSON.

**No comparison with Icarus 13.0 was made this time.** Success of `parse` alone does not prove that a form conforms to the standard or that P1 needs it. The following records the current limits of the implementation; it does not make all 25 inputs new mandatory conditions of P1.

<a id="3-eventイベント制御プロセスの組合せ"></a>

## 3. Combinations of events, event controls, and processes

<a id="e01automaticな構造体--eventメンバー"></a>

### E01: automatic structure × event member

The forms that work are a standalone automatic event and an event member of a static structure. The missing form declares the following structure inside an automatic task.

```systemverilog
module top;
  typedef struct { event go; int n; } item_t;
  task automatic check_value();
    item_t item;
    -> item.go;
  endtask
  initial check_value();
endmodule
```

`probe: event_struct_auto` is `unsupported: automatic event variable`. Both `event_struct_static_control` and `event_scalar_auto_control` output `1` and exited successfully.

The event leaf of the structure has to be connected to the initialization, the typed root and the capture of the automatic frame. Independence of the event in each call, retention across forks and waits, and reclamation after the end have to be checked. Rationale: [conversion of structure frames](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/src/front/lower_struct.cpp), [capture contract of automatic variables](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/docs/notes/automatic-capture-proposal.md).

<a id="e02event値--関数戻り値条件式からの初期化"></a>

### E02: event value × initialization from a function result / conditional expression

Direct waits and triggers on named events, supported copies in declaration initializers and input arguments work. As the following example shows, the path that copies from an expression that computes an event is missing.

```systemverilog
function automatic event identity(input event e);
  return e;
endfunction
// event source_eventがある文脈で：
// static event copied = identity(source_event);
// static event selected = choose ? first_event : second_event;
```

Both `probe: event_return, event_conditional` pass parsing and stop at `unsupported: assignment to this kind of target`. For the function call, execution stops at the copy of the event value on the calling side, so this result alone does not show that the return-value processing in the function body was reached.

Forwarding of function return values, identity of events, single evaluation of expressions and the GC roots have to be connected. Meanings that the present limited event contract leaves open, such as an unknown condition of a conditional expression, have to be settled before the implementation. Rationale: [event copying](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/src/front/lower_sub.cpp), [Expression conversion](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/src/front/lower_expr.cpp), [Event transfer](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/docs/notes/event-transfers.md).

<a id="e03always_ff--計算したエッジ式"></a>

### E03: `always_ff` × calculated edge expression

Ordinary signal edges, and monitoring of expressions in general event controls, are supported. The form that uses an expression in `always_ff @(posedge (a ^ b))` is not connected.

`probe: always_ff_expression` is `unsupported: always_ff with an event control on an expression`. The same event control has to be kept at all times, and changes of the expression, edges and scheduling regions have to be checked. Rationale: [Procedure and sensitivity conversion](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/src/front/lower.cpp), [event control](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/src/front/lower_stmt.cpp).

<a id="e04iffガード--変数を書き換える関数"></a>

### E04: `iff` guard × a function that changes a variable

A guard that reads values works. The form in which a function called by the guard writes a variable is unsupported.

```systemverilog
function automatic bit bump();
  count++;
  return 1;
endfunction
// @(posedge clk iff bump());
```

`probe: guard_writes_value` is `unsupported: iff condition that writes a variable or net`. The number and time of evaluations, and new notification and reentry caused by the write, have to be defined and verified. This differs from the form described below, in which Slang rejects `count++` written directly in the guard. Rationale: [Guard conversion](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/src/front/lower_stmt.cpp).

<a id="e05非ブロッキングevent-trigger--event-control"></a>

<a id="e05ノンブロッキングイベントトリガ--イベント制御"></a>

### E05: nonblocking event trigger × event control

Ordinary `->` and `->>`, supported triggers with a delay, and event NBA work. The form `->> @(posedge clk) go;` is a separate, unsupported path.

`probe: event_trigger_control` is `unsupported: ->> with an event control`. Registration with the control, retention of the event value, and cleanup at release and at process termination have to be connected. Rationale: [Conversion of event trigger](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/src/front/lower_stmt.cpp).

<a id="e06名前付きfork--名前を指定したdisable"></a>

### E06: named fork × named disable

`fork`/`join` and the supported `disable fork` work. The form that stops `fork : workers ... join` with `disable workers;` is unsupported.

`probe: named_fork_disable` is `unsupported: disable of this block`. The execution units of the fork have to be tied to the named scope so that the child processes, waits and pending updates concerned end correctly. This cannot be handled like disabling an ordinary sequential block. Rationale: [disable](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/src/front/lower_stmt.cpp), [Capture processing](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/src/front/lower_capture.cpp).

<a id="4-予約する代入--ref選択対象"></a>

## 4. Scheduled assignments × ref and selected targets

<a id="n01ref-static引数--遅延nba"></a>

### N01: `ref static` argument × delayed NBA

`value <= #1 5;` to ordinary static variables works, and the control example gave `5`. The ID of this example is `nba_slot_delay_control`. Scheduling through a ref argument that refers to the same static variable is missing.

```systemverilog
module top;
  int value;
  task automatic put(ref static int r);
    r <= #1 5;
  endtask
  initial begin put(value); #2; end
endmodule
```

`probe: nba_ref_delay` is `unsupported: delayed nonblocking assignment through a ref`. The value, the time and the actual static target have to be retained at scheduling, so that the write reaches the right destination even after the task has returned. This does not relax the prohibition of NBA to automatic variables. Rationale: [Write to ref](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/src/front/lower_expr.cpp), [SIR reference contract](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/docs/spec/SIR_SPEC.md).

<a id="n02event-nba--ref固定配列の要素"></a>

### N02: event-NBA × ref fixed-array element

Event NBA to a static array element accessed directly is supported. `r[1] <= @(posedge clk) 5;` through `ref static int r[2]` is unsupported.

`probe: nba_ref_event_array` is `unsupported: event-NBA to an array element through a ref`. The array that ref refers to and the index at scheduling have to be retained until the event wait ends.

<a id="n03event-nba--ref先の入れ子packed選択"></a>

### N03: event-NBA × nested packed selection at the ref target

This is the form `r[0][i] <= @(posedge clk) 1;` with `ref static logic [1:0][7:0] r`. Simple ref targets and supported bit selections cannot by themselves represent a selection inside a range of the parent.

`probe: nba_ref_event_window` is `unsupported: event-NBA to a nested packed selection through a ref`. The width, position and bounds of the parent and the position of the child have to be captured, and only writable bits scheduled. Rationale for N02 and N03: [Target capture for event-NBA](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/src/front/lower_nba.cpp), [event-NBA contract](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/docs/notes/event-nba-proposal.md).

<a id="n04文字列の文字選択--遅延nba"></a>

### N04: string character selection × delayed NBA

Ordinary assignments to a string or to one of its characters work. For a static string, `text[i] <= #1 8'h41;` is unsupported.

`probe: nba_string_char_delay` is `unsupported: delayed nonblocking assignment to a string character`. Which character is written, and how, when the value, length or index of the string changes while the assignment is pending has to be connected to the existing string semantics. Rationale: [Writes to character selections](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/src/front/lower_expr.cpp).

<a id="5-固定の複合型--automatic引数copyback"></a>

## 5. Fixed-size aggregate types × automatic storage, arguments and copyback

<a id="a01unpacked構造体--ref引数"></a>

### A01: unpacked structure × ref argument

Values of fixed structures, supported input/output/inout transfers, and ref to scalars and fixed arrays can be used. The form that passes `typedef struct { int n; } item_t;` to `task put(ref item_t r);` is unsupported.

`probe: struct_ref` reports `argument 'r' of an array of structures or a ref structure`. A ref to the whole structure has to be mapped to its leaves, and the actual target retained, including across waits, forwarding and const restrictions. Rationale: [Conversion of subroutine arguments](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/src/front/lower_sub.cpp).

<a id="a02構造体配列--automatic記憶域配列引数"></a>

### A02: structure arrays × automatic storage / array arguments

Supported operations on static arrays of structures work. `item_t items[2];` in an automatic task and `input item_t items[2]` are missing.

`probe: struct_array_auto` is `automatic unpacked array in a structure or of structures`, and `struct_array_input` is `argument 'r' of an array of structures or a ref structure`. Automatic storage of leaf arrays, copying of arguments and independence of each call have to be connected. The source also rejects a function that returns an array of structures, but that form was not run here. Rationale: [Structure memory](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/src/front/lower_struct.cpp), [Arguments and returns](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/src/front/lower_sub.cpp).

<a id="a03構造体の固定配列メンバー--automatic記憶域"></a>

### A03: fixed-array member of a structure × automatic storage

This is the form in which the following type is used as a local variable of an automatic task.

```systemverilog
typedef struct { int words[2]; } item_t;
// task automatic内：item_t item; item.words[0] = 1;
```

`probe: struct_array_member_auto` is `unsupported: automatic unpacked array in a structure or of structures`. Besides the scalar leaves of a structure, the layout of array leaves in the frame, their initialization and their copying have to be handled. Rationale: [Structure frame](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/src/front/lower_struct.cpp).

<a id="a04固定配列スライス--outputinoutの書き戻し"></a>

### A04: fixed-array slices × output/inout copyback

Supported reads of array slices and arguments that are whole arrays can be used. The form in which a part of an array is the actual argument of an output is unsupported.

```systemverilog
module top;
  int values[4];
  task put(output int r[2]); r = '{1, 2}; endtask
  initial put(values[1:2]);
endmodule
```

`probe: array_slice_copyback` is `unsupported: an output or inout array argument of this actual`. The inputs written here cover output only; the support table and the source give the same restriction for inout. The time at which the actual argument is evaluated has to be connected to the range, the declared direction and the preservation of the other elements on return. Rationale: [Array actual-argument conversion](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/src/front/lower_sub.cpp), [Copyback from SIR](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/docs/spec/SIR_SPEC.md).

<a id="6-選択streamingの組合せ"></a>

## 6. Combinations of selection and streaming

<a id="s01位置が動くpacked親--実行時の子選択"></a>

### S01: a moving packed parent × runtime child selection

Fixing the parent as in `values[1][bit_index] = 1;` works; the control printed `0800`. The ID of this example is `packed_parent_fixed_control`. The form that selects the parent at run time is unsupported.

```systemverilog
module top;
  logic [1:0][7:0] values;
  int row = 1, bit_index = 3;
  initial begin
    values = '0;
    values[row][bit_index] = 1;
  end
endmodule
```

`probe: packed_parent_runtime` is `unsupported: a runtime select of this parent packed range`. The positions of the parent and the child have to be evaluated once each, and both positions and bounds retained, so that a child selection outside the range of the parent does not write to the neighboring element. Rationale: [packed write target](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/src/front/lower_expr.cpp).

<a id="s02streaming--with文字列の宛先入れ子の宛先"></a>

### S02: streaming × `with` / string destination / nested destination

Supported streaming of fixed arrays and structures, and its delayed NBA, are implemented. The following three representative forms remain.

- `probe: stream_with`: `{>>{values with [1:2]}}`. Rejected with `streaming with a with clause`.
- `probe: stream_string_target`: `{>>{text}} = 16'h4142;`. Rejected with `unpacking this stream`.
- `probe: stream_nested_target`: `{>>{{>>{value}}}} = 8'h41;`. Rejected with `unpacking into this target`.

The number and order of the selected elements, the length of the string, nested bit reordering and truncation for each destination have to be connected to the shared conversion and write operations. Rationale: [Conversion of streaming](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/src/front/lower_expr.cpp), [SIR's streaming contract](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/docs/spec/SIR_SPEC.md).

<a id="7-ファイル波形監視の組合せ"></a>

## 7. Combinations of files, waveforms and monitoring

<a id="f01fread--動的メモリ複雑な構造体メモリ"></a>

### F01: `$fread` × dynamic memory / memory of complex structures

Integral scalars, multidimensional fixed integral memories, and supported one-dimensional memories of structures with integral leaves work. The following four representative forms remain.

- `probe: fread_dynamic`: reading into `byte values[]`. The path to a dynamic memory as the destination is unsupported.
- `probe: fread_struct_array_member`: a memory whose structure contains `byte values[2]`. The array member is unsupported.
- `probe: fread_struct_real_member`: a memory whose structure contains `real value`. The real member is unsupported.
- `probe: fread_struct_multidim`: `rows[2][2]` of a structure. A memory of structures with more than one dimension is unsupported.

All four inputs pass `parse` and are then rejected with `$fread into a memory of this kind` or `$fread into a structure with a member of type ...`. They did not reach the code that opens the file. The order in which elements are visited, start/count, partial input, preservation of the values before the input and capture of the write-back target have to be brought together. Rationale: [Input targets and layout](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/src/front/lower_expr.cpp), [System-task contract](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/docs/spec/SYSTEM_TASKS.md).

<a id="f02programinterface内部の変数--vcdスコープ"></a>

### F02: variables inside a program/interface × VCD scope

VCD output for modules works. This time, an interface and a program were instantiated in the top module, their internal variables were updated, and `$dumpvars(0, top)` was executed.

`probe: vcd_program_interface` succeeded in parsing, SIR generation, and ordinary execution, but the generated VCD contained only `$scope module top` and `module_bit`; the interface's `bus_bit` and the program's `program_bit` were absent. The exit code alone does not reveal this gap.

Traversal of the hierarchy, the scope kinds and registration of their signals have to be connected to the waveform path. Rationale: [Dump-hierarchy construction](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/src/front/lower_dump.cpp), [Waveform specification](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/docs/spec/WAVEFORM.md).

<a id="h01動的コンテナの値--暗黙の感度"></a>

### H01: value of a dynamic container × implicit sensitivity

Explicit waits on dynamic arrays and queues, and supported monitoring of heap dependencies, work. Forms with implicit sensitivity, such as `always_comb result = values.size();`, are missing.

`probe: heap_implicit_sensitivity` is `unsupported: implicit sensitivity to dynamic container values`. The sensitivity has to follow changes, replacement and element changes of the container, not only static slot ranges. The support table gives the same restriction for `always_latch`, `always @*` and continuous assignments; only `always_comb` was run here. This item also belongs to the earlier category “4. Remaining dynamic-container work” and is not counted twice as remaining work. Rationale: [Implicit sensitivity test](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/src/front/lower.cpp), [Container scope](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/docs/P1_SUPPORT.md).

<a id="u01heapを読むfile-monitor--全コンテキスト再入登録未確認"></a>

### U01: a heap-reading file monitor × all contexts/reentrant registration (unverified)

Basic tracking of changed queue elements by a monitor, closing of a file monitor, reuse of descriptors and the end of callbacks have already been checked. Here, too, `postponed_heap_control` prints `1` and `2` for a change of the same queue element.

In contrast, the support table marks registration from inside a callback, and coverage of the combinations in every source context, as **not confirmed**. This does not mean that a missing feature or a defect was found this time. Growth and shrinkage during registration, the end of the file, replaced heap values, and the owner and cleanup of the callback have to be checked in combination. Rationale: [File-monitor lifetime checks](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/docs/notes/heap-file-monitor-lifetime.md), [Correspondence table](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/docs/P1_SUPPORT.md).

<a id="8-実装不足の件数に含めないもの"></a>

## 8. Items excluded from missing-implementation counts

The following three inputs were rejected during parsing by the strict frontend settings used here. The diagnostics are not to be relaxed in order to make the native conversion succeed.

- `automatic_nba_illegal_control`: NBA to an automatic local variable. `nonblocking assignment to automatic variable ... is not allowed`. N01 avoids this by using `ref static`, which receives the actual static target.
- `strobe_auto`: a direct reference to an automatic variable from `$strobe`. `automatic variable ... cannot be traced`. The support table lists it as a restriction, but in this environment it is a diagnostic of the Slang stage.
- `packed_parent_outside`: a constant packed index outside the declared range. `cannot refer to element 2 ... [-Windex-oob]` is an error. This is an observation of strict diagnostics; it must not be generalized to "the standard always makes a constant selection outside the range an error".

In the same way, Slang rejected an attempt to write `count++` directly in the guard. E04 is a different form, in which a variable is written inside a function.

<a id="9-既に完了した範囲とこの記録の使い方"></a>

## 9. What is already complete, and how to use this record

Areas that are already implemented and must not be confused with these gaps include `foreach` with mixed fixed/dynamic dimensions, supported runtime dimension queries, automatic scalar/fixed-array events, basic event-NBA, delayed NBA for fixed aggregates, and basic heap-backed monitors. Recent strength-qualified force work covers only the kernel foundation; source integration belongs to the separate category “5. Remaining nets and switches.”

When using these records for a later implementation, choose one form at a time and check the following.

1. Decide whether the form belongs to the mandatory scope of [P1_SCOPE](https://github.com/kurochan001/kirimasim/blob/51cda3143aed9db377b4ea570f6b8ec0bf8bc513/docs/spec/P1_SCOPE.md) or is a candidate that needs comparison and a check against the specification.
2. Check the existing semantics and the expectations for acceptance and rejection. If the specification or an expectation has to change, separate that work first.
3. Keep both the success of the parts and the failure of the combination, and check values, numbers of evaluations, times, regions and lifetimes.
4. After support has been added, keep these dated observations, and update the support table and the regressions for the new version.

<a id="10-保存した入力の再現方法"></a>

## 10. How to reproduce the saved inputs

For example, the complete input of E01 is extracted from the JSON as follows. Run this in the root directory of kirimasim-tests. The simulator is kirimasim, built separately from this repository. Set `KIRIMASIM_BIN` to the path of the executable. Use the commit above to reproduce the history, and the latest version, checked immediately before execution, to assess a later implementation; record `--version` as well.

```sh
export KIRIMASIM_BIN=/path/to/kirimasim
"$KIRIMASIM_BIN" --version
mkdir -p build/combination-audit
python3 - <<'PY'
import json
from pathlib import Path
data = json.loads(Path('docs/measurements/2026-10-30/p1-combination-gaps.json').read_text())
probe = next(item for item in data['probes'] if item['id'] == 'event_struct_auto')
Path('build/combination-audit/probe.sv').write_text(probe['source'] + '\n')
PY
"$KIRIMASIM_BIN" parse build/combination-audit/probe.sv
"$KIRIMASIM_BIN" --dump-sir build/combination-audit/probe.sv
```

In the recorded version, the former is 0, and the latter is 2. The location of a diagnostic changes when the input is reformatted. For another probe, change `id` and look at the saved results of `parse` and `sir`. The waveform example creates `probe.vcd` in the working directory, so use a separate one. A later implementation may make these cases succeed. This document is not an automatically registered test suite, and nothing was added to the then-current 8,311 cases in kirimasim itself or to the pass/fail counts in kirimasim-tests.
