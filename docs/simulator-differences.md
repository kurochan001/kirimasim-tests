<a id="icarus-verilog-130とverilator-5052が標準と異なる場合"></a>

# Where Icarus Verilog 13.0 and Verilator 5.052 differ from the standard

[English](simulator-differences.md) / [日本語](simulator-differences.ja.md)

The expected outputs of the suite follow IEEE 1800-2023 and are checked with Icarus Verilog 13.0 and Verilator 5.052 (see [Where the expected outputs come from](../README.md#where-the-expected-outputs-come-from) in the README). Tests added from 2026-11-14 until the pin moves are checked with Verilator 5.054 instead, and the differences of 5.054 that they show are in [the section on Verilator 5.054](#verilator-5054-interim) and the sections after it. This file lists the places found so far where one of these releases gives another result than the cited clauses require, or accepts a design that the standard makes illegal, with the tests that show it. A few sections record related observations that are not differences of these releases, such as readings of the standard that slang, and kirimasim and Lyra with it, take (2026-11-08 and 2026-11-09), a regression of slang that kirimasim shows (2026-11-08) and runs of the development versions (2026-11-12); each of them says so. The tests whose expected output follows one of two readings of the standard are listed in [the tests with contested readings](interpretation-splits.en.md).

Constructs that a release does not support at all, where it stops with an error, a "sorry" or "unsupported" message, are not listed: they show as known differences that do not compile. Verilator's lack of x, z and strengths, as a two-state simulator, is not listed either. Nor is an illegal design that a release rejects only because it does not support a construct in it: when that error falls on the line the test names, the runner counts it, and the comment of the test says why `:oracle:` does not list the release.

None of these has been reported to the projects. Before reporting one, check it with the current development version: the [nightly report](https://github.com/kurochan001/kirimasim-tests/tree/results#readme) runs the latest `master` of both, and [the listed differences on master](https://github.com/kurochan001/kirimasim-tests/blob/results/differences-on-master.md) gives, for each test named here, whether that run still differs or now matches, with the version and the time of the run. A match there does not change this file: a person checks it, then updates the item.

When a new test finds such a place, add it here, and say it in the comment of the test as well. The [interaction guide](interaction-verification.en.md) gives the source clauses, independent checks and retained unsupported cases for the 2026-10-30 compound-shift and membership additions. Its [saved-run summary](interaction-verification.en.md#保存実行の概要) separates those runs from CI and Nightly; a fixed-release observation is not a claim about a later development build.

## Icarus Verilog 13.0

<a id="結果"></a>

### Results

| Clause | What Icarus Verilog 13.0 does | Tests |
| --- | --- | --- |
| 6.19.5.3, 6.19.5.4, 6.8 | At a zero step, navigation can retain a nonmember input. The enum base type's default is required for an invalid receiver. | `gen/ch6/test_gen_enum_nav_17_bit_invalid_zero`, `gen/ch6/test_gen_enum_nav_17_logic_invalid_zero` |
| 6.19.5.6 | It reports empty names for the first and last members of the sparse signed 33-bit enum with a bit base type. | `gen/ch6/test_gen_enum_nav_33_bit_first_many` |
| 21.3.4.2 | A packed-destination line read reports fewer bytes when the binary file contains zero within the line. The bytes `41 00 0a` give a count of one instead of three. A byte read from the same file confirms the embedded zero. | `gen/ch21/test_gen_fgets_window_24_blank_lf_start` |
| 7.10.1 | In the one-element queue fixture with a Z in a slice bound, `vvp` aborts on a thread-context assertion after successful compilation. The expected slice is empty. | `gen/ch7/test_gen_queue_slice_1_copy_unknown` |
| 6.12.1 | Converting −0.25 into a signed 65-bit packed value sets bit 64 and the result compares unequal to zero. Rounding to the nearest integer gives zero. A signed 64-bit `longint` conversion of the same input gives zero. | `gen/ch6/test_gen_real_round_zero_neg_assign` |
| 6.12.1 | Converting a 129-bit signed vector with a known negative sign and scattered X bits to `real` yields negative zero for the first input. Clearing the X bits individually gives a nonzero negative value, as confirmed by the zero-substitution control. | `gen/ch6/test_gen_integral_real_129_signed_x_data_assign` |
| 11.4.10, 6.11.2 | For six selected compound shifts into packed bit storage with an X/Z count, the original vector remains. The shift result must be unknown, then convert to zero on storage into bit. | the six compound-shift cases with bit destinations and X/Z counts in [cross26-icarus-13.json](../coverage/interaction-results/cross26-icarus-13.json), including [the 129-bit scalar case](../tests/gen/ch11/test_gen_cross_compound_shift_w129_b_u_scalar_shl_z_c8_known.sv) |
| 11.4.1, 11.4.10 | Arithmetic right shift by 65 of a signed 65-bit logic array element with a Z sign bit gives zero instead of repeating Z. This extends the earlier indexed-int compound-assignment observation below. | [test_gen_cross_compound_shift_w65_l_s_element_ashr_width_c65_z](../tests/gen/ch11/test_gen_cross_compound_shift_w65_l_s_element_ashr_width_c65_z.sv) |
| 20.9 | `$countones` of concatenation/replication arguments whose width is not a multiple of 32 bits differs across reruns or hosts: nine selected cases vary in six local runs, and twelve more differ on Ubuntu 24.04 (argument widths 2, 33 and 34). None of these 21 receives an Icarus oracle. On 2026-11-12, 2,250 runs on Icarus Verilog 13.0 on macOS arm64 showed no varying output: 20 runs of each of the 60 cases, and 50 more of each of the 21 cases with a varied environment size and output file name. The earlier saved log from Ubuntu shows the `ones=` value differing. See the [qualification evidence](../coverage/interaction-qualification/README.en.md). In the [metamorphic checks](metamorphic.en.md) of 2026-11-21 three to eight cases also varied on macOS arm64 when run again, and twelve runs of `test_gen_cross_query_w129_l_prefix_x_low_zero` gave `ones=` 2, 8 and 9 (the standard gives 2). | the 21 `gen/ch20/test_gen_cross_query_*` cases identified by `icarus_unstable` in `generators/interaction_query.py` |
| 23.3.3.8, 10.7 | With the suite runner's `-ginterconnect` option, it zero-pads a signed parent value connected to a wider input port. The source must sign-extend. The same cases match without `-ginterconnect`. | `gen/ch23/test_gen_cross_port_w32_i_s_w_k_l_n_a`, `gen/ch23/test_gen_cross_port_w33_i_s_w_x_b_p_n` |
| 11.4.11 | With an x or z condition, `?:` gives z where both operands have z in the same bit; Table 11-20 gives x. | `gen/ch11/test_gen_xz_cond_07`, `_08`; `gen/ch11/test_gen_cross_cond_w129_ss_x_same_xz_w_l`, `gen/ch11/test_gen_cross_cond_w65_uu_z_same_xz_n_l` |
| 28.12.1, 28.12.4 | On wand, wor, triand and trior nets it ignores the strengths of the drivers: it combines their values with the logic function and gives the result strong strength. The stronger driver has to win, and only drivers of equal strength are combined, at that strength. | the 29 `gen/ch28/test_gen_strength_{wand,wor,triand,trior}_*` tests with `:oracle: spec` |
| 30.4.4.1, 32.4.1 | It treats the condition of a state-dependent path as false when it is x or z; it has to be treated as true, also for the COND entry of an SDF file. | `ch30/test_specify_condition_unknown_true`, `ch32/test_sdf_cond_unknown_true` |
| 28.14 | rcmos passes a strong drive as strong; it has to reduce it to pull, as rtran and rtranif do. | `ch28/test_rcmos_reduction` |
| 29.7 | The delay of a sequential UDP instance also delays its initial value, which shows x until then. | `ch29/test_udp_initial_value_not_delayed` |
| 24.3 | When a program's initial procedures end, the threads they forked go on running; they have to end with the program. | `ch24/test_program_end_kills_descendants` |
| 24.3 | When the initial procedures of every program have ended, the run goes on to later events of the modules, such as a display at time 50; the implicit `$finish` has to end it. | the `gen/ch24/test_gen_cross_progmod_{top_inst,child_inst,implicit_top}_*` cases |
| 24.5, 24.3.1 | A program's thread, and a module task it calls, run in the Active region with the module's processes instead of in the Reactive region: the call sees a variable before the nonblocking update of its time step, and runs before the module's own processes of the time step it resumes in. | `ch24/test_program_calls_module_task` |
| 24.3.1 | A program's process sees the values from before the nonblocking updates of its time step (Verilator 5.052 too). | `ch24/test_program_reactive_sees_nba`, `ch24/test_program_stimulus_after_clock_edge` |
| 10.6.1, 4.9.2 | `assign` (procedural continuous) evaluates its right-hand side once, so the variable does not follow later changes (it warns about this; Verilator 5.052 does the same). | `ch4/test_sched_procedural_assign_deassign` |
| 11.5.2, 7.4.5 | Reading a 2-state memory at an invalid address gives x instead of the default value 0. | `ch11/test_memory_invalid_address_2state` |
| 22.5.3 | It does not know `` `undefineall `` and treats it as an empty macro, so the macros stay defined. | `ch22/test_undefineall` |
| 32.5 | It applies INCREMENT delays of an SDF file as absolute ones. | `ch32/test_sdf_increment_absolute` |
| 32.3 | It ignores the TIMESCALE of the DELAYFILE and reads delay values in the time unit of the design. | `ch32/test_sdf_timescale` |
| 32.4.1 | It leaves module paths with COND entries at their specify delays. | `ch32/test_sdf_cond_iopath` |
| 32.4.3 | It does not read the LABEL section of an SDF file. | `ch32/test_sdf_label_specparam` |
| 32.9 | It uses only the first two arguments of `$sdf_annotate`, and rejects an empty module instance argument. | `ch32/test_sdf_mtm_spec`, `ch32/test_sdf_scale_factors` |
| 33 | It skips config declarations without an error, so the design is not configured. | `ch33/test_config_cell_use`, `ch33/test_config_cell_with_library`, `ch33/test_config_binding_nested`, `ch33/test_config_defparam_precedence`, `ch33/test_config_design_top`, `ch33/test_config_design_two_tops`, `ch33/test_config_instance_deep_path`, `ch33/test_config_instance_over_cell`, `ch33/test_config_instance_use`, `ch33/test_config_library_binding_format` |
| 31 | It skips timing checks such as `$setup`, `$timeskew` and `$fullskew` without an error, so their notifiers never change. | `ch31/test_timing_timeskew_flags`, `ch31/test_timing_timeskew_remain_active`, `ch31/test_timing_fullskew_event_based`, `ch31/test_timing_notifier_x_and_z` and the other tests of chapter 31 with `:oracle: spec`, `ch32/test_sdf_recrem_limits`, `ch32/test_sdf_timing_check_limits`, `ch32/test_sdf_separate_setup_hold`, `ch32/test_sdf_width_period_limits` |
| 36.10.1, 38.36.2 | `vpi_chk_error` reports no error after `vpi_register_cb` refuses a callback that the standard makes an error, and a cbAtStartOfSimTime with delay 0 makes it stop on an internal assertion. | `ch36/test_vpi_chk_error_callbacks`, `ch36/test_vpi_chk_error_status` |
| 37.42 | It evaluates an argument of a user-defined system task that the application never reads; such an argument must not be evaluated. | `ch36/test_vpi_systf_argument_on_demand` |
| 38.34 | `vpi_put_value` keeps every scheduled event in all three delay modes; inertial delay has to cancel the pending ones. | `ch38/test_vpi_put_value_delay_modes` |
| 38.36.1 | A value change callback on a named event gets a value structure. | `ch38/test_vpi_value_change_event` |
| 36.8.1 | User-defined system functions need their return types at compile time (in a `.sft` file): without one, it takes a call in procedural code as a 32-bit result, does not compile a call in a continuous assignment, and stops at the first real result. | `ch36/test_vpi_systf_function_types`, `ch36/test_vpi_systf_function_in_continuous_assign` |
| 9.6.1, 9.6.3 | It stops with an internal assertion. | `ch9/test_wait_fork_disable_fork` |
| 7.10.2.4, 7.10.2.5, 7.4.5 | `pop_front()` and `pop_back()` on an empty queue of int give x, and an int variable then holds x; Table 7-1 gives 0. Empty queues of packed bit elements also return x instead of 0. | `ch7/test_queue_method_edges`; `gen/ch7/test_gen_cross_queue_w129_b_s_c2_n0_pop_back_z`, `gen/ch7/test_gen_cross_queue_w1_b_u_c3_n0_pop_back_known`, `gen/ch7/test_gen_cross_queue_w65_b_u_c3_n0_pop_front_z` |
| 7.10.2.2, 7.10.2.6, 7.10.2.7, 6.11.2 | Seven selected pushes/inserts of a wider argument into a queue of packed logic elements stop on a runtime assertion (`value.size() == wid`) after compilation succeeds. The argument must convert to the element type before storage. | the seven assertion cases described in the [interaction guide](interaction-verification.en.md), including `gen/ch7/test_gen_cross_queue_w129_l_s_c2_n0_insert_known` |
| 20.17.2 | `$stacktrace` called as a function makes the compiler stop on an internal assertion. | `ch20/test_stacktrace_function` |
| 37.3.5 | `vpi_put_value` on a system task argument whose index has a side effect stops on an internal assertion instead of reporting an error. | `ch37/test_vpi_put_value_side_effect` |
| 30.7.4.2 | A showcancelled declaration has no effect: a negative pulse leaves the output unchanged instead of showing x. | `ch30/test_negative_pulse_cancelled` |
| 29.3.2 | A combinational UDP that declares its output reg makes it stop on an internal assertion instead of reporting the error. | `ch29/test_illegal_udp_combinational_reg` |
| 6.21, 7.5 | A continuous assignment to an element of a dynamic array makes it stop on an internal assertion instead of reporting the error. | `ch6/test_illegal_dynamic_array_element_continuous` |
| 13.4.4 | It rejects a function whose fork-join_none spawns a process with a delay, as if the function had the delay; the spawned process may hold any statement of a task. | `ch4/test_sched_fork_join_none_in_function` |
| 20.10.1 | It rejects a constant function call in an argument of an elaboration-time severity task as not constant. The test still lists `iverilog@13.0`, since Icarus Verilog also rejects the variable argument that it marks. | `ch20/test_illegal_elaboration_severity_nonconstant_argument` |
| 9.6.3 | disable fork in a task does not end the processes that the calling process spawned before the call. | `ch4/test_sched_disable_fork_in_called_task` |
| 21.2.1.3 | `%h` of an expression, such as a function call, whose top digit has fewer than four bits, all x, prints X instead of x; a variable with the same value prints x. | `gen/ch13/test_gen_wide_subroutine_w65_4state` |
| 7.4.5, 11.5.1 | A write to a part-select of an element of a packed array through a variable index, such as `m[i][7:0] = v`, is rejected ("Array index expressions must be constant here") and makes it stop on an internal assertion. | the 7 `gen/ch7/test_gen_wide_select_*_2state` tests |
| 20.9 | `$countbits` stops the run on an internal assertion (exit code 134), after the checks of `$countones`. | `ch20/test_countones_bits` |
| 6.16.12, 6.16.9 | `hextoa` of a negative int writes a minus sign and the digits of the magnitude (`-21524111` for 32'hDEADBEEF). As the inverse of `atohex`, which reads no sign, it has to write the hexadecimal digits of the value. | `ch6/test_string_hextoa` |
| 21.2.1.2 | A field width on `%h` pads with spaces (`[  ab]` for `%4h` of 8'hab); outside decimal, leading zeros are always displayed. | `ch21/test_display_format` |
| 16.3 | The pass statement of an immediate cover statement does not run when its expression is true (Verilator 5.052 does the same). | `ch16/test_assert_immed_2` |
| 30.7.1 | It ignores `PATHPULSE$`: a pulse on a module path that is narrower than the path delay is rejected, also when the reject and error limits of `PATHPULSE$` make it pass or turn it into x. | `ch30/test_specify_pulse_filtering`, `ch30/test_specify_pulsestyle_ondetect` |
| 36.3.2 | A VPI application registered as `$signed` or `$unsigned` does not replace the built-in function, whose result keeps the width of its argument instead of the width that the sizetf routine gives. | `ch36/test_vpi_systf_override_signed_width` |
| 37.3.5 | `vpi_get_value` on a system task argument with side effects, such as a function call or `k++`, gives the value from the call of the task each time instead of evaluating the argument again with its side effects. | `ch37/test_vpi_get_value_side_effects` |
| 37.20 | The vpiMemory and vpiMemoryWord relations give objects of the types vpiMemory and vpiMemoryWord instead of vpiRegArray and vpiReg, and the vpiIndex of a word counts from 0 instead of being its index in the range of the array. | `ch37/test_vpi_memory_word_objects` |
| 38.3 | `vpi_compare_objects` gives 0 for an argument that selects an element or a bit with a variable index, such as `mem[j]`, and the element or bit that the index selects. | `ch38/test_vpi_compare_objects_variable_select` |
| 38.22 | `vpi_handle_multi(vpiInterModPath, ...)` with ports at different levels of the hierarchy reports that it cannot insert the path and returns NULL. | `ch38/test_vpi_intermod_path_levels` |
| 38.4, 20.2 | The `$stop` that `vpi_control(vpiStop, 0)` runs prints a report with the simulation time, although the diagnostic level 0 prints nothing (Table 20-1). | `ch38/test_38_extra_control_stop` |

<a id="受け入れる違法デザイン"></a>

### Illegal designs that it accepts

| Clause | Design | Tests |
| --- | --- | --- |
| 10.6.1 | A procedural assign statement to a part-select of a variable | `ch10/test_sched_procedural_assign_part_select` |
| 9.2.2.2 to 9.2.2.4 | A variable of always_ff, always_comb or always_latch written by another process, also through a function | `ch9/test_illegal_always_ff_other_writer`, `ch9/test_illegal_always_comb_other_writer`, `ch9/test_illegal_always_latch_other_writer`, `ch9/test_illegal_always_ff_written_via_function` |
| 6.5 | An input port declared as a variable and assigned by its module | `ch6/test_illegal_input_port_variable_assigned` |
| 25.5 | A modport that names a signal its interface does not declare | `ch25/test_illegal_modport_undeclared_name` |
| 8.10 | A static method that reads a non-static property | `ch8/test_illegal_static_method_uses_property` |
| 13.4 | fork-join or fork-join_any in a function | `ch13/test_illegal_function_fork_join`, `ch13/test_illegal_function_fork_join_any` |
| 6.20.5 | A parameter whose value uses a specify parameter | `ch6/test_illegal_parameter_from_specparam` |
| 33.4.1.2, 33.4.1.4, 33.4.2 | Two default liblist clauses, a cell clause with a library and a liblist, and an instance clause that names an instance inside the hierarchy of another config (it skips config declarations) | `ch33/test_illegal_config_two_default_liblists`, `ch33/test_illegal_config_cell_library_liblist`, `ch33/test_illegal_config_instance_inside_other_config` |
| 6.7.1 | A net type keyword followed directly by `reg` (`wire reg`) | `ch6/test_illegal_net_type_then_reg` |
| 23.10.4.2 | A defparam whose hierarchical name resolves to another parameter once the generate blocks are elaborated | `ch23/test_illegal_defparam_early_resolution` |
| 30.7.4.2 | A showcancelled declaration that names a path output after a module path to it | `ch30/test_illegal_showcancelled_after_path` |
| 24.3, 24.5 | A module that reads a variable of a program, and one that calls a task of a program | `ch24/test_illegal_program_signal_from_module`, `ch24/test_illegal_module_calls_program_task` |
| 3.13 | A primitive with the name of a program, and a module with the name of a primitive | `ch3/test_illegal_definition_name_program_reused_by_primitive`, `ch3/test_illegal_definition_name_primitive_reused_by_module` |
| 12.8 | break inside a fork-join block that ends a loop around the block | `ch12/test_illegal_break_in_fork_to_outer_loop` |
| 29.3.4, 29.6 | A UDP table with two entries that give different outputs for the same inputs, and an entry with transitions on two inputs | `ch29/test_illegal_udp_conflicting_entries`, `ch29/test_illegal_udp_two_transitions_in_entry` |
| 31.4.4, 31.4.5, 31.4.6 | `$width` and `$period` whose reference event has no edge, and `$nochange` with an edge-control specifier (it skips timing checks) | `ch31/test_illegal_width_reference_not_edge`, `ch31/test_illegal_period_reference_not_edge`, `ch31/test_illegal_nochange_edge_control` |

It also rejects some illegal designs for another reason than their error: it does not support ref ports or output arguments of functions, and it does not parse the modport in an interface port of a module.

## Verilator 5.052

<a id="配列リダクション制約の追加確認2026-11-02"></a>

### Additional array-reduction constraint checks (2026-11-02)

All 13 new clause 18.5.7.2/7.12.3 cases have original-output differences in both fixed Verilator 5.052 seeds.
The 8 fixed-array cases do not retain the narrow result on assignment to a wide observation variable; the 5 dynamic cases differ in status or output including diagnostics.
[Seed 1](../coverage/interaction-results/cross65-randreduce-verilator5052-seed1.json) and
[seed 73](../coverage/interaction-results/cross65-randreduce-verilator5052-seed73.json) save versions and input hashes.
Original expectations and spec oracles are retained. Fixed-array auxiliary controls add an element-type cast only to the observation assignment and remain separate.
See [design and auxiliary-control limits](interaction-verification.en.md#array-reduction-constraints-and-retention).


<a id="連想配列問い合わせの追加確認2026-11-02"></a>

### Additional associative-query checks (2026-11-02)

All 18 new clause 20.7 associative-query cases have output differences in both fixed Verilator 5.052 seeds.
For the initial empty array, `$right` returns zero and `$increment` one, instead of the index type's maximum and minus one.
[Seed 1](../coverage/interaction-results/cross64-assocquery-verilator5052-seed1.json) and
[seed 73](../coverage/interaction-results/cross64-assocquery-verilator5052-seed73.json) save the actual version and input hashes.
No fixed oracle is registered; the legal positive cases and standard-derived expectations are retained.
See [model design](interaction-verification.en.md#associative-array-domains-and-allocation) for fixed Icarus build rejection,
independent calculations and the limits of Python specification-model mutation checks.


<a id="結果-1"></a>

### Results

| Clause | What Verilator 5.052 does | Tests |
| --- | --- | --- |
| 35.6.1, 35.6.1.1, 35.6.2 | Four legal 65-bit array-element output/inout actuals for an imported int formal stop on an internal resizing error at build time at both seeds. Standard coercion and copyback expectations are retained, without a fixed oracle. | `gen/ch35/test_gen_cross_dpi_nba_*_65_*`; [scope and both saved seeds](interaction-verification.en.md#dpi-copyback-and-nba-capture) |
| 13.5.1, 13.5.2 | A 129-bit bit-vector queue element passed as ref, and a 65-bit bit-vector dynamic-array element passed as const ref, still show their entry value after the caller changes the original element. Both seeds differ; ref and const ref must observe the caller's update. | `gen/ch13/test_gen_cross_bind_w129_b_known_ref_queue_same`, `gen/ch13/test_gen_cross_bind_w65_b_known_const_ref_dynamic_next` |
| 13.5.2 | Rejects equivalently typed logic-vector elements as const ref actuals: a 33-bit queue element and a 64-bit fixed-array element give a ref-argument type diagnostic at both seeds. Array elements with an equivalent type are legal actuals. | `gen/ch13/test_gen_cross_bind_w33_l_known_const_ref_queue_invalid`, `gen/ch13/test_gen_cross_bind_w64_l_known_const_ref_fixed_same`; [model and saved runs](interaction-verification.en.md#引数の結合と呼出し後の添字変更) |
| 14.16, 4.4.2 | For a clocking output with a nonzero output skew, an Active observation at the future drive time already sees the new value. The drive must update in Re-NBA, after that Active observation; a Postponed observation sees the new value. Both fixed seeds differ at time 8. | `ch14/test_clocking_default_skew`; [review and saved runs](issues-40-44-review-20261031.en.md) |
| 8.16, 8.26.5 | `$cast` of a class or interface class handle variable holding null to a subclass succeeds and assigns null. The variable holds no object and is not the literal null, so the cast must fail and keep the destination. Both fixed seeds differ. | `ch8/test_dynamic_cast`, `ch8/test_interface_class_null_handle_cast`; [review and saved runs](issues-45-47-review-20261107.en.md) |
| 11.4.1, 11.5.1 | Two compound shifts into variable packed part-selects evaluate the index function twice, changing its next index and unselected bits. The left index must be evaluated once. Both seeds show two calls instead of one; [full outputs and a fault control](../coverage/interaction-qualification/20261030-compound-shift.json) are saved. | [33-bit signed-parent case](../tests/gen/ch11/test_gen_cross_compound_shift_w33_l_s_part_ashr_last_c8_known.sv), [129-bit case](../tests/gen/ch11/test_gen_cross_compound_shift_w129_b_u_part_shr_width_c8_known.sv) |
| 11.4.13, 11.4.6, 11.8.2 | A 128-bit signed all-ones needle returns 1 against an explicit list of 129-bit unsigned all-ones/one members. The common unsigned comparison must zero-extend the needle, yielding 0. The last input phase differs at both seeds. A 2-bit signed `11` is also sign-extended against a 3-bit unsigned element `111`, both listed and in an array set (1 where 0 is right). | [test_gen_cross_inside_w129_n_su_b_list_n3_known](../tests/gen/ch11/test_gen_cross_inside_w129_n_su_b_list_n3_known.sv), [test_inside_array_set_mixed_sign_width](../tests/ch11/test_inside_array_set_mixed_sign_width.sv) |
| 11.4.13, 11.8.1, 11.8.2 | When the set of inside is an unpacked array of 2-bit signed elements, a 3-bit unsigned needle `111` is found in `{11}` and in `{01, 11}`, although the same elements listed one by one give the right 0 (the element is zero-extended to `011`). Both seeds give the same output; the [full outputs](../coverage/interaction-qualification/20261030-inside-fc4cc356.json) are saved. | [test_inside_array_set_mixed_sign_width](../tests/ch11/test_inside_array_set_mixed_sign_width.sv) |
| 11.4.13, 11.8.1, 11.8.2 | A range whose high bound is `$` gives 0 although the needle meets its low bound: a 2-bit unsigned `01` or `11` is not found in `[lo:$]` with a 1-bit `lo` of 1 or in `[1'b1:$]`, and an 8-bit unsigned `5` or `200` is not found in `[lo:$]` with a variable `lo` of 3 (the constant `[3:$]` gives the right 1). The `$` side holds for every value of the needle's type. A signed 8-bit needle of -5 is found in `[$:hi]` with an 8-bit unsigned `hi` of 10, where the unsigned comparison 251 \<= 10 gives 0, while a 128-bit signed needle is never found in `[$:hi]` with a 129-bit unsigned `hi` whose bits are all ones but the last, where the zero-extended needle is always within the range. The relational operators written out with the same bounds give the right results. Both seeds give the same output; the [probe and its outputs](../coverage/interaction-qualification/20261030-range.json) are saved. | [test_gen_cross_range_w1_w_uu_b_high_open_known_s](../tests/gen/ch11/test_gen_cross_range_w1_w_uu_b_high_open_known_s.sv), [test_gen_cross_range_w129_n_su_b_low_open_known_s](../tests/gen/ch11/test_gen_cross_range_w129_n_su_b_low_open_known_s.sv) |
| 12.5.4, 12.5 | A plain case inside whose first item matches still calls the counting function of its third item (`probe=1` where 0 is right), the behavior that `ch12/test_case_inside_evaluation_order_by_qualifier` records for item evaluation after a match. Both seeds give the same output. | [test_gen_cross_caseinside_w1_s_uu_b_list_known_pc](../tests/gen/ch12/test_gen_cross_caseinside_w1_s_uu_b_list_known_pc.sv) |
| 11.5.1 | Some out-of-range variable selects of ascending bit vectors fail the required zero-read/ignored-write behavior. Both fixed seeds differ; a negative range or a non-word-sized vector exposes the boundary. | `gen/ch11/test_gen_cross_index_w129_z_a_b_u_before_known`, `gen/ch11/test_gen_cross_index_w64_n_a_b_u_after_known`, `gen/ch11/test_gen_cross_index_w65_n_a_b_s_before_known` |
| 7.10.5 | Full bounded-queue push/write operations give the correct contents but no required overflow warning. A full three-element bit queue also grows to four elements on insert. | `gen/ch7/test_gen_cross_queue_w1_b_u_c2_n2_push_front_known`, `gen/ch7/test_gen_cross_queue_w1_b_u_c3_n3_write_end_known`, `gen/ch7/test_gen_cross_queue_w65_b_s_c2_n2_push_back_known`; `gen/ch7/test_gen_cross_queue_w1_b_u_c3_n3_insert_known` |
| 7.12.3, 6.24.1, 11.8.2 | Some array-reduction results, extensions or expression widths differ. An unsigned one-bit dynamic-array sum of three ones extends to `11` instead of `01`; a 32-bit product with a 33-bit with-expression also differs when assigned wide. Seven observed output differences are listed in the [interaction guide](interaction-verification.en.md). | `gen/ch7/test_gen_cross_method_w1_b_u_d_sum_plain_known`, `gen/ch7/test_gen_cross_method_w32_l_u_f_product_widen_known` and five other cases listed in the guide |
| 11.4.14.3 | A left-stream unpack of 33 bits with slice size 4 gives the pack permutation, rather than its inverse. The partial block makes these permutations different; both fixed seeds give the same difference. | `gen/ch11/test_gen_cross_stream_w33_l_s4_p_unpack_b_k` |
| 16.12.11, 16.16.1 | An assert property of `always a` outside a procedure fails once at the tick where `a` is sampled false. An evaluation attempt begins at every tick, so the attempts begun at the three ticks up to that one each have to fail there (three failures at 25). Both seeds give the same output. | `ch16/test_ch16_sim_prop_inherited_always` |
| 20.10 | `$error` stops the run; it has to report the error and go on. The runner passes `+verilator+error+limit+1000000`, with which it goes on. | `ch20/test_error_does_not_end_run` (without that option) |
| 20.10, 9.2.3 | When `$fatal` ends the run, the final procedures do not run. | `ch20/test_fatal_runs_final_procedures` |
| 4.4.2.3, 21.2.2, 21.2.3 | At time 0, `$strobe` and `$monitor` show the values from before a write made after `#0` or by a nonblocking assignment; `$monitor` also misses changes of variables of an interface instance. | the 45 `gen/ch4/test_gen_sched_*_{strobe,monitor}_*` tests it does not match, `ch4/test_sched_strobe_after_zero_delays_and_nba`, `ch4/test_sched_monitor_once_per_time_step` |
| 4.9.1, 4.4.2.3 | After a second `#0`, it still shows the old value of a continuous assignment. | `ch4/test_sched_contassign_zero_delay` |
| 9.2.2.2.2 | `always @*` runs at time 0 and wakes for a change of a variable that it only reads in a called function. | `ch9/test_always_comb_vs_always_star` |
| 9.4.2 | Event controls wake once at time 0 although nothing changed. | `ch9/test_event_nested_struct_member`, `ch12/test_foreach_index_shadows_outer`, `ch16/test_deferred_assertion_disable_inner_scope` |
| 11.4.4 | A relational operator whose operand has an x or z bit gives 1 or 0 from the known bits instead of x: `4'b1x00 > 4'b0001` gives 1 and `4'b001z <= 4'b1111` gives 1. | `ch11/test_relational_equality_wildcard_one_bit_results_extension` |
| 24.3.1 | A program's process sees the values from before the nonblocking updates of its time step (as Icarus Verilog 13.0). | `ch24/test_program_reactive_sees_nba`, `ch24/test_program_stimulus_after_clock_edge` |
| 24.7 | `$exit` called from a process of a module ends the simulation; it has to be ignored. | `ch24/test_exit_outside_program_ignored` |
| 24.7 | `$exit` called in a task of a program returns from the task, and the initial procedure goes on; it has to end every initial procedure of the program. | `ch24/test_program_exit_in_task` |
| 24.7 | `$exit` called in a forked thread of a program ends the whole simulation; it has to end only the initial procedures of that program. | `ch24/test_program_exit_from_fork` |
| 16.4, 16.4.2, 16.4.4 | It runs the action block of an observed deferred assertion at once, where the assertion is, instead of in the Reactive region, so a const ref argument reads the value from before the nonblocking update, and neither a flush point nor a disable statement can cancel the report. | `ch4/test_sched_deferred_action_arguments`, `ch16/test_deferred_assertion_forked_processes`, `ch16/test_deferred_assertion_disable_inner_scope` |
| 15.5.1 | A process waiting for an event triggered with `->>` does not wake. Both fixed seeds also leave the raw event counter at zero in the event-OR/iff named and mixed-source cases. | `ch4/test_sched_nonblocking_event_trigger`, `gen/ch9/test_gen_cross_iff_or_named_change_first_known_nba`, `gen/ch9/test_gen_cross_iff_comma_mixed_negedge_both_known_nba` |
| 26.3 | An explicit import of a name does not take precedence over a wildcard import that provides the same name from another package; the explicit import has to win. | `ch26/test_package_explicit_import_hides_wildcard` |
| 8.11, 6.23 | It rejects type(this) in a static method ("Cannot use 'this' in a static method"); type(this) names the type of the enclosing class anywhere in it. | `ch8/test_type_this` |
| 10.6.1, 4.9.2 | `assign` (procedural continuous) does not follow later changes of its right-hand side (as Icarus Verilog 13.0). | `ch4/test_sched_procedural_assign_deassign` |
| 10.9, 10.9.1 | Verilator 5.052 and 5.054 print `a: 7 7 7` for `'{default: '{default: 7}}`. The inner pattern has no type of its own, so the outer default reaches each `int`. Each bit takes the low bit of 7, giving `a: -1 -1 -1`. | [`ch10/test_nested_default_assignment_pattern`](../tests/ch10/test_nested_default_assignment_pattern.sv) |
| 11.5.2, 7.4.5 | An invalid address of a memory loses its upper bits, so another element is read and written. | `ch11/test_memory_invalid_address_2state` |
| 29.7, 29.8 | A sequential UDP instance with a delay changes its output before the delay has passed; with two delays it changes at the clock edge and uses neither. | `ch29/test_udp_initial_value_not_delayed`, `ch29/test_udp_instance_rise_fall_delay` |
| 14.16 | A synchronous drive of a clocking output on a net, here a 0 against a weak 1 and on a wand net, does not reach the net. | `ch14/test_clocking_output_net_driver` |
| 33.4.1.1, 33.5.4 | With a config whose design statement names two cells, it also makes another uninstantiated module a top-level module. | `ch33/test_config_design_two_tops` |
| 30 | It ignores the module path delays of specify blocks without an error, so outputs change without them. | the tests of chapter 30 with `iverilog@13.0` in `:oracle:`, such as `ch30/test_specify_path_rise_fall` |
| 31 | It skips timing checks without an error, so their notifiers never change. | the tests of chapter 31 with `:oracle: spec`, such as `ch31/test_timing_recrem_windows`, and `ch32/test_sdf_recrem_limits`, `ch32/test_sdf_timing_check_limits`, `ch32/test_sdf_separate_setup_hold`, `ch32/test_sdf_width_period_limits` |
| 20.4.2 | `$printtimescale` prints the name of the design element without parentheses. | `ch20/test_printtimescale_other_module`, `ch3/test_timeunit_with_precision` |
| 21.2.3 | `$monitoron` prints nothing. | `ch21/test_monitor_end_of_step` |
| 21.3.7 | `$ferror` puts "Undefined error: 0" in its string when there is no error. | `ch21/test_file_fflush_ferror` |
| 21.3.5 | After `$fseek` from the end of a file, it reads EOF and reports the wrong position. | `ch21/test_file_seek_tell_rewind` |
| 35.5.6, H.7.4 | shortreal arguments and results of imported functions are wrong (0.0). | `ch35/test_dpi_shortreal` |
| 18.5.12 | A guard of a constraint does not keep a null handle from being dereferenced. | `ch18/test_constraint_guard_null` |
| 18.6.3 | When randomization fails, it still calls post_randomize and changes the variables passed to `std::randomize`. | `ch18/test_randomize_failure_keeps_values` |
| 8.26.5 | A cast from one interface class handle to another fails. | `ch8/test_interface_class_cast` |
| 19.5, 19.5.7 | Values of a bin that do not survive the cast to the type of the coverpoint are not left out, and a sampled value is compared with the bins without being converted to the type of the coverpoint. | `ch19/test_cg_bins_value_resolution`, `ch19/test_cg_coverpoint_type_resolution` |
| 19.5.1 | A fixed number of bins is ignored, one bin per value is made. | `ch19/test_cg_fixed_count_bins` |
| 19.5.3 | An enum coverpoint gets the wrong number of automatic bins. | `ch19/test_cg_enum_auto_bins` |
| 19.5.5, 19.5.6 | Ignored and illegal values stay in the bins, also in automatic bins, and are counted; transition bins keep the sequences that contain an ignored or illegal transition. | `ch19/test_cg_ignore_bins`, `ch19/test_cg_illegal_bins_removed`, `ch19/test_cg_auto_bins_illegal_ignore`, `ch19/test_cg_excluded_transitions` |
| 19.7 | `at_least` is ignored: a bin is covered after one hit. | `ch19/test_cg_at_least` |
| 19.6, 19.11 | Coverage of a cross, and of a covergroup with weights, is the share of all bins, ignoring the weight option. | `ch19/test_cg_cross_coverage`, `ch19/test_cg_item_weighted_average` |
| 19.8 | Sampling goes on after `stop()`, and `get_coverage` sets both of its arguments to 0. | `ch19/test_cg_start_stop_counts` |
| 11.3.1 | It keeps and computes shortreal as real, so an expression with a shortreal operand and no real one has the precision of a real: 16777216.0 + 1 gives 16777217.0, which a shortreal cannot hold. | `ch11/test_real_operand_result_types`, `ch11/test_shortreal_result_and_condition_types` |
| 7.10.3, 13.5.2 | A reference to a queue element follows the position instead of the element: after the element is deleted, a write through the reference changes the element that took its place, and after an assignment to the whole queue it reads memory that is no longer the queue's. Both fixed seeds also show nine output differences in the queue-reference cross model after moves, removals or whole assignments. | `ch7/test_queue_reference_persistence`; [queue-reference cases and saved runs](interaction-verification.en.md#キュー要素への参照と要素の寿命) |
| 7.10.3, 7.10.4, 13.5.2 | A held reference to the last word of a full bounded queue, followed by concatenation assignment and later writes, ends with SIGBUS and no output at both fixed seeds. The build succeeds; the implementation cause has not been investigated. | `gen/ch7/test_gen_cross_qref_w32_b_t_l_concat_known`; [black-box recheck](../coverage/interaction-qualification/20261031-queue-ref-verilator.json) |
| 16.9.1 | It groups `x throughout y ##1 z` as `(x throughout y) ##1 z`; `##` has to bind more tightly than throughout. | `ch16/test_sequence_operator_precedence` |
| 20.4.1 | `$timeprecision` without an argument gives the simulation precision instead of that of the design element. | `ch20/test_timeunit_timeprecision_functions` |
| 20.7 | `$size` of a fixed-size dimension that follows a dynamic one gives 0. | `ch20/test_array_query_fixed_dimensions` |
| 21.2.1.6 | `%p` prints an int member in hexadecimal with `'h` and an enum member as a number instead of its name. | `ch21/test_format_p_struct` |
| 28.3.3, 28.10 | A pullup with a delay makes it stop with an internal error. As the error names the line of the pullup, the runner counts it as the rejection that the test asks for; `:oracle:` does not list `verilator@5.052`. | `ch28/test_illegal_pullup_delay` |
| 6.6.3 | A wand, wor, triand or trior net takes the value of one of its drivers instead of the AND or the OR of all of them (`1 & 0` gives 1, `0 \| 1` gives 0). | `ch6/test_net_wand`, `ch6/test_net_wor`, `ch6/test_net_triand`, `ch6/test_net_trior`, `ch6/test_edge_wor_wand`, `ch6/test_net_resolution`, `ch6/test_net_types_resolution` |
| 20.5 | `$shortrealtobits` gives 0 (other bits for 0.0001), and `$bitstoshortreal` gives 0.0. | `ch20/test_shortreal_ieee754`, `ch20/test_system_shortrealtobits`, `ch20/test_system_bitstoshortreal`, `ch20/test_real_bits_simple`, `ch20/test_real_literal_type`, `ch20/test_realtobits_bitstoreal`, `ch20/test_realtobits_corner_cases`, `ch20/test_math_special_values`, `ch20/test_type_conversion` |
| 20.8.2, 6.12 | A NaN, from a math function out of its domain or from `$bitstoreal`, compares equal to itself (`v != v` is false), although it prints as nan. A real is a C double, whose NaN is unequal to every value. | `ch20/test_math_special_values`, `ch20/test_math_advanced`, `ch20/test_math_hyperbolic_special_values`, `ch20/test_system_functions_edge`, `ch20/test_realtobits_bitstoreal` |
| 4.4.2.3, 4.5 | Right after `#0`, continuous assignments and always_comb blocks that a write before it woke still show their old values; the process resumes only when the Active region is empty. | `ch4/test_delta_cycle`, `ch4/test_ieee1800_2023_delta_convergence`, `ch9/test_always_comb_cascade_propagation` |
| 9.2.2.2, 4.4.2.3 | After `a = 1; b = 2; #0; a = 3; b = 4; #1`, an always_comb of `a + b` holds 3: it does not wake for the writes after `#0`. | `ch9/test_sensitivity_edge_cases` |
| 9.4.2.2 | An `always @*` block that writes a variable it also reads (a counter) stops the run with DIDNOTCONVERGE. Its own writes come while it runs, not while it waits, so they do not wake it again. | `ch9/test_implicit_event` |
| 21.3.4.3 | `$sscanf` ignores a field width (`%4d%4d` reads all of `12345678` into the first variable), and `%d` stops at an underscore, which it has to read as part of the number. | `ch21/test_scanf_comprehensive`, `ch21/test_numeric_edge_cases` |
| 6.16.9 | `atoi` reads a sign and skips leading spaces (`"-9876"` gives -9876, `"   42"` 42); it has to read only leading digits and underscores, and give 0 for both. | `ch6/test_string_atoi`, `ch6/test_string_atoi_2` |
| 5.7.1 | An unsized decimal number of 2147483648 or more is given only the bits of its magnitude and read as signed, so it turns negative: `1000000000000` gives -99511627776, and a longint of 2147483648 compares unequal to `2147483648`. | `ch6/test_int_types_edge_cases`, `ch11/test_ieee1800_2023_arithmetic_edge` |
| 11.6.1, 11.6.2 | `INT_MIN / -1` on int gives 0; the quotient, 2147483648, truncated to 32 bits is -2147483648. | `ch11/test_ieee1800_2023_arithmetic_edge` |
| 29.6 | A sequential UDP whose table toggles its output on a rising edge of the clock (a T flip-flop starting at 0) keeps the output at 0 after the edge. | `ch29/test_udp_seq` |
| 21.2.1.1 | `%E` and `%G` write a lower-case `e`. The real formats have the formatting of C, where they write `E`. | `ch21/test_format_advanced`, `ch21/test_format_float` |
| 16.3 | The pass statement of an immediate cover statement does not run when its expression is true (as Icarus Verilog 13.0). | `ch16/test_assert_immed_2` |
| 15.4.9 | It rejects a mailbox declared without a type parameter ("Class parameter type without default value"); such a mailbox is typeless. | `ch15/test_mailbox_typeless_try_type_check` |
| 16.4.3, 9.2.2.2.1 | A deferred assertion outside procedural code whose action blocks write variables stops the run with DIDNOTCONVERGE: the writes wake it again, although the expressions of action blocks do not add to its sensitivity. | `ch16/test_static_deferred_assertion_always_comb` |
| 16.12.7, 16.9.8 | `a ##[1:3] b \|=> c` passes when the consequent holds after one of the matches of the antecedent, also with `first_match`; it has to hold after each match, and with `first_match` after the first. | `ch16/test_first_match_antecedent` |
| 16.12.14 | `not (accept_on (k) ...)` passes when k aborts the evaluation; the abort makes the operand true, so the negation has to fail. | `ch16/test_property_abort_nesting` |
| 18.5.13.1 | Soft constraints of external constraint blocks rank in the order of the blocks instead of the order of their prototypes. | `ch18/test_soft_priority_layers` |
| 18.5.13.2 | `disable soft x` removes every soft constraint of lower priority, also those that do not name x. | `ch18/test_disable_soft_direct_reference` |
| 18.5.8, 18.11 | `randomize()` with arguments still randomizes the objects of the rand handles that it does not list, and applies their constraints. | `ch18/test_global_constraints_nested_inactive` |
| 18.5.7.1, 18.4 | With `randomize() with { q.size() == 3; }`, it sets `q[0]` to 3 and leaves `q` at its previous size; the size has to become 3. | `ch18/test_foreach_dynamic_multidim_constraint` |
| 18.11.1 | `randomize()` of an object with no random variables returns 1 also when its constraints do not hold; it has to return 0. | `ch18/test_randomize_checker_state_only` |
| 18.16 | The weight expression of a randcase item is evaluated twice each time the randcase runs; it may be evaluated at most once. | `ch18/test_randcase_weight_precision` |
| 35.6.1.1, H.7.6 | An unpacked array passed to a formal with the other range direction, `int up[0:3]` to `int a[3:0]`, reaches C in the order of the actual: C element 0 is `up[0]`. The formal is assigned from the actual left to right, so C element 0 has to be `a[0]`, which is `up[3]`. | `ch35/test_dpi_wysiwyg_formal_types` |
| 35.5.3 | When an export called from an import call chain returns, the chain keeps the scope that was set during the export instead of going back to the scope it had when the export was called. | `ch35/test_dpi_context_call_chain` |
| 38.6, 37.17 | `vpiType` of int, byte and longint variables is vpiLogicVar instead of vpiIntVar, vpiByteVar and vpiLongIntVar; a real variable has vpiScalar 1; and vpiTimeUnit and vpiTimePrecision give other values than the time units of the modules and the simulation. | `ch38/test_vpi_get_property_values` |
| 38.35 | `vpi_put_value_array` on a two-dimensional array writes the values from another element and in another order. | `ch38/test_vpi_put_value_array_order` |
| 38.36.1 | The time passed in the `s_cb_data` of a value change callback is 0 instead of the current time. | `ch38/test_vpi_release_handle_keeps_object` |

<a id="受け入れる違法デザイン-1"></a>

### Illegal designs that it accepts

| Clause | Design | Tests |
| --- | --- | --- |
| 10.6.1 | A procedural assign statement to a part-select of a variable | `ch10/test_sched_procedural_assign_part_select` |
| 9.2.2.2 to 9.2.2.4 | A variable of always_ff, always_comb or always_latch written by another process (it only warns, MULTIDRIVEN) | `ch9/test_illegal_always_ff_other_writer`, `ch9/test_illegal_always_comb_other_writer`, `ch9/test_illegal_always_latch_other_writer`, `ch9/test_illegal_always_ff_written_via_function` |
| 9.2.2.4 | always_ff with a delay or a second event control | `ch9/test_illegal_always_ff_delay`, `ch9/test_illegal_always_ff_two_event_controls` |
| 6.6.2 | A uwire net with two drivers | `ch6/test_illegal_uwire_two_drivers` |
| 6.5 | Continuous assignments to overlapping bits of a variable, and a variable driven by an output port and assigned elsewhere | `ch6/test_illegal_overlapping_continuous_assigns`, `ch6/test_illegal_output_port_variable_also_assigned` |
| 26.3 | A reference to a name that two wildcard imports provide | `ch26/test_illegal_wildcard_import_conflict` |
| 13.5.2 | A ref argument of a static task or function | `ch13/test_illegal_ref_in_static_task`, `ch13/test_illegal_ref_in_static_function` |
| 13.4 | A function with an output argument called in a continuous assignment | `ch13/test_illegal_function_in_continuous_assign_output` |
| 30.4.1, 30.4.5 | A module path from an output port, to an input port, or in parallel between vectors of different widths | `ch30/test_illegal_specify_path_from_output`, `ch30/test_illegal_specify_path_to_input`, `ch30/test_illegal_specify_parallel_width_mismatch` |
| 33.4.1.2, 33.4.1.4 | Two default liblist clauses, and a cell clause with a library and a liblist | `ch33/test_illegal_config_two_default_liblists`, `ch33/test_illegal_config_cell_library_liblist` |
| 6.7.1 | A net type keyword followed directly by `reg` (`wire reg`) | `ch6/test_illegal_net_type_then_reg` |
| 6.22.2, 6.22.3 | An assignment between variables of two anonymous unpacked struct types from different declarations, which are not equivalent | `ch6/test_illegal_anonymous_struct_not_equivalent` |
| 23.10.4.2 | A defparam whose hierarchical name resolves to another parameter once the generate blocks are elaborated | `ch23/test_illegal_defparam_early_resolution` |
| 8.26.4 | A class that implements a type parameter, or a forward typedef of an interface class | `ch8/test_illegal_class_implements_type_parameter`, `ch8/test_illegal_implements_forward_typedef` |
| 8.26.6.2 | An interface class that inherits the same typedef name from two interface classes and does not declare it | `ch8/test_illegal_interface_class_typedef_conflict` |
| 16.12.22 | The antecedent of `\|=>` is a sequence that can never match | `ch16/test_illegal_nonoverlapping_antecedent_no_match` |
| 20.7.1 | `$size` with a dimension number that names a queue dimension | `ch20/test_illegal_array_query_variable_dimension` |
| 20.10.1 | An elaboration-time `$error`, which it reports as the warning USERERROR; with `-Wno-fatal`, which the runner passes, the simulation starts | `ch20/test_illegal_elaboration_error_task` |
| 25.6, 30.7.4.2 | A ref port as a terminal of a module path, and a showcancelled declaration after the path (it ignores specify blocks) | `ch25/test_illegal_specify_ref_port_terminal`, `ch30/test_illegal_showcancelled_after_path` |
| 28.3.4 | An array of gate instances without a name | `ch28/test_illegal_unnamed_gate_array` |
| 3.14.2.2 | A timeunit declaration after another item of its module, and a repeated one that does not match the first | `ch3/test_illegal_timeunit_after_item`, `ch3/test_illegal_timeunit_mismatch` |
| 17.5, 17.7.1 | In a checker, a plain always procedure, a blocking assignment in always_ff and an assignment to a checker variable in an initial procedure; and a module that assigns a checker variable by its hierarchical name | `ch17/test_illegal_checker_plain_always`, `ch17/test_illegal_checker_always_ff_blocking`, `ch17/test_illegal_checker_variable_initial_assignment`, `ch17/test_illegal_checker_variable_hierarchical_write` |
| 18.5.9 | A solve-before constraint that names a property not declared rand | `ch18/test_illegal_solve_before_state_variable` |
| 24.3, 24.5 | A module that reads a variable of a program, and one that calls a task of a program | `ch24/test_illegal_program_signal_from_module`, `ch24/test_illegal_module_calls_program_task` |
| 29.3.1, 29.3.4, 29.7 | A UDP with a vector input, a UDP table with two entries that give different outputs for the same inputs, and a delay in the initial statement of a UDP | `ch29/test_illegal_udp_vector_port`, `ch29/test_illegal_udp_conflicting_entries`, `ch29/test_illegal_udp_initial_delay` |
| 31.4.4, 31.4.5, 31.4.6 | `$width` and `$period` whose reference event has no edge, `$width` with a notifier and no threshold, and `$nochange` with an edge-control specifier (it ignores specify blocks) | `ch31/test_illegal_width_reference_not_edge`, `ch31/test_illegal_period_reference_not_edge`, `ch31/test_illegal_width_notifier_without_threshold`, `ch31/test_illegal_nochange_edge_control` |
| 33.4 | A cell clause that binds a package name to another package | `ch33/test_illegal_config_package_binding` |
| 7.4.1 | A packed dimension on a type defined as real | `ch7/test_illegal_packed_array_of_real` |
| 9.2.2.2.2, 9.2.2.3 | A delay, an event control or fork-join in always_comb, and a delay in always_latch | `ch9/test_illegal_always_comb_delay`, `ch9/test_illegal_always_comb_event_control`, `ch9/test_illegal_always_comb_fork_join`, `ch9/test_illegal_always_latch_delay` |
| 8.19 | An assignment to a class constant with an initial value in the constructor, and an instance constant declared static | `ch8/test_illegal_global_constant_assigned_in_constructor`, `ch8/test_illegal_static_instance_constant` |
| 6.19 | An enum value given as a sized literal narrower than the base type | `ch6/test_illegal_enum_sized_literal_width` |
| 12.8 | break inside a fork-join block that ends a loop around the block | `ch12/test_illegal_break_in_fork_to_outer_loop` |
| 26.3 | A local declaration of a name that a wildcard import has already made visible | `ch26/test_illegal_local_declaration_after_import` |
| 8.20 | A pure virtual method declared :final | `ch8/test_illegal_final_pure_virtual` |
| 35.5.1.3, 35.5.4 | An imported task declared pure | `ch35/test_illegal_dpi_pure_import_task` |

<a id="2026-10-22の深さ拡張によって追加された事例"></a>

## Cases added by the 2026-10-22 depth extension

These cases strengthen clauses that previously had one directly citing test. The expected results were derived before the release runs. Unsupported constructs are described in the source comments rather than treated as independent oracle confirmations. The following observable differences remain:

- Icarus 13.0 does not wake a wait on queue size when the final element is popped (7.10.2.7): [test_queue_size_wait_after_pop](../tests/ch7/test_queue_size_wait_after_pop.sv).
- Icarus 13.0 constructs the derived object through a typed constructor but calls the base virtual method through the base handle (8.8, 8.20): [test_typed_constructor_into_base_handle](../tests/ch8/test_typed_constructor_into_base_handle.sv).
- Icarus 13.0 keeps source macro definitions after `undefineall` (22.5.3): `ch22/test_undefineall_clears_nested_macro_expansion`.
- Icarus 13.0 accepts a value argument to the argumentless `$stacktrace` call (20.17.2): [test_illegal_stacktrace_argument](../tests/ch20/test_illegal_stacktrace_argument.sv).
- Both releases propagate a program continuous output before a module NBA reaction to its input has completed (24.3.2): [test_program_output_after_module_nba_chain](../tests/ch24/test_program_output_after_module_nba_chain.sv).
- The 5.052 release orders signed associative keys as unsigned values across zero (7.8.4): [test_assoc_signed_boundary_order](../tests/ch7/test_assoc_signed_boundary_order.sv).
- The 5.052 release accepts an associative key type containing a real member (7.8.5): [test_illegal_assoc_real_member_key](../tests/ch7/test_illegal_assoc_real_member_key.sv).
- The 5.052 release expands an inner string concatenation into two queue elements instead of keeping it as one string item (10.10.3): [test_unpacked_concat_typed_array_and_string_item](../tests/ch10/test_unpacked_concat_typed_array_and_string_item.sv).
- The 5.052 release loses the prototype default when an out-of-block method definition legally omits it (8.24): [test_extern_method_scoped_return_type](../tests/ch8/test_extern_method_scoped_return_type.sv).
- The 5.052 release runs the mixed event sensitivity processes at time zero as well as at the four later input changes (9.4.2.1, 6.8): [test_event_or_mixed_comma_forms](../tests/ch9/test_event_or_mixed_comma_forms.sv).
- The 5.052 release accepts a checker covergroup referencing a formal whose actual is constant (17.6): [test_illegal_checker_covergroup_constant_actual](../tests/ch17/test_illegal_checker_covergroup_constant_actual.sv).
- The 5.052 release observes a different position after seeking with a pushed-back character and does not clear the error text after a successful I/O operation (21.3.5, 21.3.7): [test_fseek_cancels_ungetc_and_clears_error](../tests/ch21/test_fseek_cancels_ungetc_and_clears_error.sv).
- The 5.052 release prints the sampled value for the live reference in an assertion pass action after the NBA update (4.4.2.5, 16.5.1): [test_preponed_sample_observed_before_action](../tests/ch4/test_preponed_sample_observed_before_action.sv).
- LABEL annotation is unavailable in Icarus 13.0; the 5.052 release ignores SDF annotation, including the new dependent label expression and pulse boundary cases (32.4.3, 32.7): [test_sdf_label_recomputes_delay_expression](../tests/ch32/test_sdf_label_recomputes_delay_expression.sv), [test_sdf_pulse_limit_near_delay_boundary](../tests/ch32/test_sdf_pulse_limit_near_delay_boundary.sv).

<a id="2026-10-23の式レビュー後に追加したケース"></a>

## Cases added after the 2026-10-23 expression review

- IEEE 11.7, 6.24.1 and 20.7: Icarus 13.0 stops with a segmentation fault compiling array queries on cast expressions in `ch11/test_signed_system_cast_shape_and_value` and `ch6/test_size_cast_intermediate_context`. The queries are legal on fixed-size integral expressions; Verilator 5.052 matches both tests.
- IEEE 11.3.5: Icarus 13.0 evaluates a forbidden operand and executes its `$fatal` in `ch11/test_short_circuit_suppresses_fatal_operand`. The selected operands require no call, side effect or run-time error. Verilator 5.052 skips all five calls and matches the expected output.
- IEEE 11.3.1 and 6.12: in `ch11/test_shortreal_result_and_condition_types`, Icarus 13.0 and Verilator 5.052 keep and compute shortreal as real, so the shortreal results have the values of a real (16777217.0 for 16777216.0 + 1, 0.3000000000 for 3 times a shortreal 0.1). The expected output keeps the standard's shortreal results; neither release is recorded as an oracle for this test. Until 2026-10-28 the test read the types with `$bits`, which real and shortreal do not have (6.24.3, 20.6.2).

The new `ch11/test_real_boolean_results_without_shortreal` isolates the one-bit real logical/relational/inside results. It matches Verilator 5.052 without requiring shortreal support. Icarus 13.0 rejects `inside` as unsupported; that compilation failure is not evidence of execution success.

<a id="2026-10-23-連想配列レビュー後に追加されたケース"></a>

## Cases added after the 2026-10-23 associative array review

The new cases retain expectations derived from IEEE 1800-2023. Verilator 5.052 (2026-09-05, vUNKNOWN-built20260905) matches eight of the fifteen cases with initialization seeds 1 and 73. The following seven differences remain; none is counted as execution success:

- IEEE 7.9.3–7.9.7: `ch7/test_assoc_method_expression_types` reports `logic[31:0]` for `exists()` and `integer` for first/last/next/prev, instead of `int` for each method expression. The separate `ch7/test_assoc_count_expression_types` matches num/size types and counts.
- IEEE 7.9.6: `ch7/test_assoc_traversal_gaps_and_preserved_keys` returns status 0 and unchanged key 20 for `next()` from an absent key between present keys 10 and 30. It must return 1 and key 30.
- IEEE 7.8.7: `ch7/test_assoc_ref_allocates_before_callee_write` is rejected with “Function/task ref argument is not of allowed type” for the associative element actual. The test observes allocation before any callee read or write; the unsupported call does not prove allocation.
- IEEE 7.8.4: `ch7/test_assoc_signed_and_unsigned_key_order` visits signed 8-bit key 0 before -128. Signed ordering must be -128, -1, 0.
- IEEE 7.8.4: `ch7/test_assoc_integral_index_cast_context` evaluates `4'hf + 4'h1` as key 0, instead of key 16 in the 8-bit index cast context.
- IEEE 7.8.6 and Table 7-1: `ch7/test_assoc_missing_read_reports_diagnostic` reads a known initialized bit pattern instead of `xxxxxxxx` from a missing `integer` element (for example, `f7df13e4` with seed 1). This output mismatch alone does not establish the separate warning check.
- IEEE 7.8.6: `ch7/test_assoc_invalid_write_reports_diagnostic` creates a second entry for a key containing X. The write must be ignored with a warning, leaving the original single entry.

Icarus Verilog 13.0 stable (v13_0-dirty) fails compilation of all fifteen cases because of unsupported associative arrays or unpacked structs. These actual compile attempts are recorded as known differences, not passes.

See [the test addition report](associative-gap-tests-20261023.en.md) for all inputs, mutation checks, result snapshots and coverage changes. The original fifteen-case runs and the later one-case wildcard/count refinements are kept as separate snapshots; partial successes are not merged into one run.

<a id="2026-10-23のヘッダテストとvpiのモデルテストで追加したケース"></a>

## Cases added by the 2026-10-23 header and VPI model tests

The new tests of the normative C headers (Annexes I, K, L and M) compare the constants, types, include guards and declarations of the headers that a simulator provides with those the annexes give. One header defines something differently from the standard:

- IEEE H.10.1.2, I.3: the svdpi.h of Verilator 5.052 defines `SV_MASK(N)` as `~(0xffffffffU << (N))`, an unsigned int, where the standard gives `~(-1 << (N))`, an int; the low bits it sets are the same. [`ch35/test_svdpi_h_sv_mask`](../tests/ch35/test_svdpi_h_sv_mask.sv) checks the expansion tokens and type without evaluating a negative left shift in C11. Whitespace alone cannot account for this difference. The [numeric test](../tests/ch35/test_svdpi_h_mask_numeric_boundaries.sv) checks the boundary values separately.

The other differences these tests show are left out as unsupported features, as above. Icarus Verilog 13.0's vpi_user.h and sv_vpi_user.h define 218 of the 855 constants of K.2 and M.2, all with the values the annexes give, and lack most of the declarations of K.2 and M.2, so the constant tests miss lines and the declaration tests do not compile with it. Neither release provides vpi_compatibility.h (Verilator's copy of vpi_user.h has the line that includes it commented out), so the six `ch36/test_vpi_compatibility_h_*` tests show the routine names unmapped. The 24 new VPI tests of clause 37 (`ch37/test_vpi_*` added the same day) use constants that Icarus Verilog 13.0's headers lack and system tasks registered with vpi_register_systf, which Verilator 5.052 cannot call; one of them matches Icarus Verilog 13.0 and the others have `:oracle: spec`.

<a id="2026-10-24キーワードテストによって追加された事例"></a>

## Cases added by the 2026-10-24 keyword tests

The generated tests of `generators/keywords.py` declare each reserved keyword as a variable name inside a `begin_keywords` region of a version that reserves it. Both releases reject 493 of the 496 at the declaration.

- IEEE 5.6, Annex B, 22.14.7: Verilator 5.052 accepts `global` as a variable name under `begin_keywords "1800-2023"` and `begin_keywords "1800-2009"`, which reserve it. `gen/ch5/test_gen_kw_2023_global`, `gen/ch22/test_gen_kw_1800_2009_global`
- IEEE 5.6, 22.14.2: Verilator 5.052 accepts `ifnone` as a variable name under `begin_keywords "1364-1995"`, which reserves it. `gen/ch22/test_gen_kw_1364_1995_ifnone`
- IEEE 22.14: Icarus Verilog 13.0 does not know the version strings "1800-2017" and "1800-2023": it prints that it ignores them and keeps its default keyword set, where 22.14 lists both as standard versions and makes an unrecognized one an error. Its default set reserves every keyword of Annex B, so the 248 `gen/ch5/test_gen_kw_2023_*` tests still match it.

<a id="2026-10-24-ギャップテストによって追加されたケース"></a>

## Cases added by the 2026-10-24 gap tests

The tests written for open requirements (see the [result report](gap-tests-20261024.en.md)) show the following differences, taken from the notes their writers kept and checked by their independent reviewers. As above, constructs that a release rejects or does not support, internal faults, missing header constants and VPI relations it does not model, and Verilator's two-state values are left out.

<a id="icarus-verilog-130-結果"></a>

### Icarus Verilog 13.0: results

| Clause | What it does | Tests |
| --- | --- | --- |
| 6.16 (Table 6-9) | `s_b < "ab"` with `string s_b = "b"` gives 1 (and `s_b > "ab"` also gives 1). | `ch6/test_string_comparison_operators_and_literals` |
| 6.11.3, 6.8 | `integer unsigned u = '1;` displays -1 with `%0d`, although it compares and shifts as an unsigned value. | `ch6/test_integer_unsigned_keyword` |
| 6.12, 6.13 | A shortreal initialized to `1.0 + 2.0 ** -30` compares unequal to 1.0 (the value is kept at double precision), although `$shortrealtobits` of it gives 3f800000. | `ch6/test_shortreal_ieee754_single` |
| 6.10, 23.2.2.1, 22.8 | Under `` `default_nettype wand ``, the implicit net of a non-ANSI port with only a port declaration (`output [3:0] y;`) is a wire: two drivers 1101 and 0110 resolve to x1xx. (Implicit nets from continuous assignments, port connections and gate terminals do get wand: `ch6/test_implicit_net_scope_and_lookup` matches.) | `ch6/test_implicit_port_expression_nets` |
| 6.16.10 | `s[i].atoreal()` on the elements of a string array returns 0.0 for every element (`"2.5e3xyz"`, `"3.75"`, ...), and the empty element prints as a space. | `ch6/test_string_atoreal_scan_rules` |
| 6.19, 6.24.1 | Evaluates the enum value expression `4'hf + 4'h1` of a `bit [4:0]` enum with the 4-bit width of its operands (Q=0, R=1) instead of in the context of a cast to the 5-bit base type (Q=16, R=17). | `ch6/test_enum_encoding_cast_to_base` |
| 6.16, 6.20 | A `parameter string S` initialized with a literal that contains NUL characters (`"\0"`) keeps them: `S.len()` is 7 instead of 3, the length of the string with the NUL characters removed. | `ch6/test_param_literal_initializers_follow_type` |
| 7.3.1, 6.11.2 | Reading the 2-state member `bit [7:0] b2` of a packed union that also has a 4-state member returns the stored x/z bits unchanged (`b2=1x0z10x1`, `$isunknown(m.b2)=1`, `b2+1=xxxxxxxx`) instead of converting them to 0 (`10001001`, 0, `10001010`); the initial read of b2 also gives `xxxxxxxx` instead of `00000000`. | `ch7/test_packed_union_mixed_two_four_state` |
| 7.4.4 | For `typedef tri_t row_t [0:3]; row_t tab [0:1];` the unpacked dimension of the typedef becomes the slowest one (`$size(tab,1)=4`, `$size(tab,2)=2`, `tab[1][2]` reported out of bounds), and the subarray assignment `one_row = tab[1]` is rejected. The dimensions from the typedef vary faster than those of the declaration, so tab is [0:1][0:3]. | `ch7/test_multidim_typedef_stages_and_shared_declaration` |
| 7.10.1 | A queue slice `q[a:b]` with variable bounds yields the whole queue (`size=5: 10 20 30 40 50`) for every pair of bounds. | `ch7/test_queue_slice_bounds_clip_and_empty` |
| 11.4.7, 11.3.5 | Evaluates the second operand of `->` when the first operand is false: `lhs(1'b0) -> rhs(1'b0)` calls rhs (`nr=1`). For `&&` and `->`, a logically false first operand means the second operand shall not be evaluated. | `ch11/test_logical_operands_evaluated_once_and_unknown_left` |
| 11.4.1, 11.4.10 | `arr[k] >>>= 2` on an element of `int arr[4]` holding -16 gives 1073741820 (zeros shifted in), while `x >>>= 2` on an int variable and `arr[1] = arr[1] >>> 2` give -4. The compound assignment has the meaning of the blocking assignment with the binary operator, and \>\>\> of a signed operand fills with the sign bit. | `ch11/test_compound_assignment_index_evaluated_once` |
| 11.5.1 | A bit-select of the 2-state `bit [7:0] b` with an out-of-range index (`b[i8]`, i8 = 8) or an x index reads x, and `q4 = b[i9 +: 4]` (wholly out of range) leaves x in the 2-state `bit [3:0] q4` (`xxxx`). An invalid select of a 2-state value reads 0. | `ch11/test_vector_select_declared_bounds_direction_and_invalid`; the 18 invalid bit-typed `gen/ch11/test_gen_cross_index_*` cases |
| 26.3 | `localparam int k_first = k;` written before `import lp::*;` gives `lp::k` (5) when `k` is referenced again after the import; with no later reference it gives the compilation-unit `k` (100). Only wildcard candidates before the reference may be used, so it has to be 100. | `ch26/test_package_lookup_reference_point` |
| 28.6 | notif0 and notif1 with data 0 or 1 and a control that is x or z show StX; Table 28-5 gives H (data 0) and L (data 1), shown as StH and StL. | `ch28/test_notif_gate_truth_table_all_inputs` |
| 28.7, 28.14 | rnmos and rpmos that are the only driver of a net show their output with strong strength (St0, St1, StX) and StX where Table 28-6 gives L or H; the standard requires the strong data to be reduced to pull (Pu0, Pu1, PuX, PuL, PuH). With a second, z driver on the net rnmos shows the right values, rpmos still not. nmos and pmos match. | `ch28/test_mos_switch_truth_tables` |
| 28.9, 28.14 | rcmos passes strong data with strong strength (St0, St1) where 28.14 requires pull strength, as an rnmos/rpmos pair on one net shows (the known rcmos deviation, here compared with that pair). | `ch28/test_rcmos_switch_rnmos_rpmos_equivalence` |
| 28.8 | A tranif0 with two delays (d1, d2) uses d1 when its control rises to 1 (the switch turns off) and d2 when the control falls to 0 (the switch turns on); 28.8 makes the first delay the turn-on delay and the second the turn-off delay. tranif1 matches (tests/ch28/test_pass_switch_control_delay_forms.sv). | `ch28/test_tranif0_control_turn_on_off_delays` |
| 28.12.4 | On wand and wor with drivers of ambiguous strength it gives St0, St1, St0, StX instead of 650, 65X, 56X, 56X (the known deviation that it ignores driver strengths on wired nets). | `ch28/test_wired_logic_ambiguous_strength_combinations` |
| 30.5.1 | A negative module path delay (a specparam of -3, or 1 - 6) is not treated as zero: the output change that should come without delay never appears in the run. | `ch30/test_specify_negative_path_delay` |
| 30.7.4.2 | Ignores showcancelled and pulsestyle_ondetect: the negative pulse leaves the output at 1 instead of x from 15 (on-event) or 12 (on-detect) to 17. | `ch30/test_showcancelled_negative_pulse_x` |
| 32.3 | Reports an IOPATH entry without a matching module path as "SDF ERROR: Unable to match ModPath" instead of a warning; it does annotate the other entries. | `ch32/test_sdf_unannotatable_entry_warning` |
| 36.5, 36.8.1 | A vpiSizedFunc whose sizetf gives 12 returns 32 bits ("function result: 00000f01"); Icarus takes the width from a .sft file at compile time, not from sizetf. All other lines match. | `ch36/test_vpi_systf_task_function_places` |
| 37.39 | vpi_get(vpiDirection) of a path term returns a value other than vpiInput/vpiOutput, and vpi_handle(vpiModPath, path_term) returns NULL; vpiModule of a path and vpi_get_delays/vpi_put_delays of a path match. | `ch37/test_vpi_mod_path_relations_delays` |
| 37.41, 13.4 | On functions, vpiFuncType gives vpiSizedFunc for integer and vpiSizedSignedFunc for time, which 37.41 does not give for them. | `ch37/test_vpi_function_decl_type_range` |
| 38.3 | vpi_compare_objects returns 1 only for the same handle (also for mem[j] with j out of range) and 0 for distinct handles to the same element (mem[j] vs mem[k] with j==k, mem[j] vs vpi_handle_by_index(mem,0)) | `ch38/test_vpi_compare_objects_current_object` |
| 38.15, K.2 | vpi_user.h declares s_vpi_vecval aval and bval as PLI_INT32 instead of PLI_UINT32 (Figure 38-8) | `ch38/test_vpi_value_time_delay_structures` |
| 38.34 | vpiInertialDelay and vpiTransportDelay remove no scheduled event (all three modes behave as vpiPureTransportDelay) | `ch38/test_vpi_put_value_delay_modes_queue` |
| 38.19 | vpi_handle_by_index(scalar, 0) returns a handle (s[0]) although a bit-select of a scalar is illegal (11.5.1), so 38.19 requires NULL; unused variables are also left out of the VPI model. | `ch38/test_vpi_handle_by_name_scope_index` |
| 38.27, 38.25 | vpi_mcd_open of a file that vpi_mcd_open or $fopen already opened gives a new descriptor instead of the existing one; vpi_mcd_flush of a channel with no open file returns 0 (it calls fflush(NULL)) | `ch38/test_vpi_mcd_open_reuse` |

<a id="icarus-verilog-130受け入れる違法デザイン"></a>

### Icarus Verilog 13.0: illegal designs that it accepts

| Clause | What it does | Tests |
| --- | --- | --- |
| 6.21 | Accepts `da[1] <= 2;`, a nonblocking assignment to an element of a dynamic array. | `ch6/test_illegal_nonblocking_to_dynamic_array_element` |
| 7.4.1 | Accepts `bit [8] octet;`, a packed dimension given as a single size, without an error. A packed dimension needs a `[ constant_expression : constant_expression ]` range. | `ch7/test_illegal_packed_dimension_single_size` |
| 8.17 | Accepts an explicit `super.new(3)` in a subclass whose extends clause already gives the constructor arguments (`extends base_c(5)`). | `ch8/test_illegal_super_new_with_extends_arguments` |
| 29.7 | Accepts a UDP initial statement that assigns an input instead of the output reg. | `ch29/test_illegal_udp_initial_assigns_input` |
| 30.4.2, 30.4.5, 30.4.6 | Accepts a parallel module path with a list of sources `(a, b => y)` or of destinations `(b => y, z)`; Syntax 30-3 gives a parallel connection one input and one output terminal, and 30.4.5/30.4.6 require a full connection for several sources or destinations. (Verilator 5.052 accepts them too; it does not check specify paths.) | `ch30/test_illegal_specify_parallel_multiple_sources`, `ch30/test_illegal_specify_parallel_multiple_destinations` |

<a id="verilator-5052-結果"></a>

### Verilator 5.052: results

| Clause | What it does | Tests |
| --- | --- | --- |
| 17.3, A.4.1.4 | Accepts an empty actual in a checker instance (an ordered entry with no actual, and `.formal()`), for a checker outside a package. slang rejects it, and 17.3 and 16.8 give grounds for both readings, so the suite accepts either and no test depends on it. | none; see the comment in `ch17/test_checker_instantiation_connection_forms` |
| 6.16.3 | Gives `getc()` the unsigned type `bit[7:0]` (`$typename` prints `bit[7:0]`, and `s.getc(64'h1_0000_0002)` on the character 8'he9 prints 233) instead of the signed `byte` of its prototype (`byte`, -23). | `ch6/test_string_getc_index_rules` |
| 6.16.9 | atoi/atohex/atooct skip leading white space and parse a sign like C strtol: `" 12".atoi()=12`, `"-12".atoi()=-12`, `"+12".atoi()=12`, `"-ff".atohex()=-255`, `"-7".atooct()=-7`. The scan takes only leading digits and underscores and does not parse a sign, so all of these are 0. | `ch6/test_string_ato_integer_scan_rules` |
| 6.19.5.3, 6.19.5.4 | For a value that is not a member (`t_t'(7)` of {A=1,B=2,C=3}), next() returns A, prev() returns B and next(2) returns B, and for `l_t'(3'd6)` of a logic [2:0] enum next() and prev() return P (001); the standard returns the default initial value of the enum, 0 for the int base and xxx for the logic base. (For the default value 0 itself, prev() gives 0.) | `ch6/test_enum_next_prev_from_non_member` |
| 6.19.5.5, 20.6.1 | `$typename(c.num())` prints `bit[31:0]` instead of `int`, the return type of the num() prototype (the value 3 and the signed comparison `c.num() - 5 < 0` are right). | `ch6/test_enum_num_name_result_types` |
| 6.22.1 f, 7.4.2 | `type(fa) == type(fd)` for `int fa [0:3]` and `int fd [4]` gives 0; `[4]` declares the bounds [0:3] (7.4.2), so the fixed-size arrays have the same bounds and matching elements and match (1). | `ch6/test_type_matching_rules_by_type_compare` |
| 6.24.1, 20.6.1 | `$typename(signed'(b))` for `bit [3:0] b` and `$typename(unsigned'(bs))` for `bit signed [3:0] bs` give `logic[3:0]`: the signing cast of a 2-state operand becomes a 4-state vector, where its elements shall be bit (the size casts `8'(b)` give `bit[7:0]` as required). Its `$typename` also leaves out `signed` (`$typename(bit signed [3:0])` is `bit[3:0]`). Icarus Verilog 13.0 has no `$typename` of a data type. | `ch6/test_cast_size_sign_keep_state_domain` |
| 20.5, 6.24.1 | `$shortrealtobits` returns the 64-bit double precision pattern (`$shortrealtobits(n)` for -2.5 prints `c004000000000000`, and the 32-bit variable assigned `$shortrealtobits(3.375)` gets 0) instead of the 32-bit single precision pattern (`c0200000`, `40580000`). | `ch6/test_cast_shortreal_round_vs_bit_pattern` |
| 7.4.1, 6.22.1 e, 6.23 | A type-reference comparison between an integer type with a predefined width and its matching vector type gives 0 (`type(byte) == type(bit signed [7:0])`, also with a typedef of that vector, and likewise for shortint, int, longint, integer, time), while `type(int) == type(int)` gives 1. The standard makes them matching types, so the comparisons are 1. | `ch7/test_integer_atom_types_match_vector_types` |
| 7.4.5 Table 7-1 | Reading a fixed unpacked array of real, shortreal, string, class, interface class or virtual interface elements with an out-of-bounds index (7 for [0:3]) or an index with an x bit returns a stored element value (1.5, 2.5, "full", non-null handles) instead of 0.0, "" and null. The C++ build also fails on reads/`== null` comparisons of an event array element (`cannot convert 'VlEvent' to 'IData'`). | `ch7/test_array_invalid_index_read_handles_real_string` |
| 7.4.5 Table 7-1 | Reading `[0:1]` arrays of queues, dynamic arrays, associative arrays, fixed-size arrays, unpacked structures and unpacked unions with index 5 or 2'bx0 returns the stored element (sizes 2/3/1, 1,2,3, the stored structure and union) instead of empty arrays, arrays of 'x / '0, a structure of member defaults (with the initial assignment c = 9) and 'x for the first union member. | `ch7/test_array_invalid_index_read_aggregates` |
| 7.4.5 Table 7-1 | Reading a `chandle ch [0:3]` whose elements C set to non-null pointers with index 7 or 2'b1x returns a non-null chandle (`null=0`) instead of null. | `ch7/test_array_invalid_index_read_chandle` |
| 7.5.1, 13.5.2 | After `d = new[3](d)` outdates a task's `ref int r` to `d[1]`, the task's later write `r = 99` changes the new array (`t=4: 5 99 7`) instead of only the outdated element (`5 6 7`). | `ch7/test_dynamic_array_new_discards_data_and_references` |
| 7.10.1 | For q = {10,20,30,40,50}: `q[5:5]` yields `{50}` instead of `{}`, `q[-1:-1]` yields the whole queue instead of `{}`, and `q[1:3'b0z1]` yields one element instead of `{}` (a bound with a z bit). In-range, clipped and reversed slices are right. | `ch7/test_queue_slice_bounds_clip_and_empty` |
| 7.10.5 | `insert(1, 9)` on a full `int bq[$:2]` grows it to four elements (`0 9 1 2`) instead of dropping the element pushed past index 2 (`0 9 1`); push_back, push_front and the write to [$+1] are bounded correctly. | `ch7/test_bounded_queue_methods_discard_beyond_bound` |
| 7.10.5 | Assigning a five-element unbounded queue to `int bq[$:2]` keeps two elements (`20 21`) instead of three (`20 21 22`); the concatenation assignments are bounded correctly. | `ch7/test_bounded_queue_assign_discards_beyond_bound` |
| 7.12.1, 7.8.4 | For `int dn [4:1] = '{7,0,9,5}`, find_first/find_first_index give 5 at 0 and find_last/find_last_index give 7 at 3 (expected 7 at 4 and 5 at 1); for `up [1:4]` the indices are 0 and 3 (expected 1 and 4). For an `int aa[int]` with keys -5, 0, 3, 10, find_first/find_last follow unsigned key order (8 at 3, 6 at -5) instead of the first()/last() order (6 at -5, 4 at 10). | `ch7/test_array_locator_first_last_by_range_and_min_tie` |
| 7.12.2 | `sort()` and `rsort()` without a with clause on `int b[$] = '{3, -1, 2}` order the elements as unsigned values (`2 3 -1` and `-1 3 2`) instead of by the signed int relational operators (`-1 2 3` and `3 2 -1`). With a with clause, and on strings and structures, the results are right. | `ch7/test_array_ordering_methods_with_and_iterator` |
| 7.12.3 | The width of a reduction result does not follow the element type or the with expression: `$bits(b.sum(v) with (int'(v)))` is 8 (expected 32), `lo.sum with (item[3:0])` on {8'h0f, 8'h0e} gives 29 with `$bits` 8 (expected 13 and 4), and `ba.sum()` on a `bit ba[4] = '{1,1,1,0}` gives 3 (expected 1, a 1-bit result). The values of the int'() sums are right. | `ch7/test_array_reduction_result_type_and_with_width` |
| 8.23 | In a derived class that declares its own non-virtual `f`, the call `base_c::f()` runs the derived `f` (sum 224) instead of the method of base_c (sum 124). `base_c::pv`, `base_c::pub` and `base_c::ps` select the base members correctly. | `ch8/test_class_scope_base_members_from_derived` |
| 11.4.6 | `!=?` of two handles to different objects (interface class handles `i1 !=? i3`, also a plain class `b1 !=? b2`) and of two different chandles (`c1 !=? c2`) gives 0. For class, interface class and chandle operands the wildcard operators are the same as == and !=, so the result is 1. | `ch11/test_equality_class_interface_chandle_handles` |
| 11.4.12.1 | The operand of a replication with a zero multiplier is not evaluated: `{{Z{next()}}, 4'hf}` with Z = 0 leaves the call count at 0. The operands of a replication are evaluated exactly once, even when the multiplier is zero. | `ch11/test_concatenation_pattern_string_operand_and_replication_once` |
| 11.2.1, 20.4.1, 20.5 | `$shortrealtobits(0.5)` in a localparam gives 00000000, and `$bitstoshortreal` there gives 0.0. | `ch20/test_conversion_functions_constant_expressions` |
| 20.2 | After `$finish(0)` the calling procedure goes on and prints `10: after $finish` before the run ends. | `ch20/test_finish_ends_simulation` |
| 20.2, 24.7 | `$exit()` from the first program ends the whole simulation at once (at 5), after the rest of the calling procedure has run (`5: p_first after $exit`) | `ch20/test_exit_waits_for_programs` |
| 19.5, 19.5.2, 19.7 (already listed for `ch19/test_cg_at_least`) | `at_least` is ignored: each bin is covered after its first hit (`value bin after 0, 1, 2: 100`) | `ch19/test_cg_bin_hit_counts` |
| 27.5, 23.3.1 | Without `--top-module`, it elaborates module `self_only`, which is instantiated only by itself inside a conditional generate, as a top-level module and runs its initial procedure ("self_only elaborated with D=2"). A module that contains an instance of itself is not a top-level module. | `ch27/test_generate_recursive_module` |
| 26.6 | A package with `export xt_base::*;` written before `import xt_base::w;` does not make `w` visible: a module that imports `xt_early::w` gets the compilation-unit `w` (200) instead of `xt_base::w` (2). An export may precede its corresponding import. | `ch26/test_package_export_transitivity` |
| 26.6 | `export p::*` also exports candidates of a wildcard import that the package never referenced: through `xw_pkgwild` it gives `xw_base::b` (2) and through `xw_list` it gives `xw_other::c` (3), where the names have to be looked up in the compilation unit (500, 700). | `ch26/test_package_export_wildcard_forms` |
| 26.5, 26.3 | In a module with `import so_e::*;` followed by `import so_i::c;`, an unqualified `c` gives the wildcard candidate `so_e::c` (4); the explicit import has to take precedence (7). | `ch26/test_package_search_order_cases` |
| 26.3 | A reference to `z` before the local declaration of `z` binds to that later declaration (30) instead of the compilation-unit `z` (300), and the reference to `k` before the wildcard import binds to `lp::k` (5). | `ch26/test_package_lookup_reference_point` |
| 29.5 | A level-sensitive sequential UDP whose rows `1 1 : 0 : 1` and `1 1 : 1 : 0` select the next state by the current state gives 0 instead of 1 when s rises to make the inputs 1 1 from state 0 (it does not use the current state field there). | `ch29/test_udp_level_sequential_next_state_by_current` |
| 29.8 | Ignores the delays of UDP instances (`u_and2 #3`, `u_buf #(2, 4)`): the outputs change at once (listed above for sequential UDPs; here for combinational ones too). | `ch29/test_udp_instance_delay_name_and_terminal_forms` |
| 36.10.1, 38.36.2 | A cbAfterDelay registration with time type vpiSuppressTime is accepted: vpi_chk_error returns 0 and no cbPLIError callback occurs, although 38.36.2 makes it an error. | `ch36/test_vpi_chk_error_pli_error_callback` |
| 38.36.2 | A cbNextSimTime callback gets the time fields of its request (2) in cb_data-\>time instead of the current simulation time (30) | `ch38/test_vpi_time_callbacks_without_events` |
| 38.21, 38.36.2 | vpi_handle_by_name returns NULL for the instance of an empty module (u_sub), and vpi_register_cb ignores vpiScaledRealTime (it reads high/low as the delay) | `ch38/test_vpi_time_callback_scaled_real` |
| 38.4, 20.2 | vpi_control(vpiFinish, 0) prints '- :0: Verilog $finish' (empty file name, so the runner does not strip it as a banner) while the routine is still running, although $finish(0) prints nothing. | `ch38/test_vpi_control_finish_on_return` |
| 38.11 | vpi_get_str(vpiName) returns a pointer to a string that stays unchanged after a later vpi_get_str call for another object, not one temporary buffer used by every call. | `ch38/test_vpi_string_buffers` |
| 38.34 | vpi_put_value ignores the delay of every delay mode and sets the value at once (the last put wins) | `ch38/test_vpi_put_value_delay_modes_queue` |
| 38.34 | vpi_put_value on a net driven by a continuous assignment has no visible effect (the nets keep the driver value 10) | `ch38/test_vpi_put_value_net_deposit` |
| 38.34 | vpi_put_value on a named event does not trigger it. | `ch38/test_vpi_put_value_event_vector_scaled` |

<a id="verilator-5052受け入れる違法デザイン"></a>

### Verilator 5.052: illegal designs that it accepts

| Clause | What it does | Tests |
| --- | --- | --- |
| 6.5 | Accepts a procedural write to a module variable on the line before its declaration. | `ch6/test_illegal_variable_used_before_declaration` |
| 6.5, 23.3.3 | Accepts a variable connected to an inout port of an instance. | `ch6/test_illegal_variable_actual_on_inout_port` |
| 6.5, 23.2.2.3 | Accepts `inout var logic p`. | `ch6/test_illegal_inout_port_declared_as_variable` |
| 6.5, 11.5.3 | Accepts `assign v[0] = ...` together with `initial v[i] = ...` (i a variable). | `ch6/test_illegal_variable_index_prefix_mixed_writers` |
| 6.6.2 | Accepts two continuous assignments sharing bit 1 of a uwire vector. | `ch6/test_illegal_uwire_overlapping_bit_drivers` |
| 6.12, 11.3.1 | Accepts `r & 1` and `r << 1` with a real `r` (warnings only). | `ch6/test_illegal_real_operand_bitwise_and`, `ch6/test_illegal_real_operand_shift` |
| 6.19 | Accepts an enum name value that uses a hierarchical name (`A = u.BASE`, a localparam of an instance) and gives A the value 4; hierarchical names are not allowed in enum values. | `ch6/test_illegal_enum_value_hierarchical_name` |
| 6.19 | Accepts `enum logic signed [3:0] {LO = -7, HI = 8}` and truncates HI to -8; 8 is out of range for a signed 4-bit base (the discarded bits 0 differ from the sign bit 1), which is an error. | `ch6/test_illegal_enum_signed_value_out_of_range` |
| 6.21 | Accepts `initial count = 5;` on a line before the declaration `int count;`; a variable declaration shall precede any simple reference to it. | `ch6/test_illegal_variable_referenced_before_declaration` |
| 6.21 | Accepts a static variable declared with an initializer but without the keyword static in a static task and in an initial block. | `ch6/test_illegal_static_task_variable_initializer_no_keyword`, `ch6/test_illegal_initial_block_variable_initializer_no_keyword` |
| 6.21 | Accepts `assign w = h.value;`, which reads a member of a class object outside a procedural block. | `ch6/test_illegal_continuous_assign_reads_class_member` |
| 6.21 | Accepts `force av = 1;` on a variable of an automatic task. | `ch6/test_illegal_force_automatic_variable` |
| 7.12.3, 11.4.8 | Accepts `a.and with (real'(item))` on an int array, although the bitwise AND of and() is not defined for the real type of the with expression. | `ch7/test_illegal_reduction_and_with_real_expression` |
| 8.19 | Accepts a second assignment to an instance constant (`k` or `size`) in the constructor. | `ch8/test_illegal_instance_constant_assigned_twice`, `ch8/test_illegal_const_property_assigned_twice` |
| 8.19 | Accepts `const static int limit;` (an instance constant declared static) assigned in the constructor. | `ch8/test_illegal_const_static_instance_constant` |
| 11.5.1 | Accepts `v[0:3]` for `logic [7:0] v` and runs the design. The first expression of a non-indexed part-select shall address a more significant bit than the second, so the design is illegal. | `ch11/test_illegal_part_select_reversed_bounds` |
| 19.5.2 | Accepts `bins others[] = default sequence;`. | `ch19/test_illegal_cg_default_sequence_array` |
| 19.8.1 | Accepts `option.weight = w;` where `w` is a formal argument of the overridden sample method. | `ch19/test_illegal_cg_sample_arg_in_option` |
| 28.3.5 | Accepts a gate instance array name declared twice with two ranges (`t_nand[0:1] (...), t_nand[2:3] (...)`) without an error; one instance name may have only one range. | `ch28/test_illegal_gate_array_split_range` |
| 26.3 | Accepts a module that imports a package declared later in the same source file; the package has to be compiled before the importing scope. | `ch26/test_illegal_package_imported_before_compiled` |
| 26.3 | Accepts explicit imports of `width` from two different packages in one scope. | `ch26/test_illegal_package_explicit_import_two_packages` |
| 26.3 | Accepts an explicit import of `width` into a scope that declares `width` itself. | `ch26/test_illegal_package_explicit_import_local_name` |
| 24.3, 3.14.2.2 | Accepts a later timeunit in a program that does not match the first one, and a timeprecision among the program items that repeats nothing. | `ch24/test_illegal_program_timeunit_mismatch`, `ch24/test_illegal_program_timeprecision_after_item` |
| 29.3.6 | Accepts `-` in the table of a combinational UDP, which 29.3.6 allows only in the output field of a sequential UDP. (Icarus Verilog 13.0 stops on an internal assertion.) | `ch29/test_illegal_udp_hyphen_combinational` |
| 29.7 | Accepts a begin-end block with two assignments as the initial statement of a UDP. | `ch29/test_illegal_udp_initial_block` |
| 35.5.4 | Accepts an import declaration with a ref formal (only the link step fails for the missing C function). | `ch35/test_illegal_dpi_import_ref_formal` |
| 35.5.4 (footnote 25) | Accepts `import "DPI-C" function :initial int c_f();` in a module. | `ch35/test_illegal_dpi_import_override_specifier` |
| 35.5.2 | Accepts a pure imported function with an output argument. | `ch35/test_illegal_dpi_pure_function_output` |

<a id="両リリースとも結果"></a>

### Both releases: results

| Clause | What it does | Tests |
| --- | --- | --- |
| 3.13 | Rejects a `specparam` in a specify block that has the same name as a module item, as a redefinition. 3.13 f) lists specify blocks as having their own name space, which reads as allowing it. slang rejects it too, so the suite accepts either reading and no test depends on it. | none; see the comment in `ch3/test_element_and_block_name_spaces` |
| 26.3 | A reference to `y` written before `import lv::y;` gives `lv::y` (7) instead of the compilation-unit `y` (400): an explicit import makes the name locally visible only after it. Verilator also binds `w_first` to the later local `w` (30 instead of 300). | `ch26/test_package_local_visibility` |

<a id="両方のリリース受理される規格違反の設計"></a>

### Both releases: illegal designs that it accepts

| Clause | What it does | Tests |
| --- | --- | --- |
| 6.12, 11.3.1 | Accept `r % 2.0` with a real `r` (Verilator with warnings only). | `ch6/test_illegal_real_operand_modulus` |
| 6.20.5 | Both accept a reference to a module-body specparam (`$display("%0d", tHold)` in an initial block) on a line before its declaration and print 5; a specparam declared outside a specify block shall be declared before it is referenced. | `ch6/test_illegal_specparam_used_before_declaration` |
| 6.21 | Both accept `assign w = da[0];`, a continuous assignment that reads an element of a dynamic array; such references are limited to procedural blocks. | `ch6/test_illegal_continuous_assign_reads_dynamic_element` |
| 27.4, 27.6 | Both accept `genblk1[1].x`, a hierarchical reference from the module into an unnamed loop generate block; such declarations can be referenced only from within the hierarchy of that block, and genblk\<n\> is a name for external interfaces only. | `ch27/test_illegal_generate_unnamed_loop_block_reference` |
| 29.3.4 | Accept a combinational UDP entry `x x : 1;` whose inputs are all x and whose output is not x (29.3.4 requires x). | `ch29/test_illegal_udp_all_x_entry_not_x` |
| 29.3.6 | Accept a value change (01) in the current state field of a sequential UDP entry; Table 29-1 permits (vw) only in input fields. | `ch29/test_illegal_udp_value_change_in_state_field` |
| 29.7, 29.3 | Accept `initial q = 2;` in a UDP; init_val allows only 1'b0, 1'b1, 1'bx (and the uppercase forms), 1 and 0. | `ch29/test_illegal_udp_initial_value_two` |
| 30.4.1 | Accept a module path whose source is an input port declared `input var logic a` (a variable); 30.4.1 requires the source to be a net. | `ch30/test_illegal_specify_path_source_variable_port` |
| 33.4.1.1 | Both accept a config whose design statement names another config. (Icarus skips config declarations.) | `ch33/test_illegal_config_design_is_config` |

<a id="2026-10-24ギャップテストによる追加事例第2回"></a>

## Cases added by the 2026-10-24 gap tests, second run

The second run of tests for open requirements (see its [result report](gap-tests-2-20261024.en.md)) shows the following differences, again taken from the notes of the writers and checked by the independent reviewers. Most of its tests are illegal designs, so most rows are designs that a release accepts. Constructs that a release rejects or does not support, rejections for another reason, internal faults, missing header constants and Verilator's two-state values are left out, as above.

<a id="icarus-verilog-130-結果-2回目の実行"></a>

### Icarus Verilog 13.0: results (second run)

| Clause | What it does | Tests |
| --- | --- | --- |
| 6.16 | String'(k) with k = 32'h0000_4142 keeps the two zero bytes (prints two blanks before AB); 6.16 removes "\0" characters, giving "AB". | `ch6/test_illegal_string_assigned_int_without_cast` |
| 8.14, 8.20 | A call of a virtual method through a base-class handle that holds a derived object runs the base version (b.virt_get() gives 12, not 54). Same kind of difference as the one already listed for test_typed_constructor_into_base_handle. | `ch8/test_base_handle_redeclared_members_and_virtual_dispatch` |
| 16.3 | Skips immediate `cover` statements: the expression is not evaluated (a function in it is never called) and the pass statement never runs, also when the expression is true. | `ch16/test_immediate_cover_pass_statement` |
| 24.2, 4.4 | Runs a program initial that wakes at the same time as a module before the module's active-region statements and before the NBA update (prints b=0 first) | `ch24/test_program_reactive_region_after_nba` |
| 28.5, 6.7.1 | Buf or not whose input is the constant 1'bz or an undriven net gives z; Table 28-4 gives x, and a net takes the value of its drivers (6.7.1). With a variable holding z as input it gives x. | `ch28/test_buf_not_constant_z_and_undriven_input` |
| 38.37 | vpi_user.h declares the tfname field of t_vpi_systf_data as const char * instead of PLI_BYTE8 *. | `ch38/test_vpi_systf_data_structure` |

<a id="icarus-verilog-130受理する違法デザイン2回目"></a>

### Icarus Verilog 13.0: illegal designs that it accepts (second run)

| Clause | What it does | Tests |
| --- | --- | --- |
| 3.12.1 | Accepts `import $unit::*;` and runs the design; the compilation-unit scope has no name and cannot be imported. | `ch3/test_illegal_unit_scope_import` |
| 5.9.1 | Accepts "\x4z" (reads \x4 and then z); z can be neither an escape digit nor the character after a one-digit \x escape. | `ch5/test_illegal_string_hex_escape_z_digit` |
| 5.12 | Accepts an attribute whose value expression `1 + (* inner *) 2` contains an attribute instance. | `ch5/test_illegal_attribute_value_contains_attribute` |
| 6.9.1 | Accepts a vector range bound with an x bit. | `ch6/test_illegal_vector_range_x_bound` |
| 6.9.1 | Accepts a vector range bound with z bits. | `ch6/test_illegal_vector_range_z_bound` |
| 6.9.1 | Accepts a real parameter as a vector range bound. | `ch6/test_illegal_vector_range_real_bound` |
| 6.20.2, 6.22.3 | Accepts an int literal as the value of an enum-typed parameter, which is not assignment compatible. | `ch6/test_illegal_enum_parameter_assigned_int` |
| 6.20.2, 6.22.3 | Accepts an int literal overriding an enum-typed parameter. | `ch6/test_illegal_enum_parameter_overridden_with_int` |
| 7.4.2 | Accepts an unpacked dimension bound with an x bit. | `ch7/test_illegal_unpacked_range_x_bound` |
| 7.4.2 | Accepts an unpacked dimension bound with a z bit. | `ch7/test_illegal_unpacked_range_z_bound` |
| 8.4 | Accepts == between handles of unrelated classes and the increment b++ of a class handle. | `ch8/test_illegal_class_handle_equality_unrelated_classes`, `ch8/test_illegal_class_handle_increment` |
| 8.7 | Accepts a constructor declared `static function new()` (checked with the legal control call removed). | `ch8/test_illegal_static_constructor` |
| 8.7 | Accepts a constructor declared `virtual function new()`. | `ch8/test_illegal_virtual_constructor` |
| 12.5 | Accepts two default items in one case statement. | `ch12/test_illegal_case_two_default_items` |
| 13.4.3 | Accepts a call, in a constant expression, of a function declared in a generate block. | `ch13/test_illegal_constant_function_in_generate_block` |
| 22.2、22.7 | Accepts a `` `timescale `` directive whose precision is on the next line. | `ch22/test_illegal_directive_split_across_lines` |
| 22.14 | Accepts a `` `begin_keywords `` version specifier that it does not recognize, with a warning only. | `ch22/test_illegal_begin_keywords_unknown_version` |
| 23.3.2.4 | Accepts .* twice in one port list. | `ch23/test_illegal_wildcard_port_connection_twice` |
| 23.10.2.2 | Accepts a parameter assigned twice by name in one parameter value assignment. | `ch23/test_illegal_named_parameter_assigned_twice` |
| 26.4 | Accepts the same in a program header. | `ch26/test_illegal_program_header_import_without_port_list` |
| 26.6 | Accepts a named export from a package that the exporting package does not import. | `ch26/test_illegal_export_named_from_package_not_imported` |
| 30.4.4.3 | Accepts edge-sensitive paths that reference the destination as a part-select and a bit-select. | `ch30/test_illegal_specify_edge_path_part_and_bit_select` |
| 30.4.4.4 | Accepts an edge-sensitive ifnone path. | `ch30/test_illegal_ifnone_edge_sensitive_path` |

<a id="verilator-5052-結果-2回目の実行"></a>

### Verilator 5.052: results (second run)

| Clause | What it does | Tests |
| --- | --- | --- |
| 3.3, 30.4.1, 30.5.1 | Ignores the module path delay of a specify block, so the buffered output follows its input at once instead of after the rise delay 3 and fall delay 5. | `ch3/test_module_contains_specify_block` |
| 3.14, 3.14.1 | Does not round a delay to the time precision of its module: #1.26 with 1ns/1ns waits 1.26 ns (expected 1 ns), with 10ns/1ns 12.6 ns (13 ns), #0.0237 and #0.0251 with 1us/10ns 23.7 ns and 25.1 ns (20 ns and 30 ns) | `ch3/test_delay_scaled_by_unit_rounded_by_precision` |
| 3.14.3, 37.10 (detail 7), 38.6 | vpi_get(vpiTimeUnit, NULL) returns -9 (the precision of the top module) instead of the simulation time unit (-13, -14, -15); vpiTimePrecision of NULL is right. | `ch3/test_global_precision_from_timeprecision`, `ch3/test_global_precision_from_timescale`, `ch3/test_global_precision_from_timeunit_slash` |
| H.9.3 | svGetScopeFromName returns NULL for the name of a generate block scope (gb[0], also gb of an if-generate) that declares DPI imports and exports. | `ch35/test_dpi_context_scope_of_declaration` |
| H.9.3 | svPutUserData returns 0 instead of -1 for a NULL user data pointer and for a NULL scope. | `ch35/test_dpi_put_user_data_error_result` |
| H.12.3, H.12.4, H.12.5 | svGetArrElemPtr and svPutBitArrElemVecVal with four indices on a four-dimensional open array reach no element (NULL, a warning, nothing written); one to three indices work. | `ch35/test_dpi_open_array_variadic_indexing` |
| 12.4.2 | Executes no branch of a unique if in a function when two conditions are true (f_if(1,1) gives 0) | `ch12/test_unique_violation_in_function_comb_callers` |
| 12.5.4, 12.5, 12.5.3 | Evaluates the case-inside item expressions more than once and after the matching item (trace Eabcab instead of Eab; unique case evaluates items 2 to 3 times) | `ch12/test_case_inside_evaluation_order_by_qualifier` |
| 16.5, 16.12 | The disable condition of a_dis does not see d set by a nonblocking assignment in the time step of the tick (NBA region, before the Observed region): the attempt at 10 fails instead of being disabled. The sampled values, the clock gating and the immediate/concurrent difference agree with the standard. | `ch16/test_assertion_observed_region_values` |
| 16.9.2, 16.7 | Cover sequence: start ##1 a[*] ##1 b and a[*0:$] miss the match with zero repetitions (25), and start ##[*] b / ##[0:$] b report no match at all (expected 15 25 45). [+], [*2], ##[+] agree with the standard. | `ch16/test_sequence_repetition_and_delay_shorthands` |
| 16.9.3, 16.14.6, 16.14.1 | With a default clocking on clk2, $past(v) in always @(posedge clk) uses the default clocking instead of the clock inferred from the procedure (prints 2, 4, 6 instead of 1, 3, 5); the action block output also comes before the displays of the always procedure in the same time step. | `ch16/test_sampled_function_clock_inference` |
| 16.12 | A disable iff condition that is true only between clock ticks (rst high at 238 and 239, inside the attempt from 225 to 245) does not disable the attempt, which fails at 245; Verilator tests the condition only at ticks. | `ch16/test_disable_iff_attempt_interval` |
| 24.2, 4.4 | Runs program statements like module statements (the program sees b=0 before the NBA update) | `ch24/test_program_reactive_region_after_nba` |
| 25.3.2, 6.6.3 | A wor net of an interface driven by continuous assignments in two modules through interface ports takes only one driver: w=0 at 31 with d1=0, d0=1 (expected 1) | `ch25/test_interface_port_default_ref_and_inout_access` |
| 33.2, 33.4.1.3 | Applies an instance rule for top.m2.u_leaf to every instance of the same parent module (m1.u_leaf too) | `ch33/test_config_binding_descends_through_children` |
| 35.5.3, H.9.2 | A context import called through a hierarchical name (u2.c_where() from the top module, also for interface and generate block imports) runs with the caller's scope instead of the scope of its declaration, so an export of the declaring scope is not found without svSetScope. | `ch35/test_dpi_context_scope_of_declaration` |
| 38.36.2 | vpi_register_cb returns a handle for a cbAfterDelay callback whose time type is vpiSuppressTime and for one whose time pointer is NULL ('failed registrations: 0 of 2'), although both are errors for which no callback is created. | `ch38/test_vpi_pli_error_callback_counts_failed_calls` |

<a id="verilator-5052受理する違法デザイン2回目"></a>

### Verilator 5.052: illegal designs that it accepts (second run)

| Clause | What it does | Tests |
| --- | --- | --- |
| 3.11, 29.3 | Accepts a gate instance inside the body of a user-defined primitive. | `ch3/test_illegal_udp_contains_gate_instance` |
| 3.12.1 | Accepts a simple-name reference to a compilation-unit variable declared after the referring module. | `ch3/test_illegal_unit_scope_forward_reference` |
| 3.14 | Accepts `timeunit 10ps; timeprecision 100ps;` (precision coarser than the unit) and runs the design. | `ch3/test_illegal_timeprecision_coarser_than_timeunit` |
| 5.13, 13.4.1 | Accepts `s.toupper[0]`, a built-in method call without parentheses used as an implicit variable. | `ch5/test_illegal_method_implicit_variable_without_parentheses` |
| 6.3.2 | Accepts a drive strength in a net declaration without a continuous assignment. | `ch6/test_illegal_drive_strength_without_assignment` |
| 6.7 | Accepts wire scalared without a packed dimension. | `ch6/test_illegal_scalared_net_without_packed_dimension` |
| 6.7 | Accepts wire vectored without a packed dimension. | `ch6/test_illegal_vectored_net_without_packed_dimension` |
| 6.16 | Accepts a real variable as the multiplier of a string replication; it has to be integral. | `ch6/test_illegal_string_replication_real_multiplier` |
| 6.18 | Accepts a variable declared with box_c::item_t while box_c is an incomplete forward type. | `ch6/test_illegal_forward_type_scope_prefix_in_variable` |
| 6.19.2 | Accepts the enum name range dead[0], whose count has to be positive. | `ch6/test_illegal_enum_name_range_zero_count` |
| 6.20.3 | Accepts a class property declared with C::item_t, selected through the type parameter C. | `ch6/test_illegal_type_parameter_scope_prefix_in_variable` |
| 6.20.7 | Accepts a $-valued parameter in a queue select q[P] and as an operand of P + 1. | `ch6/test_illegal_dollar_parameter_in_ordinary_expression`, `ch6/test_illegal_dollar_parameter_in_queue_select` |
| 6.24.1 | Accepts the size cast 4'(r) of a real variable; the expression of a size cast has to be integral. | `ch6/test_illegal_size_cast_of_real` |
| 7.2, 6.8 | Accepts a packed dimension after a struct without packed. | `ch7/test_illegal_unpacked_struct_packed_dimension` |
| 7.2, 6.8 | Accepts a packed dimension after a union without packed or soft. | `ch7/test_illegal_union_packed_dimension_without_qualifier` |
| 7.2 | Accepts the rand qualifier on members of a packed structure and of an unpacked union. | `ch7/test_illegal_rand_member_in_packed_struct`, `ch7/test_illegal_rand_member_in_union` |
| 7.2.2 | Accepts a member default value in an unpacked structure that has a union member. | `ch7/test_illegal_union_holding_struct_member_default` |
| 7.3 | Accepts a string member in an untagged union. | `ch7/test_illegal_string_in_untagged_union` |
| 7.4.6 | Accepts an unpacked array as an operand of +. | `ch7/test_illegal_unpacked_array_in_integer_expression` |
| 7.8, 7.8.2, 7.8.4 | Accepts an int index for a string-indexed array, real and shortreal indices for an int-indexed array, and an index type that declares an enum or a packed structure. | `ch7/test_illegal_string_index_with_int` |
| 7.10 | Accepts the queue bound -1. | `ch7/test_illegal_queue_bound_negative` |
| 7.12.2 | Accepts sort() without a with clause on an array of unpacked structures, and with the with expression item of unpacked structure type. | `ch7/test_illegal_sort_with_struct_expression`, `ch7/test_illegal_sort_without_with` |
| 8.3 | Accepts virtual virtual, :final on a pure virtual method, :initial on a method of an interface class and :final on a function outside a class. | `ch8/test_illegal_class_method_virtual_twice`, `ch8/test_illegal_override_specifier_in_interface_class`, `ch8/test_illegal_override_specifier_outside_class`, `ch8/test_illegal_pure_virtual_method_final`, `ch9/test_illegal_override_specifier_in_interface_class` |
| 8.4 | Accepts a class handle compared with an int by ==, handles compared with \<, and the increment of a chandle. | `ch8/test_illegal_chandle_increment`, `ch8/test_illegal_class_handle_equality_with_int`, `ch8/test_illegal_class_handle_relational_operator` |
| 8.23 | Accepts a class property declared with T::nib_t, a type selected through the type parameter T. | `ch8/test_illegal_type_parameter_scope_prefix_in_variable_declaration` |
| 8.24 | Accepts a default argument added in an out-of-block header. | `ch8/test_illegal_extern_default_not_in_prototype` |
| 8.24 | Accepts an out-of-block return type declared in the class without the class scope qualifier. | `ch8/test_illegal_extern_return_type_without_class_scope` |
| 8.26 | Accepts a class declared inside an interface class. | `ch8/test_illegal_interface_class_nested_class` |
| 8.26.2 | Accepts `interface class bad_if implements a_if;`. | `ch8/test_illegal_interface_class_implements_interface` |
| 8.26.2 | Accepts an interface class that extends a (non-interface) class. | `ch8/test_illegal_interface_class_extends_class` |
| 8.26.6.1 | Accepts one method implementing two same-name interface methods with different return types. | `ch8/test_illegal_interface_method_conflict_return_types` |
| 8.26.6.1, 8.20 | Accepts an implementation of an interface method that is not a valid override of the inherited virtual method of the same name. | `ch8/test_illegal_interface_method_conflict_with_inherited` |
| 8.26.7 | Accepts a virtual class that implements an interface class and neither implements nor redeclares one of its methods. | `ch8/test_illegal_virtual_class_leaves_interface_method_undeclared` |
| 8.26.8 | Accepts a non-constant default argument value (a compilation-unit variable) of an interface class method. | `ch8/test_illegal_interface_method_default_not_constant` |
| 9.7 | Accepts a class that extends the built-in class process. | `ch9/test_illegal_class_extends_process` |
| 9.7 | Accepts new for a variable of the built-in class process. | `ch9/test_illegal_new_process_object` |
| 10.2 | Accepts a continuous assignment to a bit-select of a net with a variable index. | `ch10/test_illegal_continuous_assign_nonconstant_bit_select` |
| 10.3.2 | Accepts a continuous assignment to a variable that is declared after it. | `ch10/test_illegal_continuous_assign_variable_declared_after` |
| 10.3.2, 6.5 | Accepts two continuous assignments to the same variable. | `ch10/test_illegal_variable_two_continuous_assignments` |
| 10.6.2 | Accepts a force of a bit-select of a variable. | `ch10/test_illegal_force_variable_bit_select` |
| 10.10.3, 10.8 | Accepts an unpacked array concatenation {a1, b} as the default item of an assignment pattern. | `ch10/test_illegal_unpacked_concat_in_default_pattern_item` |
| 10.11 | Accepts an alias of a wand net to a wor net. | `ch10/test_illegal_alias_wand_to_wor` |
| 11.3.6 | Accepts an assignment operator in an event expression and in the right-hand side of a procedural continuous assignment. | `ch11/test_illegal_assignment_operator_in_event_expression`, `ch11/test_illegal_assignment_operator_in_procedural_assign` |
| 11.4.12 | Only warns (WIDTHCONCAT) on an unsized constant in a concatenation. | `ch11/test_illegal_unsized_constant_in_concatenation` |
| 11.4.12.1 | Accepts a replication in an assignment left-hand side and in an output port connection. | `ch11/test_illegal_replication_on_assignment_lhs`, `ch11/test_illegal_replication_to_output_port` |
| 11.4.13 | Accepts class handles as the bounds of an inside range. | `ch11/test_illegal_inside_range_of_class_handles` |
| 11.4.14 | Accepts a 24-bit stream assigned to a 16-bit shortint, and a stream assigned to a real variable. | `ch11/test_illegal_stream_into_narrower_fixed_target`, `ch11/test_illegal_stream_into_real_target` |
| 11.4.14.3 | Accepts a real source of an unpack, and a 16-bit source for a 24-bit unpack target. | `ch11/test_illegal_unpack_from_real_source`, `ch11/test_illegal_unpack_source_too_short` |
| 12.4.2 | Accepts a unique/unique0/priority keyword written after an else of a qualified if-else-if series. | `ch12/test_illegal_priority_if_second_else_unique_if`, `ch12/test_illegal_unique0_if_else_priority_if`, `ch12/test_illegal_unique_if_else_unique0_if` |
| 12.7.1 | Accepts a for-loop initialization that assigns an existing variable and then declares a local one. | `ch12/test_illegal_for_init_declares_after_existing` |
| 12.7 (footnote 18), 6.23 | Accepts a for-loop variable declared with a type reference without var. | `ch12/test_illegal_for_type_reference_without_var` |
| 12.7 (footnote 18), 6.23 | Accepts a module-level declaration with a type reference and neither a net type keyword nor var. | `ch12/test_illegal_net_type_reference_without_net_type` |
| 13.3.2 | Accepts a force whose expression reads a variable of an automatic task. | `ch13/test_illegal_automatic_task_variable_in_force_expression` |
| 13.3.2 | Accepts an automatic task variable in the intra-assignment event control of a nonblocking assignment. | `ch13/test_illegal_automatic_task_variable_in_nonblocking_event` |
| 14.5 | Accepts a non-lvalue expression (a + b, a & b) for a clocking output or inout signal. | `ch14/test_illegal_clocking_inout_expression_not_lvalue`, `ch14/test_illegal_clocking_output_expression_not_lvalue` |
| 14.5, 11.3.6 | Accepts (ASSIGNEQEXPR warning) an assignment operator in the expression of a clocking input. | `ch14/test_illegal_clocking_input_expression_with_assignment` |
| 14.16.2 | Accepts a procedural continuous assign to a variable associated with an output clockvar. | `ch14/test_illegal_clocking_output_variable_procedural_assign` |
| 14.16.2 | Accepts a force of a variable associated with an output clockvar. | `ch14/test_illegal_clocking_output_variable_force` |
| 16.8 | Accepts a cycle formed by an actual argument that instantiates a sequence whose body instantiates the first. | `ch16/test_illegal_sequence_cycle_through_instance_actual` |
| 16.9.2 | Accepts goto repetition applied to a Boolean expression with an attached match item. | `ch16/test_illegal_repetition_goto_on_match_item` |
| 16.9.4 | Accepts $rising_gclk in a design without global clocking. | `ch16/test_illegal_global_clock_future_function_without_global_clocking` |
| 16.12 | Accepts a disable condition that refers to a local variable of the property (int v = 0; disable iff (v != 0)). | `ch16/test_illegal_property_disable_iff_local_variable` |
| 16.12.2, 16.12.22 | Accepts b[*0:2], which admits an empty match, as the consequent sequence property. | `ch16/test_illegal_plain_sequence_property_empty_match` |
| 22.4 | Accepts a declaration after the file name on an `` `include `` line. | `ch22/test_illegal_include_line_trailing_code` |
| 22.7 | Accepts `` `timescale `` inside a module. | `ch22/test_illegal_timescale_inside_module` |
| 22.8 | Accepts `` `default_nettype `` inside a module. | `ch22/test_illegal_default_nettype_inside_module` |
| 23.2.2.2 | Accepts an initializer on an output port of a net type. | `ch23/test_illegal_ansi_output_net_port_initialized` |
| 23.2.2.2 | Accepts a port list that mixes non-ANSI and ANSI port declarations. | `ch23/test_illegal_mixed_ansi_and_nonansi_ports` |
| 23.2.2.4 | Accepts a default value on a non-ANSI input port declaration. | `ch23/test_illegal_nonansi_input_port_default` |
| 23.2.4 | Accepts a repeated timeprecision that does not match the first one. | `ch23/test_illegal_interface_timeprecision_repeat_mismatch` |
| 23.2.4 | Accepts a repeated timeunit that does not match the first one. | `ch23/test_illegal_module_timeunit_repeat_mismatch` |
| 23.2.4 | Accepts a timeunit in a package that is not its first item. | `ch23/test_illegal_package_timeunit_item_without_previous` |
| 23.2.4 | Accepts a timeunit in a program that is not its first item. | `ch23/test_illegal_program_timeunit_item_without_previous` |
| 23.3.2.3 | Accepts a .name connection to a variable declared later in the module. | `ch23/test_illegal_implicit_name_port_declared_later` |
| 23.3.3.2 | Accepts a procedural assignment to a variable connected to a variable output port. | `ch23/test_illegal_output_port_variable_procedural_write` |
| 23.3.3.2 | Accepts a continuous assignment to a variable in a concatenation connected to a variable output port. | `ch23/test_illegal_output_port_concat_continuous_write` |
| 23.9 | Accepts a buf instance with the name of its output net. | `ch23/test_illegal_scope_gate_named_as_output_net` |
| 23.10.2.2 | Accepts #(.A(5), 6), a mixture of named and ordered parameter assignments. | `ch23/test_illegal_parameter_assignment_named_then_ordered` |
| 23.10.2.2 | Accepts a named parameter assignment .D without parentheses. | `ch23/test_illegal_named_parameter_without_parentheses` |
| 23.11 | Accepts binding a module into an interface (only interface or checker instantiations are allowed) | `ch23/test_illegal_bind_module_into_interface` |
| 23.11 | Accepts a type-parameter override whose type name means different types in the bind scope and in the target. | `ch23/test_illegal_bind_type_override_not_matching` |
| 25.3 | Accepts a hierarchical interface port actual through an instance array element or a generate block. | `ch25/test_illegal_interface_port_actual_through_instance_array` |
| 25.7 | Accepts a call that relies on a default argument value through a modport that imports the task by name only (a full prototype is required) | `ch25/test_illegal_modport_import_default_argument_without_prototype` |
| 25.7 | Accepts a call with arguments bound by name through a modport that imports the task by name only (a full prototype is required) | `ch25/test_illegal_modport_import_named_binding_without_prototype` |
| 25.7, 6.22.1 | Accepts a modport import prototype with one argument fewer than the declaration, and one whose argument type bit signed [0:31] does not match int. | `ch25/test_illegal_modport_prototype_argument_count` |
| 25.9 | Accepts a virtual interface of an interface with a hierarchical reference outside its body or with an interface port. | `ch25/test_illegal_virtual_interface_with_outside_reference` |
| 25.9 | Accepts a continuous assignment that reads a component through a virtual interface, and a procedural assignment to an interface net through a virtual interface. | `ch25/test_illegal_virtual_interface_component_in_continuous_assign` |
| 26.2 | Accepts a net declaration assignment in a package. | `ch26/test_illegal_package_net_declaration_assignment` |
| 26.5, 26.6 | Accepts the import conflicts of Table 26-1 (explicit import of a name already imported from another package or declared locally; a local declaration or explicit import after a wildcard reference) and a local declaration after a named export imported the name. | `ch26/test_illegal_export_named_imports_candidate`, `ch26/test_illegal_search_order_explicit_import_from_second_package` |
| 27.3 | Accepts a buf gate instance in a generate block of an interface. | `ch27/test_illegal_generate_interface_block_gate` |
| 30.4.3, 30.4.4.4 | Accepts a parallel edge-sensitive path to a vector or part-select destination, and an edge-sensitive ifnone path. | `ch30/test_illegal_edge_parallel_path_vector_destination`, `ch30/test_illegal_ifnone_edge_sensitive_path` |
| 30.4.4.3 | Accepts repeated edge-sensitive paths with the same edge and condition, and paths that reference the destination as a part-select and a bit-select. | `ch30/test_illegal_specify_edge_path_part_and_bit_select`, `ch30/test_illegal_specify_edge_path_same_edge_and_condition` |
| 31.2 | Accepts a $display call in a specify block. | `ch31/test_illegal_system_task_in_specify_block` |

<a id="両リリースの結果2回目"></a>

### Both releases: results (second run)

| Clause | What it does | Tests |
| --- | --- | --- |
| 38.36.3, 20.10 | A cbError callback registered from vlog_startup_routines is never called for the run-time errors that $error generates ('cbError calls: 0'); both accept the registration. | `ch38/test_vpi_error_callback_runtime_errors` |

<a id="両方のリリース受理される規格違反の設計2回目"></a>

### Both releases: illegal designs that it accepts (second run)

| Clause | What it does | Tests |
| --- | --- | --- |
| 3.12.1 | Both accept `$unit::name` for a compilation-unit variable declared after the reference; `$unit::` adds no forward referencing. | `ch3/test_illegal_unit_prefix_forward_reference` |
| 3.14.2.3 | Only warn when one module declares timeunit or timeprecision and another has no time unit from any source; 3.14.2.3 makes it an error. | `ch3/test_illegal_time_unit_specified_only_in_some_elements` |
| 5.9.1 | Accept "\1z" (read \1 and then z); z can be neither an octal escape digit nor the character after a shorter octal escape. | `ch5/test_illegal_string_octal_escape_z_digit` |
| 6.16 | Accept an int variable assigned to a string variable without a cast. | `ch6/test_illegal_string_assigned_int_without_cast` |
| 6.16 | Accept an int operand inside a string replication {2{s, k}}. Since 2026-11-08 the suite accepts either reading and no test depends on it; see [a string replication operand read two ways](#string-replication-int-operand). | none |
| 6.18 | Accept a forward enum typedef whose final definition is a structure, a forward typedef defined only inside a generate block, and a forward typedef never defined. | `ch6/test_illegal_forward_enum_defined_as_struct`, `ch6/test_illegal_forward_typedef_defined_in_generate_block`, `ch6/test_illegal_forward_typedef_never_defined` |
| 7.10 | Both accept the queue bound 0, which is not positive. | `ch7/test_illegal_queue_bound_zero` |
| 8.3 | Accept protected local, rand randc and static static in one property declaration. | `ch8/test_illegal_class_property_protected_and_local`, `ch8/test_illegal_class_property_rand_and_randc`, `ch8/test_illegal_class_property_static_twice` |
| 10.6.2 | Both accept a force of a variable whose bits are driven by a mixture of continuous and procedural assignments. | `ch10/test_illegal_force_mixed_driven_variable` |
| 13.3.2 | Accept $dumpvars of an automatic task variable. | `ch13/test_illegal_automatic_task_variable_dumped` |
| 13.4.3 | Accept a constant function that calls a constant function in the range of a local declaration. | `ch13/test_illegal_constant_function_call_in_constant_context` |
| 13.4.3 | Accept a constant function call evaluated with a parameter declared after the call. | `ch13/test_illegal_constant_function_parameter_after_call` |
| 13.4.3 | Accept a call, in the initial value of a localparam, of a function that contains an (empty) fork-join_none. | `ch13/test_illegal_constant_function_contains_fork` |
| 13.5 | Accept a + b as the actual of an output argument (Icarus prints "I give up on task port" but completes) | `ch13/test_illegal_output_argument_not_lvalue` |
| 22.12 | Accept a line comment on the same line as `` `line ``. | `ch22/test_illegal_line_directive_trailing_comment` |
| 22.14 | Accept a `` `begin_keywords `` without a matching `` `end_keywords ``. | `ch22/test_illegal_begin_keywords_without_end` |
| 22.14 | Accept an `` `end_keywords `` without a matching `` `begin_keywords `` (Icarus Verilog with a warning only). | `ch22/test_illegal_end_keywords_without_begin` |
| 22.14 | Accept `` `begin_keywords `` between module items. | `ch22/test_illegal_begin_keywords_inside_module` |
| 23.3.2.3, 23.3.3.7 | Accept a .name connection between a wor net and a wand port (warning pair of Table 23-1), which is an error for .name. | `ch23/test_illegal_implicit_name_port_dissimilar_net_types` |
| 25.3, 26.4 | Accept an ANSI header whose package import is followed by neither a parameter port list nor a port list. | `ch25/test_illegal_interface_header_import_without_port_list`, `ch26/test_illegal_module_header_import_without_port_list` |
| 26.2 | Accept a package function that reads a module variable by a hierarchical name, or an item of the compilation-unit scope. | `ch26/test_illegal_package_hierarchical_reference_to_module`, `ch26/test_illegal_package_refers_to_unit_scope_item` |
| 30.4.4.4 | Accept an ifnone path and an unconditional simple path for the same module path. | `ch30/test_illegal_specify_ifnone_with_unconditional_path` |
| 30.7.4.1 | Accept a pulse style declaration for an output that already appeared in a path declaration. | `ch30/test_illegal_pulsestyle_ondetect_after_path`, `ch30/test_illegal_pulsestyle_onevent_after_path` |
| 31.7 | Accept a timing check condition that combines two conditioning signals inside the specify block. | `ch31/test_illegal_timing_condition_two_signals` |

<a id="標準ではなく両リリースに従う予期出力を持つテスト"></a>

## A test whose expected output followed both releases rather than the standard

The comparison with nvc and Lyra (2026-10-24) found one test whose expected output had been recorded with both releases but follows neither the cited clause nor the simulators that are not its oracles. Its expected output now follows the standard: `:oracle:` is `spec` alone, and the test keeps the standard's case, in which the load has to warn and leave the memory unchanged.

| Clause | What the test expects, and what the standard says | Outputs | Test |
| --- | --- | --- | --- |
| 21.4, 21.4.3 | `$readmemh(file, m, 2, 5)` on `logic [7:0] m[0:1][0:2]` is expected to issue a warning and leave every word at `ee`. 21.4 says that start_addr and finish_addr apply to the addresses of the unpacked array, which represent its highest dimension, and 21.4.3 that address entries address only the words of the highest dimension, so 2 and 5 lie outside `[0:1]`. | Icarus Verilog 13.0 and 14.0 and Verilator 5.052: `m[0][2]=11 ... m[1][2]=44`, the former expected output. kirimasim: warns that address 2 of the range is outside the memory and leaves every word `ee`. Lyra 7e2c604b9ab2: `m[0][2]=ee`. nvc does not parse the test. | `ch21/test_readmemh_address_range` |

A later review of the 194 tests with `:oracle: spec` whose result Lyra did not match (2026-10-25) found no further expected output to be wrong, but two tests whose diagnostic regular expression required the format of Icarus Verilog and Verilator, since fixed; see the [review](lyra-disagreement-review-20261025.en.md).

<a id="icarus-2026-10-26の刺激抽出観察を行った"></a>

## Icarus stimulus extraction observation (2026-10-26)

During the SVA reference M0 experiment, Icarus Verilog 13.0 stable aborted while compiling `ch16/test_sequence_first_match` after all concurrent directives and their actions had been removed. The remaining queue argument of `function automatic string times(int q[$])` reached an internal assertion in `draw_eval_function_argument` (`draw_ufunc.c`). This prevents using the otherwise unchanged reporting code in a stimulus-only Icarus run; it is not an evaluation result for the concurrent assertions. No test or expected output was changed. The experiment and its scope are described in [`tools/sva_reference/README.md`](../tools/sva_reference/README.md).

After the user approved two M3 expectation/explanation corrections, both `ch16/test_property_implication_operator_forms` and `ch16/test_zero_repetition_no_sample` were rerun with Icarus Verilog 13.0 stable and Verilator 5.052 (seeds 1 and 73). Icarus rejected the assertion syntax. Verilator rejected the sequence antecedent of followed-by and `[*0]`, respectively. All six results are `known`, not output verification; the separate runs are saved as `coverage/results/sva-m3-corrections-20261026-*.json`. The clause-based corrections and their evidence are described in [`tools/sva_reference/M3_REVIEW.md`](../tools/sva_reference/M3_REVIEW.md).

<a id="2026-10-25-の導入テストによって追加されたケース"></a>

## Cases added by the 2026-10-25 imported tests

<a id="icarus-verilog-130-結果-インポートされたテスト"></a>

### Icarus Verilog 13.0: results (imported tests)

| Clause | What it does | Tests |
| --- | --- | --- |
| 23.3.3.7 (Table 23-1), 28.12.4 | When a port connects a wand or wor net with a supply net, it applies the wired logic of the wand or wor although the strengths differ, and when it connects supply0 with supply1 it keeps both supplies and gives x, where Table 23-1 makes one net of the external net's kind. Six of the merged pairs of the test differ. | `imported/ch23/test_net_port_merge_kinds` |

<a id="generate-default-disable-20261102"></a>

<a id="generateとdefault-disable-iff2026-11-02"></a>

## Generate and default disable iff (2026-11-02)

The 18 selections of `generate_default_disable@1` were executed on fixed versions.
See [design and limits](interaction-verification.en.md#generate-default-disable-scopes),
[Verilator seed 1](../coverage/interaction-results/cross66-gendisable-verilator5052-seed1.json),
[seed 73](../coverage/interaction-results/cross66-gendisable-verilator5052-seed73.json), and
[Icarus 13.0](../coverage/interaction-results/cross66-gendisable-icarus13.json).

- Verilator 5.052: both seeds match five cases and have output differences on 13. In six interclock-pulse cases and six final-clock NBA cases, even the module-scope control action counts differ from the standard-derived expectations. In one before-launch local-default case, pulsing one instance's local condition changes the other instance's observed counts relative to expectations. The internal implementation cause is unverified.
- Icarus Verilog 13.0: all 18 builds reject concurrent assertion or related syntax, so output agreement is unverified.

Only the five matches receive a fixed-Verilator oracle; the other 13 retain standard-derived expectations.
Four successful before-launch controls and six detected SV faults do not qualify those 13 cases.
These are recorded as fixed-version differences here; no upstream Issues were posted.

<a id="distribution-precedence-20261103"></a>

<a id="distと演算子の優先順位2026-11-03"></a>

## Distribution and operator precedence (2026-11-03)

The 31 selections of `distribution_expression_binding@1` were checked on fixed versions.
See [design and limits](interaction-verification.en.md#distribution-expression-binding),
[Verilator seed 1](../coverage/interaction-results/cross67-dist-verilator5052-seed1.json),
[seed 73](../coverage/interaction-results/cross67-dist-verilator5052-seed73.json), and
[Icarus 13.0](../coverage/interaction-results/cross67-dist-icarus13.json).

- Verilator 5.052: both seeds match 19 success-only cases and differ on 12 alternating success/failure cases. Randomize returns one even when every candidate's total weight is zero. Clause 18.5.3 excludes candidates with zero total weight, leaving no solution here; expectations require failure and value retention. The internal implementation cause is unverified.
- Icarus Verilog 13.0: all 31 builds are rejected, so output agreement is unverified.

Only the 19 matches receive a fixed-Verilator oracle; original failure expectations and candidate sets are unchanged.
Failure observed with an auxiliary independent contradiction does not qualify all-zero-weight failure itself or first-failure observations.
Singleton ranges and unique solutions do not verify multi-value range probability ratios or statistical distribution conformance.
These fixed-version differences are recorded here; no upstream Issues were posted.

<a id="aggregate-event-lifetime-2026-11-03"></a>

<a id="2026-11-03構造体内イベントと自動タスクの寿命"></a>

## 2026-11-03: aggregate events and automatic task lifetime

The 18 `aggregate_event_lifetime@1` cases combine whole-structure copying and automatic-scope lifetime with alias release, delayed wait registration and multiple calls.
Fixed Verilator 5.052 rejects every build in both seeds because event assignment is unsupported; fixed Icarus 13.0 also rejects every build. No fixed-release oracle is added.
kirimasim `50f1f77b8c94` parses every input but event-value operations are unsupported on execution.
An independent model checks all 432 rows; successful simulator controls and runtime fault detection remain unconfirmed.
See [design, raw evidence and limits](interaction-verification.en.md#aggregate-event-lifetime). No commercial simulator comparison or external Issue posting was performed.

<a id="sv-dpi-array-queries-2026-11-03"></a>

<a id="2026-11-03svとdpi-cの配列問い合わせ"></a>

## 2026-11-03: SV and DPI-C array queries

Both fixed Verilator 5.052 seeds record 11 pass and eight known results for `sv_dpi_array_queries@1`.
The 11 sized/normalized-packed cases match. Two offset-packed cases report C dimension zero differently from the normalized range.
For an actual `[4:7]`, reported endpoints/direction differ from expected `[3:0]`. The internal cause is unconfirmed.
Six open-packed cases and all 19 fixed Icarus 13.0 cases are build rejections. Expectations are retained; only the 11 matching cases receive oracle entries.
Version 2 of the model (2026-11-12) selects 16 cases. Both seeds record six pass and ten known results: four offset-packed cases differ at C dimension zero and six open-packed cases are build rejections. Pinned Icarus Verilog 13.0 rejects all 16 builds. Only the six matching cases have oracle entries.
kirimasim `50f1f77b8c94` parses every input, but its runner classifies C-backed tests as unsupported before execution.
See [design, controls and raw evidence](interaction-verification.en.md#sv-dpi-array-queries).

<a id="sdf-conditional-paths-2026-11-03"></a>

<a id="2026-11-03条件付きspecifyパスとsdf注釈"></a>

## 2026-11-03: conditional specify paths and SDF annotation

Fixed Icarus 13.0 records three pass and 15 known results for `sdf_conditional_paths@1`.
Plain/ABSOLUTE cases match; rows containing COND/CONDELSE/INCREMENT differ in output values, change counts or times.
Both fixed Verilator 5.052 seeds differ on all 18 cases. Only the three matching plain Icarus cases receive oracle entries.
Three original controls and six SV/SDF mutants execute on fixed Icarus; these do not qualify runtime conditional annotation or addition.
kirimasim `2ffb5dddca04` parses all 18 inputs; the first unsupported feature is conditional paths for 12 cases and $sdf_annotate for six.
See [design, controls and raw evidence](interaction-verification.en.md#sdf-conditional-paths).

<a id="checker-assertion-sampling-2026-11-03"></a>

<a id="2026-11-03checkerとmodule参照のサンプリング"></a>

## 2026-11-03: checker and module-reference sampling

Both fixed Verilator 5.052 seeds record 25 pass and two known results for `checker_assertion_sampling@1`.
Both remaining cases use a one-bit vector, same-slot NBA and explicit clock. In the first period Preponed samples zero and the post-NBA live expectation is one;
both checker and module reference record live zero, while final data at tick 16 is one. The internal cause is unconfirmed.
Agreement between the two is insufficient; independent specification expectations are retained. Only the 25 matching cases receive oracle entries.
Fixed Icarus 13.0 rejects all 27 builds. kirimasim `2ffb5dddca04` parses all inputs but checker instances are unsupported.
See [design, controls and full-output replays](interaction-verification.en.md#checker-assertion-sampling).

<a id="deferred-disable-reports-2026-11-03"></a>

<a id="2026-11-03遅延報告とdisableのスコープ"></a>

## 2026-11-03: deferred reports and disable scopes

Both fixed Verilator 5.052 seeds record 13 pass and 18 known results for `deferred_disable_reports@1`.
Twelve label/outer-cancellation cases and six other changed-payload cases differ; only 13 matching cases receive oracle entries.
Six original stable-payload none/inner/task controls and seven SV faults execute with exit zero; three known replays remain separate.
Those controls do not qualify label cancellation, outer queue flushing or Reactive phase timing.
Fixed Icarus 13.0 records 23 build rejections and eight cover-action count/input-evaluation output differences.

kirimasim `786c94bbeafb` records 26 pass and five new failures, all on nonempty assertion-label cancellation.
Separate complete-output replays preserve all non-target output and target input-evaluation counts while the cancelled target report remains.
Four normal controls pass; an additional empty-target-report cover control is not cancellation evidence. The internal cause is unconfirmed.
Expectations are retained. See [design and raw outputs](interaction-verification.en.md#deferred-disable-reports).

## 2026-11-03: clocking inputs and named-event notifications

The 24 selected Chapter 14×15 cases use known data and already armed event waiters. Fixed Verilator 5.052 (seeds 1 and 73) matches the 12 blocking-notification cases. In the 12 `->>` cases, the bridge count and clocking sample match but the listeners do not wake. The original SV and specification-derived expectations are retained; these are known output differences, without fixed oracle registration. Fixed Icarus 13.0 rejects all 24 builds. Latest kirimasim `f3ea0379a7e5` passes the 12 `#1step` cases and reports unsupported input skew for the 12 `#0` cases. These partial results do not establish complete model coverage. See [scope, controls and complete-output replays](interaction-verification.en.md#clocking-named-event).

<a id="deferred-argument-capture-2026-11-03"></a>

## 2026-11-03: deferred report inputs and static references

Chapters 13×16 add 29 cases in `deferred_argument_capture@1`. Fixed Verilator 5.052 seeds 1/73 each record 29 known and zero pass results.
Common expectations remain unchanged and no fixed oracle is registered. [Complete-output replays](../coverage/interaction-qualification/deferarg-fixed-replays.json)
of four original cases, one per function/task×observed/final pair, show input-evaluation side effects but report ready=0 and pre-update live data.
This differs from the standard-derived expectation of reporting after producer and NBA updates.
The internal implementation cause is unconfirmed. This stimulus does not distinguish Reactive versus Postponed relative ordering.
Known replays are not counted as passing controls or detected faults.
Fixed Icarus 13.0 rejects all 29 builds. Kirimasim `7654825d` with the preserved uncommitted repairs passes all 29 additions;
this addition changes no core code. See [design, independent checks and execution records](interaction-verification.en.md#deferred-argument-capture).

<a id="generated-enum-navigation-2026-11-03"></a>

## 2026-11-03: generated-scope enums and methods

Chapters 6×27 add 36 cases in `generated_enum_navigation@1`. Fixed Verilator 5.052 seeds 1/73 each record 18 pass and 18 known results.
Only the 18 matching base-width 1/32/33 cases receive its fixed oracle; final inputs are re-executed after registration.
The 18 base-width 64/65/129 cases retain build diagnostics for enum values whose actual generated type width exceeds 64 bits.
Widths, signedness and standard-derived common expectations remain unchanged.
Fixed Icarus 13.0 records 36 known build differences; two original-case replays return compiler Bus errors (exit 138).
The internal cause is unconfirmed. [Complete diagnostics](../coverage/interaction-qualification/genenum-fixed-replays.json) retain these and two original Verilator cases;
known replays are not controls or detected faults. Local-path redaction and original-byte hashes are explicit.
Kirimasim `7554bb47` parses and passes all 36 cases without core changes.
See [design, independent checks and execution evidence](interaction-verification.en.md#generated-enum-navigation).

<a id="package-nba-capture-2026-11-03"></a>

## 2026-11-03: package NBA and reference spellings

Fixed Verilator 5.052 seeds 1/73 each record 12 pass and 24 known results for `package_nba_capture@1`.
Only the 12 known-value cases receive its fixed oracle; the 24 requiring X/Z input logs do not.
Two originals also differ in their first known-valued input log. [Two diagnostic controls](../coverage/interaction-qualification/pkgnba-known-input-controls.json),
replacing only X/Z source assignments with known zero, match on kirimasim and fixed Verilator.
Retain original inputs/expectations. Two-state execution and these controls do not identify the original internal cause or establish four-state correctness.
Diagnostics are not added to fixed-suite/model counts or the four native controls.
Fixed Icarus 13.0 records 36 known build differences; syntax diagnostics from two originals are retained.
[Complete outputs/diagnostics](../coverage/interaction-qualification/pkgnba-fixed-replays.json) redact local paths and retain original-byte hashes.
Kirimasim `7554bb47` parses and passes all 36 additions without core changes.
See [design, independent checks and limits](interaction-verification.en.md#package-nba-capture).

## Package change observers (2026-11-03)

The [package-observer cross](interaction-verification.en.md#package-change-observers) selects 36 cases covering shared-variable event/wait fanout and function-sensitive always_comb. Fixed Verilator 5.052 seeds 1 and 73 each match 12 cases without X/Z; the other 24 remain known and are not registered as four-state oracles. Fixed Icarus 13.0 rejects all 36 during compilation. [Original-input replays](../coverage/interaction-qualification/pkgwatch-fixed-replays.json) retain two full Verilator outputs and two Icarus diagnostics. The two Verilator originals already differ at an earlier known-valued input display; [separate copies replacing only X/Z inputs with zero](../coverage/interaction-qualification/pkgwatch-known-input-controls.json) match independent expectations on both native kirimasim and fixed Verilator. The observations do not establish an internal cause, a language-wide limitation, or results on a newer development build. Original expectations and known statuses remain unchanged.

## Streaming and mixed-state concatenation random controls (2026-11-03)

The [new random-profile controls](random-cross-verification.en.md#nine-profile-validation) use five saved standard-derived cases. Fixed Icarus 13.0 rejects three streaming inputs at compilation and retains Z in the bit item of one mixed bit/logic concatenation NBA; the same known-input concatenation control passes. Fixed Verilator 5.052 passes the pack and known concatenation controls; its partial-block unpack returns the pack permutation (0110 rather than 1001), while two X/Z controls are excluded from two-state judging. These are observations of these pinned builds, not claims about an internal cause or newer development versions. Original inputs and expectations remain unchanged; the [qualification](../coverage/interaction-qualification/random-cross-nine-profiles.json) embeds the actual control manifest and records versions and execution hashes.

<a id="generated-subroutine-copyout"></a>

## Generated-scope signed task copy-out (2026-11-05)

The [generated-subroutine model](interaction-verification.en.md#generated-subroutine-binding) has 36 cases matching pinned Icarus 13.0 and latest-built kirimasim `162222153c57`.
Pinned Verilator 5.052 seeds 1/73 each record 11 pass and 25 known. In one known-value case, a 33-bit signed task output copied into a 36-bit variable
has zeros in the upper three bits instead of sign extension. The array/neighbor fields agree, and all differences are confined to retained results.
An exact function counterpart uses byte-identical expectations and matches Icarus and both Verilator seeds.
The [full-output record](../coverage/interaction-qualification/gensub-known-replays.json) and [control SV/expectation](../coverage/interaction-qualification/gensub-function-control/)
retain this observation. It narrows the difference to the task copy-out path without establishing an internal cause or behavior of newer builds.
The other 24 known cases require X/Z inputs; two-state output does not qualify them. Original expectations and known statuses remain intact.

<a id="class-selection-fixed-limits"></a>

## Fixed-release class selection observations (2026-11-05)

The [class-selection model](interaction-verification.en.md#class-conditional-return) has 36 native passes and independent agreement on all 1,296 legal rows.
Pinned Verilator 5.052 seeds 1/73 each give 12 pass / 24 known. Known-input tests match;
X inputs differ under two-state unknown handling, and Z inputs reject tristate class-member assignments during the build.
Pinned Icarus 13.0 rejects all 36 with an unimplemented class-handle comparison diagnostic.
[Full representative replays](../coverage/interaction-qualification/classsel-known-replays.json) preserve original expectations and outputs/diagnostics.
No two-state result confirms X/Z behavior. External four-state comparison of these inputs remains unverified;
known classifications stay unchanged, and observations do not establish internal implementation causes or behavior of later tool builds.

<a id="generated-repeat-one-transfer"></a>

## Generated repeat-count-one transfers (2026-11-05)

The [generated-loop model](interaction-verification.en.md#generated-process-loop-transfer) has 36 native passes and independent agreement on 6,912 rows.
Pinned Icarus 13.0 matches 31, including 19 X/Z inputs. Five legal repeat-count-one cases reject break/continue at the build.
[Every diagnostic and separate count-three controls](../coverage/interaction-qualification/genloop-known-replays.json) are retained; both controls match their independently interpreted expectations.
This does not identify internal causes or later-version behavior. Original tests/expectations remain unchanged.
Pinned Verilator seeds 1/73 each record 12 pass / 24 known; two-state observations do not confirm the remaining five X/Z inputs.

<a id="interface-query-two-state-match"></a>

## Incidental two-state agreement for interface-query bit/X input (2026-11-05)

The [interface-query model](interaction-verification.en.md#interface-array-query-walk) matches all 36 cases on native and pinned Icarus 13.0.
Pinned Verilator 5.052 seed 1 gives 12 pass / 24 known; seed 73 gives 13 pass / 23 known. [Records identify each run separately](../coverage/interaction-qualification/ifquery-fixed-replays.json).
Only the twelve known-input cases matching both seeds obtain Verilator oracles. The extra match, `33_bit_x_up_negative_one_explicit_function_ab_down`,
stores X into bit. A single agreement under two-state randomization does not validate four-state behavior. Existing classification, expectations and seeds are unchanged.

<a id="formatted-scan-partial-write-differences"></a>

## Runtime scan formats, part-selects and two-state conversion (2026-11-05)

The [scan model](interaction-verification.en.md#formatted-scan-partial-write) matches all 36 cases natively. Pinned Icarus 13.0 gives 17 pass / 19 known.
Differences cover twelve runtime formats and seven literal-format bit/X/Z cases; preserve [every output/diagnostic](../coverage/interaction-qualification/scansel-known-replays.json).
Replay observes seventeen normal exits and two returncodes -10/-11. Twelve separate literal controls retain inputs/expectations: seven match and five retain bit/X/Z differences.
Both Verilator seeds give 3 pass / 33 known; only two known-input cases receive oracles. Full records retain runtime-format syntax rejection,
a generated-C++ build failure for a 64-bit literal-format selection, and a 129-bit selection’s output difference.
Controls do not replace original failures or expectations; extra two-state agreement does not qualify logic four-state behavior. No implementation-source or later-version cause is asserted.

<a id="program-task-frame-differences"></a>

## Automatic tasks in programs and cancellation (2026-11-06)

Pinned Icarus 13.0 matches six natural-completion cases; thirty containing $exit compile but reject execution.
Pinned Verilator 5.052 rejects nested program declarations for all 36 cases at both seeds.
Latest kirimasim matches standard expectations for all 36. See [model scope](interaction-verification.en.md#program-task-frame-lifetime)
and [all saved Icarus diagnostics and representative Verilator replays](../coverage/interaction-qualification/progframe-known-replays.json).
Unsupported/known results remain distinct from passes; expectations are unchanged.

<a id="simulation-end-differences"></a>

## Where the run is ended and how it ends (2026-11-14)

The [model for where the run is ended](interaction-verification.en.md#simulation-end-sources) shows only differences already recorded.
Pinned Icarus 13.0 cannot run the four `$exit` cases, as in the section above, and matches 38. Over all 288 rows, every row without `$exit` matches.
Pinned Verilator 5.052 rejects a nested program, as in the section above, and [does not run the final procedures when `$fatal` ends the run](#verilator-5052). It matches 20 cases at both seeds.
kirimasim `afc7733c8167` matches all 42 cases and all 288 rows. The expectations are unchanged.

<a id="program-interface-differences"></a>

## Regions of writes and reactions between a program and an interface (2026-11-14)

The [program and interface region model](interaction-verification.en.md#program-interface-regions) shows only differences already recorded and constructs that stop the compile.
Pinned Icarus 13.0 matches 6 cases, and 57 of all 480 rows. It cannot compile an interface port or a modport import. It also rejects a nonblocking assignment in a function, which 13.4.4 allows.
In the rows that it compiles, it does not run the blocking assignments of a program in the Reactive region, as in the 24.5 and 24.3.1 rows of [the table above](#icarus-verilog-130).
Pinned Verilator 5.052 matches 20 cases at both seeds, and 372 of all 480 rows at seed 1.
It runs a program in the same regions as a module, as in the 24.3.1 row of [the table above](#verilator-5052), and, as in its 9.2.2.2 and 4.4.2.3 rows, an always procedure, always_comb or a continuous assignment sometimes does not react to a blocking write right after `#0`.
The latter also shows with only `#5; #0; x = 8'h5a;` in a module, without an interface task.
kirimasim `77c27531437c` matches all 30 cases and all 480 rows. The expectations are unchanged.

<a id="program-hierarchy-differences"></a>

## Ways of placing program instances in the hierarchy (2026-11-14)

In the [model for placing program instances in the hierarchy](interaction-verification.en.md#program-hierarchy-instances), pinned Icarus 13.0 matches none of the 24 cases. It cannot make an instance of a nested program (not supported), and for the other placements it runs the display of the module at time 50 after every program has ended (the 24.3 row of [the table above](#icarus-verilog-130)).
Verilator 5.054 matches none of the 24 cases at either seed. It does not support nested programs and goes on running for the other placements, as Icarus does. The one run of all 66 rows (Verilator 5.052) showed the same.
kirimasim `77c27531437c` does not instantiate a nested program with parameters and without ports implicitly, so those four cases do not match; the other 20, and 58 of all 66 rows, match. The expectations are unchanged.

<a id="package-query-differences"></a>

## Package-array queries and qualified writes (2026-11-06)

Pinned Icarus 13.0 rejects all 36 builds, reporting syntax errors at qualified package-array writes.
This diagnostic alone does not establish the internal cause or general query support.
Pinned Verilator 5.052 records 12 pass / 24 known at seed 1 and 13 pass / 23 known at seed 73.
Only twelve known-input cases matching both seeds obtain its oracle; seed 73's incidental bit/X match does not qualify four-state behavior.
Latest kirimasim matches standard expectations for all 36. See [model scope](interaction-verification.en.md#package-array-query-scope)
and [all Icarus diagnostics plus representative outputs at both seeds](../coverage/interaction-qualification/pkgquery-known-replays.json).

<a id="named-event-loop-differences"></a>

## Named-event consumer loops (2026-11-06)

Pinned Icarus 13.0 rejects all 36 builds. Pinned Verilator 5.052 records 8 pass / 28 known for each seed, including receive-count differences in four known-input NBA cases.
Retain [all original Icarus diagnostics and Verilator outputs](../coverage/interaction-qualification/eventflow-known-replays.json).
Four separate controls change only `->>` to `->`, independently interpreting expectations for the changed semantics; both Verilator seeds match.
These auxiliary matches do not count as original NBA passes or establish an internal cause/general NBA support.
Tested kirimasim `6f5c69841228` matches standard expectations for all 36 originals. See [scope and examples](interaction-verification.en.md#named-event-loop-transfer).

<a id="time-literal-gate-differences"></a>

## Time scopes, literals and gate arrays (2026-11-07)

- **Icarus 13.0 nesting:** a nested module does not resolve, and a nested interface is rejected by the limit on instances in interfaces. Over all rows of `time_scope_delay` this is 1,152 rows.
- **Icarus 13.0 gate-array delays:** with two or three delay values, a word that mixes transitions does not get per-bit delays. Over all rows of `gate_array_connection` this is 1,440 rows.
- **Icarus 13.0 `$timeunit`:** `$timeunit` and `$timeprecision` are undefined, so the program does not run. This model does not use them.
- **Verilator 5.052 time scopes:** all 48 `time_scope_delay` cases are known. Representative differences: the timeunit of `$unit` wins over a later `` `timescale ``, delays are not rounded to the precision of their scope, and the digits of `%t` differ from the expected ones. Nesting is unsupported.
- **Verilator 5.052 literals:** some forms with more digits than the size are errors (nine cases). The standard specifies truncation from the left. Two additions with z are unsupported tristate forms.
- **Verilator 5.052 gate arrays:** tristate forms with delays are unsupported (12 cases). The output of one known-input case (an array of `not`, a scalar input, two delay values) changes with the seed.

See [all Icarus differences and representative outputs](../coverage/interaction-qualification/timelitgate-known-replays.json). kirimasim `60c26d7c8113` matches the standard's expectations on all 19,080 rows of the three models.
See the [scope](interaction-verification.en.md#time-scope-delay).

<a id="macro-force-sense-differences"></a>

## Macro expansion, force and release, implicit sensitivity (2026-11-07)

- **Icarus 13.0 macros:** a redefined macro does not take new formals or defaults. If the old definition had arguments, a use of a new definition without them is rejected, and a new default is ignored (27 rows give other values over all rows). A comma inside the braces of a default splits it, and the design is rejected. Redefining a macro with a default for a later argument stops `iverilog` itself.
- **Icarus 13.0 unsupported forms:** unpacked structures, and an expression calling a static class method as `class_name::`.
- **Icarus 13.0 force:** forcing an expression on a concatenation stops `iverilog` itself. An expression cannot be forced on a part-select of a net. `$monitor` displays on a write or release that changes no value. A variable under `assign` does not get its value back on release. A concatenation cannot be passed to `$strobe` or `$monitor`. `$countones` and `$isunknown` of a forced concatenation give other values.
- **Icarus 13.0 sensitivity:** `always_comb` and `always_latch` reading a part-select or concatenation also wake on a write of a part not read. A continuous assignment reading a function without arguments does not use the new value of what the function reads (`16`, not `3c`).
- **Verilator 5.052 force:** many constants with X or Z are unsupported tristate forms (20 cases). The others show no X, being two-state. Forcing an expression on `wor` changes the value at time 0.
- **Verilator 5.052 sensitivity:** a `$display` in the body of `always_comb` or `always_latch` never prints after time 0, though the output values are right. `always @*` runs at time 0 without waiting for a change. A continuous assignment of a function reading something other than its arguments reevaluates when that changes.

See [all Icarus differences and representative outputs](../coverage/interaction-qualification/macroforcesense-known-replays.json). kirimasim `97d5b0001e7c` matches the standard's expectations on all 10,469 rows of the three models.
See the [scope](interaction-verification.en.md#macro-expansion-context).

<a id="interface-loop-literal-differences"></a>

## Interface expressions, loop control, literal display (2026-11-07)

- **Icarus 13.0 interfaces:** an interface in a module port is a syntax error, and modport `import` is not supported. All 2,940 rows of the interface model are rejected at parsing, so Verilator is the comparator.
- **Icarus 13.0 hexadecimal with a given width:** `%8h` pads the value, written at its automatic width, with spaces on the left (`      c8`, not `000000c8`). The standard pads hexadecimal with zeros (in the example of 21.2.1.2, `%3h` of `32'h5` is `005`). 195 rows over all rows.
- **Icarus 13.0 strings:** displaying a string literal with `%o` stops `vvp` on an internal assertion (20 rows).
  An untyped `localparam` initialized by a string, and a concatenation of a string literal, passed without a format, show the characters `AA` instead of a number (8 rows). A parameter is a logic vector (6.20.2), and a concatenation is an expression.
- **Verilator 5.052 `$strobe`:** called many times in one time slot from a loop, it prints only one line.
- **Verilator 5.052 `$monitor`:** it also prints values in the middle of a time slot, several lines at one time. The standard prints once, in the postponed region (21.2.3). These two make 70 rows of the loop model differ.

See [all Icarus differences and representative Verilator outputs](../coverage/interaction-qualification/ifexprloopfmt-known-replays.json). kirimasim `6e32b04ed6ec` matches the standard's expectations on all 4,883 rows of the three models.
See the [scope](interaction-verification.en.md#interface-member-expression).

<a id="param-assert-literal-differences"></a>

## Parameter overrides, bit vector functions in assertions, literal arguments (2026-11-07)

- **Icarus 13.0 parameters:** a reference to a member of a packed-structure parameter is an error saying the parameter cannot have member names (36 rows over all rows).
  It makes the parameter value `8'd25 + 8'sd10` nine bits wide (12 rows). An addition of two eight-bit operands is eight bits wide (11.6.1).
- **Icarus 13.0 deferred assertions:** `assert #0` and `assert final` are unsupported, and 300 rows are rejected. All 150 immediate-assertion rows match.
- **Icarus 13.0 default arguments:** a default of the unbased unsized `'1` or `'x` is taken as one bit (20 rows). A real default stops `iverilog` itself on an internal assertion (30 rows).
- **Verilator 5.052 parameters:** `#()` and a `defparam` on the same instance are rejected as a duplicate connection (42 rows). The standard lets the `defparam` win (23.10).
- **Verilator 5.052 `'x`:** passing `'x` gives a random value instead of 0 even for a two-state formal. 40 `'x` rows differ over all rows, 24 of them with a two-state formal.
- **Verilator 5.052 assertions:** besides making x and z random, it evaluates `always_comb` more often than the standard and reports more (13 selected cases).

See [all Icarus differences and representative Verilator outputs](../coverage/interaction-qualification/paramassertlit-known-replays.json).
kirimasim `eee8cd16ba1d` matches the standard's expectations on all 922 rows of the assertion and literal-argument models. The 24 parameter rows that differ are recorded in the [scope](interaction-verification.en.md#parameter-override-type).

<a id="hier-array-differences"></a>

## Process control through hierarchical names, %m, array query functions and loops (2026-11-08)

- **Icarus 13.0 `$root`:** a hierarchical name that starts with `$root` is a syntax error (36 process-control rows, 24 `%m` rows). `$root` names the top of the design (23.6).
- **Icarus 13.0 statement labels:** a label on a statement other than begin and fork, and on a `for`, is a syntax error (28 `%m` rows). A label may go before any procedural statement (9.3.5).
- **Icarus 13.0 array queries:** a type name cannot be the argument (85 rows), and the element select `w[1]` of a two-dimensional unpacked array is not accepted (68 rows).
  An element select of a two-dimensional packed array stops the compiler itself (17 rows), and `foreach (w[m, j])` over a two-dimensional packed array is rejected as not constant (one row). Dynamic arrays and queues of arrays are unsupported (50 rows).
- **Icarus 13.0 dynamic arrays and queues:** `$increment` of a dynamic array is 3, `$right` and `$increment` of a queue are 0, and `$dimensions` and `$unpacked_dimensions` of a dynamic array, a queue and an empty dynamic array are 0 (49 rows).
  The standard gives `$increment` -1, `$dimensions` 2 and `$unpacked_dimensions` 1 for all of them (20.7). Because of the wrong `$increment`, one `do`-`while` row over a dynamic array never ends.
- **Verilator 5.052 `disable`:** a `disable` through an instance array element or a generate block is unsupported (12 rows).
- **Verilator 5.052 `%m`:** inside the label of a `for` that declares its variable, `%m` adds `.unnamedblk1` (14 rows). The label is the name of the implicit block of the loop (9.3.5).
- **Verilator 5.052 `foreach`:** `foreach (w[m, j])` whose second dimension is a dynamic array or a queue never iterates (two rows). It iterates over the elements of each `w[m]` (12.7.3).
- **Verilator 5.052 empty arrays:** reading an element that does not exist gives a random value instead of x (six rows). It is two-state and cannot hold x.

See [all Icarus differences and representative Verilator outputs](../coverage/interaction-qualification/hierloop-known-replays.json).
kirimasim `28c6c1a1cb83` matches the standard's expectations on all 869 rows of the three models.

<a id="delay-package-escape-differences"></a>

## Delay values, package name lookup and escaped identifiers (2026-11-08)

- **Verilator 5.052 delay values:** a `(1'bz)` delay is rejected as an unsupported tristate construct (12 rows).
  A delay with an x or z bit is read as a two-state value instead of zero, which changes the wait (37 rows). The standard makes a delay with an x or z bit zero (9.4.1).
- On package name lookup and escaped identifiers, pinned Icarus 13.0 and pinned Verilator 5.052 match all rows.

See the [pinned comparisons](../coverage/interaction-qualification/delaypkgesc-fixed-replays.json) and [representative Verilator outputs](../coverage/interaction-qualification/delaypkgesc-known-replays.json).
kirimasim `28c6c1a1cb83` matches the standard's expectations on all 496 rows of the three models.

<a id="scope-case-literal-differences"></a>

## Classes in generate blocks, case item literals and structure literals (2026-11-08)

- **Icarus 13.0 classes:** a class declaration in a generate block fails an internal check of the compiler (`!pform_cur_generate` in `pform.cc`) and stops (180 rows).
  A call `C::get()` of a static method of a class declared in a module is a syntax error (12 rows).
- **Icarus 13.0 `case inside`:** rejected as a syntax error (78 rows).
- **Icarus 13.0 structure literals:** unpacked structures are not implemented, so all 192 rows are rejected.
- **Verilator 5.052 case:** passing a value with z to a task argument is rejected as an unsupported tristate construct (all 312 rows).
- **Verilator 5.052 structure literals:** default does not go down into the members of the nested structure and array (60 rows).
  A typedef name is not accepted as a type key (48 rows), and `'x` is read as a two-state value. The standard takes default into nested members and allows a type name as a key (10.9.2).
- On classes declared in modules and generate blocks, pinned Verilator 5.052 matches all 240 rows.

See the [pinned comparisons](../coverage/interaction-qualification/scopecaselit-fixed-replays.json) and [all Icarus rejections and representative Verilator outputs](../coverage/interaction-qualification/scopecaselit-known-replays.json).
kirimasim `f029ddd0eee1` matches all 312 case item rows. The 30 class rows stop on an internal error, and the 48 structure localparam rows are not implemented.

<a id="string-replication-int-operand"></a>

## A string replication operand read two ways (2026-11-08)

Table 6-9 in 6.16 allows only string literals and expressions of string type as the operands of a string concatenation or replication, so `{2{s, k}}` with the int variable `k` is an error.
11.4.12.2 can be read as converting the other operands of a string concatenation to string, which makes it legal.
Icarus 13.0, Verilator 5.052 and kirimasim accept it, kirimasim on that reading since `8ed1c0d5`, while slang reports an error by default.
A test cannot accept both a compile error and a pass, so `ch6/test_illegal_string_replication_int_operand`, which existed for this rule alone, was removed.
Its requirement `SV2023-6.16-EXTRACT-REPLICATION-OPERANDS` lost its only witness and its mapping was withdrawn.
The legal forms it kept as controls remain covered, for example a variable multiplier by `ch11/test_string_replication_variable_multiplier`.
An int variable assigned to a string variable without a cast stays an error under both readings (`ch6/test_illegal_string_assigned_int_without_cast`).

<a id="slang-program-subroutine-call"></a>

## kirimasim: a module calling a program task (2026-11-08)

24.5 makes a call of a program subroutine from a design module an error.
kirimasim `33b93822` and earlier, with slang `d02b7cda`, report slang's error at the call in `ch24/test_illegal_module_calls_program_task` ("cannot reference program item from outside of a program").
Since `f029ddd0`, which updates slang to `6fbb158f` and otherwise only adapts to slang's interface for generic class specializations, kirimasim runs the design and prints `v=5`.
This is a regression of slang, not a reading the standard leaves open, so the test keeps its expectation. The [Nightly of 2026-11-08](https://github.com/kurochan001/kirimasim-tests/actions/runs/42422374691) flagged it.
Icarus 13.0 and Verilator 5.052 accept the design as well.

<a id="dimensions-of-string-type"></a>

## `$dimensions` of the data type string (2026-11-09)

20.7 gives `$dimensions` the value 1 for the string data type, and also makes it an error to use the array query functions directly on a dynamically sized type identifier; 6.16 calls strings dynamic.
slang, and kirimasim and Lyra with it, read `$dimensions(string)` as the second case and report an error.
A test cannot accept both a compile error and a pass, so `ch20/test_array_query_types_and_invalid` now asks `$dimensions` of a string variable, which gives 1 under both readings.
Its requirement mappings keep their witnesses.
The same test still expects `'x` for a constant dimension out of range, which 20.7 states plainly; slang reports an error there instead.

<a id="config-use-parameter-form"></a>

## Parameter assignments in a configuration's use clause (2026-11-09)

Syntax 33-4 and A.1.5 write the parameter assignments of a use clause directly after the cell name, as `use lib.cell .W(8)`, while every example of 33.4.3 writes `use #(.W(8))`.
slang, and kirimasim and Lyra with it, accept only the form with `#`.
A test cannot accept both a compile error and a pass, so `ch33/test_config_declaration_grammar_forms` no longer assigns a parameter in its use clause and expects the default value.
The generated configuration tests in `tests/gen/ch33/` use the form with `#` of the examples.

<a id="tests-added-20261109"></a>

## Tests added on 2026-11-09

The tests added on 2026-11-09 for chapters 4, 14, 15, 24, 25, 33 and 40 and for the additions of IEEE 1800-2023 that had few tests, and one chapter 14 test changed that day, show the following differences with Verilator 5.052.
Seeds 1 and 73 give the same results. See the saved runs of the [chapter tests](../coverage/results/weak-chapters-20261109-verilator5.052-seed1.json) ([seed 73](../coverage/results/weak-chapters-20261109-verilator5.052-seed73.json)) and of the [2023 additions](../coverage/results/additions2023-20261109-verilator5.052-seed1.json) ([seed 73](../coverage/results/additions2023-20261109-verilator5.052-seed73.json)).

<a id="verilator-5052-results-20261109"></a>

### Verilator 5.052: results (2026-11-09)

| Clause | What it does | Tests |
| --- | --- | --- |
| 14.4 | An input skew of 3, in a scope with time unit 1ns and precision 1ps, samples d after its change at 147.3 for the clock event at 150, so it gets 1 instead of 0. The sample has to be taken at 147. | `ch14/test_clocking_input_skew_fractional` |
| 14.14 | `$global_clock` in a property is looked up from the module that declares the property, not from the assertion that instantiates it in another module. The assertion passes 20 times by 40 with the global clocking of the declaring module, instead of 4 times with that of its own module. | `ch14/test_global_clocking_lookup_at_assertion` |
| 24.3.1, 14.13 | A program's write `d = 2` after the clock edge runs before the nonblocking update `d <= 1` of the same edge, so d ends at 1 instead of 2 (see the 24.3.1 row in the Verilator 5.052 results above). The input cb.d with skew #0 gives the right 1, but with d at 1 the test cannot show whether it is sampled again. | `ch14/test_clocking_zero_skew_input_not_resampled` |
| 15.3.2, 15.3.3, 15.3.4 | put(), get() and try_get() with a key count of -1 give no error, and try_get(-1) returns 1 instead of 0. | `ch15/test_semaphore_put_negative_count_error`, `ch15/test_semaphore_get_negative_count_error`, `ch15/test_semaphore_try_get_negative_count_error` |
| 22.5.1, 5.9.1 | A backslash and newline inside `` `""" `` become a space: `` `BS(path) `` gives `path\ end` instead of path, a backslash, a newline and end. The backslash has to be dropped and the newline kept, as in the example MACRO4 of 22.5.1. | `ch22/test_macro_grave_triple_quote_expansion_steps` |
| 22.5.1, 5.9 | For a `"` after `` `""" `` that is not closed on its line, it reports an unterminated `"""` string at the end of the file instead of an error on that line. It reads the text of `` `""" `` on across a plain newline, which has to end the macro text (see the illegal design below). | `ch22/test_illegal_macro_grave_triple_quote_plain_quote_unclosed` |
| 24.3.1, 24.3 | A program that waits for changes of variables of a package, the compilation unit, an interface and a module resumes before the nonblocking update of that time step, and copies 0 instead of 7 (see the same 24.3.1 row). | `ch24/test_program_design_signals_in_package_unit_and_interface` |
| 25.7 | A call through a modport that imports a function and a task with full prototypes uses the default argument values of the declarations, not those of the prototypes: `scale(4)` gives 12 instead of 40, and `add()` adds 1 instead of 100. | `ch25/test_modport_prototype_default_overrides_declaration` |

<a id="verilator-5052-illegal-designs-20261109"></a>

### Verilator 5.052: illegal designs that it accepts (2026-11-09)

| Clause | What it does | Tests |
| --- | --- | --- |
| 16.4, 4.4.2.9 | Accepts a final deferred assertion whose action calls a function that triggers an event with `->>`, and the event wakes a waiting process. The subroutine of a final deferred assertion has to be one that may be called in the Postponed region, where scheduling an event in an earlier region is illegal. | `ch4/test_illegal_final_deferred_action_schedules_event` |
| 6.20.3 | Accepts a class that implements an interface class as the value of a type parameter declared `type interface class`; only an interface class conforms. | `ch6/test_illegal_interface_class_restricted_type_parameter_given_class` |
| 14.3, 6.21 | Accepts a clocking input associated with `da[0]`, an element of a dynamic array, whose references are limited to procedural blocks. | `ch14/test_illegal_clocking_signal_dynamic_array_element` |
| 14.14 | Accepts a global clocking declaration in a generate block. | `ch14/test_illegal_global_clocking_in_generate` |
| 14.16 | Accepts a synchronous drive to a concatenation of clockvars, `{cb.a, cb.b} <= 5'h1f`. | `ch14/test_illegal_clocking_drive_concatenation` |
| 22.5.1 | Accepts a `` `""" `` left on the line after a `` `""" `` with a plain newline, which ends the macro text. It reads the text on across the newline. | `ch22/test_illegal_macro_grave_triple_quote_newline_ends_text` |
| 25.3 | Accepts a module instance in an interface. | `ch25/test_illegal_interface_contains_module_instance` |
| 25.9 | Accepts a module port of a virtual interface type (`input virtual vap_if v`). | `ch25/test_illegal_virtual_interface_as_port` |

Not listed: the two illegal designs with map() in chapter 7 stop with an error only when the C++ code that Verilator generates is compiled, with no message on the line of the test, and the fatal error for a null virtual interface in chapter 25 is printed on standard output.
Both report an error, and the standard does not set the place or the form of the report.

<a id="icarus-increment-dynamic-20261112"></a>

## Icarus Verilog 13.0: `$increment` of a dynamic array or queue of one element (2026-11-12)

20.7 gives `$increment` the value -1 for every queue or dynamic array dimension. The rule that compares `$left` with `$right` is for a fixed-size dimension only.
A probe outside the suite declares `int d[]` and `int q[$]`. With one element Icarus 13.0 prints 0 for `$increment(d)` and for `$increment(q)`, and with three elements it prints 2 for `$increment(d)`. Verilator 5.052 and kirimasim `7de185f776a1` print -1 in each case.
This is the difference recorded [above](#hier-array-differences) for four elements: `gen/ch20/test_gen_cross_arrayloop_dynamic_var_for_lowhigh` shows it with the value 3. No suite test asks for `$increment` of a one-element dynamic array in SystemVerilog code.
The probe was made while correcting the model `dpi_openarray_shape`. Its expectation for `svIncrement` of a one-element dynamic array or queue had been 1; H.12.2 follows 20.7, so it is -1. The four selected cases of that kind run on no pinned release.

<a id="verilator-function-cycle-20261112"></a>

## Verilator 5.052: no error for a cycle of function-argument ordering (2026-11-12)

18.5.11 makes a circular dependency of the implicit variable ordering an error. In `ch18/test_constraint_function_cycle_runtime_error` the constraint `x <= f(y)` orders `y` before `x` and the constraint `y <= f(x)` orders `x` before `y`.
Verilator 5.052 prints the two lines that come before the second `randomize()` and reports no error. The earlier form of the test was an illegal design, which the release accepted as well.

<a id="negative-new-size-20261112"></a>

## Verilator 5.052: no error for `new[n]` with a negative size (2026-11-12)

7.5.1 makes a negative value of the size operand of `new[]` an error. In `ch7/test_dynamic_array_new_negative_size_runtime_error` the operand is the variable `n`, which is 3 in the first call and -1 in the second.
Verilator 5.052 prints the two lines that come before the second call and ends the run with status 0. It reports no error, with seed 1 and with seed 73.
kirimasim `7de185f776a1` reports an error at the line of the call, and the test matches there.

<a id="icarus-negative-new-size-20261112"></a>

## Icarus Verilog 13.0: `new[n]` with a negative size ends the run abnormally (2026-11-12)

For the same test, `ch7/test_dynamic_array_new_negative_size_runtime_error`, Icarus Verilog 13.0 prints the two lines that come before the second call, and then the run is ended by a signal (signal 6 on macOS arm64).
The simulator gives no error message of its own for the negative size. The only message is the one of the C++ run-time library about an exception that nothing caught.
The runner counts a run that a signal ended as failed, whatever it printed.

<a id="icarus-bitstream-size-stop-20261112"></a>

## Icarus Verilog 13.0: the run stops after the size mismatch of a bit-stream cast (2026-11-12)

6.24.3 makes a size difference of a bit-stream cast an error when a dynamically sized type is involved, at compile time or at run time. In `ch6/test_bitstream_cast_dynamic_array_size_mismatch_runtime_error` a dynamic array of 5 bytes is cast to `int`.
Icarus Verilog 13.0 prints the two expected lines and reports the error: `VVP error: size mismatch when casting dynamic array to vector.`
The error is the one the standard asks for. But the run then stops as it does for `$stop` and waits for input, so it does not end. Under the runner, the time limit of 60 seconds ends it, and the result is "timed out".
With the standard input closed, or with the option `-n` of `vvp`, the run ends with status 0 after the message. The runner uses neither, so the test has no Icarus oracle.

<a id="observations-20261112"></a>

## Observations of 2026-11-12 that are not differences of a release

The items of this section are not places where a release differs from the standard.
Every test named here lists `iverilog@13.0` in `:oracle:`, and its expected output is right for that release.
The test names are in code blocks, which `tools/differences_status.py` does not read. Named in the text, the report of the listed differences would count them as tests that show a difference of a release, or as items that may be out of date.

<a id="icarus-development-version-20261112"></a>

### Development version: tests that match on the release and fail on master

The Nightly runs the latest `master` of Icarus Verilog. In the [Nightly of 2026-11-11](https://github.com/kurochan001/kirimasim-tests/actions/runs/42928672063), with `s20260301-948-gbd5af291`, seven tests fail that match on the 13.0 release.
These are observations of nightly runs. They were not reproduced locally, and none was reported.

One test stopped matching in that run:

```
ch23/test_vpi_ansi_port_inheritance
```

VPI reports the port `input var logic [3:0] p` as a net: the output line is `u4.p: input logic net, 4 bits`.
23.2.2.3 makes a port declared with `var` a variable.
The 13.0 release reports a variable, in 20 of 20 local runs. Master did so in the six nightly runs before, up to `s20260301-918`.

Six other tests fail only on master. They failed in the Nightly of 2026-11-10 as well. They were not analysed.

```
ch23/test_defparam_block_task_function_parameters     no output
ch27/test_generate_instances_param                    no output
ch9/test_disable_automatic_task_all_executions        compile failure
ch6/test_illegal_cast_to_unnamed_packed_array_type    illegal design accepted
ch6/test_illegal_drive_strength_without_assignment    illegal design accepted
ch23/test_illegal_ansi_output_net_port_initialized    error on another line
```

<a id="icarus-13-crash-after-error-20261112"></a>

### The 13.0 release: the compiler crashes after the right error

For eight illegal tests the 13.0 compiler reports the right error at the marked line, and then its back end process crashes.
In the six UDP table tests it ends with a segmentation fault. In the other two it stops on a failed internal assertion.
The `iverilog` driver itself is not ended by a signal: it exits with status 139 or 134. So the runner sees a rejection, and the tests match.
The tokens stay, because the message at the line is right. Each test ran again on the release on 2026-11-12 (macOS arm64) with the options of the runner.

```
ch29/test_illegal_udp_b_symbol_output                             segmentation fault
ch29/test_illegal_udp_question_mark_output                        segmentation fault
ch29/test_illegal_udp_sequential_entry_without_state              segmentation fault
ch29/test_illegal_udp_table_entry_without_semicolon               segmentation fault
ch29/test_illegal_udp_z_in_state_field                            segmentation fault
ch29/test_illegal_udp_z_in_table                                  segmentation fault
ch13/test_illegal_constant_function_calls_nonconstant_function    failed assertion
ch30/test_illegal_specify_path_to_input                           failed assertion
```

<a id="verilator-5054-interim"></a>

## Verilator 5.054 while the pin moves (from 2026-11-14)

Check still runs separate jobs for Verilator 5.052 and 5.054 after the Ghost reruns of 2026-11-23. Migrating the older tests requires verifying their expectations on 5.054. Changing an oracle token changes the test input digest, so evidence for that test must be collected again.
Until then the tests that list `verilator@5.052` keep it, and the Check runs them with 5.052 as before.
Tests added from 2026-11-14 are run with Verilator 5.054 at seeds 1 and 73 instead, and list `verilator@5.054` when both match and Icarus Verilog 13.0 does not; the job `verilator-5054` of the Check runs them with 5.054 and lists any non-passing JSON results in its step summary. See the [Check workflow notes](../README.md#workflows) for how to read its status.
`tools/lint_metadata.py` allows one Verilator release in `:oracle:`, and the execution coverage counts an illegal test with a Verilator run only when the run is of the release that `:oracle:` names.
In a first run on 5.054 at seed 1, 3,047 of the 3,060 tests then recorded with 5.052 matched; the 13 others are decided from their clauses at the migration, when every test runs again on 5.054.

In `ch10/test_scalar_drive_strength_from_supply_sources` (§10.3.4), the supply net and the scalar assignment target have different strengths. At seeds 1 and 73, Verilator 5.054 printed `St0` for both on the first line. Icarus Verilog 13.0 printed the expected `Su0` and `We0`.

The generated boundary tests added on 2026-11-29 include these observations.

- A packed `$fgets` destination whose width is not divisible by eight can accept one byte beyond its whole-byte capacity (21.3.4.2). With a 65-bit variable and nine bytes before LF, the first call returns nine, and the standard gives eight. `gen/ch21/test_gen_fgets_window_65_crossing_crlf_start`

- Associative traversal returns zero as the first key for the signed 33- and 65-bit maps, where the smallest key is negative (7.8.4, 7.9.4). With string or unsigned keys, an absent cursor can make `next()` or `prev()` return 0 despite an existing neighbor (7.9.6, 7.9.7). For example, with `aZ` and `z` in the map, the string cursor `aa` finds both neighbors only after inserting `aa`. `gen/ch7/test_gen_assoc_walk_s33_present_add`, `gen/ch7/test_gen_assoc_walk_text_gap_add`
- A task holding a reference to a 65-bit queue element can read the original value after removing a different element and writing to the held element at its new index. The task's write also fails to reach the queue in the unbounded delete case (7.10.3, 13.5.2). `gen/ch7/test_gen_queue_hold_65_unbounded_delete_1_known`

The generated boundary tests added on 2026-11-28 include these observations.

- A concatenation NBA can leave the in-range bits of a partly out-of-range indexed part-select unchanged (10.4.2, 11.5.1). When the right-hand side is `8'hd6`, the left word stays `a54` instead of becoming `a57`, while the right word becomes `8da` as expected. Icarus Verilog 13.0 matches both words. `gen/ch10/test_gen_concat_slice_nba_descending_first_packed_low_clip`
- When a `$readmemh` record specifies an address outside the requested window (21.4), the default Verilator run aborts after reporting the address error. The fixture checks the memory after the error, which Icarus Verilog 13.0 permits. `gen/ch21/test_gen_memory_window_hex_up_down_inline_below`
- When `$fread` loads nine bytes into a 65-bit memory word (21.3.4.4), Verilator 5.054 can retain bits beyond the declared width. In the descending-memory case an element displays as `fc6fd346ba2d91047` and compares unequal to the expected `65'h1c6fd346ba2d91047`. A direct read of bits 64 and 63:0 gives the expected values. Icarus Verilog 13.0, Ghost and kirimasim match the fixture. `gen/ch21/test_gen_fread_memory_65_down_default`
- When a queue contains one element, `source[1:$]` has bounds 1 and 0 and yields an empty queue (7.10.1). Verilator 5.054 returns the original element, including when the slice is used in an unpacked concatenation. `gen/ch7/test_gen_queue_slice_1_copy_tail`, `gen/ch7/test_gen_queue_slice_1_self_tail`
- Verilator 5.054 orders a signed 33-bit record key as unsigned and places the negative keys after the positive keys in `sort()` (7.12.2). The expected ascending order starts with the two negative keys. In a descending fixed array with an unsigned key, the same release sorts from the lowest numeric index. The declaration order starts at the highest index. `gen/ch7/test_gen_array_order_key_33_fixed_up_signed`, `gen/ch7/test_gen_array_order_key_33_fixed_down_unsigned`
- In the explicit-element stream controls, right-to-left unpacking fails to invert a block permutation with a short final block after packing (11.4.14.2, 11.4.14.3). Both pack results match in the 33-bit one-element case. The independently supplied 41-bit stream unpacks to head and tail `00000/111` on Verilator 5.054. The expected tags are `10110/011`. `gen/ch11/test_gen_stream_window_33_fixed_up_explicit_one`

The tests added on 2026-11-14 for requirements without tests show these differences of Verilator 5.054 from the standard (constructs that it does not support are left out, as elsewhere in this list):

- 12.4.2.1: it reports a violation of unique, unique0 or priority if when the statement runs, instead of maturing it in the Observed region, so it also reports the violations that a flush point discards; it gives no report for a priority if without a match, and runs no branch of a unique if whose conditions overlap. `ch12/test_unique_if_report_flush_on_event_or_wait_resume`, `ch12/test_unique_if_report_flush_on_comb_latch_retrigger`
- 13.4 (footnotes of Syntax 13-3): it accepts a type reference variable declared without `var` in a function, an override specifier on a function outside a class and in an interface class, and a function with an inout formal called in `force` (only warning about side effects). `ch13/test_illegal_function_local_type_reference_without_var`, `ch13/test_illegal_function_override_specifier_outside_class`, `ch13/test_illegal_function_override_specifier_interface_class`, `ch13/test_illegal_function_inout_arg_in_force`
- 3.13: it reports a name of the definition name space or of the package name space that is used again only as the warning MODDUP and builds the design. `ch3/test_illegal_definition_name_interface_reused_by_program`, `ch3/test_illegal_definition_name_module_reused_in_other_file`, `ch3/test_illegal_definition_name_primitive_reused_by_module`, `ch3/test_illegal_definition_name_program_reused_by_primitive`, `ch3/test_illegal_package_name_reused_in_other_file`
- 25.9: it accepts a component of an interface reached through a virtual interface in the event control of an always or always_ff procedure. `ch25/test_illegal_virtual_interface_component_in_always_event_control`, `ch25/test_illegal_virtual_interface_component_in_always_ff`
- 24.3 (in the cross model `program_hierarchy_instances` of the same day): when the initial procedures of every program have ended, it goes on running later events of the modules, such as a display at time 50. The `gen/ch24/test_gen_cross_progmod_{top_inst,child_inst,implicit_top}_*` cases

The tests added later on 2026-11-14 for clauses 6, 7, 8, 9 and 11 show these further differences (constructs that a release does not support are left out):

- Icarus Verilog 13.0 accepts illegal bounds and sizes: an x, a z or a real bound of a packed dimension, a single-size packed dimension, and a real unpacked size (7.4.1, 7.4.2). `ch7/test_illegal_packed_array_range_x_bound`, `ch7/test_illegal_packed_array_range_z_bound`, `ch7/test_illegal_packed_array_range_real_bound`, `ch7/test_illegal_packed_array_range_inner_single_size`, `ch7/test_illegal_unpacked_size_real`
- Icarus Verilog 13.0 rejects an always procedure without a timing control at elaboration; 9.2.2.1 says that it deadlocks, not that it is illegal. `ch9/test_always_without_timing_control_never_advances_time`
- Icarus Verilog 13.0 stops with an uncaught C++ exception, instead of the error of 7.5.1, when new[] gets a size that is negative as a longint. `ch7/test_dynamic_array_new_size_longint_negative_error`
- Verilator 5.054 runs the same call without an error, apparently with the low 32 bits of the size. `ch7/test_dynamic_array_new_size_longint_negative_error`
- Verilator 5.054 accepts, with warnings only, a part-select whose first bound names the lower bit of an ascending vector (11.5.1). `ch11/test_illegal_part_select_reversed_bounds_ascending`
- Verilator 5.054 accepts a continuous assignment that reads an automatic variable or a queue element (6.21). `ch6/test_illegal_continuous_assign_reads_automatic_variable`, `ch6/test_illegal_continuous_assign_reads_queue_element`
- Verilator 5.054 gives several static processes the same `process::self()` handle and gives always_comb another one when it runs again (9.5). `ch9/test_process_thread_kinds_and_final_process`
- Verilator 5.054 stops with DIDNOTCONVERGE where the standard leaves the content of a task called from always_comb out of its sensitivity (9.2.2.2.1), and after `$finish` in an always procedure without a timing control it does not run the final procedure. `ch11/test_static_prefix_of_field_selects`, `ch9/test_always_without_timing_control_never_advances_time`

The tests added on 2026-11-14 for the ledger rows that only a rejected design could show (clauses 6, 7, 8 and 13) show these further differences (constructs that a release does not support are left out):

- Icarus Verilog 13.0 rejects the enum names `U12_A` and `S8_A`, whose values change under the cast to the base type without leaving its range (6.19). `ch6/test_enum_encoding_value_changed_by_cast`
- Icarus Verilog 13.0 accepts a named parameter value assignment that names a specparam (6.20.5, 23.10.2.2). `ch6/test_illegal_named_parameter_value_for_specparam`
- Icarus Verilog 13.0 accepts reading a protected property through a handle from outside the class (8.18). `ch8/test_illegal_protected_member_outside`
- Verilator 5.054 zero-extends a signed `byte` value expression when the enum base type is `bit [11:0]`, giving 200 instead of 4040, although an assignment of the same value or a cast to a 12-bit type sign-extends it (6.19, 6.24.1). `ch6/test_enum_encoding_value_changed_by_cast`
- Verilator 5.054 elaborates a module that nothing instantiates and whose parameter has no default as a top-level instance, and stops because the parameter has no value (6.20.1). `ch6/test_param_without_default_module_not_top_level`
- Verilator 5.054 accepts and runs `n = q.delete(0)`, a call of the void queue method used as a value (7.10.2.3, 13.4.1). The other calls of void array methods used as values pass its front end and fail only when the generated C++ is compiled. `ch7/test_illegal_queue_delete_index_result_as_value`, `ch7/test_illegal_queue_delete_all_result_as_value`, `ch7/test_illegal_queue_insert_result_as_value`, `ch7/test_illegal_queue_push_front_result_as_value`, `ch7/test_illegal_queue_push_back_result_as_value`, `ch7/test_illegal_dynamic_array_delete_result_as_value`, `ch7/test_illegal_assoc_delete_index_result_as_value`, `ch7/test_illegal_assoc_delete_all_result_as_value`, `ch7/test_illegal_{reverse,sort,rsort,shuffle}_result_as_value`
- Verilator 5.054 accepts a randc member of a packed union (7.3, footnote 20). `ch7/test_illegal_randc_member_in_packed_union`
- Verilator 5.054 accepts a value parameter read through `super`, through a class handle or through an interface class handle as a bound of a packed dimension (8.15, 8.5, 8.26.3). `ch8/test_illegal_super_parameter_in_packed_dimension`, `ch8/test_illegal_handle_parameter_in_packed_dimension`, `ch8/test_illegal_interface_handle_parameter_in_packed_dimension`
- Verilator 5.054 accepts an interface class method implemented without virtual where no virtual implementation is inherited (8.26), and unresolved parameter name conflicts between interface classes, also when the two come from different specializations (8.26.6.2, 8.26.6.3). `ch8/test_illegal_interface_method_implemented_without_virtual`, `ch8/test_illegal_interface_class_parameter_conflict`, `ch8/test_illegal_interface_specializations_parameter_conflict`
- Verilator 5.054 accepts a function with an output formal in the expression of a force, and one with an inout formal in a continuous assignment (13.4). `ch13/test_illegal_writable_formal_function_in_force`, `ch13/test_illegal_writable_formal_function_in_continuous_assign`

The VPI and DPI tests added on 2026-11-14 for clauses 35, 37 and 38 and Annex H show these further differences (constructs that a release does not support, such as VPI constants missing from its header, are left out):

- Icarus Verilog 13.0 rejects PATHPULSE$ with min:typ:max values as a syntax error, and `vpi_get_delays` ignores `mtm_flag` and `pulsere_flag` and writes only `no_of_delays` values (30.7, 38.10). `ch38/test_vpi_get_delays_flag_layouts`
- Icarus Verilog 13.0 rejects the table symbol `b` of a UDP (29.3.6). `ch38/test_vpi_udp_entry_vector_storage`
- Icarus Verilog 13.0 declares the format of `vpi_mcd_printf` as `const char *` instead of `PLI_BYTE8 *` (38.28). `ch38/test_vpi_mcd_printf_signature_format`
- Icarus Verilog 13.0 refuses `cbValueChange` with `vpiTimeVal` and `vpiStrengthVal`, does not convert `vpiObjTypeVal` for integer and vector objects, and then stops with a signal (38.36.1). `ch38/test_vpi_value_change_callback_every_format`
- Verilator 5.054 gives an exported task an undefined C result instead of 0 or 1, and a disable inside the export neither stops the calling block nor sets `svIsDisabledState` (35.9, H.8.2). `ch35/test_dpi_export_task_c_result`
- Verilator 5.054 accepts `pure` on a void import and on an import with an inout argument, and a `shortint` array as the actual of an `int` open array (35.5.2, 35.5.6.1). `ch35/test_illegal_dpi_pure_void_function`, `ch35/test_illegal_dpi_pure_inout_argument`, `ch35/test_illegal_dpi_open_array_element_type`
- Verilator 5.054 stops `vpi_get_value_array` with `vpiUserAllocFlag`, stops `vpi_put_value` with `vpiForceFlag` as a non-forceable signal, refuses `vpiTimeVal` in `vpi_put_value_array` and `vpiPropagateOff`, and gives index and time 0 in a callback on an array member (38.16, 38.34, 38.35, 38.36.1). `ch38/test_vpi_get_value_array_user_buffers`, `ch38/test_vpi_force_release_driver_kinds`, `ch38/test_vpi_force_release_net_part_select`, `ch38/test_vpi_put_value_array_every_format`, `ch38/test_vpi_value_change_array_member_index`

The tests added on 2026-11-14 for clauses 3 to 5, 8 to 13, 16 to 22, 30, 31 and 33 show these further differences (constructs that a release does not support are left out):

- Icarus Verilog 13.0 lets a system function `$size` that a VPI application registers replace the built-in methods `size()` of a dynamic array and a queue (5.13). `ch5/test_builtin_methods_unaffected_by_pli_systf`
- Icarus Verilog 13.0 accepts a local variable named like the function inside the function (13.4.1). `ch13/test_illegal_function_name_redeclared_inside_function`
- Icarus Verilog 13.0 ignores `mtm_flag` in `vpi_get_delays` for a module path (38.10). `ch30/test_specify_path_delay_mintypmax_vpi`
- Verilator 5.054 accepts a final deferred assertion whose action writes a module variable (4.4.2.9, 16.4). `ch4/test_illegal_final_deferred_action_writes_variable`
- Verilator 5.054 treats a procedural continuous `assign` as a single assignment, so the variable does not follow its right-hand side (10.6.1). `ch10/test_equals_token_assignment_contexts`
- Verilator 5.054 rejects an alias of `wire [3:0]` and `wire signed [3:0]`, which have the same net type and size (10.11). `ch10/test_alias_names_keep_own_declarations`
- Verilator 5.054 accepts the dynamic override specifier `:initial` on a module task and on a method of an interface class, and accepts a variable named like a function imported explicitly into its scope (13.3, 13.4.1). `ch13/test_illegal_dynamic_override_specifier_on_module_task`, `ch13/test_illegal_dynamic_override_specifier_in_interface_class`, `ch13/test_illegal_function_name_redeclared_in_importing_scope`
- Verilator 5.054 rejects a constant of a class used as a bin value, which 19.5 allows. `ch19/test_illegal_cg_constant_of_other_class`, `ch19/test_illegal_cg_constant_set_after_new`, `ch19/test_illegal_cg_constant_set_with_new_in_loop`, `ch19/test_illegal_cg_constant_set_with_new_in_fork`
- Verilator 5.054 writes other bytes than 21.2.1.1 gives for `%z` in the display tasks, and rejects `$dumpports;` and `$dumpports();` as syntax errors (21.7.3.1). `ch21/test_unformatted_u_z_in_display_and_scan_tasks`, `ch21/test_evcd_dumpports_bare_call_defaults`, `ch21/test_evcd_dumpports_empty_parentheses_defaults`

The tests added on 2026-11-15 for the ledger rows rewritten that day (clauses 3 to 5, 8 to 10, 13, 16 to 22, 30 and 35) show these further differences (constructs that a release does not support are left out):

- Icarus Verilog 13.0 and Verilator 5.054 accept an initial procedure that writes a variable which an always_comb writes, directly or in a function it calls (9.2.2.2). `ch9/test_illegal_always_comb_target_written_by_initial`, `ch9/test_illegal_always_comb_function_target_written_by_initial`
- Icarus Verilog 13.0 and Verilator 5.054 accept a `$timeformat` call whose unit is below -15 or above 2, and a `$random` call whose seed is a real variable (20.4.3, 20.14.1); Icarus Verilog 13.0 reports a literal seed only while the design runs. `ch20/test_illegal_timeformat_unit_below_range`, `ch20/test_illegal_timeformat_unit_above_range`, `ch20/test_illegal_random_seed_real_variable`, `ch20/test_illegal_random_seed_literal`
- Icarus Verilog 13.0 ends the formal argument list of a macro at a `)` inside a default, which 22.5.1 allows when the parentheses match, and runs out of memory on a recursive macro use instead of reporting it. `ch22/test_macro_self_use_in_actual_and_default`, `ch22/test_illegal_macro_recursion_direct`, `ch22/test_illegal_macro_recursion_indirect`
- Icarus Verilog 13.0 applies a module path declared on one bit of a vector to the whole vector, so the other bit takes the delay of that path (30.4.5). `ch30/test_specify_parallel_path_bit_to_bit`
- Icarus Verilog 13.0 gives an unnamed begin or fork that declares a variable the type `vpiNamedBegin` or `vpiNamedFork` and a generated name, instead of `vpiBegin` or `vpiFork` without a name (9.3.4, 37.12). `ch9/test_unnamed_block_scope_needs_declaration_vpi`
- Verilator 5.054 accepts a later `timeprecision` that differs from the first one of the module, a based literal of size 0, and a reference to a package item, by import or by `pkg::name`, before the package is compiled (3.14.2.2, 5.7.1, 3.12, 26.3). `ch3/test_illegal_timeprecision_mismatch`, `ch5/test_illegal_based_literal_zero_size`, `ch3/test_illegal_package_import_precedes_package`, `ch3/test_illegal_package_scoped_name_precedes_package`
- Verilator 5.054 accepts an event control and a fork-join in an always_latch, and a task enable in a final procedure; for an event control in a final procedure it reports nothing and the C++ code it writes does not compile (9.2.2.3, 9.2.3). `ch9/test_illegal_always_latch_event_control`, `ch9/test_illegal_always_latch_fork_join`, `ch9/test_illegal_final_procedure_task_enable`, `ch9/test_illegal_final_procedure_event_control`
- Verilator 5.054 runs an always_comb again after another process writes a variable that only a task called by the always_comb writes otherwise, although no input of the always_comb changed (9.2.2.2.1). `ch9/test_always_comb_task_target_also_written_elsewhere`
- Verilator 5.054 accepts a nonblocking assignment to a `ref` formal without `static` and a `force` of one (13.5.2). `ch13/test_illegal_ref_formal_nonblocking_target`, `ch13/test_illegal_ref_formal_force_target`
- Verilator 5.054 stops with an internal error on a variable declared with an initializer in a randsequence code block (18.17). `ch18/test_randsequence_code_block_scopes`
- Verilator 5.054 accepts procedural assignments, after construction, to the options that 19.7 allows only in the covergroup definition: `per_instance`, `get_inst_coverage`, `auto_bin_max`, `detect_overlap` and `cross_retain_auto_bins`. `ch19/test_illegal_cg_per_instance_after_new`, `ch19/test_illegal_cg_get_inst_coverage_procedural`, `ch19/test_illegal_cg_auto_bin_max_procedural`, `ch19/test_illegal_cg_detect_overlap_procedural`, `ch19/test_illegal_cg_cross_retain_auto_bins_procedural`
- Verilator 5.054 rejects `$countbits` of an unpacked array, an unpacked structure and a queue (20.9), and accepts `$typename` of an element of a dynamic array as an elaboration-time constant (20.6.1). `ch20/test_countbits_unpacked_aggregates`, `ch20/test_illegal_typename_dynamic_element_constant`

The 20 coverage-option and instance-name tests added on 2026-11-15 show these differences in Verilator 5.054 at both seeds 1 and 73:

- It reads an empty `option.name` for instances whose definition sets their names, and still reads an empty name after `set_inst_name` (19.7, Table 19-1; 19.8, Table 19-5). `ch19/test_cg_set_inst_name_option_name`
- It accepts assignments in coverpoint and cross bodies to the 17 option or type_option members that Tables 19-2 and 19-4 forbid there and that the implicit structures of 19.10 do not contain. It emits a COVERIGN warning also used for legal options, which is not evidence of rejection of the specified violation. The tests retain only `spec` as their oracle. `gen/ch19/test_gen_cglevel_*`

The gate-strength tests added on 2026-11-15 reproduce these differences at both seeds 1 and 73 of Verilator 5.054:

- On nand, or, xnor and xor, asymmetric `(weak0, pull1)` and `(supply1, pull0)` specifications are displayed as strong outputs instead of the specified strengths (28.3.2). `gen/ch28/test_gen_gate_strength_{nand,or,xnor,xor}_asymmetric`
- The `%v` output contains an extra trailing blank after a mnemonic such as `St0`, although 21.2.1.4 specifies a three-character format. The default-strength test exposes it even on ordinary gates that correctly display the strong mnemonic. `gen/ch28/test_gen_gate_default_strengths_all_types`

On 2026-11-15, the inherited-keyword additions reproduce the following difference with Verilator 5.054 at both seeds 1 and 73:

- Under `` `begin_keywords "1800-2012" ``, it accepts `reg global;`, although 22.14.8 inherits the reserved word from 22.14.7 (5.6 prohibits its use as an unescaped identifier). The new test is `gen/ch22/test_gen_kw_inherited_1800_2012_global`. The same saved run also reproduces acceptance in the existing `gen/ch22/test_gen_kw_1800_2009_global`. Neither is registered with a Verilator 5.054 oracle.

On 2026-11-15, 20 new primitive-array output-width tests reproduce the following difference with Verilator 5.054 at both seeds 1 and 73:

- It accepts two-bit and five-bit output connections on four-instance arrays of `and`, `xnor`, `not`, `bufif1` and `nmos`, in both negative-index range directions. It emits width warnings with the runner's `-Wno-fatal` setting and continues. IEEE 1800-2023 28.3.6 requires an error when a connection has neither the single-terminal width (one bit) nor enough bits for all instances (four bits). The tests are `gen/ch28/test_gen_primarray_bad_{and,xnor,not,bufif1,nmos}_y_w{2,5}_negative_{up,down}`. No Verilator oracle is registered for them. The corresponding input/control mismatches are rejected.

The array-element reference additions of 2026-11-15 reproduce these differences with Verilator 5.054 at both seeds 1 and 73:

- For 65-bit signed and unsigned dynamic-array elements, the task's first reference write is not visible in the caller's `live` dump. IEEE 1800-2023 13.5.2 requires immediate visibility. This occurs in ten cases across all five dynamic-array operations, including the other-element control. Examples: `gen/ch13/test_gen_array_ref_dynamic_write_other_w65_signed`, `gen/ch13/test_gen_array_ref_dynamic_write_other_w65_unsigned`.
- For widths 1/8/32/33, the task's later write through a reference outdated by grow-copy, shrink-copy or same-value whole-array assignment modifies the replacement array. IEEE 1800-2023 13.5.2 requires the removed element to survive only for the callee, with its later writes detached from the caller's replacement storage. These 24 cases extend the dynamic-array difference recorded above. Examples: `gen/ch13/test_gen_array_ref_dynamic_grow_copy_w8_unsigned`, `gen/ch13/test_gen_array_ref_dynamic_shrink_copy_w32_unsigned`, `gen/ch13/test_gen_array_ref_dynamic_equal_assignment_w33_signed`.

The tests added on 2026-11-20 for clauses 2, 7, 14, 15, 23 to 29, 32, 39 and 40 and Annexes A, I, L, M and N show these further differences (constructs that a release does not support are left out):

- Verilator 5.054 returns 0 and leaves the seed unchanged for `$dist_exponential`, `$dist_poisson`, `$dist_chi_square`, `$dist_t` and `$dist_erlang` with a mean, degree of freedom or stage count of 0 or below, but does not give the warning that each function of Annex N.2 gives. `ch20/test_dist_nonpositive_shape_argument_warns_keeps_seed`
- Verilator 5.054 releases a `wait (!e.triggered || go)` that starts just after the trigger at a time when only an unrelated variable changes. It appears to evaluate the wait expression again when `triggered` returns from 1 to 0 at the end of the time step (15.5.3). Event assignment is not supported, so this was checked with a copy without it. `ch15/test_named_event_alias_queue_and_triggered_wait`
- Verilator 5.054 accepts the input skew `#1.5` of a clocking block, which has no time unit and whose value is not an integer (14.3). `ch14/test_illegal_clocking_skew_real_constant`
- Verilator 5.054 accepts an int variable as the argument of `put` and `try_put` of a `mailbox #(string)` (15.4.9). It rejects the type mismatches of `get`, `try_get`, `peek` and `try_peek`. `ch15/test_illegal_mailbox_param_put_int_into_string`, `ch15/test_illegal_mailbox_param_try_put_int_into_string`
- Verilator 5.054 binds to the instances of a module instead of the instance when the bind target name is both an instance name and a module name (23.11). `ch23/test_bind_instance_name_over_module_name_and_placements`
- Verilator 5.054 rejects a modport `export` that gives only an identifier, saying that no export prototype matches (25.7). In a rewritten copy it stops because it looks up a name in the body of a task defined in the connected module in the scope of the interface instead of the module (25.7.2). `ch25/test_modport_import_export_prototypes_clocking_and_named_port`
- Verilator 5.054 accepts an unqualified reference to a name that two wildcard imports both declare (26.5, Table 26-1). `ch26/test_illegal_two_wildcard_imports_ambiguous_reference`
- Verilator 5.054 treats a specparam without a range as 64 bits and prints its one-bit value with 64 digits for `%b` (6.20.5). `ch6/test_specparam_select_in_specparam_constant`
- Icarus Verilog 13.0 accepts a `generate` ... `endgenerate` region written directly in a loop or conditional generate block (27.3). It rejects the region in a package. `ch27/test_illegal_generate_region_in_loop_block`, `ch27/test_illegal_generate_region_in_conditional_block`
- Icarus Verilog 13.0 writes the warnings of `$dist_*` to the standard output. The standard fixes neither the wording nor the destination of a warning, so `ch20/test_dist_nonpositive_shape_argument_warns_keeps_seed` has an expected output for Icarus (`:expected_stdout_icarus:`) that includes the warning lines. Its values, seeds and number of warnings follow the standard.

<a id="bitvector-queries-20261119"></a>

## Wide bit-vector queries (2026-11-19)

IEEE 1800-2023 20.9 queries the complete bit stream; 13.4.1 gives a function call its declared return type. For `test_gen_bitquery_function_w33`, `_w65` and `_w129`, Icarus Verilog 13.0 can miscount a directly supplied, fully initialized two-state function result, or report unknown bits in a zero result. The same values captured in a packed variable give the expected counts. Complement counts are 28, 59 and 121; the zero-producing function must give zero ones and no unknowns. The mismatching field and value can vary between runs.

Verilator 5.054 at seeds 1 and 73 and kirimasim 0.1.1 `441dddbd0fcd` reproduce all three expected outputs. These three tests therefore list `verilator@5.054` and not `iverilog@13.0`. The remaining 45 tests of this generator match Icarus 13.0. The 30 four-state cases give `known` on the two-state Verilator runs and carry no Verilator oracle token. See the [saved runs](../coverage/README.en.md) and [generator](../generators/bitvector_queries.py).

<a id="array-shape-queries-20261119"></a>

## Array-shape queries (2026-11-19)

IEEE 1800-2023 20.7 permits runtime dimension expressions, numbers unpacked dimensions before packed dimensions after typedef expansion, and returns an unknown 32-bit integer for an out-of-range dimension. The 60 `test_gen_array_shape_*` cases retain valid-dimension, omitted-dimension and live-data controls. Their reference is declared bound pairs and explicit container operations, independently checked against the standard; simulator outputs do not determine expectations.

- Icarus Verilog 13.0 does not match any of these 60 cases. It rejects the type-identifier queries in the `typedef` and `constant` forms. Programs with variable dimension expressions compile but the runtime diagnoses array-query argument errors before the initial observations. The isolated `dynamic_bits`/`queue_bits` forms run and report 1 bit for an empty container, where 20.6.2 requires 0. [Representative compile/runtime diagnostics](../coverage/qualification/array-shape-20261119-icarus-diagnostics.json) retain source fingerprints and sanitized excerpts.
- Verilator 5.054 matches the 30 `packed`/`mixed`/`typedef`/`singleton`/`constant` cases at seeds 1 and 73; only these receive `verilator@5.054`. In the empty stage of the 12 `dynamic`/`queue` cases, querying dimension 2 returns the outer container bounds instead of the packed element bounds `[-3:W-4]`. The dimension-0 observations in the 6 `invalid` cases return known zeros instead of unknown integers and require four-state observation. The 12 runtime container `$bits` cases are rejected with explicit unsupported diagnostics. Per-case reasons remain in the saved runs; none of these 30 differences receives a Verilator oracle.

20.6.2 measures the current expression's bit stream, and 6.24.3 includes dynamic arrays and queues of bit-stream elements. Therefore the isolated dynamic sizes are 0, 3W, 5W, W, 0 bits and queue sizes 0, W, 2W, W, 0 bits. No dynamically sized type identifier is passed. Unsupported implementations do not change this reference. See [evidence](../coverage/README.en.md) and the [generator](../generators/array_shape_queries.py). These cases add regressions without adding requirement bindings.

<a id="stream-boundaries-20261119a"></a>

## Streaming assignment boundaries (2026-11-19)

The 96 `test_gen_stream_boundary_*` programs combine 63/64/65- and 127/128/129-bit words with both stream directions. IEEE 1800-2023 11.4.14 requires a wider pack destination to add zeros on the right; 11.4.14.3 makes unpack invert the packing transformation and consume the most significant prefix when the source is wider. Typed slice sizes, the default of one bit, nested streams and aggregate order follow 11.4.14.1–11.4.14.2 and 6.24.3. Expectations are independently clause-derived, not copied from a simulator.

- Icarus Verilog 13.0 rejects streaming syntax in all 96 programs and has no oracle entry for them.
- Verilator 5.054 matches 61 cases at seeds 1 and 73. These are the two-state padding, array, nested and typed forms, all rightward unpack forms, and the leftward `unpack_split_w127` case. Only these cases receive `verilator@5.054`.
- The other five leftward `unpack_split` cases have a partial five-bit block and disagree with the inverse-permutation reference. All six leftward `unpack_drop` cases also produce differing target values when a source nine bits wider must supply only its most significant prefix. The extra source bits and every target are observed; no expectation is changed to accept either difference.
- The 24 `pad_logic`/`record` cases contain X/Z observations and are recorded as known differences on the two-state Verilator run. They have no Verilator oracle. Their known-data phase remains a control within each four-state program.

Kirimasim 0.1.1 `441dddbd0fcd` passes all 96 in four saved runs. [Execution records](../coverage/README.en.md), [finite qualification](../coverage/qualification/stream-boundaries-20261119a.json) and the [generator](../generators/stream_boundaries.py) retain the source and observation scope. These are regressions with no new requirement bindings, and all review metadata remains AI review.

<a id="packed-lanes-20261119b"></a>

## Nested packed-lane coordinates (2026-11-19)

The 192 `test_gen_packed_lane_*` programs pair inner bounds `[-5:W-6]` / `[W-6:-5]` with zero-origin `[0:W-1]` / `[W-1:0]` controls, at six widths and both outer directions `[-1:1]` / `[1:-1]`. IEEE 1800-2023 7.4.1 and 7.4.5 give each selected packed lane its declared remaining bounds. 11.5.1 clips writes at that lane's boundaries; bits of an adjacent lane are not valid destinations. 10.4.1 evaluates the right-hand value before a blocking assignment. 11.7 and 11.8 distinguish a signed whole array from unsigned lane/part selections. Expected full-bank snapshots come from individual declared coordinates, not simulator output.

- Icarus Verilog 13.0 does not match these programs. Its diagnostics require constant expressions for the outer packed index in nested selections, including reads through the runtime `row`. No Icarus oracle is registered.
- Verilator 5.054 matches all 144 two-state `bits`, `window` and `signatures` programs at seeds 1 and 73. Only these receive `verilator@5.054`. The 48 `boundary` programs observe X/Z and remain known differences on the two-state runner, without a Verilator oracle.
- Kirimasim 0.1.1 `441dddbd0fcd` records 50 pass and 142 output mismatches in each of four saved runs. The original offset-inner set contributes 2 pass / 94 fail. Its otherwise equivalent zero-origin controls contribute 48 pass / 48 fail: all descending-inner cases match and all ascending-inner cases differ. This narrows the observed dependence on bounds and direction; it does not establish an implementation root cause or a regression between engine versions.

Full-bank and selected-lane observations retain neighboring data, overlap ordering, signing controls, partial out-of-range writes and recovery after invalid indices. All normative expectations remain unchanged. [Saved evidence](../coverage/README.en.md) and [generator](../generators/packed_lanes.py) retain case-level reasons and hashes. The [finite mutation checks](../coverage/qualification/packed-lanes-20261119b.json) apply only to eight successful zero-origin descending-inner 65-bit controls. This is AI review, with no new requirement bindings.

<a id="division-boundaries-20261119c"></a>

## Runtime wide division and remainder (2026-11-19)

The 72 `test_gen_division_boundary_*` programs use equal-width, equal-sign operands at nine widths from 63 to 257 bits. IEEE 1800-2023 11.4.3 requires integer division to truncate toward zero and nonzero remainders to have the dividend's sign. Width and type rules retain the declared number of result bits, including the signed minimum divided by minus one. 11.4.1 requires the left-hand expression of a compound assignment to be evaluated only once. The writer reference uses mathematical signed/unsigned integers; an independent source interpreter checks every output. The stored `+nonce=1` argument creates a runtime dependency and is required to reproduce the recorded invocation.

- Icarus Verilog 13.0 matches 63 cases. All nine signed `compound` cases differ: in the sample with a positive numerator and negative divisor, the array-element compound quotient differs from the signed scalar control. The recorded first differing line is phase 3. The other forms and all unsigned compound cases match; these 63 receive `iverilog@13.0`.
- Verilator 5.054 matches 71 cases at seeds 1 and 73, including the nine signed compound cases, which receive `verilator@5.054`. The single `extreme_signed_w64` case differs in the minimum-value divided by minus-one quotient: the runner reports a zero value rather than the retained 64-bit minimum pattern. Icarus and kirimasim match this case; it does not receive a Verilator oracle.
- Kirimasim 0.1.1 `441dddbd0fcd` matches all 72 cases in four saved runs. Each compound operation reports exactly one index-function evaluation, the unchanged neighboring element and the matching direct scalar result.

These are correctness regressions with no performance claim or new requirement binding. [Saved evidence](../coverage/README.en.md), [finite mutation checks](../coverage/qualification/division-boundaries-20261119c.json) and [generator](../generators/division_boundaries.py) retain their scope. Expected values are not changed to accept implementation differences; standard checking remains AI review.

<a id="fourstate-boundaries-20261119d"></a>

## Four-state word boundaries (2026-11-19)

The 54 `test_gen_fourstate_boundary_*` programs put X/Z around native-word boundaries in nine widths from 63 to 257 bits. Clause-derived character truth tables from 11.4.5–11.4.11 produce the expected values. Independent review interprets the actual source rather than importing those writer helpers. Full operands, known-data controls and before/after two-state conversions remain visible. The 65-bit shift operand is self-determined: a known bit at position 32 requests an over-width shift, and an unknown bit anywhere in it makes the complete result X. Arithmetic right shifts retain the signed operand's sign bit, including X/Z fill.

- Icarus Verilog 13.0 matches the 45 `truth`, `bitwise`, `reduction`, `compare` and `shift` cases; only these gain `iverilog@13.0`.
- The nine `merge` cases have an ambiguous vector condition and branches sharing Z at the same position. Table 11-20 maps Z/Z to X, while Icarus preserves Z in the saved runs. Each case also has false and known-true vector conditions, known branch values and final two-state conversion controls. The expectation retains the table's X; these cases remain spec-only.
- Verilator 5.054 records known differences for all 54 four-state cases at seeds 1 and 73. It is not an oracle for any of them; a two-state implementation cannot qualify the same X/Z observations by dropping them.
- Kirimasim 0.1.1 `441dddbd0fcd` matches all 54 cases in each of four saved runs, including the Z/Z merge reference and complete-width shift-amount controls.

[Saved evidence](../coverage/README.en.md), the [generator](../generators/fourstate_boundaries.py) and [finite checks](../coverage/qualification/fourstate-boundaries-20261119d.json) retain exact scope and hashes. All review metadata remains AI review, and no new requirement mappings are added.

<a id="arithmetic-context-20261119e"></a>

## Runtime wide arithmetic contexts (2026-11-19)

The 90 `test_gen_arithmetic_context_*` programs distinguish evaluation width from later storage conversion. Under 11.6 and 11.8.2 a direct double-width assignment propagates its width to context-determined arithmetic operands. A narrow capture has already lost high bits; extending it cannot restore them. A typedef cast first supplies its own width, while a one-item concatenation has a self-determined narrow expression and an unsigned result. Clause 11.8.1 determines signing from operands; the destination's signing does not change it. Explicit `$signed`/`$unsigned` controls preserve operand bits while changing their interpretation (11.7).

For example, unsigned `0 - 1` assigned directly to 2W bits fills all 2W bits with ones. Capturing the W-bit result in an unsigned word and then extending it leaves the upper W bits zero. Opposite-sign multiplication is jointly unsigned before its direct wider evaluation; a later signed capture is a separate operation. All observations use complete binary values instead of host-sized decimal conversions.

Icarus Verilog 13.0, Verilator 5.054 at seeds 1 and 73, and kirimasim 0.1.1 `441dddbd0fcd` in four runs match every case. Only the 90 Icarus successes are recorded as fixed-release oracles; no difference is inferred from these matching finite tests. Independent AI review uses a source expression tree with explicit context propagation and cast/concatenation boundaries, separately from the writer's integer arithmetic. [Saved evidence](../coverage/README.en.md), [finite checks](../coverage/qualification/arithmetic-context-20261119e.json) and [generator](../generators/arithmetic_context.py) retain the scope. No requirement mappings are added.

<a id="power-boundaries-20261119f"></a>

## Runtime integral power boundaries (2026-11-19)

The 72 `test_gen_power_boundary_*` programs follow 11.4.3 and Table 11-4. With a negative integral exponent, bases other than 0, 1 and signed -1 give zero. Zero gives X, one gives one, and a signed minus-one base uses exponent parity. The exponent is independently declared at 65 bits, with high-bit inputs at positions 32, 63 and 64. Its size and signing do not change the base's signing or receive the wider result context. Direct 2W-bit evaluation and later extension of a captured W-bit word are separately observed, including their full high words.

- Icarus Verilog 13.0 matches 54 `positive`, `wide_exp` and `unknown` cases; only these receive `iverilog@13.0`. All 18 `negative` cases first differ on zero raised to minus one: the saved narrow result is zero instead of the all-X reference required by 11.4.3. Complete operands and an explicit signed exponent distinguish this from an unsigned large-exponent input. No expectation is changed to accept the difference.
- Verilator 5.054 matches all 36 two-state positive/wide-exponent cases at seeds 1 and 73. The 36 four-state negative/unknown cases remain known differences and have no Verilator oracle.
- Kirimasim 0.1.1 `441dddbd0fcd` matches every case in each of four saved runs. Runtime input changes only known low bits, so supplied X/Z values elsewhere remain intact. Unknown-base samples use strictly positive exponents or an explicitly unknown exponent, avoiding the separate unknown-base-to-zero-power question.

[Saved evidence](../coverage/README.en.md), [finite checks](../coverage/qualification/power-boundaries-20261119f.json) and [generator](../generators/power_boundaries.py) preserve scope and hashes. This is independent AI review with no new requirement mappings, not human review or a performance measurement.

<a id="wide-scan-20261119g"></a>

## Wide numeric text and equivalent string updates (2026-11-19)

The 180 `test_gen_wide_scan_*` programs follow 21.3.4.3, the formatting clauses in 21.2.1, string indexing in 6.16.1/2 and two-state conversion in 6.11.2. Ninety original `putc` edits and ninety direct-index edits change the same final character through `+digit=1`. Prepared numeric text is independent of formatting output. Every input, scanned result, separate bit destination, exact formatted string, round-trip result, invalid-input guard and return count is observed. `%16h:%h` additionally distinguishes two assignments from a format mismatch after the first assignment; field width limits consumed characters independently of the destination width.

- Icarus Verilog 13.0 records 36 pass / 144 known. All ninety original programs stop at the unimplemented `putc` task. Direct-index decimal and bounded-field controls pass (36 cases); binary/hex/octal direct-index cases differ when X/Z input is scanned into a bit destination (54 cases). Their expectations retain the required conversion. Only the matching 36 cases list `iverilog@13.0`.
- Verilator 5.054 records 20 pass / 160 known at both seeds 1 and 73. Each edit variant matches signed/unsigned decimal at widths 32/33 and bounded fields at widths 32/33/64. The other cases include four-state differences, invalid-input guard changes above 64 bits and a signed 64-bit oversized decimal difference. These are observed output differences, not a proven common root cause. Ten matching original two-state cases receive its oracle; direct controls already matched Icarus. Four-state cases never receive a Verilator oracle.
- kirimasim 0.1.1 `441dddbd0fcd` matches all 180 cases in each of four runs. Saved fingerprints identify these exact sources, expected files, plusarg and adapter versions. This does not establish behavior for untested formats or arbitrary numeric strings.

Independent AI review checks 5,688 expected lines in two separately sealed sets. The original model was known before deriving the added direct-index set; neither set was derived from simulator output values. [Finite qualification](../coverage/qualification/wide-scan-20261119g.json) records twenty successful signed 65/257-bit controls and forty compiled, normally exiting corruption examples. It is not exhaustive proof or human review. No expectation was adjusted to hide a simulator difference, and no requirement mapping changed.

<a id="nba-boundaries-20261119h"></a>

## Captured wide NBA values, indices and ordered writes (2026-11-19)

The 192 `test_gen_nba_boundary_*` programs follow 10.4.2, 4.6, Active/NBA regions in 4.4.2.2/4, intra-assignment timing in 9.4.5 and the relevant packed-select, array and conversion clauses. One sequential initial process writes module-static fixed-size destinations; there are no automatic destinations, concurrent writers or races over evaluation order. It queues updates, changes the sources and coordinates, then observes the retained old value and completed captures. With `<= #1`, the next time's Active observation still precedes that time's NBA update; both immediate and delayed cases are complete one time later.

Whole-word and fixed-array cases extend signed W-bit sources to W+5 before final bit/logic storage conversion. The second phase has two ordered writes to the same word. Slice and overlap cases cross W and 2W boundaries in a 3W-bit bank; overlapping writes share twelve of seventeen bits and expose enqueue order while retaining all unselected neighbors. Array observations retain untouched guard elements and demonstrate capture of the original element index. `+nonce=1` changes known low input bits without removing other X/Z bits. Full source, blocking conversion controls and complete destinations are observed.

- Icarus Verilog 13.0 matches all 192 programs; every case receives its fixed-version oracle.
- Verilator 5.054 records 192 known at both seeds 1 and 73. Every program observes X/Z sources in its second phase, including cases with bit destinations. These are not comparable two-state-only programs, and no Verilator oracle is registered. This result does not imply that all two-state nonblocking assignments are unsupported.
- kirimasim 0.1.1 `441dddbd0fcd` matches all 192 in four runs. This tests the stated finite schedules and destinations, not arbitrary concurrent scheduling or dynamic reference lifetimes.

Independent AI review derived all 5,280 expected lines before inspecting expected files or writer helpers. [Finite qualification](../coverage/qualification/nba-boundaries-20261119h.json) checks 32 successful 65/513-bit originals and 64 compiled, normally exiting scheduling/value corruption examples. This is neither exhaustive proof nor independent human review. Existing expectations, requirement bindings, holds and baseline remain unchanged.

<a id="memory-file-boundaries-20261119k"></a>

## Typed memory-file words across 256/512-bit boundaries (2026-11-19)

The 138 `test_gen_memory_file_boundary_*` programs extend the existing typed memory-file source/reference logic to six larger widths, using 23 explicitly frozen non-width configurations. They do not extend the original finite model or add requirement bindings. The source has indices 2:6; explicit source selections are loaded into differently offset guarded destinations, in either direction. Both simulator-written text and independent literal canonical text are read, after overwriting every original source word. Full source, converted source, loaded words, unselected guards and actual address-specifier counts are observed. Formatting, comment layout and letter case of simulator-written text are not prescribed. Static enum casts follow 6.19.4 without dynamic enum-value validation; input X/Z converts on storage in bit targets. The primary memory-file clauses are 21.5 and 21.4, including the prohibition of address specifiers when writing unpacked arrays in 21.5.3.

Independent source review found a pre-seal test-harness defect in the original private v2 address scanner: it could let the opening `*` close a block comment with its first body `/`. The legal text `/*/ @ inside a valid block comment */` must keep that `@` inside the comment. The new extension alone uses a separate just-opened-block state and puts this valid form in every canonical phase. The corrected scanner was independently interpreted and checked against a separate comment lexer on 2,870 legal probes. All 138 expected files remain identical; the existing shared generator and every prior public test remain unchanged. This is a new-case harness correction, not a claim that the original generator has been repaired.

- Icarus Verilog 13.0 matches the 90 plain-word programs. All 48 enum programs stop during compilation despite their explicit enum casts; stored diagnostics include an explicit-cast requirement. No Icarus oracle is claimed for these 48 cases, which remain spec-only.
- Verilator 5.054 records 138 known at both seeds. Forty-two Z-bearing programs fail to build with an unsupported tristate array-selection diagnostic. The other 96 reach execution and first differ with a `canonical.mem` syntax-error diagnostic. A paired 255-bit plain-word control changes only the valid slash-first block comment to an ordinary valid block comment: the ordinary form matches while the slash-first form is rejected. This isolates the observed input form, not the simulator's internal implementation cause. The valid slash-first input and unchanged expectations are retained; no Verilator oracle is registered.
- kirimasim 0.1.1 `a6222f0656d4` matches all 138 in each of four runs, including the valid comment form and all canonical/written comparisons. These finite configurations do not cover dynamic/associative arrays, multidimensional order, arbitrary file text or width-changing loads.

Independent AI review checks all 12,654 lines of corrected v3 before reading expected files or writer helpers, preserving the pre-seal v2 defect record and source revisions. [Finite qualification](../coverage/qualification/memory-file-boundaries-20261119k.json) covers all 23 configurations at widths 257/513: 46 successful originals and 92 compiled, normally exiting fault examples for scanner overlap and loaded-word loss. Each memory-file invocation has a separate working directory. This is neither exhaustive proof nor independent human review. No expected value was changed to make a simulator pass.

<a id="negative-power-controls-20261119l"></a>

## Focused negative integral powers (2026-11-19)

The 16 `test_gen_negative_power_*` programs preserve mechanisms found in our own random corpus as short fixed regressions. Table 11-4 in 11.4.3 determines negative integral powers: zero produces X, one remains one, signed minus-one follows exponent parity, and other integral bases produce zero. Exponents have independent signed widths 3/8/32/65; minus one/two/three, the lower signed bound and its neighbor are deduplicated at small widths. Runtime `+nonce=1` feeds the base and toggles an exponent bit. Full inputs, natural-width power, direct 2W+1-bit power, subsequently extended captured results, bit storage conversion and expression widths are printed. These independently observed forms often coincide numerically here; they do not establish broad context discrimination.

Icarus Verilog 13.0 reaches execution but first differs at `p0_narrow` in all 16 cases: minus-one and one produce zero rather than their specified unit results; unsigned three produces `11` rather than `00`; zero produces known zero rather than X. These observations do not identify the internal implementation cause. No Icarus oracle is registered. Verilator 5.054 matches the 12 known-only cases at seeds 1 and 73; the four zero-base programs first differ where X is required and retain spec-only qualification. kirimasim 0.1.1 `a6222f0656d4` matches all 16 in four runs. All expectations remain derived from the standard, never adjusted to simulator output.

Independent AI source-first review derives 564 lines before reading expected files or writer helpers, with prior knowledge of our wider power model explicitly recorded. [Finite qualification](../coverage/qualification/negative-power-controls-20261119l.json) checks all 16 successful originals and 32 compiled, normally exiting edits that corrupt a direct result or final bit storage. Its initial private invocation omitted the required plusarg and failed a control; that attempt is preserved, and the corrected checker reads actual metadata arguments without changing sources or expectations. This is finite qualification and AI review, not exhaustive proof or human review. No finite-model rows, requirement bindings, holds or baseline change.

<a id="wide-values-20261119m"></a>

## Conditional and comparison values across 256/512 bits (2026-11-19)

The 312 `test_gen_wide_conditional_*` / `test_gen_wide_comparison_*` programs extend existing clause-based models to six widths. Conditional cases preserve complete branch inputs, joint signing, W-1/W/W+1 destinations and bit/logic storage conversion; known conditions select, while X/Z conditions merge extended branches under Table 11-20 before truncation. Comparison cases cover all ten relational/logical/case/wildcard operators, one known and one explicit unknown configuration each, with four input pairs, differing operand widths/signs, unsigned one-bit direct results, seven-bit extensions, bit conversion and natural expression widths. RHS Z wildcard inputs are used; this does not exhaust LHS-unknown wildcard behavior or all configuration interactions. Existing finite models and their rows/bindings stay fixed.

Icarus Verilog 13.0 matches 300 cases. The other 12 are logic-destination conditionals with ambiguous X/Z conditions and identical Z-containing branches: actual output preserves Z where Table 11-20 requires X. Expected values remain unchanged. Verilator 5.054 records 120 pass / 192 known at both seeds. Twenty-four wildcard programs fail to build because a variable declared four-state is used on the RHS, including 12 programs whose actual operands contain only known bits. The remaining 168 known records are output differences where X/Z input/result observations are required. Of the 120 matching programs, 96 are marked known-only and 24 conservatively retain four-state metadata; no Verilator oracle is inferred from incidental matching of a four-state case. All 300 Icarus-matching cases already have that oracle, so no Verilator token is added. kirimasim 0.1.1 `a6222f0656d4` matches all 312 in four runs. These are observed input/output differences, not proven internal implementation causes.

Independent AI source-first review derives 1,344 lines, covering full values and storage conversions before inspecting expected files or writer helpers. Prior knowledge of our clause models is recorded. [Finite qualification](../coverage/qualification/wide-values-20261119m.json) checks all 52 frozen configurations at widths 257/513: 104 passing originals and 208 compiled, normally exiting edits that corrupt a conditional high/low result bit or a comparison direct result/final bit storage. These finite observation checks do not prove exhaustive semantic mutation detection, and AI review is not human review. Requirement mappings, denominator, holds and baseline do not change.

<a id="constant-power-20261119n"></a>

## Typed constant and runtime negative powers (2026-11-19)

The sixteen `test_gen_constant_negative_power_*` programs pair the earlier focused runtime cases with explicit typed `localparam` bases/exponents and independently observable natural-width/direct/captured/bit-converted results. IEEE 1800-2023 11.2.1 and 6.20.2/4 permit the constant expressions; Table 11-4/11.4.3 and 11.6/11.8 govern both paths. The two paths each match mathematical expectations, then six case-equality fields compare input and result values, including X. Agreement alone cannot hide identical wrong answers. Bases zero/one/signed minus-one/unsigned three and signed 3/8/32/65-bit exponent boundaries retain a small, explicit scope. Wider EW65 runtime literals are split into equivalent 64+1-bit concatenations; no runtime source-byte identity with the earlier cases is claimed. All previous public cases remain unchanged.

Icarus Verilog 13.0 records 16 whole-case known differences. Additional complete stdout captures compare every observed result: all 304 typed-constant results match the standard, whereas 247 runtime results differ and 57 match; all 76 paired equality lines differ. Full bases, exponents and width observations match. This demonstrates an input-equivalent constant/runtime path difference, not the internal implementation cause. Passing sub-observations do not grant an Icarus oracle to a failing program. Verilator 5.054 matches the twelve known-only programs at both initialization seeds; four zero-base X programs first differ in runtime output. Only those twelve known-only cases gain its token. Kirimasim 0.1.1 `a6222f0656d4` matches all sixteen in each of four runs.

Independent AI derives 1,172 lines from actual constant declarations and runtime statements before new expectations/writer reads, recording prior knowledge of the earlier power models. Constants and runtime values are computed separately before checking equality. [Finite qualification](../coverage/qualification/constant-power-20261119n.json) retains sixteen passing controls and 32 compiled, normally exiting edits that separately corrupt a constant direct result or runtime direct result. The additional Icarus captures retain actual source/expected, binary, output and per-observation hashes. This is finite validation and independent AI review, not human review, exhaustive context discrimination or coverage of real exponents. Expectations are never changed to match simulator output; finite-model rows and requirement mappings remain unchanged.

<a id="wide-shifts-20261119p"></a>

## Runtime shift input across 256/512-bit boundaries (2026-11-19)

The 192 `test_gen_wide_shift_*` programs extend the existing positional shift reference using 32 frozen configurations at six widths. Each of `<<`, `>>`, `<<<`, `>>>` covers zero, one, W-1, W, W+1, X and Z counts at every width; selected signs, W-1/W/W+1 destinations and bit/logic conversion expose extension before shifting, truncation and final storage. Arithmetic right fill preserves a signed source's X/Z sign bit. The unsigned 32-bit count is self-determined and does not change result signing. `+nonce=1` sets an initially cleared, known middle source bit; complete final inputs/results and `$bits` observations make that dependency visible without prescribing compiler internals. No old finite-model rows or bindings are extended, and no complete interaction covering set is claimed.

Icarus Verilog 13.0 matches all 192 and supplies their simulator oracle. Verilator 5.054 matches 120 known-only programs at initialization seeds 1/73; all 72 four-state programs retain known differences where full X/Z inputs/results are observed. No Verilator token is added. Kirimasim 0.1.1 `a6222f0656d4` matches 192 in each of four runs. No expected value is changed for a simulator.

Independent AI derives 768 lines from actual statements and primary 11.4.10/11.6/11.8/6.11.2/20.6.2/21.6 before reading expected files or the new wrapper. Its separate bit-plane check confirms 192 runtime middle-bit dependencies and context-sized shifts, 48 unknown-count all-X results before storage, and 12 arithmetic-right X/Z fill cases. Formatting the wrapper's configuration tuple later preserves all 192 SV/expected pairs. [Finite qualification](../coverage/qualification/wide-shifts-20261119p.json) covers all 32 configurations at 257/513 bits: 64 passing originals and 128 compiled, normally exiting result-bit corruptions with actual metadata arguments. This is finite observation validation and AI review, not exhaustive semantic mutation detection or human review. Negative signed counts, differing count widths, arbitrary input patterns and all context combinations are outside this extension.

<a id="wide-casts-20261119q"></a>

## Explicit wide casts before arithmetic and storage (2026-11-19)

The 180 `test_gen_wide_cast_*` programs extend the existing 6.24.1 source/reference to six widths with 30 frozen configurations. Size casts retain source signing, signing casts retain width, and typed unsigned bit/logic casts first produce their declared intermediate value. Typed bit conversion removes X/Z before a later signed two-bit positive-one addition; final bit assignment converts after that addition. W-1/W/W+1 casts and W+2 destinations are observed separately with complete source, cast, result and `$bits` output. A runtime plusarg restores an initially cleared known middle source bit. The old finite model, selected rows and requirement bindings remain unchanged; these selected signatures do not prove every context combination.

Icarus Verilog 13.0 matches all 180 and supplies their oracle. Verilator 5.054 matches 60 known-only cases at initialization seeds 1/73. The 120 four-state programs retain known differences where full X/Z source values are printed, including typed-bit cases whose later result is known; no Verilator token is inferred from final conversion. Kirimasim 0.1.1 `a6222f0656d4` matches 180 in each of four runs. All expectations stay standard-derived.

Independent AI seals 900 lines from actual statements before reading expected files, the new writer or the old cast helper. A second source-only string/ripple-carry calculation checks all 180 casts, 90 additions, 90 plain results, 36 narrow/108 same/36 wide intermediates, early X/Z removal and outer context signing. Thirty frozen configurations cover 74 explicit finite selection signatures without creating requirement mappings. [Finite qualification](../coverage/qualification/wide-casts-20261119q.json) checks every configuration at 257/513 bits: 60 passing originals and 120 compiled, normally exiting edits. One changes the known middle source bit after printing the source/computing the final result but before printing the cast, testing its separate observation; the other corrupts a final result bit. These are finite observation checks and AI review, not human review or exhaustive semantic mutation detection. Real/enum/dynamic/stream casts and arbitrary nested expressions are outside this extension.

<a id="wide-forces-20261119r"></a>

## Wide force and release phases (2026-11-19)

The 108 `test_gen_wide_force_*` programs reuse the existing force scheduler fixture and phase reference at six widths. Each width has 18 frozen forms across variables, continuously assigned variables, procedural continuous assignments, nets, guarded net slices and wired-or drivers. Constant, source-following and X/Z forces are observed through driver/source changes and release, using blocking or nonblocking updates and direct/task/hierarchical sites. Four-bit patterns repeat right-aligned to W bits. A W+4-bit net retains two guard bits at each end around its forced W-bit slice. Query forms print both counts/unknown flags/widths and all bits so matching counts alone cannot hide a misplaced force. No old finite rows or bindings change.

Icarus Verilog 13.0 matches 96 cases. Its 12 known failures occur during compilation: six continuously driven variable/task forms are rejected as variable continuous drivers, and six source-following net-part forces are rejected by the backend's force-to-part-select limitation. These are observed black-box build failures, not release-output differences or inferred internal causes. Verilator 5.054 matches 72 known-only cases at seeds 1/73; the 36 four-state forms remain known: 24 fail during build and 12 execute with output differences at each seed. Kirimasim 0.1.1 `a6222f0656d4` matches all 108 in four runs. Oracle tokens are Icarus for 96 cases, Verilator for six known-only net-part cases and spec-only for six four-state continuously driven variable/task cases. Standard-derived outputs stay unchanged.

Independent AI derives 816 lines with an Active/NBA interpreter and a separate per-bit calculation before reading expected files or either writer/reference. Both FIFO and LIFO orderings of the Active queue produce the same observations for these fixtures. The 624 full-value lines and 192 count/unknown/width lines cover all six target kinds, including 18 guarded slices. [Finite qualification](../coverage/qualification/wide-forces-20261119r.json) executes every frozen form at 257/513 bits: 36 passing originals and 72 compiled, normally exiting one-edit faults. The first replaces a force value with zero, and the second removes the final post-release driver update by replacing its value with zero. These are finite observations and AI review, not human review or exhaustive fault detection. Variable slices, strengths, user-defined nettypes and stacked forces are outside this extension.

<a id="wide-constant-calls-20261119s"></a>

## Wide constant controls and runtime input copies (2026-11-19)

The 36 `test_gen_wide_constant_call_*` programs extend the existing formal-context source/reference to six widths, two signs and module/package/static-class scopes. Every nested elaboration-time leaf call receives the already-declared `FIXED_ARG` parameter, and outer constant calls receive literals. Runtime wrappers and direct leaf calls receive full variable actuals whose middle bit depends on a plusarg. The leaf edits its own input copy, applies a declared-sign arithmetic right shift, and returns a declared-width value. Outputs show every input before and after the direct call, direct-leaf values/decimals, independently expected folded/runtime wrapper results, two direct constant controls, and three declared-width queries. No runtime local is passed as an actual in a nested constant call.

Icarus Verilog 13.0 matches the 24 module/package cases and rejects the 12 class forms during compilation with syntax diagnostics. These are recorded build failures, not runtime output differences or an inferred internal cause. Verilator 5.054 matches all 36 at seeds 1/73, and kirimasim 0.1.1 `a6222f0656d4` matches all 36 in four runs. Icarus supplies 24 oracle tokens and Verilator the 12 class-form tokens. Every case is known-only; no four-state behavior is inferred.

Independent AI derives 720 lines from actual statements and seals them before expectations/new-writer/old-helper access. A separate integer interpretation checks 252 typed local parameters, 792 function-return calculations, 504 local input-copy updates, 144 runtime input dependencies and caller-retention observations, 360 decimal values and 108 declared-width queries. [Finite qualification](../coverage/qualification/wide-constant-calls-20261119s.json) runs all six scope/sign forms at 257/513 bits: 12 passing originals and 48 compiled, normally exiting one-edit changes. Separate edits corrupt the folded parameter, runtime-wrapper result, direct-leaf result or caller input after the call. These are finite observation checks and AI review, not exhaustive semantic mutation coverage or human review. Noninput constant formals, arbitrary recursion and four-state function behavior are outside this extension. Original helpers/tests remain unchanged.

<a id="wide-runtime-aliases-20261119u"></a>

## Immediate aliases and return-time copies at wide widths (2026-11-19)

The 36 `test_gen_wide_runtime_alias_*` programs use exactly typed automatic locals in ordinary runtime functions. An output/inout/ref editable formal and a separate ref witness receive the same local. After editing the formal, the function reads the witness before returning: output/inout edits remain local until copy-out, while ref edits are immediately visible through the second alias. An input-formal control mutates only its copy. Neither witness formal is const-qualified or assigned. Four known seeds depend on `+nonce=1`; complete before/inside/after/return fields, input controls, outer caller retention, declared word/four-word-packed/field widths and signed decimals are checked. No noninput function is used as a constant call. Original formal-context helpers/tests remain unchanged.

Icarus Verilog 13.0 rejects all 36 during compilation. Verilator 5.054 matches all 36 at initialization seeds 1/73, and kirimasim 0.1.1 `a6222f0656d4` matches 36 in four runs. Every accepted oracle token comes from the fresh Verilator matches. These known-only cases do not establish four-state alias behavior.

Review provenance includes a rejected private fixture. Its original auxiliary 11.4.7 citation was replaced by 11.4.5 for the comparison in the plusarg-presence print. More importantly, its formal name `inside` is reserved by Annex B: all 36 original v1/v2 programs were illegal. The initial AI legality approval was explicitly withdrawn, and the invalid compiler trials are not simulator-defect or unsupported-feature evidence. The current v3 changes only that formal name and its assignment to `during_call`, retaining every expected byte. Both independent mathematical methods recompute all 648 lines from corrected actual source after prior expectation/model knowledge; no fresh source-first claim is made for that correction. Original numerical seals, wrong drafts and invalid trial records remain private, while only corrected legal source and fresh accepted tool runs enter this suite. The current review checks 96 pre-copy-out witness observations, 48 immediate-ref observations, 144 input-copy retentions, 144 runtime dependencies and declared packed widths. This is independent AI review, not human review.

[Finite qualification](../coverage/qualification/wide-runtime-aliases-20261119u.json) executes all six mode/sign forms at 257/513 bits: 12 successful originals and 36 compiled, normally exiting semantic changes. One toggles the editable formal between ref and return-time copying, one changes the input control to inout, and one returns the edited value instead of its complement. Every change produces a mismatch while retaining a legal executable. These finite faults do not prove all aliasing or scheduling behavior; static lifetime, outdated dynamic-array references, non-equivalent argument types, four-state values and arbitrary nested calls are outside this extension.

<a id="wide-format-roundtrips-20261119v"></a>

## Wide numeric text and scanning observations (2026-11-19)

The 36 `test_gen_wide_format_roundtrip_*` programs format four runtime-dependent known seeds with `%0b`, `%0h` or `%0d`, then scan that text into an equally wide signed/unsigned word. Complete source bits, exact minimum-width text and length, parsed bits, assignment count and retained source are independently expected. A destination starts at all ones, making incomplete writes visible even when scanning zero. Hexadecimal text explicitly uses `tolower()` so letter capitalization is outside this scope. The suite checks each intermediate value, rather than accepting a round trip merely because its two endpoints agree. No file I/O or four-state behavior is included.

The initial valid private design applied lowercase normalization to all formats. Icarus 13.0 rejected that method before reaching any numeric conversion. The accepted refinement retains the exact hexadecimal source and removes only identity lowercase calls and their unused citation from binary/decimal programs, whose text contains digits and an optional minus. All 504 expected lines remain unchanged. Original source-first seals and the first valid trial stay private. Both independent methods recheck the refined source after prior expectation/model knowledge; that refinement is not claimed as a fresh source-first derivation.

Fresh Icarus runs match all 24 binary/decimal cases; its 12 hex cases fail to build because `tolower` is unavailable. Verilator 5.054 matches the 24 binary/hex cases at initialization seeds 1/73; the 12 decimal cases execute with output differences in parsed values. Those differences remain explicit, not unsupported exclusions or Verilator oracle tokens. Kirimasim 0.1.1 `a6222f0656d4` matches all 36 in four runs. Oracle tokens are Icarus for 24 and Verilator for the 12 hex cases; no expected value is changed to match a tool.

Independent AI derives 504 lines with two source-only methods before opening original expectations/new writer/old helpers, while disclosing earlier decimal/scanf knowledge. A separate digit calculation checks 16 negative decimal texts, 36 minimal zero strings, 144 runtime dependencies and text/length/scan-count/source-retention observations. [Finite qualification](../coverage/qualification/wide-format-roundtrips-20261119v.json) executes all six sign/radix forms at 257/513 bits: 12 passing originals and 36 compiled, normally exiting edits. The edits complement only the formatting input, flip a parsed middle bit, or replace the conversion count with zero. These are finite checks and AI review, not human review or exhaustive proof for every format/input.

<a id="packed-read-controls-20261119w"></a>

## Literal, runtime and flat controls for packed reads (2026-11-19)

The 96 `test_gen_packed_read_control_*` programs isolate reads from the existing packed-lane write regressions. A runtime-dependent flat payload is copied to a signed two-dimensional packed array with three rows. Full flat and array values are printed before and after all reads. Each declared row is observed with literal coordinates, runtime coordinates and independently calculated static/runtime flat coordinates. Row-only programs avoid a second packed index; separate bit programs sample left/middle/right column positions on distinct rows. Runtime indices also depend on the checked `+nonce=1`. Both packed directions and inner origins -5/0 are retained. Every value remains known and every intended index is in range; no element write follows initialization.

Icarus Verilog 13.0 matches the 48 row-only programs and rejects the 48 bit programs during compilation. Verilator 5.054 matches all 96 at seeds 1/73. Kirimasim 0.1.1 `a6222f0656d4` matches the 48 row programs and the 12 bit programs with zero inner origin and descending inner range, but the other 36 bit programs report output differences in all four runs. These differences occur in programs without element writes and remain failing results, not unsupported exclusions. Oracle tokens come from 48 Icarus row matches and 48 Verilator bit matches. The read-only controls narrow the observed conditions; they do not establish an internal implementation cause.

Independent AI seals 1,728 lines from actual SV before reading expected files, the new writer or the Bank helper, disclosing earlier B-helper/concept knowledge. Independent physical-offset/integer and declaration-order/string methods agree on every expected byte. Checks cover 96 payload dependencies, 720 runtime index dependencies, 1,152 read observations, 384 whole before/after values and 288 width queries. Existing Bank helpers and all old tests remain unchanged. [Finite qualification](../coverage/qualification/packed-read-controls-20261119w.json) uses Verilator for every one of the 16 configuration forms at 257/513 bits: 32 successful originals and 64 compiled, normally exiting changes that complement separate literal/runtime read observations. The unchanged adapter's real compiler, simulation and normalization phases are captured separately and must all exit zero; source/expected, executable, runner and actual `+nonce=1` are checked. Synthetic controller checks are separate from those real observations. These are finite checks and AI review, not human review or exhaustive proof. Full kirimasim failures remain in the seven suite snapshots.

### Separate recheck of existing packed-lane tests

The [supplementary cohort](../coverage/qualification/packed-lanes-a622-recheck-20261119w.json) adds four byte-identical snapshots of the existing 192 `test_gen_packed_lane_*` programs on `a6222f0656d4`: each records 50 pass/142 runtime output differences. All 384 source/expected files match the original B proof, and the passing sets are identical to its earlier `441dddbd` runs. The original 3,456 derived lines and sealed proofs are reused for those unchanged inputs; all 768 new input/runner fingerprints and the current binary were checked independently. This adds zero tests, verdicts or mappings and is separate from the 96 new read-only programs and their seven snapshots. Raw paths/logs remain private. The four current snapshots preserve every nonpass and do not claim a fix or internal root cause.

<a id="wide-format-fields-20261119y"></a>

## Positive numeric field widths (2026-11-19)

The 72 `test_gen_wide_format_field_*` programs reuse the unchanged known-value round-trip generator at 255/256/257 and 511/512/513 bits, both signs and binary/hexadecimal/decimal formats. Only module identity, positive format field (3 or W+2), its explicit metadata and standard-derived padding expectations differ. Positive widths are minimum widths: large numbers expand without truncation; smaller decimal text receives leading spaces, while binary/hexadecimal receive leading zeros. Runtime-dependent nonce-one inputs, full source/parsed values, conversion counts, input retention and both declared widths stay visible. Exact text and string length are separate observations; successful scanning cannot hide incorrect formatting. Only hex uses explicit lowercase normalization; X/Z, files and floating point are outside this scope.

Icarus Verilog 13.0 matches 24 decimal programs, retains 24 binary runtime output differences, and cannot build 24 hex programs because `tolower()` is unavailable. Verilator 5.054 matches 48 binary/hex programs at initialization seeds 1 and 73, while 24 decimal scan runtime differences remain known failures per seed. Kirimasim 0.1.1 `a6222f0656d4` matches all 72 in four runs. Oracle tokens are 24 Icarus and 48 Verilator. Nonmatches retain their phase and reason; no expected value or engine behavior changes to match a tool.

Independent AI uses two actual-source methods, each sealed before reading current Y expectations/new writer; earlier V fixture/parser knowledge is explicit. All 1,008 expected lines agree. The set observes 186 padded vectors (66 decimal-space and 120 binary/hex-zero), 102 expansions beyond the three-character minimum, and 144 fields of exactly W+2 characters. All 576 declaration positions are checked against 248 reserved keywords. This is AI review, not human review or exhaustive format coverage.

[Finite qualification](../coverage/qualification/wide-format-fields-20261119y.json) executes 24 passing controls: both source widths 257/513, signs, radices and field choices. Seventy-two compiled, normally exiting changes corrupt a formatting argument for small fields or increase a wide field by one, flip a parsed middle bit, or replace the conversion count with zero. Every changed observation differs from the original expectation. These finite checks supplement source-derived expectations without proving all semantic faults. Old inputs, six protected ledgers, earlier history, baselines, holds and denominators remain unchanged; no new requirement mappings are added.

<a id="wide-bitvector-queries-20261119z"></a>

## Bit-vector queries around 256 and 512 bits (2026-11-19)

The 48 `test_gen_wide_bitquery_*` programs reuse all eight existing `bitvector_queries.make_case` fixtures unchanged at 255/256/257 and 511/512/513 bits. Eighteen are known-only and thirty require four-state semantics. They cover an ascending packed vector, unequal X/Z populations, successive high/middle/low writes, onehot/unknown predicates and conversion to bit, full signed function results, packed structs including tags, duplicate wide variable controls and constant-query-defined type widths. Every fixture separately checks query return widths. The known data has a low set-bit cluster, top bit and intervening zero regions; this does not claim a set bit in every possible storage region or exhaustive input coverage. Existing fixtures, helper code and old expectations remain unchanged.

Icarus Verilog 13.0 matches all 48. Kirimasim 0.1.1 `a6222f0656d4` matches all 48 in four runs. Verilator 5.054 at initialization seeds 1/73 matches the eighteen known-only programs and retains thirty known failures per seed: six variable-control build failures and twenty-four runtime output differences. These explicit standard-adapter runs attempt all 48, including four-state programs; they differ from the random comparator's pre-build X/Z exclusions. A failed build is never a successful simulation. Oracle tokens are Icarus for all 48; no expected value is derived from a tool's output.

Two independent actual-source calculations seal 276 lines before current expectations/new wrapper reads: a string-vector interpreter and a separate disjoint one/X/Z integer-plane interpreter. They check 564 queries, 252 unevaluated width queries, 144 selected writes, 66 automatic calls, thirty packed-field writes and all 264 declaration identifiers against 248 reserved keywords. Earlier query helper/parser knowledge is disclosed. Six inherited comments inaccurately claimed every storage region had a set bit at these new widths. Original prototypes, seals and the issue remain private; the accepted comment-only refinement preserves every module-body and expected byte. Its identity review occurs after prior expectation/helper knowledge and is not a fresh source-first derivation. This is AI review, not human review.

[Finite qualification](../coverage/qualification/wide-bitvector-queries-20261119z.json) executes sixteen passing originals, all eight forms at 257/513 bits, and thirty-two compiled, normally exiting changes. One changes a count/control/predicate/constant query value and another separately corrupts the printed count-query return width. These finite observations supplement normative derivations, without proving all semantic errors. Old tests, protected ledgers, earlier history, baselines, holds and denominators remain unchanged; no new requirement mappings are introduced.

<a id="wide-array-shapes-20261119ab"></a>

## Wide array dimensions and live container sizes (2026-11-19)

The 60 `test_gen_wide_array_shape_*` programs reuse all ten unchanged `array_shape_queries` fixtures at 255/256/257 and 511/512/513 bits. Only module identity changes. Declared packed/mixed arrays, nested typedefs, singleton bounds, constant query-defined widths and legal out-of-range dimension queries complement dynamic-array and queue size/geometry changes. Runtime `$bits` is isolated in twelve separate programs. Fixed queries inspect types without evaluating stored element values. Live containers observe the first element after allocation, resizing, pushes or a pop, along with dimensions and sizes; grown default-zero tails and the removed return value are modeled but not printed. This is not general payload/default-tail coverage or exhaustive rank/shape coverage.

Icarus Verilog 13.0 has no matches in this cohort. The separate [diagnostic extract](../coverage/qualification/wide-array-shapes-diagnostics-20261119ab.json) distinguishes **12 build failures**, **36 vvp runtime failures (exit 1, ERROR diagnostics and no expected output)**, and **12 runtime `$bits` output mismatches (exit 0)**. All 48 invoked normalizers exit zero. The standard snapshots retain their original known reasons; a “first line missing” reason alone must not be read as a successful runtime with a simple value difference. The source and expectations remain unchanged.

Verilator 5.054 at initialization seeds 1/73 matches thirty fixed geometry programs per seed. It retains twelve runtime-bits build failures and eighteen executed output differences: six required-X invalid-dimension results and twelve live packed-element geometry results. These explicit runs attempt four-state queries too; they do not use the random comparator's X/Z pre-build exclusion. Kirimasim 0.1.1 `a6222f0656d4` matches 48 per run and reports twelve runtime `$bits` cases explicitly unsupported in four complete runs. Twelve separate diagnostic commands confirm return code 2 with the engine's unsupported error; these are attempted commands, not successful simulations. The standard KI CLI therefore exits 1 per full cohort; those cases are retained. Oracle tokens are **30 Verilator / 30 spec-only / 0 Icarus**. Source-derived expectations are preserved for currently unimplemented operations; no failed or unsupported result receives an oracle grant.

Two independent actual-source methods seal **714 lines** before current expectations, the new wrapper or original helper reads; prior array-query knowledge is disclosed. A declaration/statement parser and a separate nested-type/cardinality/integer-container interpreter agree on every output. They check 2,466 geometry queries, 120 loop iterations, 144 unevaluated return-width queries, sixty runtime-bits queries, 36 allocations, 24 pushes, twelve pops, 24 deletes, 72 first-element reads and 108 full 32-X invalid results. All 348 declaration positions are checked against 248 reserved keywords. Empty dynamic/queue increment is -1. This is AI review, not human review.

[Finite qualification](../coverage/qualification/wide-array-shapes-20261119ab.json) records **16 passing originals / 32 compiled, normally exiting corruptions**: the six fixed forms plus dynamic/queue geometry at 257/513 bits. Fixed changes corrupt a size observation or a separately printed return width; live changes corrupt the empty size or the first live element display. The twelve explicitly unsupported runtime-bits cases remain in every formal snapshot and are outside this successful-control scope. These finite checks do not prove all semantic faults. Old tests, six protected ledgers, earlier history, baselines, holds and denominators are preserved; no new requirement mappings are added.

A [separate unchanged-case recheck](../coverage/qualification/early-fixed-a622-recheck-20261119ab.json) runs 756 earlier streaming/division/four-state/arithmetic/power/scanning/NBA cases on the same frozen `a6222f0656d4` Release binary: **four × 756 passes**, with all 1,512 source/expected files unchanged. The earlier `441dddbd0fcd` snapshots and original source-derived AI receipts remain intact; current input fingerprints and versions are verified without claiming fresh derivations, verdicts, cases or mappings. The 192 packed-lane cases were already rechecked separately in the [earlier packed-read scope](#packed-read-controls-20261119w). These 3,024 additional records are separate from the **420 official records for the new sixty cases**. No compiler-generated implementation source is read for diagnostics.

The Check documentation job now appends `-v` to its existing unittest discovery command. Cancelled quiet runs left no individual test progress, while another complete 1,602-test CI run finished in 1,720.717 seconds with the existing nine optional FST skips. Completed test names will make a later stop easier to locate. The tests, assertions, skip policy, pinned runner, inherited 60-minute budget and other jobs are unchanged; this does not establish a host-level cause for earlier cancellations.

<a id="typed-lhs-pattern-conditions-20261120"></a>

## Typed LHS assignment-pattern conditions (Verilator 5.054)

The 5.054 release accepts four designs that 10.9 forbids: a non-bit-stream `real` member, keyed rather than positional notation, an assignment-compatible integral member of the wrong width, and an assignment-compatible integral RHS of the wrong width. The cases are `ch10/test_illegal_typed_lhs_pattern_real_member_not_bitstream`, `ch10/test_illegal_typed_lhs_pattern_integral_pair_keys`, `ch10/test_illegal_typed_lhs_pattern_integral_member_width_only` and `ch10/test_illegal_typed_lhs_pattern_rhs_width_only`. Both seeds 1 and 73 accept them, so their oracle remains `spec`. Legalized controls and independent source derivation isolate each violated condition. Untyped LHS syntax is unsupported by this release and is not a semantic comparison.

<a id="covergroup-distribute-first-20261120"></a>

## Covergroup filtering and distribution order (Verilator 5.054)

`ch19/test_cg_with_construction_freezes_filter` constructs two covergroups with `ceiling=5`, then changes it to 2. Clause 19.5.1.1 B011 evaluates the filter at construction. With two bins over 0 through 5, filtering before distribution gives `{0,1}` and `{2,3,4}`; `distribute_first` instead gives `{0,1,2}` and `{3,4}`. After sampling 2 then 1, the expected coverages are therefore `filter=100 distribute=50`. Verilator 5.054 reports `filter=100 distribute=100` at both seeds 1 and 73. The expected value remains 50 and the oracle remains `spec`. This observes a distribution-order difference without establishing an internal implementation cause or a separate failure of construction-time capture.

<a id="sv2023-thin-features-20261121"></a>

## Features added by 1800-2023 (Verilator 5.054)

The tests added on 2026-11-21 for features added by 1800-2023 (see [the tests of the features added by 1800-2023](sv2023-features.en.md); saved runs at [seed 1](../coverage/results/sv2023-thin-20261121-verilator5.054-seed1.json) and [seed 73](../coverage/results/sv2023-thin-20261121-verilator5.054-seed73.json)) show these differences (constructs that a release does not support are left out):

- With an interface instance as the argument, `$timeunit` and `$timeprecision` return the values of the calling module (20.4.1). The difference that `$timeprecision` without an argument returns the simulation precision (the 20.4.1 row) remains. `ch20/test_timeunit_package_interface_program_nested`, `ch20/test_timeunit_timescale_precedence`
- It accepts `int` as the default of a type parameter restricted with `type enum` (6.20.3). `ch6/test_illegal_enum_restricted_type_parameter_default_int`
- It accepts a class that replaces a constraint that an intermediate class declared `:extends :final` (18.5.2). `ch18/test_illegal_constraint_final_replacement_replaced`

<a id="requirement-gaps-20261121"></a>

## Tests for requirements without tests (2026-11-21)

The tests added on 2026-11-21 for requirements without tests (saved runs of [Icarus Verilog 13.0](../coverage/results/reqgap7-20261121-icarus13.json) and of Verilator 5.054 at [seed 1](../coverage/results/reqgap7-20261121-verilator5.054-seed1.json) and [seed 73](../coverage/results/reqgap7-20261121-verilator5.054-seed73.json)) show these differences (constructs that a release does not support are left out):

- Icarus Verilog 13.0 evaluates the right-hand side of a procedural assign and a force of a variable only once, and does not update the target when an operand changes later (4.9.2). `ch4/test_procedural_continuous_assign_force_track_operands`
- Icarus Verilog 13.0 accepts `$bits` around the call of a function that returns a dynamic type, and the `$bits` of a dynamic array as the value of a localparam (20.6.2). `ch20/test_illegal_bits_encloses_queue_returning_call`, `ch20/test_illegal_bits_dynamic_array_in_localparam`
- Verilator 5.054 misses one change of the value of the expression in `$changing_gclk` (16.9.4). `ch16/test_changing_gclk_sampled_expression_value`
- Verilator 5.054 writes only the lines of the last of three `$fmonitor` calls active on three files at the same time (21.3.2). `ch21/test_fmonitor_radix_variants_simultaneous`

<a id="singleton-product-constraint"></a>

## Signed singleton product in a constraint (Verilator 5.054)

At seeds 1 and 73, the first `randomize()` in `ch18/test_product_constraint_signed_singleton` returns 0 and leaves the dynamic array empty. The mandated size is one. Its sole signed four-bit element can be −8, so the product of the single projected value `int'(item) - 1` can satisfy the target −9 (18.5.7.2, 7.12.3). [Test](../tests/ch18/test_product_constraint_signed_singleton.sv) · [Expected output](../tests/ch18/test_product_constraint_signed_singleton.expected)

<a id="package-imports-across-functions"></a>

## Package imports across sibling functions (Verilator 5.054)

The first function reads the module’s wildcard-imported `token` and its own local `spare`. The sibling should read the same `token` (11) and the explicitly imported `spare` (23). At seeds 1 and 73 Verilator printed `first=1103 sibling=1113`, giving the sibling the first package’s `spare` (13). It also accepted a conflicting explicit import of `token` after the first function had referenced it. Icarus Verilog 13.0 produced `first=1103 sibling=1123` and diagnosed the conflict. [Legal case](../tests/ch26/test_package_wildcard_binding_across_functions.sv) · [Conflicting import](../tests/ch26/test_illegal_package_explicit_import_after_nested_reference.sv)

<a id="waveforms-read-with-wellen-2026-12-01"></a>

## Waveforms read with wellen (2026-12-01)

The [waveform tests](wave-tests-20261201.md) read the VCD and FST dumps back with wellen. Their runs with [Icarus Verilog 13.0](../coverage/wave/wave-20261201-icarus13.json) and [Verilator 5.054](../coverage/wave/wave-20261201-verilator5.054.json) show these differences (constructs that a release does not support, such as `alias` in Icarus Verilog 13.0, are left out):

- Icarus Verilog 13.0 writes every net as `wire`, where 21.7.2.1 has a var type for each kind of net and 21.7.2.3 makes only a `uwire` a `wire`, and does not dump `tri0` and `tri1` nets at all. `ch21/test_wave_vcd_var_types_of_net_kinds`
- Icarus Verilog 13.0 writes a `time` variable as `reg` of size 64 instead of `time` (21.7.2.1). `ch21/test_wave_vcd_var_type_of_time_variable`

- Verilator 5.054 writes every variable of a VCD dump as `wire`, where 21.7.5 gives `reg` and `integer`, and writes an unpacked array, which 21.7.5 leaves out (as one vector in VCD, as a scope of its elements in FST). `ch21/test_wave_hierarchy_and_variable_count`, `ch21/test_wave_values_four_state_and_real`, `ch21/test_wave_viewer_sensitive_names`, `ch21/test_wave_alias_nets_share_values`, `ch21/test_wave_vcd_var_types_of_net_kinds`, `ch21/test_wave_vcd_var_type_of_time_variable`
- Verilator 5.054 ignores `$dumpoff`: it writes no checkpoint of x and goes on dumping changes until `$dumpon` (21.7.1.3). `ch21/test_wave_dump_off_on_all_flush_timing`
- Verilator 5.054 ignores `$dumplimit` and dumps changes after the file has passed the limit (21.7.1.5). `ch21/test_wave_dump_limit_stops_changes`

<a id="real-negative-zero-20261201"></a>

## Negative zero of a real (2026-12-01)

In `ch6/test_real_unary_minus_zero_keeps_sign`, Icarus Verilog 13.0 gives the positive zero for `-zero` at run time and for the initializer `-0.0` of a real variable, although §6.12 gives a real the representation of a C double and §11.4.3 has unary minus negate its operand; the real parameter `-0.0` keeps its sign. Verilator 5.054 gives the expected output at seeds 1 and 73. [Saved run](../coverage/results/real-negative-zero-20261201-icarus13.json)

<a id="narrow-function-argument-priority-20261202"></a>

## Priority of a narrow function argument in a constraint (Verilator 5.054)

In `ch18/test_constraint_function_argument_priority_holds_for_narrow_arguments`, Verilator 5.054 never fails a call at seeds 1 and 73 for arguments of 1, 2 and 4 bits: it picks `y == 0` with the lower constraints in view. §18.5.11 solves a random function argument first, "without considering lower priority constraints at all", so `y` is drawn over all its values (§18.4.1) and a call fails whenever it is not 0; the test expects at least 32, 64 and 96 failures of 128 calls. [Test](../tests/ch18/test_constraint_function_argument_priority_holds_for_narrow_arguments.sv)

<a id="string-element-methods-20261202"></a>

## String methods on array elements and structure members (2026-12-02)

In `ch6/test_string_methods_on_array_elements_and_structure_members`, Icarus Verilog 13.0 rejects `putc` called on an element of a string array as an enable of an unknown task, and Verilator 5.054 stops with an internal error (`AstNode is not of expected type, but instead has type 'ARRAYSEL'`) on the same call. §6.16 lets the string methods apply to any string expression with the dot notation, and §6.16.2 has `putc` replace a character of its receiver. Icarus Verilog 13.0 also has no unpacked structures. [Test](../tests/ch6/test_string_methods_on_array_elements_and_structure_members.sv)

<a id="string-conditional-method-result-20261205"></a>

## Conditional operator with a string method result (2026-12-05)

While `ch21/test_vcd_vector_net_bits_keep_declared_indices` was being written, Icarus Verilog 13.0 stopped on an internal assertion (`draw_eval_vec4`, `eval_vec4.c` line 1360) when one operand of the conditional operator was the result of a string method, as in `name = open < 0 ? reference : reference.substr(0, open - 1);` with `reference` and `name` of type `string`. Both operands are `string`, so the operator yields that type (§11.4.11, §6.16.8). The test uses `if`–`else` instead, and no test of the suite shows the failure; this is an observation, not a counted difference. kirimasim 402f217b runs the same statement.

<a id="assertion-control-differences"></a>

## Assertion control and concurrent assertions (2026-12-05)

Differences found by the [assertion control cross](interaction-verification.en.md#assertion-control) and by [bit vector functions in assertions](interaction-verification.en.md#assertion-vector-query) with concurrent assertions added.
- **Verilator 5.054, Kill:** `$assertkill` and `$assertcontrol(5, …)` do not flush the reports of `assert #0` and `assert final` queued in the same time slot, and the report at time 1 appears as it does after Off. By 20.11, Kill flushes the queued reports of deferred assertions, which then do not mature. In the selection these are [one `#0` case](../tests/gen/ch20/test_gen_cross_assertctl_kill_task_observed_top_name_queued_fail.sv) and [one `final` case](../tests/gen/ch20/test_gen_cross_assertctl_kill_all_types_final_child_scope0_queued_pass.sv).
- **Verilator 5.054, levels:** a control given the top scope with levels 1 also acts on the assertion of a child instance. levels follows 21.7.1.2, where 1 means the scope alone. In the selection this is [one PassOff case](../tests/gen/ch20/test_gen_cross_assertctl_passoff_task_simple_child_scope1_before_pass.sv).
- **All legal rows:** over all 1,984 rows of `assertion_control@1`, Verilator 5.054 (seed 1) matches 1,786. The factor counts of the 198 differing rows equal those derived from the two causes above (114 rows with a levels-1 control applied to the child instance and 84 rows where Kill keeps the report). Over all 510 rows of `assertion_vector_query@2` it matches 253; 180 of the 257 differing rows are `always_comb` rows.
- **Icarus 13.0:** it does not define the assertion control system tasks (`$assertoff() is not defined by any module`) and rejects concurrent assertions with `sorry: concurrent_assertion_item not supported`.

<a id="verilator-development-specparam-20261205"></a>

## Development version: a parameter value that uses a specparam is accepted (Verilator, 2026-12-05)

This item is not a difference of a release. The test name is in a code block so that the report of the differences does not count it.
In the [manual Nightly of 2026-12-05](https://github.com/kurochan001/kirimasim-tests/actions/runs/47454250154), the latest Verilator `master` (`5.055 devel rev v5.054-531-gd246a9d5`) accepted the illegal design of this test. `v5.054-511-g53f7e427`, in the Nightly of the day before, rejected it.

```
ch6/test_illegal_parameter_from_specparam
```

`tDelay` in `parameter int P = tDelay + 1;` is a specparam. By 6.20.5, a parameter cannot be assigned a constant expression that includes a specify parameter.
Verilator 5.052, the release in `:oracle:`, rejects this line. This is an observation of a Nightly run; it was not reproduced locally and has not been reported.

<a id="lyra-nightly-20261220"></a>

## Lyra development builds and seven new mismatches

We compared the [last complete Lyra run](https://github.com/kurochan001/kirimasim-tests/actions/runs/50177507455)
(`269630710ebb`) with [Nightly 50546960610](https://github.com/kurochan001/kirimasim-tests/actions/runs/50546960610)
(`e6606db171b9`). The runner and the inputs of all seven tests below have the same hashes in both runs.
On x86-64 Linux with GCC 13.3, we built the same Lyra revision and reran all seven
with the suite runner. The input hashes, verdicts and reasons matched the Nightly
artifacts. All seven passed `lyra check`. The comparisons below use local copies.

Two tests previously matched.

```
ch13/test_constant_function_call_constant_argument_forms
ch16/test_nonvacuous_if_nonoverlap_instance_disable
```

**Constant functions (13.4.3).** `lyra build` succeeds, but the generated program
receives `SIGSEGV` before it prints the line for `u5`. `lyra run` exits with status
139. Replacing only `cf_util::twice(N + 1)` with `2 * (N + 1)` restores both expected
lines. A single module also reproduces the crash.

```systemverilog
module u #(parameter int N = 5);
  class C; static function int f(int x); return x*2; endfunction endclass
  localparam int K = C::f(N);
  initial $display("%0d", K);
endmodule
```

Both `C::f(5)` and `2 * N` print `10` in place of `C::f(N)`.

**Nonvacuous success (16.12.18, 16.14.8).** The property `p_gate_q(a, property q)`
has body `a |-> q`. At `p_gate_q(go, g2 |-> x)`, Lyra reports an internal error in
`LowerSequenceExpr` about a property operator in a sequence. Writing
`go |-> (g2 |-> x)` directly gives the full expected output. In a single assertion,
passing a Boolean as `q` works, while passing an implication or a negated property
reproduces the error.

Five tests previously marked unsupported now produce output that differs.

```
ch16/test_abort_nested_sync_forms
ch16/test_assertion_default_strength_at_end_of_trace
ch16/test_assume_property_defaults_to_weak_at_end_of_trace
ch16/test_cover_property_defaults_to_strong_under_property_negation
ch16/test_cover_property_negated_explicit_strong_runs_no_pass_at_end_of_trace
```

**Nested aborts (16.12.14).** In the first phase, both conditions are sampled high
at tick 1. The outer `sync_reject_on` takes precedence over the inner `accept_on`,
so the test expects one failure of `n4`. Lyra reports zero. This is the only
counter that differs in any phase. Making both operators synchronous or both
asynchronous gives one failure in that phase. Lyra's
[abort check](https://github.com/hankhsu1996/lyra/blob/e6606db171b9b569a0adf7780e798944fd8a7863/src/lyra/runtime/attempt_evaluation.cpp#L1328-L1344)
skips synchronous conditions when it checks between ticks, so it can act on the
inner condition alone.

**Unfinished attempts (16.12.2, 16.12.21, F.5.3.2).** In the last four tests,
`start ##[1:$] done` starts at time 5. The run ends at time 7, before the next
tick. The suite treats both the weak answer (Holds) and the strong answer
(Pending) as unfinished and expects only `end of run at 7`. Lyra
[selects an action for each open attempt](https://github.com/hankhsu1996/lyra/blob/e6606db171b9b569a0adf7780e798944fd8a7863/src/lyra/runtime/evaluation_attempts.cpp#L348-L364)
using the truth value on the trace so far (F.5.3.1). The same extra lines appear
with a fixed delay of `##1`.

| Test, in the order above | Lines after `end of run at 7` |
|---|---|
| Assertion | `weak completed`, `strong failed` |
| Assumption | `implicit completed`, `strong assumption failed` |
| Negated cover with default strength | `implicit cover matched` |
| Negated cover with explicit strong | `strong cover matched` |

<a id="nested-default-162"></a>

## Nested array defaults (10.9, 10.9.1)

In [#162](https://github.com/kurochan001/kirimasim-tests/issues/162), the
[test](../tests/ch10/test_nested_default_assignment_pattern.sv) uses
`int a[4][4] = '{default: '{default: 7}};`. The outer default reaches
each `int`, where each bit receives the low bit of 7. The expected line
is `a: -1 -1 -1`. Giving the inner pattern the row type with
`typedef int row_t[4];` and `row_t'{default: 7}` makes each row match
and gives `a: 7 7 7`.

We repeated the initialization with 6 to check which bit reached each
element. Each pair below gives the values for 7 and 6, in that order.
All 16 elements agreed within each run.

| Simulator | Untyped | Explicit row type |
|---|---|---|
| kirimasim `ff40ec38f617`, Lyra `e6606db171b9` | −1, 0 | 7, 6 |
| Verilator 5.052 and 5.054, Ghost, Icarus Verilog 14.0 devel `eb2f75a2`, Xezim 0.11.8 `5b13f04931ea` | 7, 6 | 7, 6 |

kirimasim and Lyra matched all three lines of the full test. Xezim 0.11.8
printed `a: 7 7 7` and matched the lines for `b` and `data`.
The Icarus row covers the isolated array only. That build rejects the
scalar default in `b` and the dynamic array of fixed-size rows in `data`.
Icarus 14.0 devel `ca6b8d376` rejected the syntax of both `a` and `b`.

<a id="composition-20261222"></a>

## 2026-12-22 — Division, matrix defaults and DPI tokens

The two [unsigned division examples](composition.md#division) use the exact
operands from the original seeds. In Icarus Verilog 13.0,
[test_unsigned_divmod_seed_20261221040](../tests/ch11/test_unsigned_divmod_seed_20261221040.sv)
exceeded the 60-second vvp timeout. For
[test_unsigned_divmod_seed_20261221054](../tests/ch11/test_unsigned_divmod_seed_20261221054.sv)
the quotient ended in `0787878787878787` instead of `0751d59f503c7766`.
The remainder agreed. Icarus 14.0 devel `eb2f75a2` and Verilator 5.054
matched both results for both tests.

The following Verilator 5.054 results held with seeds 1 and 73.

- [test_structure_matrix_member_defaults](../tests/ch7/test_structure_matrix_member_defaults.sv)
  showed 0, 0, 0 for the three default cells instead of 11, 22, 23.
  [test_associative_matrix_member_missing_update](../tests/ch7/test_associative_matrix_member_missing_update.sv)
  showed 0, 1, 0 after the first increment instead of 12, 23, 23.
  The tag was 7 in each case (§7.2.2, §7.8.7).
- [test_pattern_associative_records_array_members](../tests/ch21/test_pattern_associative_records_array_members.sv)
  and [test_pattern_associative_records_matrix_members](../tests/ch21/test_pattern_associative_records_matrix_members.sv)
  found the field names in `%p`. Neither pair of valid enum names was
  present as expected by §21.2.1.6. We leave spacing and the compact
  `%0p` spelling open.
- [test_svdpi_h_mask_expansion_only](../tests/ch35/test_svdpi_h_mask_expansion_only.sv)
  reports different tokens for `SV_MASK`. The header uses an unsigned
  hexadecimal literal (H.10.1.2, I.3). The independent
  [numeric test](../tests/ch35/test_svdpi_h_mask_numeric_boundaries.sv)
  matches at the tested boundaries.

<a id="target-capture-20261222"></a>

## 2026-12-22 — Input conversion and target capture

Seeds 20300002522 and 20300003545 from the local comparison reduced to
calls of a function with a two-state input (§6.11.2, §13.5.1). In Icarus
Verilog 13.0 and 14.0 devel `eb2f75a2`,
[test_byte_formal_after_division](../tests/ch6/test_byte_formal_after_division.sv)
keeps all X bits in the continuous call when the divisor contains X/Z or
is zero. The same call made procedurally gives zero, as does passing a
wire carrying the quotient to a procedural call.
[test_bit_formal_after_modulus](../tests/ch6/test_bit_formal_after_modulus.sv)
shows the same difference for a zero divisor. The continuous call gives
X. Both `always_comb` and the procedural call give zero. Known inputs
before or after these events distinguish the conversion from a stuck output.

Verilator 5.054 gave the following results with initialization seeds 1 and 73.

- [test_nba_instance_part_rebind](../tests/ch10/test_nba_instance_part_rebind.sv)
  changed bits 66 through 62 on the second object. The first object was
  selected at the time of scheduling (§10.4.2).
- [test_nba_virtual_interface_concat_rebind](../tests/ch10/test_nba_virtual_interface_concat_rebind.sv)
  and [test_nba_virtual_interface_fixed_parts_rebind](../tests/ch10/test_nba_virtual_interface_fixed_parts_rebind.sv)
  both printed `after 01 80 a2 3d`. The captured handle should have
  produced `after a1 8d 12 34` (§10.4.2, §25.9).
- It accepted a direct [array element](../tests/ch18/test_illegal_scope_randomize_array_element.sv)
  and [class property](../tests/ch18/test_illegal_scope_randomize_instance_property.sv)
  as arguments of scope randomization. It rejected a direct
  [record member](../tests/ch18/test_illegal_scope_randomize_record_member.sv).
  The grammar in §18.12 allows variable identifiers in this list.

<a id="queue-row-20261222"></a>

## 2026-12-22 — A queue row after erasing a different record

In [test_queue_record_matrix_row_ref_move](../tests/ch7/test_queue_record_matrix_row_ref_move.sv),
the task holds a reference to a row of the last record. The caller inserts
a guard at the front and removes the record immediately before the target.
Both methods must preserve the reference because the target survives
(§7.10.3). The caller writes 81 while the task is waiting. The task sees
81 and writes 99 after the deletion. The final read must see 99.

With one earlier record, Verilator 5.054 produced 99 locally on macOS.
[The Ubuntu 24.04 run](https://github.com/kurochan001/kirimasim-tests/actions/runs/50912629774/job/157160938948)
left 81. Separate probes with two, three or four earlier records also
left 81 on macOS with seeds 1 and 73. The regression now exercises one
and two earlier records. We keep 99 for both and use the standard as the
oracle. The linked local runs in the [comparison table](composition.md#focused)
record the mismatch.

<a id="selected-one"></a>

## 2026-12-22 — Continuous division by one

In [test_continuous_division_by_selected_one](../tests/ch11/test_continuous_division_by_selected_one.sv),
Icarus 13.0 and 14.0 devel `eb2f75a2` returned zero for the 65- and 70-bit
continuous quotients. In both versions the same expressions evaluated
procedurally preserved the dividends `157f5d4825faa4570` and
`2424e17f6e425fcbee`. The 64-bit control, division by three and both
remainders matched. The complete output matched with kirimasim 0.7.1,
Verilator 5.054 (seeds 1 and 73), Ghost and Xezim 0.11.8.

<a id="external-regressions-20261225"></a>

## Tests added on 2026-12-25

The 43 tests added on 2026-12-25 (saved runs of [Icarus Verilog 13.0](../coverage/results/external-regressions-20261225-icarus13.json) and of Verilator 5.054 at [seed 1](../coverage/results/external-regressions-20261225-verilator5.054-seed1.json) and [seed 73](../coverage/results/external-regressions-20261225-verilator5.054-seed73.json)) show these differences (constructs that a release does not support are left out):

- Icarus Verilog 13.0 lets a continuous assignment win over the supply value of an element of a `supply0` array (28.15.3). `ch28/test_supply_net_arrays_resolve_each_element`
- Icarus Verilog 13.0 returns `vpiBinaryConst` as the `vpiConstType` of the sized decimal and hexadecimal literals in a system task call (37.59). `ch37/test_vpi_literal_argument_constant_types`
- Icarus Verilog 13.0 ends with a failed internal check on a class declared in a generate block (27.3). `ch27/test_same_class_name_in_generate_blocks`
- Verilator 5.054 gives 0 for a signed value `inside` a set with an unsigned value of more bits, although `==` of the two is 1 (11.4.13, 11.8.1). `ch18/test_constraint_inside_mixed_signedness`
- Verilator 5.054 rejects an associative array in the set of `inside`. 11.4.13 lets an unpacked array stand for its elements and names no exception. `ch11/test_inside_associative_array_values`
- Verilator 5.054 rejects a nonblocking assignment to a class property in a task of the class as one to an automatic variable (6.21, 10.4.2). `ch10/test_nonblocking_assignment_copies_class_handle`
- Verilator 5.054 runs a `$display` attached to a sequence at a tick where the condition of the sequence is false (16.11). `ch16/test_sequence_match_item_sampled_arguments`
- Verilator 5.054 never takes a `randcase` item whose weight has only bit 79 set (18.16). `ch18/test_randcase_weights_wider_than_64_bits`
- Verilator 5.054 returns 0 from `std::randomize` for a dynamic array and a queue with constraints on their sizes, and does not resize them (18.12, 18.4). `ch18/test_scope_randomize_array_variables`
- Verilator 5.054 stops with an internal error when the default value of a `sample` argument calls a function of the module (19.8.1, 13.5.3). `ch19/test_sample_default_argument_calls_function`
