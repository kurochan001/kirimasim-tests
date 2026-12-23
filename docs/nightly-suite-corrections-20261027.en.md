<a id="nightlyのdifferから見つかったテスト側の問題の修正"></a>

# Fixes for test-side problems found in the Nightly differences

[English](nightly-suite-corrections-20261027.en.md) / [日本語](nightly-suite-corrections-20261027.md)

[Nightly run 40333187203](https://github.com/kurochan001/kirimasim-tests/actions/runs/40333187203) of 2026-10-26 classified 174 tests as Differ with suite `5fb3c45d` and kirimasim `5563871fcd96`. Of these, 27 tests with a mismatch in the diagnostic location and one positive packed-union test were compared with the standard, and these 28 tests were corrected. The corrections follow the user's instruction of 2026-10-27.

The base of the corrections is suite `9783d9fd`. The comparison of totals before and after uses this snapshot and excludes additions from concurrent requirement-mapping work.

Differ is the number of failing tests. This includes output differences, compile failures, acceptance of standard-violating code, and diagnostic/exit-code differences; it is not a count of independent bugs. This investigation does not establish correctness of all 174 tests.

<a id="設計自体を直した4本"></a>

## Four tests whose designs were corrected

|Test|Problems and corrections|Standard rationale|
| --- | --- | --- |
| `ch7/test_packed_struct_union_dimensions_and_rand_member` |The members of an ordinary `union packed` were 6 and 3 bits wide; both are now 6 bits wide. Where `matches` was used as a display argument, the test now displays a bit that is set by an `if` condition. The expected output `packed 12 12 5a9 56a` and `tag 1 rand 1 3` are unchanged|7.3.1, 12.6.2, and Annex A syntax|
| `ch20/test_illegal_bits_function_dynamic_return` |The syntax `function int[] f()` was rejected first, so the intended violation in `$bits(f())` was never reached. The dynamic array type now has a typedef, which makes the function declaration legal. The diagnostic has to be on the `$bits` line|20.6.2, syntax of the function return type|
| `ch33/test_illegal_config_design_is_config` |Nothing said which of several configs to select, so the selection of the top failed. The test now specifies `:top_module: cfgdc` and checks the violation of using a config as a cell of the design| 33.4.1.1 |
| `ch33/test_illegal_config_instance_inside_other_config` |Likewise specifies `:top_module: cfgio`. Checks the violation in which another config applies an instance rule inside the hierarchy it was given| 33.4.2 |

The existing `ch7/test_illegal_hard_packed_union_sizes` continues to check rejection of unequal member widths in a packed union. It was also included in the reruns as a control.

<a id="診断を検査する位置と内容"></a>

## Location and content of the checked diagnostics

Diagnostics for standard-violating code may identify the declaration or expanded body, as well as the use site causing the violation. The following 24 tests accept a related location, which they state explicitly. They also check that the content of the diagnostic shows the intended violation, which prevents a success through unsupported syntax or an unrelated error.

|Target|Test count|Accepted locations and contents|
| --- | ---: | --- |
| final deferred assertion | 1 |Writes in the Postponed region from an action call or a called task|
| `$inferred_clock` | 1 |The default actual argument, the place where the clock is used, or the assertion instance; diagnostic that the clock cannot be resolved|
|Negation and strong operators in recursive properties| 7 |The violating use site, or the recursive body at the expansion target. Diagnostic of a prohibited operation on a recursive property|
|Legality after expansion of a property actual argument| 1 |The instance or expansion target. Diagnostic that a property expression cannot be used as a sequence|
|Local output of a sequence| 1 |Formal argument, sequence body, or instance. Diagnostic identifying an unassigned value|
|PLA memory-index direction| 1 |The memory declaration or system-task call. Diagnostics identifying the ascending-order requirement|
|ANSI / non-ANSI port re-declaration| 4 |The original port declaration or re-declaration. Diagnostic of the duplicate declaration|
|Number and type of modport prototypes| 2 |The prototype or the corresponding function declaration; mismatch in the number or types of arguments|
|package import conflict| 3 |The violating declaration/import, or the earlier reference importing the name. Import-conflict diagnostics|
|Missing `endtable` in UDP| 1 |The next `endprimitive`, or the end of the preceding table. The latter is restricted to diagnostics requiring `endtable`|
|fork-join / join_any in a function| 2 |`fork`, or the closing `join` / `join_any`. Diagnostic that time control is prohibited|
|Total| **24** ||

The remaining 3 tests that violate the standard are the one function-declaration test and the 2 config-selection tests of the preceding section. Metadata checks now also permit declared configs as `:top_module:`, while still rejecting nonexistent names. No change was made that would accept an error in config selection as the diagnostic of the intended violation.

Some regexes also check English concept words to connect locations with relevant error content. They are not tied to the full diagnostic text of a particular tool, but a synonymous diagnostic of another tool also has to be compared with the standard before it is added.

<a id="誤ったoracle認定の訂正"></a>

## Correcting erroneous oracle certification

For the 8 tests of recursive properties and similar, the one local-output test and the 2 modport-prototype tests, `:oracle:` listed Icarus 13.0, although a comment in the test says that it does not support the feature. Raw diagnostics showed that unsupported-syntax errors and their cascading errors had matched the location-only check. `iverilog@13.0` was withdrawn from 11 tests in total; `spec` was retained.

Thus, the initial machine-generated count stating that “83 of 174 tests succeeded with Icarus or Verilator” also includes false positives. These 83 tests are not treated as a number independently verified against the standard.

26 requirement mappings and 6 deferred decisions were rechecked, and input hashes, diagnostic rationales and review records were updated. Baseline hashes for 8 composite-evidence entries were also updated with reasons. No requirements were removed; pass conditions and group membership are unchanged.

Recalculation retained the 12,319-requirement denominator and 10,209 design mappings, while confirmed execution went from 5,639 to **5,634 requirements (45.734232%)**, because revoked approvals and successes with old inputs are not used as evidence for the current tests.

<a id="mainへの統合後の集計"></a>

## Totals after integration into main

Integration into main `6094cbaf` preserved 148 tests and requirement mappings added in parallel. No file overlaps with the tests corrected here. After integration: 7,292 tests in total, a denominator of 12,319 requirements, and 10,434 design mappings. Confirmed execution on main was 5,727 before the corrections and is **5,722 (46.448575%)** after them.

The content of the requirement, the set of corresponding tests, and the membership of the composite evidence are unchanged from main. Updated baselines comprise 8 entries bound to diagnostics/input hashes and their update reasons. All 116 results of the 4 reruns below also match the input and runner hashes after the merge.

<a id="検証結果と残る差分"></a>

## Verification results and remaining differences

Reran a total of 29 tests: the 28 corrected tests and one existing negative test of packed unions.

|Execution environment|Result|Evidence|
| --- | --- | --- |
| Icarus Verilog 13.0 | 9 pass, 20 known, 0 fail | [JSON](../coverage/results/nightly-suite-corrections-20261027-icarus13.json) |
| Verilator 5.052, seed 1 | 8 pass, 21 known, 0 fail | [JSON](../coverage/results/nightly-suite-corrections-20261027-verilator-seed1.json) |
| Verilator 5.052, seed 73 | 8 pass, 21 known, 0 fail | [JSON](../coverage/results/nightly-suite-corrections-20261027-verilator-seed73.json) |
|Local kirimasim `a2aa75737147`| 27 pass, 1 unsupported, 1 fail | [JSON](../coverage/results/nightly-suite-corrections-20261027-kirimasim.json) |

The 27 successful kirimasim tests include 26 of the corrected tests and the one existing negative test. After unrelated compilation errors were removed, the positive packed union test reports the tagged union itself as unsupported. The `$bits` negative test, corrected to use the return type specified by the standard, is still accepted by kirimasim, Icarus, and Verilator, leaving the intended violation undetected. Tests were not weakened to obtain success.

This local kirimasim is a different commit from Nightly. How far the 174 decreases will be seen when the next Nightly has run under the same conditions. A success of kirimasim on standard-violating code is not accepted as an oracle of a pinned version, so the 27 passes above are not simply added to the verified-execution rate.

After that, main `f0799b3c04d4` of kirimasim was built, the missing detection for `$bits` was confirmed with an independent minimal example that uses a legal function declaration, and a bug was filed as [Issue #53](https://github.com/kurochan001/kirimasim/issues/53). Separate issues from the same Nightly investigation, confirmed against the standard and minimal examples, are recorded separately in [break in foreach #52](https://github.com/kurochan001/kirimasim/issues/52), [precedence of the conditional operator and logical implication #54](https://github.com/kurochan001/kirimasim/issues/54), [empty named port connection #55](https://github.com/kurochan001/kirimasim/issues/55), [extension of unsized X/Z literals #56](https://github.com/kurochan001/kirimasim/issues/56), and [scanning by atoreal #57](https://github.com/kurochan001/kirimasim/issues/57). All have the label `bug` and contain no text copied from the standard and no code from other projects.

The [diagnostic fixtures](../tools/fixtures/nightly_diagnostics_20261027.json) and the [6 regression checks](../tools/test_nightly_diagnostics.py) contain diagnostics that were confirmed, unsupported-feature errors of the pinned tools, and synthetic unrelated or unsupported errors. Only the example of a correct diagnostic for `$bits` is synthetic and marked as such; it does not come from a run of a solver or simulator.

```sh
python3 -m unittest discover -s tools -p 'test_nightly_diagnostics.py'
python3 tools/suite_stats.py --check
python3 tools/suite_catalog.py --check
python3 tools/coverage_depth.py --check --minimum-tests 2
python3 tools/behavior_coverage.py --check --require-source-reviewed
python3 tools/requirement_matching.py --check
```

All 205 existing unit tests and 6 additional regression checks passed. The consistency checks of the README totals, generated tests, catalog, tests per clause, metadata, behavioral coverage and requirement mapping also succeeded. Formal evidence for the base 40 models and 111 added cases still matches current sources; solvers were not rerun.
