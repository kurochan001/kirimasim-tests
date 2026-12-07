# Nightly results of kirimasim-tests

[English](README.md) / [日本語](README.ja.md)

The [nightly workflow](https://github.com/kurochan001/kirimasim-tests/actions/workflows/nightly.yml) of [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) writes this branch. Each night it runs the simulation tests on `main` with each simulator, adds the results to `history.json` and draws the charts below. The suite total includes formal-only tests. Each simulator row counts simulation tests. Local runs can also be imported and are marked `local`. A test matches when its output and specified checks agree with the expected result, or an illegal design is rejected with the required diagnostic; see the suite's README for what each status means.

Latest run: 2026-12-07 04:11 UTC, suite commit [`6cbd8f1`](https://github.com/kurochan001/kirimasim-tests/commit/6cbd8f1df3f42b8a46321c580d03dabb4e863dfc), 23130 tests, [workflow run](https://github.com/kurochan001/kirimasim-tests/actions/runs/47728073130).

## Latest results per simulator

Each row and chapter-table column uses that simulator's most recent recorded run. Dates, suite commits and test counts can differ; older results retain their own dates and are not treated as part of the latest run.

A green workflow does not mean every test passed: [why Differ can remain](https://github.com/kurochan001/kirimasim-tests/blob/6cbd8f1df3f42b8a46321c580d03dabb4e863dfc/docs/faq.en.md#q11-why-can-nightly-be-green-with-differ-results). Read [status meanings and per-test evidence](https://github.com/kurochan001/kirimasim-tests/blob/6cbd8f1df3f42b8a46321c580d03dabb4e863dfc/docs/faq.en.md#q9-what-do-match-differ-known-difference-and-unsupported-mean) before comparing totals.

| Simulator | Version | Run (UTC) | Suite | Source | Match | Differ | Known differences | Unsupported |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| Icarus Verilog | Icarus Verilog version 14.0 (devel) (s20260301-1426-g226425ac) | 2026-12-07 04:11 | [`6cbd8f1`](https://github.com/kurochan001/kirimasim-tests/commit/6cbd8f1df3f42b8a46321c580d03dabb4e863dfc) | nightly | 12352 (54.0%) | 21 | 10485 | 0 |
| Verilator | Verilator 5.055 devel rev v5.054-568-g9cc4d2c1 | 2026-12-07 04:11 | [`6cbd8f1`](https://github.com/kurochan001/kirimasim-tests/commit/6cbd8f1df3f42b8a46321c580d03dabb4e863dfc) | nightly | 11802 (51.6%) | 28 | 11028 | 0 |
| kirimasim | kirimasim 0.6.0 (commit 8c789ccfafd0), built with GNU 13.3.0 | 2026-12-07 04:11 | [`6cbd8f1`](https://github.com/kurochan001/kirimasim-tests/commit/6cbd8f1df3f42b8a46321c580d03dabb4e863dfc) | nightly | 18905 (82.7%) | 238 | 1 | 3714 |
| Lyra | Lyra (commit 8970056a051f) | 2026-12-07 04:11 | [`6cbd8f1`](https://github.com/kurochan001/kirimasim-tests/commit/6cbd8f1df3f42b8a46321c580d03dabb4e863dfc) | nightly | 19460 (85.1%) | 1188 | 0 | 2210 |
| Ghost | private build 0ee2f820175a | 2026-12-07 04:11 | [`6cbd8f1`](https://github.com/kurochan001/kirimasim-tests/commit/6cbd8f1df3f42b8a46321c580d03dabb4e863dfc) | nightly | 22829 (99.9%) | 4 | 0 | 25 |

Ghost is an unidentified simulator taking part before its public debut. For now, only its test results step out from behind the curtain. Its name, source and build logs remain private; build IDs are executable hashes.

![Tests that match their expected results](charts/overview.svg?v=20261207T041152)

![Share of the tests that match](charts/rate.svg?v=20261207T041152)

## Changes in the latest run

Tests that match now but did not in the previous run of the same simulator, and tests that matched then but do not now. Tests added to the suite are counted in the table above.

### Icarus Verilog

No longer match (1):

- `ch30/test_illegal_specify_edge_path_same_edge_and_condition`: known difference — no error matches 'test_illegal_specify_edge_path_same_edge_and_condition\\.sv:(27|29):'; the first is: 3 error(s) during elaboration.

### Verilator

Newly match (32): `ch27/test_genvar_hierarchical_reference`, `ch27/test_illegal_generate_nested_same_genvar`, `gen/ch6/test_gen_cross_genenum_129_signed_case_high_3_prev_beyond`, `gen/ch6/test_gen_cross_genenum_129_signed_if_dense_2_prev_zero`, `gen/ch6/test_gen_cross_genenum_129_signed_if_descending_2_next_zero`, `gen/ch6/test_gen_cross_genenum_129_unsigned_case_high_2_prev_cycle`, `gen/ch6/test_gen_cross_genenum_129_unsigned_if_dense_2_next_beyond`, `gen/ch6/test_gen_cross_genenum_129_unsigned_if_descending_3_prev_one`, `gen/ch6/test_gen_cross_genenum_64_signed_case_dense_2_next_cycle`, `gen/ch6/test_gen_cross_genenum_64_signed_case_descending_3_next_beyond`, `gen/ch6/test_gen_cross_genenum_64_signed_if_high_2_next_zero`, `gen/ch6/test_gen_cross_genenum_64_unsigned_if_dense_3_next_one`, `gen/ch6/test_gen_cross_genenum_64_unsigned_if_descending_2_next_zero`, `gen/ch6/test_gen_cross_genenum_64_unsigned_if_high_2_prev_zero`, `gen/ch6/test_gen_cross_genenum_65_signed_if_dense_2_next_zero`, `gen/ch6/test_gen_cross_genenum_65_signed_if_descending_3_prev_cycle`, `gen/ch6/test_gen_cross_genenum_65_signed_if_high_2_next_zero`, `gen/ch6/test_gen_cross_genenum_65_unsigned_case_dense_3_next_beyond`, `gen/ch6/test_gen_cross_genenum_65_unsigned_case_descending_2_next_zero`, `gen/ch6/test_gen_cross_genenum_65_unsigned_if_high_2_next_one`, `gen/ch6/test_gen_enum_runtime_w129_signed_array_known_variable`, `gen/ch6/test_gen_enum_runtime_w129_signed_record_known_variable`, `gen/ch6/test_gen_enum_runtime_w129_signed_scalar_known_variable`, `gen/ch6/test_gen_enum_runtime_w129_unsigned_array_known_variable`, `gen/ch6/test_gen_enum_runtime_w129_unsigned_record_known_variable`, `gen/ch6/test_gen_enum_runtime_w129_unsigned_scalar_known_variable`, `gen/ch6/test_gen_enum_runtime_w65_signed_array_known_variable`, `gen/ch6/test_gen_enum_runtime_w65_signed_record_known_variable`, `gen/ch6/test_gen_enum_runtime_w65_signed_scalar_known_variable`, `gen/ch6/test_gen_enum_runtime_w65_unsigned_array_known_variable`, `gen/ch6/test_gen_enum_runtime_w65_unsigned_record_known_variable`, `gen/ch6/test_gen_enum_runtime_w65_unsigned_scalar_known_variable`

### kirimasim

Newly match (68): `ch30/test_sdf_transition_pulse_values_override_local_specparam`, `ch30/test_specify_pulse_trailing_edge_limits`, `ch32/test_sdf_annotation_order`, `ch32/test_sdf_cond_iopath`, `ch32/test_sdf_cond_unknown_true`, `ch32/test_sdf_default_mtm_member`, `ch32/test_sdf_default_scope`, `ch32/test_sdf_device_all_paths`, `ch32/test_sdf_device_gate_three_delays`, `ch32/test_sdf_device_port_instance`, `ch32/test_sdf_device_primitive_without_paths`, `ch32/test_sdf_filename_types`, `ch32/test_sdf_increment_absolute`, `ch32/test_sdf_instance_array_index`, `ch32/test_sdf_interconnect`, `ch32/test_sdf_interconnect_diagnoses_primitive_pins_as_endpoints`, `ch32/test_sdf_interconnect_invalid_source_resets_both_driver_delays`, `ch32/test_sdf_interconnect_keeps_twenty_four_queued_transitions`, `ch32/test_sdf_interconnect_load_references`, `ch32/test_sdf_interconnect_pair_warning`, `ch32/test_sdf_interconnect_port_order_multisource`, `ch32/test_sdf_interconnect_transition_values`, `ch32/test_sdf_interconnect_uses_trailing_transition_pulse_limits`, `ch32/test_sdf_iopath_absolute`, `ch32/test_sdf_iopath_all_conditional_paths`, `ch32/test_sdf_iopath_cond_pulse_limits`, `ch32/test_sdf_iopath_one_two_three_values`, `ch32/test_sdf_iopath_retain_forms`, `ch32/test_sdf_iopath_six_twelve_values`, `ch32/test_sdf_iopath_turnoff_values`, `ch32/test_sdf_log_file_records_each_annotated_path`, `ch32/test_sdf_mtm_and_scale_factors`, `ch32/test_sdf_mtm_spec`, `ch32/test_sdf_multiple_files_increment_scope`, `ch32/test_sdf_named_log_has_distinct_entries_for_two_paths`, `ch32/test_sdf_netdelay_port_interconnect`, `ch32/test_sdf_pulse_limit_near_delay_boundary`, `ch32/test_sdf_pulse_limits`, `ch32/test_sdf_recrem_limits`, `ch32/test_sdf_scale_factors`, `ch32/test_sdf_scope_argument`, `ch32/test_sdf_separate_setup_hold`, `ch32/test_sdf_tchk_setup_recovery_family`, `ch32/test_sdf_tchk_skew_width_nochange`, `ch32/test_sdf_timescale`, `ch32/test_sdf_timing_check_limits`, `ch32/test_sdf_timingenv_ignored`, `ch32/test_sdf_two_values_turnoff`, `ch32/test_sdf_unannotatable_entry_warning`, `ch32/test_sdf_width_period_limits`, `gen/ch32/test_gen_cross_sdfpath_cond_absolute_balanced_parent_v_high_same`, `gen/ch32/test_gen_cross_sdfpath_cond_absolute_fall_cell_v_high_same`, `gen/ch32/test_gen_cross_sdfpath_cond_absolute_rise_cell_v_low_same`, `gen/ch32/test_gen_cross_sdfpath_cond_increment_balanced_parent_g_high_opposite`, `gen/ch32/test_gen_cross_sdfpath_cond_increment_fall_cell_g_low_same`, `gen/ch32/test_gen_cross_sdfpath_cond_increment_rise_cell_v_high_same`, `gen/ch32/test_gen_cross_sdfpath_else_absolute_balanced_parent_v_low_opposite`, `gen/ch32/test_gen_cross_sdfpath_else_absolute_fall_cell_v_high_same`, `gen/ch32/test_gen_cross_sdfpath_else_absolute_rise_parent_g_high_same`, `gen/ch32/test_gen_cross_sdfpath_else_increment_balanced_cell_v_high_same`, `gen/ch32/test_gen_cross_sdfpath_else_increment_fall_cell_g_high_same`, `gen/ch32/test_gen_cross_sdfpath_else_increment_rise_cell_v_high_opposite`, `gen/ch32/test_gen_cross_sdfpath_plain_absolute_balanced_cell_v_high_same`, `gen/ch32/test_gen_cross_sdfpath_plain_absolute_fall_cell_g_high_opposite`, `gen/ch32/test_gen_cross_sdfpath_plain_absolute_rise_parent_g_low_opposite`, `gen/ch32/test_gen_cross_sdfpath_plain_increment_balanced_cell_v_high_same`, `gen/ch32/test_gen_cross_sdfpath_plain_increment_fall_parent_v_low_same`, `gen/ch32/test_gen_cross_sdfpath_plain_increment_rise_cell_v_high_same`

### Ghost

Newly match (2): `ch6/test_vectored_bit_select_when_permitted`, `ch6/test_vectored_part_select_when_permitted`

No longer match (2):

- `ch18/test_constraint_block_all_forms`: differ — timed out
- `gen/ch18/test_gen_cross_randreduce_8_signed_dynamic_sum_wide_2_fail_sat_fail`: differ — timed out

## By chapter

Cells show matching tests / recorded results, including known and unsupported in the denominator: [8/10 example](https://github.com/kurochan001/kirimasim-tests/blob/6cbd8f1df3f42b8a46321c580d03dabb4e863dfc/docs/faq.en.md#q12-what-percentage-does-by-chapter-show). This is [not requirement coverage](https://github.com/kurochan001/kirimasim-tests/blob/6cbd8f1df3f42b8a46321c580d03dabb4e863dfc/docs/faq.en.md#q15-is-the-nightly-match-rate-requirement-coverage).

![Matching tests by chapter](charts/chapters.svg?v=20261207T041152)

## Each simulator over time

![Icarus Verilog: results by status](charts/status-icarus.svg?v=20261207T041152)

![Verilator: results by status](charts/status-verilator.svg?v=20261207T041152)

![kirimasim: results by status](charts/status-kirimasim.svg?v=20261207T041152)

![Lyra: results by status](charts/status-lyra.svg?v=20261207T041152)

![Ghost: results by status](charts/status-ghost.svg?v=20261207T041152)

## Recent runs

Matching tests of each simulator, with the change since its previous run. The version is shown when it changed.

| Run (UTC) | Suite | Tests | Icarus Verilog | Verilator | kirimasim | Lyra | Ghost |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [2026-12-07 04:11](https://github.com/kurochan001/kirimasim-tests/actions/runs/47728073130) | [`6cbd8f1`](https://github.com/kurochan001/kirimasim-tests/commit/6cbd8f1df3f42b8a46321c580d03dabb4e863dfc) | 23130 | 12352 (+0 −1) `14.0 devel 226425a` | 11802 (+32 −0) `5.055 devel 9cc4d2c` | 18905 (+68 −0) `8c789ccfa` | 19460 `8970056a0` | 22829 (+2 −2) `private build 0ee2f820175a` |
| [2026-12-06 04:56](https://github.com/kurochan001/kirimasim-tests/actions/runs/47590894789) | [`ee849e9`](https://github.com/kurochan001/kirimasim-tests/commit/ee849e95a46b92067f69ceb4cb50ba236d6d44ae) | 23130 | 12353 `14.0 devel 8e9401f` | 11770 (+32 −0) `5.055 devel af99c32` | 18837 (+76 −0) `1a5838e35` | 19460 (+28 −0) | 22829 (+33 −0) `private build 663f4ea98f50` |
| [2026-12-05 17:25](https://github.com/kurochan001/kirimasim-tests/actions/runs/47537912140) | [`9bf0dd3`](https://github.com/kurochan001/kirimasim-tests/commit/9bf0dd3890bed07223324a7b60b4100eae507bd8) | 23099 | 12353 (+6 −0) `14.0 devel 73a3a2a` | 11738 (+38 −0) `5.055 devel 7d38c2c` | 18761 (+246 −0) `214df8c53` | 19432 (+51 −0) `165052c14` | 22796 (+45 −2) `private build 4761beb63148` |
| [2026-12-05 05:08](https://github.com/kurochan001/kirimasim-tests/actions/runs/47464320001) | [`473402c`](https://github.com/kurochan001/kirimasim-tests/commit/473402c9d4a9791a2888f7ec05a9d0031b5f686f) | 23062 | 12355 `14.0 devel 9044170` | 11706 (+2 −0) `5.055 devel ed8c248` | 18524 (+67 −0) `81e6e9f21` | 19390 (+1 −0) `a23206c63` | 22763 `private build d27fe685b1bf` |
| [2026-12-05 02:33](https://github.com/kurochan001/kirimasim-tests/actions/runs/47454250154) | [`473402c`](https://github.com/kurochan001/kirimasim-tests/commit/473402c9d4a9791a2888f7ec05a9d0031b5f686f) | 23062 | 12355 (+25 −5) `14.0 devel b2ec1b4` | 11704 (+12 −9) `5.055 devel d246a9d` | 18457 (+297 −0) `e7ed320fb` | 19389 (+3 −0) `e3ccc7d10` | 22763 (+24 −0) `private build 932d5087f19e` |
| [2026-12-04 12:19](https://github.com/kurochan001/kirimasim-tests/actions/runs/47193526969) | [`79f38ec`](https://github.com/kurochan001/kirimasim-tests/commit/79f38ec404fd88fb0f048198195048d84b785aac) | 23066 | 12337 `14.0 devel df626f7` | 11701 (+5 −0) `5.055 devel 53f7e42` | 18162 (+136 −0) `d9d771544` | 19389 (+16 −8) `283cf5bea` | 22739 (+4 −3) `private build a94e01922a76` |
| [2026-12-02 19:07](https://github.com/kurochan001/kirimasim-tests/actions/runs/46917455636) | [`2400911`](https://github.com/kurochan001/kirimasim-tests/commit/240091193208c0bbe5d44ea88bb5fd129d061d12) | 23066 | 12337 (+20 −0) `14.0 devel f8b324c` | 11696 (+96 −1) `5.055 devel 7d52d0d` | 18026 (+885 −0) `5ff8a0ed5` | 19381 (+35 −4) `58d74fe4e` | 22738 (+97 −0) `private build 6fb5a810a85b` |
| [2026-12-01 11:57](https://github.com/kurochan001/kirimasim-tests/actions/runs/46612025542) | [`974102c`](https://github.com/kurochan001/kirimasim-tests/commit/974102c4aa2ee6ab28802d19aea24a26913f2c3b) | 23042 | 12322 | 11607 `5.055 devel e1f0587` | 17151 | 19360 (+4 −1) `c5472293f` | 22651 (+4 −1) `private build 76eee0624130` |
| [2026-12-01 09:08](https://github.com/kurochan001/kirimasim-tests/actions/runs/46580445080) | [`974102c`](https://github.com/kurochan001/kirimasim-tests/commit/974102c4aa2ee6ab28802d19aea24a26913f2c3b) | 23042 | 12322 (+10 −0) `14.0 devel 837b0c0` | 11607 (+1771 −0) `5.055 devel b90547e` | 17151 (+15 −0) `5ae300994` | 19357 (+130 −1) `8f078873e` | 22648 (+6091 −40) `private build c8db9a021ea7` |
| [2026-11-30 04:28](https://github.com/kurochan001/kirimasim-tests/actions/runs/46335029409) | [`06bd12b`](https://github.com/kurochan001/kirimasim-tests/commit/06bd12b50ff46439f4919ff42128515afd7c9b40) | 23028 | 12312 (+1334 −0) `14.0 devel d83e608` | — | 17136 (+2756 −0) `4f29ce63f` | 19228 (+4532 −0) | — |
| [2026-11-29 06:49](https://github.com/kurochan001/kirimasim-tests/actions/runs/46207649437) | [`5c7536c`](https://github.com/kurochan001/kirimasim-tests/commit/5c7536c02631eb065fa8f6ceed329aed33a249c7) | 18188 | 10978 (+412 −0) `14.0 devel a2f4a3a` | 9836 (+421 −0) `5.055 devel 664f884` | 14380 (+906 −1) `1c4a60c23` | 14696 (+814 −0) `8984c1560` | — |
| [2026-11-28 04:02](https://github.com/kurochan001/kirimasim-tests/actions/runs/46096069152) | [`1fca5f3`](https://github.com/kurochan001/kirimasim-tests/commit/1fca5f36c37be669d42975bbd9fea38de70e5e16) | 17164 | 10566 (+12 −0) | 9415 (+22 −0) `5.055 devel f56b100` | 13475 (+11 −0) `9f825f60b` | — | — |
| [2026-11-27 05:02](https://github.com/kurochan001/kirimasim-tests/actions/runs/45927477463) | [`fcaeb42`](https://github.com/kurochan001/kirimasim-tests/commit/fcaeb425934d56b79c76332d8dc15c3a9092afa9) | 17120 | 10554 | 9393 (+6 −0) `5.055 devel 43872a4` | 13464 `b1ad0cb96` | — | — |
| [2026-11-26 06:35](https://github.com/kurochan001/kirimasim-tests/actions/runs/45741415976) | [`3cf9bee`](https://github.com/kurochan001/kirimasim-tests/commit/3cf9bee18ef7b1b3794016cd528cfbb774a2d0fc) | 17114 | 10554 (+88 −0) `14.0 devel 24acba1` | 9387 (+97 −0) `5.055 devel f01db86` | 13464 (+96 −0) `8a20a6d93` | 13882 (+139 −0) `d55cec646` | 16597 (+180 −2) `private build ca9735e98154` |
| [2026-11-25 05:36](https://github.com/kurochan001/kirimasim-tests/actions/runs/45537366608) | [`f029182`](https://github.com/kurochan001/kirimasim-tests/commit/f029182b31bfe8fded04eeb649f19517d988ca97) | 16877 | 10466 (+115 −0) `14.0 devel 3f05f92` | 9290 (+115 −0) `5.055 devel 342ca8e` | 13368 (+188 −0) `a50ec73c3` | 13743 (+246 −0) `b1666593b` | 16419 (+318 −1) `private build a4db8bcf783c` |
| [2026-11-24 07:22](https://github.com/kurochan001/kirimasim-tests/actions/runs/45325586796) | [`cbbd51a`](https://github.com/kurochan001/kirimasim-tests/commit/cbbd51a3258858ad65d0759ba41cb7d4b44fd540) | 16371 | 10351 (+24 −0) `14.0 devel addeab3` | 9175 (+31 −0) `5.055 devel 9dee5c5` | 13180 (+20 −0) `e93839fdc` | 13497 (+31 −0) `3a8b6c77f` | 16102 (+32 −1) `private build ddc1a7154d2d` |
| [2026-11-23 04:25](https://github.com/kurochan001/kirimasim-tests/actions/runs/45088300638) | [`c317984`](https://github.com/kurochan001/kirimasim-tests/commit/c3179844ed6b0dcb893e4e3f3f5aa45044560de5) | 16338 | 10327 (+6 −1) `14.0 devel 8a4ce42` | 9144 `5.055 devel a53cbcd` | 13160 `1d2cac97a` | 13466 (+8 −4) `12bffd35e` | 16071 (+24 −0) `private build d495d11ae498` |
| [2026-11-22 03:51](https://github.com/kurochan001/kirimasim-tests/actions/runs/44963740828) | [`8569148`](https://github.com/kurochan001/kirimasim-tests/commit/8569148236db9a89e43ebd5bd56fa5ffe904aaf1) | 16338 | 10322 `14.0 devel a225510` | 9144 `5.055 devel 005ee50` | 13160 (+17 −0) `ad004a67d` | 13462 (+19 −1) `387248dcd` | 16047 (+3 −0) `private build 1663bc821744` |
| [2026-11-21 05:35](https://github.com/kurochan001/kirimasim-tests/actions/runs/44846517415) | [`82b5713`](https://github.com/kurochan001/kirimasim-tests/commit/82b5713ffacca6048e89ffac200dd42bcca8e93a) | 16338 | 10322 (+13 −4) `14.0 devel c20d73f` | 9144 (+16 −0) `5.055 devel 9b3b1d9` | 13143 (+22 −0) `256839f71` | 13444 (+50 −0) `e17c9a53c` | 16044 (+34 −3) `private build dbabb459b24a` |
| [2026-11-20 06:49](https://github.com/kurochan001/kirimasim-tests/actions/runs/44656954132) | [`7e233e9`](https://github.com/kurochan001/kirimasim-tests/commit/7e233e9afefc1a6e975ef85ed0ea7cffddb158de) | 16298 | 10313 (+42 −3) `14.0 devel befc352` | 9128 | 13121 | 13394 | 16013 |
| [2026-11-20 06:26](https://github.com/kurochan001/kirimasim-tests/actions/runs/44656954132) | [`7e233e9`](https://github.com/kurochan001/kirimasim-tests/commit/7e233e9afefc1a6e975ef85ed0ea7cffddb158de) | 16298 | — | 9128 `5.055 devel 53a7271` | 13121 | 13394 | 16013 (+5 −0) `private build da2a4afe0dc9` |
| [2026-11-20 04:35](https://github.com/kurochan001/kirimasim-tests/actions/runs/44652861270) | [`3be3ed0`](https://github.com/kurochan001/kirimasim-tests/commit/3be3ed023e92bd9d8bd8c28f3aaa29cda54acc4d) | 16291 | 10274 (+10 −0) | 9128 (+8 −0) `5.055 devel 8dfa22d` | 13121 (+9 −0) `cb97fc93b` | 13394 (+10 −0) | 16008 (+20 −1) `private build 8afc1893d8a1` |
| [2026-11-20 01:21](https://github.com/kurochan001/kirimasim-tests/actions/runs/44631823505) | [`03b2e10`](https://github.com/kurochan001/kirimasim-tests/commit/03b2e107c60de3163952376dc1c1944f9d95f781) | 16271 | 10264 (+14 −0) `14.0 devel c717fc3` | 9120 (+11 −0) `5.055 devel 3bdc686` | 13112 (+16 −0) | 13384 (+1849 −0) `9a9813a48` | 15989 (+341 −0) `private build d72b3e26ad6a` |
| [2026-11-19 20:50](https://github.com/kurochan001/kirimasim-tests/actions/runs/44540686011) | [`68ce2bc`](https://github.com/kurochan001/kirimasim-tests/commit/68ce2bc2a458f118cae0e4e65f1e042c3b90aa6e) | 16244 | 10250 (+1466 −1) `14.0 devel 6550412` | 9109 (+830 −0) `5.055 devel 464643f` | 13096 (+1886 −0) `bd81035d9` | — | 15648 (+2361 −12) `private build 0b90acaa7ed6` |
| [2026-11-19 06:47](https://github.com/kurochan001/kirimasim-tests/actions/runs/44435742536) | [`a00ad6a`](https://github.com/kurochan001/kirimasim-tests/commit/a00ad6ad86a9a6da1bb76e7622969c35057e14b9) | 14310 | 8785 (+129 −1) `14.0 devel cf020c5` | 8279 (+324 −0) `5.055 devel b3694de` | 11210 (+314 −0) `a6222f065` | 11535 (+311 −0) `f164508a8` | — |
| [2026-11-18 05:07](https://github.com/kurochan001/kirimasim-tests/actions/runs/44217725110) | [`befffe9`](https://github.com/kurochan001/kirimasim-tests/commit/befffe9069ef17894f2559328d1b8494732917d3) | 13842 | 8657 (+3 −0) `14.0 devel ec433ed` | 7955 `5.055 devel 4c85863` | 10896 `441dddbd0` | 11224 | 13299 (+1 −0) `private build 15d7fdeeb7d9` |
| [2026-11-17 08:08](https://github.com/kurochan001/kirimasim-tests/actions/runs/44003441634) | [`77dc1f7`](https://github.com/kurochan001/kirimasim-tests/commit/77dc1f7657aab90277f65cb008524ef7bd9ae323) | 13842 | 8654 (+72 −2) `14.0 devel 98bdb3a` | 7955 (+18 −0) `5.055 devel 2d6aba6` | 10896 (+42 −0) `26f359bcd` | 11224 (+43 −0) `5d2288cdc` | 13298 (+98 −3) `private build 5a7fd8588bb0` |
| [2026-11-16 05:12](https://github.com/kurochan001/kirimasim-tests/actions/runs/43774666796) | [`9f9121f`](https://github.com/kurochan001/kirimasim-tests/commit/9f9121f0a5290dd2f2fdf1def77df5dded32ad9a) | 13800 | 8584 (+1007 −5) `14.0 devel 32d891a` | 7937 (+986 −0) `5.055 devel 1e30e73` | 10854 (+1106 −0) `c152d237a` | 11181 (+1120 −0) `05225260a` | 13203 (+1423 −8) `private build c82f33747734` |
| [2026-11-15 06:20](https://github.com/kurochan001/kirimasim-tests/actions/runs/43651437455) | [`ed5ded9`](https://github.com/kurochan001/kirimasim-tests/commit/ed5ded9a0130470fb1e36fa46a9094a3326b0ad6) | 12630 | 7582 (+166 −4) `14.0 devel 77bb46f` | 6951 (+108 −0) `5.055 devel 9fc843a` | 9748 (+174 −0) `c3571569b` | 10061 (+193 −0) | — |
| [2026-11-14 07:31](https://github.com/kurochan001/kirimasim-tests/actions/runs/43533749064) | [`aef04b9`](https://github.com/kurochan001/kirimasim-tests/commit/aef04b93c6ebe776c598f3a40474eeea1e88dfec) | 12344 | 7420 (+53 −0) `14.0 devel 27a70c8` | 6843 (+40 −1) `5.055 devel afacb7a` | 9574 (+82 −0) `c093a2a97` | 9868 (+76 −0) `2f842a92f` | 11788 (+132 −2) `private build 17224fd34b2f` |

## Files

- `history.json`: one entry per run, with the counts of each simulator by status and by chapter, and the tests whose result changed.
- `latest/<simulator>.json`: the result of every test in the latest run of each simulator, which the next run is compared with.
- `latest/previous/<simulator>.json`: the run before the latest one, which a rerun of the latest run is compared with.
- `charts/*.svg`: the charts above.
