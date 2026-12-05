/*
:name: test_formal_f531_implicit_cover
:description: SymbiYosys checks that a sequence used as a property without strong or weak is strong in cover property, against an independent RTL reference (IEEE 1800-2023 Section 16.12.2)
:tags: ch16
:type: formal
:lrm: 1800-2023 16.12.2 F.5.3.1 F.5.3.2
:oracle: spec
:spec_check: ai
:fourstate: no
:nondeterministic: no
:formal_case: f531_implicit_cover
*/
// IEEE 1800-2023 §16.12.2: a sequence used as a property without the strong
// or weak operator is weak in assert property and assume property, and
// strong in every other assertion statement. The case evaluates
// cover property (a ##[1:$] b) on every word of three ticks. A word with a at
// tick 0 and no b later has no match: as a strong sequence it is
// Pending (4f) under Annex F.5.3.2. Matches at ticks 1 and 2 and the failure
// at tick 0 are the same for assert, assume and cover; the three cases
// f531_implicit_assert, f531_implicit_assume and f531_implicit_cover differ
// only in that word. A simulation run cannot show this difference with
// action statements (Issue #132), so the requirement is checked here.
//
// The reference derivative engine is compared with an independently written
// RTL reference under SymbiYosys; inputs are symbolic.
//
// formal result: PASS
