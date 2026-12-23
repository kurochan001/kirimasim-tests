<a id="既存テストの要求照合配列メソッド2026-10-23"></a>

# Existing-test requirement mapping: array methods (2026-10-23)

[English](existing-test-matching-array-methods-20261023.en.md) / [日本語](existing-test-matching-array-methods-20261023.md)

> The counts, percentages and hold states in this document are those at the time of each piece of work.
> For the current values, see the [generated summary](behavior-coverage-summary.en.md); for the approval history of the denominator and the interpretations,
> see the [results of the requirement extraction](requirement-extraction.en.md).

[Current coverage](behavior-coverage-summary.en.md) / [Matching ledger of all tests](test-requirement-matching.en.md) / [Previous class mapping](existing-test-matching-classes-20261023.en.md)

<a id="今回の進捗"></a>

## Progress in this round

Compared 7.12 and 7.12.1–7.12.5 in the supplied IEEE 1800-2023 against the complete stimulus and expected output of the existing tests. Covered search, representative elements, reduction, ordering, iterator indices, and map for fixed arrays, dynamic arrays, and queues. Key selection in arrays of structures and observations on actual queues were checked as well.

- Tests with a registered mapping: 858 → 893 (added 35 of 3,923 total tests).
- Mapped requirements: 725 → 746 rows (21 added). Added 119 pieces of mapping evidence.
- Execution-verified requirements: 651 → 672 rows (21 added).
- Provisional requirement coverage (test design): 6.06% (746/12,319).
- Provisional verified-execution rate: **5.45% (672/12,319)**.
- Confirmed values: both design and execution are still undetermined. Denominator approval, deduplication, and resolution of pending interpretations remain.
- Tests without even one registered mapping: 3,030. Mappings based on verification content for every case remain incomplete.

Registered-test counts mean tests with at least one observation mapped to a requirement; they do not count files whose complete observations/requirements are fully reviewed. AI performed the review; it is not independently verified by a person.

Test inputs, expected values, citations, runners, and requirement definitions are unchanged. Preserved requirement definitions for all 12,319 rows, existing mapping evidence / set evidence / assessment records, and previously uncommitted changes.

<a id="採用した観測と集合証拠"></a>

## Accepted observations and set-level evidence

[test_array_find.sv](../tests/ch7/test_array_find.sv) sorts the result of find and checks every element of 25/25/30/40. The comparison includes multiplicity and does not put the unspecified search order into the expected values. For first/last, used observations returning 25 and 40 under the same predicate. find_last, which only selects the same value 20 among several candidates, is on hold, because an implementation that wrongly returns the first one would not be detected.

[test_array_unique_methods.sv](../tests/ch7/test_array_unique_methods.sv) sorts unique results and checks every representative value. unique_index sorts the original values selected by the returned indices and compares them against 10/20/30/40. Neither the index that represents a duplicated value nor the order of the result is fixed.

For reductions, ordinary element values were combined with a non-identity conversion through with. The doubled sum 30 and the sum of squares 55 in [test_array_reduction_with_clause.sv](../tests/ch7/test_array_reduction_with_clause.sv), and the 24 of `product with (item+1)` in [test_comb_queue_with_clause.sv](../tests/ch7/test_comb_queue_with_clause.sv), tell them apart from implementations that ignore with or use it only as a Boolean filter on the original values. [test_array_reduction_and_or_xor_with.sv](../tests/ch7/test_array_reduction_and_or_xor_with.sv) directly contrasts ordinary 0/3/0 and projected 8/7/5 values for and/or/xor.

Set-level evidence was added for the following 8 requirements, 32 rows in total. Groups use AND inside and OR between them, and all members have to succeed in the same run.

- LOCATOR-EMPTY: no-match of non-empty array and unique of empty array.
- LOCATOR-UNPACKED: 3 container types—fixed unpacked array, dynamic array, and queue.
- MAXIMUM: observes size1 even with duplicate maxima, and returns original value -10 using square as the key.
- SUM / PRODUCT / AND / OR / XOR-REDUCE: observations with with omitted and with a non-identity projection.

These set conditions are met in the same run as the saved `verilator.json`. Corresponding known results on Icarus are not counted as successes. All 21 new rows have usable recorded pass results and were added to verified execution too.

Simulators were not rerun. Because the inputs are unchanged, checked the saved Icarus 13.0 / Verilator 5.052 execution results for all 3,912 tests against the current input hashes. Also retain partial runs for subsequent additions/citation changes; do not treat them as a batch rerun of all 3,923 tests. Partial successes from separate runs are not combined into set evidence.

<a id="m36未規定のlocator結果順を固定するoracle"></a>

## M36: an oracle that fixes the unspecified order of locator results

[test_array_method_index_argument.sv](../tests/ch7/test_array_method_index_argument.sv) stimulates renaming of iterator/index and avoiding a collision with an index member of a structure. However, the find values 20/40, the find_index indices 2/4 and the record values 10/20 are printed in the order returned, without sorting, and the expected output fixes that order.

Locator search order is unspecified in 7.12.1. Reversed results can also conform, so this whole-file oracle remains pending. The stimulus for the rename is useful, but no mapping was added from this result. Oracle corrections such as order normalization and reruns after input changes remain outstanding.

<a id="m37size先頭値だけでは内容や位置を確認できない"></a>

## M37: size and the first value alone do not verify contents or positions

There are several tests that only check the size of unique/unique_index. Same-size results with duplicates, omissions, or incorrect representative indices can pass, so adopted another test checking all representative values. Checking only find's result count does not verify the complete returned matching multiset.

[test_array_min.sv](../tests/ch7/test_array_min.sv) and [test_array_max.sv](../tests/ch7/test_array_max.sv) contain ties with all elements equal to 7, but check only size \> 0 and that the first element is 7. The check for size == 1 uses another array, in which the extreme value is not duplicated. This cannot detect an incorrect implementation returning every tied value.

MAXIMUM uses a set: size 1 for the duplicated maximum 8 in a separate test, plus the projection. The same tie condition in MINIMUM remains pending due to insufficient observations in the checked scope. find_last also returns the same value 20 and so does not differ from first; another observation with different candidate values was used.

<a id="m38ソートの両端と相関したkeyだけを見る"></a>

## M38: observing only keys correlated with the two ends of the sort

Checking only endpoints after sort/rsort cannot detect incorrect middle ordering or lost elements. Tests check every position for ordinary scalars, but evidence checking every position with with-keys is insufficient.

The square-key sort in [test_comb_queue_with_clause.sv](../tests/ch7/test_comb_queue_with_clause.sv) checks only the first 3 keys' order. Because the final 2 elements are not displayed on success, even an exact expected-output match cannot fill that observation gap. [test_struct_array_sort.sv](../tests/ch7/test_struct_array_sort.sv) also checks only the two endpoints; moreover, value = id*10, so confusing id and value leaves the ranking unchanged.

Checking every ordinary-sort position in another file does not verify the unobserved middle positions of projection sorting. The SORT/RSORT rows as a whole were not added to the coverage this time.

<a id="m39代入先の型rangeはメソッド結果そのものではない"></a>

## M39: destination types/ranges are not the method result itself

`$bits(big[2])` in [test_array_map_method.sv](../tests/ch7/test_array_map_method.sv) measures the explicitly declared destination of type bit. This does not directly measure map's self-determined element type. The fixed array g[2:4], too, shows the range of the assignment target; a different range of the returned array can be hidden by the assignment.

[test_map_result_to_same_array.sv](../tests/ch7/test_map_result_to_same_array.sv) checks values, size, and unchanged source arrays, but does not satisfy the combined conditions for non-0/reversed ranges, associative key sets, and differing element types. Left MAP-SHAPE / MAP-SELF-DETERMINED-TYPE pending.

For reductions too, an 8bit or int destination alone does not verify the reduction expression's own type/width. What is needed is a case that observes the difference in overflow between widening each element with a cast inside with and only using a wider destination. RESULT-TYPE / REDUCTION-SIGNATURE / WITH-RESULT-WIDTH were not added in this update.

<a id="m40shuffleの不変条件と正常系規格違反を含む複合行"></a>

## M40: shuffle invariants and compound rows combining positive/standard-violation behavior

sum/product/size alone cannot detect a different multiset with the same aggregates. Sorting and comparing every element is useful verification, but shuffle permits the original ordering as a valid permutation, so one call must not be required to change the order.

The current SHUFFLE / REVERSE requirement rows combine normal sorting with “compile error when with is specified.” Even positive tests checking every position do not observe rejection of prohibited forms, so kept these entire composite rows pending. Requirement definitions were not weakened to increase percentages.

<a id="m41未使用宣言filterと同じ結果になるprojectionxを見逃す判定"></a>

## M41: unused declarations, projections indistinguishable from filters, and checks that miss X

Dedicated sum/product/and/or/xor tests only declare empty arr4 and do not call those methods. Accepted ordinary-value and singleton results without claiming empty-array verification. The xor_result of [test_array_method_corner.sv](../tests/ch7/test_array_method_corner.sv) is neither checked nor displayed after the assignment.

`sum with (item>2?item:0)` in [test_array_method_sum.sv](../tests/ch7/test_array_method_sum.sv) also gives 12 if it is treated as a Boolean filter that sums only the original values with item\>2. Use separate doubling/squaring evidence to distinguish projections from filters.

For a result of type logic, [test_array_and_or_xor.sv](../tests/ch7/test_array_and_or_xor.sv) detects failure only with `if (result != expected)` and does not display the value. If an incorrect implementation returns X, the comparison is also X and the `if` is not taken, so execution can reach PASS. This file was not used for the mappings of this round.

<a id="m42iteratorの値名前scope次元戻り値型を区別する"></a>

## M42: distinguish the iterator's value, name scope, dimension and return type

The observation that `sum with (item.index)` returns 10, the sum of the indices 0..4, and not 15, the sum of the element values 1..5, was registered under INDEX-QUERY. This does not verify dimension 2 or higher, explicit dimension arguments, or associative index types. first/last on ordinary 0-based arrays are not equated with associative first()/last() or reversed-range boundaries.

Using default items and explicit iterators does not establish scope boundaries against same-named outer variables or attribute forms. Even with a file name like array_predicates, a test that uses only size/new/delete and queue push/pop was not taken as evidence for evaluation of a with expression.

<a id="m43withなしiterator指定の診断oracle"></a>

## M43: diagnostic oracle for an explicit iterator without with

`q.sum(v)` in [test_illegal_iterator_argument_without_with.sv](../tests/ch7/test_illegal_iterator_argument_without_with.sv) is stimulus containing a standard violation: an explicit iterator without with. However, the expected stderr regular expression contains only the file name and line number, so it can match even if the array method or the iterator syntax itself is unsupported. Diagnostics identifying the relevant semantic constraint and execution on supporting environments remain outstanding; no error-requirement mapping was registered.

<a id="記録と検査"></a>

## Records and checks

Appended 87 hold decisions across 39 files to [Assessment ledger](../coverage/test-matching-reviews.json). The ledger now holds 354 decisions for 272 tests, covering partial observations, compound requirements and oracle problems. These are neither counts of fully reviewed tests nor additions to coverage.

Compared against the initial snapshot to verify preservation of all requirement definitions and previous mappings, set evidence, and assessment records. All 74 management-tool unit tests and consistency checks for text sources, coverage, matching, catalogs, statistics, depth, and generators succeeded. Metadata has 0 new issues and 378 known issues. `git diff --check` also succeeded.
