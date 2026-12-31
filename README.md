# Nightly results of kirimasim-tests

[English](README.md) / [日本語](README.ja.md)

The [nightly workflow](https://github.com/kurochan001/kirimasim-tests/actions/workflows/nightly.yml) of [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) writes this branch. Each night it runs the simulation tests on `main` with each simulator, adds the results to `history.json` and draws the charts below. The suite total includes formal-only tests. Each simulator row counts simulation tests. Local runs can also be imported and are marked `local`. A test matches when its output and specified checks agree with the expected result, or an illegal design is rejected with the required diagnostic; see the suite's README for what each status means.

Latest run: 2026-12-31 04:53 UTC, suite commit [`eea292d`](https://github.com/kurochan001/kirimasim-tests/commit/eea292de2aa6fb107127ade39b060a96949d2185), 23223 tests, [workflow run](https://github.com/kurochan001/kirimasim-tests/actions/runs/52870893562).

## Latest results per simulator

Each row and chapter-table column uses that simulator's most recent recorded run. Dates, suite commits and test counts can differ; older results retain their own dates and are not treated as part of the latest run.

A green workflow does not mean every test passed: [why Differ can remain](https://github.com/kurochan001/kirimasim-tests/blob/eea292de2aa6fb107127ade39b060a96949d2185/docs/faq.en.md#q11-why-can-nightly-be-green-with-differ-results). Read [status meanings and per-test evidence](https://github.com/kurochan001/kirimasim-tests/blob/eea292de2aa6fb107127ade39b060a96949d2185/docs/faq.en.md#q9-what-do-match-differ-known-difference-and-unsupported-mean) before comparing totals.

| Simulator | Version | Run (UTC) | Suite | Source | Match | Differ | Known differences | Unsupported |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| Icarus Verilog | Icarus Verilog version 14.0 (devel) (s20260301-1878-g3d9bdcc7) | 2026-12-31 04:53 | [`eea292d`](https://github.com/kurochan001/kirimasim-tests/commit/eea292de2aa6fb107127ade39b060a96949d2185) | nightly | 13103 (57.1%) | 14 | 9834 | 0 |
| Verilator | Verilator 5.055 devel rev v5.054-727-g9921a88d | 2026-12-31 04:53 | [`eea292d`](https://github.com/kurochan001/kirimasim-tests/commit/eea292de2aa6fb107127ade39b060a96949d2185) | nightly | 11898 (51.8%) | 30 | 11023 | 0 |
| kirimasim | kirimasim 0.7.5 (commit 6a1240968549), built with GNU 13.3.0 | 2026-12-31 04:53 | [`eea292d`](https://github.com/kurochan001/kirimasim-tests/commit/eea292de2aa6fb107127ade39b060a96949d2185) | nightly | 22857 (99.6%) | 26 | 1 | 67 |
| Lyra | Lyra (commit caab7ab65e68) | 2026-12-31 04:53 | [`eea292d`](https://github.com/kurochan001/kirimasim-tests/commit/eea292de2aa6fb107127ade39b060a96949d2185) | nightly | 20162 (87.8%) | 1098 | 0 | 1691 |
| Xezim | xezim version 0.11.8 (commit d272f3605ac7) | 2026-12-31 04:53 | [`eea292d`](https://github.com/kurochan001/kirimasim-tests/commit/eea292de2aa6fb107127ade39b060a96949d2185) | nightly | 18550 (80.8%) | 4370 | 0 | 31 |

### Normative test match rate (separate from historical totals)

The denominator includes applicable core tests and the independent scalar/array VPI probes; unsupported normative tests remain applicable. Only explicitly designated interpretation probes and tool-specific N/A are excluded. Missing evidence withholds the rate. Historical Match above is unchanged. D/O are observations, not normative passes. See the [interpretation ledger](https://github.com/kurochan001/kirimasim-tests/blob/main/coverage/interpretation-splits.json).

| Simulator | Normative match | Normative differ / known / unsupported / missing | D / O / error / unsupported / missing | N/A |
| --- | ---: | --- | --- | ---: |
| Icarus Verilog | 13103/22951 (57.1%) | 14 / 9832 / 2 / 0 | 0 / 0 / 0 / 2 / 0 | 0 |
| Verilator | 11898/22950 (51.8%) | 32 / 11020 / 0 / 0 | 0 / 0 / 2 / 0 / 0 | 1 |
| kirimasim | 22859/22950 (99.6%) | 24 / 0 / 67 / 0 | 0 / 2 / 0 / 0 / 0 | 1 |
| Lyra | 20162/22950 (87.9%) | 1097 / 0 / 1691 / 0 | 0 / 0 / 0 / 2 / 0 | 1 |
| Xezim | 18550/22950 (80.8%) | 4370 / 0 / 30 / 0 | 0 / 0 / 2 / 0 / 0 | 1 |

D = diagram-oriented observation; O = actual-owner-oriented observation. Per-probe verdicts and fingerprints are in history.json and latest/*.json.

![Tests that match their expected results](charts/overview.svg?v=20261231T045318)

![Share of the tests that match](charts/rate.svg?v=20261231T045318)

## Changes in the latest run

Tests that match now but did not in the previous run of the same simulator, and tests that matched then but do not now. Tests added to the suite are counted in the table above.

### kirimasim

Newly match (7): `ch36/test_vpi_compatibility_1800v2017_mode`, `ch36/test_vpi_compatibility_1800v2023_mode`, `ch36/test_vpi_compatibility_mode_uses_null_handle_for_bound_mode`, `ch36/test_vpi_public_header_shares_one_recent_mode_with_callbacks`, `ch36/test_vpi_variable_arrays_1800v2005_mode`, `ch36/test_vpi_variable_arrays_1800v2009_mode`, `ch37/test_vpi_io_direction_undefined`

### Lyra

Newly match (2): `ch10/test_nonblocking_assignment_copies_class_handle`, `ch8/test_class_static_corner`

### Xezim

Newly match (68): `ch16/test_expect_statement`, `ch18/test_inline_constraint_this_super`, `ch21/test_file_binary_seek_counts_all_bytes_before_eof`, `ch21/test_file_seek_tell_rewind`, `ch21/test_format_unformatted_u_z_word_order`, `ch21/test_fscanf_unformatted_u_z`, `ch21/test_fseek_append_and_gap`, `ch21/test_sscanf_unknown_bits_return_eof`, `ch21/test_swrite_unpacked_byte_array_order`, `ch21/test_unformatted_u_z_in_display_and_scan_tasks`, `ch23/test_empty_named_connection_ignores_default`, `ch23/test_port_connection_blank_omitted_empty`, `ch23/test_wildcard_port_connection_defaults`, `ch23/test_wildcard_port_connection_once_any_position`, `ch23/test_wildcard_port_connection_package_import`, `ch5/test_string_literal_cast_justification`, `ch5/test_string_literal_to_unpacked_byte_array`, `ch8/test_param_class_specialization_identity_and_statics`, `ch9/test_process_resume_resensitizes_to_next_event`, `ch9/test_process_resume_waiting_resensitizes`, `gen/ch21/test_gen_pushback_end_back_read_byte`, `gen/ch21/test_gen_pushback_end_back_read_word`, `gen/ch21/test_gen_pushback_end_back_update_byte`, `gen/ch21/test_gen_pushback_end_back_update_word`, `gen/ch21/test_gen_pushback_end_high_read_byte`, `gen/ch21/test_gen_pushback_end_high_read_word`, `gen/ch21/test_gen_pushback_end_high_update_byte`, `gen/ch21/test_gen_pushback_end_high_update_word`, `gen/ch21/test_gen_pushback_end_low_read_byte`, `gen/ch21/test_gen_pushback_end_low_read_word`, `gen/ch21/test_gen_pushback_end_low_update_byte`, `gen/ch21/test_gen_pushback_end_low_update_word`, `gen/ch21/test_gen_pushback_end_mid_read_byte`, `gen/ch21/test_gen_pushback_end_mid_read_word`, `gen/ch21/test_gen_pushback_end_mid_update_byte`, `gen/ch21/test_gen_pushback_end_mid_update_word`, `gen/ch23/test_gen_cross_import_129_bit_known_explicit_none_qualified`, `gen/ch23/test_gen_cross_import_129_bit_x_explicit_none_zero`, `gen/ch23/test_gen_cross_import_129_bit_z_wild_none_named`, `gen/ch23/test_gen_cross_import_129_logic_known_wild_local_star`, `gen/ch23/test_gen_cross_import_129_logic_x_wild_none_star`, `gen/ch23/test_gen_cross_import_1_bit_known_wild_none_star`, `gen/ch23/test_gen_cross_import_1_bit_x_wild_local_qualified`, `gen/ch23/test_gen_cross_import_1_bit_z_explicit_none_qualified`, `gen/ch23/test_gen_cross_import_1_bit_z_wild_local_short`, `gen/ch23/test_gen_cross_import_1_logic_known_wild_local_short`, `gen/ch23/test_gen_cross_import_1_logic_x_wild_local_named`, `gen/ch23/test_gen_cross_import_1_logic_z_explicit_none_zero`, `gen/ch23/test_gen_cross_import_32_bit_known_wild_local_zero`, `gen/ch23/test_gen_cross_import_32_bit_x_wild_local_short`, `gen/ch23/test_gen_cross_import_32_bit_z_explicit_none_named`, `gen/ch23/test_gen_cross_import_32_logic_known_wild_local_qualified`, `gen/ch23/test_gen_cross_import_32_logic_x_wild_local_zero`, `gen/ch23/test_gen_cross_import_33_bit_known_explicit_none_zero`, `gen/ch23/test_gen_cross_import_33_bit_x_explicit_none_named`, `gen/ch23/test_gen_cross_import_33_bit_x_wild_local_star`, `gen/ch23/test_gen_cross_import_33_bit_z_wild_local_qualified`, `gen/ch23/test_gen_cross_import_33_logic_known_wild_local_named`, `gen/ch23/test_gen_cross_import_33_logic_x_wild_none_qualified`, `gen/ch23/test_gen_cross_import_33_logic_z_wild_none_qualified`, `gen/ch23/test_gen_cross_import_64_bit_x_explicit_none_qualified`, `gen/ch23/test_gen_cross_import_64_bit_z_wild_local_star`, `gen/ch23/test_gen_cross_import_64_logic_known_wild_none_zero`, `gen/ch23/test_gen_cross_import_64_logic_z_wild_local_named`, `gen/ch23/test_gen_cross_import_65_bit_known_wild_none_named`, `gen/ch23/test_gen_cross_import_65_bit_x_wild_none_qualified`, `gen/ch23/test_gen_cross_import_65_bit_z_wild_local_zero`, `gen/ch23/test_gen_cross_import_65_logic_known_explicit_none_named`

No longer match (1):

- `ch38/test_vpi_printf_reports_formatted_length_and_encoding_error`: differ — output differs: line 2 is 'printed count=20 log contains=0', expected 'printed count=20 log contains=1'

## By chapter

Cells show matching tests / recorded results, including known and unsupported in the denominator: [8/10 example](https://github.com/kurochan001/kirimasim-tests/blob/eea292de2aa6fb107127ade39b060a96949d2185/docs/faq.en.md#q12-what-percentage-does-by-chapter-show). This is [not requirement coverage](https://github.com/kurochan001/kirimasim-tests/blob/eea292de2aa6fb107127ade39b060a96949d2185/docs/faq.en.md#q15-is-the-nightly-match-rate-requirement-coverage).

![Matching tests by chapter](charts/chapters.svg?v=20261231T045318)

## Each simulator over time

![Icarus Verilog: results by status](charts/status-icarus.svg?v=20261231T045318)

![Verilator: results by status](charts/status-verilator.svg?v=20261231T045318)

![kirimasim: results by status](charts/status-kirimasim.svg?v=20261231T045318)

![Lyra: results by status](charts/status-lyra.svg?v=20261231T045318)

![Xezim: results by status](charts/status-xezim.svg?v=20261231T045318)

## Recent runs

Matching tests of each simulator, with the change since its previous run. The version is shown when it changed.

| Run (UTC) | Suite | Tests | Icarus Verilog | Verilator | kirimasim | Lyra | Xezim |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [2026-12-31 04:53](https://github.com/kurochan001/kirimasim-tests/actions/runs/52870893562) | [`eea292d`](https://github.com/kurochan001/kirimasim-tests/commit/eea292de2aa6fb107127ade39b060a96949d2185) | 23223 | 13103 | 11898 `5.055 devel 9921a88` | 22857 (+7 −0) `6a1240968` | 20162 (+2 −0) `caab7ab65` | 18550 (+68 −1) `d272f3605` |
| [2026-12-30 08:18](https://github.com/kurochan001/kirimasim-tests/actions/runs/52703142780) | [`eea292d`](https://github.com/kurochan001/kirimasim-tests/commit/eea292de2aa6fb107127ade39b060a96949d2185) | 23223 | 13103 | 11898 | 22850 (+1 −0) `117423ec1` | 20160 | 18483 (+273 −2) `51ef87363` |
| [2026-12-30 03:33](https://github.com/kurochan001/kirimasim-tests/actions/runs/52649079950) | [`677d252`](https://github.com/kurochan001/kirimasim-tests/commit/677d252b7543fcae87f3fc3c1c66d8e4e5317e22) | 23223 | 13103 (+15 −3) `14.0 devel 3d9bdcc` | 11898 | 22849 (+32 −0) `b6266ce0e` | 20160 (+276 −3) `388adebdc` | 18212 (+55 −0) `2e105fd85` |
| [2026-12-29 06:34](https://github.com/kurochan001/kirimasim-tests/actions/runs/52433672528) | [`6b21052`](https://github.com/kurochan001/kirimasim-tests/commit/6b2105298d294ccf01641e5559e5010bf74393ce) | 23221 | 13091 (+189 −0) `14.0 devel 3541ac2` | 11898 (+0 −3) `5.055 devel cc0cb5c` | 22817 (+32 −0) `47050bf60` | 19887 (+137 −0) `e5362eb42` | 18157 (+136 −1) `f82cf0c94` |
| [2026-12-28 02:37](https://github.com/kurochan001/kirimasim-tests/actions/runs/52184622333) | [`6b21052`](https://github.com/kurochan001/kirimasim-tests/commit/6b2105298d294ccf01641e5559e5010bf74393ce) | 23221 | 12902 (+9 −0) `14.0 devel 3fe0ded` | 11901 (+1 −0) `5.055 devel 9089007` | 22785 (+153 −1) `632a8c0b9` | 19750 (+5 −0) `5342dca17` | 18022 (+92 −5) `b05fda126` |
| [2026-12-27 04:54](https://github.com/kurochan001/kirimasim-tests/actions/runs/52020793986) | [`2f12e8b`](https://github.com/kurochan001/kirimasim-tests/commit/2f12e8bd15416783ac25ae18c9f8b7b130e83359) | 23221 | 12893 (+55 −0) `14.0 devel 54277f8` | 11900 `5.055 devel 11755de` | 22633 (+22 −0) `53a5c5595` | 19745 (+56 −170) `fffc3532c` | 17936 (+114 −6) `ab813bc5b` |
| [2026-12-26 00:50](https://github.com/kurochan001/kirimasim-tests/actions/runs/51864256984) | [`31fe0bc`](https://github.com/kurochan001/kirimasim-tests/commit/31fe0bc3b18c41d0e19584e9c422883a2a113008) | 23221 | 12838 (+4 −0) `14.0 devel 4bf876f` | 11900 (+25 −0) `5.055 devel fd909f1` | 22611 (+1100 −0) `da17b6457` | — | 17828 (+95 −12) `56caba9b0` |
| [2026-12-25 02:46](https://github.com/kurochan001/kirimasim-tests/actions/runs/51687361394) | [`92f5cbe`](https://github.com/kurochan001/kirimasim-tests/commit/92f5cbe67d182beb2082ef6a731f13f583663f43) | 23178 | 12834 | 11875 `5.055 devel bc9a266` | — | 19859 `96aa6f7a3` | 17745 (+95 −10) `98180a790` |
| [2026-12-24 04:16](https://github.com/kurochan001/kirimasim-tests/actions/runs/51466474227) | [`92f5cbe`](https://github.com/kurochan001/kirimasim-tests/commit/92f5cbe67d182beb2082ef6a731f13f583663f43) | 23178 | 12834 | 11875 `5.055 devel 1465346` | 21511 `ed5e3c2f1` | 19859 (+54 −2) `b88a068f1` | 17660 (+115 −0) `b83c3c190` |
| [2026-12-23 03:29](https://github.com/kurochan001/kirimasim-tests/actions/runs/51202196112) | [`bf2a0a8`](https://github.com/kurochan001/kirimasim-tests/commit/bf2a0a8b29bc5716eb5cb1daa8665bf04ccf9d94) | 23174 | 12834 (+0 −1) | 11875 (+2 −0) `5.055 devel f838e6b` | 21511 (+166 −0) `053feadaa` | 19807 (+43 −0) `bf6ca2bb3` | 17545 (+111 −3) `a3a3ff9e1` |
| [2026-12-22 05:13](https://github.com/kurochan001/kirimasim-tests/actions/runs/50946256561) | [`299a234`](https://github.com/kurochan001/kirimasim-tests/commit/299a23484ff38e824114ddc8169848fdd3af4910) | 23165 | 12835 (+8 −0) | 11873 (+23 −1) `5.055 devel d0b4a4a` | 21345 (+363 −0) `efc4dcdb1` | — | 17437 (+167 −2) `b82321cd0` |
| [2026-12-21 03:33](https://github.com/kurochan001/kirimasim-tests/actions/runs/50689184938) | [`ebb2dbe`](https://github.com/kurochan001/kirimasim-tests/commit/ebb2dbee850f549b911123d7347de44bf72eff00) | 23135 | 12827 (+9 −0) `14.0 devel eb2f75a` | 11851 `5.055 devel 5e643a0` | 20982 (+343 −72) `1e2a3d396` | 19764 (+1 −0) `f325bb716` | 17272 (+1 −0) `5b13f0493` |
| [2026-12-20 05:09](https://github.com/kurochan001/kirimasim-tests/actions/runs/50546960610) | [`dd3aacc`](https://github.com/kurochan001/kirimasim-tests/commit/dd3aacc4422e804890fc857e36fb9fa0ae990441) | 23135 | 12818 `14.0 devel d5d9b7f` | 11851 `5.055 devel 82c52b7` | 20711 (+1013 −0) `bbabd4ab5` | 19763 (+52 −2) `e6606db17` | 17271 (+1 −0) `50678682c` |
| [2026-12-19 00:19](https://github.com/kurochan001/kirimasim-tests/actions/runs/50405477718) | [`c4e6f66`](https://github.com/kurochan001/kirimasim-tests/commit/c4e6f66d788b3581bd983c11c731b50e777d5115) | 23135 | 12818 (+0 −1) `14.0 devel eace79c` | 11851 (+26 −0) `5.055 devel 3dd6e3d` | 19698 (+525 −0) `039052772` | — | 17270 (+60 −5) `0ea8aed6e` |
| [2026-12-18 04:30](https://github.com/kurochan001/kirimasim-tests/actions/runs/50177507455) | [`7330ad3`](https://github.com/kurochan001/kirimasim-tests/commit/7330ad3f353d5c266af02c16185d0e93f4a05fbe) | 23135 | 12819 (+6 −0) `14.0 devel 9ec699c` | 11825 (+1 −0) `5.055 devel e818d24` | 19174 `795504b5c` | 19713 (+1 −0) `269630710` | 17215 (+42 −0) `66e498c5a` |
| [2026-12-17 04:16](https://github.com/kurochan001/kirimasim-tests/actions/runs/49946259230) | [`08796c2`](https://github.com/kurochan001/kirimasim-tests/commit/08796c261b58eb07da795888e2aaa89492ab435b) | 23135 | 12813 (+82 −0) `14.0 devel bf28ba1` | 11824 (+4 −0) `5.055 devel 53dea66` | 19174 `00e538d1f` | 19712 `08247b1e8` | 17173 (+2 −72) `ee0dc470f` |
| [2026-12-16 11:11](https://github.com/kurochan001/kirimasim-tests/actions/runs/49758407983) | [`08796c2`](https://github.com/kurochan001/kirimasim-tests/commit/08796c261b58eb07da795888e2aaa89492ab435b) | 23135 | 12731 (+77 −4) `14.0 devel 4be3376` | 11820 (+8 −0) `5.055 devel 4d361d7` | 19174 (+33 −0) `dd31846ae` | — | 17243 (+310 −7) `5138a6c3f` |
| [2026-12-15 22:25](https://github.com/kurochan001/kirimasim-tests/actions/runs/49649750964) | [`a4bfa4a`](https://github.com/kurochan001/kirimasim-tests/commit/a4bfa4a9164fab3065cd6d406b4725b58adab9d2) | 23135 | 12658 | 11812 | 19141 (+53 −0) `32537a7f8` | 19712 (+17 −0) | 16940 (+1 −1) |
| [2026-12-15 21:48](https://github.com/kurochan001/kirimasim-tests/actions/runs/49646559313) | [`d7de4e4`](https://github.com/kurochan001/kirimasim-tests/commit/d7de4e44b8d3f11e33a2e8866ef47adac6e7c51e) | 23135 | 12658 (+83 −0) `14.0 devel 5cbbda7` | 11812 (+6 −0) `5.055 devel d5b8baa` | 19088 (+47 −0) `44f5b255a` | 19695 (+1 −0) | 16941 (+6 −1) |
| [2026-12-15 18:56](https://github.com/kurochan001/kirimasim-tests/actions/runs/49579811230) | [`1c8777e`](https://github.com/kurochan001/kirimasim-tests/commit/1c8777e35e68403d451d1b9c12545e5bee10cbad) | 23133 | 12575 `14.0 devel dd2c995` | 11806 `5.055 devel b692d26` | 19041 (+29 −0) `0bc884221` | 19694 | 16937 |
| [2026-12-15 17:59](https://github.com/kurochan001/kirimasim-tests/actions/runs/49566313446) | [`edd2ecc`](https://github.com/kurochan001/kirimasim-tests/commit/edd2ecc5cd16d0f5950498ef074b4684ea331622) | 23130 | 12575 (+21 −7) `14.0 devel 57dd3ce` | 11806 (+0 −1) `5.055 devel 1147d5a` | 19012 (+95 −2) `1980a56b8` | 19694 (+22 −0) `fb43c14f1` | 16937 (+158 −55) `8621a14fa` |
| [2026-12-14 12:32](https://github.com/kurochan001/kirimasim-tests/actions/runs/49246022098) | [`edd2ecc`](https://github.com/kurochan001/kirimasim-tests/commit/edd2ecc5cd16d0f5950498ef074b4684ea331622) | 23130 | 12561 `14.0 devel 6cfd0f6` | 11807 `5.055 devel 27b0a2d` | 18919 `5ddda7333` | 19672 (+2 −17) `63fb744d3` | 16834 `207f8d1f2` |
| [2026-12-13 09:53](https://github.com/kurochan001/kirimasim-tests/actions/runs/49084652752) | [`edd2ecc`](https://github.com/kurochan001/kirimasim-tests/commit/edd2ecc5cd16d0f5950498ef074b4684ea331622) | 23130 | 12561 (+67 −0) `14.0 devel da458dc` | 11807 (+8 −4) `5.055 devel 0207a71` | 18919 (+13 −0) `121dfc3f8` | 19687 | 16834 (+0 −1) |
| [2026-12-12 15:31](https://github.com/kurochan001/kirimasim-tests/actions/runs/48961672846) | [`d7299b0`](https://github.com/kurochan001/kirimasim-tests/commit/d7299b087cd634ea68c62b5ae4c32361c9a92b3c) | 23130 | 12494 (+2 −3) `14.0 devel 61b856f` | 11803 (+8 −0) `5.055 devel e8d4dfa` | 18906 (+1 −0) `29098508a` | 19687 (+28 −0) `010d52125` | 16835 `22a8ad2f6` |
| [2026-12-11 12:43](https://github.com/kurochan001/kirimasim-tests/actions/runs/48757303393) | [`875355f`](https://github.com/kurochan001/kirimasim-tests/commit/875355f57f2628651ff519d5206acc60fce98ff9) | 23130 | 12495 (+50 −0) `14.0 devel a784aa3` | 11795 (+2 −14) `5.055 devel d1a2eb2` | 18905 `da750929b` | 19659 (+103 −0) `e24a87f62` | — |
| [2026-12-10 10:51](https://github.com/kurochan001/kirimasim-tests/actions/runs/48503787624) | [`c1bfecc`](https://github.com/kurochan001/kirimasim-tests/commit/c1bfecce95a5f86a33f96e29dafc633d0670cded) | 23130 | 12445 (+93 −1) `14.0 devel 7a93fe4` | 11807 `5.055 devel a4fe542` | 18905 | 19556 (+46 −0) `2c25f65a3` | — |
| [2026-12-09 06:27](https://github.com/kurochan001/kirimasim-tests/actions/runs/48226255735) | [`c1bfecc`](https://github.com/kurochan001/kirimasim-tests/commit/c1bfecce95a5f86a33f96e29dafc633d0670cded) | 23130 | 12353 `14.0 devel 560a289` | 11807 `5.055 devel fe8c5b0` | 18905 `2fc029a53` | 19510 (+36 −0) `9e5402cb5` | — |
| [2026-12-08 09:12](https://github.com/kurochan001/kirimasim-tests/actions/runs/48002501368) | [`c1bfecc`](https://github.com/kurochan001/kirimasim-tests/commit/c1bfecce95a5f86a33f96e29dafc633d0670cded) | 23130 | 12353 (+1 −0) `14.0 devel ec8436c` | 11807 (+14 −9) `5.055 devel 822dc1e` | 18905 `6351c8286` | 19474 (+14 −0) `9f236c66d` | — |
| [2026-12-07 04:11](https://github.com/kurochan001/kirimasim-tests/actions/runs/47728073130) | [`6cbd8f1`](https://github.com/kurochan001/kirimasim-tests/commit/6cbd8f1df3f42b8a46321c580d03dabb4e863dfc) | 23130 | 12352 (+0 −1) `14.0 devel 226425a` | 11802 (+32 −0) `5.055 devel 9cc4d2c` | 18905 (+68 −0) `8c789ccfa` | 19460 `8970056a0` | — |
| [2026-12-06 04:56](https://github.com/kurochan001/kirimasim-tests/actions/runs/47590894789) | [`ee849e9`](https://github.com/kurochan001/kirimasim-tests/commit/ee849e95a46b92067f69ceb4cb50ba236d6d44ae) | 23130 | 12353 `14.0 devel 8e9401f` | 11770 (+32 −0) `5.055 devel af99c32` | 18837 (+76 −0) `1a5838e35` | 19460 (+28 −0) | — |

## Files

- `history.json`: one entry per run, with the counts of each simulator by status and by chapter, and the tests whose result changed.
- `latest/<simulator>.json`: the result of every test in the latest run of each simulator, which the next run is compared with.
- `latest/previous/<simulator>.json`: the run before the latest one, which a rerun of the latest run is compared with.
- `charts/*.svg`: the charts above.
