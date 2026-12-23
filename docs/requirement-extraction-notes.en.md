<a id="ieee-1800-2023-要求抽出の解釈再検討記録"></a>

# IEEE 1800-2023 requirement extraction: record of interpretations and re-examinations

[English](requirement-extraction-notes.en.md) / [日本語](requirement-extraction-notes.md)

On 2026-10-22, the review of all 1,740 clauses and 15,846 source blocks of Clauses 1–41 and Annexes A–Q was completed. The source review rate is 100%, and no clause is left unreviewed. [Extraction results](requirement-extraction.en.md) / [Current totals](behavior-coverage.en.md)

At first, 46 questions of interpretation (42 clauses, 49 registered rows) were on hold. 27 questions (22 clauses) were resolved on 2026-10-24, and the remaining 19 questions (20 clauses, 21 rows) in the [denominator review](denominator-review-20261028.en.md#1-解釈の解決21行19論点) of 2026-10-28, so no interpretation hold remains now. What follows is history: the state at the extraction and the re-examination of 2026-10-24. "Still pending" is the decision at that time, not the current state. For the interpretations and policy choices adopted on 2026-10-28, see the denominator review and the `source_note` of each row in `coverage/behaviors.json`. A source review of 100% does not mean that 100% of the interpretations are settled or that 100% of the behavior is tested. The comparisons here were made within the supplied PDF; they do not mean that official corrections or interpretations by IEEE were checked.

<a id="static-block-lifetime--ブロック変数の寿命"></a>

## STATIC-BLOCK-LIFETIME — Lifetime of block variables

- Source: 9.3.4, PDF physical page 230, B004. The text says that all variables of a block are static and that their values do not change when the block is entered or left.
- Related: 6.21, PDF physical page 134. It explicitly describes automatic variables in a block, automatic as the default, and overriding it with static.
- Unresolved: where the unqualified statement of 9.3.4 applies. A test that treats it as a general rule against automatic would conflict with what 6.21 permits.
- State at extraction: 9.3.4 stays `in_progress`. No test mapping may be approved for `SV2023-9.3.4-EXTRACT-STATIC-TEXT-CONFLICT`.
- Condition for resolving: the scope can be explained from primary sources. The clause is completed after the requirement, its grounds and the audit record have been corrected.
- Reconsideration of 2026-10-24 (still pending): decisive evidence is missing—a statement limiting 9.3.4 B004 to static-lifetime variables (the default for 6.21), a statement establishing precedence between 9.3.4 and 6.21, or official errata. Observable automatic/static block-variable behavior is already specified by rows 6.21 and 12.7.1, so this pending issue does not prevent their testing.

<a id="chandle-event-control--chandleのイベント式"></a>

## CHANDLE-EVENT-CONTROL — Event expressions of type chandle

- Source: 6.14, PDF physical page 112, B006. It prohibits the use of chandle in sensitivity lists and event expressions.
- Related: 9.4.2, PDF physical page 234, B016. For plain object handles and chandle variables, it explicitly describes an event caused by a write that changes the value.
- Unresolved: whether the ordinary value-change event of a chandle is allowed. Silently dropping either the permission or the prohibition would not satisfy both passages.
- State at extraction: 9.4.2 stays `in_progress`. No test mapping may be approved for `SV2023-9.4.2-EXTRACT-HANDLE-CHANGE-EVENT`. The prohibition of 6.14 also stays in the ledger as a requirement.
- Condition for resolving: settle the scope of both clauses, or a correction, from primary sources, and review again whether a positive or a standard-violation test is expected.
- Reconsideration of 2026-10-24 (still pending): missing decisive evidence is a statement establishing which rule takes precedence (for example, restricting 9.4.2 B016 to class handles, or adding a value-change-event exception to the prohibition in 6.14), or an official erratum.

<a id="constant-timescale-name--定数式で使用できる関数名"></a>

## CONSTANT-TIMESCALE-NAME — Function names permitted in constant expressions

- Source: 11.2.1, PDF physical page 271, B002. Lists `$timescale` and `$timeprecision` as timescale functions usable in constant expressions.
- Related: 20.4, PDF physical page 623. Its list of the corresponding functions has `$timeunit` and `$timeprecision`; it lists `$printtimescale` and `$timeformat` separately.
- Unresolved: the first function name in 11.2.1. A name that differs from the referenced list is not added as permission for a separate API.
- State at extraction: 11.2.1 is `in_progress`; test mappings for `SV2023-11.2.1-EXTRACT-CONSTANT-TIMESCALE-NAME` remain pending.
- Condition for resolving: compare the detailed API definitions with official corrections and interpretations, and settle with grounds which functions are allowed in constant expressions.
- Reconsideration of 2026-10-24 (resolved): The timescale functions that can be called as constant system functions are $timeunit and $timeprecision, which are listed in 20.4. The $timescale in the parentheses of 11.2.1 is read as a misspelling of $timeunit and is not treated as allowing or requiring the independent $timescale function. Source: 11.2.1 B002 identifies them by reference to "the timescale system functions listed in 20.4", and adds $timescale and $timeprecision in parentheses. The list in 20.4 B002 contains $timeunit, $timeprecision, $printtimescale, and $timeformat; only $timeunit and $timeprecision are system functions (20.4.1 B002 and B004 in Syntax 20-3 define them as functions. $printtimescale and $timeformat are tasks). The classification list in 20.1 names the same two. A search of the full text finds $timescale only here in 11.2.1 and as a keyword of VCD files in 21.7; it is not defined as a system function anywhere. Because the referenced list, syntax definitions, and classification list agree, the first parenthesized name can be uniquely restored as a misspelling of $timeunit (a spelling conflicts with API and the syntax definition, while the definitions agree). The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="multiclock-sequence-strength--マルチクロックのシーケンスプロパティ"></a>

## MULTICLOCK-SEQUENCE-STRENGTH — Multiclock sequences and properties

- Source: 16.13.2, PDF physical page 468, B005. It says that evaluating a sequence as a property gives true only if the sequence matches from the starting point.
- Related: 16.12.2, PDF physical page 444, B002–B003. Sequence properties default to weak for assert/assume and strong elsewhere; weak is true unless a finite prefix establishes that no match is possible.
- Unresolved: how the explanation in 16.13.2 combines with the default strength and the formal semantics for a finite run in which the clock stops. It is not assumed that only multiclocked properties are always strong.
- State at extraction: 16.13.2 is `in_progress`; test mappings for `SV2023-16.13.2-EXTRACT-MATCH-STRENGTH-TEXT` remain pending.
- State of the comparison: Annex F has been reviewed. F.3.4.3.1 shows weak as the default for assert/assume, and F.5.3.1 defines weak by prefixes. How this applies to the unqualified match description in 16.13.2 stays on hold.
- Condition for resolving: the scope relative to the formal semantics can be explained. If necessary, check official corrections and interpretations, and settle what is expected for finite runs.
- Reconsideration of 2026-10-24 (still pending): missing decisive evidence is an Annex F derivation rule for using a bare clocked sequence S as a property (an S version of F.3.4.3.1), a statement that 16.13.2 B005 follows the default strength (weak and strong differ on finite executions), or an official erratum.

<a id="four-state-bin-resolution--xzを含む明示的なビン"></a>

## FOUR-STATE-BIN-RESOLUTION — Explicit bins containing x/z

- Source: 19.5.7, PDF physical page 597, B002–B003. For non-wildcard bins, values containing x/z cause a warning and removal of the affected individual value.
- Related: 19.5.4, PDF physical page 595, B002. Ordinary explicit integer and transition bins match x/z by case equality.
- Unresolved: whether an ordinary 4-state bin is removed when it is constructed, or whether it counts sampled x/z values.
- State at extraction: 19.5.7 and `SV2023-19.5.7-EXTRACT-WARN-UNKNOWN-TEXT` pending.
- Condition for resolving: explain the scope of both clauses from primary sources, and settle the expectation for value bins and for transition bins.
- Reconsideration of 2026-10-24 (still pending): missing decisive evidence is a restriction on the scope of 19.5.7 rule 3) and the removal rule (for example, only for a 2-state effective type), a statement that 19.5.4's 4-state bins take precedence over 19.5.7 removal, or an official erratum. Required separately for both value bins and transition bins.

<a id="cross-retain-option-scope--自動クロスビン保持オプションの配置"></a>

## CROSS-RETAIN-OPTION-SCOPE — Placement of the automatic-cross-bin retention option

- Source: 19.7, PDF physical page 608, B025. It lists `cross_retain_auto_bins` among the options that can be set only in the definition of a covergroup or coverpoint.
- Related: Table 19-2 (physical page 609, B038) and the structure definitions in 19.10 allow it for covergroup and cross, and do not include it for coverpoint.
- Unresolved: where the syntax allows the option and whether it can be changed after construction must be settled separately.
- State at extraction: 19.7 and `SV2023-19.7-EXTRACT-CROSS-RETAIN-SCOPE-TEXT` pending.
- Condition for resolving: explain the relation between the table, the structures and the text from primary sources, and settle where the option may be placed and when it may change.
- Reconsideration of 2026-10-24 (resolved): cross_retain_auto_bins is an option usable only at definition time. Within a covergroup definition, it can be set only at the covergroup level as a default for crosses or inside a cross, not inside coverpoint or by procedural assignment after instantiation. “covergroup or coverpoint” in B025 holds literally for auto_bin_max and detect_overlap; for cross_retain_auto_bins, read it as covergroup / cross according to Table 19-2 and the structures in 19.10. Rationale: 19.7 B025 groups the three options auto_bin_max, detect_overlap, and cross_retain_auto_bins as settable only in a covergroup or coverpoint definition. As the next sentence shows, this sentence is mainly about time: whether an option can be set only in the definition (other options can be assigned procedurally after construction). For the syntactic levels at which an option can be set, B028 refers to Table 19-2 as the summary. Table 19-2 B038 permits cross_retain_auto_bins for covergroup (the cross default), prohibits it for coverpoint, and permits it for cross. The structures in 19.10 are consistent too: the option for coverpoint (B004) lacks this member, while the cross option (B005) and the option for covergroup (B003) have it. The effects described in Table 19-1 B014 and 19.6.1 B004 are also only for cross bins. Read literally, B025 would assign to a member that the option structure of a coverpoint does not have, and it would contradict the table and the structure by forbidding the option in a cross. Because the definitions in Table 19-2 and the 19.10 structure agree, coverpoint in B025 unambiguously refers to cross for this option: a discrepancy between consistent table/structure definitions and prose. The restriction to the time of definition contradicts no statement and is kept. The behavior of SV2023-19.7-EXTRACT-DEFINITION-ONLY-OPTIONS, a row without an interpretation hold, also says "subject to the unresolved cross_retain_auto_bins wording", so the coordinator has to adapt it to the same interpretation. The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="enum-auto-coverage-denominator--enumの自動ビンの分母"></a>

## ENUM-AUTO-COVERAGE-DENOMINATOR — Denominator for enum automatic bins

- Source: 19.11.1, PDF physical page 616, B005–B007. The automatic-bin denominator is `min(auto_bin_max, 2**M)`.
- Related: 19.5.3, PDF physical page 595, B003. For an enum, as many bins are created as there are enumerated values.
- Unresolved: the denominator when the number of enumerated values is not a power of 2, and how the number specific to an enum applies to the general formula.
- State at extraction: 19.11.1 and `SV2023-19.11.1-EXTRACT-AUTO-DENOMINATOR-TEXT` pending.
- Condition for resolving: confirm from primary sources how the calculation applies to an enum, and settle the ratio when every enumerated value has been observed.
- Reconsideration of 2026-10-24 (still pending): the following resolution was considered. The denominator of the coverage of automatic bins is the number N of automatic bins created under 19.5.3 (bins without values are excluded under B008). MIN(auto_bin_max, 2**M) is read as the formula of N for integral coverpoints other than enum, and for an enum coverpoint the number of enumerated values is the denominator. The case with more enumerated values than auto_bin_max is not part of this decision. The verification found the grounds not decisive, so the hold remains. Reason: the core of the inference is right. According to 19.8 B012, the second argument of get_inst_coverage for a coverpoint is the “number of defined bins”, which is directly the denominator. 19.5.3 B003 defines the number of bins N of an enum as the number of enumerated values. MIN(auto_bin_max, 2**M) in 19.11.1 B006 can therefore be read as the formula of N for everything other than enum. The proposal was sent back because the rewritten text goes beyond the decision. adopted_interpretation says that the case with more enumerated values than auto_bin_max (the tension between 19.5.3 B003 and Table 19-1 B012) is not part of the decision. But behavior and review_note say without a condition that the denominator of an enum is the number of enumerated values. For example, with 100 enumerators and auto_bin_max at its default 64, the behavior row would require total = 100, silently resolving the point left undecided. Correct this by limiting behavior and review_note to “the number of automatic bins actually created under 19.5.3,” or restricting the case to at most auto_bin_max enumerated values. Alternatively, decide the case above the limit separately, with grounds. The acceptance criteria can remain unchanged (total = 3 for 3-state enum; 2/3 when sampling only 2-state values).

<a id="cross-auto-coverage-denominator--自動クロスビンを保持しない場合の分母"></a>

## CROSS-AUTO-COVERAGE-DENOMINATOR — Denominator when automatic cross bins are not retained

- Source: 19.11.2, PDF physical page 617, B004–B005. It gives the number of automatic bins as the product of the bin counts of the coverpoints minus the number of cross products in user-defined bins.
- Related: 19.6.1, B004, and `cross_retain_auto_bins` in Table 19-1. When it is false and there are explicit bins, all automatic bins are removed.
- Unresolved: how the number of automatic bins in the formula is adjusted when the retain option is false.
- State at extraction: 19.11.2 and `SV2023-19.11.2-EXTRACT-CROSS-AUTO-FORMULA-TEXT` pending.
- Condition for resolving: explain from primary sources when the retain option and the formula apply, and settle the denominator of the ratio.
- Reconsideration of 2026-10-24 (resolved): Bc is the number of automatic cross bins that actually exist. If automatic bins are retained (cross_retain_auto_bins is true, the default), it is ∏Bj − Bb. If the option is false and there is an explicit cross bin, it is 0, and the denominator is only Bu. Evidence: 19.11.2 B005 defines Bc as the number of automatic cross bins. The equation ∏Bj − Bb of B004 counts the products that are not in user-defined cross bins. It equals the number of automatic bins under the default of 19.6.1 B004 (automatic bins are retained for products that do not intersect a user-defined bin). 19.6.1 B004 states that this retention is controlled by cross_retain_auto_bins. Table 19-1 B014 specifies that when false, the presence of even one explicit cross bin removes all automatically generated bins. Thus, when the option is false and explicit cross bins exist, no automatic cross bins remain, and the definition of B005 gives Bc = 0. 19.8 B012 likewise defines the denominator of get_inst_coverage for a cross as the number of defined bins, consistent with this interpretation. The formula and the definition differ only when the option is false, and Bc can be restored in only one way from the definition in the same clause (B005) and Table 19-1 (an error in a formula restored from text that defines the same concept). Whether ignore_bins or illegal_bins alone count as an "explicit cross bin" and cause the removal is not part of this decision; the acceptance criteria use ordinary bins. The option is set at the covergroup level. Neither Table 19-2 nor 19.7 B025 disputes this level, so the decision does not depend on that of CROSS-RETAIN-OPTION-SCOPE. The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="timeformat-precision-domain--時刻表示の小数桁数"></a>

## TIMEFORMAT-PRECISION-DOMAIN — Number of decimals in the time display

- Source: 20.4.3, PDF physical page 626, B006. It applies the integer range `-15..2` to both `units_number` and `precision_number`.
- Related: the example in the same clause (physical page 627, B016, B023) uses `$timeformat(-9, 5, " ns", 10)` and describes displaying 5 decimal places.
- Unresolved: the scope of a statement that gives the same range to the exponent of the time unit and to the number of decimal places displayed.
- State at extraction: 20.4.3 and `SV2023-20.4.3-EXTRACT-FORMAT-PRECISION-DOMAIN-TEXT` pending.
- Condition for resolving: confirm from primary sources the valid range of the argument for decimal places, and do not wrongly test the value 5 as a range error.
- Reconsideration of 2026-10-24 (still pending): missing decisive evidence is a normative definition of precision_number's meaning (decimal-place count or time-unit exponent) and valid range, or an erratum restricting B006's range to units_number alone.

<a id="file-read-open-modes--読み取り可能なファイルのモード"></a>

## FILE-READ-OPEN-MODES — File modes that permit reading

- Source: 21.3.4, PDF physical page 670, B004. It describes files opened for reading as those with mode r or r+.
- Related: Table 21-6 (physical page 667) also defines w+, a+ and their binary variants as open for both reading and writing.
- Unresolved: which modes may be passed to the read tasks. This does not become a test that forbids every update mode.
- State at extraction: 21.3.4 and `SV2023-21.3.4-EXTRACT-READ-OPEN-MODES-TEXT` pending.
- Condition for resolving: explain the scope of the read tasks and the definition of the update modes from primary sources, and settle what is allowed and what is forbidden.
- Reconsideration of 2026-10-24 (still pending): missing decisive evidence is a statement that functions in 21.3.4 can read an fd opened with w+/a+ or their binary variants (or that B004's list is exhaustive), or an official erratum. Also missing is the result that the standard specifies when a read function is applied to an fd that may not be read.

<a id="virtual-interface-sensitivity--virtual-interfaceのイベント待ち"></a>

## VIRTUAL-INTERFACE-SENSITIVITY — Waiting for events of a virtual interface

- Source: 25.9, PDF physical page 803, B015. It prohibits the use of components of a virtual interface in a sensitivity list.
- Related: the example in B021 of the same clause uses `@(posedge bus.grant)`. The example of 25.9.2 also waits for a clocking event through a virtual interface.
- Unresolved: the border between a sensitivity list and waiting for an event in a procedure. No test is approved that treats every wait of the kind shown in the examples as a violation.
- State at extraction: 25.9 and `SV2023-25.9-EXTRACT-VIRTUAL-SENSITIVITY-TEXT` pending.
- Condition for resolving: compare with the detailed rules for event control and clocking, and settle which syntax is forbidden and which is allowed.
- Reconsideration of 2026-10-24 (still pending): missing decisive evidence is a definition of sensitivity-list scope—only event controls at the start of always procedures and implicit always_comb lists, or also procedural event controls and clocking-event waits—or an explicit rule allowing/prohibiting virtual-interface components in event controls.

<a id="virtual-clocking-modport-scope--クロッキングブロックとmodport"></a>

## VIRTUAL-CLOCKING-MODPORT-SCOPE — Clocking blocks and modports

- Source: 25.9.2, PDF physical page 805, B002. It limits direct clocking references to interfaces without modports.
- Related: 25.10, physical page 807, B002, distinguishes the existence of a modport from the restriction of access by selecting one. 25.9 also makes the selected modport part of the type.
- Unresolved: whether "without modports" means that none is declared or that the reference does not select one.
- State at extraction: 25.9.2 and `SV2023-25.9.2-EXTRACT-VIRTUAL-CLOCKING-SCOPE-TEXT` pending.
- Condition for resolving: distinguish an unselected virtual interface from references through a selected modport and explain how the two passages' scopes apply.
- Reconsideration of 2026-10-24 (still pending): missing decisive evidence: an explicit rule for access to interface members, including clocking blocks, through a virtual interface with no modport selected when the interface declares modports (a virtual-interface counterpart of 25.5 B025), or text showing that “modports” in 25.9.2 B002 means selection.

<a id="generate-region-container--generate領域を置ける構文上の位置"></a>

## GENERATE-REGION-CONTAINER — Where the syntax allows a generate region

- Source: 27.3, PDF physical page 819, B005. It restricts an explicit generate region to directly inside a module.
- Related: the formal syntax of 24.3 and 25.3 also includes generate regions among the items of programs and interfaces.
- Unresolved: the scope of the word "module". The formal syntax of program and interface is not forbidden on the basis of the introductory text alone.
- State at extraction: 27.3 and `SV2023-27.3-EXTRACT-GENERATE-REGION-CONTAINER-TEXT` pending.
- Condition for resolving: establish region-placement conditions from each container's formal syntax and item restrictions.
- Reconsideration of 2026-10-24 (resolved): an explicit generate region may appear directly within the body of a container (module, interface, program, checker) whose item syntax directly includes generate_region. Read “module” in 27.3 B005 as referring to these containers. Retain the “direct” restriction (excluding placement inside packages or generate blocks, for example) and the prohibition on nesting. 27.3 B005 says that an explicit generate region can be placed only directly inside a module. In contrast, the item grammar of each container in normative Annex A explicitly lists generate_region as a direct item: module has non_port_module_item in 23.2.4 B003; interface has non_port_interface_item in 25.3 B002; program has program_generate_item in 24.3 B005; checker has checker_or_generate_item through checker_generate_item in 17.2 B002/B003. Footnote 5 in 24.3 B006 and footnote 6 in 17.2 B004 constrain the contents of program/checker generate items. Footnote 35 (B009) in 27.3's own syntax box also constrains generate_item within interface and checker declarations. The examples of 17.9 (B008–B009, B015) place a generate region directly inside a checker (informative). Clause 27 as a whole is written around modules (“module items” in 27.2 B002, and 27.3 B004). Annex A B004 says the text supplements BNF, but a restriction that disallows all generate_region explicitly listed for the 3 containers contradicts the syntax definition rather than supplementing it. Because the syntax definitions are consistent, "module" in B005 can only stand for the containers with generate_region as a direct item (module, interface, program, checker), a mismatch between the text and the syntax definitions. The “direct” restriction of B005 and the prohibition of nesting (a separate row, SV2023-27.3-EXTRACT-GENERATE-OPTIONAL-REGION) are kept. The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="ambiguous-strength-union--曖昧な強度範囲の結合"></a>

## AMBIGUOUS-STRENGTH-UNION — Combining ambiguous strength ranges

- Source: 28.12.2, PDF physical page 846, B024. It describes the combination of two ambiguous strengths as a range that contains the strength levels of the component signals.
- Related: the dominance of strengths in 28.12.1 and the rules in 28.12.3 for what remains and what is removed, component by component. An ambiguous strength may also be a range of strengths with a known value.
- Unresolved: whether this can be read as a general rule that keeps every component level even when one range is always stronger than the other.
- State at extraction: 28.12.2 and `SV2023-28.12.2-EXTRACT-AMBIGUOUS-UNION-TEXT` pending.
- Condition for resolving: explain when ranges are combined and when dominance applies, and do not simply take the union of the ranges as the expected value.
- Reconsideration of 2026-10-24 (still pending): missing decisive evidence is an explicit rule/diagram for combining 2 ambiguous signals where one range is always stronger than the other, or a statement that 28.12.3's componentwise rule also applies between ambiguous signals.

<a id="width-coincident-edges--幅チェックの同時エッジ"></a>

## WIDTH-COINCIDENT-EDGES — Simultaneous edges in width checks

31.4.4 says that edges in opposite directions do not occur at the same time, but it is unclear whether this includes delta events at the same time. It is not turned into an expected value that excludes every zero-width pulse.

- Source: 31.4.4, PDF physical page 913, B020.
- Ledger ID: `SV2023-31.4.4-EXTRACT-WIDTH-COINCIDENT-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (still pending): no explicit rule defines how $width treats transitions in opposite directions within one time slot as reference and data events (whether edges at the same time are detected and whether the timestamp is updated). Nor does any text show that B020 is only informative.

<a id="notifier-argument-position--notifierの引数位置"></a>

## NOTIFIER-ARGUMENT-POSITION — Position of the notifier argument

31.6 says "the last argument", but in the formal syntax of the combined timing checks other arguments follow the notifier. The syntax of each check must be distinguished from the scope of the general explanation.

- Source: 31.6, PDF physical page 916, B003.
- Ledger ID: `SV2023-31.6-EXTRACT-NOTIFIER-POSITION-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (resolved): notifier is passed at the position specified by the syntax of each timing check. It is the last argument in $setup / $hold / $recovery / $removal / $skew / $period / $width / $nochange. For $setuphold / $recrem, timestamp_condition, timecheck_condition, delayed_reference, and delayed_data may follow; for $timeskew / $fullskew, event_based_flag and remain_active_flag may follow. Rationale: 31.6 B003 describes the notifier in general as the last argument of a timing check. The definitions of its position, however, consistently put optional arguments after it in the four extended checks. These are Syntax 31-1 (31.2 B003 / B004), the syntax excerpts in each clause (31.3.3 B003, 31.3.6 B003, 31.4.2 B003, 31.4.3 B003), and Annex A.7.5.1 B001 / B002. According to 1.8 B047, Annex A is the formal syntax. The argument tables use the same order, with timestamp_condition and others after notifier (Tables 31-3 31.3.3 B012 onward, 31-6 31.3.6 B012 onward, 31-8 31.4.2 B011 onward, and 31-9 31.4.3 B013 onward). The normative text of 31.9.2 B005 says that timestamp_condition and timecheck_condition follow directly after the notifier. The examples (31.9.2 B006 / B012 / B013, and $timeskew with the 31.4.2 flag) use the same form. The definitions are consistent, and in the other eight checks the notifier really is the last argument. The "last argument" of B003 can therefore only be read as the position that the syntax of each check defines. The kind stays boundary. The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="library-map-contents--ライブラリマップの内容"></a>

## LIBRARY-MAP-CONTENTS — Contents of the library map

The limited list of contents in 33.3.2 does not agree with the formal syntax of 33.3.1 and A.1.1, which includes config declarations and empty statements. A.1.1 has been checked.

- Source: 33.3.2, PDF physical page 938, B003.
- Ledger ID: `SV2023-33.3.2-EXTRACT-MAP-LIMITED-CONTENTS-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (still pending): there is no text determining whether config_declaration and the empty statement ';' are legal within lib.map. Examples include a normative example placing config in lib.map, a restriction note on library_text such as A.10, or a rule establishing precedence between the main text and Annex A syntax.

<a id="config-parameter-override-grammar--configのパラメータ初期化構文"></a>

## CONFIG-PARAMETER-OVERRIDE-GRAMMAR — Parameter initialization syntax in a config

33.4.3 describes resets with #() and .W(), but their relation to the formal syntax of 33.4.1 / A.1.5 is unclear. Which delimiters and which empty specifications must be accepted has to be settled.

- Source: 33.4.3, PDF physical page 943, B034.
- Ledger ID: `SV2023-33.4.3-EXTRACT-CONFIG-RESET-GRAMMAR-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (still pending): there is no decisive production or note accepting `use #( ... )` with an empty `use #()`, nor normative text showing how to express a reset of all parameters in the A.1.5 grammar.

<a id="data-keyname-combine--データ鍵の選択"></a>

## DATA-KEYNAME-COMBINE — Data key selection

34.5.12.2 repeats data_keyname as both terms of the selection. The explanation for decryption, in contrast, uses the pair with data_keyowner.

- Source: 34.5.12.2, PDF physical page 959, B003.
- Ledger ID: `SV2023-34.5.12.2-EXTRACT-NAME-COMBINE-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (resolved): for encryption output, if the input contains data_keyname, the encryption tool combines data_keyname and data_keyowner to determine the data-encryption key. The second data_keyname in the text is read as data_keyowner. Rationale: 34.5.12.2 B003 says to combine this pragma expression (data_keyname) with data_keyname. Read literally, that combines it with itself, which is empty as a rule. Every statement that defines the same concept names data_keyowner as the other part. In the same clause, B002 says that data_keyname is an error unless it is one of the known keys of the given data_keyowner, and B005 says that decryption selects one key by combining data_keyname and data_keyowner. 34.5.10.2 B002 says that the encryption tool uses data_keyowner to select the encryption key of data_block. The parallel sentences 34.5.18.2 B003 (digest_keyname with digest_keyowner) and 34.5.25.2 B003 (key_keyname with key_keyowner) have the same form. The wrong operand can only be data_keyowner, and no normative content conflicts with this correction. The corrected row does not go beyond the obligation already in 34.5.10.2 B002. The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="digest-key-block-name--ダイジェスト鍵の格納先"></a>

## DIGEST-KEY-BLOCK-NAME — Where the digest key is stored

The digest_key_block of 34.5.16.2 is not in the formal set of keywords. Its relation to key_block has to be settled.

- Source: 34.5.16.2, PDF physical page 961, B003.
- Ledger ID: `SV2023-34.5.16.2-EXTRACT-DIGEST-OWNER-OUTPUT-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (still pending): the missing decisive evidence is a definition of digest_key_block. For digital signatures, no text decides unambiguously with which method (key_method or digest_key_method) digest_keyowner is encrypted and in which block (key_block or digest_block) it is placed.

<a id="digest-key-owner-spelling--ダイジェスト鍵所有者の名前"></a>

## DIGEST-KEY-OWNER-SPELLING — Name of the digest key owner

The digest_key_keyowner of 34.5.22.2 differs from the digest_keyowner defined in 34.5.16.

- Source: 34.5.22.2, PDF physical page 964, B003.
- Ledger ID: `SV2023-34.5.22.2-EXTRACT-DIGEST-KEY-OWNER-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (resolved): digest_key_keyowner in the paragraph on generating the digest is read as the defined pragma keyword digest_keyowner. The message digest is encrypted with the key selected by digest_keyowner and digest_keyname / digest_public_key / digest_decrypt_key. Rationale: 34.5.22.2 B003 specifies the digest encryption key using digest_keyname, digest_key_keyowner, digest_public_key, and digest_decrypt_key. However, digest_key_keyowner is defined neither in Table 34-1 nor in 34.5, and a search of the full text finds it only here. The definitions consistently use digest_keyowner. These include 34.4 B020 in Table 34-1, Syntax 34.5.16.1 B002, 34.5.16.2 B002 (selecting the digest_block encryption key using the digest_keyowner value), and 34.5.18.2 B002 / B004 (the combination of digest_keyname and digest_keyowner). The other three in the list are all defined digest_* selectors, and digest_keyowner is the only defined keyword for the owner of the digest key. key_keyowner is the owner of the key-encryption key (34.5.23.2) and has no part in encrypting the digest. It can therefore only be a spelling error. The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="key-keyname-decrypt-target--復号対象のブロック"></a>

## KEY-KEYNAME-DECRYPT-TARGET — Blocks to be decrypted

34.5.25.2 names data_block, but the definition of the key input and 34.5.23/.24/.26 refer to key_block.

- Source: 34.5.25.2, PDF physical page 966, B004.
- Ledger ID: `SV2023-34.5.25.2-EXTRACT-KEY-NAME-DECRYPT-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (resolved): for the decryption input, key_keyname and key_keyowner together select a single key, and that key decrypts key_block. The data_block in the text is read as key_block. Rationale: 34.5.25.2 B004 says that the key selected by key_keyname and key_keyowner decrypts data_block. However, the statements that define the key_* group consistently say that key_block is decrypted. These are B002 in the same section (key_keyname names the key used to decrypt key_block), 34.4 B029 in Table 34-1 (key_keyname names a key-encryption key), B031 (key_block is a key-data block), 34.5.23.2 B004, 34.5.24.2 B002/B004, and 34.5.26.2 B004. The key for decrypting data_block is selected by data_keyname and data_keyowner (34.5.12.2 B005, 34.5.10.2 B004). Read literally, two selection rules would each choose the "single key" of data_block, which conflicts with the layers of data keys and key-encryption keys. The sentence in B004 has the same form as 34.5.12.2 B005 and 34.5.18.2 B004, with only the name of the block copied wrongly. key_block is the only block that belongs to key_*, so the restoration is unambiguous. The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="remove-callback-api-name--コールバック解除api名"></a>

## REMOVE-CALLBACK-API-NAME — API name for callback removal

37.2.2 uses the name vpi_remove_callback, but the API defined in 38.39 and K.2 B151 is vpi_remove_cb. No separate API is added.

- Source: 37.2.2, PDF physical page 1000, B003.
- Ledger ID: `SV2023-37.2.2-EXTRACT-CALLBACK-RELEASE-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (resolved): vpi_remove_callback() in 37.2.2 means vpi_remove_cb(), which releases the corresponding callback handle as part of its operation. Rationale: 37.2.2 B003 says that vpi_remove_callback() releases the corresponding callback handle. However, this name occurs only once in the entire text and is not declared in the normative header K.2. The callback-removal API is consistently defined as vpi_remove_cb(). These include Table 36-1 (36.11 B007), related routines in 38.36 B009, 38.36.1.3 B003, the definitions in 38.39 B002–B010, and the `vpi_remove_cb(vpiHandle cb_obj)` declaration in K.2 B151. 38.39 B010 says that the handle is invalid after the call, which agrees with releasing it. It can therefore only be a spelling error. No separate API is added. The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="callback-relation-cardinality--コールバック関係の多重度"></a>

## CALLBACK-RELATION-CARDINALITY — Multiplicity of callback relationships

The relation between the single arrow in 37.80 and the text of 38.23 / 38.36, which iterates over several callbacks, has to be settled.

- Source: 37.80, PDF physical page 1083, B002, B003, B004.
- Ledger ID: `SV2023-37.80-EXTRACT-CALLBACK-ARROW-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (still pending): no statement explicitly specifies whether object-to-callback traversal uses vpi_handle or vpi_iterate, that is, one-to-one or one-to-many. A figure with a double arrow that agrees with detail 2, or text that explicitly requires access by iteration, is needed.

<a id="active-time-format-name--時刻表示形式への関係名"></a>

## ACTIVE-TIME-FORMAT-NAME — Name of the relation to the time format

The figure in 37.82 and K.2 B043 use vpiActiveTimeFormat, and the explanatory text uses vpiActiveFormat. The comparison with the header is done, but the mismatch in the source is left as it is.

- Source: 37.82, PDF physical page 1084, B003.
- Ledger ID: `SV2023-37.82-EXTRACT-ACTIVE-FORMAT-NAME-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (resolved): if $timeformat() has not yet been called, vpi_handle(vpiActiveTimeFormat, NULL) returns NULL. Read vpiActiveFormat in the detailed description as vpiActiveTimeFormat. Rationale: physical page 1084 of the PDF shows that the tag in the 37.82 diagram (B002) is vpiActiveTimeFormat. The normative header K.2 B043 also has `#define vpiActiveTimeFormat 119`. The vpiActiveFormat of detail B003 is defined in none of the headers K, L and M and occurs only once in the entire text. The figure and the header agree, so it can only be a spelling error. The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="scalar-object-format-names--スカラー値形式の名前"></a>

## SCALAR-OBJECT-FORMAT-NAMES — Names of the scalar value formats

The vpiScalar/vpiStrength in the text of 38.15 must be distinguished from the value formats vpiScalarVal/vpiStrengthVal in Table 38-3 and K.2 B108.

- Source: 38.15, PDF physical page 1102, B014.
- Ledger ID: `SV2023-38.15-EXTRACT-SCALAR-OBJECT-FORMAT-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (resolved): specifying vpiObjTypeVal for a scalar replaces format with either vpiScalarVal or vpiStrengthVal and sets the value. Read vpiScalar and vpiStrength in the text as these two constants for value formats. Rationale: 38.15 B014 states that the format field is changed for vpiObjTypeVal, and lists vpiScalar or vpiStrength for scalars. In the definitions, the values of the format field are consistently *Val constants for value formats. These are the comment `vpi[...Scalar,...,Strength,...]Val` in Figure 38-7 (38.15 B016), vpiScalarVal in Table 38-3 B029, vpiStrengthVal in B035, K.2 B105, and the value-format list B108. The other items in the same clause are vpiIntVal, vpiRealVal, vpiTimeVal, and vpiVectorVal, all of which are *Val. vpiStrength is not defined in any header; only vpiStrength0 / 1 exist. vpiScalar is defined in K.2 B054 as a net/port property (value 17), rather than a value format. 17 is also the value of vpiRawTwoStateVal. The only possible reading is therefore vpiScalarVal and vpiStrengthVal. Which of the two is returned stays "either", as in the text. UDP-SYMBOL-BYTE-ORDER, the other question in 38.15, was resolved as well, so the clause can be closed for both. The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="udp-symbol-byte-order--udpシンボルのバイト配置"></a>

## UDP-SYMBOL-BYTE-ORDER — Byte layout of UDP symbols

38.15 writes abit/bbit, but the structure has aval/bval. How the "four positions" correspond to the 2-byte symbols inside a pair of 32-bit words is ambiguous as well.

- Source: 38.15, PDF physical page 1105, B041.
- Ledger ID: `SV2023-38.15-EXTRACT-UDP-SYMBOL-ORDER-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (resolved): each s_vpi_vecval element of a UDP table entry contains 2-byte symbols in the order aval[31:16], aval[15:0], bval[31:16], bval[15:0]. In each pair, the first character is the upper byte; for a one-character symbol, the second (lower) byte is ASCII \0. The abit and bbit in the text mean aval and bval. Rationale: the text of 38.15 B041 alone determines the layout. According to the array-size expression ((table_entry_size–1)/4 + 1), one s_vpi_vecval element holds four symbols. A symbol has 2 bytes, so an element has 8 bytes. Figure 38-8 (B018) and K.2 B097/B098 show that s_vpi_vecval has only 2 fields, aval and bval, each 32 bits. The text names four positions (the most and least significant parts of abit and of bbit). Mapping them one to one to four symbols of 2 bytes makes each position the upper or lower 16 bits of its field. abit and bbit can only mean aval and bval, because there are no other fields. Within a pair, the text lists the most significant part first, so "the second byte of the pair" (where ASCII \0 is placed for a one-character symbol) is the lower byte. As a check, all three examples of code and output (B050, B054, B058) agree with a layout that puts the first symbol into the upper 16 bits of aval and the first character into the upper byte of the pair. For example, `0(01):?:-` gives aval = 0x30003031. The example code is not used as grounds for the correction. The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="array-shortreal-field--shortreal取得フィールド"></a>

## ARRAY-SHORTREAL-FIELD — Field that returns shortreal values

The explanation in 38.16 says shortrealvals; the declaration in the same clause and K.2 B106 say shortreals. The formal header has been checked.

- Source: 38.16, PDF physical page 1108, B018.
- Ledger ID: `SV2023-38.16-EXTRACT-SHORTREAL-ARRAY-FIELD-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (resolved): vpiShortRealVal retrieves num float values through the shortreals union member of s_vpi_arrayvalue. The shortrealvals in the text is read as shortreals. Rationale: the description of vpiShortRealVal in 38.16 B018 says to store the value in the union's *shortrealvals field. However, in declaration B016 in the same clause and the s_vpi_arrayvalue definition in normative header K.2 B106, the union's only float member is `float *shortreals`. The name shortrealvals appears in the whole text only in 38.16 B018 and 38.35 B017. The declaration and the header agree, and only one float member fits the "field of the union" in the text, so it can only be a spelling error. The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="put-array-shortreal-field--shortreal設定フィールド"></a>

## PUT-ARRAY-SHORTREAL-FIELD — Field that sets shortreal values

The explanation in 38.35 says shortrealvals; the declaration and K.2 B106 say shortreals. The formal header has been checked.

- Source: 38.35, PDF physical page 1130, B017.
- Ledger ID: `SV2023-38.35-EXTRACT-PUT-SHORTREAL-FIELD-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (resolved): vpiShortRealVal passes num float values to be set through the shortreals union member of s_vpi_arrayvalue. The shortrealvals in the text is read as shortreals. Evidence: the description of vpiShortRealVal in 38.35 B017 says *shortrealvals. However, declaration B015 in the same clause, 38.16 B016, and normative header K.2 B106 consistently give only `float *shortreals` as the float member of the union in s_vpi_arrayvalue. In the whole text, shortrealvals occurs only here and in 38.16 B018, and it does not agree with the declaration. As with ARRAY-SHORTREAL-FIELD, the only possible correction is shortreals. The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="assertion-system-fail-action-event--失敗アクションのイベント"></a>

## ASSERTION-SYSTEM-FAIL-ACTION-EVENT — Fail-action events

The explanation of the callbacks for enabling and disabling fail actions system-wide in 39.4.1 mentions the evaluation of success. It has to be made consistent with the distinction between success and failure in 39.4.2 / 39.5.1.

- Source: 39.4.1, PDF physical page 1150, B003.
- Ledger ID: `SV2023-39.4.1-EXTRACT-SYSTEM-DISABLE-FAIL-TEXT`.
- Source: 39.4.1, PDF physical page 1150, B003.
- Ledger ID: `SV2023-39.4.1-EXTRACT-SYSTEM-ENABLE-FAIL-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (resolved): treat cbAssertionSysEnableFailAction / cbAssertionSysDisableFailAction as callbacks reporting that execution of fail actions (actions executed on failure) has been enabled or disabled throughout the assertion system. Treat “for vacuous and nonvacuous success” as a phrase mistakenly copied from the pass-action entry, and impose no success-related condition. Evidence: only the cbAssertionSysEnableFailAction / cbAssertionSysDisableFailAction entries in 39.4.1 B003 say that fail actions are enabled or disabled “for vacuous/nonvacuous success.” Descriptions defining the same operation consistently omit any success-related qualification. The system control vpiAssertionSys{Enable,Disable}FailAction (39.5.1 B003) specifies only enabling or disabling execution of an assertion's fail action. The assertion-level cbAssertion{Enable,Disable}FailAction (39.4.2 B008) likewise says only “that assertion's fail action.” The same applies to the FailOn/FailOff of $assertcontrol (including 20.11 B035 and the default $error). The fail action (fail statement) is executed on failure (16.3 B010), and the standard nowhere has a fail action that is executed on success, so the qualification refers to nothing. This qualifier can be read as wording copied from the immediately following pass-action entries (39.4.1 B003, PassOn/PassOff in 20.11 B035). With either reading, what triggers the callback (enabling or disabling the fail action) stays the same. The definitions are consistent, so this question is resolved. However, ASSERTION-SYSTEM-OFF-CALLBACKS in 39.4.1 is kept on hold, so the clause stays in_progress. The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="assertion-system-off-callbacks--停止中のアサーションコールバック"></a>

## ASSERTION-SYSTEM-OFF-CALLBACKS — Assertion callbacks while stopped

39.4.1 says that new callbacks are stopped, and 39.5.1 keeps running attempts and existing callbacks. These scopes must be distinguished. Do not confuse registering a new callback with calling one.

- Source: 39.4.1, PDF physical page 1150, B003.
- Ledger ID: `SV2023-39.4.1-EXTRACT-SYSTEM-OFF-CALLBACK-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (still pending): missing decisive evidence is normative text specifying whether the following callbacks are invoked while stopped. (1) Events from attempts already running before the stop (cbAssertionSuccess / Failure / Step, etc.). (2) Those that belong to no attempt (lock/unlock, action control and so on). The statement of 39.5.1 that existing callbacks are not affected shows only that they stay registered, not whether they are called.

<a id="coverage-module-macro-name--モジュール範囲マクロ名"></a>

## COVERAGE-MODULE-MACRO-NAME — Module-scope macro name

SV_MODULE_COV in 40.3.2.1 differs from SV_COV_MODULE in 40.3.1 and Table 40-2.

- Source: 40.3.2.1, PDF physical pages 1159, 1160, B013, B014.
- Ledger ID: `SV2023-40.3.2.1-EXTRACT-MODULE-SCOPE-MACRO-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (resolved): SV_MODULE_COV in 40.3.2.1's scope-selection text refers to \`SV_COV_MODULE defined in 40.3.1. Use \`SV_COV_MODULE to select module-local scope, excluding child hierarchy; do not require a separate predefined macro named SV_MODULE_COV. Rationale: SV_MODULE_COV occurs in only 2 places across the entire standard—40.3.2.1 B013 and B014—and is defined nowhere. The predefined macro for module-local scope is \`SV_COV_MODULE (value 10) in 40.3.1 B005, appearing 4 times in the entire text. 40.3.2.1's own Table 40-2 (B018) and the example in Figure 40-1 (B032) also use this spelling. Its counterpart \`SV_COV_HIER likewise uses the defined spelling in B013 and B014; all predefined scope macros share the SV_COV_ prefix. Because the definitions (40.3.1, tables, and examples) agree, read the spelling in the text as \`SV_COV_MODULE. No other macro is added as a predefined one. The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="current-coverage-return-text--現在値と最大値の戻り値"></a>

## CURRENT-COVERAGE-RETURN-TEXT — Return values for the current and maximum counts

40.3.2.3 defines the current number and ratio of covered items, but its description of a positive return value repeats the maximum number of coverable items. This affects the expected value when only some items are covered.

- Source: 40.3.2.3, PDF physical page 1162, B007.
- Ledger ID: `SV2023-40.3.2.3-EXTRACT-CURRENT-VERSUS-MAX-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (resolved): positive return value pos_num of $coverage_get is the number of covered items of the relevant type in the specified hierarchy (the current coverage level). It is not the maximum number of coverable items. The meaning of negative values and of 0 stays as in B007. Rationale: within 40.3.2.3, B003, B004, and B005 are mutually consistent. B003 defines $coverage_get as the function that obtains the current coverage value. B004 gives coverage% = $coverage_get()/ $coverage_get_max()× 100. B005 says that the return value has the same form as that of $coverage_get_max (40.3.2.2), but that pos_num is the current coverage level, that is, the number of covered items. The entry for positive values in B007 has the same wording as 40.3.2.2 B004 and can be read as a copy of the very part that B005 says is replaced. Taken literally, B007 would make $coverage_get return the same value as $coverage_get_max, and the ratio of B004 would always be 100%, which is incompatible with B003 and B005. This is resolved because B005 itself says how to read the form in B007 (-2/-1/0 are shared, and a positive value is the current value). The meaning of -2/-1/0 does not change. The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="fsm-state-value-argument--fsm状態値api引数"></a>

## FSM-STATE-VALUE-ARGUMENT — FSM state value API argument

40.5.2 describes the second argument of vpi_get_value as a state handle, but 38.15 and K.2 B162 require p_vpi_value.

- Source: 40.5.2, PDF physical page 1169, B044, B045.
- Ledger ID: `SV2023-40.5.2-EXTRACT-FSM-STATE-VALUE-CALL-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (resolved): the value of an FSM state is obtained with vpi_get_value(fsm_state_handle, value_p). The first argument is the handle of the FSM state and the second an ordinary p_vpi_value; the value is stored in s_vpi_value by the rules of 38.15. Rationale: the normative definitions of vpi_get_value in 38.15 and in the formal header K.2 B162 agree. 38.15 B004, B006, B008, and B009 specify a void return, argument 1 as vpiHandle obj, and argument 2 as p_vpi_value value_p; the value goes into application-allocated s_vpi_value (B011). The prototype in K.2 B162 is also (vpiHandle expr, p_vpi_value value_p). C has no overloading. 40.5.2 B002 also says only that properties are added to vpi_get and defines no new form of call. Argument 1, fsm_state_handle, of 40.5.2 B044 identifies the object whose value is retrieved, so returning the state value in B045 must mean returning it through value_p. A 'state-handle' as the second argument is impossible as a handle type, so it is judged to be a mistake for the pointer to the value structure. Value formatting follows the format rules in 38.15 (B013, B014), without adding new obligations. The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="vpi-coverage-save-constant--カバレッジ保存定数名"></a>

## VPI-COVERAGE-SAVE-CONSTANT — Name of the coverage-save constant

coverageSave in 40.5.3 differs from vpiCoverageSave in 40.5.1 and M.2 B068. The comparison with the formal header is done.

- Source: 40.5.3, PDF physical page 1169, B005, B006, B007.
- Ledger ID: `SV2023-40.5.3-EXTRACT-VPI-COVERAGE-SAVE-NAME-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (resolved): coverageSave in 40.5.3 denotes constant vpiCoverageSave defined in 40.5.1 and M.2. Saving uses vpi_control(vpiCoverageSave, \<coverageType\>, name), with semantics from $coverage_save. Rationale: in the whole standard, coverageSave occurs only once, in 40.5.3 B006, and B007, which continues that sentence, explicitly refers to its definition in 40.5.1. The coverage-control constant in 40.5.1 B002 is vpiCoverageSave, and official header M.2 B068 also defines vpiCoverageSave (755). The parallel description of merge (40.5.3 B009) uses vpiCoverageMerge, as defined. coverageSave is also not an angle-bracketed substitution item such as \<coverageControl\> in B003 and B004. Because the definitions (40.5.1 and M.2) are consistent, interpret this as vpiCoverageSave. The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="bind-semicolon-grammar--bindの終端セミコロン"></a>

## BIND-SEMICOLON-GRAMMAR — bind's final semicolon

A.1.4 adds a semicolon after bind_instantiation, but each alternative in A.4.1 already ends with one. The expansion doubles it, so its relation to the syntax in the text of 23.11 has to be settled.

- Source: A.1.4, PDF physical page 1177, B003.
- Ledger ID: `SV2023-A.1.4-EXTRACT-BIND-INSTANCE-GRAMMAR`.
- Source: A.1.4, PDF physical page 1177, B003.
- Ledger ID: `SV2023-A.1.4-EXTRACT-BIND-SCOPE-GRAMMAR`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (still pending): decisive evidence is missing—normative text establishing that bind_directive needs only one terminating ';' (such as a correction to BNF or a note in A.10), or official errata. At present, a single ';' is supported only by informative examples and an inference from the explanation of 23.11 B008.

- Acceptance criterion corrected on 2026-11-24. In a module body, the semicolon following a bind terminator is a valid empty item. A.1.4 reaches package_or_generate_item_declaration, which includes this item in A.1.11 and Syntax 26-1. The regression places two binds with constant instance selects in one module and verifies the selected connections with an empty item following one bind.

<a id="sequence-copyout-direction--シーケンスのコピーアウト方向"></a>

## SEQUENCE-COPYOUT-DIRECTION — Direction of the sequence copy-out

F.4.1.1 forbids duplicate actual arguments for inout/input, but 16.8.2 says inout/output. No extra prohibition is added for input.

- Source: F.4.1.1, PDF physical page 1244, B008.
- Ledger ID: `SV2023-F.4.1.1-EXTRACT-ACTUAL-DISTINCT-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (resolved): read 'input' in F.4.1.1 B008 as a typo for 'output' and as a restatement of 16.8.2, requiring distinct actual arguments for inout/output local-variable formal arguments. As a result, the copy-out assignments of 6(b) and 6(c) do not depend on their order. Do not impose a distinctness constraint on actual arguments for input formals. Rationale: F.4.1.1 B008 in the PDF (physical page 1244) says “under 16.8.2, for distinct local-variable formals f and f' whose direction is inout or input, a_f ≠ a_f'” (the extracted text corrupts ≠ to =). It then concludes that the results of the assignments of 6(b) and 6(c) do not depend on the order. This paragraph calls itself a restatement of 16.8.2; its reference 16.8.2 B012 makes it an error to connect the same local variable as an actual argument to two or more inout/output local-variable formals. Only 6(b) (inout) and 6(c) (output) generate copy-out assignments (F.4.1.1 B007); input (6(a)) does not generate an assignment. An input actual argument may be any expression (16.8.2 B012 requires references to local variables only for inout/output). A distinctness condition targeting input cannot exclude two outputs sharing the same actual argument, so the paragraph's conclusion does not follow. This is resolved because only the reading inout/output agrees with the referenced clause and supports the conclusion. No new prohibition is added for input. The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="vacuity-next-index--nexttimeの非空虚性の添字"></a>

## VACUITY-NEXT-INDEX — Index in nexttime nonvacuity

The spelling nextime and the unbound index i in F.5.3.3 must be compared with nexttime and index 1 in F.5.3.1.

- Source: F.5.3.3, PDF physical page 1251, B002.
- Ledger ID: `SV2023-F.5.3.3-EXTRACT-NEXT-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (resolved): nexttime P is nonvacuous when |w| \> 0 and P is nonvacuous on w^{1..}. Read nextime as nexttime, and use suffix index 1, the same as for nexttime in F.5.3.1, for unbound i. Rationale: in the PDF (physical page 1251), the nexttime row of F.5.3.3 B002 spells it 'nextime', has no quantifier for suffix index i, and gives the condition |w|\>0. Every other row that uses i binds it with "there exists i"; this row does not. Neutral satisfaction of nexttime is defined in F.5.3.1 B013 (PDF 1250) as |w|=0 or w^{1..} satisfying P; nexttime examines only suffix 1. Nonvacuity for the other operators in F.5.3.3 (|-\>, until, always, etc.) is also defined on the same suffix as neutral satisfaction. The nexttime row's |w|\>0 negates the |w|=0 branch in F.5.3.1, so the suffix in the remaining branch is unambiguously 1. The spelling 'nextime' is a typo for the nexttime form (reserved word nexttime) in F.3.2 B009. The index can thus be restored in only one way from the definition of the same concept (F.5.3.1). The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="local-accept-context--accept_on式のローカル文脈"></a>

## LOCAL-ACCEPT-CONTEXT — Local context of the accept_on expression

The second branch of accept_on in F.5.6.1 omits the local context L0. Its relation to the first branch and to the neighboring definitions has to be explained.

- Source: F.5.6.1, PDF physical page 1255, B007.
- Ledger ID: `SV2023-F.5.6.1-EXTRACT-ACCEPT-CONTEXT-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (resolved): read branch 2 of accept_on(b) P as w^{0, i-1}T^ω, L0 ⊨ P, evaluating P in the same input context L0 as branch 1. Rationale: F.5.6.1 B002 introduces local-variable contexts L0/L1, and every unclocked-property P satisfaction relation in B007 passes the context in the form w, L0 ⊨ … . Branch 1 of accept_on is also w, L0 ⊨ P, but branch 2 is w^{0, i-1}T^ω ⊨ P, omitting the context (checked in PDF 1255). The relation without a context is defined in F.5.6.1 only for clocked property Q in item 1 of B007 (using empty context {}); it is not defined for unclocked P. The context-free definition of F.5.3.1 assumes the absence of local variables (F.5.3.1 B002), so it cannot be applied to P with local variables. The structurally equivalent abort, a top-level disable iff (B004, B005), passes the same L0 to the extended prefix w^{0, i-1}⊥^ω. 16.12.14 likewise only prohibits local-variable references in the abort condition; it does not say that operand P's context changes. Only L0 uses a relation that is already defined and agrees with the first branch and the neighboring formulas. Nothing supports another choice, such as the empty context {}. The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="local-property-disabled-marker--ローカル宣言式のdisabled記号"></a>

## LOCAL-PROPERTY-DISABLED-MARKER — The disabled symbol in the rule for local declarations

In the formula of F.5.6.1 for a declaration in an ordinary property P, the satisfaction symbol carries the superscript d of the top-level disabling relation. The mismatch with the neighboring ordinary satisfaction relations stays on hold.

- Source: F.5.6.1, PDF physical page 1255, B007.
- Ledger ID: `SV2023-F.5.6.1-EXTRACT-LOCAL-DECLARATION-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (resolved): w, L0 ⊨ (t v; P) is defined as equivalent to w, L0 \v ⊨ P (ordinary neutral satisfaction with v removed from the context). Treat the superscript d on the right-hand side as a typo and do not apply the top-level disabling relation. Rationale: in the formula for (t v; P) in F.5.6.1 B007 (PDF 1255), the satisfaction symbol on the right-hand side has a superscript d. The d-marked relation (disabling) is defined in B005 only for top-level T/U; item 1 specifies that for T = P (an ordinary property without disable iff), w, L0 ⊭^d T, meaning that it never holds. Read literally, a property with a local variable declaration would never be satisfied. In the neighboring definitions, the formula for a declaration only removes v from the context and does not change the relation. This form appears in the top-level versions (both sides use ⊨ in B004 and ⊨^d in B005) and in the local-variable nonvacuity rule F.5.6.3 B002 (both sides use non). Only using the same relation (⊨) on both sides agrees with surrounding definitions, so the restoration is unambiguous. The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="past-gated-grouping--past式のゲートの括弧"></a>

## PAST-GATED-GROUPING — Parentheses around the gate of $past

The parentheses of the formula in F.6.2 are not closed, so it can also be read as repeating only e2 and not the whole of c && e2. It must be compared with the definition of the gated clock in 16.9.3.

- Source: F.6.2, PDF physical page 1256, B002.
- Ledger ID: `SV2023-F.6.2-EXTRACT-PAST-EQUATION-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (resolved): for n ≥ 1, if w^{i,j} ⊨ ((c && e2) ##1 (c && e2)[=n-1] ##1 1) for some 0 ≤ i \< j, set $past(e1,n,e2,c)[w^j] = e1[w^i]. That is, take the value at the position where gated clock c && e2 held for the nth time before j. If no such i exists, evaluate e1 using initial values. Evidence: F.6.2 B002 in PDF 1256 reads w^{i,j},{},{} ⊨ ((c && e2) ##1 (c && e2 [=n-1] ##1 1), with one closing parenthesis missing. The abstract grammar defines [=m] only for Boolean b (F.3.4.2.3 B002); && is not a sequence operator (F.3.2 B004). Therefore, 'c && e2[=n-1]' can only be read as applying [=n-1] to the Boolean c && e2 (expression_or_dist [boolean_abbrev] in A.2.10 also applies the abbreviation to the whole expression). Wherever the missing parentheses are inserted, every well-formed reading has the same meaning as (c && e2) ##1 (c && e2)[=n-1] ##1 1 (##1 concatenation is associative). This sequence means “c && e2 holds at i and exactly n-1 times in i+1..j-1, and j is arbitrary”, so i is the position of the nth gated-clock tick before j. This agrees with the following statements: 16.9.3 B029 (the kth strictly preceding time step where ev iff expression2 occurred), 16.9.3 B041 and B045 (sampling on a clock gated by expression2), and F.3.1 B004 (τ(e iff b) = τ(e) && b). The reading in which the repetition applies only to e2 is not possible in the grammar. The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="past-global-index--past_gclkの条件と添字"></a>

## PAST-GLOBAL-INDEX — Condition and index of $past_gclk

F.6.2 introduces j as nonnegative and then requires j \< 0, and it uses the unbound i-1 on the right-hand side.

- Source: F.6.2, PDF physical page 1256, B002.
- Ledger ID: `SV2023-F.6.2-EXTRACT-PAST-GLOBAL-INDEX-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (resolved): for 0 \< j \< |w|, set $past_gclk(e)[w^j] = e[w^{j-1}] (the value at the preceding tick of the global clock). For j = 0, evaluate e using the variables' initial values. Rationale: after defining j by 0≤j\<|w|, F.6.2 B002 states that if j\<0, then $past_gclk(e)[w^j] = e[w^{i-1}] (verified in PDF 1256). This condition can never hold, and the i on the right-hand side is not bound either. Because the next sentence defines the case j = 0 separately, the first rule can apply only to 0 \< j \< |w|. The following statements determine the value: 16.9.4 B006 makes $past_gclk(v) equal to $past(v,,,@$global_clock), and 16.9.4 B002 makes it the value at the preceding tick of the global clock. According to F.3.1 B004, all clock events occur at ticks of the global clock, and because τ($global_clock) = 1, each letter corresponds to one tick. Substituting n = 1, e2 = 1, and c = 1 into the general $past rule in F.6.2 gives i = j-1, unambiguously recovering the RHS as e[w^{j-1}]. The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="future-global-index--future_gclkの添字"></a>

## FUTURE-GLOBAL-INDEX — Index of $future_gclk

F.6.3 defines j, but the right-hand side uses the unbound i+1. The rule that the result is undefined at the last position of a finite word is kept separate.

- Source: F.6.3, PDF physical page 1256, B002.
- Ledger ID: `SV2023-F.6.3-EXTRACT-FUTURE-INDEX-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (resolved): for 0 ≤ j \< |w|-1, set $future_gclk(e)[w^j] = e[w^{j+1}] (the value at the next tick of the global clock). The last position of a finite word stays undefined. Rationale: F.6.3 B002 binds j with 0 ≤ j \< |w|-1, but the RHS contains the unbound e[w^{i+1}] (PDF 1256). 16.9.4 B008 defines $future_gclk(v) as the sampled value at the next tick of the global clock. According to F.3.1 B004, each letter is one tick of the global clock, so the next tick is letter j+1. The upper limit |w|-1 of j is exactly the range in which j+1 lies inside the word, and it also agrees with the next sentence, which leaves the value undefined at the end of a finite word. The derived forms of F.3.4.4, such as $rising_gclk in B001, also use $future_gclk as the value of the next letter. Therefore i+1 can only be j+1. The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="dpi-signed-bits-macro--dpiの符号拡張マクロ"></a>

## DPI-SIGNED-BITS-MACRO — Sign-extension macro for DPI

H.10.1.2 and I.3 determine the sign in an extraction of N bits from bit N. The usual sign position of N bits is N-1, but both sources have the same formula. The range in which C defines the shift expressions also needs care.

- Source: H.10.1.2, PDF physical page 1276, B008.
- Ledger ID: `SV2023-H.10.1.2-EXTRACT-SIGNED-TEXT`.
- Source: I.3, PDF physical page 1295, B018.
- Ledger ID: `SV2023-I.3-EXTRACT-SIGNED-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (still pending): missing decisive evidence is normative prose defining SV_GET_SIGNED_BITS's result, especially which bit is the sign bit, or an official erratum by IEEE. A test that checks the token sequence of the header is possible even now, but the sign-extended value cannot be used to decide pass or fail. That -1 \<\<N in SV_MASK is undefined behavior in C remains a separate problem.

<a id="dpi-get-user-data-return--ユーザーデータ取得の戻り値"></a>

## DPI-GET-USER-DATA-RETURN — Return value of user data retrieval

The comment in I.3 gives 0 on success; H.9.3 gives the non-NULL data pointer that was obtained. If success meant 0, the API would no longer retrieve anything.

- Source: I.3, PDF physical pages 1298, 1299, B047, B048.
- Ledger ID: `SV2023-I.3-EXTRACT-GET-DATA-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (resolved): svGetUserData returns void*. Return NULL on error and when svPutUserData has not been called. On success, returns the non-NULL user-data pointer saved with svPutUserData. The "0 upon success" of I.3 is read according to H.9.3 B017. Rationale: the comment in I.3 B047 says NULL on error and 0 on success, but the return type is void*, and 0 and NULL denote the same null pointer value. A literal reading cannot distinguish success from error and also contradicts the start of the same comment, which says to retrieve the user-data pointer saved with svPutUserData. B046 in the same I.3 (the comment for svPutUserData) recommends avoiding 0 (NULL) for userData, because it would make svGetUserData errors indistinguishable. This caution makes sense only when the saved userData is returned unchanged on success. H.9.3 B017 explicitly returns a non-NULL user data pointer on success for the same declaration. H.9.3 B004 also describes put/get as a mechanism for storing items for later retrieval. “0 upon success” in B047 can be read as wording copied from the preceding svPutUserData (B046: -1 on error, 0 on success). Resolve this because B046 in I.3 itself, the beginning of B047, and H.9.3 are consistent, and the literal interpretation fails even within I.3. However, DPI-SIGNED-BITS-MACRO in I.3 is kept on hold, so the clause stays in_progress. The requirement, the source note and the clause ledger were updated, and the clause was completed. An independent verification agent tried to refute this decision; it is not an official correction or interpretation by IEEE.

<a id="distribution-c-width--乱数アルゴリズムのc整数幅"></a>

## DISTRIBUTION-C-WIDTH — C integer width of the random-number algorithm

N.2 uses long, LONG_MIN / LONG_MAX, signed multiplication and a union of unsigned and float. Without a fixed-width interpretation that agrees with the 32 bits and the reproducibility across implementations in 20.14.1, do not treat the values obtained by compiling the code unchanged as C on an arbitrary host as correct.

- Source: N.2, PDF physical page 1343, B034.
- Ledger ID: `SV2023-N.2-EXTRACT-SEED-UPDATE-TEXT`.
- State at extraction: the clause is `in_progress`, and approval of test mappings for the row is on hold. It is updated only after its relation to the formal definitions has been settled with grounds.
- Reconsideration of 2026-10-24 (still pending): decisive evidence is missing—a normative statement or official interpretation specifying the integer model for evaluating the C code in N.2. For example: use 32-bit long/unsigned, wrap signed arithmetic modulo 2^32, and treat LONG_MIN / LONG_MAX as the 32-bit limits. At present this can only be inferred from the aim of reproducibility and the 32-bit result.

<a id="assertion-callback-registration"></a>

## Assertion success and failure callback registration

The registration routine in `SV2023-39.4.1-EXTRACT-SYSTEM-OFF-CALLBACK-TEXT` was corrected on 2026-11-24. Section 39.4.2 specifies `vpi_register_assertion_cb` for callbacks on individual assertions. Under 39.5.1, suspension preserves those registrations and allows outstanding attempts to complete. The same test checks new registrations during suspension and notification after resumption. [Registration and resumption test](../tests/ch39/test_vpi_assertion_callbacks_preserved_and_installed_while_stopped.sv)

<a id="抽出中の訂正と記録の限界"></a>

## Corrections during extraction and limits of the record

The rule "an operator has at most three characters", an inference from the introduction of 5.5, was not adopted. The formal syntax includes the four-character `<<<=` and `>>>=`, and the requirements are mapped to it. In the extraction of Annex A, the optional lifetime in wildcard module declarations and the empty parameter list `#()` were corrected. Macro names and structure fields were compared with Annexes K/M, and formulas with images of the PDF.

The ledger contains occurrences of requirements, verification items for separate conditions, and the specific observation cases registered first. The number of rows at the extraction was a provisional denominator. On 2026-10-28, 21 duplicate rows were merged and 12,298 requirements were approved as the denominator. This approval does not mean that every program and every input is covered. A `recommendation` is a recommendation and is distinguished from mandatory errors. No arbitrary expected value is given for an unspecified order, undefined behavior or implementation-dependent behavior. The mechanical check of block hashes and cross-references does not prove that the interpretation or the granularity of the split is correct. The audit was done by an AI and is not approval by an independent person.
