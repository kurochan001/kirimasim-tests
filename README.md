# Nightly results of kirimasim-tests

[English](README.md) / [日本語](README.ja.md)

The [nightly workflow](https://github.com/kurochan001/kirimasim-tests/actions/workflows/nightly.yml) of [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) writes this branch. Each night it runs the simulation tests on `main` with each simulator, adds the results to `history.json` and draws the charts below. The suite total includes formal-only tests. Each simulator row counts simulation tests. Local runs can also be imported and are marked `local`. A test matches when its output and specified checks agree with the expected result, or an illegal design is rejected with the required diagnostic; see the suite's README for what each status means.

Latest run: 2026-12-13 09:53 UTC, suite commit [`edd2ecc`](https://github.com/kurochan001/kirimasim-tests/commit/edd2ecc5cd16d0f5950498ef074b4684ea331622), 23130 tests, [workflow run](https://github.com/kurochan001/kirimasim-tests/actions/runs/49084652752).

## Latest results per simulator

Each row and chapter-table column uses that simulator's most recent recorded run. Dates, suite commits and test counts can differ; older results retain their own dates and are not treated as part of the latest run.

A green workflow does not mean every test passed: [why Differ can remain](https://github.com/kurochan001/kirimasim-tests/blob/edd2ecc5cd16d0f5950498ef074b4684ea331622/docs/faq.en.md#q11-why-can-nightly-be-green-with-differ-results). Read [status meanings and per-test evidence](https://github.com/kurochan001/kirimasim-tests/blob/edd2ecc5cd16d0f5950498ef074b4684ea331622/docs/faq.en.md#q9-what-do-match-differ-known-difference-and-unsupported-mean) before comparing totals.

| Simulator | Version | Run (UTC) | Suite | Source | Match | Differ | Known differences | Unsupported |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| Icarus Verilog | Icarus Verilog version 14.0 (devel) (s20260301-1548-gda458dc9) | 2026-12-13 09:53 | [`edd2ecc`](https://github.com/kurochan001/kirimasim-tests/commit/edd2ecc5cd16d0f5950498ef074b4684ea331622) | nightly | 12561 (55.0%) | 21 | 10276 | 0 |
| Verilator | Verilator 5.055 devel rev v5.054-614-g0207a719 | 2026-12-13 09:53 | [`edd2ecc`](https://github.com/kurochan001/kirimasim-tests/commit/edd2ecc5cd16d0f5950498ef074b4684ea331622) | nightly | 11807 (51.7%) | 30 | 11021 | 0 |
| kirimasim | kirimasim 0.6.1 (commit 121dfc3f8136), built with GNU 13.3.0 | 2026-12-13 09:53 | [`edd2ecc`](https://github.com/kurochan001/kirimasim-tests/commit/edd2ecc5cd16d0f5950498ef074b4684ea331622) | nightly | 18919 (82.8%) | 219 | 1 | 3719 |
| Lyra | Lyra (commit 010d5212551a) | 2026-12-13 09:53 | [`edd2ecc`](https://github.com/kurochan001/kirimasim-tests/commit/edd2ecc5cd16d0f5950498ef074b4684ea331622) | nightly | 19687 (86.1%) | 1079 | 0 | 2092 |
| Ghost | private build bc1fdad78f04 | 2026-12-13 09:53 | [`edd2ecc`](https://github.com/kurochan001/kirimasim-tests/commit/edd2ecc5cd16d0f5950498ef074b4684ea331622) | nightly | 22852 (100.0%) | 3 | 2 | 1 |
| Xezim | xezim version 0.11.7 (commit 22a8ad2f6ca8) | 2026-12-13 09:53 | [`edd2ecc`](https://github.com/kurochan001/kirimasim-tests/commit/edd2ecc5cd16d0f5950498ef074b4684ea331622) | nightly | 16834 (73.6%) | 5995 | 0 | 29 |

Ghost: 2 verified alternative standard readings (in Known), 1 not-applicable simulator-specific tests (in Unsupported). The historical totals and denominator retain these records; the README progress chart separates them.

### Normative test match rate (separate from historical totals)

The denominator includes applicable core tests and the independent scalar/array VPI probes; unsupported normative tests remain applicable. Only explicitly designated interpretation probes and tool-specific N/A are excluded. Missing evidence withholds the rate. Historical Match above is unchanged. D/O are observations, not normative passes. See the [interpretation ledger](https://github.com/kurochan001/kirimasim-tests/blob/main/coverage/interpretation-splits.json).

| Simulator | Normative match | Normative differ / known / unsupported / missing | D / O / error / unsupported / missing | N/A |
| --- | ---: | --- | --- | ---: |
| Icarus Verilog | 12561/22858 (55.0%) | 22 / 10274 / 1 / 0 | 0 / 0 / 1 / 1 / 0 | 0 |
| Verilator | 11807/22857 (51.7%) | 32 / 11018 / 0 / 0 | 0 / 0 / 2 / 0 / 0 | 1 |
| kirimasim | 18919/22857 (82.8%) | 219 / 0 / 3719 / 0 | 0 / 0 / 0 / 2 / 0 | 1 |
| Lyra | 19687/22857 (86.1%) | 1078 / 0 / 2092 / 0 | 0 / 0 / 0 / 2 / 0 | 1 |
| Ghost | 22853/22857 (100.0%) | 4 / 0 / 0 / 0 | 0 / 2 / 0 / 0 / 0 | 1 |
| Xezim | 16834/22857 (73.6%) | 5995 / 0 / 28 / 0 | 0 / 0 / 2 / 0 / 0 | 1 |

D = diagram-oriented observation; O = actual-owner-oriented observation. Per-probe verdicts and fingerprints are in history.json and latest/*.json.

Ghost is an unidentified simulator taking part before its public debut. For now, only its test results step out from behind the curtain. Its name, source and build logs remain private; build IDs are executable hashes.

![Tests that match their expected results](charts/overview.svg?v=20261213T095337)

![Share of the tests that match](charts/rate.svg?v=20261213T095337)

## Changes in the latest run

Tests that match now but did not in the previous run of the same simulator, and tests that matched then but do not now. Tests added to the suite are counted in the table above.

### Icarus Verilog

Newly match (67): `ch13/test_func_args_2`, `ch13/test_func_output`, `ch13/test_func_void_2`, `ch13/test_function_call_patterns`, `ch13/test_function_calls`, `ch13/test_function_directions_both_formal_styles`, `ch13/test_function_formal_direction_default_and_inheritance`, `ch13/test_function_port_directions_constant_and_runtime`, `ch13/test_illegal_function_in_continuous_assign_output`, `ch13/test_illegal_function_output_arg_in_event_expression`, `ch13/test_illegal_writable_formal_function_in_continuous_assign`, `ch13/test_inout_arg_edge_cases`, `ch13/test_lrm_tasks_functions_advanced`, `ch13/test_output_arg_edge_cases`, `ch13/test_output_ref_combination`, `ch13/test_param_pass_edge_cases`, `ch13/test_stmt_return_2`, `ch23/test_port_expression_assignment_rules`, `ch23/test_variable_array_output_ports_preserve_order_after_whole_nba`, `ch26/test_package_func`, `gen/ch11/test_gen_cross_cond_w129_ss_x_same_xz_w_l`, `gen/ch11/test_gen_cross_cond_w65_uu_z_same_xz_n_l`, `gen/ch11/test_gen_fourstate_boundary_merge_w127`, `gen/ch11/test_gen_fourstate_boundary_merge_w128`, `gen/ch11/test_gen_fourstate_boundary_merge_w129`, `gen/ch11/test_gen_fourstate_boundary_merge_w255`, `gen/ch11/test_gen_fourstate_boundary_merge_w256`, `gen/ch11/test_gen_fourstate_boundary_merge_w257`, `gen/ch11/test_gen_fourstate_boundary_merge_w63`, `gen/ch11/test_gen_fourstate_boundary_merge_w64`, `gen/ch11/test_gen_fourstate_boundary_merge_w65`, `gen/ch11/test_gen_wide_conditional_w255_ss_x_same_xz_w_l`, `gen/ch11/test_gen_wide_conditional_w255_uu_z_same_xz_n_l`, `gen/ch11/test_gen_wide_conditional_w256_ss_x_same_xz_w_l`, `gen/ch11/test_gen_wide_conditional_w256_uu_z_same_xz_n_l`, `gen/ch11/test_gen_wide_conditional_w257_ss_x_same_xz_w_l`, `gen/ch11/test_gen_wide_conditional_w257_uu_z_same_xz_n_l`, `gen/ch11/test_gen_wide_conditional_w511_ss_x_same_xz_w_l`, `gen/ch11/test_gen_wide_conditional_w511_uu_z_same_xz_n_l`, `gen/ch11/test_gen_wide_conditional_w512_ss_x_same_xz_w_l`, `gen/ch11/test_gen_wide_conditional_w512_uu_z_same_xz_n_l`, `gen/ch11/test_gen_wide_conditional_w513_ss_x_same_xz_w_l`, `gen/ch11/test_gen_wide_conditional_w513_uu_z_same_xz_n_l`, `gen/ch11/test_gen_xz_cond_07`, `gen/ch11/test_gen_xz_cond_08`, `gen/ch13/test_gen_formal_runtime_inout_w1_signed`, `gen/ch13/test_gen_formal_runtime_inout_w1_unsigned`, `gen/ch13/test_gen_formal_runtime_inout_w32_signed`, `gen/ch13/test_gen_formal_runtime_inout_w32_unsigned`, `gen/ch13/test_gen_formal_runtime_inout_w33_signed`, `gen/ch13/test_gen_formal_runtime_inout_w33_unsigned`, `gen/ch13/test_gen_formal_runtime_inout_w65_signed`, `gen/ch13/test_gen_formal_runtime_inout_w65_unsigned`, `gen/ch13/test_gen_formal_runtime_inout_w8_signed`, `gen/ch13/test_gen_formal_runtime_inout_w8_unsigned`, `gen/ch13/test_gen_formal_runtime_output_w1_signed`, `gen/ch13/test_gen_formal_runtime_output_w1_unsigned`, `gen/ch13/test_gen_formal_runtime_output_w32_signed`, `gen/ch13/test_gen_formal_runtime_output_w32_unsigned`, `gen/ch13/test_gen_formal_runtime_output_w33_signed`, `gen/ch13/test_gen_formal_runtime_output_w33_unsigned`, `gen/ch13/test_gen_formal_runtime_output_w65_signed`, `gen/ch13/test_gen_formal_runtime_output_w65_unsigned`, `gen/ch13/test_gen_formal_runtime_output_w8_signed`, `gen/ch13/test_gen_formal_runtime_output_w8_unsigned`, `gen/ch23/test_gen_cross_port_w32_i_s_w_k_l_n_a`, `gen/ch23/test_gen_cross_port_w33_i_s_w_x_b_p_n`

### Verilator

Newly match (8): `ch16/test_illegal_past_without_clock`, `ch16/test_illegal_sampled_changed_without_clock`, `ch16/test_illegal_sampled_fell_without_clock`, `ch16/test_illegal_sampled_function_in_clock_expression_unclocked`, `ch16/test_illegal_sampled_rose_without_clock`, `ch16/test_illegal_sampled_stable_without_clock`, `ch16/test_sampled_value_functions_with_clocking_event`, `ch5/test_system_call_argument_forms`

No longer match (4):

- `ch16/test_illegal_global_clock_future_function_with_call_match_item`: known difference — the design was accepted, but it is illegal
- `ch16/test_illegal_global_clock_future_function_with_local_assignment`: known difference — the design was accepted, but it is illegal
- `ch16/test_illegal_global_clock_future_functions_nested`: known difference — the design was accepted, but it is illegal
- `ch16/test_illegal_past_automatic_clock`: known difference — the design was accepted, but it is illegal

### kirimasim

Newly match (13): `ch31/test_negative_recrem_delayed_condition_roles`, `ch31/test_negative_setup_shift_clamps_adjusted_hold_and_warns`, `ch31/test_negative_setuphold_delayed_condition_roles`, `ch31/test_negative_setuphold_explicit_and_implicit_latches`, `ch31/test_negative_setuphold_has_exclusive_window_endpoints`, `ch31/test_negative_setuphold_notifier_tracks_repeated_delayed_edges`, `ch31/test_negative_timing_condition_compares_undelayed_input_at_delayed_edge`, `ch31/test_negative_timing_copies_align_setup_and_hold`, `ch31/test_negative_timing_notifiers_follow_delayed_violating_edges`, `ch31/test_recrem_negative_limits_apply_timestamp_and_timecheck_conditions`, `ch31/test_setuphold_and_recrem_shift_the_same_violation_window`, `ch31/test_setuphold_negative_limits_event_roles_and_conditions`, `ch31/test_skew_checks_use_undelayed_timing_inputs`

### Ghost

No longer match (1):

- `gen/ch18/test_gen_cross_randreduce_8_signed_dynamic_sum_wide_2_fail_sat_fail`: differ — timed out

### Xezim

No longer match (1):

- `ch38/test_vpi_printf_reports_formatted_length_and_encoding_error`: differ — output differs: line 2 is 'printed count=20 log contains=0', expected 'printed count=20 log contains=1'

## By chapter

Cells show matching tests / recorded results, including known and unsupported in the denominator: [8/10 example](https://github.com/kurochan001/kirimasim-tests/blob/edd2ecc5cd16d0f5950498ef074b4684ea331622/docs/faq.en.md#q12-what-percentage-does-by-chapter-show). This is [not requirement coverage](https://github.com/kurochan001/kirimasim-tests/blob/edd2ecc5cd16d0f5950498ef074b4684ea331622/docs/faq.en.md#q15-is-the-nightly-match-rate-requirement-coverage).

![Matching tests by chapter](charts/chapters.svg?v=20261213T095337)

## Each simulator over time

![Icarus Verilog: results by status](charts/status-icarus.svg?v=20261213T095337)

![Verilator: results by status](charts/status-verilator.svg?v=20261213T095337)

![kirimasim: results by status](charts/status-kirimasim.svg?v=20261213T095337)

![Lyra: results by status](charts/status-lyra.svg?v=20261213T095337)

![Ghost: results by status](charts/status-ghost.svg?v=20261213T095337)

![Xezim: results by status](charts/status-xezim.svg?v=20261213T095337)

## Recent runs

Matching tests of each simulator, with the change since its previous run. The version is shown when it changed.

| Run (UTC) | Suite | Tests | Icarus Verilog | Verilator | kirimasim | Lyra | Ghost | Xezim |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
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
| [2026-11-20 06:26](https://github.com/kurochan001/kirimasim-tests/actions/runs/44656954132) | [`7e233e9`](https://github.com/kurochan001/kirimasim-tests/commit/7e233e9afefc1a6e975ef85ed0ea7cffddb158de) | 16298 | — | 9128 `5.055 devel 53a7271` | 13121 | 13394 | 16013 (+5 −0) `private build da2a4afe0dc9` | — |
| [2026-11-20 04:35](https://github.com/kurochan001/kirimasim-tests/actions/runs/44652861270) | [`3be3ed0`](https://github.com/kurochan001/kirimasim-tests/commit/3be3ed023e92bd9d8bd8c28f3aaa29cda54acc4d) | 16291 | 10274 (+10 −0) | 9128 (+8 −0) `5.055 devel 8dfa22d` | 13121 (+9 −0) `cb97fc93b` | 13394 (+10 −0) | 16008 (+20 −1) `private build 8afc1893d8a1` | — |
| [2026-11-20 01:21](https://github.com/kurochan001/kirimasim-tests/actions/runs/44631823505) | [`03b2e10`](https://github.com/kurochan001/kirimasim-tests/commit/03b2e107c60de3163952376dc1c1944f9d95f781) | 16271 | 10264 (+14 −0) `14.0 devel c717fc3` | 9120 (+11 −0) `5.055 devel 3bdc686` | 13112 (+16 −0) | 13384 (+1849 −0) `9a9813a48` | 15989 (+341 −0) `private build d72b3e26ad6a` | — |
| [2026-11-19 20:50](https://github.com/kurochan001/kirimasim-tests/actions/runs/44540686011) | [`68ce2bc`](https://github.com/kurochan001/kirimasim-tests/commit/68ce2bc2a458f118cae0e4e65f1e042c3b90aa6e) | 16244 | 10250 (+1466 −1) `14.0 devel 6550412` | 9109 (+830 −0) `5.055 devel 464643f` | 13096 (+1886 −0) `bd81035d9` | — | 15648 (+2361 −12) `private build 0b90acaa7ed6` | — |

## Files

- `history.json`: one entry per run, with the counts of each simulator by status and by chapter, and the tests whose result changed.
- `latest/<simulator>.json`: the result of every test in the latest run of each simulator, which the next run is compared with.
- `latest/previous/<simulator>.json`: the run before the latest one, which a rerun of the latest run is compared with.
- `charts/*.svg`: the charts above.
