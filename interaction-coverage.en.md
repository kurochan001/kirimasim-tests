<a id="機能間クロスの計画と実行確認"></a>

# Plan and execution of cross‐functionality verification.

[English](interaction-coverage.en.md) / [日本語](interaction-coverage.md)

This report is only for registered finite models. The coverage of the requirements and the combination of all languages is not the same. The coverage on the plan and the confirmation of the pass based on the execution result are divided. The existing test is not reduced. A reduction in selected case count is not a measured reduction in runtime.

For the source, use, and limits of application, see [Import procedure](https://github.com/kurochan001/kirimasim-tests/blob/bf2a0a8b29bc5716eb5cb1daa8665bf04ccf9d94/docs/interaction-verification.en.md).

See [a 4-row example](https://github.com/kurochan001/kirimasim-tests/blob/bf2a0a8b29bc5716eb5cb1daa8665bf04ccf9d94/docs/faq.en.md#q28-why-not-simply-cross-every-feature) for what 100% of 2-factor coverage establishes, and [passing-execution satisfaction](https://github.com/kurochan001/kirimasim-tests/blob/bf2a0a8b29bc5716eb5cb1daa8665bf04ccf9d94/docs/faq.en.md#q29-can-a-complete-plan-still-have-unsupported-or-failing-execution) for the difference between the plan and actual PASS.

## scheduling_visibility / model 1

- The number of combinations satisfying the constraint is 325.
- Existing and new tests available: 325.
- Selected cases for focused execution: 51.
- Mandatory cases retained individually: 0.
- Planned 2-factor coverage: 126/126.
- Planned 3-factor coverage: 51/51.

Observe the existing 8-bit writes at specified times and event regions from the writing process, a separate waiting process, strobe and monitor. Keep the existing generated tests and expected values unchanged.

- writer: blocking, nba, nbadelay, assign, force。
- reader: same, wait, strobe, monitor。
- home: initial, always, task, function, fork, interface, generate。
- delay: nodelay, delay0, delay1。

Constraints: The existing scheduling.allowed is followed, and the combinations with uncertain observation results and the delayed NBA within the function are excluded. Do not exclude cases because a simulator lacks support

## nba_capture / model 1

- The number of combinations satisfying the constraint is 432.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 3.
- Planned 2-factor coverage: 162/162.
- Planned 3-factor coverage: 44/44.

Use outputs immediately after assignment, after stimulus changes, at time 1 and at completion to check value and target capture, preservation of adjacent elements, ordering between the Active and NBA regions, and updates after an automatic task returns.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- value: known, x, z。
- storage: scalar, array。
- direction: none, ascending, descending。
- home: initial, task。
- timing: immediate, delayed。

Constraints: The direction of the addition of the scale is not appropriate. In the array, we choose ascending or descending order.

## expression_context / model 1

- The number of combinations satisfying the constraint is 588.
- Existing and new tests available: 51.
- Selected cases for focused execution: 51.
- Mandatory cases retained individually: 3.
- Planned 2-factor coverage: 143/143.
- Planned 3-factor coverage: 63/63.

Check addition, subtraction and multiplication with 4 input sets. Combine sign/zero extension before the operation, destination-driven width propagation, carry and final truncation.

- width: 1, 32, 33, 64, 65, 129。
- rhs_width: narrow, same, wide。
- result_width: narrow, same, wide。
- sign_a: unsigned, signed。
- sign_b: unsigned, signed。
- operator: add, sub, mul。

Constraints: The narrow for width 1 is excluded because the width is 0. The difference in width is 1 bits.

## packed_part_select / model 1

- The number of combinations satisfying the constraint is 744.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 3.
- Planned 2-factor coverage: 162/162.
- Planned 3-factor coverage: 48/48.

Display the whole vector and selected range before and after writing a part-select to check index direction, selection direction, X/Z conversion and preservation of unselected bits.

- width: 1, 32, 33, 64, 65, 129。
- direction: ascending, descending。
- select: plus, minus。
- span: single, half。
- position: low, high, interior。
- state: bit, logic。
- value: known, x, z。

Constraints: Excludes the selection of width 0. The combination where high/interior is in the same position as low is excluded. The selection range is within a vector. The lower limit of the index is 4.

## conditional_merge / model 1

- The number of combinations satisfying the constraint is 1408.
- Existing and new tests available: 32.
- Selected cases for focused execution: 32.
- Mandatory cases retained individually: 3.
- Planned 2-factor coverage: 185/185.
- Planned 3-factor coverage: 76/76.

Display both branch inputs and the conditional result to check branch selection, bitwise merging under X/Z, sign extension, destination width and 2-state conversion in one expression pipeline.

- width: 1, 33, 65, 129。
- sign_a: unsigned, signed。
- sign_b: unsigned, signed。
- condition: 0, 1, x, z。
- pattern: equal, opposite, same_xz, mixed_xz。
- result_width: narrow, same, wide。
- state: bit, logic。

Constraints: The narrow of width 1 is excluded because it is width 0. The source width of both branches is the same, and only the assignment width is increased or decreased by 1 bits. The condition is 1 bits.

## shift_context / model 1

- The number of combinations satisfying the constraint is 5520.
- Existing and new tests available: 56.
- Selected cases for focused execution: 56.
- Mandatory cases retained individually: 4.
- Planned 2-factor coverage: 298/298.
- Planned 3-factor coverage: 92/92.

Display the pre-shift value, shift amount and result to check destination-driven width, signed fill, X/Z movement, unknown shift amounts and final 2-state conversion.

- width: 1, 32, 33, 64, 65, 129。
- sign: unsigned, signed。
- operator: shl, shr, ashl, ashr。
- count: zero, one, last, width, beyond, x, z。
- value: known, x, z。
- result_width: narrow, same, wide。
- state: bit, logic。

Constraints: The narrow of width 1 is excluded because the width is 0. The one/last values with duplicate numbers in width 1 are integrated into width/zero. The width/last/beyond of count is based on the original left operand width.

## cast_pipeline / model 1

- The number of combinations satisfying the constraint is 1512.
- Existing and new tests available: 32.
- Selected cases for focused execution: 32.
- Mandatory cases retained individually: 3.
- Planned 2-factor coverage: 214/214.
- Planned 3-factor coverage: 76/76.

Display the original value, immediate cast result and subsequent arithmetic result separately to check cast width/sign, X/Z conversion before arithmetic, outer assignment context and final conversion order.

- width: 1, 32, 33, 64, 65, 129。
- sign: unsigned, signed。
- value: known, x, z。
- cast: size, signed, unsigned, typed_bit, typed_logic。
- cast_width: narrow, same, wide。
- operation: plain, add。
- state: bit, logic。

Constraints: The signing cast does not change the width, so cast_width =same. The narrow of width 1 is excluded. The assignment point is the original width +2. typed cast type is unsigned

## task_argument_visibility / model 1

- The number of combinations satisfying the constraint is 576.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 3.
- Planned 2-factor coverage: 144/144.
- Planned 3-factor coverage: 52/52.

Observe actual arguments inside the task, immediately before return and after return to check update timing for copy and reference arguments, values and preservation of adjacent elements.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- value: known, x, z。
- mode: input, output, inout, ref。
- storage: scalar, element。
- timing: immediate, delayed。

Constraints: Use the automatic task on all lines, and make the real and temporary arguments of the same type typedef. The sequence is fixed length of [2:3 ]. Does not change the index of the real argument during the call

## argument_binding_index / model 1

- The number of combinations satisfying the constraint is 972.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 5.
- Planned 2-factor coverage: 162/162.
- Planned 3-factor coverage: 63/63.

After the call, change the index to an equal value, the next element and -1, then observe actual/formal values at multiple times to check binding to the original element, input value copying, bidirectional ref visibility, live reads through const ref, absence of return-time writeback and preservation of adjacent elements.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- value: known, x, z。
- mode: input, ref, const_ref。
- storage: fixed, dynamic, queue。
- index: same, next, invalid。

Constraints: Use automatic tasks for all lines. The fixed array is [ 2:4 ], and the dynamic array and queue are 3 elements. The index of the real arguments is pointed to the beginning of the argument at the call, and is changed to the equivalent subelement -1 after the 1 tick. Do not read the array with the post-change index. The type avoids the type conversion of the reference with the same typedef. We cycle the input of the 3 pair, and include the known values of the X/Z row as well. The return point evaluation of output/inout, the size change, the real argument with side effects, and NBA are excluded.

## packed_structure / model 1

- The number of combinations satisfying the constraint is 1152.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 3.
- Planned 2-factor coverage: 186/186.
- Planned 3-factor coverage: 52/52.

Observe all structure bits, payload, tag and the extended results of members and the whole structure to check layout, the updated region, NBA value capture and signedness of each expression.

- width: 1, 32, 33, 64, 65, 129。
- layout: first, last。
- aggregate_sign: unsigned, signed。
- member_sign: unsigned, signed。
- state: bit, logic。
- value: known, x, z。
- access: member, whole。
- update: blocking, nba。

Constraints: The tag of the payload and the 3 bit is the same 2/4 state type. The tag is fixed to 101. The extension point is the payload width +4. The pack structure is static, and after NBA it is observed as #1

## case_matching / model 1

- The number of combinations satisfying the constraint is 2448.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 3.
- Planned 2-factor coverage: 220/220.
- Planned 3-factor coverage: 82/82.

Display selector and item values and observe 2 branch outcomes with overlapping and fallback items to check width/sign unification, X/Z handling and first-match priority.

- width: 1, 32, 33, 64, 65, 129。
- selector_sign: unsigned, signed。
- item_sign: unsigned, signed。
- item_width: narrow, same, wide。
- kind: case, casez, casex。
- value: known, x, z。
- pattern: equal, flip_low, wild_high, unknown_low。

Constraints: The narrow of width 1 is excluded because it is width 0. 2 items are of the same type and width. The unique/priority modification, inside, matches, and the side effects of the expression are excluded.

## port_connection / model 1

- The number of combinations satisfying the constraint is 1632.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 5.
- Planned 2-factor coverage: 204/204.
- Planned 3-factor coverage: 56/56.

Use width-changing parent/child connections and observe the source value, 4-state connection and sampled variable to check connection direction, source signedness, declaration/connection forms and final 2-state conversion.

- width: 1, 32, 33, 64, 65, 129。
- direction: input, output。
- sign: unsigned, signed。
- sink_width: narrow, same, wide。
- value: known, x, z。
- sample_state: bit, logic。
- binding: named, positional。
- declaration: ansi, nonansi。

Constraints: The narrow of width 1 is excluded. The port and the connection line are explicitly stated as 4 wire. bit / logic is the type of the sample variable after # 1, not the type of the port itself. inout/ref is not applicable

## unpacked_array_copy / model 1

- The number of combinations satisfying the constraint is 576.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 3.
- Planned 2-factor coverage: 148/148.
- Planned 3-factor coverage: 52/52.

Copy 2 input sets to whole arrays or slices to check declaration-order correspondence, preservation of unselected elements, independence after source updates and sign extension of read elements.

- width: 1, 32, 33, 64, 65, 129。
- sign: unsigned, signed。
- state: bit, logic。
- source_order: ascending, descending。
- target_order: ascending, descending。
- value: known, x, z。
- operation: whole, slice。

Constraints: The element type of both arrays is the same typedef. Each 3 element and slice is the first 2 element in the declaration order. The method uses a fixed‐length array with non‐zero indexes, and excludes dynamic array, queue, and element‐type conversions.

## bit_vector_queries / model 1

- The number of combinations satisfying the constraint is 3320.
- Existing and new tests available: 60.
- Selected cases for focused execution: 60.
- Mandatory cases retained individually: 4.
- Planned 2-factor coverage: 285/285.
- Planned 3-factor coverage: 108/108.

Display actual argument bits/width and function results to check expression form, state conversion, X/Z position, deduplication of control bits, one-hot classification and unknown detection.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- expression: direct, half, prefix, repeat。
- value: zero, one, many, x, z, mixed。
- position: none, low, middle, high。
- controls: zero, one, unknown, mixed, duplicate。

Constraints: The position of zero is none. Other values are low/middle/high. In width 1, only low is used, many/mixed and half are excluded. Half is the lower half. The control bit is the 1 bit constant.

## streaming_permutation / model 1

- The number of combinations satisfying the constraint is 1152.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 4.
- Planned 2-factor coverage: 182/182.
- Planned 3-factor coverage: 68/68.

Compare the input stream and result to check block order, partial blocks, concatenation of multiple items, inverse pack/unpack transformations and conversion to 2-state storage.

- width: 1, 32, 33, 64, 65, 129。
- direction: left, right。
- slice: 1, 4, 8, 16。
- form: plain, tagged。
- operation: pack, unpack。
- state: bit, logic。
- value: known, x, z。

Constraints: The slice width is a positive constant. tagged adds 101 to the prefix. The number of bits of the input and output is identical, and only the packet vector is used. Dynamic arrays, with ranges, and size mismatch are excluded.

## comparison_context / model 1

- The number of combinations satisfying the constraint is 3400.
- Existing and new tests available: 100.
- Selected cases for focused execution: 100.
- Mandatory cases retained individually: 4.
- Planned 2-factor coverage: 302/302.
- Planned 3-factor coverage: 174/174.

Use 4 input sets to check width/sign unification, unknowns versus known mismatches and right-hand-only wildcards, then assign the 1-bit comparison result directly to wide logic/bit destinations to observe conversion order.

- width: 1, 32, 33, 64, 65, 129。
- rhs_width: narrow, same, wide。
- sign_a: unsigned, signed。
- sign_b: unsigned, signed。
- operator: lt, le, gt, ge, eq, ne, ceq, cne, weq, wne。
- value: known, lhs_x, rhs_x, rhs_z, both_unknown。

Constraints: The narrow for width 1 is excluded because the width is 0. The comparison object is a pack integer. Using the input of the 4 pair, both_unknown puts X/X·Z/Z·X/Z·Z/X to the front bit.

## array_reduction_pipeline / model 1

- The number of combinations satisfying the constraint is 4320.
- Existing and new tests available: 72.
- Selected cases for focused execution: 72.
- Mandatory cases retained individually: 8.
- Planned 2-factor coverage: 261/261.
- Planned 3-factor coverage: 162/162.

Observe fixed-array, dynamic-array and queue reductions under 2 background input sets to check element conversion in the with expression, result width, overflow, X/Z propagation and extension after the call.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- sign: unsigned, signed。
- storage: fixed, dynamic, queue。
- method: sum, product, and, or, xor。
- transform: plain, widen, int, integer。
- value: known, high_x, high_z。

Constraints: Each container is a 3 element. The fixed length sequence is [3:1 ]. widen is a size cast to element width +1; int / integer are casts to signed 32-bit 2/4-state types. The empty array, the associative array, and the with expression with side effects are excluded.

## variable_bit_index / model 1

- The number of combinations satisfying the constraint is 2880.
- Existing and new tests available: 44.
- Selected cases for focused execution: 44.
- Mandatory cases retained individually: 4.
- Planned 2-factor coverage: 253/253.
- Planned 3-factor coverage: 106/106.

Observe variable-index bits and the whole value before/after writes to check index signedness, range origin/direction, default values for invalid reads and preservation under invalid writes.

- width: 1, 32, 33, 64, 65, 129。
- origin: zero, offset, negative。
- direction: ascending, descending。
- state: bit, logic。
- index_sign: unsigned, signed。
- index: low, high, middle, before, after, x, z。
- value: known, x, z。

Constraints: The range is 0 starting point, 5 starting point and 3 species with all the indexes negative. The index is logic of 16 bits. The width of 1 is the same as low, so high/middle is excluded. Verify read and write in all cases.

## queue_update_capacity / model 1

- The number of combinations satisfying the constraint is 3456.
- Existing and new tests available: 48.
- Selected cases for focused execution: 48.
- Mandatory cases retained individually: 5.
- Planned 2-factor coverage: 258/258.
- Planned 3-factor coverage: 120/120.

Use 2 input sets to observe size, every element, popped values and a pre-operation copy, checking insertion position, capacity-driven discard, empty defaults, type conversion and independence of value copies.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- sign: unsigned, signed。
- capacity: unbounded, two, three。
- size: 0, 2, 3。
- operation: push_front, push_back, insert, write_end, pop_front, pop_back。
- value: known, x, z。

Constraints: The initial sizes were 0, 2, and 3. The size of the capacity 2 is excluded, except for 3. The capacity is expressed in the number of elements. The additional value is the element width +1, insert is the center, and write_end is a write to size(). The input of the 2 pair is used to observe the pre‐operation copy. The validity period of the element reference is excluded.

## queue_element_reference / model 1

- The number of combinations satisfying the constraint is 2160.
- Existing and new tests available: 60.
- Selected cases for focused execution: 60.
- Mandatory cases retained individually: 5.
- Planned 2-factor coverage: 257/257.
- Planned 3-factor coverage: 96/96.

Use 3 input sets to observe retained references, all elements after changes, the result after 2 writes and a value copy, checking identity after element movement, survival and isolated writes of old references after deletion/whole assignment, tail discard on capacity overflow and bit/logic argument conversion.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- capacity: unbounded, three。
- held: first, middle, last。
- operation: push_front, push_back, insert, pop_front, pop_back, delete_held, delete_other, copy, concat, clear。
- value: known, x, z。

Constraints: The initial number of elements is 3, and the capacity is unlimited or 3. The insert is the adjective 1. delete_other is adding 2 if the reference is first, and 0 if the first is not. The index is not changed during the call. We cycle the known inputs of the 3 group, and include the known values of the X/Z row as well. The synchronous competition, ref static, dynamic/associative array, and physical memory retrieval are excluded. Do not exclude cases because of unsupported behavior

## division_context / model 1

- The number of combinations satisfying the constraint is 4704.
- Existing and new tests available: 72.
- Selected cases for focused execution: 72.
- Mandatory cases retained individually: 5.
- Planned 2-factor coverage: 283/283.
- Planned 3-factor coverage: 98/98.

Observe both operands and the result to check width/sign unification before arithmetic, quotient rounding toward 0, remainder sign, division by zero, X/Z propagation and final 2-state conversion.

- width: 1, 32, 33, 64, 65, 129。
- rhs_width: narrow, same, wide。
- result_width: narrow, same, wide。
- sign_a: unsigned, signed。
- sign_b: unsigned, signed。
- operator: div, mod。
- value: known, zero, lhs_x, lhs_z, rhs_x, rhs_z。
- state: bit, logic。

Constraints: The narrow for width 1 is excluded because the width is 0. Both inputs are integers of logic packets. state is the assignment type, and the 2 state is converted after the operation. The 4 group of known values is verified for all rows, and the zero/X/Z row also applies the specified values to the same 4 group. -1 is the smallest negative value, and the positive and negative coefficients are confirmed. Real numbers are excluded.

## dynamic_array_resize / model 1

- The number of combinations satisfying the constraint is 2016.
- Existing and new tests available: 38.
- Selected cases for focused execution: 38.
- Mandatory cases retained individually: 5.
- Planned 2-factor coverage: 219/219.
- Planned 3-factor coverage: 96/96.

Observe size and all elements before/after allocation to check copying another array, self-resizing, reconstruction without an initializer, truncation, type-specific defaults in added elements and independence after copying.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- sign: unsigned, signed。
- value: known, x, z。
- old_size: 0, 2, 3。
- new_size: 0, 1, 2, 4。
- operation: copy, self, reset。

Constraints: Initial size 0 fixes the value factor to known and excludes the duplication that has no value. We compare the regeneration of the same dynamic array typedef with a separate array copy, self-resize, and no initialization formula. The size is a runtime variable. The validity period of the element reference and multidimensional arrays are excluded.

## concatenated_assignment / model 1

- The number of combinations satisfying the constraint is 4608.
- Existing and new tests available: 72.
- Selected cases for focused execution: 72.
- Mandatory cases retained individually: 5.
- Planned 2-factor coverage: 265/265.
- Planned 3-factor coverage: 126/126.

Use 2 sets of known and X/Z inputs to check extension/splitting of the whole concatenation, state conversion of each item, immediate updates versus NBA value capture, and signedness when reading individual items versus the concatenation.

- width: 2, 32, 33, 64, 65, 129。
- split: head_bit, halves, tail_bit。
- rhs_width: narrow, same, wide。
- rhs_sign: unsigned, signed。
- state: bb, bl, lb, ll。
- member_sign: unsigned, signed。
- update: blocking, nba。
- value: known, x, z。

Constraints: The width is the minimum width of the whole link 2, and each element is the normal width. In the width 2, the same division is unified to head_bit. The static variables 2 are linked together, and the signedness of the two variables are common. state is left/right bit / logic. The known 2 group and the 2 group of X/Z are observed if necessary. Duplicate assignment, partial selection, multidimensional array are excluded.

## packed_logical_reduction / model 1

- The number of combinations satisfying the constraint is 1180.
- Existing and new tests available: 70.
- Selected cases for focused execution: 70.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 218/218.
- Planned 3-factor coverage: 142/142.

For every row, observe inputs, actual expressions and results for all 6 reductions and logical negation to check controlling values and X/Z, state conversion before/after the operation, extension of the 1-bit unsigned result and self-determined input width.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- expression: direct, half, prefix_zero, prefix_one。
- value: zero, ones, one, x, z, mixed。
- position: none, low, middle, high。
- result_state: bit, logic。

Constraints: The position of zero/ones is none, and the other is low/middle/high. The width 1 uses only low, excluding half which is mixed and the width 0. Half is the lower half. In each row, all 6 reductions and! were observed. We separate the state type of the input and the state type of the destination, and we observe all known 1 inputs in all lines. Fixes the input to signed and confirms that the result is unsigned.

## logical_short_circuit / model 1

- The number of combinations satisfying the constraint is 2088.
- Existing and new tests available: 92.
- Selected cases for focused execution: 92.
- Mandatory cases retained individually: 5.
- Planned 2-factor coverage: 214/214.
- Planned 3-factor coverage: 236/236.

For each 4 operation, display left/right function call counts, observed values and independent side effects to check short-circuit suppression of the right operand, truth conversion of unknowns, the result and state conversion at final storage.

- width: 1, 32, 33, 64, 65, 129。
- rhs_width: narrow, same, wide。
- state: bb, bl, lb, ll。
- value_a: zero, one, unknown, mixed。
- value_b: zero, one, unknown, mixed。
- result_state: bit, logic。

Constraints: Exclude the right input of width 0. The mixed is the topmost X/Z and the lowest 1, so the width 1 is excluded. state is left/right bit / logic. The unknown values of X/Z are confirmed by both separate stimuli in the same row. The 4 calculation is performed on all lines, and the side effects are independent on the left and the right. Fixed input to signed

## edge_event_expression / model 2

- The number of combinations satisfying the constraint is 4032.
- Existing and new tests available: 64.
- Selected cases for focused execution: 64.
- Mandatory cases retained individually: 5.
- Planned 2-factor coverage: 259/259.
- Planned 3-factor coverage: 152/152.

Exclude the initial event under both backgrounds and observe values immediately after updates and 3 counters in the next time step to check X/Z transitions, expression changes, vector LSB rules, state conversion and NBA update timing.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- expression: vector, lsb, msb, reduce_or。
- position: low, middle, high。
- before: 0, 1, x, z。
- after: 0, 1, x, z。
- update: blocking, nba。

Constraints: The focus position of the width 1 is unified to low. At width 1 the MSB and the LSB are the same bit, so the bit-select expression at width 1 is unified to lsb. In each row, the background 0/1, the known 0 → 1 and the specified transition are observed. For the whole expression and the LSB / MSB / OR expressions, measure posedge, negedge, and non-edge changes simultaneously. Clear the counter by converging the initial settings and count at the next time of the update. Event OR, iff, multiple updates, glitches, and multiple clocks are outside scope

## event_or_iff / model 1

- The number of combinations satisfying the constraint is 252.
- Existing and new tests available: 27.
- Selected cases for focused execution: 27.
- Mandatory cases retained individually: 4.
- Planned 2-factor coverage: 104/104.
- Planned 3-factor coverage: 59/59.

Observe independent left/right event counts, wakeups of conditional OR controls and preservation after condition-only changes to check per-term iff binding, equivalence of or/comma, repeated named-event triggering, truth of conditions containing X/Z and blocking/NBA update timing.

- join: or, comma。
- source: signals, named, mixed。
- edge: change, posedge, negedge。
- filter: both, first, second。
- guard: known, xz, mixed。
- update: blocking, nba。

Constraints: The rows for named events only are unified to edge =change. Mixed is marked with a signal on the left and a name on the right. Edge designation is applied only to signal items. The condition and two events are updated at different times, and the count is cleared after initial setting. The side effects of simultaneous triggering, grit, sequence events, and conditional expressions are excluded. Do not exclude cases because of unsupported behavior

## heap_file_monitor_context / model 1

- The number of combinations satisfying the constraint is 36.
- Existing and new tests available: 18.
- Selected cases for focused execution: 18.
- Mandatory cases retained individually: 3.
- Planned 2-factor coverage: 40/40.

Cross 9 registration locations with 2 container/descriptor kinds, then read files back to check final Postponed values, unselected elements, selection/replacement, monitoroff and output suppression after closing.

- context: initial, task, function, fork, generate, interface, program, package, always。
- storage: queue, dynamic。
- descriptor: mcd, fd。

Constraints: All 36 lines are valid. The context is where the registration is done, and the object of monitoring is the static variable. The program is placed in a separate existing process. In each row, the failures of multiple updates at the same time, monitoroff, and close are observed. Re-entry and re-allot from native callback to another unconfirmed API range

## compound_shift_target / model 1

- The number of combinations satisfying the constraint is 7560.
- Existing and new tests available: 40.
- Selected cases for focused execution: 40.
- Mandatory cases retained individually: 4.
- Planned 2-factor coverage: 308/308.
- Planned 3-factor coverage: 90/90.

Observe scalars, every array element, parent vectors, extended values and index-function call counts before/after compound shift assignments to check 1-time evaluation of the left operand, part-select signedness, independent shift-amount width and type conversion.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- sign: unsigned, signed。
- target: scalar, element, part。
- operator: shl, shr, ashr。
- count: zero, last, width, ones, x, z。
- count_width: 8, 65。
- value: known, x, z。

Constraints: Exclude only the rows where last is zero with width 1. The left-hand side is the packed part selection of the isomorphic scale, fixed array element, and width w. The subselection is unsigned regardless of the parent's sign. Count is a signed 8/65 bit variable, and ones is all 1 (in declaration -1), but the shift is unsigned. NBA and the duplication of the compound left-hand side are excluded.

## membership_container / model 1

- The number of combinations satisfying the constraint is 5984.
- Existing and new tests available: 46.
- Selected cases for focused execution: 46.
- Mandatory cases retained individually: 5.
- Planned 2-factor coverage: 305/305.
- Planned 3-factor coverage: 174/174.

Observe individual lists, fixed arrays, dynamic arrays and queues, including their elements/sizes, inputs of differing widths/signs, raw membership results, extension, bit conversion and reversed lists to check one-sided wildcards and OR.

- width: 1, 32, 33, 64, 65, 129。
- needle_width: narrow, same, wide。
- needle_sign: unsigned, signed。
- set_sign: unsigned, signed。
- set_state: bit, logic。
- container: list, fixed, dynamic, queue。
- size: 0, 1, 3。
- value: known, lhs_x, rhs_x, rhs_z, both_unknown。

Constraints: The narrow of width 1 is excluded because it is width 0. The empty set is represented only by dynamic arrays and queues, and no individual enumeration of the empty set or fixed arrays of 0 elements are created. The empty set has no value of RHS, so only known/ lhs_x is left. All elements of the set are of the same type and width. The following observations are excluded: range, non‐integer, heterogeneous set element, insertion array, side‐effect formula, and scanning order.

## membership_range / model 1

- The number of combinations satisfying the constraint is 5680.
- Existing and new tests available: 46.
- Selected cases for focused execution: 46.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 303/303.
- Planned 3-factor coverage: 178/178.

For closed/reversed ranges, $ endpoints and absolute/relative tolerance ranges, observe stored endpoints, inputs around each endpoint, raw membership results, extension, bit conversion and equivalent relational comparisons to distinguish range comparison from set-value wildcard matching and check tolerance-endpoint swapping and truncation.

- width: 1, 32, 33, 64, 65, 129。
- needle_width: narrow, same, wide。
- needle_sign: unsigned, signed。
- bound_sign: unsigned, signed。
- bound_state: bit, logic。
- form: closed, reversed, low_open, high_open, abs_tol, rel_tol。
- value: known, lhs_x, bound_x, bound_z。
- members: single, mixed。

Constraints: The narrow of width 1 is excluded because it is width 0. 2 3 and 1 1 are the values of the empty range, including X/Z, which are not defined in this paper, and are represented by positive values with the left edge larger than the right edge, regardless of the interpretation of the signedness. The edge points and the set elements are all of the same type and width, and the tolerance is limited to the values not exceeding the range of the type. In the closed segment endpoint X/Z, only the input satisfying the other endpoint is used. The non‐integer, heterogeneous set elements, and formulas with side‐effects are excluded.

## case_inside_selection / model 1

- The number of combinations satisfying the constraint is 8704.
- Existing and new tests available: 34.
- Selected cases for focused execution: 34.
- Mandatory cases retained individually: 7.
- Planned 2-factor coverage: 315/315.
- Planned 3-factor coverage: 154/154.

In case inside with a leading item containing values, ranges, fixed arrays or 2 values, observe 4 case-expression sets targeting every item/default, stored item values, selected branches and evaluation counts for the case expression and counted items to check continuation after X comparisons, endpoint extension and unique0 evaluation.

- width: 1, 32, 33, 64, 65, 129。
- expr_width: narrow, same, wide。
- expr_sign: unsigned, signed。
- item_sign: unsigned, signed。
- item_state: bit, logic。
- first: value, range, array, list。
- value: known, expr_x, item_x, item_z。
- qualifier: plain, unique0。
- third: variable, call。

Constraints: The narrow of width 1 is excluded because it is width 0. All items are of the same type and width, and integer literal items are not used. Priority and unique are excluded because the relationship between the violation report and default is not explicitly mentioned in this paper, and only inputs with less than 1 matching items are used in unique0. The number of evaluations of multiple expressions in the item, the order of side effects, and the casez/casex of the case are excluded.

## clocking_input_sampling / model 1

- The number of combinations satisfying the constraint is 864.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 5.
- Planned 2-factor coverage: 165/165.
- Planned 3-factor coverage: 72/72.

Use 3 background sets to observe pre-clock and updated values, cb samples/live values and wakeup counts, checking interactions among #1step/#0, blocking/NBA updates, state types, clock direction and local/interface/virtual-modport reference paths. Retain known-value controls for X/Z rows.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- value: known, x, z。
- access: local, interface, virtual。
- skew: step, zero。
- edge: posedge, negedge。
- update: blocking, nba。

Constraints: All 864 lines are valid. The update is done at the module-side clock edge, and the observation waits for the cb event. The stimulus was prepared, the initial value was set, and the observation was carried out at different times. The X/Z rows are also contrasted with the known values. This excludes program-derived clock, multiple clock, output skive, inout, iff, and multiple edges at the same time. Do not exclude cases because of unsupported behavior

## assertion_sample_visibility / model 1

- The number of combinations satisfying the constraint is 2592.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 7.
- Planned 2-factor coverage: 225/225.
- Planned 3-factor coverage: 96/96.

For known and X/Z values before/after updates, observe assertion pass/fail counts, sampled values, 1-bit expression values, Reactive live values and final values. Cross types, expressions, edges, blocking/NBA updates, update timing and module/interface contexts to distinguish sampling from action execution.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- value: known, x, z。
- expression: reduce_or, equal, case_equal。
- edge: posedge, negedge。
- update: blocking, nba。
- timing: before, edge, after。
- home: module, interface。

Constraints: All 2592 lines are valid. A single cycle Boolean property of a single clock, which specifies both pass/fail actions. Initialization, stimulation preparation and final observation were at different times. The X/Z rows also contain a positive and negative contrast of the known values. The program, clocking variable, automatic variable, disable iff, assay control, time calculation and history functions are excluded. The fault is not excluded if the response is not correct.

## container_wait_visibility / model 1

- The number of combinations satisfying the constraint is 1440.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 214/214.
- Planned 3-factor coverage: 88/88.

Wait on size, first element or both, then observe wakeup times/counts and all elements before/after creation, growth, shrinkage, deletion and same-size replacement of dynamic arrays and queues. Distinguish premature wakeups from unrelated container updates, and check already-true conditions and case-equality waits on converted X/Z values.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- value: known, x, z。
- container: dynamic, queue。
- change: create, grow, shrink, clear, replace。
- condition: size, element, both。
- timing: waiting, ready。

Constraints: The create/clear with empty values only uses the size condition and does not create invalid element access. The same size replace is only for the element/both condition, and the condition before the waiting starts is false. The ready line starts waiting after the change. The dynamic array is replaced from the prepared array with new, and the queue is changed with push_front / pop_front /delete/all assignment. The non-coordination is not excluded. Multiple parallel changes, reference arguments, associative arrays, invalid adjectives are excluded.

## class_method_reference / model 1

- The number of combinations satisfying the constraint is 1944.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 202/202.
- Planned 3-factor coverage: 99/99.

Call 2 derived instances in A/B/A order and observe virtual/nonvirtual bodies and owners, recursive entry/exit formals and properties, return values, counters and guards. Check per-frame input copies, ref/const ref references to the same object and 2-state conversion.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- value: known, x, z。
- dispatch: direct, base_virtual, base_nonvirtual。
- kind: function, task。
- mode: input, ref, const_ref。
- depth: 0, 1, 3。

Constraints: The same typedef property and temporary arguments are used, and no type mismatch is created. 2 Calls the derivative instances in the A/B/A order, and distinguishes between virtual/nonvirtual calls through the base handle and direct calls through the derivative handle. Class methods are automatic, depth is finite, and tasks consume no time. const ref Updates the properties of the same entity without writing to itself. The non-coordination is not excluded. Array, parallel, super, time control are not included.

## function_loop_return / model 1

- The number of combinations satisfying the constraint is 864.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 161/161.
- Planned 3-factor coverage: 120/120.

Return from for/while/repeat at the first non-0 bit and observe the return value, scan count, index sum, tail reachability and side effects after return. With A/B/A calls, also check per-instance state, shared package state, preservation of same-named caller variables and X/Z-to-2-state conversion.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- value: known, x, z。
- loop: for, while, repeat。
- stop: head, middle, tail, none。
- scope: local, package。

Constraints: Using input and return values of the same width and state type, the scanning is done from 0 to LSB to less than width. The head/middle/tail of width 1 is kept as a valid boundary condition, which is the same position. The!== 0 is used to stop X/Z and to distinguish the continuation of the scanning by the conversion to bit. The 2 instance is called in A/B/A order, and the individual state of the local and the shared state of the package are observed. No exclusions for unsupported behavior. Recurrence, break/continue, parallel invocation, time control are not included.

## loop_assignment_order / model 1

- The number of combinations satisfying the constraint is 3888.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 246/246.
- Planned 3-factor coverage: 111/111.

Use multiple assignments inside for/while/repeat to distinguish blocking updates that consume intermediate values from NBA scheduling based on old values. Observe per-iteration values/indices in A/B/A calls and all elements, counters and guards in Active and after NBA to check write order, state conversion and independent module/interface storage.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- value: known, x, z。
- loop: for, while, repeat。
- count: 2, 3, 5。
- storage: scalar, same, rotate。
- update: blocking, nba。
- home: module, interface。

Constraints: All of them were legal. The left-hand side of NBA is only static scalar or fixed array elements, and the automatic task computes the right-hand side time and index. The fixed array is [2:4], same is a index 2, and rotate is 2 +(i% 3). Calls from the same process in A/B/A order, and does not place a competing write source. After the observation in active, 1 tick is carried forward and the observation is carried out after NBA is completed. No exclusions for unsupported behavior. NBA with delay, dynamic array, parallel write, modport excluded

## implicit_process_visibility / model 1

- The number of combinations satisfying the constraint is 1728.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 242/242.
- Planned 3-factor coverage: 96/96.

Observe startup at time 0 from declaration initialization, reevaluation after data/mask changes and function-internal reads, comb defaults and latch retention for 0/X/Z. Change 1 variable at a time to check both instances' outputs/evaluation counts and distinguish extra activations from unrelated noise or self-updates.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- value: known, x, z。
- process: comb, latch。
- access: direct, function。
- home: module, interface。
- gate: zero, one, x, z。
- idle: zero, one, hold。

Constraints: Comb will replace the disabled output with zero/one, and only latch will hold. The automatic execution of the time 0 is observed after the declaration initialization of the input is completed. Only the 1 variable of the 1 instance is changed at each stimulus, and both are observed after the 1 tick. The number of evaluations is updated only within a single process, and even incorrect self-reruns stop at 512. The function reads data/mask from the same instance without arguments. No exclusions for unsupported behavior. Data paths with parallel drivers, delay functions, dynamic appendage, and feedback are excluded.

## generate_scope_lookup / model 1

- The number of combinations satisfying the constraint is 576.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 148/148.
- Planned 3-factor coverage: 68/68.

Read generate elements of 2 instances by hierarchical name and observe selected branches, local declarations, genvar constants, type widths, package constants and continuous-assignment values. Check imports versus explicit qualification, nesting, type/constant shadowing, tracking of X/Z input changes and scope independence.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- value: known, x, z。
- access: import, qualified。
- shadow: none, local。
- depth: one, two。
- branch: if, case。

Constraints: All 576 lines are valid. The method uses the hidden wildcard import and local declaration, and does not use the explicit import which collides and is invalid. 2 instances of SELECT are made into 0/1, each of which is made up of 2 generating elements. Only branch 0 declares local WIDTH / ORIGIN / word_t, and increases width 1 and reverses state type. The explicit modification uses the type and constants of the package even if there is a local declaration. No exclusions for unsupported behavior. Dynamic hierarchical adjectives, config, defparam, anonymousgenerate, noted operations are excluded

## default_argument_scope / model 1

- The number of combinations satisfying the constraint is 720.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 159/159.
- Planned 3-factor coverage: 128/128.

Change default-value sources on every A/B/A hierarchical call and observe both formals, the return value and function evaluation counts at declaration/caller sites. Check omitted/empty/named arguments, evaluation suppression for explicit 0 arguments, call-time binding to declaration scope, type conversion and independent module/interface instances.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- value: known, x, z。
- home: module, interface。
- expression: variable, function。
- passing: omitted, empty_data, named_data, explicit_zero, named_both。

Constraints: All 720 lines are valid. The default value is defined in the 2 argument in the form ANSI, using the same type of input and return value. The 2 instance is called from the source and the variable and function of the same name are prepared. The call is performed in A/B/A order, and the default source is updated before each call. The 2 default function only increases the individual counters and does not create stimuli and observations that depend on the order of argument evaluation. No exclusions for unsupported behavior. The class, virtual interface, output/inout /ref, time control, recurrence are excluded.

## event_task_scope / model 1

- The number of combinations satisfying the constraint is 288.
- Existing and new tests available: 13.
- Selected cases for focused execution: 13.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 109/109.
- Planned 3-factor coverage: 52/52.

Pass 2 events from separate module/interface instances or a package through input/ref arguments and observe 1/2/3 waiters' times, counts and values. Distinguish nonretention of pre-wait triggers, value visibility at ordinary/NBA wakeups, trigger paths, reverse-order re-waiting, noise and extra activations after completion.

- home: module, interface, package。
- passing: input, ref。
- emitter: direct, task。
- trigger: blocking, nba。
- listeners: 1, 2, 3。
- order: a_b, b_a。
- arrival: early, late。

Constraints: All 288 lines are valid. The static life event is passed to the automatic task in input/ref. The waiting is only @, and it is registered with 1/6 tick after the call. Triggers and observations are placed in separate ticks, and multiple waits update only separate array elements. The NBA to the static stamp is reserved before the trigger, and the observations generated by Active/NBA are distinguished. The following are the examples of the event variables: assignment, comparison, null standby, triggered, wait_order, delayed non-blocking trigger, virtual interface, and lifetime of automatic variables. The differences in the recombinant of input/ref are not checked. No exclusions for unsupported behavior

## continuous_delay_inertial / model 1

- The number of combinations satisfying the constraint is 504.
- Existing and new tests available: 63.
- Selected cases for focused execution: 63.
- Mandatory cases retained individually: 7.
- Planned 2-factor coverage: 141/141.
- Planned 3-factor coverage: 129/129.

Use 1/2/3 delay values with 1-wide scalars and vectors of width 2 or greater to observe short-pulse rejection and cancellation of scheduled updates. At every tick, check bit/logic storage, values after inversion, X/Z delay selection, whole-value update times/counts and last-change times.

- width: 1, 2, 32, 33, 64, 65, 129。
- state: bit, logic。
- value: known, x, z。
- profile: one, two, three。
- pulse: short, long。
- expression: direct, invert。

Constraints: All 504 lines are valid. Scalar nets with widths 1 and above are used, and vector nets with widths 2 and above are used. 1 bit packed vector is excluded. The delay is 5, (7,3), and (7,5,2), and the pulse width 1/10 does not match the delay. After initial stabilization of the 20 tick, each tick is observed in Postponed. The recurrence of short pulses and the re-reservation of known values are performed before the scheduled update. The delay of net declaration, multiple drivers, intensity, SDF, min/typ/max, and delay of unknown values are excluded. No exclusions for unsupported behavior

## port_import_scope / model 1

- The number of combinations satisfying the constraint is 540.
- Existing and new tests available: 39.
- Selected cases for focused execution: 39.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 158/158.
- Planned 3-factor coverage: 141/141.

Distinguish input connections and defaults under package wildcard/explicit imports, local declarations and .* / .name / explicit connections. Observe 2 children with 0/all-1 defaults and an independent control scope to check live tracking, shadowing and type conversion.

- width: 1, 32, 33, 64, 65, 129。
- sample_state: bit, logic。
- value: known, x, z。
- import_style: wild, explicit。
- shadow: none, local。
- binding: star, short, named, qualified, zero。

Constraints: The 180 line is excluded because it is invalid in 26.3 and the valid 540 line is targeted. The 4 state wire is the state where all connection types and widths are set and input/output is explicitly specified. bit / logic is the sample type after the stabilization. Each parent has a 2 child with default value 0 / all 1, and the contrast to the other parent scope always uses only wildcard import and *. Do not create another unmodified p reference in a scope that is only..*. Use default_nettype none to prohibit implicit nets. The empty real argument, width conversion, multiple competing packages, and inout/ref are excluded. No exclusions for unsupported behavior

## typed_memory_file / model 1

- The number of combinations satisfying the constraint is 2880.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 248/248.
- Planned 3-factor coverage: 82/82.

Write bit/logic and enumeration memory files, change the source array, then read into a different index range. Also read independently prepared input files and check element values, out-of-range preservation, declaration direction versus read order and overwriting.

- width: 1, 32, 33, 64, 65, 129。
- source_state: bit, logic。
- kind: plain, enum。
- value: known, x, z。
- format: bin, hex。
- span: all, middle, single。
- declaration: up, down。
- target_state: bit, logic。
- read_order: forward, reverse。

Constraints: The fixed 1 dimension array is used. The reverse order of single is represented in order, because the start/end is the same and equivalent, and the 576 row is reduced to 2880 row. All rows are legal; none are excluded because a simulator lacks support. Update only the 1/3/5 elements from 11 in the source array [2:6], write to 2:6/3:5/4:4, and read to [10:16] or [16:10]. The storage to enum is explicit cast. The unknown values are arranged in nibble units, and the information loss of partial nibble in hex is not mixed. Dynamic/associative array, multidimensional, width conversion, signedness conversion are excluded.

## program_descendant_shutdown / model 1

- The number of combinations satisfying the constraint is 288.
- Existing and new tests available: 18.
- Selected cases for focused execution: 18.
- Mandatory cases retained individually: 4.
- Planned 2-factor coverage: 109/109.
- Planned 3-factor coverage: 38/38.

Cross natural program termination and direct/task-internal $exit with multiple initial processes and waiting children/grandchildren. Observe progress before termination, cancellation of later writes, wakeups in another program with the same wait condition and implicit termination by the last program.

- finish: natural, exit, task。
- initials: one, two。
- waiting: delay, event, level。
- topology: flat, nested。
- progress: waiting, partial。
- spawn: none, any。
- keepers: one, two。

Constraints: All 288 rows are legal; none are excluded because a simulator lacks support. The main initial of the target program calls either 4 or $exit at the end of the time, and the additional initial ends at 6. The observation point of the child is 5 and the release is 7/8, which distinguishes between the total initial wait of natural termination and the explicit termination. The other program persists until 12/15, and the implicit $finish occurs before the 20 guard of the module. The data width and state type are not incremented by the factor.

## implicit_port_nettype / model 1

- The number of combinations satisfying the constraint is 576.
- Existing and new tests available: 40.
- Selected cases for focused execution: 40.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 156/156.
- Planned 3-factor coverage: 72/72.

Omit the net type in ANSI/non-ANSI port declarations and compare parent/child vector/scalar resolved values and widths under default_nettype. Under the same stimulus, compare vector-only explicit wire overrides and a separate module after directive reset to check default-type scope.

- nettype: wire, tri, wand, triand, wor, trior。
- width: 1, 32, 33, 64, 65, 129。
- style: nonansi, ansi。
- override: implicit, wire。
- value: binary, xz。
- reset: wire, resetall。

Constraints: All 576 rows are legal; none are excluded because a simulator lacks support. The 2 drivers of equal strength are used to check wire /tri, wand/triand, and wor/trior. Each alias is kept for the purpose of checking the wording of the instruction and the declaration rules. In contrast to the implicit scalar output, only the vector output can be overwritten by explicit wire. The subsequent module is defined after default_nettype wire or resetall. Incorrect multidrive of none/uwire, pull of tri0 / tri1, charge retention of trireg, intensity difference and delay are excluded. The binary stimulus also has a X due to the competition of wire so all fourstate =yes

## generated_interface_binding / model 1

- The number of combinations satisfying the constraint is 864.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 165/165.
- Planned 3-factor coverage: 74/74.

Create 2 interfaces of differing widths per generate element and connect the if/case-selected side to whole-interface/modport writers/readers. Observe inversion before bit/logic storage, unselected-side controls, actual widths, identifying tags, bindings and independence of all elements.

- base_width: 1, 32, 33, 64, 65, 129。
- count: 1, 2, 3。
- form: if, case。
- route: a, b。
- access: whole, modport。
- state: bit, logic。
- value: known, x, z。

Constraints: All 864 rows are legal; none are excluded because a simulator lacks support. The width of the generate element i is base width +i, and the maximum bit is 131. 2 interfaces of the same type are placed on each element, and only the selected side is connected to the writer/reader, and the other side is driven as a contrast. The two options of if/case use the same route name. The b-side is stored in the bit/logic type of the interface after the inversion. The 13 known stimuli identify all elements, bit positions, active/guard, and give 3 additional stimuli to X/Z. The improper access to virtual interface, interface array port, clocking, and modport is excluded.

## program_reactive_handoff / model 1

- The number of combinations satisfying the constraint is 1296.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 183/183.
- Planned 3-factor coverage: 84/84.

Observe before/after completion of a module NBA chain using an early module control and a program running in Reactive. Check continuous/blocking/Re-NBA outputs and captures, type conversion, every stage's value, NBA scheduling counts and capture contexts.

- width: 1, 32, 33, 64, 65, 129。
- source_state: bit, logic。
- value: known, x, z。
- depth: 1, 2, 3。
- update: blocking, nba。
- producer: continuous, blocking, nba。
- operation: direct, invert。

Constraints: All 1296 rows are legal; none are excluded because a simulator lacks support. The NBA chain of the 1/2/3 segment is triggered by the source update of the module. The program output is either a sequence of assignments or blocking/NBA after event waiting. The same expression in the module is quickly compared. The bit position is identified by 16 known stimuli, and the change is guaranteed by giving all 1 immediately before each stimulus of X/Z. The values of each stimulus are separated by 10, and the values and contexts are observed after 1. The results show that the NBA, clocking, multiple write competition, and simultaneous external stimulus to the automatic variables are not considered.

## configuration_generated_shape / model 1

- The number of combinations satisfying the constraint is 1056.
- Existing and new tests available: 41.
- Selected cases for focused execution: 41.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 213/213.
- Planned 3-factor coverage: 80/80.

Compare config overrides, W-only reset and reset of all parameters with defaults, instance overrides and defparam. Observe normal-hierarchy parent parameters, config localparam shadowing, generated widths/counts/if-case branches and unaffected siblings.

- base_width: 1, 32, 33, 64, 65, 129。
- prior: default, instance, defparam, both。
- action: set, reset_w, reset_all。
- mode: 0, 1, 2。
- form: if, case。
- rhs: literal, local, parent。
- hierarchy: direct, wrapped。

Constraints: In the total Cartesian product 2592 row, mode/rhs not used in reset is represented by 0 /literal, and the 1536 row is omitted to make 1056 row. All rows are legal; none are excluded because a simulator lacks support. The config sets the W/ MODE of the target in the normal module hierarchy, and the parameters determine the width, number, and branch of the generate. reset_w returns only W, reset_all returns all parameters to default. The reference guard is not covered by config/defparam. RHS is a number, config localparam is a normal parent module parameter only. generate internal config reference, cell substitution, library switching, unknown parameters are excluded

## udp_array_strength / model 1

- The number of combinations satisfying the constraint is 1152.
- Existing and new tests available: 25.
- Selected cases for focused execution: 25.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 182/182.
- Planned 3-factor coverage: 80/80.

Distribute vector bits to an array of combinational UDP instances and connect a scalar in common. Compare isolated outputs, outputs with a competing driver and an unnamed single UDP to check strengths, all 4-state input pairs and positional identification.

- width: 1, 32, 33, 64, 65, 129。
- udp: andnot, ornot。
- drive: default, pull, strong_weak, weak_strong。
- contender: weak, pull, strong。
- array_order: down, up。
- port_order: down, up。
- input_mode: scalar, vector。

Constraints: All 1152 lines are valid. Only the combination UDP is used. Both arrays have the same intensity and input, and only one of them competes with a different driver. In the identification stimulus of the known input, all the competing values 0/1 /Z are observed. In the 4 state, the competing side is released to Z in the all input pair. Step UDP Delay %v Hierarchical reference of named array elements Setting to individual elements is excluded. No exclusions for unsupported behavior

## generated_udp_state / model 1

- The number of combinations satisfying the constraint is 864.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 165/165.
- Planned 3-factor coverage: 68/68.

Use generate to select sequential UDP instances with differing initial values per bit, and sample/retain individual states under common/alternating clocks. Check X/Z storage into bit/logic, all 1 preparation states before unknown inputs, recovery to known values, retention of the other-clock control and its later sampling.

- width: 1, 32, 33, 64, 65, 129。
- storage: bit, logic。
- value: known, x, z。
- edge: rise, fall。
- offset: 0, 1, 2。
- form: if, case。
- clocks: shared, masked。

Constraints: All 864 lines are valid. For each bit of generate, select initial value 0/1 / no initial value by (i+offset)% 3, and contrast to other UDP with one offset initial value. Only the known 0/1 clock is used, and the data update is 1 ns away. Only the target is driven first, and only the guard is driven later. The algorithm takes all 1 before the unknown input and finally recovers to the known value. The primitives of unknown clock, synchronous input change, sequential delay of UDP, drive intensity, and array form are excluded. No exclusions for unsupported behavior

## interface_header_import / model 1

- The number of combinations satisfying the constraint is 1296.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 183/183.
- Planned 3-factor coverage: 78/78.

Bind parameter defaults, types and package functions through interface-header imports and compare target-only width/tag changes with a guard. Against same-named caller declarations, check bit/logic formal conversion before package-function operations, actual widths and intermediate values.

- width: 1, 32, 33, 64, 65, 129。
- storage: bit, logic。
- value: known, x, z。
- package: a, b。
- imports: wildcard, explicit, export。
- header: ansi, nonansi。
- override: defaults, narrow, wide。

Constraints: All 1296 lines are valid. The import header provides the parameter default value, input type, body type and function. The export path explicitly imports the 5 item in the relay package and exports it, and does not republish unused wildcard candidates. Compares the width/tag overwrite of target only with the default guard. The input is of type logic, and the temporary arguments of the package function are of type bit / logic. The competing import, change of type parameters, modport, virtual interface, and package subroutine that uses time are excluded. No exclusions for unsupported behavior

## mailbox_class_alias / model 1

- The number of combinations satisfying the constraint is 3456.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 9.
- Planned 2-factor coverage: 245/245.
- Planned 3-factor coverage: 92/92.

Pass class handles through typed/typeless mailboxes and check FIFO, get/peek, capacity limits, null messages and bidirectional member updates before/after retrieval. Also observe preservation and later updates of another mailbox and empty nonblocking return values.

- width: 1, 32, 33, 64, 65, 129。
- storage: bit, logic。
- value: known, x, z。
- typing: typed, typeless。
- operation: get, try_get, peek, try_peek。
- update: before, after, both。
- capacity: bounded, unbounded。
- tail: object, null。

Constraints: All 3456 lines are valid. Only handles of the same packet type are sent, and type mismatch is excluded. The full/empty verification is done by a non-blocking method, and get/peek is called after storage. The 1 process is a sequential operation, and the order of selection of waiting processes and concurrent execution competitions are excluded. The typeless, 4 state, and null are not excluded for non-support.

## distribution_expression_binding / model 1

- The number of combinations satisfying the constraint is 972.
- Existing and new tests available: 31.
- Selected cases for focused execution: 31.
- Mandatory cases retained individually: 8.
- Planned 2-factor coverage: 154/154.
- Planned 3-factor coverage: 81/81.

Compare operator precedence and parentheses, widths and signedness, and dist weights and overlapping items. Make the candidate solution unique and compare value retention after all-zero-weight failure against a separate instance that always succeeds.

- width: 4, 8, 33。
- sign: unsigned, signed。
- operation: add_shift, add_mul, add_rel。
- grouping: implicit, whole, altered。
- weight: each, total。
- layout: singleton, zero, overlap。
- sequence: sat_only, sat_fail_sat, fail_sat_fail。

Constraints: All 972 lines are valid. Define two or three candidate values per width so positive weights leave exactly one solution. Compare default arithmetic/shift/comparison precedence, whole-expression parentheses and parentheses that change grouping. Check singleton items, zero-weight alternatives, and overlap between a zero item and a positive singleton range. Set every weight to zero to make constraints infeasible and observe retention of initial values or the previous solution after failure. A separate object is a control that succeeds every time. Probability ratios and matching random sequences are not required. Separate repeated success from both orders of alternating success and failure. X/Z, real values, randc, default distributions, inheritance, callbacks and concurrent randomize are outside scope. No exclusions for unsupported behavior.

## generate_default_disable / model 1

- The number of combinations satisfying the constraint is 216.
- Existing and new tests available: 18.
- Selected cases for focused execution: 18.
- Mandatory cases retained individually: 4.
- Planned 2-factor coverage: 93/93.
- Planned 3-factor coverage: 60/60.

Compare default disable iff inheritance, override, name resolution and declaration placement inside generate scopes, including explicit conditions and cancellation by zero. Disable two instances independently before launch, between clocks or by NBA at the final clock, comparing disable effects and success/failure counts with controls.

- form: if, case, loop。
- default: inherit, override。
- shadow: absent, present。
- mode: default, zero, explicit。
- timing: at_start, between, at_end。
- order: before, after。

Constraints: All 216 lines are valid. Compare inherited parent defaults, outer-generate overrides, inner same-name signals, explicit disable conditions and cancellation by zero in child scopes of two generate instances. Each row has 7 phases covering no disable, parent conditions, each instance's local and explicit conditions, and a successful completion. Distinguish conditions before launch, pulses only between clock ticks, and NBA updates on the final clock. Count vacuous passes too; disabled attempts count as neither successes nor failures. X/Z, multiple clocks, nested module declarations, interface/program, explicit disable inside a property, and assertion control are outside scope. No exclusions for unsupported behavior.

## array_reduction_constraint / model 1

- The number of combinations satisfying the constraint is 192.
- Existing and new tests available: 13.
- Selected cases for focused execution: 13.
- Mandatory cases retained individually: 4.
- Planned 2-factor coverage: 96/96.
- Planned 3-factor coverage: 40/40.

Alternate unique solutions and contradictions for fixed and dynamic arrays; compare element-type and with-expression reductions, extension before arithmetic, all values and size after failure, and an independent control object.

- width: 4, 8, 33。
- sign: unsigned, signed。
- kind: fixed, dynamic。
- method: sum, product。
- projection: element, wide。
- length: 2, 3。
- sequence: sat_fail_sat, fail_sat_fail。

Constraints: All 192 lines are valid. Per-element constraints make the successful solution unique; only the reduction condition is made contradictory. Use a type endpoint first and 3 or -3 for remaining elements to distinguish element-width results from longint extension before reduction. Dynamic arrays start 1 element larger than required; observe size and value retention after failure. A separate object is a control that succeeds every time. Matching random sequences is not required. All extended arithmetic stays within 64 bits. Empty arrays, X/Z, queues, soft constraints, inheritance, callbacks and concurrent execution are outside scope. No exclusions for unsupported behavior.

## associative_array_queries / model 1

- The number of combinations satisfying the constraint is 216.
- Existing and new tests available: 18.
- Selected cases for focused execution: 18.
- Mandatory cases retained individually: 4.
- Planned 2-factor coverage: 93/93.
- Planned 3-factor coverage: 54/54.

Across associative-array insertion, overwrite, deletion and reuse, compare the index domain and allocated bounds, query integer conversion, first/last key width and signedness, entry counts and every key/value.

- width: 4, 8, 33。
- sign: unsigned, signed。
- keys: compact, extreme。
- order: ascending, descending, zigzag。
- delete: low, middle, high。
- dimension: implicit, explicit。

Constraints: All 216 lines are valid. Insert 3 distinct known integral keys. Distinguish the index domain from allocated bounds, overwrite from allocation, and single-key deletion from clearing. Query results use the 32-bit signed integer return type. Do not read low/high or first/last output arguments when the array is empty. X/Z keys, string or wildcard indices, multidimensional arrays and concurrent updates are outside scope. No exclusions for unsupported behavior.

## clocking_event_iff / model 1

- The number of combinations satisfying the constraint is 288.
- Existing and new tests available: 12.
- Selected cases for focused execution: 12.
- Mandatory cases retained individually: 4.
- Planned 2-factor coverage: 109/109.
- Planned 3-factor coverage: 44/44.

Count iff-qualified clocking events separately from raw edges, checking sampling on accepted edges and sample retention on rejected edges. Cross guard-only changes before/after an edge, a high 1 in 33 bits, input skew and update path; compare clockvar and observer samples.

- width: 1, 8, 33。
- state: bit, logic。
- edge: posedge, negedge。
- skew: step, zero。
- update: blocking, nba。
- guard_shape: scalar, wide_low, wide_high。
- guard_timing: before, after。

Constraints: All 288 lines are valid. Use only known 0/1 guards, including 33-bit guards with a low/high bit set to 1. Warm up the clockvar to known 0 and separate guard-only changes, raw edges and later guard changes in time. Update inputs at module raw edges and capture them in an observer waiting on the cb event. Rejected edges and guard-only changes retain the previous sample. Blocking/NBA paths are controls for the same settled observations after Observed. X/Z, same-slot guard updates, output skew, programs, interface paths, multiple clocks and assertions are outside scope. No exclusions for unsupported behavior.

## class_virtual_interface / model 1

- The number of combinations satisfying the constraint is 192.
- Existing and new tests available: 13.
- Selected cases for focused execution: 13.
- Mandatory cases retained individually: 4.
- Planned 2-factor coverage: 96/96.
- Planned 3-factor coverage: 48/48.

Compare class-held virtual-interface bindings under shallow copies and class-handle assignment, checking rebinding and guarded null writes. Check saved references, source/copy bindings, successful-write counts and a guard through method/direct paths and full/modport types.

- width: 1, 8, 33。
- state: bit, logic。
- port: full, modport。
- initial: a, b。
- copy: shallow, alias。
- actor: source, copy。
- access: method, property。

Constraints: All 192 lines are valid. The 3 interfaces have the same type and tags 11/22/33. Use either the full type or one consistent modport type exposing data by ref. Shallow copies have separate virtual-interface variables; handle assignment shares the class object. Rebind either source or copy to the other interface, then null, then the original interface; observe a separately saved reference. Null is handled only by comparisons and guards, with no member dereference or write-count change. Use known values only; bit/logic are equivalence controls. X/Z, type mismatches, abnormal termination from null dereferences, inheritance, clocking, time controls and concurrent drivers are outside scope. No exclusions for unsupported behavior.

## resolved_strength_format / model 1

- The number of combinations satisfying the constraint is 180.
- Existing and new tests available: 31.
- Selected cases for focused execution: 31.
- Mandatory cases retained individually: 4.
- Planned 2-factor coverage: 87/87.
- Planned 3-factor coverage: 78/78.

Check resolved logic and strength from 2-driver contention/release and tri0/tri1 pull defaults through 3 format API families. Cross strength asymmetry, update order and polarity, checking overwrite behavior across 11 observations and isolated supply controls.

- net: wire, tri0, tri1。
- strengths: equal_weak, equal_pull, equal_strong, a_stronger, b_stronger。
- order: ab, ba。
- api: display, sformatf, swrite。
- polarity: normal, inverse。

Constraints: All 180 lines are valid. Each of the 2 continuous assignments uses the same single strength for both 0/1 logic values. Drive only known 0/1 and Z; generate X by equal-strength 0/1 contention. Compare released wire with tri0/tri1 pull defaults, separating each write and observation by 1tick. Pass the scalar net directly to the format API at all 11 observations; overwrite string results each time. Separate supply0/supply1 nets provide controls for strength formatting. Ambiguous drive strengths, L/H, numeric strength ranges, trireg, wired logic, vectors, delayed gates, strength propagation through variables and file output are outside scope. No exclusions for unsupported behavior.

## class_array_shallow_copy / model 1

- The number of combinations satisfying the constraint is 240.
- Existing and new tests available: 18.
- Selected cases for focused execution: 18.
- Mandatory cases retained individually: 4.
- Planned 2-factor coverage: 108/108.
- Planned 3-factor coverage: 60/60.

Compare class shallow copies with handle-assignment controls to distinguish independent array storage from sharing of objects referenced by element handles. Check element replacement, growth/shrinkage through the source or copy, retained element handles, constructor counts and an independent guard.

- container: fixed, dynamic, queue。
- width: 1, 8, 33。
- length: 1, 3。
- position: first, last。
- copy: shallow, alias。
- writer: source, copy。
- operation: element, resize。

Constraints: 240 of the 288 Cartesian rows are legal. Exclude only fixed-array resize because it has no meaning for this level. No rows are excluded for unsupported tool features. Each holder has a bit-vector array and a same-shaped array of class handles. Shallow copies have independent array-element storage while sharing objects referenced by their element handles. Handle assignment is the sharing control; mutate through either the source or the copy. Resize 1 to 3 or 3 to 1, checking the preserved prefix and default values of appended elements. A saved element handle retains its referenced object after replacement or shrinking. First/last positions are equivalence controls for initial length 1. X/Z, empty arrays, inheritance, rand state, covergroup, ref arguments and concurrent execution are outside scope.

## dpi_openarray_shape / model 1

- The number of combinations satisfying the constraint is 168.
- Existing and new tests available: 30.
- Selected cases for focused execution: 30.
- Mandatory cases retained individually: 4.
- Planned 2-factor coverage: 100/100.
- Planned 3-factor coverage: 72/72.

Pass fixed arrays, dynamic arrays and queues through open-array DPI formals, checking bounds and every element at each call and copyback on return. Cross argument direction, numerical traversal order, sign patterns and growth/shrinkage between calls; also check that a separate guard array is unchanged.

- actual: ascending, descending, dynamic, queue。
- direction: input, output, inout。
- length: 1, 3, 5。
- pattern: positive, mixed。
- walk: ascending, descending。
- calls: stable, resize。

Constraints: 168 of the 288 Cartesian rows are legal. Exclude dynamic-array/queue actuals for open output formals as forbidden by 7.7; exclude fixed-array resize because it does not match the meaning of this level. No exclusions for unsupported behavior. Use only 1-dimensional open arrays of int elements, resetting every element for each of 2 calls. Resize 1 to 3, 3 to 5 or 5 to 2; compare C bounds and all elements on each call and SV copyback afterward. Do not read the initial value of an output argument. C obtains a pointer for each element on each visit and does not assume contiguous whole-array layout. X/Z, empty arrays, multiple dimensions, sized formals, ref arguments, C reentry and retained handles are outside scope.

## clocking_assertion_sampling / model 1

- The number of combinations satisfying the constraint is 288.
- Existing and new tests available: 18.
- Selected cases for focused execution: 18.
- Mandatory cases retained individually: 4.
- Planned 2-factor coverage: 109/109.
- Planned 3-factor coverage: 50/50.

Observe default/explicit #1step clocking inputs in assertions at their own event and a later independent clock. Combine updates before or after sampling, blocking/NBA and independent edge polarities. Compare sampled values, Reactive live signals and action counts separately to detect erroneous resampling on the other clock.

- width: 1, 8, 33。
- state: bit, logic。
- sample_edge: posedge, negedge。
- probe_edge: posedge, negedge。
- timing: early, edge, between。
- update: blocking, nba。
- declaration: default, explicit。

Constraints: All 288 lines are valid. Clocking inputs referenced by assertions use only #1step as required by 16.5.1; compare default and explicit declarations. Sampling and evaluation clocks are separate signals, driven at times 8 and 12 in each cycle. Separate updates at times 6/8/10 from reporting at time 14. Compare the same-slot #1step value, Reactive live data and the value retained for a later independent clock. X/Z, illegal non-#1step inputs, output skew, programs, temporal operators, disable iff and simultaneous clocks are outside this model. No exclusions for unsupported behavior.

## constraint_inheritance / model 1

- The number of combinations satisfying the constraint is 96.
- Existing and new tests available: 13.
- Selected cases for focused execution: 13.
- Mandatory cases retained individually: 4.
- Planned 2-factor coverage: 70/70.
- Planned 3-factor coverage: 40/40.

Solve inherited constraints through base/derived handles across 3 class levels, comparing same-name replacement, new-name addition, pure implementation and external completion. Alternate a unique solution with a contradiction, checking initial values on first failure, retention after success, and independent success of a separate object.

- handle: base, derived。
- rule: replace, add。
- origin: concrete, pure。
- definition: inline, extern。
- sequence: sat_fail_sat, fail_sat_fail。
- width: 4, 8, 33。

Constraints: All 96 lines are valid. Across 3 inheritance levels, the middle class implements the pure constraint; a same-name leaf constraint replaces its inherited block and a new-name constraint adds a block. Successful solutions are unique and do not depend on random values or search order. A non-rand flag switches between satisfiable constraints and a contradiction; failure retains the initial values or the preceding solution. A separate object, called through the opposite static handle type, serves as a control that succeeds every time. X/Z, randc, soft constraints, constraint_mode, rand_mode and matching RNG sequences are outside the model. No exclusions for unsupported behavior.

## dpi_nba_capture / model 1

- The number of combinations satisfying the constraint is 144.
- Existing and new tests available: 18.
- Selected cases for focused execution: 18.
- Mandatory cases retained individually: 4.
- Planned 2-factor coverage: 81/81.
- Planned 3-factor coverage: 48/48.

Combine DPI input/output/inout, scheduling the NBA before or after the call, and the same or a different array element. Check width, signedness and bit/logic conversion to int, immediate copyback, changes to indices and values after scheduling, and every element in Postponed and at the next time, to verify NBA value and destination capture.

- direction: input, output, inout。
- order: nba_first, dpi_first。
- actual: same, other。
- width: 8, 32, 65。
- signedness: unsigned, signed。
- state: bit, logic。

Constraints: All 144 lines are valid. Use only statically allocated elements of a fixed-size array. Pass known values to the DPI int formal and observe input width/sign conversion and copyback immediately after return. Order NBA scheduling and the DPI call in one process, then change the indices, right-hand side inputs and original element after scheduling. Do not read the initial value of an output argument. X/Z, open arrays, reentry from C into SV, time-consuming DPI tasks and competing processes are outside this model. No exclusions for unsupported behavior.

## aggregate_event_lifetime / model 1

- The number of combinations satisfying the constraint is 432.
- Existing and new tests available: 18.
- Selected cases for focused execution: 18.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 123/123.
- Planned 3-factor coverage: 54/54.

Compare aggregate event identity after automatic task return, alias release and delayed registration with independent calls, copied payloads and wake times.

- storage: scalar, struct, nested。
- capture: direct, copy。
- calls: 1, 2, 3。
- release: before_arm, after_arm, after_wake。
- trigger: blocking, nba。
- order: forward, reverse。
- listeners: 1, 2。

Constraints: All 432 lines are valid. Each automatic task owns a fresh event and payload; children wait 2 ticks after the owner returns. Scalar storage is a control; flat and nested structs distinguish member access from whole-structure copying. After copying, rebind the original event to noise and change its payload. Clear the caller alias to null before registration, after registration or after wakeup, while retaining a trigger alias until all wakeups finish. Place registration, release, triggers and observations in separate ticks. Null waits, triggered, GC timing, physical memory reclamation, delayed nonblocking triggers and ref arguments are outside scope. No exclusions for unsupported behavior.

## sv_dpi_array_queries / model 2

- The number of combinations satisfying the constraint is 832.
- Existing and new tests available: 16.
- Selected cases for focused execution: 16.
- Mandatory cases retained individually: 7.
- Planned 2-factor coverage: 176/176.
- Planned 3-factor coverage: 63/63.

Compare SV/DPI-C queries of the same actual through dimension mapping, normalized packed ranges, each dimension range and increment, and shape refresh on every call.

- rank: 1, 2, 3。
- bounds: up, down, mixed。
- origin: neg, pos。
- extent: one, varied。
- width: 4, 33。
- formal: sized, open。
- packed: normal, offset。
- calls: same, switch。
- query: literal, variable。

Constraints: 832 of the 1152 rows are legal. Rows that declare the same ranges under different values of bounds are unified into one. Only down is legal when every dimension has 1 element and packed is normalized; only up and down when every dimension has 1 element and packed has an offset; only up and down for 1 dimension with a normalized packed range. Use 1/2/3 fixed unpacked dimensions and a packed dimension of bit; query the same actual through SV and DPI-C. Distinguish normalized and offset ranges of the packed actual. C dimension 0 is the normalized packed range; positive dimensions retain the actual unpacked ranges. The switch case changes actual arguments and ranges; only open packed also changes width between 4 and 33. Sized packed keeps its width. Singleton increment is 1 regardless of direction. Dynamic, queue or empty arrays, X/Z, element values or copyback, sized unpacked, invalid dimensions, C callbacks and retained handles are outside scope. No exclusions for unsupported behavior.

## sdf_conditional_paths / model 1

- The number of combinations satisfying the constraint is 288.
- Existing and new tests available: 18.
- Selected cases for focused execution: 18.
- Mandatory cases retained individually: 7.
- Planned 2-factor coverage: 109/109.
- Planned 3-factor coverage: 46/46.

Compare SDF conditions, annotation scope, replacement/addition and rise/fall delays. Use sibling instances and separate outputs as controls; observe values, change counts and last-change times.

- path: plain, cond, else。
- mode: absolute, increment。
- profile: balanced, rise, fall。
- scope: cell, parent。
- target: v, g。
- first: high, low。
- guard: same, opposite。

Constraints: All 288 lines are valid. Annotate IOPATH/COND/CONDELSE 1 time using one SDF file. ABSOLUTE replaces the delay; INCREMENT adds to the default rise/fall delay. Select only one of 2 instances; the other instance and a separate output of each are controls. Change selects 2 ticks before the input transition. All delays are positive even numbers up to 14; input transitions are 20 ticks apart and observations occur 1/3/5/7/9/11/13/15 ticks after each transition. Short pulses, X/Z, edge-qualified paths, equivalent condition expressions, repeated annotations, min/typ/max, timescale conversion, INTERCONNECT and TIMINGCHECK are outside scope. No exclusions for unsupported behavior.

## checker_assertion_sampling / model 1

- The number of combinations satisfying the constraint is 1296.
- Existing and new tests available: 27.
- Selected cases for focused execution: 27.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 174/174.
- Planned 3-factor coverage: 63/63.

Compare checker and module reference decisions, sampled values, Reactive values and execution times. Vary connection forms and placement; observe independence of 2 instances and output-argument propagation.

- width: 1, 8, 33。
- home: module, interface。
- connection: positional, named, wildcard。
- timing: before, edge, after。
- update: blocking, nba。
- edge: posedge, negedge。
- clocking: explicit, default。
- predicate: nonzero, zero, parity。

Constraints: All 1296 lines are valid. Place static checkers in 2 module/interface instances and pass the same actuals to separate module reference assertions. Observe only checker output arguments; do not use hierarchical references into checker internals. The 2 clocks occur at 8/12 within each period; update data 2 ticks before, on the clock or 2 ticks after, then observe at 16. Use 6 known-data periods and a complementary second instance. Compare Preponed samples and Reactive action observations. X/Z, procedural checkers, bind, checker procedures, free variables, output NBA, disable iff, multicycle properties, history functions and programs are outside scope. No exclusions for unsupported behavior.

## program_assertion_attempts / model 1

- The number of combinations satisfying the constraint is 648.
- Existing and new tests available: 27.
- Selected cases for focused execution: 27.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 138/138.
- Planned 3-factor coverage: 75/75.

Compare each program and module-reference clock attempt using plain predicates and overlapped/nonoverlapped implication. Distinguish vacuous successes from pending attempts, observing decision counts and completion-time sampled-value sums through output arguments.

- width: 1, 8, 33。
- property: plain, overlap, next。
- timing: before, edge, after。
- update: blocking, nba。
- edge: posedge, negedge。
- connection: positional, named, wildcard。
- ticks: 3, 5。

Constraints: All 648 lines are valid. Pass the same inputs to 2 instances each of a program and module reference. Programs have no initial procedures and are never entered through external hierarchical references. Clocks occur at 8/12 in each 20-tick period; inputs update 2 ticks before, on, or 2 ticks after the clock. For plain predicates and overlapped/nonoverlapped implication, compare pass/fail counts including vacuous successes and sums of action-time sampled values at tick 16. Do not count a final next-cycle attempt before it completes. X/Z, disable iff, history functions, program procedures and termination, clocking blocks, checkers, bind, multiclock properties and action controls are outside scope. No exclusions for unsupported behavior.

## container_coverage_sampling / model 1

- The number of combinations satisfying the constraint is 1056.
- Existing and new tests available: 33.
- Selected cases for focused execution: 33.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 172/172.
- Planned 3-factor coverage: 79/79.

Sample size and first/last values around array/queue changes; compare live/argument binding, empty guards, hit thresholds and separate target/control bin histories.

- container: fixed, dynamic, queue。
- operation: overwrite, reverse, replace, clear。
- sampling: before, after, both。
- binding: live, arguments。
- position: first, last。
- threshold: 1, 2。
- guard: all, nonempty。
- length: 1, 3。

Constraints: Of 1152 rows, excluding 96 fixed-array clear rows leaves 1056 legal rows. Containers hold known int elements indexed from 0, with initial length 1/3. After a whole-container copy to a same-type control, update only the target through 3 stages. Sample 2 times before, after or on both sides of each change; observe size, first/last value and individual coverpoint percentages after each call. Use -1 for an empty container value without reading an element. The nonempty guard suppresses only empty samples. Compare live references and sample arguments, including at_least 1/2. Fixed-array length and reversal at length 1 are unchanged controls. X/Z, concurrent updates, event-driven sampling, cross bins, type aggregation, ref arguments to get_inst_coverage, start/stop, automatic bins and default/ignore/illegal bins are outside scope. No exclusions for unsupported behavior.

## deferred_disable_reports / model 1

- The number of combinations satisfying the constraint is 720.
- Existing and new tests available: 31.
- Selected cases for focused execution: 31.
- Mandatory cases retained individually: 10.
- Planned 2-factor coverage: 151/151.
- Planned 3-factor coverage: 92/92.

Compare disable scope and immature deferred reports with sibling/separate-process controls, input capture and side effects, live action data, ordinary control transfer and retained report history.

- scope: none, assertion, outer, inner, task。
- directive: assert, assume, cover。
- cancel: odd, even。
- predicate: alternating, inverse, positive。
- sibling: before, after。
- argument: variable, function。
- payload: stable, change。

Constraints: All 720 lines are valid. Use observed deferred assert/assume/cover # 0; evaluate the worker every 10 ticks and a separate-process control 2 ticks later, observing after another 1 tick. A label cancels only its target; the outermost worker scope cancels all immature reports of that process. Disabling an inner block or task does not remove reports. Disable on odd/even activations across 3 iterations, observing ordinary control transfer separately from previously reported history. Input arguments capture values on registration; argument-function side effects remain even when a report is cancelled. Read live data in the report function in Reactive. The cancel factor is an equivalent-result control for none. Final/Postponed, always_comb, flush on resumption, multiple activations in one time slot, task outputs/ref arguments, NBA, assertion controls and X/Z are outside scope. No exclusions for unsupported behavior.

## event_rebinding / model 1

- The number of combinations satisfying the constraint is 648.
- Existing and new tests available: 27.
- Selected cases for focused execution: 27.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 138/138.
- Planned 3-factor coverage: 69/69.

Rebind static events before task calls, before wait registration and after registration, then check input copies versus ref/direct references, retention of registered waits, multiple and late waiters, independent aliases and values observed in Active/NBA.

- home: module, interface, package。
- passing: direct, input, ref。
- rebind: before_call, before_arm, after_arm。
- trigger: blocking, nba。
- aliases: single, chain。
- order: old_new, new_old。
- listeners: 1, 2, 3。

Constraints: All 648 lines are valid. Using static life events, we separate call at time 2, standby registration at time 4, and recoupling at time 1/3/5. Input copies the handle at call, and ref and direct reference use the value at standby registration. The registered @ waits for the original synchronous object even after re-association. The null is used only for assignment, comparison, and null triggers after all waiting is completed. Waiting for null, triggered, wait_order, automatic event recovery, and the re-association of the same tick and registration competition are excluded. No exclusions for unsupported behavior.

## clocking_named_event / model 1

- The number of combinations satisfying the constraint is 192.
- Existing and new tests available: 24.
- Selected cases for focused execution: 24.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 100/100.
- Planned 3-factor coverage: 40/40.

Notify waiters through a named event after clocking input sampling, comparing sampled and live values immediately after notification and after the live signal changes. Cross input skew, edge, update mode, notification mode, listener count and width; also observe spurious wakeups from another event and rearming across repetitions.

- width: 1, 32, 33, 64, 65, 129。
- skew: step, zero。
- edge: posedge, negedge。
- update: blocking, nba。
- trigger: blocking, nba。
- listeners: 1, 2。

Constraints: All 192 lines are valid. Use only known values and notify waiters through a named event after each clock. Change only the live signal on the next tick; observe sampled and live values separately immediately after notification and two ticks later. Trigger a distinct event between periods to detect spurious wakeups. Waiter ordering within a tick, distinguishing notification regions, X/Z, event rebinding, virtual interfaces, output skew and programs are outside scope. No exclusions for unsupported behavior.

## deferred_argument_capture / model 1

- The number of combinations satisfying the constraint is 368.
- Existing and new tests available: 29.
- Selected cases for focused execution: 29.
- Mandatory cases retained individually: 7.
- Planned 2-factor coverage: 145/145.
- Planned 3-factor coverage: 71/71.

Compare deferred value and static-reference arguments with registration-time captures, report-time live values and width conversions. Cross functions/tasks, report regions, update modes, widths and signedness, also observing argument-evaluation side effects and execution time.

- width: 1, 32, 33, 64, 65, 129。
- sign: unsigned, signed。
- passing: input, constref。
- formal: same, narrow, wide。
- routine: function, task。
- queue: observed, final。
- update: blocking, nba。

Constraints: Use equivalent-type static variables for const ref, restricting formal to same. Exclude narrow at width one because it cannot yield a positive formal width. All remaining rows are legal. Use three known-value frames; capture input arguments at registration and read references and live values at reporting. Final report actions only display and do not write static variables in Postponed. Automatic ref actuals, dynamic actual selection, output arguments, cancellation, flushing and X/Z are outside scope. No exclusions for unsupported behavior.

## generated_enum_navigation / model 1

- The number of combinations satisfying the constraint is 1056.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 181/181.
- Planned 3-factor coverage: 110/110.

Generate iterations and branches determine enum widths and value tables, observed through signedness, declaration order and next/prev counts. Two starting states and reads after other elements operate and at idle also check independent values and retained copies.

- width: 1, 32, 33, 64, 65, 129。
- sign: unsigned, signed。
- form: if, case。
- encoding: dense, high, descending。
- count: 2, 3。
- method: next, prev。
- step: zero, one, cycle, beyond。

Constraints: Restrict count to two at base width one because its narrowest generated type cannot represent three distinct members. All other rows are legal; none is excluded because of unsupported behavior. Two instances choose opposite branches, each containing two generated elements. Local width adds genvar and the branch value to base width; branch one rotates the declaration-order values by one. Each case starts at both first and last and reads state after other elements operate and again at idle. X/Z members, nonmember values, incompatible assignments, negative counts, config and defparam are outside scope.

## package_nba_capture / model 1

- The number of combinations satisfying the constraint is 1296.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 183/183.
- Planned 3-factor coverage: 126/126.

Two modules sequentially reserve NBAs on one package variable, crossing reference spellings, array indices, delays and state types. Compare captured values and targets, reservation order, alias reads and retained neighbors/other packages in Active and after NBA updates.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- value: known, x, z。
- access: qualified, wildcard, explicit。
- storage: scalar, up, down。
- timing: now, delayed。
- order: a_b, b_a。

Constraints: All rows are legal; none is excluded for unsupported behavior. The same initial thread calls automatic tasks in two modules sequentially, defining NBA reservation order. Targets are static package variables; inputs and indices change after reservation, and updates follow task return. Controls are a probe using another reference spelling, a neighboring element and a same-named variable in another package. Ascending arrays use negative indices; descending arrays use nonzero indices. Ordering of independent concurrent writers, dynamic arrays, real values, nets, force and VPI are outside scope.

## package_change_observers / model 1

- The number of combinations satisfying the constraint is 2592.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 225/225.
- Planned 3-factor coverage: 122/122.

Checks multiple event and wait observers of the same package variable and always_comb reading an external reference inside a function. Observes whole-word and least-significant-bit sensitivity, X conditions, notifications and wake history across repeated writes, neighbors and another package.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- value: known, x, z。
- access: qualified, wildcard, explicit。
- storage: scalar, up, down。
- update: blocking, nba。
- event: full, lsb。
- wait: logical, case。

Constraints: All rows are legal; none is excluded for unsupported behavior. Initialization at time zero, observer registration at time one and the first change at time five avoid registration races. Two observer modules read the same package variable; the control reads an identically named variable in another package. Events count changes to the whole word or its least significant bit; always_comb follows external references inside a function. A wait using logical or case equality to zero completes once; the current condition and retained wake history are read separately. Checks also cover negative ascending and nonzero descending array indices, repeated writes, neighbors and later control updates. Variable observer indices, classes, dynamic arrays, ordering between independent writers and direct X-to-Z transitions are outside scope.

## class_method_package_lookup / model 1

- The number of combinations satisfying the constraint is 3264.
- Existing and new tests available: 34.
- Selected cases for focused execution: 34.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 244/244.
- Planned 3-factor coverage: 110/110.

Check resolution of method-local imports, class properties and same-named declarations in the enclosing module. Cross width, signedness, state type, function/task and retained versus rebound handles; observe updates and retention separately for shared package values, individual objects and another method.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- signed: u, s。
- relation: narrow, same, wide。
- value: known, x, z。
- access: wildcard, explicit, qualified, enclosing。
- routine: function, task。
- alias: keep, replace。

Constraints: The package width is one bit narrower than, equal to or one bit wider than the result width. Exclude only zero-width packages. Place explicit or wildcard imports inside methods, never directly in class scope. Qualified access reads the package directly; enclosing access has no inner import and reads the same-named class property. Also observe the enclosing module wildcard import, another method and an independent object. One initial process successively creates aliases, updates properties and packages, rebinds a handle, updates the retained alias, advances the outer package and independent object, and recovers known values. Input and result use the same bit / logic state type and signedness. Inheritance, static methods, shallow-copy construction, null handles, concurrent calls, timing controls, GC, mixed signedness and direct imports in class scope are outside this model. Do not exclude rows for simulator limitations.

## generated_subroutine_binding / model 1

- The number of combinations satisfying the constraint is 2304.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 228/228.
- Planned 3-factor coverage: 112/112.

Declare arrays and subroutines with per-generated-scope types and ranges; check default-argument binding and reevaluation. Observe function/task input/output conversions, call order, calls after external updates, and retention of neighbors and other scopes.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- sign: u, s。
- form: if, case。
- argument: default, explicit。
- routine: function, task。
- order: forward, reverse。
- value: known, x, z。
- range: up, down。

Constraints: All rows are legal; none is excluded for unsupported behavior. Use two instances, each with two generated elements. genvar and conditional branches determine local widths, array ranges including negative/nonzero indices, and update constants. Default arguments read the current array element in the declaring scope on each call; explicit arguments pass the caller value. Every case runs a known-value phase followed by a known-value or X/Z phase. After every call, observe array elements, neighbors and typed results in every scope. Also check a mid-run external update followed by calls, a neighbor-only update followed by a call, and final retention. One initial process makes the calls; timing controls, recursion, ref arguments, concurrent calls and dynamic arrays are outside scope. Cases using X/Z inputs specify fourstate even for conversion into bit types.

## class_conditional_return / model 1

- The number of combinations satisfying the constraint is 1296.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 183/183.
- Planned 3-factor coverage: 135/135.

Compare conditional selection, update targets and early returns through direct class calls and base handles. Observe X/Z behavior of if/case and conditional expressions, typed-result sign extension, retained aliases and object independence after rebinding.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- sign: u, s。
- dispatch: direct, virtual, nonvirtual。
- control: if, case, conditional。
- value: known, x, z。
- alias: keep, rebind。

Constraints: All rows are legal; none is excluded for unsupported behavior. Two derived objects distinguish direct calls from virtual and nonvirtual base-handle calls. If and ordinary case take the false/default path for X/Z conditions; the conditional operator merges each bit. Run a known-input phase and a known/X/Z phase; keep the selector logic even for bit data. Capture the returned value before updating only the receiver data; statements after the early return must not execute. After each call observe both objects, a retained alias, wider result variables and invocation counts. Check external updates, handle rebinding, guard-only writes, repeated calls and final retention. Use one initial process and functions that consume no time. Recursion, ref, null, concurrency, GC, property hiding, super and mixed-sign arithmetic are outside scope.

## generated_process_loop_transfer / model 1

- The number of combinations satisfying the constraint is 6912.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 293/293.
- Planned 3-factor coverage: 160/160.

Check each generated process’s array scan and break/continue with visited/kept counts, weights and full-width results. Observe one scope’s input change, a separate guard update, rising-edge rearming and state retention after falling edges and during idle.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- value: known, x, z。
- loop: for, while, repeat。
- transfer: break, continue。
- hit: head, middle, tail, miss。
- form: if, case。
- range: up, down。
- count: 1, 3。

Constraints: All rows are legal; no support-based exclusions are applied. Two module instances each contain two generated elements with independent posedge processes, local types, arrays and counters. Branches and genvar determine local widths and array ranges. For/while/repeat scan the same logical positions, using low-bit case inequality against 0 for break/continue. While/repeat advance the index before branching, so continue cannot prevent termination. Head/middle/tail positions reverse in odd scopes and rotate once in the recovery phase. Equivalent positions at length one are retained. Each known, known/X/Z and known-recovery phase triggers twice, changing one scope input and another scope guard between triggers. Check retention after falling edges and during idle. Signed arithmetic, foreach, dynamic arrays, NBA, named disable, concurrent writers and variable hierarchy indices are outside scope. X/Z inputs retain fourstate metadata even when converted into bit storage.

## interface_array_query_walk / model 1

- The number of combinations satisfying the constraint is 4608.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 274/274.
- Planned 3-factor coverage: 96/96.

Interface-local array queries determine the scan start, count, direction and typed result. Check every element, both dimension bounds, singletons, independent-instance retention and repeated calls after input changes.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- value: known, x, z。
- bounds: up, down。
- origin: negative, positive。
- length: one, three。
- query: default, explicit。
- routine: function, task。
- order: ab, ba。
- packed: up, down。

Constraints: All rows are legal; no support-based exclusions are applied. The two interfaces have different widths, lengths, index origins and directions. The first has width W and length 1/3; the second has width W+2 and length 2/4 with the opposite direction. The packed ranges also have opposite directions and nonzero origins. An automatic function/task inside the interface uses $left / $size / $increment to scan logical positions, computing an order-sensitive full-width checksum with left shifts and XOR. A singleton has increment 1. Distinguish omitted dimensions from explicit dimension 1 and observe every query on packed dimension 2 as well. In known, known/X/Z and known-recovery phases, observe both instances after every call. Update only one last element and the other guard, then call again in reverse order. Store returns and output copyout into width-W+4 logic results. X/Z conversion into bit also retains fourstate metadata. Signed arithmetic, interface ports, modports, virtual interfaces, dynamic arrays, concurrent calls and timing controls are outside scope.

## generated_constant_expression_shape / model 1

- The number of combinations satisfying the constraint is 6912.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 297/297.
- Planned 3-factor coverage: 132/132.

Separate constant-expression operand signs, assignment-context width and result declaration sign; check generated branches, counts and widths. Observe $bits-driven shape, full-width data in each generated element, independent-instance retention and X/Z followed by known recovery.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- value: known, x, z。
- left_sign: s, u。
- right_sign: s, u。
- result_sign: s, u。
- context: same, wide。
- operation: add, xor, conditional。
- form: if, case。
- binding: named, positional。

Constraints: All rows are legal; no support-based exclusions are applied. The two modules use SELECT values 0/1; constant A has only its high bit set to 1 or value 1, while every bit of B is 1. Both operands have the base width and independently chosen signedness. Store the addition, XOR or conditional result in a typed localparam of the base width or one bit wider. Sign-extend the expression only when both operands are signed, independently of the result declaration’s signedness. The stored negative test selects if/case generate; high and low bits determine a generated count from 1 to 4. The remainder of $bits determines generated width, which genvar varies further. Every element has independent raw, guard and continuous-assignment result words. Observe every element in known, known/X/Z and known-recovery phases, updating only one first input and the other instance’s last guard. Use X/Z only in runtime stimulus; constant expressions and generate conditions remain known. Conversion into bit also retains fourstate metadata. Configuration, defparam, undefined hierarchy references, dynamic generate indices and signed runtime arithmetic are outside scope.

## formatted_scan_partial_write / model 1

- The number of combinations satisfying the constraint is 5760.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 292/292.
- Planned 3-factor coverage: 142/142.

Check scan stopping and successful writes through return counts, full words and retention outside part-selects. Observe runtime formats using $bits, character-count field widths, known ASCII X/Z digits and destination conversion.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- value: known, x, z。
- radix: bin, hex。
- outcome: all, long_first, bad_second, empty。
- target: whole, plus, minus。
- field: target, word。
- placement: low, high。
- format: literal, runtime。

Constraints: Use low as the representative placement when whole-target scans do not use that factor. All remaining rows are legal; no support-based exclusions are applied. The two destination widths are W and W+1; guarded storage words have width W+7. Place part-selects in low or high positions and distinguish +: from -:. Derive the first format field width from $bits of the target or guarded word and use it as the maximum character count. For hexadecimal fields, character count differs from bit count. Literal formats embed the same width at generation time; runtime calls pass the actual format variable. Distinguish a literal mismatch after the first success, second-conversion failure, empty input and complete success. Only successful conversions write; retain later destinations and unselected bits. In known, known/X/Z and known-recovery phases, make a trial and a fully successful followup while retaining history. Supply X/Z as known ASCII digits and retain fourstate metadata even for conversion into bit storage. Variable select indices, suppressed conversions, special whitespace rules, reals, file I/O and concurrency are outside scope.

## program_task_frame_lifetime / model 1

- The number of combinations satisfying the constraint is 3456.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 249/249.
- Planned 3-factor coverage: 100/100.

Check overlapping automatic task locals and output/inout copying across program termination scope and return methods. Observe suppressed copies on cancellation, the surviving peer program, sign extension, neighboring array elements and recall history.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- value: known, x, z。
- sign: u, s。
- mode: output, inout。
- storage: scalar, element。
- stop: before, between, natural。
- completion: end, return。
- order: ab, ba。

Constraints: All rows are legal; no support-based exclusions are applied. Two independent programs each overlap two automatic task calls. Calls start at 1/3, return at 7/11, and external inputs and actuals change at 5. Apply $exit only to the target program at 6 or 9, retaining a natural-completion control. Keep output/inout formals and local words private to each call; copy out only on normal endtask or return. Actuals are 3-bit-wider logic words; observe sign extension and unselected elements of fixed arrays [2:4]. Reset to known values at 12; surviving programs call the same task again and return at 13. Only the module observes output, avoiding observation-order dependence at program write times. The counterpart program initial waits until 20; the module finishes explicitly at 15. Implicit global completion is outside the main scope. Ref arguments, variable indices, NBA, join_none, recursion, concurrent same-tick writers and static tasks are outside the main scope. Retain fourstate metadata even when input X/Z converts into bit.

## package_array_query_scope / model 1

- The number of combinations satisfying the constraint is 3456.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 249/249.
- Planned 3-factor coverage: 118/118.

Function-local imports and qualified references select query operands, determining scan start, count, direction and full-width accumulation. Check target array types, every element and history after updating the unselected package and local namesakes.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- value: known, x, z。
- bounds: up, down。
- origin: negative, positive。
- length: one, three。
- binding: explicit, wildcard, qualified。
- source: first, second。
- query: default, explicit。

Constraints: All rows are legal; no support-based exclusions are applied. Two packages contain same-named fixed arrays with different widths, lengths, origins and directions. Each module also has a local namesake array with a different width and length. An explicit import, wildcard import or qualified reference inside an automatic function selects the target package. $left / $size / $increment determine scan start, count and direction; left shifts and XOR accumulate every bit. Observe omitted and explicit dimension 1, packed dimension 2, and $bits / $dimensions / $unpacked_dimensions. Retain two callers and previous results across known, known/X/Z and known-recovery phases. Call again after updating the unselected package, then update only the selected package and both modules’ local arrays. After each operation observe every array element, typed results, calls, visits, weighted indices and terminal indices. X/Z conversion into bit also retains fourstate metadata. Export, dynamic arrays, signed arithmetic, tasks, timing and concurrent calls are outside scope.

## named_event_loop_transfer / model 1

- The number of combinations satisfying the constraint is 2016.
- Existing and new tests available: 36.
- Selected cases for focused execution: 36.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 223/223.
- Planned 3-factor coverage: 140/140.

Cross break/continue with registration order in event-consuming for loops, checking receive and retention history. Observe same-slot triggered versus edge waiting, NBA dispatch, independent events and rearming after cancellation.

- width: 1, 32, 33, 64, 65, 129。
- state: bit, logic。
- value: known, x, z。
- waiting: edge, triggered。
- arm: early, late。
- trigger: blocking, nba。
- flow: all, skip, stop。
- pivot: first, middle, last。

Constraints: Represent the unused pivot by middle in all rows: remove 576 duplicates from 2592 Cartesian rows, leaving 2016 legal rows. Use two static named events without copying or rebinding event values. Trigger the target at 2/8/14/20 and the control at 5/11/17/23. Assign the payload before triggering. For late rows, create the waiter with join_none after the first trigger statement; the parent’s timed suspension starts it in the same tick. An edge wait does not retain past triggers; a triggered wait detects a trigger in the same time slot. A bounded four-iteration for loop continues or breaks once, advancing 1 tick before rearming. Observe 2 ticks after each trigger, avoiding same-tick observation and child rearming. Cancel remaining children at 26, create fresh waiters at 28, and check known recovery inputs at 30/33. Retain every saved word, receive time, retention mask, accumulator and count, displaying X/Z before conversion into bit too. No exclusions for unsupported behavior. Dynamic events, null, ref, delayed triggers, simultaneous triggers and GC are outside scope.

## time_scope_delay / model 1

- The number of combinations satisfying the constraint is 8064.
- Existing and new tests available: 48.
- Selected cases for focused execution: 48.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 291/291.
- Planned 3-factor coverage: 136/136.

Set the time scope of a task delay by a declaration, \`timescale , $unit or nesting, and add settings that must lose. Compare the scaling and rounding of the delay with the caller's scope through reads of $time , $stime , $ realtime and %t.

- binding: keyword, slash, directive, unit_scope, nested。
- container: module, interface, package。
- unit: 1us, 10ns, 100ps。
- precision: same, tenth, milli。
- delay: real, suffix, fine, argument。
- rounding: exact, down, tie, up。
- caller: coarser, finer。
- control: statement, nba。

Constraints: Only the nested rows of a package are excluded, because packages cannot nest. Do not exclude rows for simulator limitations. The time scope of a task with a delay comes from a declaration, \`timescale , the timeunit of $unit or inheritance by nesting. A \`timescale and a timeunit of $unit that must lose turn a precedence error into different output. The caller has another time unit, so the same number waits a different time. Values round down, tie exactly in binary, round up or need no rounding at the digit of the precision. Reads of $time , $stime , $ realtime and %t are observed in both scopes after each step. Ties of $time , $timeunit , $printtimescale , programs and class methods are outside the scope.

## literal_context_extension / model 1

- The number of combinations satisfying the constraint is 6552.
- Existing and new tests available: 66.
- Selected cases for focused execution: 66.
- Mandatory cases retained individually: 8.
- Planned 2-factor coverage: 303/303.
- Planned 3-factor coverage: 148/148.

Carry literals of varied base, sign, digit count and leading digit directly, by a localparam , by macro tokens and by a continuous assignment. Observe every bit of the left padding and truncation, the extension by expression context, the target width and the conversion to bit .

- base: b, o, d, h, fill。
- sign: unsigned, signed。
- fit: narrow, exact, truncate, unsized。
- top: zero, one, x, z。
- context: assign, add_signed, add_unsigned, cond, negate, ashr。
- target: logic, signed, bit。
- width: 8, 33, 65。

Constraints: Forms outside the grammar are excluded: an unbased literal with s or a size, and base 10 with x or z among several digits. An unsized number above 32 bits has an implementation-defined width, so all digits stay within 32 bits. A right shift of an unsized number led by x or z is excluded, because its width shows in the result. An unsized unsigned number led by x or z extends to the width of the expression with that value ( 5.7.1 , Example 4 ). The same literal is written directly in an initial procedure, held by an untyped localparam , expanded from three macro tokens and used in a continuous assignment. A localparam takes the literal's own width, so an unbased unsized literal widens as 1 bit. A bit target converts X and Z to 0 . The net of a continuous assignment is observed with its 4 values. The $bits of an unsized number is only at least 32 , so it is not observed.

## gate_array_connection / model 1

- The number of combinations satisfying the constraint is 4464.
- Existing and new tests available: 51.
- Selected cases for focused execution: 51.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 278/278.
- Planned 3-factor coverage: 135/135.

Connect ascending and descending vectors, part-selects, concatenations and scalars to an array of 4 gates, and check the bit mapping. Through changes from known values to X or Z and back, read the truth table and the rise, fall and turn-off delay of each output at half times.

- gate: and, xnor, not, bufif1, nmos。
- range: down, up, offset。
- output: whole_down, whole_up, part, concat。
- input: whole_down, whole_up, concat, scalar。
- control: scalar, vector, none。
- delay: none, one, two, three。
- value: known, x, z。

Constraints: A not gate has no second input. Three delays are allowed only on bufif1 and nmos. Do not exclude rows for simulator limitations. Terminals are ascending or descending vectors, part-selects, concatenations or scalars; one of the single-instance width is shared by all instances, and otherwise the instance of the right-hand index takes the LSB of the expression. Inputs go from known values to values with the X or Z of the row, then back to known values. Changes are far apart compared with the delays, and the final output value and its delay come from the tables of the standard. Reads happen at half times, which no output event shares, and observe every bit. The standard does not define an output before its first delay ends, so the first phase is read after every output settles. Pulses shorter than a delay are not used, because Clause 28 has no rule for them. The strengths of %v are left to the strength model.

## macro_expansion_context / model 1

- The number of combinations satisfying the constraint is 7679.
- Existing and new tests available: 114.
- Selected cases for focused execution: 114.
- Mandatory cases retained individually: 9.
- Planned 2-factor coverage: 463/463.

Cross the form of the macro definition, the parentheses of its body and the actual argument with 11 contexts and with where the definition sits in the compilation unit. It expands as text, so the values show how an outer operator and a low-precedence argument bind.

- form: function, object, omit, empty, second, late, actual, lines, paste, string, quote。
- body: bare, wrap, twice。
- actual: simple, low, brace, cond。
- context: assign, case, func, show, pkg, ifc, gen, cls, fork, dim, member。
- arrange: unit, other, same, redefine, undef, elsif, ifndef。

Constraints: A low-precedence actual argument goes into a body with parentheses, a body without them or a body using the formal twice, and the values show how it binds with the outer operator. A comma in an actual argument stays inside braces. An identifier built by token pasting takes only a simple argument, and a string built by stringification appears only where it is displayed. The inner macro is defined after the outer one, to show that expansion uses the definition at the point of use. A definition sits at the top of the compilation unit, in another module or in the element that uses it, or is chosen by redefinition, undef, elsif or ifndef. A branch that is not chosen holds an undefined macro and an unmatched keyword, but stays lexically correct. __LINE__ and __FILE__ are left to other tests. Do not exclude rows for simulator limitations.

## force_release_visibility / model 1

- The number of combinations satisfying the constraint is 2160.
- Existing and new tests available: 72.
- Selected cases for focused execution: 72.
- Mandatory cases retained individually: 8.
- Planned 2-factor coverage: 228/228.
- Planned 3-factor coverage: 72/72.

Force a variable, a continuous assignment, assign, a net, a part-select, a wor net or a concatenation, and change the driver and the right-hand signal during and after it. Read the value of each step with $display , $strobe , $monitor , @ or a bit query function.

- target: var, cont, pca, net, part, wor, vcat, ncat。
- rhs: const, unknown, expr。
- during: hold, driver, source。
- write: blocking, nba。
- observer: display, strobe, monitor, event, query。
- site: direct, task, hier。

Constraints: The left-hand side is a variable, a variable driven by a continuous assignment, a variable under assign, a net, a part-select of a net, a wor net with several drivers, or a concatenation of variables or of nets. A bit-select or part-select of a variable is not used, because the standard forbids it. The driver and the right-hand signal change during the force, and the driver changes again after the release. The standard does not say whether $monitor displays when it starts, so a value changes at that same time and a display is certain. An @ observer reports only from time 1 on, to avoid the race at time 0 . A read right after a release is used only where the standard gives the result: a net, which changes at once, and a variable, which does not change. Reads happen at other times than writes. Do not exclude rows for simulator limitations.

## implicit_sensitivity_update / model 1

- The number of combinations satisfying the constraint is 630.
- Existing and new tests available: 61.
- Selected cases for focused execution: 61.
- Mandatory cases retained individually: 25.
- Planned 2-factor coverage: 177/177.

Vary the form read by always_comb , always_latch , @* and a continuous assignment, and write to parts that are read and parts that are not. The number of evaluations and the output values show how the longest static prefix and reads inside a function work.

- process: comb, latch, star, assign, netdecl。
- read: plain, element, index, member, packed, part, fnarg, fnglobal, cond, concat。
- change: read, unread, same, second, index。
- writer: blocking, nba, task。

Constraints: Evaluations of always_comb and always_latch are counted by a $display in the body, and the values of all forms are read at another time. always @* and a continuous assignment show no count of evaluations, so only their values are read. Initial values come from declaration initializers, to avoid races at time 0 . Each step writes one variable. Only always_comb includes what a function reads; always @* and a continuous assignment react only to its arguments. With a variable index, the longest static prefix is the whole array, so a change to another element also reevaluates. Do not exclude rows for simulator limitations.

## interface_member_expression / model 1

- The number of combinations satisfying the constraint is 2940.
- Existing and new tests available: 49.
- Selected cases for focused execution: 49.
- Mandatory cases retained individually: 7.
- Planned 2-factor coverage: 264/264.

Read a member that is signed 8 bits, unsigned 8 bits or signed 4 bits wide through a port, a modport, a generic port, an array element or a hierarchical name. Check division, arithmetic shift, comparison, unary minus and multiplication, and the shared update through the control of statements and imported tasks.

- path: port, modport, generic, element, hier。
- decl: s8, u8, s4。
- expr: div, shift, mixed, part, cmp, neg, mul。
- stmt: if, case, repeat, while, for, do, foreach。
- update: direct, compound, task, inside。

Constraints: v holds the same bits 8hfa (ha for 4 bits), declared signed 8 bits, unsigned 8 bits or signed 4 bits, and is read through an interface port, a modport, a generic interface, an element of an array of interfaces or a hierarchical name. The width and sign of an expression do not change with the path; the declared type and the rules of the operators decide them. A direct assignment, a compound assignment, a task the modport imports (taking the value as an argument) and a task computing the expression inside the interface give the same result. The control of a statement reads n of the interface through the path, and every update decreases n by 1 . repeat evaluates its count only once. Icarus 13.0 cannot parse interface ports, but no row is left out because a simulator does not support it.

## loop_control_scheduling / model 1

- The number of combinations satisfying the constraint is 165.
- Existing and new tests available: 55.
- Selected cases for focused execution: 55.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 82/82.
- Planned 3-factor coverage: 55/55.

Another process changes the control variable of repeat, while, for, do or forever by an NBA , after #0 or at a later time. With a body that does not wait, waits #0 or waits #2 , check the count and the values that $display , $strobe and $monitor show.

- loop: repeat, while, for, do, forever。
- wait: none, zero, delay。
- change: nba, zero, later, self。
- observer: display, strobe, monitor。

Constraints: The control variable n starts at 3 ; another process changes it to 5 by an NBA at time 1 , after #0 at time 1 or at time 2 , or the loop body itself decreases it by 1 each time. The body increments count and does not wait, waits #0 or waits #2 . A body waiting #0 and a write after #0 run in the same inactive region in either order, so that combination is left out. $strobe and $monitor show the values at the end of the time slot, and $display shows the values at the call. Both processes start with #1 , to avoid races at time 0 . Do not exclude rows for simulator limitations.

## literal_format_display / model 1

- The number of combinations satisfying the constraint is 1778.
- Existing and new tests available: 91.
- Selected cases for focused execution: 91.
- Mandatory cases retained individually: 9.
- Planned 2-factor coverage: 301/301.

Display literals with x or z padding, a question mark, underscores, unbased unsized forms, signs, negation and escapes in each format. Check the automatic width, a width of 0 and a given width, carrying by localparam , a macro or a concatenation, and display tasks without a format.

- literal: unsized, sized, xpad, zpad, qmark, octal, under, fill, negate, signed, string。
- form: d, 0d, h, 0h, o, b, wd, wh, s。
- route: display, write, sformatf, swrite, fdisplay, default。
- carrier: direct, param, macro, concat。

Constraints: The text of the literal fixes its width, sign and every bit, and 1 line shows it in the %d, %h, %o, %b or %s format with a width of 0 or 8 or none. An unsized number has at least 32 bits, so its full width is not fixed, and it uses only a width of 0 or a given width. The default %d width of a signed value is read in two ways, so it is left out, except where a concatenation makes the value unsigned. %s is used only with the string literal. $displayh , $displayo and $displayb without a format appear only with the radix formats. A string literal argument without a format is displayed as format text. A concatenation cannot hold an unsized number, so the unsized number and the unbased unsized literal are left out of it. Do not exclude rows for simulator limitations.

## parameter_override_type / model 1

- The number of combinations satisfying the constraint is 252.
- Existing and new tests available: 44.
- Selected cases for focused execution: 44.
- Mandatory cases retained individually: 8.
- Planned 2-factor coverage: 120/120.

Override an untyped, ranged, signed ranged, signed-only, int , logic or packed-structure parameter by its declaration, #() or defparam . Check the final value, width and sign, and that defparam wins over #() and also decides the type.

- decl: untyped, range, srange, signed, int, logic, struct。
- value: sized, ssized, narrow, wide, concat, sum。
- method: default, ordered, named, defparam, both, local。

Constraints: A value parameter without a type or range takes the type and range of the final override value; a range alone is unsigned, signed alone keeps the range of the value, and a type with a range converts to both. defparam wins over #() of the same instance, and the type and range then also come from the defparam value. Only override expressions that give the same value at their own width and at the width of the parameter are used. Unsized values are not used, because their range is implementation-dependent. Do not exclude rows for simulator limitations.

## assertion_vector_query / model 1

- The number of combinations satisfying the constraint is 510.
- Existing and new tests available: 32.
- Selected cases for focused execution: 32.
- Mandatory cases retained individually: 7.
- Planned 2-factor coverage: 152/152.
- Planned 3-factor coverage: 17/17.

Apply $onehot , $onehot0 , $countones , $isunknown and $countbits to values with x and z, judged by immediate, # 0 , final and concurrent assertions. Check that a value in between in always_comb cancels the deferred assertion's report, the NBA at the rising clock edge, and the sampled value of a concurrent assertion.

- query: onehot, onehot0, countones, known, countzero。
- pattern: one, zero, two, xone, xall, zone。
- kind: simple, observed, final, concurrent。
- site: initial, comb, clocked。
- timing: settled, glitch。

Constraints: v starts at 1111 and passes through 0011 , and neither equals an observed value. $onehot , $onehot0 and $countones count only the bits that are 1 , $countbits counts only the bits equal to the given values, and x and z bits are not counted. $isunknown is 1 when a bit is x or z. always_comb evaluates once at time 0 . A reevaluation for a value in between flushes the report of a deferred assertion, while the report of an immediate assertion stays. An NBA at a rising clock does not change the value evaluated at that edge. A value in between in an initial procedure is overwritten before the evaluation, so it is left out. A concurrent assertion is placed in the module and, at the rising edge of clk, evaluates the values of the Preponed region of that time slot. A value written in the same time slot just before the rising edge is not evaluated. A concurrent assertion is combined only with clocked.

## assertion_control / model 1

- The number of combinations satisfying the constraint is 1984.
- Existing and new tests available: 31.
- Selected cases for focused execution: 31.
- Mandatory cases retained individually: 8.
- Planned 2-factor coverage: 221/221.
- Planned 3-factor coverage: 31/31.

Apply the Off, Kill, FailOff, PassOff and Lock controls, in the task and $assertcontrol forms and selecting by everything, scope, levels = 1 , name and assertion_type , to immediate, # 0 , final and concurrent assertions. Check how a queued report is kept or flushed, the selection by levels and type, the effect of Lock, and the restoring control.

- control: off, kill, failoff, passoff, locked。
- form: task, all_types, own_type, other_type。
- kind: simple, observed, final, concurrent。
- site: top, child。
- target: all, scope0, scope1, name。
- timing: before, queued。
- result: pass, fail。

Constraints: The control is called before the evaluation at time 1 , or in the same time slot after the evaluation has queued the deferred assertion's report. The evaluation at time 3 runs with the control in effect, and the evaluation at time 5 runs after the paired control of the same form restores it. Off keeps a queued report, and Kill flushes it. Off after Lock has no effect. levels = 1 selects only the given scope, 0 everything below it, and a name selects 1 assertion. A control given only the bit of another kind in assertion_type has no effect. Controls that reach a concurrent attempt already started in the same time slot, and action controls on a queued deferred report, are left out because 20.11 does not settle them.

## cycle_delay_drive / model 1

- The number of combinations satisfying the constraint is 240.
- Existing and new tests available: 31.
- Selected cases for focused execution: 31.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 99/99.
- Planned 3-factor coverage: 70/70.

Run the cycle delays ## 0 , ## 1 and ##(expression), and synchronous drives with no delay or with ## 0 , ## 1 or ##(expression) on the right side, inside begin-end, for, repeat, fork-join and an automatic task, starting after a clocking block event or between edges. Check whether the cycle delay ## 0 waits, when drives between edges and drives with an output skew mature, and that of the drives maturing in the same Re- NBA region only the last value is driven.

- delay: zero, one, expr。
- context: block, for, repeat, fork, task。
- start: edge, between。
- drive: now, rhs0, rhs1, rhsk。
- skew: noskew, skew2。

Constraints: All 240 lines are valid. The clock rises at 5 and every 10 after that, and a program starts after a clocking block event ( 5 ) or between edges ( 3 ). Each step executes a synchronous drive 1 time, then waits with a cycle delay and prints the time. The cycle delay ## 0 does not wait when the event has already occurred in that time step. A drive between edges acts as if executed at the next event. Of the drives that mature in the same Re- NBA region, only the last value is driven. A drive executed between edges with ## 1 or more on its right side can be read as counting from the next event ( 14.16 ) or from the events after the execution time, so those 60 rows print o once at the time by which both readings have matured and accept either reading.

## literal_argument_conversion / model 1

- The number of combinations satisfying the constraint is 472.
- Existing and new tests available: 62.
- Selected cases for focused execution: 62.
- Mandatory cases retained individually: 8.
- Planned 2-factor coverage: 169/169.

Pass signed, unsized, unbased unsized, real and string literals to formals of other types, as defaults and as return values. Check the conversion that an assignment makes, and binding by escaped names.

- literal: neg, fill1, fillx, signed, unsigned, based, real, exp, negreal, string。
- formal: bit8, byte, logic12, slogic12, int, real, string。
- passing: positional, named, default, return。
- name: plain, escaped。

Constraints: An actual argument, a default argument and a return value are each converted to the type of the formal by the rules of an assignment. An unbased unsized literal fills the whole width of an integral formal, and a two-state type turns x into 0 . A real rounds to the nearest integer, and 0.5 rounds away from 0 . A string literal is an unsigned integer whose characters take 8 bits each. Only the string literal goes to a string formal, and no unbased unsized literal goes to a real formal. Escaped identifiers name the task, the function and the formal, and end at white space. Do not exclude rows for simulator limitations.

## hierarchical_process_control / model 1

- The number of combinations satisfying the constraint is 252.
- Existing and new tests available: 42.
- Selected cases for focused execution: 42.
- Mandatory cases retained individually: 7.
- Planned 2-factor coverage: 113/113.
- Planned 3-factor coverage: 36/36.

Through a downward, nested, instance-array, generate-block, $root , upward-by-module-name or upward-to-a-sibling hierarchical name, a process disables a named block of another instance, triggers an event, writes a value or calls a task. Before and after the target starts to wait, check whether the effect is lost or kept.

- action: disable, trigger, write, level, nba, call。
- path: down, nested, array, generate, root, up, sibling。
- timing: waiting, late。
- actor: initial, task, fork。

Constraints: The target process starts to wait at time 1 or 4 , and the acting process acts once at time 2 . The acting process prints the value before it acts, so no two processes race to print in the same time slot. Disabling a block that is not running does nothing, and an event trigger or a value change with no process waiting is lost. A wait statement goes on at once when its condition already holds as it starts. A downward name, a name through an instance array or a generate block, $root , an upward name by the module name and an upward name to a sibling instance all reach the same target.

## hierarchical_name_display / model 1

- The number of combinations satisfying the constraint is 177.
- Existing and new tests available: 65.
- Selected cases for focused execution: 65.
- Mandatory cases retained individually: 7.
- Planned 2-factor coverage: 143/143.
- Planned 3-factor coverage: 27/27.

In the top module, a child, a grandchild, an instance array, a loop generate block, and named and unnamed generate blocks, print %m from the module, a named block, a fork, a statement label, a loop label, a task, a function and an automatic task. Check that a subroutine prints the name where it is declared, whether it is called from its own module, downward, from $root or upward.

- place: top, inst, nested, array, loopgen, namedgen, unnamedgen。
- scope: module, block, nested, fork, label, loop, task, auto, function。
- call: own, down, root, up。
- process: initial, final。

Constraints: %m prints the hierarchical name of the scope that holds the display; in a subroutine it is the name where the subroutine is declared, not that of the caller. A statement label and the label of a for loop that declares its variable make a named block. An unnamed generate block is named genblk with the number that counts the generate constructs up to it. Names inside an unnamed generate block cannot be reached from outside it, so downward and $root calls are left out there. A final procedure holds only the statements a function may hold, so task calls and fork-join are left out there. Each test has only one process that prints, so no prints race.

## array_query_loop / model 1

- The number of combinations satisfying the constraint is 440.
- Existing and new tests available: 40.
- Selected cases for focused execution: 40.
- Mandatory cases retained individually: 7.
- Planned 2-factor coverage: 151/151.

Query fixed dimensions with ascending, descending, offset and negative ranges, a packed dimension, a dynamic array, a queue and an empty dynamic array with $left , $right , $low , $high , $increment and $size , through the variable, the type name, dimension 2 or an element select. Check that for, while, do-while, repeat and foreach go from left to right, from low to high, from high to low, or by the count.

- shape: asc, desc, offset, neg, packed, dynamic, queue, empty。
- form: var, type, dim, elem。
- loop: for, while, do, repeat, foreach。
- bounds: leftright, lowhigh, highlow, size。

Constraints: The elements from the left index are 8'h11 , 8'h22 , 8'h33 and 8'h44 , and the empty dynamic array has no elements. $increment returns 1 for a fixed dimension whose left bound is not less than its right bound, -1 for another fixed dimension, and -1 for a dynamic array or a queue. $low and $high follow from $left and $right through $increment , and for an empty dynamic array $right and $high are -1 . Queries of a type name and of dimension 2 are used on fixed-size dimensions only. foreach goes from the left index to the right. A do-while runs once even on an empty array and reads x from the element that does not exist. A do-while from $left to $right over an empty array never ends, so it is left out.

## delay_value_form / model 1

- The number of combinations satisfying the constraint is 222.
- Existing and new tests available: 60.
- Selected cases for focused execution: 60.
- Mandatory cases retained individually: 7.
- Planned 2-factor coverage: 126/126.

Use unsized, sized, real, time-literal, x- or z-bearing and negative delays before a statement, inside blocking and nonblocking assignments, in a fork branch, in a task and in a repeat loop. Check rounding to a precision of 1ns and 100ps , a delay of 0 for x and z, and a negative value that never ends.

- value: unsized, sized, real_down, real_up, time, time_fine, x, z, xpart, neg。
- site: stmt, blocking, nba, fork, task, repeat。
- start: zero, later。
- precision: unit, tenth。

Constraints: The time unit is 1ns and the precision 1ns or 100ps ; a delay is rounded to that precision before it waits. No value lies on a rounding tie. A delay with an x or z bit is 0 , and a negative delay is taken as an unsigned value as wide as a time variable. A negative delay is used only at time 0 with a precision of 1ns , leaving out cases that pass the largest time. Each process has one waiting statement, and times are printed as reals with one digit after the point.

## package_name_lookup / model 1

- The number of combinations satisfying the constraint is 148.
- Existing and new tests available: 37.
- Selected cases for focused execution: 37.
- Mandatory cases retained individually: 7.
- Planned 2-factor coverage: 88/88.
- Planned 3-factor coverage: 37/37.

Use a package variable and function as a loop bound through a wildcard import in the module or the block, an explicit import, or lk_p ::. Let earlier and later declarations, a block variable and an import of another package compete, and check the search order of 26.3 .

- site: module_wild, block_wild, explicit, scoped。
- competitor: none, outer_decl, inner_decl, inner_import, later_decl, later_import。
- ref: var, call。
- loop: for, while, repeat, do。

Constraints: A name is first searched in the scope of the reference, among declarations and explicit imports, and then among wildcard imports before that point. If it is not found, the same search repeats in the outer scope. A function call searches the declarations up to the end of the scope. A wildcard import in the block is found before an outer declaration, and a later wildcard import does not act before the reference. An explicit import with a declaration of the same name in the same scope, a declaration after a reference made an imported name visible, and a reference that two wildcard imports in one scope both supply are illegal and left out. Block variables are declared without an initializer and set by a statement.

## escaped_name_binding / model 1

- The number of combinations satisfying the constraint is 126.
- Existing and new tests available: 29.
- Selected cases for focused execution: 29.
- Mandatory cases retained individually: 7.
- Planned 2-factor coverage: 100/100.

Escape the names of a module, an instance, a port, a parameter, a variable, a task and a generate block, and check binding with the plain and escaped forms swapped, names with a plus sign, escaped keywords, and names ended by a space, a tab or a newline.

- item: module, inst, port, param, var, task, block。
- spelling: plain, escaped, special, keyword。
- ref: same, swapped。
- gap: space, tab, newline, many。

Constraints: An escaped identifier starts with \ and ends with white space, and neither the \ nor the ending white space is part of the name. So \abc and abc are the same name, and an escaped keyword is a user-defined name. In a hierarchical name, an escaped name is followed by white space and then the period. So that a misread name shows in the values, a name with a plus sign comes with another declaration named like its part before the plus sign. A plain reference has no ending white space, so it takes only one kind of white space.

## scoped_class_declaration / model 1

- The number of combinations satisfying the constraint is 240.
- Existing and new tests available: 48.
- Selected cases for focused execution: 48.
- Mandatory cases retained individually: 7.
- Planned 2-factor coverage: 100/100.
- Planned 3-factor coverage: 48/48.

Declare a class in a child module and in its for, if and case generate blocks, and read the parameter, local parameter, variable and function of the declaring scope from a method. Check static methods, derived classes and calls through hierarchical names, and how static members of the class and the same names outside relate.

- scope: module, gen_for, gen_if, gen_case。
- item: param, local, variable, function。
- caller: local, hier。
- method: instance, static, derived。
- shadow: none, property, outer。

Constraints: The class is declared in a child module or in one of its generate blocks (for, if, case), and the child module has two instances with different parameter values. The method reads by name a parameter, a local parameter, a variable or a function of the scope that declares the class. The variable is increased between two reads, which shows that the method reads the value at the call. Rows also declare the same name as a static member of the class, or in the outer scopes (the top module and the module around a generate block). A static method is called through the class scope, so it is called only from inside the declaring scope. Each instance reads at its own time.

## case_literal_wildcard / model 1

- The number of combinations satisfying the constraint is 312.
- Existing and new tests available: 24.
- Selected cases for focused execution: 24.
- Mandatory cases retained individually: 7.
- Planned 2-factor coverage: 112/112.
- Planned 3-factor coverage: 24/24.

Write binary, octal, hexadecimal and decimal literals with ?, z or x digits as case items, with varied leftmost digit and width, and check how the digits pad and compare in case, casez, casex and case inside.

- base: bin, oct, hex, dec。
- digit: q, z, x。
- lead: wild, known。
- size: narrow, same, wide, unsized。
- statement: case, casez, casex, inside。

Constraints: The selector is logic [ 7:0 ], checked against one item with one kind of ?, z or x digit and a default. The item is a binary, octal, hexadecimal or decimal literal, led by the wildcard digit or a known digit, narrower than, as wide as or wider than the selector, or unsized. A literal led by the wildcard digit is padded with that value to its size. The case then extends everything to the widest expression, and the upper bits are zero. One program compares in turn a value with the wildcard positions filled with known bits, one with a known bit flipped, ones with a known bit made z or x, and the four-state bits of the item itself. A decimal number may hold only one x, z or ? digit, so it is always led by the wildcard. Two hexadecimal digits do not fit the narrow width, so those rows are left out.

## program_hierarchy_instances / model 1

- The number of combinations satisfying the constraint is 66.
- Existing and new tests available: 24.
- Selected cases for focused execution: 24.
- Mandatory cases retained individually: 6.
- Planned 2-factor coverage: 90/90.
- Planned 3-factor coverage: 52/52.

Program instances are placed as an implicit instance of a program nested in the top, an instance of a nested program made in the top, an instance made in the top or in a child module, or the implicit instance of a top-level program that is not instantiated, 1 or 2 of them, and they write a variable of the top through a hierarchical name or the name of the parent, with parameters by default, by the instance or by defparam. The hierarchical name of %m, the read of a variable of the other program, a nested program with ports not running, and the implicit $finish at the end of the last program are checked.

- form: nested, nested_inst, top_inst, child_inst, implicit_top。
- count: one, two。
- access: absolute, upward。
- param: default, override, defparam。
- peer: none, read。
- decoy: none, ignored。

Constraints: A program instance is one of an implicit instance of a program nested in the top, an instance of a nested program made in the top, an instance of a program declared in the compilation unit made in the top or in a child module, and the implicit instance of a top-level program that is not instantiated, with 1 or 2 instances. An implicit instance is 1 alone and has no ports and no parameter assignment of an instance. A defparam to the implicit instance of a top-level program is left out. Only a nested program reads a variable of its parent by the name alone ( 23.4 ). A ref port is added to the routes once kirimasim implements it. With 2 instances, equal delays would make the writes of the same time race, so the default pair of parameters is left out. A program reads the variable of the other program only with 2 instances. A nested program with ports that is not instantiated (and so is ignored) is crossed with its absence.

## program_interface_regions / model 1

- The number of combinations satisfying the constraint is 640.
- Existing and new tests available: 40.
- Selected cases for focused execution: 40.
- Mandatory cases retained individually: 12.
- Planned 2-factor coverage: 146/146.
- Planned 3-factor coverage: 92/92.

At time 5 a program or a module writes a variable of an interface with a blocking or NBA assignment, directly, from an interface task, from a task that writes after # 0, from a void function or through its own task, reaching it through a port, a modport or a hierarchical name. The reads right after the write, after # 0 and 1 later, and the progress seen by an always, always_comb, continuous assignment or NBA reaction in the interface or in a module that takes it, show the region sets of the write and of the reaction.

- caller: program, module。
- route: port, modport, hier, virtual。
- action: direct, task, delayed, function, wrapper。
- write: blocking, nba。
- reactor: always, comb, assign, nba。
- place: interface, module。

Constraints: The caller is a program or a module, and it writes the interface variable x at time 5. It writes directly, from an interface task, from an interface task that writes after # 0, from a void function, or from an interface task called through a task of the caller, each with a blocking or NBA assignment. The interface is reached through a port, a modport, a hierarchical name or a virtual interface. The virtual interface is assigned the interface instance of the top module before time 5. The design side that reacts to x is an always, always_comb, continuous assignment or NBA always procedure, in the interface or in a module that takes the interface. The reaction writes y, and an observer that waits from time 1 counts the changes of y and records the progress at that moment. The progress is 1 before the write and 2 after # 0, so only for a blocking write from a module does the reaction, which runs before # 0, see 1. Reading y right after a write from a module would give an undetermined value because of the interruption of 4.7, so that read is placed only for a program.

## simulation_end_sources / model 1

- The number of combinations satisfying the constraint is 288.
- Existing and new tests available: 42.
- Selected cases for focused execution: 42.
- Mandatory cases retained individually: 10.
- Planned 2-factor coverage: 110/110.
- Planned 3-factor coverage: 95/95.

At time 5, $finish, $fatal or $exit is called from an initial or always procedure, a forked child, a task or a function, in the top module, a child instance or a nested program. The final procedure shows the end time and the writes scheduled before and after it, and the exit code shows that a later $fatal does not run.

- ender: finish, fatal, exit。
- site: initial, always, fork, task, function。
- trigger: delay, event, change。
- scope: top, child, program。
- second: none, finish, fatal。

Constraints: The end is requested at time 5 by $finish, $fatal or $exit. The call is made from an initial or always procedure, a child forked with join_none, a task or a function, which waits until time 5 on a delay, an event or a variable change. The caller is in the top module, in a child instance or in a nested program. A program holds no always procedure (24.3), so that combination is left out. $exit is called only from a program. A $exit from a module thread is an implicit $finish after every program completes by 20.2, and is ignored by 24.7, so the result would depend on the reading. The design has a write at time 3, a clock on even times, a delay and an event at time 7, end number 2 at time 8, and writes 1 unit after the call in the calling thread and 20 units into the parent; no other process runs at time 5. Statements that run after the call in the same time step are not observed, since the standard does not settle them. There is one final procedure only, since the order of final procedures is not fixed.

## aggregate_literal_key / model 1

- The number of combinations satisfying the constraint is 192.
- Existing and new tests available: 48.
- Selected cases for focused execution: 48.
- Mandatory cases retained individually: 7.
- Planned 2-factor coverage: 104/104.

Give values to a structure with a nested structure and an array by position, member name, replication, default and type keys. Check the conversion to each member type and the precedence of the keys in an initializer, an assignment, a typed expression and a localparam .

- key: position, member, replicate, default, type, type_default, member_type, last_type。
- value: fill1, fillx, neg, real, wide, snarrow。
- context: init, assign, typed, param。

Constraints: The structure has a member a of nib_t , a structure n with int , nib_t , byte and integer members, and an unpacked array q of int . Values are given by position, member name, replication, default and type keys, and the type keys are only nib_t , int , byte and integer . int and integer are not matching types, so a int key does not reach a integer member. With a default, the type keys and the default go down into the nested structure and array. Whether they go down without a default is read in two ways, so in that form the type keys are written in the nested patterns themselves. A member name wins over a type key, a type key over default, and a type key given twice uses its last value. A value is converted as an assignment to each member, and a two-state type turns x into zero. Every combination is legal, and the same value is carried by a declaration initializer, a procedural assignment, a typed pattern expression and a localparam .

<a id="入力指紋が一致した実行の確認"></a>

## Verify that the input fingerprint matches the execution.

Each snapshot is evaluated independently. Do not synthesize partial successes of multiple versions and runs. The pass is the only proof of success, and known, unsupported, and stale are not included in the pass. This aggregation is the proportion of combinations that confirmed the agreement with the expected value. The raw reach rate from failed execution is not measured.

### results/ghost.json

- Environment: private build dca5c0d955d0.
- Execution timestamp: 2026-12-23T00:48:29.060226+00:00.

- scheduling_visibility:
  - The confirmed combination of the 2 factor: 126/126.
  - The confirmed combination of the 3 factor: 51/51.
  - Individual mandatory cases: No objects.
  - Case statuses: pass=325, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- nba_capture:
  - The confirmed combination of the 2 factor: 162/162.
  - The confirmed combination of the 3 factor: 44/44.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- expression_context:
  - The confirmed combination of the 2 factor: 143/143.
  - The confirmed combination of the 3 factor: 63/63.
  - Mandatory case: 3/3.
  - Case statuses: pass=51, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- packed_part_select:
  - The confirmed combination of the 2 factor: 162/162.
  - The confirmed combination of the 3 factor: 48/48.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- conditional_merge:
  - The confirmed combination of the 2 factor: 185/185.
  - The confirmed combination of the 3 factor: 76/76.
  - Mandatory case: 3/3.
  - Case statuses: pass=32, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- shift_context:
  - The confirmed combination of the 2 factor: 298/298.
  - The confirmed combination of the 3 factor: 92/92.
  - Mandatory case: 4/4.
  - Case statuses: pass=56, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- cast_pipeline:
  - The confirmed combination of the 2 factor: 214/214.
  - The confirmed combination of the 3 factor: 76/76.
  - Mandatory case: 3/3.
  - Case statuses: pass=32, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- task_argument_visibility:
  - The confirmed combination of the 2 factor: 144/144.
  - The confirmed combination of the 3 factor: 52/52.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- argument_binding_index:
  - The confirmed combination of the 2 factor: 162/162.
  - The confirmed combination of the 3 factor: 63/63.
  - Mandatory case: 5/5.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- packed_structure:
  - The confirmed combination of the 2 factor: 186/186.
  - The confirmed combination of the 3 factor: 52/52.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- case_matching:
  - The confirmed combination of the 2 factor: 220/220.
  - The confirmed combination of the 3 factor: 82/82.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- port_connection:
  - The confirmed combination of the 2 factor: 204/204.
  - The confirmed combination of the 3 factor: 56/56.
  - Mandatory case: 5/5.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- unpacked_array_copy:
  - The confirmed combination of the 2 factor: 148/148.
  - The confirmed combination of the 3 factor: 52/52.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- bit_vector_queries:
  - The confirmed combination of the 2 factor: 285/285.
  - The confirmed combination of the 3 factor: 108/108.
  - Mandatory case: 4/4.
  - Case statuses: pass=60, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- streaming_permutation:
  - The confirmed combination of the 2 factor: 182/182.
  - The confirmed combination of the 3 factor: 68/68.
  - Mandatory case: 4/4.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- comparison_context:
  - The confirmed combination of the 2 factor: 302/302.
  - The confirmed combination of the 3 factor: 174/174.
  - Mandatory case: 4/4.
  - Case statuses: pass=100, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- array_reduction_pipeline:
  - The confirmed combination of the 2 factor: 261/261.
  - The confirmed combination of the 3 factor: 162/162.
  - Mandatory case: 8/8.
  - Case statuses: pass=72, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- variable_bit_index:
  - The confirmed combination of the 2 factor: 253/253.
  - The confirmed combination of the 3 factor: 106/106.
  - Mandatory case: 4/4.
  - Case statuses: pass=44, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- queue_update_capacity:
  - The confirmed combination of the 2 factor: 258/258.
  - The confirmed combination of the 3 factor: 120/120.
  - Mandatory case: 5/5.
  - Case statuses: pass=48, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- queue_element_reference:
  - The confirmed combination of the 2 factor: 257/257.
  - The confirmed combination of the 3 factor: 96/96.
  - Mandatory case: 5/5.
  - Case statuses: pass=60, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- division_context:
  - The confirmed combination of the 2 factor: 283/283.
  - The confirmed combination of the 3 factor: 98/98.
  - Mandatory case: 5/5.
  - Case statuses: pass=72, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- dynamic_array_resize:
  - The confirmed combination of the 2 factor: 219/219.
  - The confirmed combination of the 3 factor: 96/96.
  - Mandatory case: 5/5.
  - Case statuses: pass=38, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- concatenated_assignment:
  - The confirmed combination of the 2 factor: 265/265.
  - The confirmed combination of the 3 factor: 126/126.
  - Mandatory case: 5/5.
  - Case statuses: pass=72, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- packed_logical_reduction:
  - The confirmed combination of the 2 factor: 218/218.
  - The confirmed combination of the 3 factor: 142/142.
  - Mandatory case: 6/6.
  - Case statuses: pass=70, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- logical_short_circuit:
  - The confirmed combination of the 2 factor: 214/214.
  - The confirmed combination of the 3 factor: 236/236.
  - Mandatory case: 5/5.
  - Case statuses: pass=92, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- edge_event_expression:
  - The confirmed combination of the 2 factor: 259/259.
  - The confirmed combination of the 3 factor: 152/152.
  - Mandatory case: 5/5.
  - Case statuses: pass=64, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- event_or_iff:
  - The confirmed combination of the 2 factor: 104/104.
  - The confirmed combination of the 3 factor: 59/59.
  - Mandatory case: 4/4.
  - Case statuses: pass=27, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- heap_file_monitor_context:
  - The confirmed combination of the 2 factor: 40/40.
  - Mandatory case: 3/3.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- compound_shift_target:
  - The confirmed combination of the 2 factor: 308/308.
  - The confirmed combination of the 3 factor: 90/90.
  - Mandatory case: 4/4.
  - Case statuses: pass=40, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- membership_container:
  - The confirmed combination of the 2 factor: 305/305.
  - The confirmed combination of the 3 factor: 174/174.
  - Mandatory case: 5/5.
  - Case statuses: pass=46, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- membership_range:
  - The confirmed combination of the 2 factor: 303/303.
  - The confirmed combination of the 3 factor: 178/178.
  - Mandatory case: 6/6.
  - Case statuses: pass=46, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- case_inside_selection:
  - The confirmed combination of the 2 factor: 315/315.
  - The confirmed combination of the 3 factor: 154/154.
  - Mandatory case: 7/7.
  - Case statuses: pass=34, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- clocking_input_sampling:
  - The confirmed combination of the 2 factor: 165/165.
  - The confirmed combination of the 3 factor: 72/72.
  - Mandatory case: 5/5.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- assertion_sample_visibility:
  - The confirmed combination of the 2 factor: 225/225.
  - The confirmed combination of the 3 factor: 96/96.
  - Mandatory case: 7/7.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- container_wait_visibility:
  - The confirmed combination of the 2 factor: 214/214.
  - The confirmed combination of the 3 factor: 88/88.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- class_method_reference:
  - The confirmed combination of the 2 factor: 202/202.
  - The confirmed combination of the 3 factor: 99/99.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- function_loop_return:
  - The confirmed combination of the 2 factor: 161/161.
  - The confirmed combination of the 3 factor: 120/120.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- loop_assignment_order:
  - The confirmed combination of the 2 factor: 246/246.
  - The confirmed combination of the 3 factor: 111/111.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- implicit_process_visibility:
  - The confirmed combination of the 2 factor: 242/242.
  - The confirmed combination of the 3 factor: 96/96.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generate_scope_lookup:
  - The confirmed combination of the 2 factor: 148/148.
  - The confirmed combination of the 3 factor: 68/68.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- default_argument_scope:
  - The confirmed combination of the 2 factor: 159/159.
  - The confirmed combination of the 3 factor: 128/128.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- event_task_scope:
  - The confirmed combination of the 2 factor: 109/109.
  - The confirmed combination of the 3 factor: 52/52.
  - Mandatory case: 6/6.
  - Case statuses: pass=13, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- continuous_delay_inertial:
  - The confirmed combination of the 2 factor: 141/141.
  - The confirmed combination of the 3 factor: 129/129.
  - Mandatory case: 7/7.
  - Case statuses: pass=63, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- port_import_scope:
  - The confirmed combination of the 2 factor: 158/158.
  - The confirmed combination of the 3 factor: 141/141.
  - Mandatory case: 6/6.
  - Case statuses: pass=39, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- typed_memory_file:
  - The confirmed combination of the 2 factor: 248/248.
  - The confirmed combination of the 3 factor: 82/82.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- program_descendant_shutdown:
  - The confirmed combination of the 2 factor: 109/109.
  - The confirmed combination of the 3 factor: 38/38.
  - Mandatory case: 4/4.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- implicit_port_nettype:
  - The confirmed combination of the 2 factor: 156/156.
  - The confirmed combination of the 3 factor: 72/72.
  - Mandatory case: 6/6.
  - Case statuses: pass=40, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generated_interface_binding:
  - The confirmed combination of the 2 factor: 165/165.
  - The confirmed combination of the 3 factor: 74/74.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- program_reactive_handoff:
  - The confirmed combination of the 2 factor: 183/183.
  - The confirmed combination of the 3 factor: 84/84.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- configuration_generated_shape:
  - The confirmed combination of the 2 factor: 213/213.
  - The confirmed combination of the 3 factor: 80/80.
  - Mandatory case: 6/6.
  - Case statuses: pass=41, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- udp_array_strength:
  - The confirmed combination of the 2 factor: 182/182.
  - The confirmed combination of the 3 factor: 80/80.
  - Mandatory case: 6/6.
  - Case statuses: pass=25, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generated_udp_state:
  - The confirmed combination of the 2 factor: 165/165.
  - The confirmed combination of the 3 factor: 68/68.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- interface_header_import:
  - The confirmed combination of the 2 factor: 183/183.
  - The confirmed combination of the 3 factor: 78/78.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- mailbox_class_alias:
  - The confirmed combination of the 2 factor: 245/245.
  - The confirmed combination of the 3 factor: 92/92.
  - Mandatory case: 9/9.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- distribution_expression_binding:
  - The confirmed combination of the 2 factor: 154/154.
  - The confirmed combination of the 3 factor: 81/81.
  - Mandatory case: 8/8.
  - Case statuses: pass=31, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generate_default_disable:
  - The confirmed combination of the 2 factor: 93/93.
  - The confirmed combination of the 3 factor: 60/60.
  - Mandatory case: 4/4.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- array_reduction_constraint:
  - The confirmed combination of the 2 factor: 96/96.
  - The confirmed combination of the 3 factor: 40/40.
  - Mandatory case: 4/4.
  - Case statuses: pass=13, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- associative_array_queries:
  - The confirmed combination of the 2 factor: 93/93.
  - The confirmed combination of the 3 factor: 54/54.
  - Mandatory case: 4/4.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- clocking_event_iff:
  - The confirmed combination of the 2 factor: 109/109.
  - The confirmed combination of the 3 factor: 44/44.
  - Mandatory case: 4/4.
  - Case statuses: pass=12, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- class_virtual_interface:
  - The confirmed combination of the 2 factor: 96/96.
  - The confirmed combination of the 3 factor: 48/48.
  - Mandatory case: 4/4.
  - Case statuses: pass=13, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- resolved_strength_format:
  - The confirmed combination of the 2 factor: 87/87.
  - The confirmed combination of the 3 factor: 78/78.
  - Mandatory case: 4/4.
  - Case statuses: pass=31, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- class_array_shallow_copy:
  - The confirmed combination of the 2 factor: 108/108.
  - The confirmed combination of the 3 factor: 60/60.
  - Mandatory case: 4/4.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- dpi_openarray_shape:
  - The confirmed combination of the 2 factor: 100/100.
  - The confirmed combination of the 3 factor: 72/72.
  - Mandatory case: 4/4.
  - Case statuses: pass=30, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- clocking_assertion_sampling:
  - The confirmed combination of the 2 factor: 109/109.
  - The confirmed combination of the 3 factor: 50/50.
  - Mandatory case: 4/4.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- constraint_inheritance:
  - The confirmed combination of the 2 factor: 70/70.
  - The confirmed combination of the 3 factor: 40/40.
  - Mandatory case: 4/4.
  - Case statuses: pass=13, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- dpi_nba_capture:
  - The confirmed combination of the 2 factor: 81/81.
  - The confirmed combination of the 3 factor: 48/48.
  - Mandatory case: 4/4.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- aggregate_event_lifetime:
  - The confirmed combination of the 2 factor: 123/123.
  - The confirmed combination of the 3 factor: 54/54.
  - Mandatory case: 6/6.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- sv_dpi_array_queries:
  - The confirmed combination of the 2 factor: 176/176.
  - The confirmed combination of the 3 factor: 63/63.
  - Mandatory case: 7/7.
  - Case statuses: pass=16, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- sdf_conditional_paths:
  - The confirmed combination of the 2 factor: 109/109.
  - The confirmed combination of the 3 factor: 46/46.
  - Mandatory case: 7/7.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- checker_assertion_sampling:
  - The confirmed combination of the 2 factor: 174/174.
  - The confirmed combination of the 3 factor: 63/63.
  - Mandatory case: 6/6.
  - Case statuses: pass=27, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- program_assertion_attempts:
  - The confirmed combination of the 2 factor: 138/138.
  - The confirmed combination of the 3 factor: 75/75.
  - Mandatory case: 6/6.
  - Case statuses: pass=27, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- container_coverage_sampling:
  - The confirmed combination of the 2 factor: 172/172.
  - The confirmed combination of the 3 factor: 79/79.
  - Mandatory case: 6/6.
  - Case statuses: pass=33, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- deferred_disable_reports:
  - The confirmed combination of the 2 factor: 151/151.
  - The confirmed combination of the 3 factor: 92/92.
  - Mandatory case: 10/10.
  - Case statuses: pass=31, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- event_rebinding:
  - The confirmed combination of the 2 factor: 138/138.
  - The confirmed combination of the 3 factor: 69/69.
  - Mandatory case: 6/6.
  - Case statuses: pass=27, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- clocking_named_event:
  - The confirmed combination of the 2 factor: 100/100.
  - The confirmed combination of the 3 factor: 40/40.
  - Mandatory case: 6/6.
  - Case statuses: pass=24, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- deferred_argument_capture:
  - The confirmed combination of the 2 factor: 145/145.
  - The confirmed combination of the 3 factor: 71/71.
  - Mandatory case: 7/7.
  - Case statuses: pass=29, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generated_enum_navigation:
  - The confirmed combination of the 2 factor: 181/181.
  - The confirmed combination of the 3 factor: 110/110.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- package_nba_capture:
  - The confirmed combination of the 2 factor: 183/183.
  - The confirmed combination of the 3 factor: 126/126.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- package_change_observers:
  - The confirmed combination of the 2 factor: 225/225.
  - The confirmed combination of the 3 factor: 122/122.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- class_method_package_lookup:
  - The confirmed combination of the 2 factor: 244/244.
  - The confirmed combination of the 3 factor: 110/110.
  - Mandatory case: 6/6.
  - Case statuses: pass=34, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generated_subroutine_binding:
  - The confirmed combination of the 2 factor: 228/228.
  - The confirmed combination of the 3 factor: 112/112.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- class_conditional_return:
  - The confirmed combination of the 2 factor: 183/183.
  - The confirmed combination of the 3 factor: 135/135.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generated_process_loop_transfer:
  - The confirmed combination of the 2 factor: 293/293.
  - The confirmed combination of the 3 factor: 160/160.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- interface_array_query_walk:
  - The confirmed combination of the 2 factor: 274/274.
  - The confirmed combination of the 3 factor: 96/96.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generated_constant_expression_shape:
  - The confirmed combination of the 2 factor: 297/297.
  - The confirmed combination of the 3 factor: 132/132.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- formatted_scan_partial_write:
  - The confirmed combination of the 2 factor: 292/292.
  - The confirmed combination of the 3 factor: 142/142.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- program_task_frame_lifetime:
  - The confirmed combination of the 2 factor: 249/249.
  - The confirmed combination of the 3 factor: 100/100.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- package_array_query_scope:
  - The confirmed combination of the 2 factor: 249/249.
  - The confirmed combination of the 3 factor: 118/118.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- named_event_loop_transfer:
  - The confirmed combination of the 2 factor: 223/223.
  - The confirmed combination of the 3 factor: 140/140.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- time_scope_delay:
  - The confirmed combination of the 2 factor: 291/291.
  - The confirmed combination of the 3 factor: 136/136.
  - Mandatory case: 6/6.
  - Case statuses: pass=48, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- literal_context_extension:
  - The confirmed combination of the 2 factor: 303/303.
  - The confirmed combination of the 3 factor: 148/148.
  - Mandatory case: 8/8.
  - Case statuses: pass=66, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- gate_array_connection:
  - The confirmed combination of the 2 factor: 278/278.
  - The confirmed combination of the 3 factor: 135/135.
  - Mandatory case: 6/6.
  - Case statuses: pass=51, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- macro_expansion_context:
  - The confirmed combination of the 2 factor: 463/463.
  - Mandatory case: 9/9.
  - Case statuses: pass=114, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- force_release_visibility:
  - The confirmed combination of the 2 factor: 228/228.
  - The confirmed combination of the 3 factor: 72/72.
  - Mandatory case: 8/8.
  - Case statuses: pass=72, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- implicit_sensitivity_update:
  - The confirmed combination of the 2 factor: 177/177.
  - Mandatory case: 25/25.
  - Case statuses: pass=61, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- interface_member_expression:
  - The confirmed combination of the 2 factor: 264/264.
  - Mandatory case: 7/7.
  - Case statuses: pass=49, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- loop_control_scheduling:
  - The confirmed combination of the 2 factor: 82/82.
  - The confirmed combination of the 3 factor: 55/55.
  - Mandatory case: 6/6.
  - Case statuses: pass=55, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- literal_format_display:
  - The confirmed combination of the 2 factor: 301/301.
  - Mandatory case: 9/9.
  - Case statuses: pass=91, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- parameter_override_type:
  - The confirmed combination of the 2 factor: 120/120.
  - Mandatory case: 8/8.
  - Case statuses: pass=44, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- assertion_vector_query:
  - The confirmed combination of the 2 factor: 152/152.
  - The confirmed combination of the 3 factor: 17/17.
  - Mandatory case: 7/7.
  - Case statuses: pass=32, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- assertion_control:
  - The confirmed combination of the 2 factor: 221/221.
  - The confirmed combination of the 3 factor: 31/31.
  - Mandatory case: 8/8.
  - Case statuses: pass=31, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- cycle_delay_drive:
  - The confirmed combination of the 2 factor: 99/99.
  - The confirmed combination of the 3 factor: 70/70.
  - Mandatory case: 6/6.
  - Case statuses: pass=31, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- literal_argument_conversion:
  - The confirmed combination of the 2 factor: 169/169.
  - Mandatory case: 8/8.
  - Case statuses: pass=62, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- hierarchical_process_control:
  - The confirmed combination of the 2 factor: 113/113.
  - The confirmed combination of the 3 factor: 36/36.
  - Mandatory case: 7/7.
  - Case statuses: pass=42, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- hierarchical_name_display:
  - The confirmed combination of the 2 factor: 143/143.
  - The confirmed combination of the 3 factor: 27/27.
  - Mandatory case: 7/7.
  - Case statuses: pass=65, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- array_query_loop:
  - The confirmed combination of the 2 factor: 151/151.
  - Mandatory case: 7/7.
  - Case statuses: pass=40, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- delay_value_form:
  - The confirmed combination of the 2 factor: 126/126.
  - Mandatory case: 7/7.
  - Case statuses: pass=60, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- package_name_lookup:
  - The confirmed combination of the 2 factor: 88/88.
  - The confirmed combination of the 3 factor: 37/37.
  - Mandatory case: 7/7.
  - Case statuses: pass=37, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- escaped_name_binding:
  - The confirmed combination of the 2 factor: 100/100.
  - Mandatory case: 7/7.
  - Case statuses: pass=29, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- scoped_class_declaration:
  - The confirmed combination of the 2 factor: 100/100.
  - The confirmed combination of the 3 factor: 48/48.
  - Mandatory case: 7/7.
  - Case statuses: pass=48, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- case_literal_wildcard:
  - The confirmed combination of the 2 factor: 112/112.
  - The confirmed combination of the 3 factor: 24/24.
  - Mandatory case: 7/7.
  - Case statuses: pass=24, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- program_hierarchy_instances:
  - The confirmed combination of the 2 factor: 90/90.
  - The confirmed combination of the 3 factor: 52/52.
  - Mandatory case: 6/6.
  - Case statuses: pass=24, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- program_interface_regions:
  - The confirmed combination of the 2 factor: 146/146.
  - The confirmed combination of the 3 factor: 92/92.
  - Mandatory case: 12/12.
  - Case statuses: pass=40, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- simulation_end_sources:
  - The confirmed combination of the 2 factor: 110/110.
  - The confirmed combination of the 3 factor: 95/95.
  - Mandatory case: 10/10.
  - Case statuses: pass=42, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- aggregate_literal_key:
  - The confirmed combination of the 2 factor: 104/104.
  - Mandatory case: 7/7.
  - Case statuses: pass=48, fail=0, known=0, unsupported=0, stale=0, not_run=0.

### results/icarus.json

- Environment: Icarus Verilog version 14.0 (devel) (s20260301-1708-geb2f75a2).
- Execution timestamp: 2026-12-23T00:09:17.015460+00:00.

- scheduling_visibility:
  - The confirmed combination of the 2 factor: 126/126.
  - The confirmed combination of the 3 factor: 51/51.
  - Individual mandatory cases: No objects.
  - Case statuses: pass=325, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- nba_capture:
  - The confirmed combination of the 2 factor: 162/162.
  - The confirmed combination of the 3 factor: 44/44.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- expression_context:
  - The confirmed combination of the 2 factor: 143/143.
  - The confirmed combination of the 3 factor: 63/63.
  - Mandatory case: 3/3.
  - Case statuses: pass=51, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- packed_part_select:
  - The confirmed combination of the 2 factor: 162/162.
  - The confirmed combination of the 3 factor: 48/48.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- conditional_merge:
  - The confirmed combination of the 2 factor: 185/185.
  - The confirmed combination of the 3 factor: 76/76.
  - Mandatory case: 3/3.
  - Case statuses: pass=32, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- shift_context:
  - The confirmed combination of the 2 factor: 298/298.
  - The confirmed combination of the 3 factor: 92/92.
  - Mandatory case: 4/4.
  - Case statuses: pass=56, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- cast_pipeline:
  - The confirmed combination of the 2 factor: 214/214.
  - The confirmed combination of the 3 factor: 76/76.
  - Mandatory case: 3/3.
  - Case statuses: pass=32, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- task_argument_visibility:
  - The confirmed combination of the 2 factor: 137/144.
  - The confirmed combination of the 3 factor: 48/52.
  - Mandatory case: 2/3.
  - Case statuses: pass=34, fail=0, known=2, unsupported=0, stale=0, not_run=0.
- argument_binding_index:
  - The confirmed combination of the 2 factor: 104/162.
  - The confirmed combination of the 3 factor: 27/63.
  - Mandatory case: 1/5.
  - Case statuses: pass=18, fail=0, known=18, unsupported=0, stale=0, not_run=0.
- packed_structure:
  - The confirmed combination of the 2 factor: 186/186.
  - The confirmed combination of the 3 factor: 52/52.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- case_matching:
  - The confirmed combination of the 2 factor: 220/220.
  - The confirmed combination of the 3 factor: 82/82.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- port_connection:
  - The confirmed combination of the 2 factor: 204/204.
  - The confirmed combination of the 3 factor: 56/56.
  - Mandatory case: 5/5.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- unpacked_array_copy:
  - The confirmed combination of the 2 factor: 122/148.
  - The confirmed combination of the 3 factor: 38/52.
  - Mandatory case: 2/3.
  - Case statuses: pass=30, fail=0, known=6, unsupported=0, stale=0, not_run=0.
- bit_vector_queries:
  - The confirmed combination of the 2 factor: 285/285.
  - The confirmed combination of the 3 factor: 108/108.
  - Mandatory case: 4/4.
  - Case statuses: pass=60, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- streaming_permutation:
  - The confirmed combination of the 2 factor: 149/182.
  - The confirmed combination of the 3 factor: 44/68.
  - Mandatory case: 2/4.
  - Case statuses: pass=28, fail=0, known=8, unsupported=0, stale=0, not_run=0.
- comparison_context:
  - The confirmed combination of the 2 factor: 302/302.
  - The confirmed combination of the 3 factor: 174/174.
  - Mandatory case: 4/4.
  - Case statuses: pass=100, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- array_reduction_pipeline:
  - The confirmed combination of the 2 factor: 261/261.
  - The confirmed combination of the 3 factor: 162/162.
  - Mandatory case: 8/8.
  - Case statuses: pass=72, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- variable_bit_index:
  - The confirmed combination of the 2 factor: 217/253.
  - The confirmed combination of the 3 factor: 68/106.
  - Mandatory case: 3/4.
  - Case statuses: pass=26, fail=0, known=18, unsupported=0, stale=0, not_run=0.
- queue_update_capacity:
  - The confirmed combination of the 2 factor: 245/258.
  - The confirmed combination of the 3 factor: 100/120.
  - Mandatory case: 4/5.
  - Case statuses: pass=41, fail=0, known=7, unsupported=0, stale=0, not_run=0.
- queue_element_reference:
  - The confirmed combination of the 2 factor: 0/257.
  - The confirmed combination of the 3 factor: 0/96.
  - Mandatory case: 0/5.
  - Case statuses: pass=0, fail=0, known=60, unsupported=0, stale=0, not_run=0.
- division_context:
  - The confirmed combination of the 2 factor: 283/283.
  - The confirmed combination of the 3 factor: 98/98.
  - Mandatory case: 5/5.
  - Case statuses: pass=72, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- dynamic_array_resize:
  - The confirmed combination of the 2 factor: 219/219.
  - The confirmed combination of the 3 factor: 96/96.
  - Mandatory case: 5/5.
  - Case statuses: pass=38, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- concatenated_assignment:
  - The confirmed combination of the 2 factor: 265/265.
  - The confirmed combination of the 3 factor: 126/126.
  - Mandatory case: 5/5.
  - Case statuses: pass=72, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- packed_logical_reduction:
  - The confirmed combination of the 2 factor: 218/218.
  - The confirmed combination of the 3 factor: 142/142.
  - Mandatory case: 6/6.
  - Case statuses: pass=70, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- logical_short_circuit:
  - The confirmed combination of the 2 factor: 214/214.
  - The confirmed combination of the 3 factor: 236/236.
  - Mandatory case: 5/5.
  - Case statuses: pass=92, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- edge_event_expression:
  - The confirmed combination of the 2 factor: 259/259.
  - The confirmed combination of the 3 factor: 152/152.
  - Mandatory case: 5/5.
  - Case statuses: pass=64, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- event_or_iff:
  - The confirmed combination of the 2 factor: 0/104.
  - The confirmed combination of the 3 factor: 0/59.
  - Mandatory case: 0/4.
  - Case statuses: pass=0, fail=0, known=27, unsupported=0, stale=0, not_run=0.
- heap_file_monitor_context:
  - The confirmed combination of the 2 factor: 0/40.
  - Mandatory case: 0/3.
  - Case statuses: pass=0, fail=0, known=18, unsupported=0, stale=0, not_run=0.
- compound_shift_target:
  - The confirmed combination of the 2 factor: 308/308.
  - The confirmed combination of the 3 factor: 90/90.
  - Mandatory case: 4/4.
  - Case statuses: pass=40, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- membership_container:
  - The confirmed combination of the 2 factor: 0/305.
  - The confirmed combination of the 3 factor: 0/174.
  - Mandatory case: 0/5.
  - Case statuses: pass=0, fail=0, known=46, unsupported=0, stale=0, not_run=0.
- membership_range:
  - The confirmed combination of the 2 factor: 0/303.
  - The confirmed combination of the 3 factor: 0/178.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=46, unsupported=0, stale=0, not_run=0.
- case_inside_selection:
  - The confirmed combination of the 2 factor: 0/315.
  - The confirmed combination of the 3 factor: 0/154.
  - Mandatory case: 0/7.
  - Case statuses: pass=0, fail=0, known=34, unsupported=0, stale=0, not_run=0.
- clocking_input_sampling:
  - The confirmed combination of the 2 factor: 0/165.
  - The confirmed combination of the 3 factor: 0/72.
  - Mandatory case: 0/5.
  - Case statuses: pass=0, fail=0, known=36, unsupported=0, stale=0, not_run=0.
- assertion_sample_visibility:
  - The confirmed combination of the 2 factor: 0/225.
  - The confirmed combination of the 3 factor: 0/96.
  - Mandatory case: 0/7.
  - Case statuses: pass=0, fail=0, known=36, unsupported=0, stale=0, not_run=0.
- container_wait_visibility:
  - The confirmed combination of the 2 factor: 205/214.
  - The confirmed combination of the 3 factor: 75/88.
  - Mandatory case: 4/6.
  - Case statuses: pass=32, fail=0, known=4, unsupported=0, stale=0, not_run=0.
- class_method_reference:
  - The confirmed combination of the 2 factor: 202/202.
  - The confirmed combination of the 3 factor: 99/99.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- function_loop_return:
  - The confirmed combination of the 2 factor: 161/161.
  - The confirmed combination of the 3 factor: 120/120.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- loop_assignment_order:
  - The confirmed combination of the 2 factor: 246/246.
  - The confirmed combination of the 3 factor: 111/111.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- implicit_process_visibility:
  - The confirmed combination of the 2 factor: 242/242.
  - The confirmed combination of the 3 factor: 96/96.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generate_scope_lookup:
  - The confirmed combination of the 2 factor: 148/148.
  - The confirmed combination of the 3 factor: 68/68.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- default_argument_scope:
  - The confirmed combination of the 2 factor: 159/159.
  - The confirmed combination of the 3 factor: 128/128.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- event_task_scope:
  - The confirmed combination of the 2 factor: 0/109.
  - The confirmed combination of the 3 factor: 0/52.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=13, unsupported=0, stale=0, not_run=0.
- continuous_delay_inertial:
  - The confirmed combination of the 2 factor: 134/141.
  - The confirmed combination of the 3 factor: 114/129.
  - Mandatory case: 5/7.
  - Case statuses: pass=57, fail=0, known=6, unsupported=0, stale=0, not_run=0.
- port_import_scope:
  - The confirmed combination of the 2 factor: 158/158.
  - The confirmed combination of the 3 factor: 141/141.
  - Mandatory case: 6/6.
  - Case statuses: pass=39, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- typed_memory_file:
  - The confirmed combination of the 2 factor: 248/248.
  - The confirmed combination of the 3 factor: 82/82.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- program_descendant_shutdown:
  - The confirmed combination of the 2 factor: 0/109.
  - The confirmed combination of the 3 factor: 0/38.
  - Mandatory case: 0/4.
  - Case statuses: pass=0, fail=0, known=18, unsupported=0, stale=0, not_run=0.
- implicit_port_nettype:
  - The confirmed combination of the 2 factor: 90/156.
  - The confirmed combination of the 3 factor: 28/72.
  - Mandatory case: 2/6.
  - Case statuses: pass=14, fail=0, known=26, unsupported=0, stale=0, not_run=0.
- generated_interface_binding:
  - The confirmed combination of the 2 factor: 0/165.
  - The confirmed combination of the 3 factor: 0/74.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=36, unsupported=0, stale=0, not_run=0.
- program_reactive_handoff:
  - The confirmed combination of the 2 factor: 0/183.
  - The confirmed combination of the 3 factor: 0/84.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=36, unsupported=0, stale=0, not_run=0.
- configuration_generated_shape:
  - The confirmed combination of the 2 factor: 0/213.
  - The confirmed combination of the 3 factor: 0/80.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=41, unsupported=0, stale=0, not_run=0.
- udp_array_strength:
  - The confirmed combination of the 2 factor: 21/182.
  - The confirmed combination of the 3 factor: 4/80.
  - Mandatory case: 1/6.
  - Case statuses: pass=1, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- generated_udp_state:
  - The confirmed combination of the 2 factor: 165/165.
  - The confirmed combination of the 3 factor: 68/68.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- interface_header_import:
  - The confirmed combination of the 2 factor: 183/183.
  - The confirmed combination of the 3 factor: 78/78.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- mailbox_class_alias:
  - The confirmed combination of the 2 factor: 0/245.
  - The confirmed combination of the 3 factor: 0/92.
  - Mandatory case: 0/9.
  - Case statuses: pass=0, fail=0, known=36, unsupported=0, stale=0, not_run=0.
- distribution_expression_binding:
  - The confirmed combination of the 2 factor: 0/154.
  - The confirmed combination of the 3 factor: 0/81.
  - Mandatory case: 0/8.
  - Case statuses: pass=0, fail=0, known=31, unsupported=0, stale=0, not_run=0.
- generate_default_disable:
  - The confirmed combination of the 2 factor: 0/93.
  - The confirmed combination of the 3 factor: 0/60.
  - Mandatory case: 0/4.
  - Case statuses: pass=0, fail=0, known=18, unsupported=0, stale=0, not_run=0.
- array_reduction_constraint:
  - The confirmed combination of the 2 factor: 0/96.
  - The confirmed combination of the 3 factor: 0/40.
  - Mandatory case: 0/4.
  - Case statuses: pass=0, fail=0, known=13, unsupported=0, stale=0, not_run=0.
- associative_array_queries:
  - The confirmed combination of the 2 factor: 0/93.
  - The confirmed combination of the 3 factor: 0/54.
  - Mandatory case: 0/4.
  - Case statuses: pass=0, fail=0, known=18, unsupported=0, stale=0, not_run=0.
- clocking_event_iff:
  - The confirmed combination of the 2 factor: 0/109.
  - The confirmed combination of the 3 factor: 0/44.
  - Mandatory case: 0/4.
  - Case statuses: pass=0, fail=0, known=12, unsupported=0, stale=0, not_run=0.
- class_virtual_interface:
  - The confirmed combination of the 2 factor: 73/96.
  - The confirmed combination of the 3 factor: 27/48.
  - Mandatory case: 2/4.
  - Case statuses: pass=7, fail=0, known=6, unsupported=0, stale=0, not_run=0.
- resolved_strength_format:
  - The confirmed combination of the 2 factor: 87/87.
  - The confirmed combination of the 3 factor: 78/78.
  - Mandatory case: 4/4.
  - Case statuses: pass=31, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- class_array_shallow_copy:
  - The confirmed combination of the 2 factor: 0/108.
  - The confirmed combination of the 3 factor: 0/60.
  - Mandatory case: 0/4.
  - Case statuses: pass=0, fail=0, known=18, unsupported=0, stale=0, not_run=0.
- dpi_openarray_shape:
  - The confirmed combination of the 2 factor: 0/100.
  - The confirmed combination of the 3 factor: 0/72.
  - Mandatory case: 0/4.
  - Case statuses: pass=0, fail=0, known=30, unsupported=0, stale=0, not_run=0.
- clocking_assertion_sampling:
  - The confirmed combination of the 2 factor: 0/109.
  - The confirmed combination of the 3 factor: 0/50.
  - Mandatory case: 0/4.
  - Case statuses: pass=0, fail=0, known=18, unsupported=0, stale=0, not_run=0.
- constraint_inheritance:
  - The confirmed combination of the 2 factor: 0/70.
  - The confirmed combination of the 3 factor: 0/40.
  - Mandatory case: 0/4.
  - Case statuses: pass=0, fail=0, known=13, unsupported=0, stale=0, not_run=0.
- dpi_nba_capture:
  - The confirmed combination of the 2 factor: 0/81.
  - The confirmed combination of the 3 factor: 0/48.
  - Mandatory case: 0/4.
  - Case statuses: pass=0, fail=0, known=18, unsupported=0, stale=0, not_run=0.
- aggregate_event_lifetime:
  - The confirmed combination of the 2 factor: 0/123.
  - The confirmed combination of the 3 factor: 0/54.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=18, unsupported=0, stale=0, not_run=0.
- sv_dpi_array_queries:
  - The confirmed combination of the 2 factor: 0/176.
  - The confirmed combination of the 3 factor: 0/63.
  - Mandatory case: 0/7.
  - Case statuses: pass=0, fail=0, known=16, unsupported=0, stale=0, not_run=0.
- sdf_conditional_paths:
  - The confirmed combination of the 2 factor: 90/109.
  - The confirmed combination of the 3 factor: 27/46.
  - Mandatory case: 5/7.
  - Case statuses: pass=9, fail=0, known=9, unsupported=0, stale=0, not_run=0.
- checker_assertion_sampling:
  - The confirmed combination of the 2 factor: 0/174.
  - The confirmed combination of the 3 factor: 0/63.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=27, unsupported=0, stale=0, not_run=0.
- program_assertion_attempts:
  - The confirmed combination of the 2 factor: 0/138.
  - The confirmed combination of the 3 factor: 0/75.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=27, unsupported=0, stale=0, not_run=0.
- container_coverage_sampling:
  - The confirmed combination of the 2 factor: 0/172.
  - The confirmed combination of the 3 factor: 0/79.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=33, unsupported=0, stale=0, not_run=0.
- deferred_disable_reports:
  - The confirmed combination of the 2 factor: 0/151.
  - The confirmed combination of the 3 factor: 0/92.
  - Mandatory case: 0/10.
  - Case statuses: pass=0, fail=0, known=31, unsupported=0, stale=0, not_run=0.
- event_rebinding:
  - The confirmed combination of the 2 factor: 0/138.
  - The confirmed combination of the 3 factor: 0/69.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=27, unsupported=0, stale=0, not_run=0.
- clocking_named_event:
  - The confirmed combination of the 2 factor: 0/100.
  - The confirmed combination of the 3 factor: 0/40.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- deferred_argument_capture:
  - The confirmed combination of the 2 factor: 0/145.
  - The confirmed combination of the 3 factor: 0/71.
  - Mandatory case: 0/7.
  - Case statuses: pass=0, fail=0, known=29, unsupported=0, stale=0, not_run=0.
- generated_enum_navigation:
  - The confirmed combination of the 2 factor: 181/181.
  - The confirmed combination of the 3 factor: 110/110.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- package_nba_capture:
  - The confirmed combination of the 2 factor: 0/183.
  - The confirmed combination of the 3 factor: 0/126.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=36, unsupported=0, stale=0, not_run=0.
- package_change_observers:
  - The confirmed combination of the 2 factor: 0/225.
  - The confirmed combination of the 3 factor: 0/122.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=36, unsupported=0, stale=0, not_run=0.
- class_method_package_lookup:
  - The confirmed combination of the 2 factor: 0/244.
  - The confirmed combination of the 3 factor: 0/110.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=34, unsupported=0, stale=0, not_run=0.
- generated_subroutine_binding:
  - The confirmed combination of the 2 factor: 228/228.
  - The confirmed combination of the 3 factor: 112/112.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- class_conditional_return:
  - The confirmed combination of the 2 factor: 183/183.
  - The confirmed combination of the 3 factor: 135/135.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generated_process_loop_transfer:
  - The confirmed combination of the 2 factor: 293/293.
  - The confirmed combination of the 3 factor: 160/160.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- interface_array_query_walk:
  - The confirmed combination of the 2 factor: 274/274.
  - The confirmed combination of the 3 factor: 96/96.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generated_constant_expression_shape:
  - The confirmed combination of the 2 factor: 297/297.
  - The confirmed combination of the 3 factor: 132/132.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- formatted_scan_partial_write:
  - The confirmed combination of the 2 factor: 274/292.
  - The confirmed combination of the 3 factor: 98/142.
  - Mandatory case: 5/6.
  - Case statuses: pass=24, fail=0, known=12, unsupported=0, stale=0, not_run=0.
- program_task_frame_lifetime:
  - The confirmed combination of the 2 factor: 150/249.
  - The confirmed combination of the 3 factor: 32/100.
  - Mandatory case: 2/6.
  - Case statuses: pass=6, fail=0, known=30, unsupported=0, stale=0, not_run=0.
- package_array_query_scope:
  - The confirmed combination of the 2 factor: 0/249.
  - The confirmed combination of the 3 factor: 0/118.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=36, unsupported=0, stale=0, not_run=0.
- named_event_loop_transfer:
  - The confirmed combination of the 2 factor: 0/223.
  - The confirmed combination of the 3 factor: 0/140.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=36, unsupported=0, stale=0, not_run=0.
- time_scope_delay:
  - The confirmed combination of the 2 factor: 270/291.
  - The confirmed combination of the 3 factor: 124/136.
  - Mandatory case: 4/6.
  - Case statuses: pass=44, fail=0, known=4, unsupported=0, stale=0, not_run=0.
- literal_context_extension:
  - The confirmed combination of the 2 factor: 303/303.
  - The confirmed combination of the 3 factor: 148/148.
  - Mandatory case: 8/8.
  - Case statuses: pass=66, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- gate_array_connection:
  - The confirmed combination of the 2 factor: 255/278.
  - The confirmed combination of the 3 factor: 98/135.
  - Mandatory case: 4/6.
  - Case statuses: pass=34, fail=0, known=17, unsupported=0, stale=0, not_run=0.
- macro_expansion_context:
  - The confirmed combination of the 2 factor: 395/463.
  - Mandatory case: 8/9.
  - Case statuses: pass=98, fail=0, known=16, unsupported=0, stale=0, not_run=0.
- force_release_visibility:
  - The confirmed combination of the 2 factor: 197/228.
  - The confirmed combination of the 3 factor: 54/72.
  - Mandatory case: 5/8.
  - Case statuses: pass=54, fail=0, known=18, unsupported=0, stale=0, not_run=0.
- implicit_sensitivity_update:
  - The confirmed combination of the 2 factor: 159/177.
  - Mandatory case: 21/25.
  - Case statuses: pass=53, fail=0, known=8, unsupported=0, stale=0, not_run=0.
- interface_member_expression:
  - The confirmed combination of the 2 factor: 0/264.
  - Mandatory case: 0/7.
  - Case statuses: pass=0, fail=0, known=49, unsupported=0, stale=0, not_run=0.
- loop_control_scheduling:
  - The confirmed combination of the 2 factor: 82/82.
  - The confirmed combination of the 3 factor: 55/55.
  - Mandatory case: 6/6.
  - Case statuses: pass=55, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- literal_format_display:
  - The confirmed combination of the 2 factor: 274/301.
  - Mandatory case: 6/9.
  - Case statuses: pass=79, fail=0, known=12, unsupported=0, stale=0, not_run=0.
- parameter_override_type:
  - The confirmed combination of the 2 factor: 116/120.
  - Mandatory case: 8/8.
  - Case statuses: pass=42, fail=0, known=2, unsupported=0, stale=0, not_run=0.
- assertion_vector_query:
  - The confirmed combination of the 2 factor: 64/152.
  - The confirmed combination of the 3 factor: 5/17.
  - Mandatory case: 2/7.
  - Case statuses: pass=12, fail=0, known=20, unsupported=0, stale=0, not_run=0.
- assertion_control:
  - The confirmed combination of the 2 factor: 0/221.
  - The confirmed combination of the 3 factor: 0/31.
  - Mandatory case: 0/8.
  - Case statuses: pass=0, fail=0, known=31, unsupported=0, stale=0, not_run=0.
- cycle_delay_drive:
  - The confirmed combination of the 2 factor: 0/99.
  - The confirmed combination of the 3 factor: 0/70.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=31, unsupported=0, stale=0, not_run=0.
- literal_argument_conversion:
  - The confirmed combination of the 2 factor: 169/169.
  - Mandatory case: 8/8.
  - Case statuses: pass=62, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- hierarchical_process_control:
  - The confirmed combination of the 2 factor: 102/113.
  - The confirmed combination of the 3 factor: 30/36.
  - Mandatory case: 6/7.
  - Case statuses: pass=36, fail=0, known=6, unsupported=0, stale=0, not_run=0.
- hierarchical_name_display:
  - The confirmed combination of the 2 factor: 125/143.
  - The confirmed combination of the 3 factor: 23/27.
  - Mandatory case: 5/7.
  - Case statuses: pass=59, fail=0, known=6, unsupported=0, stale=0, not_run=0.
- array_query_loop:
  - The confirmed combination of the 2 factor: 64/151.
  - Mandatory case: 2/7.
  - Case statuses: pass=14, fail=0, known=26, unsupported=0, stale=0, not_run=0.
- delay_value_form:
  - The confirmed combination of the 2 factor: 126/126.
  - Mandatory case: 7/7.
  - Case statuses: pass=60, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- package_name_lookup:
  - The confirmed combination of the 2 factor: 88/88.
  - The confirmed combination of the 3 factor: 37/37.
  - Mandatory case: 7/7.
  - Case statuses: pass=37, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- escaped_name_binding:
  - The confirmed combination of the 2 factor: 100/100.
  - Mandatory case: 7/7.
  - Case statuses: pass=29, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- scoped_class_declaration:
  - The confirmed combination of the 2 factor: 100/100.
  - The confirmed combination of the 3 factor: 48/48.
  - Mandatory case: 7/7.
  - Case statuses: pass=48, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- case_literal_wildcard:
  - The confirmed combination of the 2 factor: 91/112.
  - The confirmed combination of the 3 factor: 18/24.
  - Mandatory case: 5/7.
  - Case statuses: pass=18, fail=0, known=6, unsupported=0, stale=0, not_run=0.
- program_hierarchy_instances:
  - The confirmed combination of the 2 factor: 0/90.
  - The confirmed combination of the 3 factor: 0/52.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- program_interface_regions:
  - The confirmed combination of the 2 factor: 102/146.
  - The confirmed combination of the 3 factor: 43/92.
  - Mandatory case: 5/12.
  - Case statuses: pass=15, fail=0, known=25, unsupported=0, stale=0, not_run=0.
- simulation_end_sources:
  - The confirmed combination of the 2 factor: 98/110.
  - The confirmed combination of the 3 factor: 84/95.
  - Mandatory case: 7/10.
  - Case statuses: pass=38, fail=0, known=4, unsupported=0, stale=0, not_run=0.
- aggregate_literal_key:
  - The confirmed combination of the 2 factor: 0/104.
  - Mandatory case: 0/7.
  - Case statuses: pass=0, fail=0, known=48, unsupported=0, stale=0, not_run=0.

### results/kirimasim.json

- Environment: kirimasim 0.7.1 (commit 053feadaa250), built with GNU 13.3.0.
- Execution timestamp: 2026-12-23T00:44:38.292836+00:00.

- scheduling_visibility:
  - The confirmed combination of the 2 factor: 126/126.
  - The confirmed combination of the 3 factor: 51/51.
  - Individual mandatory cases: No objects.
  - Case statuses: pass=325, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- nba_capture:
  - The confirmed combination of the 2 factor: 162/162.
  - The confirmed combination of the 3 factor: 44/44.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- expression_context:
  - The confirmed combination of the 2 factor: 143/143.
  - The confirmed combination of the 3 factor: 63/63.
  - Mandatory case: 3/3.
  - Case statuses: pass=51, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- packed_part_select:
  - The confirmed combination of the 2 factor: 162/162.
  - The confirmed combination of the 3 factor: 48/48.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- conditional_merge:
  - The confirmed combination of the 2 factor: 185/185.
  - The confirmed combination of the 3 factor: 76/76.
  - Mandatory case: 3/3.
  - Case statuses: pass=32, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- shift_context:
  - The confirmed combination of the 2 factor: 298/298.
  - The confirmed combination of the 3 factor: 92/92.
  - Mandatory case: 4/4.
  - Case statuses: pass=56, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- cast_pipeline:
  - The confirmed combination of the 2 factor: 214/214.
  - The confirmed combination of the 3 factor: 76/76.
  - Mandatory case: 3/3.
  - Case statuses: pass=32, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- task_argument_visibility:
  - The confirmed combination of the 2 factor: 144/144.
  - The confirmed combination of the 3 factor: 52/52.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- argument_binding_index:
  - The confirmed combination of the 2 factor: 162/162.
  - The confirmed combination of the 3 factor: 63/63.
  - Mandatory case: 5/5.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- packed_structure:
  - The confirmed combination of the 2 factor: 186/186.
  - The confirmed combination of the 3 factor: 52/52.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- case_matching:
  - The confirmed combination of the 2 factor: 220/220.
  - The confirmed combination of the 3 factor: 82/82.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- port_connection:
  - The confirmed combination of the 2 factor: 204/204.
  - The confirmed combination of the 3 factor: 56/56.
  - Mandatory case: 5/5.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- unpacked_array_copy:
  - The confirmed combination of the 2 factor: 148/148.
  - The confirmed combination of the 3 factor: 52/52.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- bit_vector_queries:
  - The confirmed combination of the 2 factor: 285/285.
  - The confirmed combination of the 3 factor: 108/108.
  - Mandatory case: 4/4.
  - Case statuses: pass=60, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- streaming_permutation:
  - The confirmed combination of the 2 factor: 182/182.
  - The confirmed combination of the 3 factor: 68/68.
  - Mandatory case: 4/4.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- comparison_context:
  - The confirmed combination of the 2 factor: 302/302.
  - The confirmed combination of the 3 factor: 174/174.
  - Mandatory case: 4/4.
  - Case statuses: pass=100, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- array_reduction_pipeline:
  - The confirmed combination of the 2 factor: 261/261.
  - The confirmed combination of the 3 factor: 162/162.
  - Mandatory case: 8/8.
  - Case statuses: pass=72, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- variable_bit_index:
  - The confirmed combination of the 2 factor: 253/253.
  - The confirmed combination of the 3 factor: 106/106.
  - Mandatory case: 4/4.
  - Case statuses: pass=44, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- queue_update_capacity:
  - The confirmed combination of the 2 factor: 258/258.
  - The confirmed combination of the 3 factor: 120/120.
  - Mandatory case: 5/5.
  - Case statuses: pass=48, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- queue_element_reference:
  - The confirmed combination of the 2 factor: 257/257.
  - The confirmed combination of the 3 factor: 96/96.
  - Mandatory case: 5/5.
  - Case statuses: pass=60, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- division_context:
  - The confirmed combination of the 2 factor: 283/283.
  - The confirmed combination of the 3 factor: 98/98.
  - Mandatory case: 5/5.
  - Case statuses: pass=72, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- dynamic_array_resize:
  - The confirmed combination of the 2 factor: 219/219.
  - The confirmed combination of the 3 factor: 96/96.
  - Mandatory case: 5/5.
  - Case statuses: pass=38, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- concatenated_assignment:
  - The confirmed combination of the 2 factor: 265/265.
  - The confirmed combination of the 3 factor: 126/126.
  - Mandatory case: 5/5.
  - Case statuses: pass=72, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- packed_logical_reduction:
  - The confirmed combination of the 2 factor: 218/218.
  - The confirmed combination of the 3 factor: 142/142.
  - Mandatory case: 6/6.
  - Case statuses: pass=70, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- logical_short_circuit:
  - The confirmed combination of the 2 factor: 214/214.
  - The confirmed combination of the 3 factor: 236/236.
  - Mandatory case: 5/5.
  - Case statuses: pass=92, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- edge_event_expression:
  - The confirmed combination of the 2 factor: 259/259.
  - The confirmed combination of the 3 factor: 152/152.
  - Mandatory case: 5/5.
  - Case statuses: pass=64, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- event_or_iff:
  - The confirmed combination of the 2 factor: 104/104.
  - The confirmed combination of the 3 factor: 59/59.
  - Mandatory case: 4/4.
  - Case statuses: pass=27, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- heap_file_monitor_context:
  - The confirmed combination of the 2 factor: 40/40.
  - Mandatory case: 3/3.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- compound_shift_target:
  - The confirmed combination of the 2 factor: 308/308.
  - The confirmed combination of the 3 factor: 90/90.
  - Mandatory case: 4/4.
  - Case statuses: pass=40, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- membership_container:
  - The confirmed combination of the 2 factor: 305/305.
  - The confirmed combination of the 3 factor: 174/174.
  - Mandatory case: 5/5.
  - Case statuses: pass=46, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- membership_range:
  - The confirmed combination of the 2 factor: 303/303.
  - The confirmed combination of the 3 factor: 178/178.
  - Mandatory case: 6/6.
  - Case statuses: pass=46, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- case_inside_selection:
  - The confirmed combination of the 2 factor: 315/315.
  - The confirmed combination of the 3 factor: 154/154.
  - Mandatory case: 7/7.
  - Case statuses: pass=34, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- clocking_input_sampling:
  - The confirmed combination of the 2 factor: 165/165.
  - The confirmed combination of the 3 factor: 72/72.
  - Mandatory case: 5/5.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- assertion_sample_visibility:
  - The confirmed combination of the 2 factor: 184/225.
  - The confirmed combination of the 3 factor: 68/96.
  - Mandatory case: 4/7.
  - Case statuses: pass=28, fail=0, known=0, unsupported=8, stale=0, not_run=0.
- container_wait_visibility:
  - The confirmed combination of the 2 factor: 214/214.
  - The confirmed combination of the 3 factor: 88/88.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- class_method_reference:
  - The confirmed combination of the 2 factor: 202/202.
  - The confirmed combination of the 3 factor: 99/99.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- function_loop_return:
  - The confirmed combination of the 2 factor: 161/161.
  - The confirmed combination of the 3 factor: 120/120.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- loop_assignment_order:
  - The confirmed combination of the 2 factor: 246/246.
  - The confirmed combination of the 3 factor: 111/111.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- implicit_process_visibility:
  - The confirmed combination of the 2 factor: 242/242.
  - The confirmed combination of the 3 factor: 96/96.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generate_scope_lookup:
  - The confirmed combination of the 2 factor: 148/148.
  - The confirmed combination of the 3 factor: 68/68.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- default_argument_scope:
  - The confirmed combination of the 2 factor: 159/159.
  - The confirmed combination of the 3 factor: 128/128.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- event_task_scope:
  - The confirmed combination of the 2 factor: 109/109.
  - The confirmed combination of the 3 factor: 52/52.
  - Mandatory case: 6/6.
  - Case statuses: pass=13, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- continuous_delay_inertial:
  - The confirmed combination of the 2 factor: 141/141.
  - The confirmed combination of the 3 factor: 129/129.
  - Mandatory case: 7/7.
  - Case statuses: pass=63, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- port_import_scope:
  - The confirmed combination of the 2 factor: 158/158.
  - The confirmed combination of the 3 factor: 141/141.
  - Mandatory case: 6/6.
  - Case statuses: pass=39, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- typed_memory_file:
  - The confirmed combination of the 2 factor: 248/248.
  - The confirmed combination of the 3 factor: 82/82.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- program_descendant_shutdown:
  - The confirmed combination of the 2 factor: 109/109.
  - The confirmed combination of the 3 factor: 38/38.
  - Mandatory case: 4/4.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- implicit_port_nettype:
  - The confirmed combination of the 2 factor: 156/156.
  - The confirmed combination of the 3 factor: 72/72.
  - Mandatory case: 6/6.
  - Case statuses: pass=40, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generated_interface_binding:
  - The confirmed combination of the 2 factor: 165/165.
  - The confirmed combination of the 3 factor: 74/74.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- program_reactive_handoff:
  - The confirmed combination of the 2 factor: 183/183.
  - The confirmed combination of the 3 factor: 84/84.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- configuration_generated_shape:
  - The confirmed combination of the 2 factor: 213/213.
  - The confirmed combination of the 3 factor: 80/80.
  - Mandatory case: 6/6.
  - Case statuses: pass=41, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- udp_array_strength:
  - The confirmed combination of the 2 factor: 182/182.
  - The confirmed combination of the 3 factor: 80/80.
  - Mandatory case: 6/6.
  - Case statuses: pass=25, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generated_udp_state:
  - The confirmed combination of the 2 factor: 165/165.
  - The confirmed combination of the 3 factor: 68/68.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- interface_header_import:
  - The confirmed combination of the 2 factor: 183/183.
  - The confirmed combination of the 3 factor: 78/78.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- mailbox_class_alias:
  - The confirmed combination of the 2 factor: 206/245.
  - The confirmed combination of the 3 factor: 63/92.
  - Mandatory case: 7/9.
  - Case statuses: pass=27, fail=0, known=0, unsupported=9, stale=0, not_run=0.
- distribution_expression_binding:
  - The confirmed combination of the 2 factor: 154/154.
  - The confirmed combination of the 3 factor: 81/81.
  - Mandatory case: 8/8.
  - Case statuses: pass=31, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generate_default_disable:
  - The confirmed combination of the 2 factor: 93/93.
  - The confirmed combination of the 3 factor: 60/60.
  - Mandatory case: 4/4.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- array_reduction_constraint:
  - The confirmed combination of the 2 factor: 0/96.
  - The confirmed combination of the 3 factor: 0/40.
  - Mandatory case: 0/4.
  - Case statuses: pass=0, fail=0, known=0, unsupported=13, stale=0, not_run=0.
- associative_array_queries:
  - The confirmed combination of the 2 factor: 93/93.
  - The confirmed combination of the 3 factor: 54/54.
  - Mandatory case: 4/4.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- clocking_event_iff:
  - The confirmed combination of the 2 factor: 109/109.
  - The confirmed combination of the 3 factor: 44/44.
  - Mandatory case: 4/4.
  - Case statuses: pass=12, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- class_virtual_interface:
  - The confirmed combination of the 2 factor: 96/96.
  - The confirmed combination of the 3 factor: 48/48.
  - Mandatory case: 4/4.
  - Case statuses: pass=13, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- resolved_strength_format:
  - The confirmed combination of the 2 factor: 87/87.
  - The confirmed combination of the 3 factor: 78/78.
  - Mandatory case: 4/4.
  - Case statuses: pass=31, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- class_array_shallow_copy:
  - The confirmed combination of the 2 factor: 108/108.
  - The confirmed combination of the 3 factor: 60/60.
  - Mandatory case: 4/4.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- dpi_openarray_shape:
  - The confirmed combination of the 2 factor: 100/100.
  - The confirmed combination of the 3 factor: 72/72.
  - Mandatory case: 4/4.
  - Case statuses: pass=30, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- clocking_assertion_sampling:
  - The confirmed combination of the 2 factor: 0/109.
  - The confirmed combination of the 3 factor: 0/50.
  - Mandatory case: 0/4.
  - Case statuses: pass=0, fail=0, known=0, unsupported=18, stale=0, not_run=0.
- constraint_inheritance:
  - The confirmed combination of the 2 factor: 70/70.
  - The confirmed combination of the 3 factor: 40/40.
  - Mandatory case: 4/4.
  - Case statuses: pass=13, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- dpi_nba_capture:
  - The confirmed combination of the 2 factor: 81/81.
  - The confirmed combination of the 3 factor: 48/48.
  - Mandatory case: 4/4.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- aggregate_event_lifetime:
  - The confirmed combination of the 2 factor: 123/123.
  - The confirmed combination of the 3 factor: 54/54.
  - Mandatory case: 6/6.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- sv_dpi_array_queries:
  - The confirmed combination of the 2 factor: 146/176.
  - The confirmed combination of the 3 factor: 37/63.
  - Mandatory case: 4/7.
  - Case statuses: pass=10, fail=0, known=0, unsupported=6, stale=0, not_run=0.
- sdf_conditional_paths:
  - The confirmed combination of the 2 factor: 109/109.
  - The confirmed combination of the 3 factor: 46/46.
  - Mandatory case: 7/7.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- checker_assertion_sampling:
  - The confirmed combination of the 2 factor: 0/174.
  - The confirmed combination of the 3 factor: 0/63.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=0, unsupported=27, stale=0, not_run=0.
- program_assertion_attempts:
  - The confirmed combination of the 2 factor: 118/138.
  - The confirmed combination of the 3 factor: 57/75.
  - Mandatory case: 3/6.
  - Case statuses: pass=21, fail=0, known=0, unsupported=6, stale=0, not_run=0.
- container_coverage_sampling:
  - The confirmed combination of the 2 factor: 172/172.
  - The confirmed combination of the 3 factor: 79/79.
  - Mandatory case: 6/6.
  - Case statuses: pass=33, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- deferred_disable_reports:
  - The confirmed combination of the 2 factor: 151/151.
  - The confirmed combination of the 3 factor: 92/92.
  - Mandatory case: 10/10.
  - Case statuses: pass=31, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- event_rebinding:
  - The confirmed combination of the 2 factor: 138/138.
  - The confirmed combination of the 3 factor: 69/69.
  - Mandatory case: 6/6.
  - Case statuses: pass=27, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- clocking_named_event:
  - The confirmed combination of the 2 factor: 100/100.
  - The confirmed combination of the 3 factor: 40/40.
  - Mandatory case: 6/6.
  - Case statuses: pass=24, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- deferred_argument_capture:
  - The confirmed combination of the 2 factor: 145/145.
  - The confirmed combination of the 3 factor: 71/71.
  - Mandatory case: 7/7.
  - Case statuses: pass=29, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generated_enum_navigation:
  - The confirmed combination of the 2 factor: 181/181.
  - The confirmed combination of the 3 factor: 110/110.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- package_nba_capture:
  - The confirmed combination of the 2 factor: 183/183.
  - The confirmed combination of the 3 factor: 126/126.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- package_change_observers:
  - The confirmed combination of the 2 factor: 225/225.
  - The confirmed combination of the 3 factor: 122/122.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- class_method_package_lookup:
  - The confirmed combination of the 2 factor: 244/244.
  - The confirmed combination of the 3 factor: 110/110.
  - Mandatory case: 6/6.
  - Case statuses: pass=34, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generated_subroutine_binding:
  - The confirmed combination of the 2 factor: 228/228.
  - The confirmed combination of the 3 factor: 112/112.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- class_conditional_return:
  - The confirmed combination of the 2 factor: 183/183.
  - The confirmed combination of the 3 factor: 135/135.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generated_process_loop_transfer:
  - The confirmed combination of the 2 factor: 293/293.
  - The confirmed combination of the 3 factor: 160/160.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- interface_array_query_walk:
  - The confirmed combination of the 2 factor: 274/274.
  - The confirmed combination of the 3 factor: 96/96.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generated_constant_expression_shape:
  - The confirmed combination of the 2 factor: 297/297.
  - The confirmed combination of the 3 factor: 132/132.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- formatted_scan_partial_write:
  - The confirmed combination of the 2 factor: 292/292.
  - The confirmed combination of the 3 factor: 142/142.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- program_task_frame_lifetime:
  - The confirmed combination of the 2 factor: 249/249.
  - The confirmed combination of the 3 factor: 100/100.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- package_array_query_scope:
  - The confirmed combination of the 2 factor: 249/249.
  - The confirmed combination of the 3 factor: 118/118.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- named_event_loop_transfer:
  - The confirmed combination of the 2 factor: 223/223.
  - The confirmed combination of the 3 factor: 140/140.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- time_scope_delay:
  - The confirmed combination of the 2 factor: 291/291.
  - The confirmed combination of the 3 factor: 136/136.
  - Mandatory case: 6/6.
  - Case statuses: pass=48, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- literal_context_extension:
  - The confirmed combination of the 2 factor: 303/303.
  - The confirmed combination of the 3 factor: 148/148.
  - Mandatory case: 8/8.
  - Case statuses: pass=66, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- gate_array_connection:
  - The confirmed combination of the 2 factor: 278/278.
  - The confirmed combination of the 3 factor: 135/135.
  - Mandatory case: 6/6.
  - Case statuses: pass=51, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- macro_expansion_context:
  - The confirmed combination of the 2 factor: 463/463.
  - Mandatory case: 9/9.
  - Case statuses: pass=114, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- force_release_visibility:
  - The confirmed combination of the 2 factor: 228/228.
  - The confirmed combination of the 3 factor: 72/72.
  - Mandatory case: 8/8.
  - Case statuses: pass=72, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- implicit_sensitivity_update:
  - The confirmed combination of the 2 factor: 177/177.
  - Mandatory case: 25/25.
  - Case statuses: pass=61, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- interface_member_expression:
  - The confirmed combination of the 2 factor: 264/264.
  - Mandatory case: 7/7.
  - Case statuses: pass=49, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- loop_control_scheduling:
  - The confirmed combination of the 2 factor: 82/82.
  - The confirmed combination of the 3 factor: 55/55.
  - Mandatory case: 6/6.
  - Case statuses: pass=55, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- literal_format_display:
  - The confirmed combination of the 2 factor: 301/301.
  - Mandatory case: 9/9.
  - Case statuses: pass=91, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- parameter_override_type:
  - The confirmed combination of the 2 factor: 120/120.
  - Mandatory case: 8/8.
  - Case statuses: pass=44, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- assertion_vector_query:
  - The confirmed combination of the 2 factor: 152/152.
  - The confirmed combination of the 3 factor: 17/17.
  - Mandatory case: 7/7.
  - Case statuses: pass=32, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- assertion_control:
  - The confirmed combination of the 2 factor: 221/221.
  - The confirmed combination of the 3 factor: 31/31.
  - Mandatory case: 8/8.
  - Case statuses: pass=31, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- cycle_delay_drive:
  - The confirmed combination of the 2 factor: 99/99.
  - The confirmed combination of the 3 factor: 70/70.
  - Mandatory case: 6/6.
  - Case statuses: pass=31, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- literal_argument_conversion:
  - The confirmed combination of the 2 factor: 169/169.
  - Mandatory case: 8/8.
  - Case statuses: pass=62, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- hierarchical_process_control:
  - The confirmed combination of the 2 factor: 113/113.
  - The confirmed combination of the 3 factor: 36/36.
  - Mandatory case: 7/7.
  - Case statuses: pass=42, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- hierarchical_name_display:
  - The confirmed combination of the 2 factor: 143/143.
  - The confirmed combination of the 3 factor: 27/27.
  - Mandatory case: 7/7.
  - Case statuses: pass=65, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- array_query_loop:
  - The confirmed combination of the 2 factor: 151/151.
  - Mandatory case: 7/7.
  - Case statuses: pass=40, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- delay_value_form:
  - The confirmed combination of the 2 factor: 126/126.
  - Mandatory case: 7/7.
  - Case statuses: pass=60, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- package_name_lookup:
  - The confirmed combination of the 2 factor: 88/88.
  - The confirmed combination of the 3 factor: 37/37.
  - Mandatory case: 7/7.
  - Case statuses: pass=37, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- escaped_name_binding:
  - The confirmed combination of the 2 factor: 100/100.
  - Mandatory case: 7/7.
  - Case statuses: pass=29, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- scoped_class_declaration:
  - The confirmed combination of the 2 factor: 100/100.
  - The confirmed combination of the 3 factor: 48/48.
  - Mandatory case: 7/7.
  - Case statuses: pass=48, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- case_literal_wildcard:
  - The confirmed combination of the 2 factor: 112/112.
  - The confirmed combination of the 3 factor: 24/24.
  - Mandatory case: 7/7.
  - Case statuses: pass=24, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- program_hierarchy_instances:
  - The confirmed combination of the 2 factor: 90/90.
  - The confirmed combination of the 3 factor: 52/52.
  - Mandatory case: 6/6.
  - Case statuses: pass=24, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- program_interface_regions:
  - The confirmed combination of the 2 factor: 146/146.
  - The confirmed combination of the 3 factor: 92/92.
  - Mandatory case: 12/12.
  - Case statuses: pass=40, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- simulation_end_sources:
  - The confirmed combination of the 2 factor: 110/110.
  - The confirmed combination of the 3 factor: 95/95.
  - Mandatory case: 10/10.
  - Case statuses: pass=42, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- aggregate_literal_key:
  - The confirmed combination of the 2 factor: 104/104.
  - Mandatory case: 7/7.
  - Case statuses: pass=48, fail=0, known=0, unsupported=0, stale=0, not_run=0.

### results/lyra.json

- Environment: Lyra (commit bf6ca2bb34d6).
- Execution timestamp: 2026-12-23T03:13:22.267543+00:00.

- scheduling_visibility:
  - The confirmed combination of the 2 factor: 111/126.
  - The confirmed combination of the 3 factor: 36/51.
  - Individual mandatory cases: No objects.
  - Case statuses: pass=229, fail=0, known=0, unsupported=96, stale=0, not_run=0.
- nba_capture:
  - The confirmed combination of the 2 factor: 162/162.
  - The confirmed combination of the 3 factor: 44/44.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- expression_context:
  - The confirmed combination of the 2 factor: 143/143.
  - The confirmed combination of the 3 factor: 63/63.
  - Mandatory case: 3/3.
  - Case statuses: pass=51, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- packed_part_select:
  - The confirmed combination of the 2 factor: 162/162.
  - The confirmed combination of the 3 factor: 48/48.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- conditional_merge:
  - The confirmed combination of the 2 factor: 185/185.
  - The confirmed combination of the 3 factor: 76/76.
  - Mandatory case: 3/3.
  - Case statuses: pass=32, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- shift_context:
  - The confirmed combination of the 2 factor: 298/298.
  - The confirmed combination of the 3 factor: 92/92.
  - Mandatory case: 4/4.
  - Case statuses: pass=56, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- cast_pipeline:
  - The confirmed combination of the 2 factor: 214/214.
  - The confirmed combination of the 3 factor: 76/76.
  - Mandatory case: 3/3.
  - Case statuses: pass=32, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- task_argument_visibility:
  - The confirmed combination of the 2 factor: 144/144.
  - The confirmed combination of the 3 factor: 52/52.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- argument_binding_index:
  - The confirmed combination of the 2 factor: 162/162.
  - The confirmed combination of the 3 factor: 63/63.
  - Mandatory case: 5/5.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- packed_structure:
  - The confirmed combination of the 2 factor: 186/186.
  - The confirmed combination of the 3 factor: 52/52.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- case_matching:
  - The confirmed combination of the 2 factor: 220/220.
  - The confirmed combination of the 3 factor: 82/82.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- port_connection:
  - The confirmed combination of the 2 factor: 204/204.
  - The confirmed combination of the 3 factor: 56/56.
  - Mandatory case: 5/5.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- unpacked_array_copy:
  - The confirmed combination of the 2 factor: 148/148.
  - The confirmed combination of the 3 factor: 52/52.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- bit_vector_queries:
  - The confirmed combination of the 2 factor: 285/285.
  - The confirmed combination of the 3 factor: 108/108.
  - Mandatory case: 4/4.
  - Case statuses: pass=60, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- streaming_permutation:
  - The confirmed combination of the 2 factor: 178/182.
  - The confirmed combination of the 3 factor: 62/68.
  - Mandatory case: 2/4.
  - Case statuses: pass=34, fail=2, known=0, unsupported=0, stale=0, not_run=0.
- comparison_context:
  - The confirmed combination of the 2 factor: 302/302.
  - The confirmed combination of the 3 factor: 174/174.
  - Mandatory case: 4/4.
  - Case statuses: pass=100, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- array_reduction_pipeline:
  - The confirmed combination of the 2 factor: 261/261.
  - The confirmed combination of the 3 factor: 162/162.
  - Mandatory case: 8/8.
  - Case statuses: pass=72, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- variable_bit_index:
  - The confirmed combination of the 2 factor: 253/253.
  - The confirmed combination of the 3 factor: 106/106.
  - Mandatory case: 4/4.
  - Case statuses: pass=44, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- queue_update_capacity:
  - The confirmed combination of the 2 factor: 258/258.
  - The confirmed combination of the 3 factor: 120/120.
  - Mandatory case: 5/5.
  - Case statuses: pass=48, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- queue_element_reference:
  - The confirmed combination of the 2 factor: 257/257.
  - The confirmed combination of the 3 factor: 96/96.
  - Mandatory case: 5/5.
  - Case statuses: pass=60, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- division_context:
  - The confirmed combination of the 2 factor: 283/283.
  - The confirmed combination of the 3 factor: 98/98.
  - Mandatory case: 5/5.
  - Case statuses: pass=72, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- dynamic_array_resize:
  - The confirmed combination of the 2 factor: 219/219.
  - The confirmed combination of the 3 factor: 96/96.
  - Mandatory case: 5/5.
  - Case statuses: pass=38, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- concatenated_assignment:
  - The confirmed combination of the 2 factor: 265/265.
  - The confirmed combination of the 3 factor: 126/126.
  - Mandatory case: 5/5.
  - Case statuses: pass=72, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- packed_logical_reduction:
  - The confirmed combination of the 2 factor: 218/218.
  - The confirmed combination of the 3 factor: 142/142.
  - Mandatory case: 6/6.
  - Case statuses: pass=70, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- logical_short_circuit:
  - The confirmed combination of the 2 factor: 214/214.
  - The confirmed combination of the 3 factor: 236/236.
  - Mandatory case: 5/5.
  - Case statuses: pass=92, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- edge_event_expression:
  - The confirmed combination of the 2 factor: 259/259.
  - The confirmed combination of the 3 factor: 152/152.
  - Mandatory case: 5/5.
  - Case statuses: pass=64, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- event_or_iff:
  - The confirmed combination of the 2 factor: 104/104.
  - The confirmed combination of the 3 factor: 59/59.
  - Mandatory case: 4/4.
  - Case statuses: pass=27, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- heap_file_monitor_context:
  - The confirmed combination of the 2 factor: 0/40.
  - Mandatory case: 0/3.
  - Case statuses: pass=0, fail=0, known=0, unsupported=18, stale=0, not_run=0.
- compound_shift_target:
  - The confirmed combination of the 2 factor: 308/308.
  - The confirmed combination of the 3 factor: 90/90.
  - Mandatory case: 4/4.
  - Case statuses: pass=40, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- membership_container:
  - The confirmed combination of the 2 factor: 302/305.
  - The confirmed combination of the 3 factor: 164/174.
  - Mandatory case: 4/5.
  - Case statuses: pass=44, fail=2, known=0, unsupported=0, stale=0, not_run=0.
- membership_range:
  - The confirmed combination of the 2 factor: 301/303.
  - The confirmed combination of the 3 factor: 175/178.
  - Mandatory case: 6/6.
  - Case statuses: pass=45, fail=1, known=0, unsupported=0, stale=0, not_run=0.
- case_inside_selection:
  - The confirmed combination of the 2 factor: 314/315.
  - The confirmed combination of the 3 factor: 149/154.
  - Mandatory case: 6/7.
  - Case statuses: pass=33, fail=1, known=0, unsupported=0, stale=0, not_run=0.
- clocking_input_sampling:
  - The confirmed combination of the 2 factor: 165/165.
  - The confirmed combination of the 3 factor: 72/72.
  - Mandatory case: 5/5.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- assertion_sample_visibility:
  - The confirmed combination of the 2 factor: 225/225.
  - The confirmed combination of the 3 factor: 96/96.
  - Mandatory case: 7/7.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- container_wait_visibility:
  - The confirmed combination of the 2 factor: 214/214.
  - The confirmed combination of the 3 factor: 88/88.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- class_method_reference:
  - The confirmed combination of the 2 factor: 202/202.
  - The confirmed combination of the 3 factor: 99/99.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- function_loop_return:
  - The confirmed combination of the 2 factor: 161/161.
  - The confirmed combination of the 3 factor: 120/120.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- loop_assignment_order:
  - The confirmed combination of the 2 factor: 246/246.
  - The confirmed combination of the 3 factor: 111/111.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- implicit_process_visibility:
  - The confirmed combination of the 2 factor: 242/242.
  - The confirmed combination of the 3 factor: 96/96.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generate_scope_lookup:
  - The confirmed combination of the 2 factor: 148/148.
  - The confirmed combination of the 3 factor: 68/68.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- default_argument_scope:
  - The confirmed combination of the 2 factor: 159/159.
  - The confirmed combination of the 3 factor: 128/128.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- event_task_scope:
  - The confirmed combination of the 2 factor: 109/109.
  - The confirmed combination of the 3 factor: 52/52.
  - Mandatory case: 6/6.
  - Case statuses: pass=13, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- continuous_delay_inertial:
  - The confirmed combination of the 2 factor: 141/141.
  - The confirmed combination of the 3 factor: 129/129.
  - Mandatory case: 7/7.
  - Case statuses: pass=63, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- port_import_scope:
  - The confirmed combination of the 2 factor: 158/158.
  - The confirmed combination of the 3 factor: 141/141.
  - Mandatory case: 6/6.
  - Case statuses: pass=39, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- typed_memory_file:
  - The confirmed combination of the 2 factor: 248/248.
  - The confirmed combination of the 3 factor: 82/82.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- program_descendant_shutdown:
  - The confirmed combination of the 2 factor: 109/109.
  - The confirmed combination of the 3 factor: 38/38.
  - Mandatory case: 4/4.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- implicit_port_nettype:
  - The confirmed combination of the 2 factor: 156/156.
  - The confirmed combination of the 3 factor: 72/72.
  - Mandatory case: 6/6.
  - Case statuses: pass=40, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generated_interface_binding:
  - The confirmed combination of the 2 factor: 165/165.
  - The confirmed combination of the 3 factor: 74/74.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- program_reactive_handoff:
  - The confirmed combination of the 2 factor: 183/183.
  - The confirmed combination of the 3 factor: 84/84.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- configuration_generated_shape:
  - The confirmed combination of the 2 factor: 77/213.
  - The confirmed combination of the 3 factor: 23/80.
  - Mandatory case: 0/6.
  - Case statuses: pass=11, fail=30, known=0, unsupported=0, stale=0, not_run=0.
- udp_array_strength:
  - The confirmed combination of the 2 factor: 0/182.
  - The confirmed combination of the 3 factor: 0/80.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=0, unsupported=25, stale=0, not_run=0.
- generated_udp_state:
  - The confirmed combination of the 2 factor: 0/165.
  - The confirmed combination of the 3 factor: 0/68.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=0, unsupported=36, stale=0, not_run=0.
- interface_header_import:
  - The confirmed combination of the 2 factor: 183/183.
  - The confirmed combination of the 3 factor: 78/78.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- mailbox_class_alias:
  - The confirmed combination of the 2 factor: 245/245.
  - The confirmed combination of the 3 factor: 92/92.
  - Mandatory case: 9/9.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- distribution_expression_binding:
  - The confirmed combination of the 2 factor: 154/154.
  - The confirmed combination of the 3 factor: 81/81.
  - Mandatory case: 8/8.
  - Case statuses: pass=31, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generate_default_disable:
  - The confirmed combination of the 2 factor: 93/93.
  - The confirmed combination of the 3 factor: 60/60.
  - Mandatory case: 4/4.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- array_reduction_constraint:
  - The confirmed combination of the 2 factor: 96/96.
  - The confirmed combination of the 3 factor: 40/40.
  - Mandatory case: 4/4.
  - Case statuses: pass=13, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- associative_array_queries:
  - The confirmed combination of the 2 factor: 93/93.
  - The confirmed combination of the 3 factor: 54/54.
  - Mandatory case: 4/4.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- clocking_event_iff:
  - The confirmed combination of the 2 factor: 109/109.
  - The confirmed combination of the 3 factor: 44/44.
  - Mandatory case: 4/4.
  - Case statuses: pass=12, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- class_virtual_interface:
  - The confirmed combination of the 2 factor: 96/96.
  - The confirmed combination of the 3 factor: 48/48.
  - Mandatory case: 4/4.
  - Case statuses: pass=13, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- resolved_strength_format:
  - The confirmed combination of the 2 factor: 0/87.
  - The confirmed combination of the 3 factor: 0/78.
  - Mandatory case: 0/4.
  - Case statuses: pass=0, fail=0, known=0, unsupported=31, stale=0, not_run=0.
- class_array_shallow_copy:
  - The confirmed combination of the 2 factor: 108/108.
  - The confirmed combination of the 3 factor: 60/60.
  - Mandatory case: 4/4.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- dpi_openarray_shape:
  - The confirmed combination of the 2 factor: 0/100.
  - The confirmed combination of the 3 factor: 0/72.
  - Mandatory case: 0/4.
  - Case statuses: pass=0, fail=30, known=0, unsupported=0, stale=0, not_run=0.
- clocking_assertion_sampling:
  - The confirmed combination of the 2 factor: 73/109.
  - The confirmed combination of the 3 factor: 19/50.
  - Mandatory case: 1/4.
  - Case statuses: pass=6, fail=12, known=0, unsupported=0, stale=0, not_run=0.
- constraint_inheritance:
  - The confirmed combination of the 2 factor: 70/70.
  - The confirmed combination of the 3 factor: 40/40.
  - Mandatory case: 4/4.
  - Case statuses: pass=13, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- dpi_nba_capture:
  - The confirmed combination of the 2 factor: 81/81.
  - The confirmed combination of the 3 factor: 48/48.
  - Mandatory case: 4/4.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- aggregate_event_lifetime:
  - The confirmed combination of the 2 factor: 123/123.
  - The confirmed combination of the 3 factor: 54/54.
  - Mandatory case: 6/6.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- sv_dpi_array_queries:
  - The confirmed combination of the 2 factor: 157/176.
  - The confirmed combination of the 3 factor: 46/63.
  - Mandatory case: 5/7.
  - Case statuses: pass=10, fail=6, known=0, unsupported=0, stale=0, not_run=0.
- sdf_conditional_paths:
  - The confirmed combination of the 2 factor: 0/109.
  - The confirmed combination of the 3 factor: 0/46.
  - Mandatory case: 0/7.
  - Case statuses: pass=0, fail=0, known=0, unsupported=18, stale=0, not_run=0.
- checker_assertion_sampling:
  - The confirmed combination of the 2 factor: 0/174.
  - The confirmed combination of the 3 factor: 0/63.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=0, unsupported=27, stale=0, not_run=0.
- program_assertion_attempts:
  - The confirmed combination of the 2 factor: 138/138.
  - The confirmed combination of the 3 factor: 75/75.
  - Mandatory case: 6/6.
  - Case statuses: pass=27, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- container_coverage_sampling:
  - The confirmed combination of the 2 factor: 172/172.
  - The confirmed combination of the 3 factor: 79/79.
  - Mandatory case: 6/6.
  - Case statuses: pass=33, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- deferred_disable_reports:
  - The confirmed combination of the 2 factor: 151/151.
  - The confirmed combination of the 3 factor: 92/92.
  - Mandatory case: 10/10.
  - Case statuses: pass=31, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- event_rebinding:
  - The confirmed combination of the 2 factor: 138/138.
  - The confirmed combination of the 3 factor: 69/69.
  - Mandatory case: 6/6.
  - Case statuses: pass=27, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- clocking_named_event:
  - The confirmed combination of the 2 factor: 100/100.
  - The confirmed combination of the 3 factor: 40/40.
  - Mandatory case: 6/6.
  - Case statuses: pass=24, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- deferred_argument_capture:
  - The confirmed combination of the 2 factor: 145/145.
  - The confirmed combination of the 3 factor: 71/71.
  - Mandatory case: 7/7.
  - Case statuses: pass=29, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generated_enum_navigation:
  - The confirmed combination of the 2 factor: 181/181.
  - The confirmed combination of the 3 factor: 110/110.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- package_nba_capture:
  - The confirmed combination of the 2 factor: 183/183.
  - The confirmed combination of the 3 factor: 126/126.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- package_change_observers:
  - The confirmed combination of the 2 factor: 225/225.
  - The confirmed combination of the 3 factor: 122/122.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- class_method_package_lookup:
  - The confirmed combination of the 2 factor: 244/244.
  - The confirmed combination of the 3 factor: 110/110.
  - Mandatory case: 6/6.
  - Case statuses: pass=34, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generated_subroutine_binding:
  - The confirmed combination of the 2 factor: 228/228.
  - The confirmed combination of the 3 factor: 112/112.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- class_conditional_return:
  - The confirmed combination of the 2 factor: 183/183.
  - The confirmed combination of the 3 factor: 135/135.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generated_process_loop_transfer:
  - The confirmed combination of the 2 factor: 293/293.
  - The confirmed combination of the 3 factor: 160/160.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- interface_array_query_walk:
  - The confirmed combination of the 2 factor: 274/274.
  - The confirmed combination of the 3 factor: 96/96.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generated_constant_expression_shape:
  - The confirmed combination of the 2 factor: 297/297.
  - The confirmed combination of the 3 factor: 132/132.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- formatted_scan_partial_write:
  - The confirmed combination of the 2 factor: 292/292.
  - The confirmed combination of the 3 factor: 142/142.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- program_task_frame_lifetime:
  - The confirmed combination of the 2 factor: 249/249.
  - The confirmed combination of the 3 factor: 100/100.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- package_array_query_scope:
  - The confirmed combination of the 2 factor: 249/249.
  - The confirmed combination of the 3 factor: 118/118.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- named_event_loop_transfer:
  - The confirmed combination of the 2 factor: 223/223.
  - The confirmed combination of the 3 factor: 140/140.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- time_scope_delay:
  - The confirmed combination of the 2 factor: 291/291.
  - The confirmed combination of the 3 factor: 136/136.
  - Mandatory case: 6/6.
  - Case statuses: pass=48, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- literal_context_extension:
  - The confirmed combination of the 2 factor: 299/303.
  - The confirmed combination of the 3 factor: 145/148.
  - Mandatory case: 7/8.
  - Case statuses: pass=65, fail=1, known=0, unsupported=0, stale=0, not_run=0.
- gate_array_connection:
  - The confirmed combination of the 2 factor: 254/278.
  - The confirmed combination of the 3 factor: 106/135.
  - Mandatory case: 5/6.
  - Case statuses: pass=39, fail=0, known=0, unsupported=12, stale=0, not_run=0.
- macro_expansion_context:
  - The confirmed combination of the 2 factor: 463/463.
  - Mandatory case: 9/9.
  - Case statuses: pass=114, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- force_release_visibility:
  - The confirmed combination of the 2 factor: 202/228.
  - The confirmed combination of the 3 factor: 64/72.
  - Mandatory case: 6/8.
  - Case statuses: pass=64, fail=0, known=0, unsupported=8, stale=0, not_run=0.
- implicit_sensitivity_update:
  - The confirmed combination of the 2 factor: 177/177.
  - Mandatory case: 25/25.
  - Case statuses: pass=61, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- interface_member_expression:
  - The confirmed combination of the 2 factor: 264/264.
  - Mandatory case: 7/7.
  - Case statuses: pass=49, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- loop_control_scheduling:
  - The confirmed combination of the 2 factor: 70/82.
  - The confirmed combination of the 3 factor: 50/55.
  - Mandatory case: 4/6.
  - Case statuses: pass=50, fail=0, known=0, unsupported=5, stale=0, not_run=0.
- literal_format_display:
  - The confirmed combination of the 2 factor: 299/301.
  - Mandatory case: 9/9.
  - Case statuses: pass=90, fail=1, known=0, unsupported=0, stale=0, not_run=0.
- parameter_override_type:
  - The confirmed combination of the 2 factor: 110/120.
  - Mandatory case: 6/8.
  - Case statuses: pass=40, fail=4, known=0, unsupported=0, stale=0, not_run=0.
- assertion_vector_query:
  - The confirmed combination of the 2 factor: 152/152.
  - The confirmed combination of the 3 factor: 17/17.
  - Mandatory case: 7/7.
  - Case statuses: pass=32, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- assertion_control:
  - The confirmed combination of the 2 factor: 221/221.
  - The confirmed combination of the 3 factor: 31/31.
  - Mandatory case: 8/8.
  - Case statuses: pass=31, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- cycle_delay_drive:
  - The confirmed combination of the 2 factor: 96/99.
  - The confirmed combination of the 3 factor: 62/70.
  - Mandatory case: 5/6.
  - Case statuses: pass=28, fail=3, known=0, unsupported=0, stale=0, not_run=0.
- literal_argument_conversion:
  - The confirmed combination of the 2 factor: 169/169.
  - Mandatory case: 8/8.
  - Case statuses: pass=62, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- hierarchical_process_control:
  - The confirmed combination of the 2 factor: 113/113.
  - The confirmed combination of the 3 factor: 36/36.
  - Mandatory case: 7/7.
  - Case statuses: pass=42, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- hierarchical_name_display:
  - The confirmed combination of the 2 factor: 143/143.
  - The confirmed combination of the 3 factor: 27/27.
  - Mandatory case: 7/7.
  - Case statuses: pass=65, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- array_query_loop:
  - The confirmed combination of the 2 factor: 151/151.
  - Mandatory case: 7/7.
  - Case statuses: pass=40, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- delay_value_form:
  - The confirmed combination of the 2 factor: 126/126.
  - Mandatory case: 7/7.
  - Case statuses: pass=60, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- package_name_lookup:
  - The confirmed combination of the 2 factor: 88/88.
  - The confirmed combination of the 3 factor: 37/37.
  - Mandatory case: 7/7.
  - Case statuses: pass=37, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- escaped_name_binding:
  - The confirmed combination of the 2 factor: 100/100.
  - Mandatory case: 7/7.
  - Case statuses: pass=29, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- scoped_class_declaration:
  - The confirmed combination of the 2 factor: 100/100.
  - The confirmed combination of the 3 factor: 48/48.
  - Mandatory case: 7/7.
  - Case statuses: pass=48, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- case_literal_wildcard:
  - The confirmed combination of the 2 factor: 112/112.
  - The confirmed combination of the 3 factor: 24/24.
  - Mandatory case: 7/7.
  - Case statuses: pass=24, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- program_hierarchy_instances:
  - The confirmed combination of the 2 factor: 82/90.
  - The confirmed combination of the 3 factor: 43/52.
  - Mandatory case: 5/6.
  - Case statuses: pass=20, fail=4, known=0, unsupported=0, stale=0, not_run=0.
- program_interface_regions:
  - The confirmed combination of the 2 factor: 146/146.
  - The confirmed combination of the 3 factor: 92/92.
  - Mandatory case: 12/12.
  - Case statuses: pass=40, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- simulation_end_sources:
  - The confirmed combination of the 2 factor: 110/110.
  - The confirmed combination of the 3 factor: 95/95.
  - Mandatory case: 10/10.
  - Case statuses: pass=42, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- aggregate_literal_key:
  - The confirmed combination of the 2 factor: 104/104.
  - Mandatory case: 7/7.
  - Case statuses: pass=48, fail=0, known=0, unsupported=0, stale=0, not_run=0.

### results/verilator.json

- Environment: Verilator 5.055 devel rev v5.054-682-gf838e6bb.
- Execution timestamp: 2026-12-23T01:23:21.909221+00:00.

- scheduling_visibility:
  - The confirmed combination of the 2 factor: 126/126.
  - The confirmed combination of the 3 factor: 51/51.
  - Individual mandatory cases: No objects.
  - Case statuses: pass=325, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- nba_capture:
  - The confirmed combination of the 2 factor: 104/162.
  - The confirmed combination of the 3 factor: 18/44.
  - Mandatory case: 0/3.
  - Case statuses: pass=13, fail=0, known=23, unsupported=0, stale=0, not_run=0.
- expression_context:
  - The confirmed combination of the 2 factor: 143/143.
  - The confirmed combination of the 3 factor: 63/63.
  - Mandatory case: 3/3.
  - Case statuses: pass=51, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- packed_part_select:
  - The confirmed combination of the 2 factor: 129/162.
  - The confirmed combination of the 3 factor: 28/48.
  - Mandatory case: 1/3.
  - Case statuses: pass=20, fail=0, known=16, unsupported=0, stale=0, not_run=0.
- conditional_merge:
  - The confirmed combination of the 2 factor: 122/185.
  - The confirmed combination of the 3 factor: 31/76.
  - Mandatory case: 0/3.
  - Case statuses: pass=12, fail=0, known=20, unsupported=0, stale=0, not_run=0.
- shift_context:
  - The confirmed combination of the 2 factor: 166/298.
  - The confirmed combination of the 3 factor: 34/92.
  - Mandatory case: 2/4.
  - Case statuses: pass=23, fail=0, known=33, unsupported=0, stale=0, not_run=0.
- cast_pipeline:
  - The confirmed combination of the 2 factor: 131/214.
  - The confirmed combination of the 3 factor: 32/76.
  - Mandatory case: 1/3.
  - Case statuses: pass=12, fail=0, known=20, unsupported=0, stale=0, not_run=0.
- task_argument_visibility:
  - The confirmed combination of the 2 factor: 121/144.
  - The confirmed combination of the 3 factor: 32/52.
  - Mandatory case: 1/3.
  - Case statuses: pass=21, fail=0, known=15, unsupported=0, stale=0, not_run=0.
- argument_binding_index:
  - The confirmed combination of the 2 factor: 83/162.
  - The confirmed combination of the 3 factor: 17/63.
  - Mandatory case: 2/5.
  - Case statuses: pass=9, fail=0, known=27, unsupported=0, stale=0, not_run=0.
- packed_structure:
  - The confirmed combination of the 2 factor: 133/186.
  - The confirmed combination of the 3 factor: 24/52.
  - Mandatory case: 0/3.
  - Case statuses: pass=13, fail=0, known=23, unsupported=0, stale=0, not_run=0.
- case_matching:
  - The confirmed combination of the 2 factor: 81/220.
  - The confirmed combination of the 3 factor: 18/82.
  - Mandatory case: 1/3.
  - Case statuses: pass=6, fail=0, known=30, unsupported=0, stale=0, not_run=0.
- port_connection:
  - The confirmed combination of the 2 factor: 133/204.
  - The confirmed combination of the 3 factor: 24/56.
  - Mandatory case: 2/5.
  - Case statuses: pass=12, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- unpacked_array_copy:
  - The confirmed combination of the 2 factor: 95/148.
  - The confirmed combination of the 3 factor: 21/52.
  - Mandatory case: 1/3.
  - Case statuses: pass=12, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- bit_vector_queries:
  - The confirmed combination of the 2 factor: 140/285.
  - The confirmed combination of the 3 factor: 34/108.
  - Mandatory case: 1/4.
  - Case statuses: pass=18, fail=0, known=42, unsupported=0, stale=0, not_run=0.
- streaming_permutation:
  - The confirmed combination of the 2 factor: 105/182.
  - The confirmed combination of the 3 factor: 22/68.
  - Mandatory case: 0/4.
  - Case statuses: pass=11, fail=0, known=25, unsupported=0, stale=0, not_run=0.
- comparison_context:
  - The confirmed combination of the 2 factor: 117/302.
  - The confirmed combination of the 3 factor: 42/174.
  - Mandatory case: 1/4.
  - Case statuses: pass=16, fail=0, known=84, unsupported=0, stale=0, not_run=0.
- array_reduction_pipeline:
  - The confirmed combination of the 2 factor: 187/261.
  - The confirmed combination of the 3 factor: 58/162.
  - Mandatory case: 3/8.
  - Case statuses: pass=23, fail=0, known=49, unsupported=0, stale=0, not_run=0.
- variable_bit_index:
  - The confirmed combination of the 2 factor: 119/253.
  - The confirmed combination of the 3 factor: 28/106.
  - Mandatory case: 1/4.
  - Case statuses: pass=11, fail=0, known=33, unsupported=0, stale=0, not_run=0.
- queue_update_capacity:
  - The confirmed combination of the 2 factor: 149/258.
  - The confirmed combination of the 3 factor: 41/120.
  - Mandatory case: 1/5.
  - Case statuses: pass=21, fail=0, known=27, unsupported=0, stale=0, not_run=0.
- queue_element_reference:
  - The confirmed combination of the 2 factor: 161/257.
  - The confirmed combination of the 3 factor: 41/96.
  - Mandatory case: 3/5.
  - Case statuses: pass=30, fail=0, known=30, unsupported=0, stale=0, not_run=0.
- division_context:
  - The confirmed combination of the 2 factor: 142/283.
  - The confirmed combination of the 3 factor: 21/98.
  - Mandatory case: 4/5.
  - Case statuses: pass=12, fail=0, known=60, unsupported=0, stale=0, not_run=0.
- dynamic_array_resize:
  - The confirmed combination of the 2 factor: 116/219.
  - The confirmed combination of the 3 factor: 30/96.
  - Mandatory case: 1/5.
  - Case statuses: pass=11, fail=0, known=27, unsupported=0, stale=0, not_run=0.
- concatenated_assignment:
  - The confirmed combination of the 2 factor: 181/265.
  - The confirmed combination of the 3 factor: 48/126.
  - Mandatory case: 3/5.
  - Case statuses: pass=24, fail=0, known=48, unsupported=0, stale=0, not_run=0.
- packed_logical_reduction:
  - The confirmed combination of the 2 factor: 146/218.
  - The confirmed combination of the 3 factor: 72/142.
  - Mandatory case: 2/6.
  - Case statuses: pass=36, fail=0, known=34, unsupported=0, stale=0, not_run=0.
- logical_short_circuit:
  - The confirmed combination of the 2 factor: 123/214.
  - The confirmed combination of the 3 factor: 74/236.
  - Mandatory case: 0/5.
  - Case statuses: pass=32, fail=0, known=60, unsupported=0, stale=0, not_run=0.
- edge_event_expression:
  - The confirmed combination of the 2 factor: 133/259.
  - The confirmed combination of the 3 factor: 42/152.
  - Mandatory case: 1/5.
  - Case statuses: pass=16, fail=0, known=48, unsupported=0, stale=0, not_run=0.
- event_or_iff:
  - The confirmed combination of the 2 factor: 71/104.
  - The confirmed combination of the 3 factor: 26/59.
  - Mandatory case: 2/4.
  - Case statuses: pass=9, fail=0, known=18, unsupported=0, stale=0, not_run=0.
- heap_file_monitor_context:
  - The confirmed combination of the 2 factor: 0/40.
  - Mandatory case: 0/3.
  - Case statuses: pass=0, fail=0, known=18, unsupported=0, stale=0, not_run=0.
- compound_shift_target:
  - The confirmed combination of the 2 factor: 157/308.
  - The confirmed combination of the 3 factor: 28/90.
  - Mandatory case: 1/4.
  - Case statuses: pass=10, fail=0, known=30, unsupported=0, stale=0, not_run=0.
- membership_container:
  - The confirmed combination of the 2 factor: 95/305.
  - The confirmed combination of the 3 factor: 19/174.
  - Mandatory case: 0/5.
  - Case statuses: pass=6, fail=0, known=40, unsupported=0, stale=0, not_run=0.
- membership_range:
  - The confirmed combination of the 2 factor: 108/303.
  - The confirmed combination of the 3 factor: 25/178.
  - Mandatory case: 1/6.
  - Case statuses: pass=7, fail=0, known=39, unsupported=0, stale=0, not_run=0.
- case_inside_selection:
  - The confirmed combination of the 2 factor: 128/315.
  - The confirmed combination of the 3 factor: 27/154.
  - Mandatory case: 0/7.
  - Case statuses: pass=5, fail=0, known=29, unsupported=0, stale=0, not_run=0.
- clocking_input_sampling:
  - The confirmed combination of the 2 factor: 109/165.
  - The confirmed combination of the 3 factor: 29/72.
  - Mandatory case: 2/5.
  - Case statuses: pass=12, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- assertion_sample_visibility:
  - The confirmed combination of the 2 factor: 133/225.
  - The confirmed combination of the 3 factor: 34/96.
  - Mandatory case: 3/7.
  - Case statuses: pass=11, fail=0, known=25, unsupported=0, stale=0, not_run=0.
- container_wait_visibility:
  - The confirmed combination of the 2 factor: 126/214.
  - The confirmed combination of the 3 factor: 36/88.
  - Mandatory case: 3/6.
  - Case statuses: pass=12, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- class_method_reference:
  - The confirmed combination of the 2 factor: 130/202.
  - The confirmed combination of the 3 factor: 43/99.
  - Mandatory case: 3/6.
  - Case statuses: pass=12, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- function_loop_return:
  - The confirmed combination of the 2 factor: 102/161.
  - The confirmed combination of the 3 factor: 44/120.
  - Mandatory case: 3/6.
  - Case statuses: pass=12, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- loop_assignment_order:
  - The confirmed combination of the 2 factor: 160/246.
  - The confirmed combination of the 3 factor: 46/111.
  - Mandatory case: 3/6.
  - Case statuses: pass=12, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- implicit_process_visibility:
  - The confirmed combination of the 2 factor: 0/242.
  - The confirmed combination of the 3 factor: 0/96.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=36, unsupported=0, stale=0, not_run=0.
- generate_scope_lookup:
  - The confirmed combination of the 2 factor: 90/148.
  - The confirmed combination of the 3 factor: 30/68.
  - Mandatory case: 3/6.
  - Case statuses: pass=12, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- default_argument_scope:
  - The confirmed combination of the 2 factor: 100/159.
  - The confirmed combination of the 3 factor: 47/128.
  - Mandatory case: 3/6.
  - Case statuses: pass=12, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- event_task_scope:
  - The confirmed combination of the 2 factor: 79/109.
  - The confirmed combination of the 3 factor: 27/52.
  - Mandatory case: 3/6.
  - Case statuses: pass=6, fail=0, known=7, unsupported=0, stale=0, not_run=0.
- continuous_delay_inertial:
  - The confirmed combination of the 2 factor: 90/141.
  - The confirmed combination of the 3 factor: 41/129.
  - Mandatory case: 2/7.
  - Case statuses: pass=17, fail=0, known=46, unsupported=0, stale=0, not_run=0.
- port_import_scope:
  - The confirmed combination of the 2 factor: 0/158.
  - The confirmed combination of the 3 factor: 0/141.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=39, unsupported=0, stale=0, not_run=0.
- typed_memory_file:
  - The confirmed combination of the 2 factor: 161/248.
  - The confirmed combination of the 3 factor: 32/82.
  - Mandatory case: 3/6.
  - Case statuses: pass=12, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- program_descendant_shutdown:
  - The confirmed combination of the 2 factor: 0/109.
  - The confirmed combination of the 3 factor: 0/38.
  - Mandatory case: 0/4.
  - Case statuses: pass=0, fail=0, known=18, unsupported=0, stale=0, not_run=0.
- implicit_port_nettype:
  - The confirmed combination of the 2 factor: 0/156.
  - The confirmed combination of the 3 factor: 0/72.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=40, unsupported=0, stale=0, not_run=0.
- generated_interface_binding:
  - The confirmed combination of the 2 factor: 98/165.
  - The confirmed combination of the 3 factor: 26/74.
  - Mandatory case: 3/6.
  - Case statuses: pass=12, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- program_reactive_handoff:
  - The confirmed combination of the 2 factor: 65/183.
  - The confirmed combination of the 3 factor: 16/84.
  - Mandatory case: 2/6.
  - Case statuses: pass=4, fail=0, known=32, unsupported=0, stale=0, not_run=0.
- configuration_generated_shape:
  - The confirmed combination of the 2 factor: 0/213.
  - The confirmed combination of the 3 factor: 0/80.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=41, unsupported=0, stale=0, not_run=0.
- udp_array_strength:
  - The confirmed combination of the 2 factor: 0/182.
  - The confirmed combination of the 3 factor: 0/80.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=25, unsupported=0, stale=0, not_run=0.
- generated_udp_state:
  - The confirmed combination of the 2 factor: 27/165.
  - The confirmed combination of the 3 factor: 6/68.
  - Mandatory case: 1/6.
  - Case statuses: pass=2, fail=0, known=34, unsupported=0, stale=0, not_run=0.
- interface_header_import:
  - The confirmed combination of the 2 factor: 108/183.
  - The confirmed combination of the 3 factor: 28/78.
  - Mandatory case: 2/6.
  - Case statuses: pass=12, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- mailbox_class_alias:
  - The confirmed combination of the 2 factor: 138/245.
  - The confirmed combination of the 3 factor: 34/92.
  - Mandatory case: 6/9.
  - Case statuses: pass=11, fail=0, known=25, unsupported=0, stale=0, not_run=0.
- distribution_expression_binding:
  - The confirmed combination of the 2 factor: 111/154.
  - The confirmed combination of the 3 factor: 53/81.
  - Mandatory case: 4/8.
  - Case statuses: pass=19, fail=0, known=12, unsupported=0, stale=0, not_run=0.
- generate_default_disable:
  - The confirmed combination of the 2 factor: 0/93.
  - The confirmed combination of the 3 factor: 0/60.
  - Mandatory case: 0/4.
  - Case statuses: pass=0, fail=5, known=13, unsupported=0, stale=0, not_run=0.
- array_reduction_constraint:
  - The confirmed combination of the 2 factor: 0/96.
  - The confirmed combination of the 3 factor: 0/40.
  - Mandatory case: 0/4.
  - Case statuses: pass=0, fail=0, known=13, unsupported=0, stale=0, not_run=0.
- associative_array_queries:
  - The confirmed combination of the 2 factor: 0/93.
  - The confirmed combination of the 3 factor: 0/54.
  - Mandatory case: 0/4.
  - Case statuses: pass=0, fail=0, known=18, unsupported=0, stale=0, not_run=0.
- clocking_event_iff:
  - The confirmed combination of the 2 factor: 109/109.
  - The confirmed combination of the 3 factor: 44/44.
  - Mandatory case: 4/4.
  - Case statuses: pass=12, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- class_virtual_interface:
  - The confirmed combination of the 2 factor: 96/96.
  - The confirmed combination of the 3 factor: 48/48.
  - Mandatory case: 4/4.
  - Case statuses: pass=13, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- resolved_strength_format:
  - The confirmed combination of the 2 factor: 0/87.
  - The confirmed combination of the 3 factor: 0/78.
  - Mandatory case: 0/4.
  - Case statuses: pass=0, fail=0, known=31, unsupported=0, stale=0, not_run=0.
- class_array_shallow_copy:
  - The confirmed combination of the 2 factor: 108/108.
  - The confirmed combination of the 3 factor: 60/60.
  - Mandatory case: 4/4.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- dpi_openarray_shape:
  - The confirmed combination of the 2 factor: 100/100.
  - The confirmed combination of the 3 factor: 72/72.
  - Mandatory case: 4/4.
  - Case statuses: pass=30, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- clocking_assertion_sampling:
  - The confirmed combination of the 2 factor: 109/109.
  - The confirmed combination of the 3 factor: 50/50.
  - Mandatory case: 4/4.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- constraint_inheritance:
  - The confirmed combination of the 2 factor: 70/70.
  - The confirmed combination of the 3 factor: 40/40.
  - Mandatory case: 4/4.
  - Case statuses: pass=13, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- dpi_nba_capture:
  - The confirmed combination of the 2 factor: 79/81.
  - The confirmed combination of the 3 factor: 37/48.
  - Mandatory case: 3/4.
  - Case statuses: pass=14, fail=0, known=4, unsupported=0, stale=0, not_run=0.
- aggregate_event_lifetime:
  - The confirmed combination of the 2 factor: 0/123.
  - The confirmed combination of the 3 factor: 0/54.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=18, unsupported=0, stale=0, not_run=0.
- sv_dpi_array_queries:
  - The confirmed combination of the 2 factor: 132/176.
  - The confirmed combination of the 3 factor: 34/63.
  - Mandatory case: 4/7.
  - Case statuses: pass=8, fail=0, known=8, unsupported=0, stale=0, not_run=0.
- sdf_conditional_paths:
  - The confirmed combination of the 2 factor: 0/109.
  - The confirmed combination of the 3 factor: 0/46.
  - Mandatory case: 0/7.
  - Case statuses: pass=0, fail=0, known=18, unsupported=0, stale=0, not_run=0.
- checker_assertion_sampling:
  - The confirmed combination of the 2 factor: 170/174.
  - The confirmed combination of the 3 factor: 56/63.
  - Mandatory case: 5/6.
  - Case statuses: pass=25, fail=0, known=2, unsupported=0, stale=0, not_run=0.
- program_assertion_attempts:
  - The confirmed combination of the 2 factor: 138/138.
  - The confirmed combination of the 3 factor: 75/75.
  - Mandatory case: 6/6.
  - Case statuses: pass=27, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- container_coverage_sampling:
  - The confirmed combination of the 2 factor: 172/172.
  - The confirmed combination of the 3 factor: 79/79.
  - Mandatory case: 6/6.
  - Case statuses: pass=33, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- deferred_disable_reports:
  - The confirmed combination of the 2 factor: 128/151.
  - The confirmed combination of the 3 factor: 60/92.
  - Mandatory case: 7/10.
  - Case statuses: pass=20, fail=4, known=7, unsupported=0, stale=0, not_run=0.
- event_rebinding:
  - The confirmed combination of the 2 factor: 0/138.
  - The confirmed combination of the 3 factor: 0/69.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=27, unsupported=0, stale=0, not_run=0.
- clocking_named_event:
  - The confirmed combination of the 2 factor: 100/100.
  - The confirmed combination of the 3 factor: 40/40.
  - Mandatory case: 6/6.
  - Case statuses: pass=24, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- deferred_argument_capture:
  - The confirmed combination of the 2 factor: 113/145.
  - The confirmed combination of the 3 factor: 44/71.
  - Mandatory case: 4/7.
  - Case statuses: pass=16, fail=0, known=13, unsupported=0, stale=0, not_run=0.
- generated_enum_navigation:
  - The confirmed combination of the 2 factor: 181/181.
  - The confirmed combination of the 3 factor: 110/110.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- package_nba_capture:
  - The confirmed combination of the 2 factor: 113/183.
  - The confirmed combination of the 3 factor: 48/126.
  - Mandatory case: 3/6.
  - Case statuses: pass=12, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- package_change_observers:
  - The confirmed combination of the 2 factor: 151/225.
  - The confirmed combination of the 3 factor: 48/122.
  - Mandatory case: 3/6.
  - Case statuses: pass=12, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- class_method_package_lookup:
  - The confirmed combination of the 2 factor: 163/244.
  - The confirmed combination of the 3 factor: 49/110.
  - Mandatory case: 3/6.
  - Case statuses: pass=18, fail=0, known=16, unsupported=0, stale=0, not_run=0.
- generated_subroutine_binding:
  - The confirmed combination of the 2 factor: 146/228.
  - The confirmed combination of the 3 factor: 42/112.
  - Mandatory case: 2/6.
  - Case statuses: pass=11, fail=0, known=25, unsupported=0, stale=0, not_run=0.
- class_conditional_return:
  - The confirmed combination of the 2 factor: 127/183.
  - The confirmed combination of the 3 factor: 48/135.
  - Mandatory case: 3/6.
  - Case statuses: pass=12, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- generated_process_loop_transfer:
  - The confirmed combination of the 2 factor: 193/293.
  - The confirmed combination of the 3 factor: 65/160.
  - Mandatory case: 3/6.
  - Case statuses: pass=12, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- interface_array_query_walk:
  - The confirmed combination of the 2 factor: 189/274.
  - The confirmed combination of the 3 factor: 37/96.
  - Mandatory case: 3/6.
  - Case statuses: pass=12, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- generated_constant_expression_shape:
  - The confirmed combination of the 2 factor: 211/297.
  - The confirmed combination of the 3 factor: 57/132.
  - Mandatory case: 3/6.
  - Case statuses: pass=12, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- formatted_scan_partial_write:
  - The confirmed combination of the 2 factor: 187/292.
  - The confirmed combination of the 3 factor: 55/142.
  - Mandatory case: 1/6.
  - Case statuses: pass=12, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- program_task_frame_lifetime:
  - The confirmed combination of the 2 factor: 0/249.
  - The confirmed combination of the 3 factor: 0/100.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=36, unsupported=0, stale=0, not_run=0.
- package_array_query_scope:
  - The confirmed combination of the 2 factor: 178/249.
  - The confirmed combination of the 3 factor: 47/118.
  - Mandatory case: 3/6.
  - Case statuses: pass=12, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- named_event_loop_transfer:
  - The confirmed combination of the 2 factor: 148/223.
  - The confirmed combination of the 3 factor: 58/140.
  - Mandatory case: 3/6.
  - Case statuses: pass=12, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- time_scope_delay:
  - The confirmed combination of the 2 factor: 0/291.
  - The confirmed combination of the 3 factor: 0/136.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=0, known=48, unsupported=0, stale=0, not_run=0.
- literal_context_extension:
  - The confirmed combination of the 2 factor: 231/303.
  - The confirmed combination of the 3 factor: 84/148.
  - Mandatory case: 2/8.
  - Case statuses: pass=39, fail=0, known=27, unsupported=0, stale=0, not_run=0.
- gate_array_connection:
  - The confirmed combination of the 2 factor: 102/278.
  - The confirmed combination of the 3 factor: 20/135.
  - Mandatory case: 1/6.
  - Case statuses: pass=7, fail=0, known=44, unsupported=0, stale=0, not_run=0.
- macro_expansion_context:
  - The confirmed combination of the 2 factor: 463/463.
  - Mandatory case: 9/9.
  - Case statuses: pass=114, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- force_release_visibility:
  - The confirmed combination of the 2 factor: 188/228.
  - The confirmed combination of the 3 factor: 48/72.
  - Mandatory case: 6/8.
  - Case statuses: pass=48, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- implicit_sensitivity_update:
  - The confirmed combination of the 2 factor: 71/177.
  - Mandatory case: 1/25.
  - Case statuses: pass=19, fail=0, known=42, unsupported=0, stale=0, not_run=0.
- interface_member_expression:
  - The confirmed combination of the 2 factor: 264/264.
  - Mandatory case: 7/7.
  - Case statuses: pass=49, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- loop_control_scheduling:
  - The confirmed combination of the 2 factor: 73/82.
  - The confirmed combination of the 3 factor: 51/55.
  - Mandatory case: 4/6.
  - Case statuses: pass=51, fail=0, known=4, unsupported=0, stale=0, not_run=0.
- literal_format_display:
  - The confirmed combination of the 2 factor: 295/301.
  - Mandatory case: 9/9.
  - Case statuses: pass=89, fail=0, known=2, unsupported=0, stale=0, not_run=0.
- parameter_override_type:
  - The confirmed combination of the 2 factor: 100/120.
  - Mandatory case: 6/8.
  - Case statuses: pass=37, fail=0, known=7, unsupported=0, stale=0, not_run=0.
- assertion_vector_query:
  - The confirmed combination of the 2 factor: 114/152.
  - The confirmed combination of the 3 factor: 11/17.
  - Mandatory case: 3/7.
  - Case statuses: pass=21, fail=0, known=11, unsupported=0, stale=0, not_run=0.
- assertion_control:
  - The confirmed combination of the 2 factor: 116/221.
  - The confirmed combination of the 3 factor: 14/31.
  - Mandatory case: 1/8.
  - Case statuses: pass=14, fail=0, known=17, unsupported=0, stale=0, not_run=0.
- cycle_delay_drive:
  - The confirmed combination of the 2 factor: 99/99.
  - The confirmed combination of the 3 factor: 70/70.
  - Mandatory case: 6/6.
  - Case statuses: pass=31, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- literal_argument_conversion:
  - The confirmed combination of the 2 factor: 157/169.
  - Mandatory case: 7/8.
  - Case statuses: pass=57, fail=0, known=5, unsupported=0, stale=0, not_run=0.
- hierarchical_process_control:
  - The confirmed combination of the 2 factor: 111/113.
  - The confirmed combination of the 3 factor: 35/36.
  - Mandatory case: 7/7.
  - Case statuses: pass=40, fail=0, known=2, unsupported=0, stale=0, not_run=0.
- hierarchical_name_display:
  - The confirmed combination of the 2 factor: 133/143.
  - The confirmed combination of the 3 factor: 25/27.
  - Mandatory case: 6/7.
  - Case statuses: pass=58, fail=0, known=7, unsupported=0, stale=0, not_run=0.
- array_query_loop:
  - The confirmed combination of the 2 factor: 147/151.
  - Mandatory case: 6/7.
  - Case statuses: pass=39, fail=0, known=1, unsupported=0, stale=0, not_run=0.
- delay_value_form:
  - The confirmed combination of the 2 factor: 105/126.
  - Mandatory case: 5/7.
  - Case statuses: pass=46, fail=0, known=14, unsupported=0, stale=0, not_run=0.
- package_name_lookup:
  - The confirmed combination of the 2 factor: 88/88.
  - The confirmed combination of the 3 factor: 37/37.
  - Mandatory case: 7/7.
  - Case statuses: pass=37, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- escaped_name_binding:
  - The confirmed combination of the 2 factor: 100/100.
  - Mandatory case: 7/7.
  - Case statuses: pass=29, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- scoped_class_declaration:
  - The confirmed combination of the 2 factor: 100/100.
  - The confirmed combination of the 3 factor: 48/48.
  - Mandatory case: 7/7.
  - Case statuses: pass=48, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- case_literal_wildcard:
  - The confirmed combination of the 2 factor: 0/112.
  - The confirmed combination of the 3 factor: 0/24.
  - Mandatory case: 0/7.
  - Case statuses: pass=0, fail=0, known=24, unsupported=0, stale=0, not_run=0.
- program_hierarchy_instances:
  - The confirmed combination of the 2 factor: 49/90.
  - The confirmed combination of the 3 factor: 21/52.
  - Mandatory case: 2/6.
  - Case statuses: pass=7, fail=0, known=17, unsupported=0, stale=0, not_run=0.
- program_interface_regions:
  - The confirmed combination of the 2 factor: 107/146.
  - The confirmed combination of the 3 factor: 44/92.
  - Mandatory case: 5/12.
  - Case statuses: pass=18, fail=3, known=19, unsupported=0, stale=0, not_run=0.
- simulation_end_sources:
  - The confirmed combination of the 2 factor: 62/110.
  - The confirmed combination of the 3 factor: 36/95.
  - Mandatory case: 4/10.
  - Case statuses: pass=20, fail=0, known=22, unsupported=0, stale=0, not_run=0.
- aggregate_literal_key:
  - The confirmed combination of the 2 factor: 46/104.
  - Mandatory case: 3/7.
  - Case statuses: pass=19, fail=0, known=29, unsupported=0, stale=0, not_run=0.

### results/xezim.json

- Environment: xezim version 0.11.8 (commit a3a3ff9e1b38).
- Execution timestamp: 2026-12-23T02:06:29.174422+00:00.

- scheduling_visibility:
  - The confirmed combination of the 2 factor: 126/126.
  - The confirmed combination of the 3 factor: 51/51.
  - Individual mandatory cases: No objects.
  - Case statuses: pass=325, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- nba_capture:
  - The confirmed combination of the 2 factor: 162/162.
  - The confirmed combination of the 3 factor: 44/44.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- expression_context:
  - The confirmed combination of the 2 factor: 143/143.
  - The confirmed combination of the 3 factor: 63/63.
  - Mandatory case: 3/3.
  - Case statuses: pass=51, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- packed_part_select:
  - The confirmed combination of the 2 factor: 162/162.
  - The confirmed combination of the 3 factor: 48/48.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- conditional_merge:
  - The confirmed combination of the 2 factor: 182/185.
  - The confirmed combination of the 3 factor: 73/76.
  - Mandatory case: 2/3.
  - Case statuses: pass=31, fail=1, known=0, unsupported=0, stale=0, not_run=0.
- shift_context:
  - The confirmed combination of the 2 factor: 298/298.
  - The confirmed combination of the 3 factor: 92/92.
  - Mandatory case: 4/4.
  - Case statuses: pass=56, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- cast_pipeline:
  - The confirmed combination of the 2 factor: 214/214.
  - The confirmed combination of the 3 factor: 76/76.
  - Mandatory case: 3/3.
  - Case statuses: pass=32, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- task_argument_visibility:
  - The confirmed combination of the 2 factor: 144/144.
  - The confirmed combination of the 3 factor: 52/52.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- argument_binding_index:
  - The confirmed combination of the 2 factor: 162/162.
  - The confirmed combination of the 3 factor: 63/63.
  - Mandatory case: 5/5.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- packed_structure:
  - The confirmed combination of the 2 factor: 186/186.
  - The confirmed combination of the 3 factor: 52/52.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- case_matching:
  - The confirmed combination of the 2 factor: 220/220.
  - The confirmed combination of the 3 factor: 82/82.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- port_connection:
  - The confirmed combination of the 2 factor: 204/204.
  - The confirmed combination of the 3 factor: 56/56.
  - Mandatory case: 5/5.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- unpacked_array_copy:
  - The confirmed combination of the 2 factor: 148/148.
  - The confirmed combination of the 3 factor: 52/52.
  - Mandatory case: 3/3.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- bit_vector_queries:
  - The confirmed combination of the 2 factor: 285/285.
  - The confirmed combination of the 3 factor: 108/108.
  - Mandatory case: 4/4.
  - Case statuses: pass=60, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- streaming_permutation:
  - The confirmed combination of the 2 factor: 178/182.
  - The confirmed combination of the 3 factor: 62/68.
  - Mandatory case: 2/4.
  - Case statuses: pass=34, fail=2, known=0, unsupported=0, stale=0, not_run=0.
- comparison_context:
  - The confirmed combination of the 2 factor: 302/302.
  - The confirmed combination of the 3 factor: 174/174.
  - Mandatory case: 4/4.
  - Case statuses: pass=100, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- array_reduction_pipeline:
  - The confirmed combination of the 2 factor: 261/261.
  - The confirmed combination of the 3 factor: 162/162.
  - Mandatory case: 8/8.
  - Case statuses: pass=72, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- variable_bit_index:
  - The confirmed combination of the 2 factor: 242/253.
  - The confirmed combination of the 3 factor: 89/106.
  - Mandatory case: 4/4.
  - Case statuses: pass=33, fail=11, known=0, unsupported=0, stale=0, not_run=0.
- queue_update_capacity:
  - The confirmed combination of the 2 factor: 258/258.
  - The confirmed combination of the 3 factor: 120/120.
  - Mandatory case: 5/5.
  - Case statuses: pass=48, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- queue_element_reference:
  - The confirmed combination of the 2 factor: 221/257.
  - The confirmed combination of the 3 factor: 74/96.
  - Mandatory case: 3/5.
  - Case statuses: pass=46, fail=14, known=0, unsupported=0, stale=0, not_run=0.
- division_context:
  - The confirmed combination of the 2 factor: 283/283.
  - The confirmed combination of the 3 factor: 98/98.
  - Mandatory case: 5/5.
  - Case statuses: pass=72, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- dynamic_array_resize:
  - The confirmed combination of the 2 factor: 219/219.
  - The confirmed combination of the 3 factor: 96/96.
  - Mandatory case: 5/5.
  - Case statuses: pass=38, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- concatenated_assignment:
  - The confirmed combination of the 2 factor: 265/265.
  - The confirmed combination of the 3 factor: 126/126.
  - Mandatory case: 5/5.
  - Case statuses: pass=72, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- packed_logical_reduction:
  - The confirmed combination of the 2 factor: 218/218.
  - The confirmed combination of the 3 factor: 142/142.
  - Mandatory case: 6/6.
  - Case statuses: pass=70, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- logical_short_circuit:
  - The confirmed combination of the 2 factor: 214/214.
  - The confirmed combination of the 3 factor: 236/236.
  - Mandatory case: 5/5.
  - Case statuses: pass=92, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- edge_event_expression:
  - The confirmed combination of the 2 factor: 259/259.
  - The confirmed combination of the 3 factor: 152/152.
  - Mandatory case: 5/5.
  - Case statuses: pass=64, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- event_or_iff:
  - The confirmed combination of the 2 factor: 104/104.
  - The confirmed combination of the 3 factor: 59/59.
  - Mandatory case: 4/4.
  - Case statuses: pass=27, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- heap_file_monitor_context:
  - The confirmed combination of the 2 factor: 0/40.
  - Mandatory case: 0/3.
  - Case statuses: pass=0, fail=18, known=0, unsupported=0, stale=0, not_run=0.
- compound_shift_target:
  - The confirmed combination of the 2 factor: 308/308.
  - The confirmed combination of the 3 factor: 90/90.
  - Mandatory case: 4/4.
  - Case statuses: pass=40, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- membership_container:
  - The confirmed combination of the 2 factor: 305/305.
  - The confirmed combination of the 3 factor: 174/174.
  - Mandatory case: 5/5.
  - Case statuses: pass=46, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- membership_range:
  - The confirmed combination of the 2 factor: 303/303.
  - The confirmed combination of the 3 factor: 178/178.
  - Mandatory case: 6/6.
  - Case statuses: pass=46, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- case_inside_selection:
  - The confirmed combination of the 2 factor: 315/315.
  - The confirmed combination of the 3 factor: 154/154.
  - Mandatory case: 7/7.
  - Case statuses: pass=34, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- clocking_input_sampling:
  - The confirmed combination of the 2 factor: 165/165.
  - The confirmed combination of the 3 factor: 72/72.
  - Mandatory case: 5/5.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- assertion_sample_visibility:
  - The confirmed combination of the 2 factor: 208/225.
  - The confirmed combination of the 3 factor: 82/96.
  - Mandatory case: 6/7.
  - Case statuses: pass=32, fail=4, known=0, unsupported=0, stale=0, not_run=0.
- container_wait_visibility:
  - The confirmed combination of the 2 factor: 214/214.
  - The confirmed combination of the 3 factor: 88/88.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- class_method_reference:
  - The confirmed combination of the 2 factor: 202/202.
  - The confirmed combination of the 3 factor: 99/99.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- function_loop_return:
  - The confirmed combination of the 2 factor: 161/161.
  - The confirmed combination of the 3 factor: 120/120.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- loop_assignment_order:
  - The confirmed combination of the 2 factor: 246/246.
  - The confirmed combination of the 3 factor: 111/111.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- implicit_process_visibility:
  - The confirmed combination of the 2 factor: 242/242.
  - The confirmed combination of the 3 factor: 96/96.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generate_scope_lookup:
  - The confirmed combination of the 2 factor: 148/148.
  - The confirmed combination of the 3 factor: 68/68.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- default_argument_scope:
  - The confirmed combination of the 2 factor: 159/159.
  - The confirmed combination of the 3 factor: 128/128.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- event_task_scope:
  - The confirmed combination of the 2 factor: 109/109.
  - The confirmed combination of the 3 factor: 52/52.
  - Mandatory case: 6/6.
  - Case statuses: pass=13, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- continuous_delay_inertial:
  - The confirmed combination of the 2 factor: 141/141.
  - The confirmed combination of the 3 factor: 129/129.
  - Mandatory case: 7/7.
  - Case statuses: pass=63, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- port_import_scope:
  - The confirmed combination of the 2 factor: 0/158.
  - The confirmed combination of the 3 factor: 0/141.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=39, known=0, unsupported=0, stale=0, not_run=0.
- typed_memory_file:
  - The confirmed combination of the 2 factor: 0/248.
  - The confirmed combination of the 3 factor: 0/82.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=36, known=0, unsupported=0, stale=0, not_run=0.
- program_descendant_shutdown:
  - The confirmed combination of the 2 factor: 0/109.
  - The confirmed combination of the 3 factor: 0/38.
  - Mandatory case: 0/4.
  - Case statuses: pass=0, fail=18, known=0, unsupported=0, stale=0, not_run=0.
- implicit_port_nettype:
  - The confirmed combination of the 2 factor: 156/156.
  - The confirmed combination of the 3 factor: 72/72.
  - Mandatory case: 6/6.
  - Case statuses: pass=40, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generated_interface_binding:
  - The confirmed combination of the 2 factor: 165/165.
  - The confirmed combination of the 3 factor: 74/74.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- program_reactive_handoff:
  - The confirmed combination of the 2 factor: 148/183.
  - The confirmed combination of the 3 factor: 45/84.
  - Mandatory case: 4/6.
  - Case statuses: pass=13, fail=23, known=0, unsupported=0, stale=0, not_run=0.
- configuration_generated_shape:
  - The confirmed combination of the 2 factor: 77/213.
  - The confirmed combination of the 3 factor: 23/80.
  - Mandatory case: 0/6.
  - Case statuses: pass=11, fail=30, known=0, unsupported=0, stale=0, not_run=0.
- udp_array_strength:
  - The confirmed combination of the 2 factor: 70/182.
  - The confirmed combination of the 3 factor: 16/80.
  - Mandatory case: 1/6.
  - Case statuses: pass=4, fail=21, known=0, unsupported=0, stale=0, not_run=0.
- generated_udp_state:
  - The confirmed combination of the 2 factor: 131/165.
  - The confirmed combination of the 3 factor: 38/68.
  - Mandatory case: 3/6.
  - Case statuses: pass=18, fail=18, known=0, unsupported=0, stale=0, not_run=0.
- interface_header_import:
  - The confirmed combination of the 2 factor: 183/183.
  - The confirmed combination of the 3 factor: 78/78.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- mailbox_class_alias:
  - The confirmed combination of the 2 factor: 245/245.
  - The confirmed combination of the 3 factor: 92/92.
  - Mandatory case: 9/9.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- distribution_expression_binding:
  - The confirmed combination of the 2 factor: 154/154.
  - The confirmed combination of the 3 factor: 81/81.
  - Mandatory case: 8/8.
  - Case statuses: pass=31, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generate_default_disable:
  - The confirmed combination of the 2 factor: 0/93.
  - The confirmed combination of the 3 factor: 0/60.
  - Mandatory case: 0/4.
  - Case statuses: pass=0, fail=18, known=0, unsupported=0, stale=0, not_run=0.
- array_reduction_constraint:
  - The confirmed combination of the 2 factor: 90/96.
  - The confirmed combination of the 3 factor: 31/40.
  - Mandatory case: 3/4.
  - Case statuses: pass=10, fail=3, known=0, unsupported=0, stale=0, not_run=0.
- associative_array_queries:
  - The confirmed combination of the 2 factor: 89/93.
  - The confirmed combination of the 3 factor: 46/54.
  - Mandatory case: 3/4.
  - Case statuses: pass=16, fail=2, known=0, unsupported=0, stale=0, not_run=0.
- clocking_event_iff:
  - The confirmed combination of the 2 factor: 0/109.
  - The confirmed combination of the 3 factor: 0/44.
  - Mandatory case: 0/4.
  - Case statuses: pass=0, fail=12, known=0, unsupported=0, stale=0, not_run=0.
- class_virtual_interface:
  - The confirmed combination of the 2 factor: 63/96.
  - The confirmed combination of the 3 factor: 21/48.
  - Mandatory case: 1/4.
  - Case statuses: pass=5, fail=8, known=0, unsupported=0, stale=0, not_run=0.
- resolved_strength_format:
  - The confirmed combination of the 2 factor: 87/87.
  - The confirmed combination of the 3 factor: 78/78.
  - Mandatory case: 4/4.
  - Case statuses: pass=31, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- class_array_shallow_copy:
  - The confirmed combination of the 2 factor: 108/108.
  - The confirmed combination of the 3 factor: 60/60.
  - Mandatory case: 4/4.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- dpi_openarray_shape:
  - The confirmed combination of the 2 factor: 0/100.
  - The confirmed combination of the 3 factor: 0/72.
  - Mandatory case: 0/4.
  - Case statuses: pass=0, fail=30, known=0, unsupported=0, stale=0, not_run=0.
- clocking_assertion_sampling:
  - The confirmed combination of the 2 factor: 0/109.
  - The confirmed combination of the 3 factor: 0/50.
  - Mandatory case: 0/4.
  - Case statuses: pass=0, fail=18, known=0, unsupported=0, stale=0, not_run=0.
- constraint_inheritance:
  - The confirmed combination of the 2 factor: 70/70.
  - The confirmed combination of the 3 factor: 40/40.
  - Mandatory case: 4/4.
  - Case statuses: pass=13, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- dpi_nba_capture:
  - The confirmed combination of the 2 factor: 80/81.
  - The confirmed combination of the 3 factor: 42/48.
  - Mandatory case: 3/4.
  - Case statuses: pass=16, fail=2, known=0, unsupported=0, stale=0, not_run=0.
- aggregate_event_lifetime:
  - The confirmed combination of the 2 factor: 83/123.
  - The confirmed combination of the 3 factor: 23/54.
  - Mandatory case: 2/6.
  - Case statuses: pass=6, fail=12, known=0, unsupported=0, stale=0, not_run=0.
- sv_dpi_array_queries:
  - The confirmed combination of the 2 factor: 0/176.
  - The confirmed combination of the 3 factor: 0/63.
  - Mandatory case: 0/7.
  - Case statuses: pass=0, fail=16, known=0, unsupported=0, stale=0, not_run=0.
- sdf_conditional_paths:
  - The confirmed combination of the 2 factor: 109/109.
  - The confirmed combination of the 3 factor: 46/46.
  - Mandatory case: 7/7.
  - Case statuses: pass=18, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- checker_assertion_sampling:
  - The confirmed combination of the 2 factor: 83/174.
  - The confirmed combination of the 3 factor: 15/63.
  - Mandatory case: 1/6.
  - Case statuses: pass=7, fail=20, known=0, unsupported=0, stale=0, not_run=0.
- program_assertion_attempts:
  - The confirmed combination of the 2 factor: 42/138.
  - The confirmed combination of the 3 factor: 9/75.
  - Mandatory case: 0/6.
  - Case statuses: pass=3, fail=24, known=0, unsupported=0, stale=0, not_run=0.
- container_coverage_sampling:
  - The confirmed combination of the 2 factor: 172/172.
  - The confirmed combination of the 3 factor: 79/79.
  - Mandatory case: 6/6.
  - Case statuses: pass=33, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- deferred_disable_reports:
  - The confirmed combination of the 2 factor: 137/151.
  - The confirmed combination of the 3 factor: 76/92.
  - Mandatory case: 8/10.
  - Case statuses: pass=25, fail=6, known=0, unsupported=0, stale=0, not_run=0.
- event_rebinding:
  - The confirmed combination of the 2 factor: 138/138.
  - The confirmed combination of the 3 factor: 69/69.
  - Mandatory case: 6/6.
  - Case statuses: pass=27, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- clocking_named_event:
  - The confirmed combination of the 2 factor: 100/100.
  - The confirmed combination of the 3 factor: 40/40.
  - Mandatory case: 6/6.
  - Case statuses: pass=24, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- deferred_argument_capture:
  - The confirmed combination of the 2 factor: 145/145.
  - The confirmed combination of the 3 factor: 71/71.
  - Mandatory case: 7/7.
  - Case statuses: pass=29, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generated_enum_navigation:
  - The confirmed combination of the 2 factor: 95/181.
  - The confirmed combination of the 3 factor: 30/110.
  - Mandatory case: 2/6.
  - Case statuses: pass=8, fail=28, known=0, unsupported=0, stale=0, not_run=0.
- package_nba_capture:
  - The confirmed combination of the 2 factor: 162/183.
  - The confirmed combination of the 3 factor: 83/126.
  - Mandatory case: 3/6.
  - Case statuses: pass=25, fail=11, known=0, unsupported=0, stale=0, not_run=0.
- package_change_observers:
  - The confirmed combination of the 2 factor: 196/225.
  - The confirmed combination of the 3 factor: 88/122.
  - Mandatory case: 4/6.
  - Case statuses: pass=26, fail=10, known=0, unsupported=0, stale=0, not_run=0.
- class_method_package_lookup:
  - The confirmed combination of the 2 factor: 141/244.
  - The confirmed combination of the 3 factor: 34/110.
  - Mandatory case: 1/6.
  - Case statuses: pass=8, fail=26, known=0, unsupported=0, stale=0, not_run=0.
- generated_subroutine_binding:
  - The confirmed combination of the 2 factor: 0/228.
  - The confirmed combination of the 3 factor: 0/112.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=36, known=0, unsupported=0, stale=0, not_run=0.
- class_conditional_return:
  - The confirmed combination of the 2 factor: 183/183.
  - The confirmed combination of the 3 factor: 135/135.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generated_process_loop_transfer:
  - The confirmed combination of the 2 factor: 0/293.
  - The confirmed combination of the 3 factor: 0/160.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=36, known=0, unsupported=0, stale=0, not_run=0.
- interface_array_query_walk:
  - The confirmed combination of the 2 factor: 274/274.
  - The confirmed combination of the 3 factor: 96/96.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- generated_constant_expression_shape:
  - The confirmed combination of the 2 factor: 297/297.
  - The confirmed combination of the 3 factor: 132/132.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- formatted_scan_partial_write:
  - The confirmed combination of the 2 factor: 266/292.
  - The confirmed combination of the 3 factor: 117/142.
  - Mandatory case: 5/6.
  - Case statuses: pass=29, fail=7, known=0, unsupported=0, stale=0, not_run=0.
- program_task_frame_lifetime:
  - The confirmed combination of the 2 factor: 0/249.
  - The confirmed combination of the 3 factor: 0/100.
  - Mandatory case: 0/6.
  - Case statuses: pass=0, fail=36, known=0, unsupported=0, stale=0, not_run=0.
- package_array_query_scope:
  - The confirmed combination of the 2 factor: 95/249.
  - The confirmed combination of the 3 factor: 18/118.
  - Mandatory case: 0/6.
  - Case statuses: pass=5, fail=31, known=0, unsupported=0, stale=0, not_run=0.
- named_event_loop_transfer:
  - The confirmed combination of the 2 factor: 223/223.
  - The confirmed combination of the 3 factor: 140/140.
  - Mandatory case: 6/6.
  - Case statuses: pass=36, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- time_scope_delay:
  - The confirmed combination of the 2 factor: 264/291.
  - The confirmed combination of the 3 factor: 113/136.
  - Mandatory case: 2/6.
  - Case statuses: pass=41, fail=7, known=0, unsupported=0, stale=0, not_run=0.
- literal_context_extension:
  - The confirmed combination of the 2 factor: 302/303.
  - The confirmed combination of the 3 factor: 145/148.
  - Mandatory case: 7/8.
  - Case statuses: pass=65, fail=1, known=0, unsupported=0, stale=0, not_run=0.
- gate_array_connection:
  - The confirmed combination of the 2 factor: 183/278.
  - The confirmed combination of the 3 factor: 44/135.
  - Mandatory case: 1/6.
  - Case statuses: pass=15, fail=36, known=0, unsupported=0, stale=0, not_run=0.
- macro_expansion_context:
  - The confirmed combination of the 2 factor: 463/463.
  - Mandatory case: 9/9.
  - Case statuses: pass=114, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- force_release_visibility:
  - The confirmed combination of the 2 factor: 228/228.
  - The confirmed combination of the 3 factor: 72/72.
  - Mandatory case: 8/8.
  - Case statuses: pass=72, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- implicit_sensitivity_update:
  - The confirmed combination of the 2 factor: 168/177.
  - Mandatory case: 20/25.
  - Case statuses: pass=56, fail=5, known=0, unsupported=0, stale=0, not_run=0.
- interface_member_expression:
  - The confirmed combination of the 2 factor: 264/264.
  - Mandatory case: 7/7.
  - Case statuses: pass=49, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- loop_control_scheduling:
  - The confirmed combination of the 2 factor: 82/82.
  - The confirmed combination of the 3 factor: 55/55.
  - Mandatory case: 6/6.
  - Case statuses: pass=55, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- literal_format_display:
  - The confirmed combination of the 2 factor: 301/301.
  - Mandatory case: 9/9.
  - Case statuses: pass=91, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- parameter_override_type:
  - The confirmed combination of the 2 factor: 120/120.
  - Mandatory case: 8/8.
  - Case statuses: pass=44, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- assertion_vector_query:
  - The confirmed combination of the 2 factor: 152/152.
  - The confirmed combination of the 3 factor: 17/17.
  - Mandatory case: 7/7.
  - Case statuses: pass=32, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- assertion_control:
  - The confirmed combination of the 2 factor: 221/221.
  - The confirmed combination of the 3 factor: 31/31.
  - Mandatory case: 8/8.
  - Case statuses: pass=31, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- cycle_delay_drive:
  - The confirmed combination of the 2 factor: 97/99.
  - The confirmed combination of the 3 factor: 66/70.
  - Mandatory case: 6/6.
  - Case statuses: pass=29, fail=2, known=0, unsupported=0, stale=0, not_run=0.
- literal_argument_conversion:
  - The confirmed combination of the 2 factor: 169/169.
  - Mandatory case: 8/8.
  - Case statuses: pass=62, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- hierarchical_process_control:
  - The confirmed combination of the 2 factor: 111/113.
  - The confirmed combination of the 3 factor: 35/36.
  - Mandatory case: 6/7.
  - Case statuses: pass=41, fail=1, known=0, unsupported=0, stale=0, not_run=0.
- hierarchical_name_display:
  - The confirmed combination of the 2 factor: 143/143.
  - The confirmed combination of the 3 factor: 27/27.
  - Mandatory case: 7/7.
  - Case statuses: pass=65, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- array_query_loop:
  - The confirmed combination of the 2 factor: 151/151.
  - Mandatory case: 7/7.
  - Case statuses: pass=40, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- delay_value_form:
  - The confirmed combination of the 2 factor: 126/126.
  - Mandatory case: 7/7.
  - Case statuses: pass=60, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- package_name_lookup:
  - The confirmed combination of the 2 factor: 68/88.
  - The confirmed combination of the 3 factor: 24/37.
  - Mandatory case: 2/7.
  - Case statuses: pass=24, fail=13, known=0, unsupported=0, stale=0, not_run=0.
- escaped_name_binding:
  - The confirmed combination of the 2 factor: 100/100.
  - Mandatory case: 7/7.
  - Case statuses: pass=29, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- scoped_class_declaration:
  - The confirmed combination of the 2 factor: 93/100.
  - The confirmed combination of the 3 factor: 41/48.
  - Mandatory case: 5/7.
  - Case statuses: pass=41, fail=7, known=0, unsupported=0, stale=0, not_run=0.
- case_literal_wildcard:
  - The confirmed combination of the 2 factor: 112/112.
  - The confirmed combination of the 3 factor: 24/24.
  - Mandatory case: 7/7.
  - Case statuses: pass=24, fail=0, known=0, unsupported=0, stale=0, not_run=0.
- program_hierarchy_instances:
  - The confirmed combination of the 2 factor: 49/90.
  - The confirmed combination of the 3 factor: 21/52.
  - Mandatory case: 2/6.
  - Case statuses: pass=7, fail=17, known=0, unsupported=0, stale=0, not_run=0.
- program_interface_regions:
  - The confirmed combination of the 2 factor: 141/146.
  - The confirmed combination of the 3 factor: 72/92.
  - Mandatory case: 8/12.
  - Case statuses: pass=28, fail=12, known=0, unsupported=0, stale=0, not_run=0.
- simulation_end_sources:
  - The confirmed combination of the 2 factor: 98/110.
  - The confirmed combination of the 3 factor: 84/95.
  - Mandatory case: 7/10.
  - Case statuses: pass=38, fail=4, known=0, unsupported=0, stale=0, not_run=0.
- aggregate_literal_key:
  - The confirmed combination of the 2 factor: 82/104.
  - Mandatory case: 7/7.
  - Case statuses: pass=40, fail=8, known=0, unsupported=0, stale=0, not_run=0.
