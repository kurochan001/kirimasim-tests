<a id="issue-21組合せ境界の回帰取り込み"></a>

# Issue #21: Regression tests for combination boundaries

[English](p1-combination-regressions-20261030.en.md) / [日本語](p1-combination-regressions-20261030.md)

[Tracking issue](https://github.com/kurochan001/kirimasim-tests/issues/21) / [Original record of observations](p1-combination-gaps-20261030.en.md) / [Matching ledger](../coverage/combination-gaps.json)

The 20 candidates of Issue #21 are mapped to existing main observations and controls, and to new regression tests of the boundary conditions. The original 34 exploratory records are kept as history. Registration in this ledger does not mean that kirimasim itself implements the features. Nothing is added to the requirement denominator automatically, an unsupported result is not used as an expected success, and interpretations on hold and the range of the native API are stated explicitly.

- Checked by: Codex GPT-6 (AI review. Separately from the authoring of the event, NBA and aggregate-type cases, an independent reviewer compared the standard with the expected values). Date of the review: 2026-10-30.
- 20 candidate items; 88 different tests. 74 tests are new, and the rest are existing tests that are reused.
- Registration and the check against the standard are separate from whether an implementation passes. Results that are unsupported, known or not run do not count as a pass.
- The inputs, expected values and runner fingerprints of each run are compared, and partial successes of different runs are not combined.
- Interpretations on hold and the API outside the scope are listed below; they are not presented as missing features or as success.

- The commit found when the latest version was checked, and the fingerprints of the binary before and after the build, are saved in the [build evidence](../coverage/combination-qualification/issue21-build.json). This is the upstream version confirmed at the start of the run. It does not guarantee that later updates are followed.
- The VCD checker was also confirmed with [4 fault-injection conditions](../coverage/combination-qualification/issue21-vcd-checker.json): normal, program missing, module only, and one scope end too many.

<a id="e01automaticなstructのeventメンバと寿命"></a>

## E01: event member of an automatic struct and its lifetime

On the basis of 6.8, 6.21 and 15.5, checks that each call has a different event and that a fork extends the lifetime of automatic variables.

- [test_gen_combo_event_automatic_scalar_control_capture](../tests/gen/ch6/test_gen_combo_event_automatic_scalar_control_capture.sv) (main observation, new). Identity of the events of 2 calls, values captured after the task has returned, separate wakeups, and independence after an alias is removed. Clause: 6.21, 6.8, 6.17, 9.3.2, 15.5.2, 15.5.5.2.
- [test_gen_combo_event_automatic_struct_capture](../tests/gen/ch6/test_gen_combo_event_automatic_struct_capture.sv) (main observation, new). Identity of the events of 2 calls, values captured after the task has returned, separate wakeups, and independence after an alias is removed. Clause: 6.21, 6.8, 6.17, 9.3.2, 15.5.2, 15.5.5.2, 7.2.2.

- Scope and limits: SV output can show only identity and the lifetime of references. How much memory GC actually reclaims is not checked.

<a id="e02eventを返す関数と条件付き初期化"></a>

## E02: function returning an event, and conditional initialization

Checks the event returned by a function and the choice of a handle by a condition with a known value. null and identity are observed as well.

- [test_gen_combo_event_conditional_initializer](../tests/gen/ch15/test_gen_combo_event_conditional_initializer.sv) (main observation, new). Equal and unequal handles after a return and after a conditional choice, and wakeup of only the processes that wait on the chosen event. Clause: 15.5.5.1, 15.5.5.3, 6.17, 6.21, 13.4, 15.5.2, 11.4.11.
- [test_gen_combo_event_return_initializer](../tests/gen/ch15/test_gen_combo_event_return_initializer.sv) (main observation, new). Equal and unequal handles after a return and after a conditional choice, and wakeup of only the processes that wait on the chosen event. Clause: 15.5.5.1, 15.5.5.3, 6.17, 6.21, 13.4, 15.5.2.

- Scope and limits: The merging rules for an unknown condition are outside the scope of this item.

<a id="e03always_ffと計算したエッジ式"></a>

## E03: always_ff and a computed edge expression

An always_ff contains 1 event control, and its expression is a computed one. The edges under 9.2.2.4 and 9.4.2 are derived from the stimulus sequence.

- [test_gen_combo_always_ff_computed_edge_capture](../tests/gen/ch9/test_gen_combo_always_ff_computed_edge_capture.sv) (main observation, new). Of several input changes, only real edges of the computed expression trigger a capture; the number of writes and the values are checked. Clause: 9.2.2.4, 9.4.2, 10.4.2.

- Scope and limits: No variable is written by more than one process.

<a id="e04iffガードと副作用を持つ関数"></a>

## E04: iff guard and a function with side effects

Checks separately when the guard function is evaluated and when the body runs because the guard is true.

- [test_gen_combo_iff_function_side_effect_accept](../tests/gen/ch9/test_gen_combo_iff_function_side_effect_accept.sv) (main observation, new). Number of calls of the guard, guard true and false, number of times the body runs, and the final value. Clause: 9.4.2.3, 9.4.2, 13.4.
- [test_gen_combo_iff_function_side_effect_reject](../tests/gen/ch9/test_gen_combo_iff_function_side_effect_reject.sv) (main observation, new). Number of calls of the guard, guard true and false, number of times the body runs, and the final value. Clause: 9.4.2.3, 9.4.2, 13.4.

- Scope and limits: No other process writes to the variables of the guard at the same time.

<a id="e05イベント制御付きノンブロッキングトリガ"></a>

## E05: nonblocking trigger with an event control

A trigger with an event control as in 15.5.1 is also observed after the process that issued it has ended. For the basic nonblocking trigger, an existing test is reused.

- [test_gen_combo_event_control_trigger_after_issuer_end](../tests/gen/ch15/test_gen_combo_event_control_trigger_after_issuer_end.sv) (main observation, new). No wakeup right after the trigger is issued, exactly 1 wakeup at time 2 after the specified event, and no second one at later times. Clause: 15.5.1, 4.4.2.4, 9.4.2.
- [test_event_nonblocking_trigger](../tests/ch15/test_event_nonblocking_trigger.sv) (main observation, existing test reused). Basic behavior of the existing immediate and nonblocking triggers and of waiting. Clause: 15.5.1, 4.4.2.4, 9.4.

- Scope and limits: The basic behavior of a plain -\>\> is observed separately from an event control that remains after the issuing process has ended.

<a id="e06名前付きforkとdisable"></a>

## E06: named fork and disable

Disabling a named block terminates its child processes, both waiting and delayed ones.

- [test_gen_combo_named_fork_disable_waiters](../tests/gen/ch9/test_gen_combo_named_fork_disable_waiters.sv) (main observation, new). The delays and event waits of the disabled block do not complete, only the unrelated child completes, and the time at which the join returns. Clause: 9.6.2, 9.3.2, 9.3.4, 15.5.2.
- [test_named_blocks_scope_items_and_disable](../tests/ch9/test_named_blocks_scope_items_and_disable.sv) (main observation, existing test reused). Scope and disable of existing named blocks and forks. Clause: 9.3.4, 9.6.2.

- Scope and limits: 9.6.2 does not specify what happens when a disabled task leaves a scheduled NBA, so this is not used as an expected value.

<a id="n01ref-staticと遅延nba"></a>

<a id="n01ref-staticと遅延-nba"></a>

## N01: ref static and a delayed NBA

A static actual argument is passed to ref static. On the basis of 10.4.2, 9.4.5 and 13.5.2, checks that the value and the target at the time of scheduling are kept.

- [test_gen_ref_static_delayed_nba_w65_logic](../tests/gen/ch10/test_gen_ref_static_delayed_nba_w65_logic.sv) (main observation, new). The identity of the actual argument is kept after 2 calls of an automatic task have returned; the old value is seen in the Active region at time 2, and the value from the time of scheduling after the NBA. Clause: 10.4.2, 9.4.5, 13.5.2, 4.4.2.2, 4.4.2.4.
- [test_gen_ref_static_delayed_nba_w8_bit](../tests/gen/ch10/test_gen_ref_static_delayed_nba_w8_bit.sv) (main observation, new). The identity of the actual argument is kept after 2 calls of an automatic task have returned; the old value is seen in the Active region at time 2, and the value from the time of scheduling after the NBA. Clause: 10.4.2, 9.4.5, 13.5.2, 4.4.2.2, 4.4.2.4.
- [test_illegal_automatic_task_variable_nonblocking_target](../tests/ch13/test_illegal_automatic_task_variable_nonblocking_target.sv) (control, existing test reused). Rejection of illegal code that uses an automatic task variable as the target of an NBA. Clause: 13.3.2.

- Scope and limits: An automatic variable is not used as the actual argument of a ref static. A delayed NBA to an automatic variable is covered by an existing test of illegal code.

<a id="n02ref経由の固定配列要素とイベント待ちnba"></a>

## N02: fixed-array element through a ref, and an event-controlled NBA

Combines 8/65 bits with ascending and descending array indexes, and changes the selecting variable and the input value after scheduling.

- [test_gen_ref_static_array_event_nba_w65_ascending](../tests/gen/ch10/test_gen_ref_static_array_event_nba_w65_ascending.sv) (main observation, new). The old value is kept until the event occurs; afterwards the captured value is written only to the array element selected at the time of scheduling. Clause: 10.4.2, 9.4.5, 13.5.2, 7.4.1, 4.4.2.3, 4.4.2.4.
- [test_gen_ref_static_array_event_nba_w65_descending](../tests/gen/ch10/test_gen_ref_static_array_event_nba_w65_descending.sv) (main observation, new). The old value is kept until the event occurs; afterwards the captured value is written only to the array element selected at the time of scheduling. Clause: 10.4.2, 9.4.5, 13.5.2, 7.4.1, 4.4.2.3, 4.4.2.4.
- [test_gen_ref_static_array_event_nba_w8_ascending](../tests/gen/ch10/test_gen_ref_static_array_event_nba_w8_ascending.sv) (main observation, new). The old value is kept until the event occurs; afterwards the captured value is written only to the array element selected at the time of scheduling. Clause: 10.4.2, 9.4.5, 13.5.2, 7.4.1, 4.4.2.3, 4.4.2.4.
- [test_gen_ref_static_array_event_nba_w8_descending](../tests/gen/ch10/test_gen_ref_static_array_event_nba_w8_descending.sv) (main observation, new). The old value is kept until the event occurs; afterwards the captured value is written only to the array element selected at the time of scheduling. Clause: 10.4.2, 9.4.5, 13.5.2, 7.4.1, 4.4.2.3, 4.4.2.4.

- Scope and limits: There are no competing writes to one element in an undefined order.

<a id="n03ref経由の多段packed選択とイベント待ちnba"></a>

## N03: multilevel packed selection through a ref, and an event-controlled NBA

Only the part within the range selected in the parent is a target of the child select, and the out-of-range rules of 11.5.1 apply.

- [test_gen_ref_static_nested_packed_event_nba_w65_outside_parent](../tests/gen/ch10/test_gen_ref_static_nested_packed_event_nba_w65_outside_parent.sv) (main observation, new). Captures a parent select and a child select of 8/65 bits; child bits outside the range of the parent are not updated. Clause: 10.4.2, 9.4.5, 13.5.2, 11.5.1, 7.4.5, 4.4.2.3, 4.4.2.4.
- [test_gen_ref_static_nested_packed_event_nba_w65_valid](../tests/gen/ch10/test_gen_ref_static_nested_packed_event_nba_w65_valid.sv) (main observation, new). Captures a parent select and a child select of 8/65 bits; child bits outside the range of the parent are not updated. Clause: 10.4.2, 9.4.5, 13.5.2, 11.5.1, 7.4.5, 4.4.2.3, 4.4.2.4.
- [test_gen_ref_static_nested_packed_event_nba_w8_outside_parent](../tests/gen/ch10/test_gen_ref_static_nested_packed_event_nba_w8_outside_parent.sv) (main observation, new). Captures a parent select and a child select of 8/65 bits; child bits outside the range of the parent are not updated. Clause: 10.4.2, 9.4.5, 13.5.2, 11.5.1, 7.4.5, 4.4.2.3, 4.4.2.4.
- [test_gen_ref_static_nested_packed_event_nba_w8_valid](../tests/gen/ch10/test_gen_ref_static_nested_packed_event_nba_w8_valid.sv) (main observation, new). Captures a parent select and a child select of 8/65 bits; child bits outside the range of the parent are not updated. Clause: 10.4.2, 9.4.5, 13.5.2, 11.5.1, 7.4.5, 4.4.2.3, 4.4.2.4.

- Scope and limits: A diagnostic is allowed for a static select out of range. Correct out-of-range behavior is not replaced by a simple test that compilation is rejected.

<a id="n04stringの文字選択と遅延nba"></a>

## N04: character selection in a string and a delayed NBA

The character index and the right-hand side are evaluated at the time of scheduling; the index, the right-hand side and a neighboring character are changed before the update.

- [test_gen_string_character_delayed_nba_index1](../tests/gen/ch10/test_gen_string_character_delayed_nba_index1.sv) (main observation, new). Only the captured byte is written to the character position from the time of scheduling, and another update of a neighboring character is kept. Clause: 10.4.2, 9.4.5, 6.16, 6.16.1, 4.4.2.2, 4.4.2.4.
- [test_gen_string_character_delayed_nba_index3](../tests/gen/ch10/test_gen_string_character_delayed_nba_index3.sv) (main observation, new). Only the captured byte is written to the character position from the time of scheduling, and another update of a neighboring character is kept. Clause: 10.4.2, 9.4.5, 6.16, 6.16.1, 4.4.2.2, 4.4.2.4.

- Scope and limits: What it means to shorten or replace the whole string while the update is pending is not part of this item. The length of the string is fixed.

<a id="a01unpacked-structと書込み可能なref"></a>

## A01: unpacked struct and a writable ref

Passes a struct of an equivalent type to an automatic task by ref as in 13.5.2, and observes the immediate effect, which differs from copy-out.

- [test_gen_combo_struct_ref_immediate_and_return](../tests/gen/ch13/test_gen_combo_struct_ref_immediate_and_return.sv) (main observation, new). The caller sees the update of the member before the task returns, and the updates after the delay and the guard values after a second call are correct. Clause: 13.5.2, 7.2, 6.21, 9.4.1.

- Scope and limits: The actual argument has static lifetime. There is no write to a const ref.

<a id="a02struct配列とautomaticinputコピー"></a>

## A02: array of structs, automatic storage and input copies

Checks an array of structs inside an automatic task and an array input passed by value separately.

- [test_gen_combo_struct_array_input_copy_ascending](../tests/gen/ch13/test_gen_combo_struct_array_input_copy_ascending.sv) (main observation, new). Initialization and independence of each call, copying of ascending and descending array inputs, and separation from changes in the caller. Clause: 13.5.1, 7.6, 7.2.
- [test_gen_combo_struct_array_input_copy_descending](../tests/gen/ch13/test_gen_combo_struct_array_input_copy_descending.sv) (main observation, new). Initialization and independence of each call, copying of ascending and descending array inputs, and separation from changes in the caller. Clause: 13.5.1, 7.6, 7.2.
- [test_gen_combo_struct_array_automatic_elements](../tests/gen/ch6/test_gen_combo_struct_array_automatic_elements.sv) (main observation, new). Initialization and independence of each call, copying of ascending and descending array inputs, and separation from changes in the caller. Clause: 6.21, 7.2, 7.4.2, 9.3.2, 9.4.1.

- Scope and limits: The copy of an input is not confused with the alias of a ref.

<a id="a03structの固定配列メンバとautomatic"></a>

## A03: fixed-array member of a struct and automatic storage

An automatic struct variable has a fixed-size array member; values and times are observed over several calls.

- [test_gen_combo_struct_array_automatic_member](../tests/gen/ch6/test_gen_combo_struct_array_automatic_member.sv) (main observation, new). Independence of the member array of each call, values while the task runs, and guard values in the caller. Clause: 6.21, 7.2, 7.4.2, 9.3.2, 9.4.1.

- Scope and limits: Neither the memory layout of struct members nor the amount that GC reclaims is observed.

<a id="a04固定配列スライスとoutputinoutコピー戻し"></a>

## A04: fixed-array slice and output/inout copyback

Applies output/inout passing by value with copy-out on return, as in 13.5.1, to slices of fixed-size arrays with ascending and descending indexes.

- [test_gen_fixed_array_slice_inout_copyback_ascending](../tests/gen/ch13/test_gen_fixed_array_slice_inout_copyback_ascending.sv) (main observation, new). The caller's array is unchanged while the task runs; on return only the given slice is updated, and the elements outside it are kept. Clause: 13.5, 13.5.1, 7.4.6, 7.6.
- [test_gen_fixed_array_slice_inout_copyback_descending](../tests/gen/ch13/test_gen_fixed_array_slice_inout_copyback_descending.sv) (main observation, new). The caller's array is unchanged while the task runs; on return only the given slice is updated, and the elements outside it are kept. Clause: 13.5, 13.5.1, 7.4.6, 7.6.
- [test_gen_fixed_array_slice_output_copyback_ascending](../tests/gen/ch13/test_gen_fixed_array_slice_output_copyback_ascending.sv) (main observation, new). The caller's array is unchanged while the task runs; on return only the given slice is updated, and the elements outside it are kept. Clause: 13.5, 13.5.1, 7.4.6, 7.6.
- [test_gen_fixed_array_slice_output_copyback_descending](../tests/gen/ch13/test_gen_fixed_array_slice_output_copyback_descending.sv) (main observation, new). The caller's array is unchanged while the task runs; on return only the given slice is updated, and the elements outside it are kept. Clause: 13.5, 13.5.1, 7.4.6, 7.6.

- Scope and limits: The bounds of the slice are constants. No other process changes the actual argument while the task runs.

<a id="s01実行時packed親選択と子選択"></a>

## S01: runtime selection of a packed parent and of its child

Uses a packed array of 2 elements of 33 bits, and crosses the index directions of parent and child, 2/4-state types, and blocking assignment or NBA.

- [test_gen_combo_packed_parent_runtime_aa_bit_nba](../tests/gen/ch11/test_gen_combo_packed_parent_runtime_aa_bit_nba.sv) (main observation, new). Writes to parent and child positions chosen at run time, reads and ignored writes out of range, and neighboring bits kept. Clause: 11.5.1, 7.4.1, 7.4.5, 10.4.2.
- [test_gen_combo_packed_parent_runtime_aa_logic_blocking](../tests/gen/ch11/test_gen_combo_packed_parent_runtime_aa_logic_blocking.sv) (main observation, new). Writes to parent and child positions chosen at run time, reads and ignored writes out of range, and neighboring bits kept. Clause: 11.5.1, 7.4.1, 7.4.5, 10.4.1.
- [test_gen_combo_packed_parent_runtime_ad_bit_blocking](../tests/gen/ch11/test_gen_combo_packed_parent_runtime_ad_bit_blocking.sv) (main observation, new). Writes to parent and child positions chosen at run time, reads and ignored writes out of range, and neighboring bits kept. Clause: 11.5.1, 7.4.1, 7.4.5, 10.4.1.
- [test_gen_combo_packed_parent_runtime_ad_logic_nba](../tests/gen/ch11/test_gen_combo_packed_parent_runtime_ad_logic_nba.sv) (main observation, new). Writes to parent and child positions chosen at run time, reads and ignored writes out of range, and neighboring bits kept. Clause: 11.5.1, 7.4.1, 7.4.5, 10.4.2.
- [test_gen_combo_packed_parent_runtime_da_bit_blocking](../tests/gen/ch11/test_gen_combo_packed_parent_runtime_da_bit_blocking.sv) (main observation, new). Writes to parent and child positions chosen at run time, reads and ignored writes out of range, and neighboring bits kept. Clause: 11.5.1, 7.4.1, 7.4.5, 10.4.1.
- [test_gen_combo_packed_parent_runtime_da_logic_nba](../tests/gen/ch11/test_gen_combo_packed_parent_runtime_da_logic_nba.sv) (main observation, new). Writes to parent and child positions chosen at run time, reads and ignored writes out of range, and neighboring bits kept. Clause: 11.5.1, 7.4.1, 7.4.5, 10.4.2.
- [test_gen_combo_packed_parent_runtime_dd_bit_nba](../tests/gen/ch11/test_gen_combo_packed_parent_runtime_dd_bit_nba.sv) (main observation, new). Writes to parent and child positions chosen at run time, reads and ignored writes out of range, and neighboring bits kept. Clause: 11.5.1, 7.4.1, 7.4.5, 10.4.2.
- [test_gen_combo_packed_parent_runtime_dd_logic_blocking](../tests/gen/ch11/test_gen_combo_packed_parent_runtime_dd_logic_blocking.sv) (main observation, new). Writes to parent and child positions chosen at run time, reads and ignored writes out of range, and neighboring bits kept. Clause: 11.5.1, 7.4.1, 7.4.5, 10.4.1.
- [test_packed_array_bitsel_write](../tests/ch7/test_packed_array_bitsel_write.sv) (control, existing test reused). Element writes of a fixed packed array and an out-of-range control. Clause: 7.4.1, 7.4.5, 11.5.1, 10.4.2.

- Scope and limits: The 8 cases contain every combination of parent direction, child direction and state, and every pair with the kind of assignment. They claim neither every combination of the 4 factors nor coverage of a registered t-way model.

<a id="s02streamingのwithstring左辺入れ子左辺"></a>

## S02: streaming with a with clause, a string target and a nested target

For `with` ranges, 2 existing tests are reused. Adds how the length of a string target is determined and the order of nested streaming targets.

- [test_gen_combo_stream_nested_target_ll](../tests/gen/ch11/test_gen_combo_stream_nested_target_ll.sv) (main observation, new). Element selection and partial writes with a `with` range, length and value of a string, and the byte order when left and right streaming are nested. Clause: 11.4.14.3, 11.4.14.2, 11.4.14.
- [test_gen_combo_stream_nested_target_lr](../tests/gen/ch11/test_gen_combo_stream_nested_target_lr.sv) (main observation, new). Element selection and partial writes with a `with` range, length and value of a string, and the byte order when left and right streaming are nested. Clause: 11.4.14.3, 11.4.14.2, 11.4.14.
- [test_gen_combo_stream_nested_target_rl](../tests/gen/ch11/test_gen_combo_stream_nested_target_rl.sv) (main observation, new). Element selection and partial writes with a `with` range, length and value of a string, and the byte order when left and right streaming are nested. Clause: 11.4.14.3, 11.4.14.2, 11.4.14.
- [test_gen_combo_stream_nested_target_rr](../tests/gen/ch11/test_gen_combo_stream_nested_target_rr.sv) (main observation, new). Element selection and partial writes with a `with` range, length and value of a string, and the byte order when left and right streaming are nested. Clause: 11.4.14.3, 11.4.14.2, 11.4.14.
- [test_gen_combo_stream_string_target_resize](../tests/gen/ch11/test_gen_combo_stream_string_target_resize.sv) (main observation, new). Element selection and partial writes with a `with` range, length and value of a string, and the byte order when left and right streaming are nested. Clause: 11.4.14.3, 11.4.14.4, 6.24.3.
- [test_stream_expression_with_range_forms](../tests/ch11/test_stream_expression_with_range_forms.sv) (main observation, existing test reused). Observations of existing tests: streaming with a `with` range, and sizes and partial updates. Clause: 11.4.14.4, 11.4.14, 11.4.14.2, 11.4.14.3, A.8.1.
- [test_stream_with_range_extent_timing_and_partial](../tests/ch11/test_stream_with_range_extent_timing_and_partial.sv) (main observation, existing test reused). Observations of existing tests: streaming with a `with` range, and sizes and partial updates. Clause: 11.4.14.4.

- Scope and limits: The expected values come from an independent calculation of the byte permutation, not from the output of an implementation.

<a id="f01freadと動的配列structメンバ多次元メモリ"></a>

## F01: fread into dynamic arrays, struct members and multidimensional memories

Checks the byte-wise reading of 21.3.4.4 and the order of members, including the bytes left in the file and the values that are not updated.

- [test_gen_comb_fread_dynamic_selection](../tests/gen/ch21/test_gen_comb_fread_dynamic_selection.sv) (main observation, new). start/count of a dynamic array, member order of an array of structs, all 4 elements of 2 dimensions and the number of bytes read, and a sentinel at the end. Clause: 21.3.4.4, 21.3.1, 21.3.2.
- [test_gen_comb_fread_struct_array_member](../tests/gen/ch21/test_gen_comb_fread_struct_array_member.sv) (main observation, new). start/count of a dynamic array, member order of an array of structs, all 4 elements of 2 dimensions and the number of bytes read, and a sentinel at the end. Clause: 21.3.4.4, 21.3.1, 21.3.2.
- [test_gen_comb_fread_struct_multidimensional](../tests/gen/ch21/test_gen_comb_fread_struct_multidimensional.sv) (main observation, new). start/count of a dynamic array, member order of an array of structs, all 4 elements of 2 dimensions and the number of bytes read, and a sentinel at the end. Clause: 21.3.4.4, 21.3.1, 21.3.2.
- [test_fread_unpacked_struct_union](../tests/ch21/test_fread_unpacked_struct_union.sv) (control, existing test reused). Existing tests of reading into fixed memories and structs, and controls for partial words and EOF. Clause: 21.3.4.4.
- [test_fread_partial_word_and_eof](../tests/ch21/test_fread_partial_word_and_eof.sv) (control, existing test reused). Existing tests of reading into fixed memories and structs, and controls for partial words and EOF. Clause: 21.3.4.4.

- Scope and limits: The byte representation of a real member in the file cannot be determined from the standard and is on hold. The scan order across dimensions is kept out of the expected values by repeating one group of 2 bytes.

<a id="f02vcdのprograminterface階層と変数"></a>

## F02: program/interface hierarchy and variables in a VCD

Uses dumpvars without arguments and with explicit variables, as in 21.7.1.2. Variables of a program are named from inside the program, which respects the ban on outside references in 24.3.

- [test_gen_comb_vcd_program_interface_all_model](../tests/gen/ch21/test_gen_comb_vcd_program_interface_all_model.sv) (main observation, new). Reads the generated VCD again and checks the scopes of module, interface and program, the names of 1-bit variables, matching scope ends and enddefinitions. Clause: 21.7.1.2, 21.7.1.6, 21.7.2.1, 21.7.2.3, 21.7.5.
- [test_gen_comb_vcd_program_interface_explicit](../tests/gen/ch21/test_gen_comb_vcd_program_interface_explicit.sv) (main observation, new). Reads the generated VCD again and checks the scopes of module, interface and program, the names of 1-bit variables, matching scope ends and enddefinitions. Clause: 21.7.1.2, 21.7.1.6, 21.7.2.1, 21.7.2.3, 21.7.5.
- [test_vcd_dump_readback](../tests/ch21/test_vcd_dump_readback.sv) (control, existing test reused). Existing checks of the VCD file for modules and signals. Clause: 21.7.1.1, 21.7.1.2, 21.7.1.3, 21.7.1.4, 21.7.1.6, 21.7.2.1, 21.7.2.2, 21.7.2.3, 21.7.5.

- Scope and limits: Dates, version, identifier codes and the spelling of scope types are not fixed. Whether dumpvars(0,dut) has to include programs and interfaces recursively is undecided and is kept apart from the originally observed omission.

<a id="h01動的コンテナと暗黙の感度"></a>

## H01: dynamic containers and implicit sensitivity

Crosses queues and dynamic arrays with always_comb, always @*, continuous assignment and always_latch. The continuous assignment refers only to $size of 20.7.

- [test_gen_comb_heap_sensitivity_dynamic_continuous](../tests/gen/ch10/test_gen_comb_heap_sensitivity_dynamic_continuous.sv) (main observation, new). Step-by-step values for a change of size, updates of the selected and of other elements, replacement and emptying of the container, and enable with the latch keeping its value. Clause: 10.3.2, 20.7, 7.5.1.
- [test_gen_comb_heap_sensitivity_queue_continuous](../tests/gen/ch10/test_gen_comb_heap_sensitivity_queue_continuous.sv) (main observation, new). Step-by-step values for a change of size, updates of the selected and of other elements, replacement and emptying of the container, and enable with the latch keeping its value. Clause: 10.3.2, 20.7, 7.10.
- [test_gen_comb_heap_sensitivity_dynamic_comb](../tests/gen/ch9/test_gen_comb_heap_sensitivity_dynamic_comb.sv) (main observation, new). Step-by-step values for a change of size, updates of the selected and of other elements, replacement and emptying of the container, and enable with the latch keeping its value. Clause: 9.2.2.2.1, 9.2.2.2, 7.5.1.
- [test_gen_comb_heap_sensitivity_dynamic_latch](../tests/gen/ch9/test_gen_comb_heap_sensitivity_dynamic_latch.sv) (main observation, new). Step-by-step values for a change of size, updates of the selected and of other elements, replacement and emptying of the container, and enable with the latch keeping its value. Clause: 9.2.2.3, 9.2.2.2.1, 7.5.1.
- [test_gen_comb_heap_sensitivity_dynamic_star](../tests/gen/ch9/test_gen_comb_heap_sensitivity_dynamic_star.sv) (main observation, new). Step-by-step values for a change of size, updates of the selected and of other elements, replacement and emptying of the container, and enable with the latch keeping its value. Clause: 9.4.2.2, 7.5.1.
- [test_gen_comb_heap_sensitivity_queue_comb](../tests/gen/ch9/test_gen_comb_heap_sensitivity_queue_comb.sv) (main observation, new). Step-by-step values for a change of size, updates of the selected and of other elements, replacement and emptying of the container, and enable with the latch keeping its value. Clause: 9.2.2.2.1, 9.2.2.2, 7.10.
- [test_gen_comb_heap_sensitivity_queue_latch](../tests/gen/ch9/test_gen_comb_heap_sensitivity_queue_latch.sv) (main observation, new). Step-by-step values for a change of size, updates of the selected and of other elements, replacement and emptying of the container, and enable with the latch keeping its value. Clause: 9.2.2.3, 9.2.2.2.1, 7.10.
- [test_gen_comb_heap_sensitivity_queue_star](../tests/gen/ch9/test_gen_comb_heap_sensitivity_queue_star.sv) (main observation, new). Step-by-step values for a change of size, updates of the selected and of other elements, replacement and emptying of the container, and enable with the latch keeping its value. Clause: 9.4.2.2, 7.10.
- [test_always_comb_vs_always_star](../tests/ch9/test_always_comb_vs_always_star.sv) (control, existing test reused). Controls with static variables for always_comb and always @*. Clause: 9.2.2.2.2, 9.2.2.2.1, 9.4.2.2.

- Scope and limits: Because of 6.21, dynamic elements are not referenced outside procedures. No sensitivity to element values is claimed for the continuous assignment. The test also does not depend on an unconditional execution at the start of @*.

<a id="u01heap値のfile-monitorと登録元の記述位置"></a>

## U01: file monitor of heap values and the place of its registration

Registers $fmonitor on queues and dynamic arrays with static lifetime from 9 kinds of places in the source, to an MCD or an FD. 18 of 36 cases are selected, with all 40 pairs and 3 mandatory conditions.

- [test_gen_comb_file_monitor_dynamic_fd_always](../tests/gen/ch21/test_gen_comb_file_monitor_dynamic_fd_always.sv) (main observation, new). One output in Postponed for several updates at the same time, elements that are not selected and changes of the selection, replacement of the container, no output after monitoroff and close, and no leak into a file opened later. Clause: 21.3.2, 21.2.3, 21.3.1, 21.3.4.2, 4.4.2.9, 7.5.1.
- [test_gen_comb_file_monitor_dynamic_fd_fork](../tests/gen/ch21/test_gen_comb_file_monitor_dynamic_fd_fork.sv) (main observation, new). One output in Postponed for several updates at the same time, elements that are not selected and changes of the selection, replacement of the container, no output after monitoroff and close, and no leak into a file opened later. Clause: 21.3.2, 21.2.3, 21.3.1, 21.3.4.2, 4.4.2.9, 7.5.1.
- [test_gen_comb_file_monitor_dynamic_fd_function](../tests/gen/ch21/test_gen_comb_file_monitor_dynamic_fd_function.sv) (main observation, new). One output in Postponed for several updates at the same time, elements that are not selected and changes of the selection, replacement of the container, no output after monitoroff and close, and no leak into a file opened later. Clause: 21.3.2, 21.2.3, 21.3.1, 21.3.4.2, 4.4.2.9, 7.5.1.
- [test_gen_comb_file_monitor_dynamic_fd_generate](../tests/gen/ch21/test_gen_comb_file_monitor_dynamic_fd_generate.sv) (main observation, new). One output in Postponed for several updates at the same time, elements that are not selected and changes of the selection, replacement of the container, no output after monitoroff and close, and no leak into a file opened later. Clause: 21.3.2, 21.2.3, 21.3.1, 21.3.4.2, 4.4.2.9, 7.5.1.
- [test_gen_comb_file_monitor_dynamic_fd_initial](../tests/gen/ch21/test_gen_comb_file_monitor_dynamic_fd_initial.sv) (main observation, new). One output in Postponed for several updates at the same time, elements that are not selected and changes of the selection, replacement of the container, no output after monitoroff and close, and no leak into a file opened later. Clause: 21.3.2, 21.2.3, 21.3.1, 21.3.4.2, 4.4.2.9, 7.5.1.
- [test_gen_comb_file_monitor_dynamic_fd_interface](../tests/gen/ch21/test_gen_comb_file_monitor_dynamic_fd_interface.sv) (main observation, new). One output in Postponed for several updates at the same time, elements that are not selected and changes of the selection, replacement of the container, no output after monitoroff and close, and no leak into a file opened later. Clause: 21.3.2, 21.2.3, 21.3.1, 21.3.4.2, 4.4.2.9, 7.5.1.
- [test_gen_comb_file_monitor_dynamic_fd_task](../tests/gen/ch21/test_gen_comb_file_monitor_dynamic_fd_task.sv) (main observation, new). One output in Postponed for several updates at the same time, elements that are not selected and changes of the selection, replacement of the container, no output after monitoroff and close, and no leak into a file opened later. Clause: 21.3.2, 21.2.3, 21.3.1, 21.3.4.2, 4.4.2.9, 7.5.1.
- [test_gen_comb_file_monitor_dynamic_mcd_package](../tests/gen/ch21/test_gen_comb_file_monitor_dynamic_mcd_package.sv) (main observation, new). One output in Postponed for several updates at the same time, elements that are not selected and changes of the selection, replacement of the container, no output after monitoroff and close, and no leak into a file opened later. Clause: 21.3.2, 21.2.3, 21.3.1, 21.3.4.2, 4.4.2.9, 7.5.1.
- [test_gen_comb_file_monitor_dynamic_mcd_program](../tests/gen/ch21/test_gen_comb_file_monitor_dynamic_mcd_program.sv) (main observation, new). One output in Postponed for several updates at the same time, elements that are not selected and changes of the selection, replacement of the container, no output after monitoroff and close, and no leak into a file opened later. Clause: 21.3.2, 21.2.3, 21.3.1, 21.3.4.2, 4.4.2.9, 7.5.1.
- [test_gen_comb_file_monitor_queue_fd_package](../tests/gen/ch21/test_gen_comb_file_monitor_queue_fd_package.sv) (main observation, new). One output in Postponed for several updates at the same time, elements that are not selected and changes of the selection, replacement of the container, no output after monitoroff and close, and no leak into a file opened later. Clause: 21.3.2, 21.2.3, 21.3.1, 21.3.4.2, 4.4.2.9, 7.10.
- [test_gen_comb_file_monitor_queue_fd_program](../tests/gen/ch21/test_gen_comb_file_monitor_queue_fd_program.sv) (main observation, new). One output in Postponed for several updates at the same time, elements that are not selected and changes of the selection, replacement of the container, no output after monitoroff and close, and no leak into a file opened later. Clause: 21.3.2, 21.2.3, 21.3.1, 21.3.4.2, 4.4.2.9, 7.10.
- [test_gen_comb_file_monitor_queue_mcd_always](../tests/gen/ch21/test_gen_comb_file_monitor_queue_mcd_always.sv) (main observation, new). One output in Postponed for several updates at the same time, elements that are not selected and changes of the selection, replacement of the container, no output after monitoroff and close, and no leak into a file opened later. Clause: 21.3.2, 21.2.3, 21.3.1, 21.3.4.2, 4.4.2.9, 7.10.
- [test_gen_comb_file_monitor_queue_mcd_fork](../tests/gen/ch21/test_gen_comb_file_monitor_queue_mcd_fork.sv) (main observation, new). One output in Postponed for several updates at the same time, elements that are not selected and changes of the selection, replacement of the container, no output after monitoroff and close, and no leak into a file opened later. Clause: 21.3.2, 21.2.3, 21.3.1, 21.3.4.2, 4.4.2.9, 7.10.
- [test_gen_comb_file_monitor_queue_mcd_function](../tests/gen/ch21/test_gen_comb_file_monitor_queue_mcd_function.sv) (main observation, new). One output in Postponed for several updates at the same time, elements that are not selected and changes of the selection, replacement of the container, no output after monitoroff and close, and no leak into a file opened later. Clause: 21.3.2, 21.2.3, 21.3.1, 21.3.4.2, 4.4.2.9, 7.10.
- [test_gen_comb_file_monitor_queue_mcd_generate](../tests/gen/ch21/test_gen_comb_file_monitor_queue_mcd_generate.sv) (main observation, new). One output in Postponed for several updates at the same time, elements that are not selected and changes of the selection, replacement of the container, no output after monitoroff and close, and no leak into a file opened later. Clause: 21.3.2, 21.2.3, 21.3.1, 21.3.4.2, 4.4.2.9, 7.10.
- [test_gen_comb_file_monitor_queue_mcd_initial](../tests/gen/ch21/test_gen_comb_file_monitor_queue_mcd_initial.sv) (main observation, new). One output in Postponed for several updates at the same time, elements that are not selected and changes of the selection, replacement of the container, no output after monitoroff and close, and no leak into a file opened later. Clause: 21.3.2, 21.2.3, 21.3.1, 21.3.4.2, 4.4.2.9, 7.10.
- [test_gen_comb_file_monitor_queue_mcd_interface](../tests/gen/ch21/test_gen_comb_file_monitor_queue_mcd_interface.sv) (main observation, new). One output in Postponed for several updates at the same time, elements that are not selected and changes of the selection, replacement of the container, no output after monitoroff and close, and no leak into a file opened later. Clause: 21.3.2, 21.2.3, 21.3.1, 21.3.4.2, 4.4.2.9, 7.10.
- [test_gen_comb_file_monitor_queue_mcd_task](../tests/gen/ch21/test_gen_comb_file_monitor_queue_mcd_task.sv) (main observation, new). One output in Postponed for several updates at the same time, elements that are not selected and changes of the selection, replacement of the container, no output after monitoroff and close, and no leak into a file opened later. Clause: 21.3.2, 21.2.3, 21.3.1, 21.3.4.2, 4.4.2.9, 7.10.
- [test_file_fmonitor_fstrobe](../tests/ch21/test_file_fmonitor_fstrobe.sv) (control, existing test reused). Controls: file monitors of static variables, lifetime of descriptors, and close with reuse. Clause: 21.3.2, 21.2.2, 21.2.3, 21.3.1, 21.3.4.2.
- [test_fclose_cancels_fmonitor_fstrobe](../tests/ch21/test_fclose_cancels_fmonitor_fstrobe.sv) (control, existing test reused). Controls: file monitors of static variables, lifetime of descriptors, and close with reuse. Clause: 21.3.1, 21.3.2, 21.3.4.2.
- [test_file_close_fd](../tests/imported/ch21/test_file_close_fd.sv) (control, existing test reused). Controls: file monitors of static variables, lifetime of descriptors, and close with reuse. Clause: 21.3.1, 21.3.2, 21.3.4.2.
- [test_file_output_initial](../tests/imported/ch21/test_file_output_initial.sv) (control, existing test reused). Controls: file monitors of static variables, lifetime of descriptors, and close with reuse. Clause: 21.3.1, 21.3.2, 21.3.4.2.

- Scope and limits: The selection covers only 9 places of registration, 2 kinds of container and 2 kinds of descriptor. It covers neither all 36 combinations of 3 factors nor every syntax.
- Scope and limits: The effect of close is observed as the absence of output. Removal of internal GC roots and release of physical memory are not checked.
- Scope and limits: Registering and allocating again while a native callback runs belongs to a separate API test range and has not been checked. SV functions with side effects are not simply taken as equivalent to it.

<a id="分離した解釈api範囲"></a>

## Separated interpretations and API scope

- automatic_nba_illegal_control: the illegal code is covered by an existing test. According to 10.4.2 and 13.3.2, an NBA to an automatic variable is not allowed. This is not to be confused with the legal ref static of N01.
- strobe_auto: interpretation on hold. Whether the ban in 13.3.2 on tracing automatic variables includes $strobe has to be checked separately. Rejection by the original front end alone does not show that the code is illegal.
- packed_parent_constant_oob: a legal out-of-range operation; a diagnostic is allowed. Checks the out-of-range read and the ignored write of 11.5.1. A diagnostic alone does not classify the code as illegal.
- fread_real_member: the interpretation of the expected value is on hold. 21.3.4.4 does not determine the byte encoding of a real member in the file. The case is not relabeled as unsupported or illegal, and no positive expected value is made up.
- vcd_recursive_program_interface: the original observation is kept apart from what the standard requires. The original result, in which dumpvars(0,dut) wrote only the modules, is kept. Whether programs and interfaces have to be included like child modules is undecided. Legal regression tests with all variables or with explicit variables were added.
- program_external_variable_reference: avoids what 24.3 forbids. The module makes no hierarchical reference to program variables; dumpvars is called from inside the program. #0 also orders it after the $dumpfile call at the same time.
- continuous_dynamic_element: avoids the reference outside procedures that 6.21 forbids. Uses $size and selects no dynamic element outside procedures. The sensitivity tests inside procedures observe elements and the size.
- native_callback_reentry: a separate API range, not checked. Given the restrictions of the Postponed region in 4.4.2.9 and the evaluation of the monitored arguments, registering again inside an arbitrary native callback is not equivalent to an SV function with side effects. Unregistering, allocating again and keeping GC roots during dispatch remain to be verified with the native API.

<a id="現在の入力に対応する実行証跡"></a>

## Execution evidence for the current inputs

### coverage/combination-results/issue21-20261112-icarus13.json

- Edition: Icarus Verilog version 13.0 (stable) ( v13_0 ).
- Execution timestamp: 2026-11-11T16:54:09.890891+00:00.
- All tests: pass = 11, fail = 0, known = 77, unsupported = 0, stale = 0, not_run = 0.
- E01: some main observations are not met. known = 2.
- E02: some main observations are not met. known = 2.
- E03: all main observations passed. pass = 1.
- E04: some main observations are not met. known = 2.
- E05: some main observations are not met. known = 2.
- E06: all main observations passed. pass = 2.
- N01: some main observations are not met. known = 2.
- N02: some main observations are not met. known = 4.
- N03: some main observations are not met. known = 4.
- N04: some main observations are not met. known = 2.
- A01: some main observations are not met. known = 1.
- A02: some main observations are not met. known = 3.
- A03: some main observations are not met. known = 1.
- A04: some main observations are not met. known = 4.
- S01: some main observations are not met. known = 8.
- S02: some main observations are not met. known = 7.
- F01: some main observations are not met. known = 3.
- F02: all main observations passed. pass = 2.
- H01: some main observations are not met. known = 8.
- U01: some main observations are not met. known = 18.

### coverage/combination-results/issue21-20261112-kirimasim-7de185f7.json

- Edition: kirimasim 0.0.0 (commit 7de185f776a1 ), built with AppleClang 21.0.0.21000401.
- Execution timestamp: 2026-11-11T16:54:09.343030+00:00.
- All tests: pass = 0, fail = 0, known = 0, unsupported = 0, stale = 88, not_run = 0.
- Evidence problem: runner fingerprint differs.
- E01: some main observations are not met. stale = 2.
- E02: some main observations are not met. stale = 2.
- E03: some main observations are not met. stale = 1.
- E04: some main observations are not met. stale = 2.
- E05: some main observations are not met. stale = 2.
- E06: some main observations are not met. stale = 2.
- N01: some main observations are not met. stale = 2.
- N02: some main observations are not met. stale = 4.
- N03: some main observations are not met. stale = 4.
- N04: some main observations are not met. stale = 2.
- A01: some main observations are not met. stale = 1.
- A02: some main observations are not met. stale = 3.
- A03: some main observations are not met. stale = 1.
- A04: some main observations are not met. stale = 4.
- S01: some main observations are not met. stale = 8.
- S02: some main observations are not met. stale = 7.
- F01: some main observations are not met. stale = 3.
- F02: some main observations are not met. stale = 2.
- H01: some main observations are not met. stale = 8.
- U01: some main observations are not met. stale = 18.

### coverage/combination-results/issue21-20261112-verilator5.052-seed1.json

- Edition: Verilator 5.052 2026-09-05 rev vUNKNOWN - built20260905.
- Execution timestamp: 2026-11-11T16:54:16.474122+00:00.
- All tests: pass = 0, fail = 0, known = 0, unsupported = 0, stale = 88, not_run = 0.
- Evidence problem: runner fingerprint differs.
- E01: some main observations are not met. stale = 2.
- E02: some main observations are not met. stale = 2.
- E03: some main observations are not met. stale = 1.
- E04: some main observations are not met. stale = 2.
- E05: some main observations are not met. stale = 2.
- E06: some main observations are not met. stale = 2.
- N01: some main observations are not met. stale = 2.
- N02: some main observations are not met. stale = 4.
- N03: some main observations are not met. stale = 4.
- N04: some main observations are not met. stale = 2.
- A01: some main observations are not met. stale = 1.
- A02: some main observations are not met. stale = 3.
- A03: some main observations are not met. stale = 1.
- A04: some main observations are not met. stale = 4.
- S01: some main observations are not met. stale = 8.
- S02: some main observations are not met. stale = 7.
- F01: some main observations are not met. stale = 3.
- F02: some main observations are not met. stale = 2.
- H01: some main observations are not met. stale = 8.
- U01: some main observations are not met. stale = 18.

### coverage/combination-results/issue21-20261112-verilator5.052-seed73.json

- Edition: Verilator 5.052 2026-09-05 rev vUNKNOWN - built20260905.
- Execution timestamp: 2026-11-11T16:54:22.620520+00:00.
- All tests: pass = 0, fail = 0, known = 0, unsupported = 0, stale = 88, not_run = 0.
- Evidence problem: runner fingerprint differs.
- E01: some main observations are not met. stale = 2.
- E02: some main observations are not met. stale = 2.
- E03: some main observations are not met. stale = 1.
- E04: some main observations are not met. stale = 2.
- E05: some main observations are not met. stale = 2.
- E06: some main observations are not met. stale = 2.
- N01: some main observations are not met. stale = 2.
- N02: some main observations are not met. stale = 4.
- N03: some main observations are not met. stale = 4.
- N04: some main observations are not met. stale = 2.
- A01: some main observations are not met. stale = 1.
- A02: some main observations are not met. stale = 3.
- A03: some main observations are not met. stale = 1.
- A04: some main observations are not met. stale = 4.
- S01: some main observations are not met. stale = 8.
- S02: some main observations are not met. stale = 7.
- F01: some main observations are not met. stale = 3.
- F02: some main observations are not met. stale = 2.
- H01: some main observations are not met. stale = 8.
- U01: some main observations are not met. stale = 18.

### coverage/combination-results/issue21-20261216-kirimasim-1980a56b.json

- Edition: kirimasim 0.6.1 (commit 1980a56b8da3 ), built with AppleClang 21.0.0.21000401.
- Execution timestamp: 2026-12-15T15:34:43.344807+00:00.
- All tests: pass = 0, fail = 0, known = 0, unsupported = 0, stale = 88, not_run = 0.
- Evidence problem: runner fingerprint differs.
- E01: some main observations are not met. stale = 2.
- E02: some main observations are not met. stale = 2.
- E03: some main observations are not met. stale = 1.
- E04: some main observations are not met. stale = 2.
- E05: some main observations are not met. stale = 2.
- E06: some main observations are not met. stale = 2.
- N01: some main observations are not met. stale = 2.
- N02: some main observations are not met. stale = 4.
- N03: some main observations are not met. stale = 4.
- N04: some main observations are not met. stale = 2.
- A01: some main observations are not met. stale = 1.
- A02: some main observations are not met. stale = 3.
- A03: some main observations are not met. stale = 1.
- A04: some main observations are not met. stale = 4.
- S01: some main observations are not met. stale = 8.
- S02: some main observations are not met. stale = 7.
- F01: some main observations are not met. stale = 3.
- F02: some main observations are not met. stale = 2.
- H01: some main observations are not met. stale = 8.
- U01: some main observations are not met. stale = 18.

### coverage/combination-results/issue21-20261218-kirimasim-1980a56b.json

- Edition: kirimasim 0.6.1 (commit 1980a56b8da3 ), built with AppleClang 21.0.0.21000401.
- Execution timestamp: 2026-12-17T16:42:40.449755+00:00.
- All tests: pass = 0, fail = 0, known = 0, unsupported = 0, stale = 88, not_run = 0.
- Evidence problem: runner fingerprint differs.
- E01: some main observations are not met. stale = 2.
- E02: some main observations are not met. stale = 2.
- E03: some main observations are not met. stale = 1.
- E04: some main observations are not met. stale = 2.
- E05: some main observations are not met. stale = 2.
- E06: some main observations are not met. stale = 2.
- N01: some main observations are not met. stale = 2.
- N02: some main observations are not met. stale = 4.
- N03: some main observations are not met. stale = 4.
- N04: some main observations are not met. stale = 2.
- A01: some main observations are not met. stale = 1.
- A02: some main observations are not met. stale = 3.
- A03: some main observations are not met. stale = 1.
- A04: some main observations are not met. stale = 4.
- S01: some main observations are not met. stale = 8.
- S02: some main observations are not met. stale = 7.
- F01: some main observations are not met. stale = 3.
- F02: some main observations are not met. stale = 2.
- H01: some main observations are not met. stale = 8.
- U01: some main observations are not met. stale = 18.

### coverage/combination-results/issue21-20261218-kirimasim-9559fb63.json

- Edition: kirimasim 0.6.2 (commit 9559fb63b20e ), built with AppleClang 21.0.0.21000401.
- Execution timestamp: 2026-12-18T19:18:31.670123+00:00.
- All tests: pass = 0, fail = 0, known = 0, unsupported = 0, stale = 88, not_run = 0.
- Evidence problem: runner fingerprint differs.
- E01: some main observations are not met. stale = 2.
- E02: some main observations are not met. stale = 2.
- E03: some main observations are not met. stale = 1.
- E04: some main observations are not met. stale = 2.
- E05: some main observations are not met. stale = 2.
- E06: some main observations are not met. stale = 2.
- N01: some main observations are not met. stale = 2.
- N02: some main observations are not met. stale = 4.
- N03: some main observations are not met. stale = 4.
- N04: some main observations are not met. stale = 2.
- A01: some main observations are not met. stale = 1.
- A02: some main observations are not met. stale = 3.
- A03: some main observations are not met. stale = 1.
- A04: some main observations are not met. stale = 4.
- S01: some main observations are not met. stale = 8.
- S02: some main observations are not met. stale = 7.
- F01: some main observations are not met. stale = 3.
- F02: some main observations are not met. stale = 2.
- H01: some main observations are not met. stale = 8.
- U01: some main observations are not met. stale = 18.

### coverage/combination-results/issue21-20261230-kirimasim-b6266ce0.json

- Edition: kirimasim 0.7.5 (commit b6266ce0efea ), built with AppleClang 21.0.0.21000503.
- Execution timestamp: 2026-12-29T22:06:20.815769+00:00.
- All tests: pass = 79, fail = 0, known = 0, unsupported = 9, stale = 0, not_run = 0.
- E01: all main observations passed. pass = 2.
- E02: all main observations passed. pass = 2.
- E03: all main observations passed. pass = 1.
- E04: some main observations are not met. unsupported = 2.
- E05: all main observations passed. pass = 2.
- E06: all main observations passed. pass = 2.
- N01: all main observations passed. pass = 2.
- N02: all main observations passed. pass = 4.
- N03: all main observations passed. pass = 4.
- N04: all main observations passed. pass = 2.
- A01: all main observations passed. pass = 1.
- A02: all main observations passed. pass = 3.
- A03: all main observations passed. pass = 1.
- A04: all main observations passed. pass = 4.
- S01: all main observations passed. pass = 8.
- S02: all main observations passed. pass = 7.
- F01: some main observations are not met. unsupported = 3.
- F02: all main observations passed. pass = 2.
- H01: some main observations are not met. pass = 4 , unsupported = 4.
- U01: all main observations passed. pass = 18.

### coverage/combination-results/issue21-icarus-13.json

- Edition: Icarus Verilog version 13.0 (stable) ( v13_0 -dirty).
- Execution timestamp: 2026-10-30T00:40:13.297515+00:00.
- All tests: pass = 0, fail = 0, known = 0, unsupported = 0, stale = 88, not_run = 0.
- Evidence problem: runner fingerprint differs.
- E01: some main observations are not met. stale = 2.
- E02: some main observations are not met. stale = 2.
- E03: some main observations are not met. stale = 1.
- E04: some main observations are not met. stale = 2.
- E05: some main observations are not met. stale = 2.
- E06: some main observations are not met. stale = 2.
- N01: some main observations are not met. stale = 2.
- N02: some main observations are not met. stale = 4.
- N03: some main observations are not met. stale = 4.
- N04: some main observations are not met. stale = 2.
- A01: some main observations are not met. stale = 1.
- A02: some main observations are not met. stale = 3.
- A03: some main observations are not met. stale = 1.
- A04: some main observations are not met. stale = 4.
- S01: some main observations are not met. stale = 8.
- S02: some main observations are not met. stale = 7.
- F01: some main observations are not met. stale = 3.
- F02: some main observations are not met. stale = 2.
- H01: some main observations are not met. stale = 8.
- U01: some main observations are not met. stale = 18.

### coverage/combination-results/issue21-kirimasim-latest.json

- Edition: kirimasim 0.0.0 (commit 1ca363e2c922 ), built with AppleClang 21.0.0.21000334.
- Execution timestamp: 2026-10-30T00:41:13.175003+00:00.
- All tests: pass = 0, fail = 0, known = 0, unsupported = 0, stale = 88, not_run = 0.
- Evidence problem: runner fingerprint differs.
- E01: some main observations are not met. stale = 2.
- E02: some main observations are not met. stale = 2.
- E03: some main observations are not met. stale = 1.
- E04: some main observations are not met. stale = 2.
- E05: some main observations are not met. stale = 2.
- E06: some main observations are not met. stale = 2.
- N01: some main observations are not met. stale = 2.
- N02: some main observations are not met. stale = 4.
- N03: some main observations are not met. stale = 4.
- N04: some main observations are not met. stale = 2.
- A01: some main observations are not met. stale = 1.
- A02: some main observations are not met. stale = 3.
- A03: some main observations are not met. stale = 1.
- A04: some main observations are not met. stale = 4.
- S01: some main observations are not met. stale = 8.
- S02: some main observations are not met. stale = 7.
- F01: some main observations are not met. stale = 3.
- F02: some main observations are not met. stale = 2.
- H01: some main observations are not met. stale = 8.
- U01: some main observations are not met. stale = 18.

### coverage/combination-results/issue21-verilator-5.052-seed1.json

- Edition: Verilator 5.052 2026-09-05 rev vUNKNOWN - built20260905.
- Execution timestamp: 2026-10-30T00:40:20.650747+00:00.
- All tests: pass = 0, fail = 0, known = 0, unsupported = 0, stale = 77, not_run = 11.
- Evidence problem: runner fingerprint differs.
- E01: some main observations are not met. stale = 2.
- E02: some main observations are not met. stale = 2.
- E03: some main observations are not met. stale = 1.
- E04: some main observations are not met. stale = 2.
- E05: some main observations are not met. stale = 2.
- E06: some main observations are not met. stale = 2.
- N01: some main observations are not met. stale = 1 , not_run = 1.
- N02: some main observations are not met. stale = 2 , not_run = 2.
- N03: some main observations are not met. stale = 3 , not_run = 1.
- N04: some main observations are not met. stale = 2.
- A01: some main observations are not met. stale = 1.
- A02: some main observations are not met. stale = 3.
- A03: some main observations are not met. stale = 1.
- A04: some main observations are not met. stale = 4.
- S01: some main observations are not met. stale = 4 , not_run = 4.
- S02: some main observations are not met. stale = 6 , not_run = 1.
- F01: some main observations are not met. stale = 3.
- F02: some main observations are not met. stale = 2.
- H01: some main observations are not met. stale = 8.
- U01: some main observations are not met. stale = 18.

### coverage/combination-results/issue21-verilator-5.052-seed73.json

- Edition: Verilator 5.052 2026-09-05 rev vUNKNOWN - built20260905.
- Execution timestamp: 2026-10-30T00:40:24.278982+00:00.
- All tests: pass = 0, fail = 0, known = 0, unsupported = 0, stale = 77, not_run = 11.
- Evidence problem: runner fingerprint differs.
- E01: some main observations are not met. stale = 2.
- E02: some main observations are not met. stale = 2.
- E03: some main observations are not met. stale = 1.
- E04: some main observations are not met. stale = 2.
- E05: some main observations are not met. stale = 2.
- E06: some main observations are not met. stale = 2.
- N01: some main observations are not met. stale = 1 , not_run = 1.
- N02: some main observations are not met. stale = 2 , not_run = 2.
- N03: some main observations are not met. stale = 3 , not_run = 1.
- N04: some main observations are not met. stale = 2.
- A01: some main observations are not met. stale = 1.
- A02: some main observations are not met. stale = 3.
- A03: some main observations are not met. stale = 1.
- A04: some main observations are not met. stale = 4.
- S01: some main observations are not met. stale = 4 , not_run = 4.
- S02: some main observations are not met. stale = 6 , not_run = 1.
- F01: some main observations are not met. stale = 3.
- F02: some main observations are not met. stale = 2.
- H01: some main observations are not met. stale = 8.
- U01: some main observations are not met. stale = 18.

<a id="再実行と更新"></a>

## Rerun and update

The fingerprints in the ledger are not updated automatically. Check the stimulus, the observations and the basis in the standard again before changing them. `--check` checks that the ledger and the report agree. It does not require that an implementation passes every case.

```sh
python3 tools/combination_gaps.py --list-tests
python3 tools/combination_gaps.py --update
python3 tools/combination_gaps.py --check
```

Pass the output of `--list-tests` to the test arguments of the existing runner, save the new results in `coverage/combination-results/` with `--json`, and then update the report. For kirimasim, check the upstream commit right before the run and build from that version.
