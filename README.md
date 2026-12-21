# Nightly results of kirimasim-tests

[English](README.md) / [日本語](README.ja.md)

The [nightly workflow](https://github.com/kurochan001/kirimasim-tests/actions/workflows/nightly.yml) of [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) writes this branch. Each night it runs the simulation tests on `main` with each simulator, adds the results to `history.json` and draws the charts below. The suite total includes formal-only tests. Each simulator row counts simulation tests. Local runs can also be imported and are marked `local`. A test matches when its output and specified checks agree with the expected result, or an illegal design is rejected with the required diagnostic; see the suite's README for what each status means.

Latest run: 2026-12-21 03:33 UTC, suite commit [`ebb2dbe`](https://github.com/kurochan001/kirimasim-tests/commit/ebb2dbee850f549b911123d7347de44bf72eff00), 23135 tests, [workflow run](https://github.com/kurochan001/kirimasim-tests/actions/runs/50689184938).

## Latest results per simulator

Each row and chapter-table column uses that simulator's most recent recorded run. Dates, suite commits and test counts can differ; older results retain their own dates and are not treated as part of the latest run.

A green workflow does not mean every test passed: [why Differ can remain](https://github.com/kurochan001/kirimasim-tests/blob/ebb2dbee850f549b911123d7347de44bf72eff00/docs/faq.en.md#q11-why-can-nightly-be-green-with-differ-results). Read [status meanings and per-test evidence](https://github.com/kurochan001/kirimasim-tests/blob/ebb2dbee850f549b911123d7347de44bf72eff00/docs/faq.en.md#q9-what-do-match-differ-known-difference-and-unsupported-mean) before comparing totals.

| Simulator | Version | Run (UTC) | Suite | Source | Match | Differ | Known differences | Unsupported |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| Icarus Verilog | Icarus Verilog version 14.0 (devel) (s20260301-1708-geb2f75a2) | 2026-12-21 03:33 | [`ebb2dbe`](https://github.com/kurochan001/kirimasim-tests/commit/ebb2dbee850f549b911123d7347de44bf72eff00) | nightly | 12827 (56.1%) | 21 | 10015 | 0 |
| Verilator | Verilator 5.055 devel rev v5.054-669-g5e643a06 | 2026-12-21 03:33 | [`ebb2dbe`](https://github.com/kurochan001/kirimasim-tests/commit/ebb2dbee850f549b911123d7347de44bf72eff00) | nightly | 11851 (51.8%) | 27 | 10985 | 0 |
| kirimasim | kirimasim 0.7.0 (commit 1e2a3d39651f), built with GNU 13.3.0 | 2026-12-21 03:33 | [`ebb2dbe`](https://github.com/kurochan001/kirimasim-tests/commit/ebb2dbee850f549b911123d7347de44bf72eff00) | nightly | 20982 (91.8%) | 803 | 1 | 1077 |
| Lyra | Lyra (commit f325bb716d15) | 2026-12-21 03:33 | [`ebb2dbe`](https://github.com/kurochan001/kirimasim-tests/commit/ebb2dbee850f549b911123d7347de44bf72eff00) | nightly | 19764 (86.4%) | 1042 | 0 | 2057 |
| Ghost | private build f2f5062cfedb | 2026-12-21 03:33 | [`ebb2dbe`](https://github.com/kurochan001/kirimasim-tests/commit/ebb2dbee850f549b911123d7347de44bf72eff00) | nightly | 22853 (100.0%) | 7 | 2 | 1 |
| Xezim | xezim version 0.11.8 (commit 5b13f04931ea) | 2026-12-21 03:33 | [`ebb2dbe`](https://github.com/kurochan001/kirimasim-tests/commit/ebb2dbee850f549b911123d7347de44bf72eff00) | nightly | 17272 (75.5%) | 5559 | 0 | 32 |

Ghost: 2 verified alternative standard readings (in Known), 1 not-applicable simulator-specific tests (in Unsupported). The historical totals and denominator retain these records; the README progress chart separates them.

### Normative test match rate (separate from historical totals)

The denominator includes applicable core tests and the independent scalar/array VPI probes; unsupported normative tests remain applicable. Only explicitly designated interpretation probes and tool-specific N/A are excluded. Missing evidence withholds the rate. Historical Match above is unchanged. D/O are observations, not normative passes. See the [interpretation ledger](https://github.com/kurochan001/kirimasim-tests/blob/main/coverage/interpretation-splits.json).

| Simulator | Normative match | Normative differ / known / unsupported / missing | D / O / error / unsupported / missing | N/A |
| --- | ---: | --- | --- | ---: |
| Icarus Verilog | 12827/22863 (56.1%) | 22 / 10013 / 1 / 0 | 0 / 0 / 1 / 1 / 0 | 0 |
| Verilator | 11851/22862 (51.8%) | 29 / 10982 / 0 / 0 | 0 / 0 / 2 / 0 / 0 | 1 |
| kirimasim | 20982/22862 (91.8%) | 801 / 0 / 1079 / 0 | 0 / 0 / 0 / 2 / 0 | 1 |
| Lyra | 19764/22862 (86.4%) | 1041 / 0 / 2057 / 0 | 0 / 0 / 0 / 2 / 0 | 1 |
| Ghost | 22854/22862 (100.0%) | 8 / 0 / 0 / 0 | 0 / 1 / 1 / 0 / 0 | 1 |
| Xezim | 17272/22862 (75.5%) | 5559 / 0 / 31 / 0 | 0 / 0 / 2 / 0 / 0 | 1 |

D = diagram-oriented observation; O = actual-owner-oriented observation. Per-probe verdicts and fingerprints are in history.json and latest/*.json.

Ghost is an unidentified simulator taking part before its public debut. For now, only its test results step out from behind the curtain. Its name, source and build logs remain private; build IDs are executable hashes.

![Tests that match their expected results](charts/overview.svg?v=20261221T033341)

![Share of the tests that match](charts/rate.svg?v=20261221T033341)

## Changes in the latest run

Tests that match now but did not in the previous run of the same simulator, and tests that matched then but do not now. Tests added to the suite are counted in the table above.

### Icarus Verilog

Newly match (9): `ch10/test_constant_assignment_pattern_members_in_constant_contexts`, `ch6/test_illegal_force_class_property`, `ch8/test_illegal_local_member_from_subclass`, `gen/ch23/test_gen_cross_paramtype_struct_concat_both`, `gen/ch23/test_gen_cross_paramtype_struct_narrow_ordered`, `gen/ch23/test_gen_cross_paramtype_struct_sized_defparam`, `gen/ch23/test_gen_cross_paramtype_struct_ssized_local`, `gen/ch23/test_gen_cross_paramtype_struct_sum_default`, `gen/ch23/test_gen_cross_paramtype_struct_wide_named`

### kirimasim

Newly match (343): `ch10/test_assignment_like_contexts`, `ch10/test_nested_default_assignment_pattern`, `ch11/test_inside_nested_unpacked_arrays`, `ch15/test_bounded_mailboxes_complete_two_serial_round_trips`, `ch20/test_bits_empty_dynamic_is_zero`, `ch21/test_format_string_unpacked_byte_array_order`, `ch21/test_sformat_format_expression_forms`, `ch21/test_sscanf_sources_and_string_targets`, `ch21/test_swrite_unpacked_byte_array_order`, `ch5/test_string_literal_cast_justification`, `ch5/test_string_literal_to_unpacked_byte_array`, `ch6/test_aggregate_dynamic_cast_incompatible`, `ch6/test_bitstream_array_to_packed_order`, `ch6/test_bitstream_cast_destination_layout`, `ch6/test_bitstream_cast_dynamic_array_size_mismatch_runtime_error`, `ch6/test_bitstream_cast_source_orders`, `ch6/test_cast_function_and_static_enum_coercion`, `ch6/test_cast_packed_struct_member`, `ch6/test_cast_task_enum_value_runtime_error`, `ch6/test_cast_unpacked_struct_bits_round_trip`, `ch6/test_ch6_extra_cast_task_runtime_error`, `ch6/test_member_access_cast`, `ch6/test_param_declaration_forms_aggregates_selects`, `ch6/test_type_identity_per_instance_cast`, `ch7/test_array_method_index_argument`, `ch7/test_array_whole_slice_equality_operations`, `ch7/test_assoc_array_assign`, `ch7/test_associative_array_copy_order_and_delete`, `ch7/test_nested_rows_resize_dynamic_target_and_respect_queue_bound`, `ch7/test_queue_of_fixed_rows_copies_into_fixed_array_by_position`, `ch8/test_class_property_queue_initializers_keep_element_types`, `ch8/test_member_access_chain`, `ch9/test_timed_nested_fork_conditionals_keep_activation_formals`, `gen/ch11/test_gen_array_conditional_w129_dynamic_record_all_different`, `gen/ch11/test_gen_array_conditional_w129_dynamic_record_all_equal`, `gen/ch11/test_gen_array_conditional_w129_dynamic_record_mixed`, `gen/ch11/test_gen_array_conditional_w129_dynamic_record_resize`, `gen/ch11/test_gen_array_conditional_w129_queue_record_all_different`, `gen/ch11/test_gen_array_conditional_w129_queue_record_all_equal`, `gen/ch11/test_gen_array_conditional_w129_queue_record_mixed`, `gen/ch11/test_gen_array_conditional_w129_queue_record_resize`, `gen/ch11/test_gen_array_conditional_w31_dynamic_record_all_different`, `gen/ch11/test_gen_array_conditional_w31_dynamic_record_all_equal`, `gen/ch11/test_gen_array_conditional_w31_dynamic_record_mixed`, `gen/ch11/test_gen_array_conditional_w31_dynamic_record_resize`, `gen/ch11/test_gen_array_conditional_w31_queue_record_all_different`, `gen/ch11/test_gen_array_conditional_w31_queue_record_all_equal`, `gen/ch11/test_gen_array_conditional_w31_queue_record_mixed`, `gen/ch11/test_gen_array_conditional_w31_queue_record_resize`, `gen/ch11/test_gen_array_conditional_w33_dynamic_record_all_different`, `gen/ch11/test_gen_array_conditional_w33_dynamic_record_all_equal`, `gen/ch11/test_gen_array_conditional_w33_dynamic_record_mixed`, `gen/ch11/test_gen_array_conditional_w33_dynamic_record_resize`, `gen/ch11/test_gen_array_conditional_w33_queue_record_all_different`, `gen/ch11/test_gen_array_conditional_w33_queue_record_all_equal`, `gen/ch11/test_gen_array_conditional_w33_queue_record_mixed`, `gen/ch11/test_gen_array_conditional_w33_queue_record_resize`, `gen/ch11/test_gen_array_conditional_w65_dynamic_record_all_different`, `gen/ch11/test_gen_array_conditional_w65_dynamic_record_all_equal`, `gen/ch11/test_gen_array_conditional_w65_dynamic_record_mixed`, `gen/ch11/test_gen_array_conditional_w65_dynamic_record_resize`, `gen/ch11/test_gen_array_conditional_w65_queue_record_all_different`, `gen/ch11/test_gen_array_conditional_w65_queue_record_all_equal`, `gen/ch11/test_gen_array_conditional_w65_queue_record_mixed`, `gen/ch11/test_gen_array_conditional_w65_queue_record_resize`, `gen/ch11/test_gen_array_conditional_w7_dynamic_record_all_different`, `gen/ch11/test_gen_array_conditional_w7_dynamic_record_all_equal`, `gen/ch11/test_gen_array_conditional_w7_dynamic_record_mixed`, `gen/ch11/test_gen_array_conditional_w7_dynamic_record_resize`, `gen/ch11/test_gen_array_conditional_w7_queue_record_all_different`, `gen/ch11/test_gen_array_conditional_w7_queue_record_all_equal`, `gen/ch11/test_gen_array_conditional_w7_queue_record_mixed`, `gen/ch11/test_gen_array_conditional_w7_queue_record_resize`, `gen/ch20/test_gen_array_shape_dynamic_bits_w128`, `gen/ch20/test_gen_array_shape_dynamic_bits_w129`, `gen/ch20/test_gen_array_shape_dynamic_bits_w32`, `gen/ch20/test_gen_array_shape_dynamic_bits_w33`, `gen/ch20/test_gen_array_shape_dynamic_bits_w64`, `gen/ch20/test_gen_array_shape_dynamic_bits_w65`, `gen/ch20/test_gen_array_shape_queue_bits_w128`, `gen/ch20/test_gen_array_shape_queue_bits_w129`, `gen/ch20/test_gen_array_shape_queue_bits_w32`, `gen/ch20/test_gen_array_shape_queue_bits_w33`, `gen/ch20/test_gen_array_shape_queue_bits_w64`, `gen/ch20/test_gen_array_shape_queue_bits_w65`, `gen/ch20/test_gen_wide_array_shape_dynamic_bits_w255`, `gen/ch20/test_gen_wide_array_shape_dynamic_bits_w256`, `gen/ch20/test_gen_wide_array_shape_dynamic_bits_w257`, `gen/ch20/test_gen_wide_array_shape_dynamic_bits_w511`, `gen/ch20/test_gen_wide_array_shape_dynamic_bits_w512`, `gen/ch20/test_gen_wide_array_shape_dynamic_bits_w513`, `gen/ch20/test_gen_wide_array_shape_queue_bits_w255`, `gen/ch20/test_gen_wide_array_shape_queue_bits_w256`, `gen/ch20/test_gen_wide_array_shape_queue_bits_w257`, `gen/ch20/test_gen_wide_array_shape_queue_bits_w511`, `gen/ch20/test_gen_wide_array_shape_queue_bits_w512`, `gen/ch20/test_gen_wide_array_shape_queue_bits_w513`, `gen/ch5/test_gen_cross_agglit_default_real_param`, `gen/ch5/test_gen_cross_agglit_last_type_neg_param`, `gen/ch5/test_gen_cross_agglit_member_fill1_param` and 243 more

No longer match (72):

- `gen/ch6/test_gen_enum_runtime_w129_signed_array_xz_function`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000010110100...', expected 'other ok=1 value=0x10110001001011111101001000110101000101...'
- `gen/ch6/test_gen_enum_runtime_w129_signed_array_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000010110100...', expected 'other ok=1 value=0x10110001001011111101001000110101000101...'
- `gen/ch6/test_gen_enum_runtime_w129_signed_record_xz_function`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000010110100...', expected 'other ok=1 value=0x10110001001011111101001000110101000101...'
- `gen/ch6/test_gen_enum_runtime_w129_signed_record_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000010110100...', expected 'other ok=1 value=0x10110001001011111101001000110101000101...'
- `gen/ch6/test_gen_enum_runtime_w129_signed_scalar_xz_function`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000010110100...', expected 'other ok=1 value=0x10110001001011111101001000110101000101...'
- `gen/ch6/test_gen_enum_runtime_w129_signed_scalar_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000010110100...', expected 'other ok=1 value=0x10110001001011111101001000110101000101...'
- `gen/ch6/test_gen_enum_runtime_w129_unsigned_array_xz_function`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000010110100...', expected 'other ok=1 value=0x10110001001011111101001000110101000101...'
- `gen/ch6/test_gen_enum_runtime_w129_unsigned_array_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000010110100...', expected 'other ok=1 value=0x10110001001011111101001000110101000101...'
- `gen/ch6/test_gen_enum_runtime_w129_unsigned_record_xz_function`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000010110100...', expected 'other ok=1 value=0x10110001001011111101001000110101000101...'
- `gen/ch6/test_gen_enum_runtime_w129_unsigned_record_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000010110100...', expected 'other ok=1 value=0x10110001001011111101001000110101000101...'
- `gen/ch6/test_gen_enum_runtime_w129_unsigned_scalar_xz_function`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000010110100...', expected 'other ok=1 value=0x10110001001011111101001000110101000101...'
- `gen/ch6/test_gen_enum_runtime_w129_unsigned_scalar_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000010110100...', expected 'other ok=1 value=0x10110001001011111101001000110101000101...'
- `gen/ch6/test_gen_enum_runtime_w31_signed_array_xz_function`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000 guard=10...', expected 'other ok=1 value=0x1011000100101111110100100011z guard=10...'
- `gen/ch6/test_gen_enum_runtime_w31_signed_array_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000 guard=10...', expected 'other ok=1 value=0x1011000100101111110100100011z guard=10...'
- `gen/ch6/test_gen_enum_runtime_w31_signed_record_xz_function`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000 guard=10...', expected 'other ok=1 value=0x1011000100101111110100100011z guard=10...'
- `gen/ch6/test_gen_enum_runtime_w31_signed_record_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000 guard=10...', expected 'other ok=1 value=0x1011000100101111110100100011z guard=10...'
- `gen/ch6/test_gen_enum_runtime_w31_signed_scalar_xz_function`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000 guard=10...', expected 'other ok=1 value=0x1011000100101111110100100011z guard=10...'
- `gen/ch6/test_gen_enum_runtime_w31_signed_scalar_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000 guard=10...', expected 'other ok=1 value=0x1011000100101111110100100011z guard=10...'
- `gen/ch6/test_gen_enum_runtime_w31_unsigned_array_xz_function`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000 guard=10...', expected 'other ok=1 value=0x1011000100101111110100100011z guard=10...'
- `gen/ch6/test_gen_enum_runtime_w31_unsigned_array_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000 guard=10...', expected 'other ok=1 value=0x1011000100101111110100100011z guard=10...'
- `gen/ch6/test_gen_enum_runtime_w31_unsigned_record_xz_function`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000 guard=10...', expected 'other ok=1 value=0x1011000100101111110100100011z guard=10...'
- `gen/ch6/test_gen_enum_runtime_w31_unsigned_record_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000 guard=10...', expected 'other ok=1 value=0x1011000100101111110100100011z guard=10...'
- `gen/ch6/test_gen_enum_runtime_w31_unsigned_scalar_xz_function`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000 guard=10...', expected 'other ok=1 value=0x1011000100101111110100100011z guard=10...'
- `gen/ch6/test_gen_enum_runtime_w31_unsigned_scalar_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000 guard=10...', expected 'other ok=1 value=0x1011000100101111110100100011z guard=10...'
- `gen/ch6/test_gen_enum_runtime_w32_signed_array_xz_function`: differ — output differs: line 4 is 'other ok=0 value=10011001100101101000010101010000 guard=1...', expected 'other ok=1 value=0x10110001001011111101001000110z guard=1...'
- `gen/ch6/test_gen_enum_runtime_w32_signed_array_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=10011001100101101000010101010000 guard=1...', expected 'other ok=1 value=0x10110001001011111101001000110z guard=1...'
- `gen/ch6/test_gen_enum_runtime_w32_signed_record_xz_function`: differ — output differs: line 4 is 'other ok=0 value=10011001100101101000010101010000 guard=1...', expected 'other ok=1 value=0x10110001001011111101001000110z guard=1...'
- `gen/ch6/test_gen_enum_runtime_w32_signed_record_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=10011001100101101000010101010000 guard=1...', expected 'other ok=1 value=0x10110001001011111101001000110z guard=1...'
- `gen/ch6/test_gen_enum_runtime_w32_signed_scalar_xz_function`: differ — output differs: line 4 is 'other ok=0 value=10011001100101101000010101010000 guard=1...', expected 'other ok=1 value=0x10110001001011111101001000110z guard=1...'
- `gen/ch6/test_gen_enum_runtime_w32_signed_scalar_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=10011001100101101000010101010000 guard=1...', expected 'other ok=1 value=0x10110001001011111101001000110z guard=1...'
- `gen/ch6/test_gen_enum_runtime_w32_unsigned_array_xz_function`: differ — output differs: line 4 is 'other ok=0 value=10011001100101101000010101010000 guard=1...', expected 'other ok=1 value=0x10110001001011111101001000110z guard=1...'
- `gen/ch6/test_gen_enum_runtime_w32_unsigned_array_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=10011001100101101000010101010000 guard=1...', expected 'other ok=1 value=0x10110001001011111101001000110z guard=1...'
- `gen/ch6/test_gen_enum_runtime_w32_unsigned_record_xz_function`: differ — output differs: line 4 is 'other ok=0 value=10011001100101101000010101010000 guard=1...', expected 'other ok=1 value=0x10110001001011111101001000110z guard=1...'
- `gen/ch6/test_gen_enum_runtime_w32_unsigned_record_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=10011001100101101000010101010000 guard=1...', expected 'other ok=1 value=0x10110001001011111101001000110z guard=1...'
- `gen/ch6/test_gen_enum_runtime_w32_unsigned_scalar_xz_function`: differ — output differs: line 4 is 'other ok=0 value=10011001100101101000010101010000 guard=1...', expected 'other ok=1 value=0x10110001001011111101001000110z guard=1...'
- `gen/ch6/test_gen_enum_runtime_w32_unsigned_scalar_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=10011001100101101000010101010000 guard=1...', expected 'other ok=1 value=0x10110001001011111101001000110z guard=1...'
- `gen/ch6/test_gen_enum_runtime_w33_signed_array_xz_function`: differ — output differs: line 4 is 'other ok=0 value=100110011001011010000101010100001 guard=...', expected 'other ok=1 value=0x101100010010111111010010001101z guard=...'
- `gen/ch6/test_gen_enum_runtime_w33_signed_array_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=100110011001011010000101010100001 guard=...', expected 'other ok=1 value=0x101100010010111111010010001101z guard=...'
- `gen/ch6/test_gen_enum_runtime_w33_signed_record_xz_function`: differ — output differs: line 4 is 'other ok=0 value=100110011001011010000101010100001 guard=...', expected 'other ok=1 value=0x101100010010111111010010001101z guard=...'
- `gen/ch6/test_gen_enum_runtime_w33_signed_record_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=100110011001011010000101010100001 guard=...', expected 'other ok=1 value=0x101100010010111111010010001101z guard=...'
- `gen/ch6/test_gen_enum_runtime_w33_signed_scalar_xz_function`: differ — output differs: line 4 is 'other ok=0 value=100110011001011010000101010100001 guard=...', expected 'other ok=1 value=0x101100010010111111010010001101z guard=...'
- `gen/ch6/test_gen_enum_runtime_w33_signed_scalar_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=100110011001011010000101010100001 guard=...', expected 'other ok=1 value=0x101100010010111111010010001101z guard=...'
- `gen/ch6/test_gen_enum_runtime_w33_unsigned_array_xz_function`: differ — output differs: line 4 is 'other ok=0 value=100110011001011010000101010100001 guard=...', expected 'other ok=1 value=0x101100010010111111010010001101z guard=...'
- `gen/ch6/test_gen_enum_runtime_w33_unsigned_array_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=100110011001011010000101010100001 guard=...', expected 'other ok=1 value=0x101100010010111111010010001101z guard=...'
- `gen/ch6/test_gen_enum_runtime_w33_unsigned_record_xz_function`: differ — output differs: line 4 is 'other ok=0 value=100110011001011010000101010100001 guard=...', expected 'other ok=1 value=0x101100010010111111010010001101z guard=...'
- `gen/ch6/test_gen_enum_runtime_w33_unsigned_record_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=100110011001011010000101010100001 guard=...', expected 'other ok=1 value=0x101100010010111111010010001101z guard=...'
- `gen/ch6/test_gen_enum_runtime_w33_unsigned_scalar_xz_function`: differ — output differs: line 4 is 'other ok=0 value=100110011001011010000101010100001 guard=...', expected 'other ok=1 value=0x101100010010111111010010001101z guard=...'
- `gen/ch6/test_gen_enum_runtime_w33_unsigned_scalar_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=100110011001011010000101010100001 guard=...', expected 'other ok=1 value=0x101100010010111111010010001101z guard=...'
- `gen/ch6/test_gen_enum_runtime_w65_signed_array_xz_function`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000010110100...', expected 'other ok=1 value=0x10110001001011111101001000110101000101...'
- `gen/ch6/test_gen_enum_runtime_w65_signed_array_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000010110100...', expected 'other ok=1 value=0x10110001001011111101001000110101000101...'
- `gen/ch6/test_gen_enum_runtime_w65_signed_record_xz_function`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000010110100...', expected 'other ok=1 value=0x10110001001011111101001000110101000101...'
- `gen/ch6/test_gen_enum_runtime_w65_signed_record_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000010110100...', expected 'other ok=1 value=0x10110001001011111101001000110101000101...'
- `gen/ch6/test_gen_enum_runtime_w65_signed_scalar_xz_function`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000010110100...', expected 'other ok=1 value=0x10110001001011111101001000110101000101...'
- `gen/ch6/test_gen_enum_runtime_w65_signed_scalar_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000010110100...', expected 'other ok=1 value=0x10110001001011111101001000110101000101...'
- `gen/ch6/test_gen_enum_runtime_w65_unsigned_array_xz_function`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000010110100...', expected 'other ok=1 value=0x10110001001011111101001000110101000101...'
- `gen/ch6/test_gen_enum_runtime_w65_unsigned_array_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000010110100...', expected 'other ok=1 value=0x10110001001011111101001000110101000101...'
- `gen/ch6/test_gen_enum_runtime_w65_unsigned_record_xz_function`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000010110100...', expected 'other ok=1 value=0x10110001001011111101001000110101000101...'
- `gen/ch6/test_gen_enum_runtime_w65_unsigned_record_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000010110100...', expected 'other ok=1 value=0x10110001001011111101001000110101000101...'
- `gen/ch6/test_gen_enum_runtime_w65_unsigned_scalar_xz_function`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000010110100...', expected 'other ok=1 value=0x10110001001011111101001000110101000101...'
- `gen/ch6/test_gen_enum_runtime_w65_unsigned_scalar_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=1001100110010110100001010101000010110100...', expected 'other ok=1 value=0x10110001001011111101001000110101000101...'
- `gen/ch6/test_gen_enum_runtime_w7_signed_array_xz_function`: differ — output differs: line 4 is 'other ok=0 value=1001100 guard=1001100 evaluations=4', expected 'other ok=1 value=0x1011z guard=1001100 evaluations=4'
- `gen/ch6/test_gen_enum_runtime_w7_signed_array_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=1001100 guard=1001100 evaluations=0', expected 'other ok=1 value=0x1011z guard=1001100 evaluations=0'
- `gen/ch6/test_gen_enum_runtime_w7_signed_record_xz_function`: differ — output differs: line 4 is 'other ok=0 value=1001100 guard=1001100 evaluations=4', expected 'other ok=1 value=0x1011z guard=1001100 evaluations=4'
- `gen/ch6/test_gen_enum_runtime_w7_signed_record_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=1001100 guard=1001100 evaluations=0', expected 'other ok=1 value=0x1011z guard=1001100 evaluations=0'
- `gen/ch6/test_gen_enum_runtime_w7_signed_scalar_xz_function`: differ — output differs: line 4 is 'other ok=0 value=1001100 guard=1001100 evaluations=4', expected 'other ok=1 value=0x1011z guard=1001100 evaluations=4'
- `gen/ch6/test_gen_enum_runtime_w7_signed_scalar_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=1001100 guard=1001100 evaluations=0', expected 'other ok=1 value=0x1011z guard=1001100 evaluations=0'
- `gen/ch6/test_gen_enum_runtime_w7_unsigned_array_xz_function`: differ — output differs: line 4 is 'other ok=0 value=1001100 guard=1001100 evaluations=4', expected 'other ok=1 value=0x1011z guard=1001100 evaluations=4'
- `gen/ch6/test_gen_enum_runtime_w7_unsigned_array_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=1001100 guard=1001100 evaluations=0', expected 'other ok=1 value=0x1011z guard=1001100 evaluations=0'
- `gen/ch6/test_gen_enum_runtime_w7_unsigned_record_xz_function`: differ — output differs: line 4 is 'other ok=0 value=1001100 guard=1001100 evaluations=4', expected 'other ok=1 value=0x1011z guard=1001100 evaluations=4'
- `gen/ch6/test_gen_enum_runtime_w7_unsigned_record_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=1001100 guard=1001100 evaluations=0', expected 'other ok=1 value=0x1011z guard=1001100 evaluations=0'
- `gen/ch6/test_gen_enum_runtime_w7_unsigned_scalar_xz_function`: differ — output differs: line 4 is 'other ok=0 value=1001100 guard=1001100 evaluations=4', expected 'other ok=1 value=0x1011z guard=1001100 evaluations=4'
- `gen/ch6/test_gen_enum_runtime_w7_unsigned_scalar_xz_variable`: differ — output differs: line 4 is 'other ok=0 value=1001100 guard=1001100 evaluations=0', expected 'other ok=1 value=0x1011z guard=1001100 evaluations=0'

### Lyra

Newly match (1): `ch10/test_nested_default_assignment_pattern`

### Ghost

Newly match (6): `ch18/test_disable_soft_size_inline_queue`, `ch19/test_cg_with_construction_freezes_filter`, `ch38/test_vpi_time_callback_rejects_zero_delay_start_after_entering_time_slice`, `ch6/test_nettype_unpacked_union_struct_array_data`, `ch6/test_user_nettype_resolution_forms`, `ch9/test_process_control_wait_disable_parentage`

No longer match (2):

- `ch23/test_23_extra_upward_data_stop`: differ — output differs
- `ch23/test_syntax_port_expression_and_explicit_ports`: differ — output differs

### Xezim

Newly match (1): `ch25/test_extern_forkjoin_disable_interface_and_module`

## By chapter

Cells show matching tests / recorded results, including known and unsupported in the denominator: [8/10 example](https://github.com/kurochan001/kirimasim-tests/blob/ebb2dbee850f549b911123d7347de44bf72eff00/docs/faq.en.md#q12-what-percentage-does-by-chapter-show). This is [not requirement coverage](https://github.com/kurochan001/kirimasim-tests/blob/ebb2dbee850f549b911123d7347de44bf72eff00/docs/faq.en.md#q15-is-the-nightly-match-rate-requirement-coverage).

![Matching tests by chapter](charts/chapters.svg?v=20261221T033341)

## Each simulator over time

![Icarus Verilog: results by status](charts/status-icarus.svg?v=20261221T033341)

![Verilator: results by status](charts/status-verilator.svg?v=20261221T033341)

![kirimasim: results by status](charts/status-kirimasim.svg?v=20261221T033341)

![Lyra: results by status](charts/status-lyra.svg?v=20261221T033341)

![Ghost: results by status](charts/status-ghost.svg?v=20261221T033341)

![Xezim: results by status](charts/status-xezim.svg?v=20261221T033341)

## Recent runs

Matching tests of each simulator, with the change since its previous run. The version is shown when it changed.

| Run (UTC) | Suite | Tests | Icarus Verilog | Verilator | kirimasim | Lyra | Ghost | Xezim |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [2026-12-21 03:33](https://github.com/kurochan001/kirimasim-tests/actions/runs/50689184938) | [`ebb2dbe`](https://github.com/kurochan001/kirimasim-tests/commit/ebb2dbee850f549b911123d7347de44bf72eff00) | 23135 | 12827 (+9 −0) `14.0 devel eb2f75a` | 11851 `5.055 devel 5e643a0` | 20982 (+343 −72) `1e2a3d396` | 19764 (+1 −0) `f325bb716` | 22853 (+6 −2) `private build f2f5062cfedb` | 17272 (+1 −0) `5b13f0493` |
| [2026-12-20 05:09](https://github.com/kurochan001/kirimasim-tests/actions/runs/50546960610) | [`dd3aacc`](https://github.com/kurochan001/kirimasim-tests/commit/dd3aacc4422e804890fc857e36fb9fa0ae990441) | 23135 | 12818 `14.0 devel d5d9b7f` | 11851 `5.055 devel 82c52b7` | 20711 (+1013 −0) `bbabd4ab5` | 19763 (+52 −2) `e6606db17` | 22849 (+0 −4) `private build cbd7871392c4` | 17271 (+1 −0) `50678682c` |
| [2026-12-19 00:19](https://github.com/kurochan001/kirimasim-tests/actions/runs/50405477718) | [`c4e6f66`](https://github.com/kurochan001/kirimasim-tests/commit/c4e6f66d788b3581bd983c11c731b50e777d5115) | 23135 | 12818 (+0 −1) `14.0 devel eace79c` | 11851 (+26 −0) `5.055 devel 3dd6e3d` | 19698 (+525 −0) `039052772` | — | 22853 (+1 −3) `private build 2a2a0f411ffd` | 17270 (+60 −5) `0ea8aed6e` |
| [2026-12-18 04:30](https://github.com/kurochan001/kirimasim-tests/actions/runs/50177507455) | [`7330ad3`](https://github.com/kurochan001/kirimasim-tests/commit/7330ad3f353d5c266af02c16185d0e93f4a05fbe) | 23135 | 12819 (+6 −0) `14.0 devel 9ec699c` | 11825 (+1 −0) `5.055 devel e818d24` | 19174 `795504b5c` | 19713 (+1 −0) `269630710` | 22855 `private build 455f709efb59` | 17215 (+42 −0) `66e498c5a` |
| [2026-12-17 04:16](https://github.com/kurochan001/kirimasim-tests/actions/runs/49946259230) | [`08796c2`](https://github.com/kurochan001/kirimasim-tests/commit/08796c261b58eb07da795888e2aaa89492ab435b) | 23135 | 12813 (+82 −0) `14.0 devel bf28ba1` | 11824 (+4 −0) `5.055 devel 53dea66` | 19174 `00e538d1f` | 19712 `08247b1e8` | 22855 (+11 −0) `private build 42fc46c84e5e` | 17173 (+2 −72) `ee0dc470f` |
| [2026-12-16 11:11](https://github.com/kurochan001/kirimasim-tests/actions/runs/49758407983) | [`08796c2`](https://github.com/kurochan001/kirimasim-tests/commit/08796c261b58eb07da795888e2aaa89492ab435b) | 23135 | 12731 (+77 −4) `14.0 devel 4be3376` | 11820 (+8 −0) `5.055 devel 4d361d7` | 19174 (+33 −0) `dd31846ae` | — | — | 17243 (+310 −7) `5138a6c3f` |
| [2026-12-15 22:25](https://github.com/kurochan001/kirimasim-tests/actions/runs/49649750964) | [`a4bfa4a`](https://github.com/kurochan001/kirimasim-tests/commit/a4bfa4a9164fab3065cd6d406b4725b58adab9d2) | 23135 | 12658 | 11812 | 19141 (+53 −0) `32537a7f8` | 19712 (+17 −0) | 22844 (+1 −0) `private build facfb7a0f1e8` | 16940 (+1 −1) |
| [2026-12-15 21:48](https://github.com/kurochan001/kirimasim-tests/actions/runs/49646559313) | [`d7de4e4`](https://github.com/kurochan001/kirimasim-tests/commit/d7de4e44b8d3f11e33a2e8866ef47adac6e7c51e) | 23135 | 12658 (+83 −0) `14.0 devel 5cbbda7` | 11812 (+6 −0) `5.055 devel d5b8baa` | 19088 (+47 −0) `44f5b255a` | 19695 (+1 −0) | 22844 (+6 −2) `private build 269ec4c56cc0` | 16941 (+6 −1) |
| [2026-12-15 18:56](https://github.com/kurochan001/kirimasim-tests/actions/runs/49579811230) | [`1c8777e`](https://github.com/kurochan001/kirimasim-tests/commit/1c8777e35e68403d451d1b9c12545e5bee10cbad) | 23133 | 12575 `14.0 devel dd2c995` | 11806 `5.055 devel b692d26` | 19041 (+29 −0) `0bc884221` | 19694 | 22847 (+2 −8) `private build 78f9b593fb59` | 16937 |
| [2026-12-15 17:59](https://github.com/kurochan001/kirimasim-tests/actions/runs/49566313446) | [`edd2ecc`](https://github.com/kurochan001/kirimasim-tests/commit/edd2ecc5cd16d0f5950498ef074b4684ea331622) | 23130 | 12575 (+21 −7) `14.0 devel 57dd3ce` | 11806 (+0 −1) `5.055 devel 1147d5a` | 19012 (+95 −2) `1980a56b8` | 19694 (+22 −0) `fb43c14f1` | 22853 (+2 −0) `private build 06a1ce5a08d0` | 16937 (+158 −55) `8621a14fa` |
| [2026-12-14 12:32](https://github.com/kurochan001/kirimasim-tests/actions/runs/49246022098) | [`edd2ecc`](https://github.com/kurochan001/kirimasim-tests/commit/edd2ecc5cd16d0f5950498ef074b4684ea331622) | 23130 | 12561 `14.0 devel 6cfd0f6` | 11807 `5.055 devel 27b0a2d` | 18919 `5ddda7333` | 19672 (+2 −17) `63fb744d3` | 22851 (+0 −1) `private build 9ab607056fe2` | 16834 `207f8d1f2` |
| [2026-12-13 09:53](https://github.com/kurochan001/kirimasim-tests/actions/runs/49084652752) | [`edd2ecc`](https://github.com/kurochan001/kirimasim-tests/commit/edd2ecc5cd16d0f5950498ef074b4684ea331622) | 23130 | 12561 (+67 −0) `14.0 devel da458dc` | 11807 (+8 −4) `5.055 devel 0207a71` | 18919 (+13 −0) `121dfc3f8` | 19687 | 22852 (+0 −1) `private build bc1fdad78f04` | 16834 (+0 −1) |
| [2026-12-12 15:31](https://github.com/kurochan001/kirimasim-tests/actions/runs/48961672846) | [`d7299b0`](https://github.com/kurochan001/kirimasim-tests/commit/d7299b087cd634ea68c62b5ae4c32361c9a92b3c) | 23130 | 12494 (+2 −3) `14.0 devel 61b856f` | 11803 (+8 −0) `5.055 devel e8d4dfa` | 18906 (+1 −0) `29098508a` | 19687 (+28 −0) `010d52125` | 22853 `private build 08a61c6a5f96` | 16835 `22a8ad2f6` |
| [2026-12-11 12:43](https://github.com/kurochan001/kirimasim-tests/actions/runs/48757303393) | [`875355f`](https://github.com/kurochan001/kirimasim-tests/commit/875355f57f2628651ff519d5206acc60fce98ff9) | 23130 | 12495 (+50 −0) `14.0 devel a784aa3` | 11795 (+2 −14) `5.055 devel d1a2eb2` | 18905 `da750929b` | 19659 (+103 −0) `e24a87f62` | 22853 (+22 −0) `private build f369fbcfe717` | — |
| [2026-12-10 10:51](https://github.com/kurochan001/kirimasim-tests/actions/runs/48503787624) | [`c1bfecc`](https://github.com/kurochan001/kirimasim-tests/commit/c1bfecce95a5f86a33f96e29dafc633d0670cded) | 23130 | 12445 (+93 −1) `14.0 devel 7a93fe4` | 11807 `5.055 devel a4fe542` | 18905 | 19556 (+46 −0) `2c25f65a3` | 22831 `private build 03491499452e` | — |
| [2026-12-09 06:27](https://github.com/kurochan001/kirimasim-tests/actions/runs/48226255735) | [`c1bfecc`](https://github.com/kurochan001/kirimasim-tests/commit/c1bfecce95a5f86a33f96e29dafc633d0670cded) | 23130 | 12353 `14.0 devel 560a289` | 11807 `5.055 devel fe8c5b0` | 18905 `2fc029a53` | 19510 (+36 −0) `9e5402cb5` | 22831 `private build deb8a9ba200d` | — |
| [2026-12-08 09:12](https://github.com/kurochan001/kirimasim-tests/actions/runs/48002501368) | [`c1bfecc`](https://github.com/kurochan001/kirimasim-tests/commit/c1bfecce95a5f86a33f96e29dafc633d0670cded) | 23130 | 12353 (+1 −0) `14.0 devel ec8436c` | 11807 (+14 −9) `5.055 devel 822dc1e` | 18905 `6351c8286` | 19474 (+14 −0) `9f236c66d` | 22831 (+2 −0) `private build 80706ea2fc31` | — |
| [2026-12-07 04:11](https://github.com/kurochan001/kirimasim-tests/actions/runs/47728073130) | [`6cbd8f1`](https://github.com/kurochan001/kirimasim-tests/commit/6cbd8f1df3f42b8a46321c580d03dabb4e863dfc) | 23130 | 12352 (+0 −1) `14.0 devel 226425a` | 11802 (+32 −0) `5.055 devel 9cc4d2c` | 18905 (+68 −0) `8c789ccfa` | 19460 `8970056a0` | 22829 (+2 −2) `private build 0ee2f820175a` | — |
| [2026-12-06 04:56](https://github.com/kurochan001/kirimasim-tests/actions/runs/47590894789) | [`ee849e9`](https://github.com/kurochan001/kirimasim-tests/commit/ee849e95a46b92067f69ceb4cb50ba236d6d44ae) | 23130 | 12353 `14.0 devel 8e9401f` | 11770 (+32 −0) `5.055 devel af99c32` | 18837 (+76 −0) `1a5838e35` | 19460 (+28 −0) | 22829 (+33 −0) `private build 663f4ea98f50` | — |
| [2026-12-05 17:25](https://github.com/kurochan001/kirimasim-tests/actions/runs/47537912140) | [`9bf0dd3`](https://github.com/kurochan001/kirimasim-tests/commit/9bf0dd3890bed07223324a7b60b4100eae507bd8) | 23099 | 12353 (+6 −0) `14.0 devel 73a3a2a` | 11738 (+38 −0) `5.055 devel 7d38c2c` | 18761 (+246 −0) `214df8c53` | 19432 (+51 −0) `165052c14` | 22796 (+45 −2) `private build 4761beb63148` | — |
| [2026-12-05 05:08](https://github.com/kurochan001/kirimasim-tests/actions/runs/47464320001) | [`473402c`](https://github.com/kurochan001/kirimasim-tests/commit/473402c9d4a9791a2888f7ec05a9d0031b5f686f) | 23062 | 12355 `14.0 devel 9044170` | 11706 (+2 −0) `5.055 devel ed8c248` | 18524 (+67 −0) `81e6e9f21` | 19390 (+1 −0) `a23206c63` | 22763 `private build d27fe685b1bf` | — |
| [2026-12-05 02:33](https://github.com/kurochan001/kirimasim-tests/actions/runs/47454250154) | [`473402c`](https://github.com/kurochan001/kirimasim-tests/commit/473402c9d4a9791a2888f7ec05a9d0031b5f686f) | 23062 | 12355 (+25 −5) `14.0 devel b2ec1b4` | 11704 (+12 −9) `5.055 devel d246a9d` | 18457 (+297 −0) `e7ed320fb` | 19389 (+3 −0) `e3ccc7d10` | 22763 (+24 −0) `private build 932d5087f19e` | — |
| [2026-12-04 12:19](https://github.com/kurochan001/kirimasim-tests/actions/runs/47193526969) | [`79f38ec`](https://github.com/kurochan001/kirimasim-tests/commit/79f38ec404fd88fb0f048198195048d84b785aac) | 23066 | 12337 `14.0 devel df626f7` | 11701 (+5 −0) `5.055 devel 53f7e42` | 18162 (+136 −0) `d9d771544` | 19389 (+16 −8) `283cf5bea` | 22739 (+4 −3) `private build a94e01922a76` | — |
| [2026-12-02 19:07](https://github.com/kurochan001/kirimasim-tests/actions/runs/46917455636) | [`2400911`](https://github.com/kurochan001/kirimasim-tests/commit/240091193208c0bbe5d44ea88bb5fd129d061d12) | 23066 | 12337 (+20 −0) `14.0 devel f8b324c` | 11696 (+96 −1) `5.055 devel 7d52d0d` | 18026 (+885 −0) `5ff8a0ed5` | 19381 (+35 −4) `58d74fe4e` | 22738 (+97 −0) `private build 6fb5a810a85b` | — |
| [2026-12-01 11:57](https://github.com/kurochan001/kirimasim-tests/actions/runs/46612025542) | [`974102c`](https://github.com/kurochan001/kirimasim-tests/commit/974102c4aa2ee6ab28802d19aea24a26913f2c3b) | 23042 | 12322 | 11607 `5.055 devel e1f0587` | 17151 | 19360 (+4 −1) `c5472293f` | 22651 (+4 −1) `private build 76eee0624130` | — |
| [2026-12-01 09:08](https://github.com/kurochan001/kirimasim-tests/actions/runs/46580445080) | [`974102c`](https://github.com/kurochan001/kirimasim-tests/commit/974102c4aa2ee6ab28802d19aea24a26913f2c3b) | 23042 | 12322 (+10 −0) `14.0 devel 837b0c0` | 11607 (+1771 −0) `5.055 devel b90547e` | 17151 (+15 −0) `5ae300994` | 19357 (+130 −1) `8f078873e` | 22648 (+6091 −40) `private build c8db9a021ea7` | — |
| [2026-11-30 04:28](https://github.com/kurochan001/kirimasim-tests/actions/runs/46335029409) | [`06bd12b`](https://github.com/kurochan001/kirimasim-tests/commit/06bd12b50ff46439f4919ff42128515afd7c9b40) | 23028 | 12312 (+1334 −0) `14.0 devel d83e608` | — | 17136 (+2756 −0) `4f29ce63f` | 19228 (+4532 −0) | — | — |
| [2026-11-29 06:49](https://github.com/kurochan001/kirimasim-tests/actions/runs/46207649437) | [`5c7536c`](https://github.com/kurochan001/kirimasim-tests/commit/5c7536c02631eb065fa8f6ceed329aed33a249c7) | 18188 | 10978 (+412 −0) `14.0 devel a2f4a3a` | 9836 (+421 −0) `5.055 devel 664f884` | 14380 (+906 −1) `1c4a60c23` | 14696 (+814 −0) `8984c1560` | — | — |
| [2026-11-28 04:02](https://github.com/kurochan001/kirimasim-tests/actions/runs/46096069152) | [`1fca5f3`](https://github.com/kurochan001/kirimasim-tests/commit/1fca5f36c37be669d42975bbd9fea38de70e5e16) | 17164 | 10566 (+12 −0) | 9415 (+22 −0) `5.055 devel f56b100` | 13475 (+11 −0) `9f825f60b` | — | — | — |
| [2026-11-27 05:02](https://github.com/kurochan001/kirimasim-tests/actions/runs/45927477463) | [`fcaeb42`](https://github.com/kurochan001/kirimasim-tests/commit/fcaeb425934d56b79c76332d8dc15c3a9092afa9) | 17120 | 10554 | 9393 (+6 −0) `5.055 devel 43872a4` | 13464 `b1ad0cb96` | — | — | — |

## Files

- `history.json`: one entry per run, with the counts of each simulator by status and by chapter, and the tests whose result changed.
- `latest/<simulator>.json`: the result of every test in the latest run of each simulator, which the next run is compared with.
- `latest/previous/<simulator>.json`: the run before the latest one, which a rerun of the latest run is compared with.
- `charts/*.svg`: the charts above.
