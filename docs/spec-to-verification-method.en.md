<a id="ロジック設計の仕様書から検証項目とテストシナリオを作成する手順"></a>

# Creating verification items and test scenarios from logic design specifications

[English](spec-to-verification-method.en.md) / [日本語](spec-to-verification-method.md)

This document generalizes [Extracting requirements from the PDF of IEEE 1800-2023 and verifying them with tests](requirements-to-tests-method.en.md) into a way to create test scenarios from logic design specifications (product specifications, IP specifications, register maps and protocol specifications). It builds on what was learned by using the original procedure on the test suite of the standard: extracting every requirement, matching, new tests, independent review and measurement. It has not yet been applied to a semiconductor specification.

In scope and out of scope:

- **In scope**: verification of logic functions. This includes pre-silicon RTL verification and the part of post-silicon verification that checks functions.
- **Out of scope**: setup/hold analysis with STA, evaluation of AC/DC characteristics, quantitative evaluation of voltage and power, and production tests on ATE. ATPG patterns generated from a netlist and a fault model are also out of scope.

<a id="1-原則"></a>

## 1. Principles

- **Decide the expected value from the specification first.** Do not copy the output of the RTL or a simulator into the expected value. The expected value comes from a reference model built from the specification or is derived directly from the specification.
- **Write requirements in an observable form.** For every requirement, decide the observation point that shows whether it is met: a port, a register, an interrupt, a transaction or an assertion on an internal signal.
- **Use as evidence only checks whose result changes with a wrong implementation.** If a check cannot answer specifically "if this behavior were implemented wrongly, which observation would change, and how?", it is not evidence for the requirement.
- **Separate authors from reviewers.** A reviewer other than the author checks the mapping between test scenarios and requirements for counterexamples in the specification and for oversights. Only mappings that pass go into the ledger. Reject anything uncertain.
- **Tie evidence to versions and execution conditions.** A recorded pass is valid only when the versions of the RTL, testbench and reference model, the configuration and parameters, the test inputs, the tool versions and options, and the seed all correspond.
- **Do not reproduce the text of the specification.** In the ledger and the tests, write requirements in your own words and cite the version and paragraph of the specification. If the specification is confidential, first decide in which environment and for which parts AI may be used.
- **Prefer correct totals to preserving a number.** Withdraw a mapping that turns out to be wrong and record the reason.

<a id="2-元の手順との対応"></a>

## 2. Correspondence with the original procedure

|Original procedure (IEEE 1800-2023)|Generalized procedure|
| --- | --- |
|PDF and source blocks of the standard|Version of the specification and paragraph IDs (including figures, timing diagrams and register tables)|
|Requirement ledger (`behaviors.json`)|Requirement ledger (JSON, YAML or a requirements-management tool)|
|`kind`: positive test, standard-violation test or boundary|Function, abnormal input, boundary, reset and initialization, configuration, timing, performance|
|Clause citations in the test's `:lrm:`|Requirement IDs attached to tests, checkers and coverage items|
|Expected output file and output comparison|Pass/fail judgment by scoreboards based on a reference model, checkers and assertions|
|Record of test conditions and observations|Functional coverage collected by monitors. It records that a condition was reached and is linked to the pass/fail judgment|
|Checks with Icarus 13.0 and Verilator 5.052 (5.054 for tests added while the pin moves) (`:oracle:`)|Cross-checks between a reference model, several simulators, formal verification and an FPGA prototype|
|Generated tests for header constants and reserved words|Generated tests from register maps, opcode tables, pin-multiplexing tables, and error-code tables|
|Deferred interpretation|Issue record for an ambiguity or contradiction in the specification. The author can be asked|
|Hashes of the inputs and the runner|Test inputs, commit of the RTL, tool versions and seed|
|Provisional requirement coverage (test design) and verified-execution rate|Requirement coverage (mapping rate and pass rate), weighted by importance|

<a id="3-全体の流れ"></a>

## 3. Overall flow

```text
Specification ─> A. Ingestion (edition, paragraph IDs, hashes)
                      │
                      v
                    B. Requirement extraction (smallest units with observation points) ──> C. Ambiguity issues ──> Specification author
                      │
                      ├─> D. Matching against existing verification assets ──┐
                      └─> E. Creating test scenarios ────────────────────────┴─> F. Independent review ─> G. Integration, regression, and measurement
```

<a id="4-準備"></a>

## 4. Preparation

<a id="41-入力物"></a>

### 4.1 Inputs

|Input|Handling|
| --- | --- |
|Product and IP specifications|Pin the version and the revision history. Give each paragraph a stable ID|
|Register map|Prefer machine-readable originals (IP-XACT, SystemRDL, spreadsheets). Less prone to misreading than PDF tables|
|Protocol specifications (standard or internal)|Pin the version. Distinguish compliance requirements from optional features|
|Timing diagrams and state transition diagrams|Give each figure an ID and link it to its main points written as text|
|Errata and records of design decisions|Treat them as sources, like the specification|
|RTL, testbenches, and existing tests, assertions and coverage|These are what requirements are matched with. Pin the commit|

<a id="42-ツール"></a>

### 4.2 Tools

- At least two independent sources of confirmation, such as a reference model (C, Python or SystemC), several simulators and formal verification tools.
- A mechanism that checks the requirement ledger and the proposed mappings. Like the [matching kit](../tools/matching_kit/README.md) of the original procedure, it checks mechanically that requirement IDs, observation points and evidence exist.
- A mechanism that saves regression results together with the commit of the RTL, the hash of the test inputs, the tool versions and the seed.

<a id="43-要求台帳の形式"></a>

### 4.3 Requirement-ledger format

Each requirement is one row and has at least the following items (Appendix A has examples).

|Item|Content|
| --- | --- |
| `id` |Stable ID. It does not change when the version of the specification changes, as long as the meaning is the same|
| `source` |Name, version, section and paragraph of the specification (figure or table ID)|
| `kind` |Function, abnormal input, boundary, reset and initialization, configuration, timing or performance|
| `priority` |Importance and safety level (such as ASIL)|
| `behavior` / `acceptance` |The requirement and its observable acceptance criteria|
| `observation_point` |What is observed, and where|
| `configuration` |The configuration, parameters and product variants that the requirement assumes|
| `issue` |Unresolved ambiguity (while there is one, no mapping may be approved)|
| `checks` |Mapped verification assets and evidence (empty means unmapped)|

<a id="5-段階a仕様の取り込み"></a>

## 5. Stage A: Specification import

1. Pin the version of the specification and record the hash of the file.
2. Give sections, paragraphs, figures and tables stable IDs, and record the hash of each paragraph. Do not put the text itself into the ledger.
3. Classify every paragraph as a requirement, an explanation, an example, a reference or a heading. For a requirement paragraph, record which requirement rows it corresponds to, and let those rows point back to the paragraph. This two-way link makes it possible to detect unclassified paragraphs and missing links mechanically. Requirements missed when a paragraph is split, and wrong classifications, need a separate review.
4. When the specification is revised, recheck the paragraphs whose hash changed and the effect on the requirements, figures and verification assets that refer to them. Include paragraphs whose meaning changes because something they refer to changed.

Notes for each type of specification:

- **Register maps**: make each field (offset, width, reset value, access type, handling of reserved bits) one requirement row. Extract the fields from a machine-readable original and record differences from the PDF as issues.
- **Protocol specifications**: treat transaction types, handshake rules, ordering rules, error responses and timeouts separately. Distinguish "may" (an optional feature) from "shall".
- **Internal IP specifications**: separate descriptions of the microarchitecture (how it is implemented) from requirements on behavior that can be observed from outside. Leave the former out of verification, or handle it separately with internal assertions.

<a id="6-段階b要求の抽出"></a>

## 6. Stage B: Requirement extraction

<a id="61-単位"></a>

### 6.1 Unit of a requirement

One row is one condition or one observation. Split a sentence that states several conditions.

<a id="62-書き方の規則"></a>

### 6.2 Writing rules

These rules generalize what was learned when the ledger of the original procedure was reviewed.

- **Write in an observable form.** For example, write "writes to reserved bits are ignored" as "from the same initial state and with the same values written to the other fields, compare writing 0 and writing 1 to the reserved bit, and confirm that the observations of the other fields and of the external behavior do not differ". Check the value read from a reserved bit separately, and make it an expected value only where the specification defines it.
- **Do not mix normal and abnormal cases in one row.** Split "X is accepted and Y gives an error response" into two rows.
- **State the freedom that the specification allows**, such as the range of the latency, the freedom in the order of responses and the arbitration method. Expect a single value only where the specification decides it.
- **Fix assumptions about configuration and implementation in the acceptance criteria.** Examples: "in a configuration with a FIFO depth of N", "when an upper limit of the burst length is set".
- **Separate rules of use (obligations of the software or the system) from the behavior of the device.** For example, "software must not write until initialization completes" is not a requirement on the device.
- **Do not add rows that repeat the meaning of an existing requirement.** If the same requirement appears in several sections, keep one row with several sources.
- **Do not forget the requirements for initialization and for the time just after reset**: reset values, outputs during reset and the first behavior after reset is released.

<a id="7-段階c曖昧さの管理"></a>

## 7. Stage C: Managing ambiguity

- Write an issue record for descriptions that contradict each other, for undefined cases and for differences between a figure and the text, and add `issue` to the requirement rows concerned. Do not map verification assets to such a row until the issue is resolved.
- Base a resolution on one of the following.
  - An answer from the author of the specification
  - A record of a design decision
  - Decisive grounds inside the specification (such as a machine-readable register definition, a syntax definition or a table)
- Do not treat an issue as resolved when its grounds are only a guess.
- After a resolution, rewrite the requirement with the adopted interpretation and record the grounds. Also track whether the specification was revised or an erratum was issued.
- For an internal specification the author can be asked, so issues are resolved faster and more reliably than in the original procedure, whose standard has no official list of errata. The issue records also serve as a measure of the quality of the specification.

<a id="8-段階d既存の検証資産との照合"></a>

## 8. Stage D: Matching with existing verification assets

<a id="81-照合の対象"></a>

### 8.1 What to match

Map existing tests, checkers (scoreboards), assertions, functional coverage items and properties of formal verification to the requirements.

<a id="82-基準"></a>

### 8.2 Criteria

1. Read the `behavior` and `acceptance` of the requirement and the paragraphs, figures and tables of the specification that it cites.
2. Read the verification asset itself: the stimulus of the test, what the checker compares, the expression of the assertion and the definition of the coverage.
3. Register a mapping only in the following case.
   - There is a stimulus that produces every condition of the requirement, and an observation that confirms that the conditions were reached.
   - A comparison or an assertion can detect a result that violates the requirement. Use functional coverage to confirm that a condition was reached, and map a checker for the judgment of the correct result.
4. Do not use the following as evidence.
   - A test name or a description alone
   - The mere fact that signals changed
   - Assertions that always hold, and assertions that end only in vacuous passes (for example, the antecedent of an implication never occurs)
   - A comparison whose inputs only ever make it true
   - A check that looks only at the number of objects and not at which objects they are
   - A comparison that depends on an order that the specification does not define
5. If one asset observes only some of the conditions, form an AND set when several assets together cover all of them. Otherwise defer the mapping and record the reason.
6. In the evidence, record as strings or identifiers where the stimulus is (the place in the test or sequence), where the reached condition is observed (the monitor or coverage item) and where the judgment is made (the comparison of the checker or the name of the assertion).

A hit in functional coverage records that a condition was observed. For a requirement to pass, its checker must also have been enabled, and the comparison of the response or the evaluation of the assertion must have completed. On this distinction, see also [Sections 4.8 and 4.11 of the Accellera UVM 1.2 User’s Guide](https://www.accellera.org/images/downloads/standards/uvm/uvm_users_guide_1.2.pdf).

<a id="83-実績からの目安"></a>

### 8.3 What to expect from past results

In the original procedure, matching with existing tests covered only about 6 to 15% of the unmapped requirements. The main reason is that no existing test stimulates the condition of the requirement in the first place. Plan to check the existing tests first and to fill what is missing with new test scenarios.

<a id="9-段階eテストシナリオの作成"></a>

## 9. Stage E: Creating test scenarios

<a id="91-方式の選び方"></a>

### 9.1 How to choose a method

|Content of the requirement|Method|
| --- | --- |
|Values enumerated in a table (reset values and access types of registers, opcodes, error codes, pin multiplexing)|Cover them with a generator (9.4)|
|Behavior in a specific procedure (initialization, a specific sequence, error recovery)|Directed test|
|Behavior with many combinations (data widths, bursts, concurrent transactions)|Constrained random tests, with functional coverage linked to requirement IDs|
|Properties that must always hold (handshake rules, mutual exclusion, no FIFO overflow)|Write them in SVA and check them in simulation or with formal verification|
|Responses to abnormal input (invalid address, protocol violation, writing a reserved value)|Directed test and a checker that confirms the response|
|Timing (number of cycles, timeouts)|Checkers and assertions with an allowed range|

<a id="92-参照モデル"></a>

### 9.2 Reference model

- Build it from the specification alone, without looking at the RTL. The author of the reference model and the author of the RTL are different.
- The reference model itself is also reviewed. Make it traceable to the paragraphs of the specification.
- Abstract requirements that need no cycle accuracy to the transaction level.
- Before counting agreement between several reference implementations or simulators as support, check that they do not share components (a front end, a library or a model they were generated from). If they do, their agreement on that part is not independent support. In the original procedure, two simulators added to the comparison used the same front end and made the same mistakes, for example in operator precedence.

<a id="93-チェッカーと期待値"></a>

### 9.3 Checkers and expected values

- Accept the freedom that the specification allows (latency, order).
- State how X (unknown values), the time during reset and differences between configurations are handled.
- Write the expected value first and confirm it in simulation. When there is a difference, first recheck the specification and the expected value. If the RTL is still wrong, record a bug. Never adjust the expected value to the output of the RTL.

<a id="94-表形式の仕様は生成器で作る"></a>

### 9.4 Specifications in tables are covered with a generator

This generalizes how the original procedure verified header constants and reserved words.

- Build the reference model of the generator from the tables of the specification (from the machine-readable original, if there is one). Check inside the generator that the tables agree with each other: for example, that the field widths add up to the register width, that offsets do not overlap, and that the additions of each version add up to the whole.
- For registers, cover the following.
  - Reset value
  - Writes and readback for each access type (RW, RO, WO, W1C, W1S, RC)
  - Handling of reserved bits
  - Response to an access to an undefined address
  - Byte enables
- Generate abnormal cases too (writes to fields that must not be written, addresses out of range). Decide the expected response (an error response, no effect or an interrupt) from the specification.
- The generator decides the judgment criteria of its output (expected values and the positions of error responses). Do not edit them by hand.

<a id="95-構成とバリアント"></a>

### 9.5 Configurations and variants

- Give each requirement its configuration assumptions, and run the regression for each configuration.
- Record a requirement that does not apply in some configuration as "out of scope for this configuration" instead of removing it from the denominator.

<a id="96-再現性"></a>

### 9.6 Reproducibility

Record with every result the versions of the RTL, testbench and reference model, the configuration and parameters, the test inputs, the tool versions and options, and the seed.

<a id="10-段階f独立レビュー"></a>

## 10. Stage F: Independent review

- **Judging a test**: the reviewer derives the expected value (the output of the reference model or the criteria of the checker) from the specification and compares it. The reviewer also checks that the stimulus meets the preconditions of the specification (an abnormal test contains only the intended violation), that the behavior is deterministic and that the assumed configuration is right. A test whose expected value cannot be derived from the specification is defective.
- **Judging a mapping**: accept it only if the stimulus produces every condition of the requirement and the judgment distinguishes a wrong implementation. Reject it when in doubt.
- **Fault injection (mutation)**: make one operator, constant or condition of the RTL wrong at a time, and check that a checker or an assertion detects it. A mutation that is not detected shows either a weakness of the test scenario or a difference that cannot be observed (an equivalent mutation).
- **Large numbers of mechanical proposals**: these may be judged together, based on a comparison with values extracted independently (for example, the machine-readable original of a register map and the table of the PDF read by another method).
- **Looking for the same defect elsewhere**: when a reviewer finds a certain kind of defect, all accepted work is inspected for it. In the original procedure, three tests were defective because of a mistake in a declaration. The inspection that followed found the same mistake in one accepted test and seven existing tests.

In the original procedure, independent review found 30 of 624 new tests defective (about 5%) and rejected 166 of 2,215 proposed mappings (about 7%). Only four of the defects were a wrong expected value. Most were expected values that included something the specification does not define, stimuli that did not meet the preconditions of the specification, wrong positions for detecting a violation, or wrong metadata. Have reviewers check these points as well, not only recalculate the expected values.

This checklist generalizes the holes that were actually found while verifying with the original procedure.

|Hole|Countermeasures|
| --- | --- |
|A comparison that drops part of the type or width (truncation, overlooked signedness) hides an error|Compare the full width and detect values out of range|
|Only one side of a condition is stimulated (only true, only increasing, only one direction)|Add the contrasting case|
|Only the number is compared, not which elements they are|Match the identifiers and values of the objects|
|An undefined name or value is treated as a default, and the check passes without checking anything|Also check that it is defined|
|The check depends on something the standard or specification does not define (order, implementation-dependent widths, naming)|Judge with an allowed range, or do not observe it|
|A test that detects a violation does not check that the position or reason of the diagnostic fits the violation (a rejection for another reason also passes)|Match the position and reason of the diagnostic, and do not count a rejection for another reason as evidence|
|A test with a deliberate violation contains another, unintended violation|Use one violation, and check that the input without it meets the preconditions of the specification|
|A note attached to the test (a comment or a marker) itself violates the specification|Check in the specification where notes may be placed|
|An implicit default of the language or the specification (kind of declaration, reset value, handling of reserved fields) makes the stimulus itself illegal|Write it explicitly instead of relying on the default|
|The metadata (dependence on 4-state values, nondeterminism, target configuration) differs from the facts, so the wrong environment or judgment method is chosen|Check the metadata mechanically against the facts|
|An assertion ends only in vacuous passes|Confirm that the antecedent occurred and that the consequent was evaluated and judged|
|The check relies on undefined or implementation-dependent behavior|Do not register the mapping|
|The structure (unions, guards, overlapping registers) is not observed|Add a check that observes the structure itself|

<a id="11-段階g統合回帰計測"></a>

## 11. Stage G: Integration, regression and measurement

1. Remove defective tests and tests without a verdict.
2. Merge the accepted mappings into the ledger. The merge is tied to the test inputs and the commit of the RTL at that time.
3. Run the regression and save the results for each version. Do not combine the results of a partial run with those of a full run. An AND set passes only if all tests of the group pass in the same run. Limit the resources (memory and time) of each test in the regression, because a test with a violation can make a verification tool run away and stop the whole regression. In the original procedure, one test with code that violates the standard sent a simulator into endless recursion. It used up the 16 GB of memory of the machine and stopped that night's regression.
4. Measure and report.

|Metric|Meaning|
| --- | --- |
|Requirement mapping rate|Share of the requirements with a mapped verification asset (test design stage)|
|Requirement pass rate|Share of the requirements with passing evidence for the matching version (test execution stage)|
|Breakdown by importance|Mapping and pass rates for each safety level and importance|
|Unresolved issues|Number of ambiguities and days until they are resolved|
|Detection rate of fault injection|Share of the mutations that were detected (without equivalent mutations)|

- If every requirement has the same weight, the many rows generated mechanically from tables (such as register fields) move the value a lot. Always add either a value weighted by importance or a breakdown by kind.
- Requirement coverage complements code coverage and functional coverage; it does not replace them. Consider all three together for sign-off.
- Make it possible to output the two-way traceability table between requirements and verification, which functional safety and avionics standards demand, directly from the ledger.

<a id="12-並列化とaiの使い方"></a>

## 12. Parallelization and the use of AI

In the original procedure, AI agents were divided into authors and reviewers and worked in parallel on separate ranges.

- Divide the requirements into ranges in the order of the sections of the specification, without splitting a section (a few hundred requirements each).
- For each range, pair an author (matching and writing tests) with a reviewer. The reviewer does not take the author's explanation on trust but reads the specification and the assets.
- Keep the proposed mappings, the verdicts and the list of new tests in append-only files. The work can then be stopped and resumed.
- Tokens used in the original procedure: about 500,000 to 650,000 for one pair of author and reviewer, and about 150,000 to 400,000 for one reviewer. A round with verification only over 13 ranges used about 5.6 million (about 430,000 per range). Parallel work uses them up in a short time, so start with a small number of ranges.
- For a confidential specification, first confirm in which environment AI may be used (inside the company, and how data is stored or used for training).

<a id="13-導入の進め方"></a>

## 13. How to introduce the method

1. **Pilot**: carry out the whole procedure on one IP, for example a small one with a register block and one bus interface. Proceed from the extraction of requirements to matching with existing assets, generated tests, independent review and measurement.
2. **Evaluation**: check the following points.
   - Requirements missed in the extraction (did the classification of paragraphs detect them?)
   - Acceptance rate of the matching
   - Number of bugs and specification issues found by new tests
   - Detection rate of fault injection
   - Effort of people and AI
3. **Rollout**: make the ledger format, the checklists and the generators common, and extend them to other IPs.
4. **Feedback to the specification**: use the issue records and the list of requirements that cannot be observed to improve how specifications are written.

<a id="14-限界"></a>

## 14. Limits

- Electrical characteristics, quantitative evaluation of operating frequency and power, and analog circuits are out of scope. Latencies and timeouts in cycles that a functional specification defines are in scope.
- For a design with a large state space, formal verification may not finish because of state explosion. Complement it with constrained random tests and coverage.
- If the reference model itself is wrong, an identical error in the RTL is missed. The reference model needs an independent review and traceability to the specification.
- A review by an AI is not approval by a person. State who reviewed what, and how, in the ledger and the reports.
- A mapping rate of 100% does not prove that all behavior of the specification is covered. Evaluate the coverage of combinations separately with functional coverage and formal verification.

<a id="付録a記録の例"></a>

## Appendix A: Examples of records

A requirement row (YAML):

```yaml
id: UART-REG-LCR-WLS-RESET
source: {spec: UART IP Spec, version: "2.3", section: "5.4.2", paragraph: "P0412"}
kind: reset
priority: medium
behavior: After reset, LCR.WLS (word length select) reads 2'b11 (8 data bits).
acceptance: Immediately after reset deassertion, a read of LCR returns WLS = 2'b11 and every other LCR field at its reset value.
observation_point: APB read data of LCR
configuration: all
checks: []
```

A proposed mapping (JSON, in the same form as `propose.py add` in the original procedure):

```json
{"requirement_id": "UART-REG-LCR-WLS-RESET",
 "test": "tb/tests/reg_reset_values_test.sv",
 "observation": "Read LCR right after reset is released and compare WLS=2'b11 and the reset values of the other fields in the scoreboard.",
 "rationale": "An implementation with a WLS reset value of 2'b00 fails the comparison and reports REG_RESET_MISMATCH.",
 "evidence": [{"file": "tb/tests/reg_reset_values_test.sv", "contains": "read_reg(LCR, data);"},
              {"file": "tb/env/reg_scoreboard.sv", "contains": "REG_RESET_MISMATCH"}]}
```

<a id="付録b元の手順で使ったツールとの対応"></a>

## Appendix B: Correspondence with the tools used in the original procedure

|Original tool|Role in the generalized procedure|
| --- | --- |
| `tools/requirement_source.py` |Reads paragraphs of the specification with their IDs and hashes|
| `coverage/requirement-audit.json` |Classification of all paragraphs and their two-way links with the requirements|
| `tools/matching_kit/propose.py` |Accepts proposed mappings and checks them at once (cited requirement IDs, observation points, whether the evidence exists, existing holds)|
| `tools/matching_kit/merge.py` |Merges only the accepted mappings into the ledger|
| `tools/matching_kit/runsim.py` |Runs a test on several sources of confirmation (simulators, reference model) and shows whether they match|
| `generators/` |Tests generated from specifications in table form|
| `tools/behavior_coverage.py` |Checks of the ledger, measurement, baseline (to detect regressions) and history|
| `tools/review_sample.py` |A person checks a random sample of each stratum of the expected values that an AI checked. This gives an upper bound on the error rate of each stratum|
| `tools/interpretation_splits.py` |Ledger of the items where the specification can be read in two ways and the expected value follows one of them (linked to the issue records)|
| `tools/sv2023_features.py` |Ledger of the features added by a revision of the specification and of the tests that use them|
| `tools/metamorphic.py` |Compares the output before and after a change that keeps the meaning, to find defects of a verification tool or hidden dependencies of a test without relying on expected values|
