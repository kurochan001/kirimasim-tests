# Nightly results of kirimasim-tests

[English](README.md) / [日本語](README.ja.md)

The [nightly workflow](https://github.com/kurochan001/kirimasim-tests/actions/workflows/nightly.yml) of [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) writes this branch. Each night it runs the simulation tests on `main` with each simulator, adds the results to `history.json` and draws the charts below. The suite total includes formal-only tests. Each simulator row counts simulation tests. Local runs can also be imported and are marked `local`. A test matches when its output and specified checks agree with the expected result, or an illegal design is rejected with the required diagnostic; see the suite's README for what each status means.

Latest run: 2026-12-15 21:48 UTC, suite commit [`d7de4e4`](https://github.com/kurochan001/kirimasim-tests/commit/d7de4e44b8d3f11e33a2e8866ef47adac6e7c51e), 23135 tests, [workflow run](https://github.com/kurochan001/kirimasim-tests/actions/runs/49646559313).

## Latest results per simulator

Each row and chapter-table column uses that simulator's most recent recorded run. Dates, suite commits and test counts can differ; older results retain their own dates and are not treated as part of the latest run.

A green workflow does not mean every test passed: [why Differ can remain](https://github.com/kurochan001/kirimasim-tests/blob/d7de4e44b8d3f11e33a2e8866ef47adac6e7c51e/docs/faq.en.md#q11-why-can-nightly-be-green-with-differ-results). Read [status meanings and per-test evidence](https://github.com/kurochan001/kirimasim-tests/blob/d7de4e44b8d3f11e33a2e8866ef47adac6e7c51e/docs/faq.en.md#q9-what-do-match-differ-known-difference-and-unsupported-mean) before comparing totals.

| Simulator | Version | Run (UTC) | Suite | Source | Match | Differ | Known differences | Unsupported |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| Icarus Verilog | Icarus Verilog version 14.0 (devel) (s20260301-1604-g5cbbda7f) | 2026-12-15 21:48 | [`d7de4e4`](https://github.com/kurochan001/kirimasim-tests/commit/d7de4e44b8d3f11e33a2e8866ef47adac6e7c51e) | nightly | 12658 (55.4%) | 21 | 10184 | 0 |
| Verilator | Verilator 5.055 devel rev v5.054-636-gd5b8baa1 | 2026-12-15 21:48 | [`d7de4e4`](https://github.com/kurochan001/kirimasim-tests/commit/d7de4e44b8d3f11e33a2e8866ef47adac6e7c51e) | nightly | 11812 (51.7%) | 30 | 11021 | 0 |
| kirimasim | kirimasim 0.6.1 (commit 44f5b255a96b), built with GNU 13.3.0 | 2026-12-15 21:48 | [`d7de4e4`](https://github.com/kurochan001/kirimasim-tests/commit/d7de4e44b8d3f11e33a2e8866ef47adac6e7c51e) | nightly | 19088 (83.5%) | 83 | 1 | 3691 |
| Lyra | Lyra (commit fb43c14f14e4) | 2026-12-15 21:48 | [`d7de4e4`](https://github.com/kurochan001/kirimasim-tests/commit/d7de4e44b8d3f11e33a2e8866ef47adac6e7c51e) | nightly | 19695 (86.1%) | 1065 | 0 | 2103 |
| Ghost | private build 269ec4c56cc0 | 2026-12-15 21:48 | [`d7de4e4`](https://github.com/kurochan001/kirimasim-tests/commit/d7de4e44b8d3f11e33a2e8866ef47adac6e7c51e) | nightly | 22844 (99.9%) | 16 | 2 | 1 |
| Xezim | xezim version 0.11.7 (commit 8621a14fadd8) | 2026-12-15 21:48 | [`d7de4e4`](https://github.com/kurochan001/kirimasim-tests/commit/d7de4e44b8d3f11e33a2e8866ef47adac6e7c51e) | nightly | 16941 (74.1%) | 5890 | 0 | 32 |

Ghost: 2 verified alternative standard readings (in Known), 1 not-applicable simulator-specific tests (in Unsupported). The historical totals and denominator retain these records; the README progress chart separates them.

### Normative test match rate (separate from historical totals)

The denominator includes applicable core tests and the independent scalar/array VPI probes; unsupported normative tests remain applicable. Only explicitly designated interpretation probes and tool-specific N/A are excluded. Missing evidence withholds the rate. Historical Match above is unchanged. D/O are observations, not normative passes. See the [interpretation ledger](https://github.com/kurochan001/kirimasim-tests/blob/main/coverage/interpretation-splits.json).

| Simulator | Normative match | Normative differ / known / unsupported / missing | D / O / error / unsupported / missing | N/A |
| --- | ---: | --- | --- | ---: |
| Icarus Verilog | 12658/22863 (55.4%) | 22 / 10182 / 1 / 0 | 0 / 0 / 1 / 1 / 0 | 0 |
| Verilator | 11812/22862 (51.7%) | 32 / 11018 / 0 / 0 | 0 / 0 / 2 / 0 / 0 | 1 |
| kirimasim | 19088/22862 (83.5%) | 83 / 0 / 3691 / 0 | 0 / 0 / 0 / 2 / 0 | 1 |
| Lyra | 19695/22862 (86.1%) | 1064 / 0 / 2103 / 0 | 0 / 0 / 0 / 2 / 0 | 1 |
| Ghost | 22845/22862 (99.9%) | 17 / 0 / 0 / 0 | 0 / 2 / 0 / 0 / 0 | 1 |
| Xezim | 16941/22862 (74.1%) | 5890 / 0 / 31 / 0 | 0 / 0 / 2 / 0 / 0 | 1 |

D = diagram-oriented observation; O = actual-owner-oriented observation. Per-probe verdicts and fingerprints are in history.json and latest/*.json.

Ghost is an unidentified simulator taking part before its public debut. For now, only its test results step out from behind the curtain. Its name, source and build logs remain private; build IDs are executable hashes.

![Tests that match their expected results](charts/overview.svg?v=20261215T214852)

![Share of the tests that match](charts/rate.svg?v=20261215T214852)

## Changes in the latest run

Tests that match now but did not in the previous run of the same simulator, and tests that matched then but do not now. Tests added to the suite are counted in the table above.

### Icarus Verilog

Newly match (78): `ch6/test_type_def`, `ch7/test_array_and_or_xor`, `ch7/test_array_copy`, `ch7/test_array_init`, `ch7/test_array_method_sum`, `ch7/test_array_reduction_and`, `ch7/test_array_reduction_or`, `ch7/test_array_reduction_product`, `ch7/test_array_reduction_xor`, `ch7/test_array_shuffle`, `gen/ch7/test_gen_array_reduce_33_fixed_signed_known_direct`, `gen/ch7/test_gen_array_reduce_33_fixed_signed_known_narrow`, `gen/ch7/test_gen_array_reduce_33_fixed_signed_known_widen`, `gen/ch7/test_gen_array_reduce_33_fixed_signed_xz_direct`, `gen/ch7/test_gen_array_reduce_33_fixed_signed_xz_narrow`, `gen/ch7/test_gen_array_reduce_33_fixed_signed_xz_widen`, `gen/ch7/test_gen_array_reduce_33_fixed_unsigned_known_direct`, `gen/ch7/test_gen_array_reduce_33_fixed_unsigned_known_narrow`, `gen/ch7/test_gen_array_reduce_33_fixed_unsigned_known_widen`, `gen/ch7/test_gen_array_reduce_33_fixed_unsigned_xz_direct`, `gen/ch7/test_gen_array_reduce_33_fixed_unsigned_xz_narrow`, `gen/ch7/test_gen_array_reduce_33_fixed_unsigned_xz_widen`, `gen/ch7/test_gen_array_reduce_65_fixed_signed_known_direct`, `gen/ch7/test_gen_array_reduce_65_fixed_signed_known_narrow`, `gen/ch7/test_gen_array_reduce_65_fixed_signed_known_widen`, `gen/ch7/test_gen_array_reduce_65_fixed_signed_xz_direct`, `gen/ch7/test_gen_array_reduce_65_fixed_signed_xz_narrow`, `gen/ch7/test_gen_array_reduce_65_fixed_signed_xz_widen`, `gen/ch7/test_gen_array_reduce_65_fixed_unsigned_known_direct`, `gen/ch7/test_gen_array_reduce_65_fixed_unsigned_known_narrow`, `gen/ch7/test_gen_array_reduce_65_fixed_unsigned_known_widen`, `gen/ch7/test_gen_array_reduce_65_fixed_unsigned_xz_direct`, `gen/ch7/test_gen_array_reduce_65_fixed_unsigned_xz_narrow`, `gen/ch7/test_gen_array_reduce_65_fixed_unsigned_xz_widen`, `gen/ch7/test_gen_array_reduce_9_fixed_signed_known_direct`, `gen/ch7/test_gen_array_reduce_9_fixed_signed_known_narrow`, `gen/ch7/test_gen_array_reduce_9_fixed_signed_known_widen`, `gen/ch7/test_gen_array_reduce_9_fixed_signed_xz_direct`, `gen/ch7/test_gen_array_reduce_9_fixed_signed_xz_narrow`, `gen/ch7/test_gen_array_reduce_9_fixed_signed_xz_widen`, `gen/ch7/test_gen_array_reduce_9_fixed_unsigned_known_direct`, `gen/ch7/test_gen_array_reduce_9_fixed_unsigned_known_narrow`, `gen/ch7/test_gen_array_reduce_9_fixed_unsigned_known_widen`, `gen/ch7/test_gen_array_reduce_9_fixed_unsigned_xz_direct`, `gen/ch7/test_gen_array_reduce_9_fixed_unsigned_xz_narrow`, `gen/ch7/test_gen_array_reduce_9_fixed_unsigned_xz_widen`, `gen/ch7/test_gen_cross_method_w129_b_u_f_sum_int_high_x`, `gen/ch7/test_gen_cross_method_w129_b_u_f_sum_int_known`, `gen/ch7/test_gen_cross_method_w129_b_u_f_sum_integer_high_x`, `gen/ch7/test_gen_cross_method_w129_b_u_f_sum_integer_high_z`, `gen/ch7/test_gen_cross_method_w129_b_u_f_sum_integer_known`, `gen/ch7/test_gen_cross_method_w129_b_u_f_sum_plain_high_z`, `gen/ch7/test_gen_cross_method_w129_b_u_f_sum_widen_high_x`, `gen/ch7/test_gen_cross_method_w129_b_u_f_sum_widen_high_z`, `gen/ch7/test_gen_cross_method_w129_l_u_f_product_plain_high_x`, `gen/ch7/test_gen_cross_method_w1_b_s_f_and_int_high_z`, `gen/ch7/test_gen_cross_method_w1_b_u_f_and_widen_high_x`, `gen/ch7/test_gen_cross_method_w1_b_u_f_product_int_known`, `gen/ch7/test_gen_cross_method_w1_b_u_f_product_integer_known`, `gen/ch7/test_gen_cross_method_w1_l_u_f_or_int_high_x`, `gen/ch7/test_gen_cross_method_w1_l_u_f_or_integer_high_x`, `gen/ch7/test_gen_cross_method_w32_b_u_f_sum_int_high_x`, `gen/ch7/test_gen_cross_method_w32_l_u_f_and_plain_high_z`, `gen/ch7/test_gen_cross_method_w32_l_u_f_product_widen_known`, `gen/ch7/test_gen_cross_method_w32_l_u_f_xor_int_known`, `gen/ch7/test_gen_cross_method_w33_b_s_f_or_widen_high_z`, `gen/ch7/test_gen_cross_method_w33_b_u_f_xor_integer_high_x`, `gen/ch7/test_gen_cross_method_w33_l_u_f_sum_plain_known`, `gen/ch7/test_gen_cross_method_w64_b_u_f_sum_plain_high_z`, `gen/ch7/test_gen_cross_method_w64_b_u_f_xor_widen_known`, `gen/ch7/test_gen_cross_method_w64_l_u_f_sum_widen_high_x`, `gen/ch7/test_gen_cross_method_w65_b_u_f_sum_int_high_z`, `gen/ch7/test_gen_cross_method_w65_b_u_f_sum_integer_high_z`, `gen/ch7/test_gen_cross_method_w65_b_u_f_sum_plain_known`, `gen/ch7/test_gen_cross_method_w65_b_u_f_sum_widen_high_z`, `gen/ch7/test_gen_cross_method_w65_l_s_f_and_integer_known`, `gen/ch7/test_gen_cross_method_w65_l_u_f_or_plain_high_z`, `gen/ch7/test_gen_cross_method_w65_l_u_f_xor_plain_high_x`

### Verilator

Newly match (1): `ch22/test_ifdef_directive_names_not_defined`

### kirimasim

Newly match (38): `ch13/test_constant_function_call_fresh_initial_values`, `ch14/test_illegal_clocking_skew_real_constant`, `ch16/test_illegal_deferred_assertion_const_ref_dynamic_actual`, `ch16/test_illegal_property_formal_class_handle`, `ch16/test_illegal_sequence_event_formal_as_boolean`, `ch16/test_illegal_sequence_formal_chandle_type`, `ch20/test_illegal_isunbounded_constant_expression_not_parameter_name`, `ch20/test_illegal_isunbounded_variable`, `ch20/test_illegal_typename_dynamic_element_constant`, `ch21/test_illegal_display_strength_vector_net`, `ch22/test_ifdef_directive_names_not_defined`, `ch22/test_illegal_directive_split_across_lines`, `ch22/test_illegal_include_absolute_path_in_angle_brackets`, `ch22/test_illegal_include_line_trailing_code`, `ch22/test_illegal_line_directive_trailing_comment`, `ch23/test_illegal_scope_duplicate_in_unselected_generate`, `ch25/test_illegal_generic_interface_port_dot_name`, `ch25/test_illegal_interface_port_actual_through_generate_block`, `ch25/test_illegal_interface_port_actual_through_instance_array`, `ch25/test_illegal_modport_import_default_argument_without_prototype`, `ch25/test_illegal_modport_import_named_binding_without_prototype`, `ch25/test_illegal_modport_prototype_unnamed_named_binding`, `ch30/test_A_extra_module_path`, `ch30/test_illegal_specify_edge_path_part_and_bit_select`, `ch30/test_illegal_specify_edge_path_same_edge_and_condition`, `ch31/test_illegal_width_notifier_without_threshold`, `ch31/test_recrem_allows_both_negative_limit_signs_above_sum_boundary`, `ch31/test_setuphold_negative_sum_two_precision_units`, `ch33/test_illegal_config_generate_scope_path`, `ch33/test_illegal_config_hierarchical_name_in_expression`, `ch33/test_illegal_config_index_not_literal`, `ch33/test_illegal_config_instance_array_path`, `ch33/test_illegal_config_package_binding`, `ch5/test_illegal_string_hex_escape_z_digit`, `ch5/test_illegal_string_octal_escape_z_digit`, `ch6/test_illegal_type_operator_dynamic_array_element`, `ch7/test_illegal_union_holding_struct_member_default`, `ch8/test_illegal_super_parameter_in_packed_dimension`

### Lyra

Newly match (1): `ch22/test_ifdef_directive_names_not_defined`

### Ghost

Newly match (2): `ch20/test_control_diagnostic_argument_defaults_to_one`, `ch20/test_stop_suspends_each_call_and_resumes_same_tick`

No longer match (2):

- `ch18/test_constraint_block_all_forms`: differ — timed out
- `gen/ch18/test_gen_cross_randreduce_8_signed_dynamic_sum_wide_2_fail_sat_fail`: differ — timed out

### Xezim

Newly match (1): `ch38/test_vpi_printf_reports_formatted_length_and_encoding_error`

No longer match (1):

- `ch31/test_setuphold_negative_sum_two_precision_units`: unsupported — requires a negative timing check option

## By chapter

Cells show matching tests / recorded results, including known and unsupported in the denominator: [8/10 example](https://github.com/kurochan001/kirimasim-tests/blob/d7de4e44b8d3f11e33a2e8866ef47adac6e7c51e/docs/faq.en.md#q12-what-percentage-does-by-chapter-show). This is [not requirement coverage](https://github.com/kurochan001/kirimasim-tests/blob/d7de4e44b8d3f11e33a2e8866ef47adac6e7c51e/docs/faq.en.md#q15-is-the-nightly-match-rate-requirement-coverage).

![Matching tests by chapter](charts/chapters.svg?v=20261215T214852)

## Each simulator over time

![Icarus Verilog: results by status](charts/status-icarus.svg?v=20261215T214852)

![Verilator: results by status](charts/status-verilator.svg?v=20261215T214852)

![kirimasim: results by status](charts/status-kirimasim.svg?v=20261215T214852)

![Lyra: results by status](charts/status-lyra.svg?v=20261215T214852)

![Ghost: results by status](charts/status-ghost.svg?v=20261215T214852)

![Xezim: results by status](charts/status-xezim.svg?v=20261215T214852)

## Recent runs

Matching tests of each simulator, with the change since its previous run. The version is shown when it changed.

| Run (UTC) | Suite | Tests | Icarus Verilog | Verilator | kirimasim | Lyra | Ghost | Xezim |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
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
| [2026-11-26 06:35](https://github.com/kurochan001/kirimasim-tests/actions/runs/45741415976) | [`3cf9bee`](https://github.com/kurochan001/kirimasim-tests/commit/3cf9bee18ef7b1b3794016cd528cfbb774a2d0fc) | 17114 | 10554 (+88 −0) `14.0 devel 24acba1` | 9387 (+97 −0) `5.055 devel f01db86` | 13464 (+96 −0) `8a20a6d93` | 13882 (+139 −0) `d55cec646` | 16597 (+180 −2) `private build ca9735e98154` | — |
| [2026-11-25 05:36](https://github.com/kurochan001/kirimasim-tests/actions/runs/45537366608) | [`f029182`](https://github.com/kurochan001/kirimasim-tests/commit/f029182b31bfe8fded04eeb649f19517d988ca97) | 16877 | 10466 (+115 −0) `14.0 devel 3f05f92` | 9290 (+115 −0) `5.055 devel 342ca8e` | 13368 (+188 −0) `a50ec73c3` | 13743 (+246 −0) `b1666593b` | 16419 (+318 −1) `private build a4db8bcf783c` | — |
| [2026-11-24 07:22](https://github.com/kurochan001/kirimasim-tests/actions/runs/45325586796) | [`cbbd51a`](https://github.com/kurochan001/kirimasim-tests/commit/cbbd51a3258858ad65d0759ba41cb7d4b44fd540) | 16371 | 10351 (+24 −0) `14.0 devel addeab3` | 9175 (+31 −0) `5.055 devel 9dee5c5` | 13180 (+20 −0) `e93839fdc` | 13497 (+31 −0) `3a8b6c77f` | 16102 (+32 −1) `private build ddc1a7154d2d` | — |
| [2026-11-23 04:25](https://github.com/kurochan001/kirimasim-tests/actions/runs/45088300638) | [`c317984`](https://github.com/kurochan001/kirimasim-tests/commit/c3179844ed6b0dcb893e4e3f3f5aa45044560de5) | 16338 | 10327 (+6 −1) `14.0 devel 8a4ce42` | 9144 `5.055 devel a53cbcd` | 13160 `1d2cac97a` | 13466 (+8 −4) `12bffd35e` | 16071 (+24 −0) `private build d495d11ae498` | — |
| [2026-11-22 03:51](https://github.com/kurochan001/kirimasim-tests/actions/runs/44963740828) | [`8569148`](https://github.com/kurochan001/kirimasim-tests/commit/8569148236db9a89e43ebd5bd56fa5ffe904aaf1) | 16338 | 10322 `14.0 devel a225510` | 9144 `5.055 devel 005ee50` | 13160 (+17 −0) `ad004a67d` | 13462 (+19 −1) `387248dcd` | 16047 (+3 −0) `private build 1663bc821744` | — |
| [2026-11-21 05:35](https://github.com/kurochan001/kirimasim-tests/actions/runs/44846517415) | [`82b5713`](https://github.com/kurochan001/kirimasim-tests/commit/82b5713ffacca6048e89ffac200dd42bcca8e93a) | 16338 | 10322 (+13 −4) `14.0 devel c20d73f` | 9144 (+16 −0) `5.055 devel 9b3b1d9` | 13143 (+22 −0) `256839f71` | 13444 (+50 −0) `e17c9a53c` | 16044 (+34 −3) `private build dbabb459b24a` | — |
| [2026-11-20 06:49](https://github.com/kurochan001/kirimasim-tests/actions/runs/44656954132) | [`7e233e9`](https://github.com/kurochan001/kirimasim-tests/commit/7e233e9afefc1a6e975ef85ed0ea7cffddb158de) | 16298 | 10313 (+42 −3) `14.0 devel befc352` | 9128 | 13121 | 13394 | 16013 | — |

## Files

- `history.json`: one entry per run, with the counts of each simulator by status and by chapter, and the tests whose result changed.
- `latest/<simulator>.json`: the result of every test in the latest run of each simulator, which the next run is compared with.
- `latest/previous/<simulator>.json`: the run before the latest one, which a rerun of the latest run is compared with.
- `charts/*.svg`: the charts above.
