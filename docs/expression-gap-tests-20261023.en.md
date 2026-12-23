<a id="式のレビューで不足していた観測へのテスト追加2026-10-23"></a>

# Adding tests for observations missing from the expression review (2026-10-23)

[English](expression-gap-tests-20261023.en.md) / [日本語](expression-gap-tests-20261023.md)

> The counts, percentages and hold states in this document are those at the time of each piece of work.
> For the current values, see the [generated summary](behavior-coverage-summary.en.md); for the approval history of the denominator and the interpretations,
> see the [results of the requirement extraction](requirement-extraction.en.md).

[Original review and M18–M22](existing-test-matching-expressions-20261023.en.md) / [Current coverage](behavior-coverage-summary.en.md)

This document records the state just after 11 tests were added: 762 tests and 672 requirement rows. For what followed, see [Control statement and loop matching results](existing-test-matching-control-flow-20261023.en.md).

<a id="追加した内容"></a>

## Additions

Added 11 tests with expected outputs derived from the standard where the review found insufficient discriminatory power. Existing test stimuli and expected values are unchanged.

- M18: inputs whose values change if precedence or associativity is wrong. [test_precedence_distinguishing_values.sv](../tests/ch11/test_precedence_distinguishing_values.sv) compares logical, unary/addition, comparison/bitwise, arithmetic, conditional, and implication/equivalence expressions with differently parenthesized versions. For example, `1 || 0 && 0` is 1, and `(1 || 0) && 0` is 0.
- M19: the width of the expression itself, not hidden by the value after an assignment. [test_self_determined_operator_widths.sv](../tests/ch11/test_self_determined_operator_widths.sv) checks 10 binary and 3 unary operations with $bits, distinguishing addition inside concatenations from addition in 64bit context. [test_logical_reduction_expression_widths.sv](../tests/ch11/test_logical_reduction_expression_widths.sv) uses inputs whose truth value changes if the operands are incorrectly narrowed to the 1bit result width.
- M19: width exceptions for shifts, exponentiation, concatenation, conditionals, and comparisons. [test_shift_power_self_determined_count.sv](../tests/ch11/test_shift_power_self_determined_count.sv) distinguishes a 4bit left operand, a 64bit right operand, and signed negative exponents and shift amounts. [test_concat_replication_conditional_widths.sv](../tests/ch11/test_concat_replication_conditional_widths.sv) checks concatenation/replication widths, self-determined items, condition/branch widths, and unsigned selections from signed source values. [test_comparison_operand_context_width.sv](../tests/ch11/test_comparison_operand_context_width.sv) distinguishes the common comparison width, the 1bit result, and the rule that the enclosing 64bit assignment context does not propagate into comparison operands.
- M20: actual forms and signs of values returned by $signed / $unsigned. [test_signed_system_cast_shape_and_value.sv](../tests/ch11/test_signed_system_cast_shape_and_value.sv) separately observes the 8bit and 65bit widths, the single packed dimension and range, the bit sequence, signedness, and extension.
- M21: Intermediate context created by an actual size cast. [test_size_cast_intermediate_context.sv](../tests/ch6/test_size_cast_intermediate_context.sv) checks that the sum of identical 8bit operands is 0100 in a 16bit context, but 0000 with an intermediate 8bit cast. Checks also include truncation, extension, signedness preservation and packed ranges.
- M22: shortreal promotion and the condition-operand exception. [test_shortreal_result_and_condition_types.sv](../tests/ch11/test_shortreal_result_and_condition_types.sv) distinguishes 32bit for shortreal from 64bit for real. Where shortreal is used only as a condition, the branches are 4bit, so a wrong promotion to 32bit shortreal is detected.
- M22: suppression of side effects and runtime errors through short-circuiting. [test_short_circuit_suppresses_fatal_operand.sv](../tests/ch11/test_short_circuit_suppresses_fatal_operand.sv) places a function that increments a counter and executes $fatal when evaluated in &&, ||, -\>, and unselected conditional branches. The expected result is that the simulation continues to the end and prints a call count of 0.
- M22: real 1bit results independent of shortreal support. [test_real_boolean_results_without_shortreal.sv](../tests/ch11/test_real_boolean_results_without_shortreal.sv) checks the widths and values of logical, relational and inside expressions on real operands.

This adds observations that were missing for M18–M22; it does not mean that tests for every feature of the standard have been added. It is not treated as covering all operators and combinations of the precedence table, or all remaining compound requirements.

<a id="規格との対応と割合"></a>

## Standard mappings and percentages

Added 34 mapping rationales. The 12,319 requirement definitions and the identifier of the denominator were not changed.

- All tests: 3,912 → 3,923.
- Tests with at least one registered requirement mapping: 751 → 762. 3,161 tests remain unregistered.
- Mapped requirements: 643 → 672 rows (29 added).
- Execution-verified requirements: 577 → 606 rows (29 added).
- Provisional requirement coverage (test design): from 5.22% to 5.45% (672/12,319).
- Provisional verified-execution rate: from 4.68% to **4.92% (606/12,319)**.
- Confirmed values: both design and execution are still undetermined. Denominator approval, deduplication, and pending interpretations remain outstanding.

Of the 29 newly mapped rows, 28 have recorded passing results; the one row for shortreal has a design mapping only. The one row for the 1-bit results of real, which had only a design mapping before, is now also confirmed by execution of the newly separated test, bringing the total increase in rows with verified execution to 29. The registered test count does not mean that every observation and requirement in each file has been reviewed. Comparison against the standard was performed by AI, not independently verified by a human.

<a id="実行結果とシミュレータ差"></a>

## Execution results and simulator differences

Ran the 11 updated tests with the pinned versions Icarus 13.0 and Verilator 5.052. Verilator was checked with both initial seeds, 1 and 73.

- Icarus 13.0: 6 tests passed; 5 were known mismatches that could not compile.
- Verilator 5.052: with both seeds, 10 succeeded and 1 was a known mismatch.
- At least one of the two succeeded: 10 tests. The one shortreal test differs on both tools; its expected values, derived from the standard, are kept.

In Icarus, the compiler stops at an array query on a cast expression, and the short-circuit test executes the $fatal of a function that is not selected. A temporary control case without the query was confirmed to compile. For the expression width of shortreal, Icarus uses 1bit and Verilator uses 64bit; neither is registered as an oracle. These differences have been added to the [records of simulator differences](simulator-differences.md#cases-added-after-the-2026-10-23-expression-review).

The results, with the SHA-256 of the inputs at the time of the run, the runner hash, the versions and the seeds, are saved in the following files.

- [expression-gaps-20261023-icarus13.json](../coverage/results/expression-gaps-20261023-icarus13.json)
- [expression-gaps-20261023-verilator-seed1.json](../coverage/results/expression-gaps-20261023-verilator-seed1.json)
- [expression-gaps-20261023-verilator-seed73.json](../coverage/results/expression-gaps-20261023-verilator-seed73.json)

Partial runs were neither combined with nor used to overwrite the earlier full results for all 3,912 tests. Only measured pass results matching the current inputs count as success; known results and compilation failures are not converted to successes.

<a id="判別力と管理ファイルの検査"></a>

## Checks of discriminatory power and management files

19 kinds of wrong behavior were injected into temporary files. It was confirmed that the changed code compiles and that every comparison with the original expected result then fails.

- Incorrect precedence/associativity: 9 types.
- 7 fault types: removing self-determined boundaries, narrowing logical operands / shift amounts / conditions, incorrectly signing shift results, leaking context into concatenation items, and leaking enclosing context into comparisons.
- Widening a system cast, widening a size cast’s intermediate result, and forcing evaluation of a short-circuited branch: 3 kinds.

The first 16 kinds were checked with Icarus 13.0, and the remaining 3 kinds with Verilator 5.052. The temporary variants were not added to the regular tests, and neither the original tests nor the expected output were changed. This checks discrimination against representative faults; it does not guarantee detection of every incorrect implementation.

Checks covered 74 tests of the management tools, standard-document hashes, consistency of inputs/mapping rationales/execution evidence, and consistency of the catalog/statistics/depth/generated files/metadata. Retain existing requirement definitions, mapping evidence, set evidence, pending assessments, and previously uncommitted changes.
