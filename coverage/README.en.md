<a id="規格要求のカバレッジを管理する"></a>

# Managing coverage of the standard's requirements

[English](README.en.md) / [日本語](README.md)

The [summary](../docs/behavior-coverage-summary.en.md#remaining-work) and [detailed report](../docs/behavior-coverage.en.md) count requirements linked to reviewed test observations. Test design covers **12,327 of 12,332 requirements (99.96%)**. Both design and execution percentages are provisional and include pending interpretations in the denominator.

Five requirements depend on two open questions. Once each interpretation is settled, review the observations and verdict rules against it before approving the mappings.

- **One requirement in §33.3.1.1** concerns the last definition and a warning for same-named cells in one library. Its interaction with the prohibition on duplicate definitions in §3.13 a) remains unresolved. The [replacement test for #144](../docs/portable-fixtures-20261216.en.md#bindings) checks the binding of differently named cells.
- **Four requirements in §37.9** cover two forward traversals from a program to interfaces and interface arrays and two reverse traversals using `vpiInstance`. [The open question](../docs/vpi-program-interface-port-interpretation.en.md#program-interface-port-ownership) is how the diagram applies to objects instantiated elsewhere and connected through ports.

Source review and requirement extraction covered all 1,740 headings in IEEE 1800-2023 clauses 1–41 and Annexes A–Q. The denominator of 12,298 requirements was approved on 2026-10-28. With the owner's approval, 34 rows were each split in two on 2026-11-14 and 2026-11-15, bringing the total to 12,332. The [extraction results](../docs/requirement-extraction.en.md) and [denominator review](../docs/denominator-review-20261028.en.md) document the rationale. Approval relied on AI review. Independent human review remains pending. The initial 105 entries were a starting sample. Individual tests may still have observations that have not been mapped.

See [Coverage gap survey](../docs/coverage-gap-recommendations-20261029.en.md) for the additions to requirement mappings and remaining work as of 2026-10-29, the [history](../docs/history.md) for later additions, and [Comparison list](../docs/test-requirement-matching.en.md) for the matching status by chapter. The AI triage of the requirements without tests by whether one run can observe them is in [Triage of the requirements without tests (2026-11-20)](../docs/unmapped-requirements-20261120.en.md).

Combination boundaries for Issue #21 are tracked in the [Regression incorporation report](../docs/p1-combination-regressions-20261030.en.md) and `combination-gaps.json`. Link each candidate ID to existing or new tests, its basis in the standard, observation points, and input fingerprints; save each run's results in `combination-results/`. `combination-qualification/` contains evidence of the build version and fault injection into the checker. Registration in this ledger neither approves a requirement mapping nor adds to requirement coverage. `python3 tools/combination_gaps.py --check` checks consistency between the ledger and generated report; it does not reclassify unsupported cases or mismatches as passes.

<a id="機能間クロスの計画と証跡"></a>

## Plans and evidence for feature interactions

Feature interactions are tracked separately from requirement coverage in the following files. See the [Saved-run summary](../docs/interaction-verification.en.md#保存実行の概要) for the versions covered and remaining work.

- `interaction-summary/` (`plan.json` and one `runs-<simulator>.json` per simulator) and [Interaction verification report](../docs/interaction-coverage.en.md): the registered models' factors, constraints, target combinations, and required cases, together with the extent to which each run covers them.
- `interaction-results/`: results saved by the runner. Check hashes for inputs, expected values, and the runner, along with timestamps and simulator versions. Do not combine partial successes from different runs.
- `interaction-qualification/`: auxiliary evidence for selecting verification sources, minimal examples, independent recalculation, fault injection, and builds. Do not import this JSON as evidence of a successful regression run or add it to the test count.

```sh
python3 tools/interaction_coverage.py --check
python3 tools/interaction_coverage.py --list-tests --model membership_container
python3 tools/interaction_coverage.py --model membership_container \
  --results coverage/interaction-results/cross27-kirimasim-latest.json --require-pass
```

`--check` checks consistency among the plan, generated artifacts, and aggregates. The final `--require-pass` checks that the target combinations and required cases passed in the specified saved run. The record in this example predates a runner change, so every case is stale evidence and the command returns a nonzero exit status. Neither command starts a simulator. Follow the [Introduction and update procedure](../docs/interaction-verification-method.en.md) to rerun tests and save new evidence. A record made after checking the latest commit at save time does not automatically track subsequent upstream updates.

<a id="mainの集計とnightlyの集計"></a>

## Totals for main and for Nightly

On `main`, the [summary](../docs/behavior-coverage-summary.en.md#verified-execution-rate-by-simulator) lists the runs used from `coverage/results/`. Each result must match both the current runner and its test inputs. Earlier records remain available for comparison. A change to a runner can lower the reported execution coverage until the affected cases have been rerun. Formal checks use saved SymbiYosys results.

Both current and historical totals exclude results whose provenance cannot be verified. A requirement without another qualifying pass returns to unconfirmed status. Removing a run leaves test expectations and requirement mappings intact.

Nightly runs use each simulator's development version. The `publish` step uses only that run's results to write `behavior-coverage-summary.md` and the related JSON and history files at the root of the `results` branch. Nightly's `Match` ratio measures agreement with expected test output. It is separate from requirement coverage (test design) and the verified-execution rate for the requirement ledger. Check the target commit, simulator version, and execution scope before comparing results.

Nightly is scheduled to start daily at 04:23 JST. Results are published after all jobs finish, and report timestamps use UTC. See [how to convert the times to JST and check for updates](../docs/nightly-results.en.md).

<a id="計測の意味"></a>

## What the measures mean

![An example. Requirement coverage counts requirements: of 100 registered, 60 have a reviewed test and 40 have passing evidence. The Nightly match rate counts tests: 8 of 10 match, so it is 80 percent.](../docs/diagrams/coverage-measures.en.svg)

A runtime-error test must identify the operation and its observable error. For simulator diagnostics, record the expected output and the exact diagnostic pattern. For VPI, cite the fixture's `vpi_chk_error` level check and the corresponding expected output. When a property query permits a correct answer without side effects, also cite the decision that accepts either result. A reviewed, pinned simulator version remains required for witnesses that reject an illegal design. A requirement with both an output behavior and a rejection can use an all-members group. That group must contain a rejection or runtime diagnostic witness as well as its output witnesses.

[Numerator/denominator examples](../docs/faq.en.md#q16-how-do-design-and-execution-coverage-differ) distinguish mapped requirements, mere execution and admissible passes. For collective requirements, check [why all member tests must pass in one run](../docs/faq.en.md#q19-can-partial-successes-from-different-simulators-satisfy-an-and-group).

- Provisional values based on the requirement ledger for the entire standard: only after all materials have been reviewed, use all registered rows as the denominator and display the design-mapped and execution-verified row ratios separately. Include pending interpretations, unmapped requirements, and unimplemented behavior in the denominator. Because occurrences of requirement text, conditions, and initial observation cases overlap, do not treat this as the proportion of semantically unique requirements.
- Finalized values for the whole standard: do not publish finalized ratios until source review is complete, pending interpretations and duplicate requirement units have been resolved, and `denominator_review` in `behaviors.json` has been approved with supporting rationale. Review also covers parent headings' introductory text, figures and tables, syntax constraints, exceptions, errors, and references to other clauses. Tool dependencies, unimplemented behavior, and expected values based solely on the standard do not justify exclusion or a pass.
- Requirement coverage of registered behaviors (test design): behaviors with test mappings whose observation points have been reviewed ÷ registered behaviors. Do not infer a mapping from a test's name, description, or `:lrm:` citation alone.
- Verified-execution rate: behaviors with recorded passes for the current inputs/runner ÷ registered behaviors. Display per-environment values separately from the union across environments. The union is not a single tool's conformance rate.
- Material-review rate: clauses with all source blocks classified and mapped to requirements ÷ target clauses. Also extract and record requirements whose interpretations remain pending. Both normative and informative parts are currently 100%.
- Ratio without pending interpretations: normative clauses marked `complete` / `no_behavior` ÷ normative clauses. Even after all source materials have been reviewed, clauses with pending interpretations remain `in_progress`. This ratio and the material-review rate are separate from the tests' behavioral coverage.

Requirement coverage (test design) of 100% means that every item in the requirement ledger has a reviewed test mapping. A verified-execution rate of 100% additionally requires acceptable pass evidence for every item. A material-review rate of 100% means source checking and classification are complete; it does not imply test mappings or successful execution. None of these metrics proves that every combination of values, widths, and programs from an unbounded space has been tested. Register positive cases, boundaries, errors, conditional branches, and exceptions separately.

<a id="台帳と証跡"></a>

## The ledger and the evidence

- `standard-sections.json`: each heading's number, title, physical PDF page number (starting at 1), normative/informative designation, and investigation status. Status progresses from `unreviewed` → `in_progress` → `complete`. Use `complete` only after decomposing every requirement in that heading's own text. If the text defines no behavior, record the reason and date and use `no_behavior`. Keep informative annexes in the ledger, but exclude them from the normative-requirement denominator.
- `behaviors.json`: stable ID, supporting clauses, specific behavior, condition kind, pass criteria, rationale, mapped tests, observation points for stimuli and expected values, reviewer, date, and input SHA-256. 1 entry represents an observation unit for an individual requirement or condition. Assign separate IDs to multiple requirements observed by the same test. `checks: []` denotes requirements whose mappings have not been verified; existing tests may already contain the relevant cases. Before adding new tests, compare existing tests' stimuli and expected results and register their mappings. The "Aggregation Status of Existing Tests" section in the summary shows the numbers of tests with and without registered mappings. A test with a registered mapping has been verified to cover at least one requirement; this count does not measure reviews of entire tests or the suite's coverage rate. For requirements covered jointly by multiple tests, register the group ID, all members, the conditions jointly satisfied, reviewer, and date in `check_groups`. If groups are specified, every check must belong to one. Checks within a group use AND; groups use OR.
- `requirement-source-index.json`: the span of each section's own text across all 1,740 sections, and the position and SHA-256 of all 15,846 blocks. Keep parent sections' own text separate from child sections, and preserve text and footnotes across page boundaries. Also record the PDF and extracted-text hashes. The standard text itself is not included.
- `requirement-audit.json`: for every source block in each reviewed section, record its classification as a requirement mapping, heading, explanation, example, or reference, with a reason. Also record how figures and tables were checked and the scope of those checks. Cross-check these records in both directions against `source_spans` in `behaviors.json`. Sections with unresolved interpretations remain `in_progress`.
- `behavior-baseline.json`: baselines for the heading set, normative designations, standard sources, requirement IDs and pass criteria, mapped IDs, headings with finalized interpretations, and headings with verified sources. CI detects deletions, removed mappings, relaxed requirements, reopened investigations, and reduced scope. The baseline also fixes the definition of composite evidence and the input hash, detecting changes that remove a group and substitute partial success.
- Tests can specify expected output in `:expected_stdout:` (shared) and `:expected_stdout_<simulator>:` (`icarus`, `verilator`, `kirimasim`, `lyra`). Simulator-specific fields take priority; the shared `:expected_stdout:` applies to the remaining simulators. Both forms can refer to `@<file>`. The input SHA-256 includes every expected-output file referenced by the test, not just the file selected for that run. Changing even a simulator-specific file therefore makes previous results stale, and those results no longer count toward verified execution of the requirement. Add simulator-specific expected values only when the difference follows from the standard. Record both outputs and verify that neither conflicts with the standard.
- `test-matching/` (`index.json` and one `tests-<group>.json` per test directory): comparison ledger recording every existing test's input hash, cited clauses, registered ID mappings, unapproved candidates, pending interpretations, differences between positive/standard-violation test categories, and citations to parent clauses. [Comparison status](../docs/test-requirement-matching.en.md) displays registered/unregistered test counts by chapter. Enumerating all candidates does not complete mappings based on verification content, and candidates alone do not increase behavioral coverage.
- `human-review.json`: the verdicts of [the human review of a sample of tests](../docs/review-sample.en.md). `tools/review_sample.py record` takes the test, stratum, input digest, verdict, basis clauses, reviewer and date from a review sheet a person filled in. A verdict whose test changed is stale and left out of the counts. It changes no `:spec_check:` field and is not used for behavior coverage.
- `sv2023-features.json`: the ledger of the features added by 1800-2023. For each feature it has the clauses, the requirement rows, the illegal forms the standard defines, and the tests whose code was read and found to exercise it (and whether each is an illegal design). `tools/sv2023_features.py` checks it and writes [the report](../docs/sv2023-features.en.md).
- `interpretation-splits.json`: the ledger of tests whose expectation follows one of two readings of the standard, and of tests that rely on something the standard leaves undefined. Each entry has the test, the clauses, the two readings in English and Japanese, the reading the expectation follows, the review document and anchor where it was recorded, and the status. `tools/interpretation_splits.py` checks it and writes [the report](../docs/interpretation-splits.en.md). It changes no test or expectation and no denominator.
- `test-matching-reviews.json`: reviewed scope, requirement ID, reason, stimulus/expected-value rationale, owner, date, and input hash for mappings on hold. Distinguish partial observation, expected-value/diagnostic problems, citation clarification, and reorganization of composite requirements. `requirement_matching.py` imports these into the comparison ledger and rejects stale inputs or nonexistent supporting evidence. This decision record neither approves a mapping nor completes review of the whole file, and is not used in the behavioral-coverage numerator.
- `results/icarus.json` and `results/verilator.json`: measured results for all 3,912 tests in the suite at that time. Each runner's `--json` output records comparisons with expected values, verification that inputs match before and after execution, the runner hash, execution timestamp, simulator version, and settings. `results/citation-refinement-*.json` contains reruns of the 7 tests whose citation metadata changed. Retain full-suite results as a separate run; do not overwrite them with partial runs or merge partial results into them. Treat results with pre-update input hashes as stale evidence, and accept composite evidence only when all required tests pass in the same run.
- `results/expression-gaps-20261023-*.json`: execution results for 11 tests added after the expression review. Save runs of Icarus 13.0 and Verilator 5.052 with seeds 1/73 as separate executions. Keep all previous 3,912 results, and do not treat partial executions as full executions.
- `results/associative-matching-20261023-*.json`: reruns of 7 tests with corrected associative-array citations and 40 tests covering set members and related features. Verilator 5.052 recorded 37 pass and 3 known results; Icarus 13.0 recorded 40 known results. Known results do not count as successful execution. [Match results](../docs/existing-test-matching-associative-arrays-20261023.en.md) records the mapped scope and gaps in set-level evidence.
- `results/associative-gaps-20261023-*.json`: execution results for 15 tests added after the associative-array review. The subsequently changed wildcard/count tests, 1 each, were saved as separate runs in `associative-wildcard-refinement-20261023-*.json` and `associative-count-refinement-20261023-*.json`. In the saved runs, Verilator 5.052 has 8 passes and 7 known results for seeds 1/73; Icarus 13.0 has 15 known results. See [Additional content and remaining items](../docs/associative-gap-tests-20261023.en.md).
- `results/header-vpi-tests-20261023-*.json`: execution results for 24 C-header tests covering Annex I/K/L/M and 24 VPI tests from Chapter 37. Icarus 13.0 (v13_0-dirty) recorded 1 pass and 47 known results; Verilator 5.052 recorded 17 pass and 31 known results for both seeds 1/73. See [Additional content and comparison results](../docs/header-vpi-tests-and-matching-20261023.en.md).
- `results/keyword-tests-20261024-*.json`: execution results for 496 standard-violation tests of reserved words generated by `generators/keywords.py`. Icarus 13.0 recorded 496 pass results; Verilator 5.052 recorded 493 pass and 3 known results for both seeds 1/73. See [Content and correspondence](../docs/keyword-tests-20261024.en.md).
- `results/gap-tests-20261024-*.json`: execution results for 594 independently verified new tests written for requirements with no mapped tests. Icarus 13.0 recorded 239 pass and 355 known results; Verilator 5.052 recorded 203 pass and 391 known results for both seeds 1/73. After incorporation, 3 tests were corrected (1 port-declaration test and 2 tests with `:lrm:` citation changes). Their reruns were saved separately in `gap-refinement-20261024-*.json` (3 known results in each run). See [Additional content and comparison results](../docs/gap-tests-20261024.en.md).
- `results/gap-tests-2-20261024-*.json`: execution results for 933 new tests independently verified in round 2 of the same work, and 4 existing tests in `tests/ch22` whose input hashes changed. Icarus 13.0 recorded 529 pass and 408 known results; Verilator 5.052 recorded 504 pass and 433 known results for both seeds 1/73. See [Additional content and comparison results](../docs/gap-tests-2-20261024.en.md).
- `results/gap4-20261025-*.json`: execution results for 256 tests incorporated after independent verification of 4 previously deferred matching ranges: p01, p05, p07, and p12. Icarus 13.0 recorded 132 pass and 124 known results; Verilator 5.052 recorded 129 pass and 127 known results for both seeds 1/73.
- `results/gap5-20261026-*.json`: execution results for 188 tests incorporated after verifying p09, p10, p13, and p15 in round 2 of the same matching work. Icarus 13.0 recorded 62 pass and 126 known results; Verilator 5.052 recorded 49 pass and 139 known results for both seeds 1/73.
- `results/ch22-rehash-20261026-*.json` and `results/p10-refinement-20261026-*.json`: reruns of 10 existing tests whose input hashes changed after restoring the ch22 include fixture, and 1 test with background clauses removed from `:lrm:`.
- `results/gap6-20261026-*.json`: execution results for 176 tests incorporated after verification of a01–a05, g05, g08, g09, h01, and h02 in wave4. Icarus 13.0 has 49 passes and 127 known results; Verilator 5.052 has 82 passes and 94 known results for seeds 1/73.
- `results/ch37-depth-20261026-*.json`: rerun after adding a citation to an existing VPI test, making it the 2nd test for 37.4.2 used to check depth.
- `results/gap7-20261026-*.json`: execution results for 18 tests written for requirements concerning K.2 headers (31), I.3 DPI (55), and N.2 distribution (7). Icarus 13.0 recorded 3 pass and 15 known results; Verilator 5.052 recorded 14 pass and 4 known results for both seeds 1/73.
- `results/gap8-20261026-*.json`: execution results for 30 tests written for 42 assertion-control requirements in 20.11, 20 coverage requirements in Chapter 40, 29 checker requirements in Chapter 17, and 8 compatibility requirements in 36.12.1. All are `:oracle: spec`; Icarus 13.0 has 0 pass and 30 known, while Verilator 5.052 has 4 pass and 26 known for both seeds 1/73.
- `results/gap9-20261026-*.json`: execution results for 93 tests written to cover the syntax requirements of Annex A and independently verified. Icarus 13.0 has 17 passes and 76 known results; Verilator 5.052 has 44 passes and 49 known results for seeds 1/73.
- `results/ch5-rehash-20261026-*.json` and `results/ch19-depth-20261026-*.json`: rerun after include-directory input changes and removal of background clauses for depth checking.
- `results/audit-full-20261026-icarus13.json` and `results/audit-spec-20261026-verilator-*.json`: results of running all 6799 tests with Icarus and the 1645 spec-only tests with Verilator (seeds 1/73).
- `results/quality-20261027-verilator-*.json`: Verilator reruns of 68 linked tests left unexecuted in the quality audit (seeds 1/73).
- `results/quality-vpi-20261027-verilator-*.json`: reruns of 2 VPI header tests corrected to include both headers.
- `results/refresh-20261027-icarus13.json`: full run with Icarus Verilog 13.0 after the runner refresh (VPI build corrected).
- `results/refresh-20261027-verilator-seed1.json`: rerun of 2,706 previously unexecuted linked tests with Verilator 5.052 seed 1 after the runner refresh.
- `results/ch16-sim-20261028-*.json` and `results/ch16-edge-20261028-*.json`: results of simulation tests verifying the 16 remaining requirements from ch16.
- `results/ch6-extra-20261028-*.json`, `results/ch9-extra-20261028-*.json`, `results/ch21-extra-20261028-*.json`: execution results for additional simulation tests in Chapters 6, 9, and 21.
- `results/ch37-extra-20261028-*.json`, `results/ch38-extra-20261028-*.json`, `results/ch38-reuse-20261028-*.json`: execution results for additional and reused VPI tests in Chapters 37 and 38.
- `results/ch22-extra-20261028-*.json`, `results/ch23-extra-20261028-*.json`, `results/ch31-extra-20261028-*.json`: execution results for added/reused tests in Chapters 22, 23, and 31.
- `results/ch19-extra-20261028-*.json`: Verilator results and Icarus known results for Chapter 19 covergroup tests.
- `results/chA-extra-20261028-*.json`, `results/chH-extra-20261028-*.json` and `results/ch36-extra-20261028-*.json`: results for additional and reused tests from Annexes A/H and Chapters 35/36.
- `results/ch34-extra-20261028-*.json`, `results/ch19-rest-20261028-*.json`, `results/ch35-rest-20261028-*.json`: results for Chapter 34 boundary tests and tests of the remaining requirements in Chapters 19/35.
- `results/formal-20261027-sby.json`: the run of the `:type: formal` tests with SymbiYosys on 2026-10-27. All 268 pass; one of them, `ch16/test_formal_fusion`, is no longer in the suite.
- Runner-selection correction on 2026-10-28: excluded `:type: formal` from simulation targets. The result-classification logic (`run()`) was unchanged, so only `runner_sha256` was updated in the Icarus / Verilator snapshots used as evidence; result statuses were retained. See [Record](../docs/runner-selection-20261028.en.md).
- `results/issues-20261028-icarus13.json` and `results/issues-20261028-verilator.json`: reruns of 46 tests changed by test-side fixes for Issues #6–#19 with Icarus Verilog 13.0, and a full 7,472-test rerun with Verilator 5.052. For the test-side fixes and provenance updates, see [Record](../docs/test-side-fixes-20261028.en.md).
- On 2026-11-23, 18 standalone SystemVerilog regressions from the UVM investigation were added. The existing mailbox test exercises waiting on full and empty mailboxes. The new case completes two round trips using separate single-entry request and reply mailboxes. Five cases were adjusted in review. The real typedef property is checked against a plain real value. The local specialization test stores the cast status before comparing handles. The inherited randc property uses eight bits and starts outside its allowed set. The type-name comparison also checks for an empty string, and the clocking test checks both sampled inputs over two events for the bit pattern `1001`.
- On 2026-11-24 two tests compared base and derived handles in opposite operand orders.
- On 2026-11-24 new tests exercised conditional branches, randomization, package qualification, an empty generate array, nested modules, processes, DPI, VPI and elaboration diagnostics.
- Five tests cover conditional generates, gates and switches.
- Three tests cover overlapping or missing qualified branches and generate arrays with sparse indices or zero instances.
- Six tests cover process suspension and resumption, VPI invocation arguments and read-only synchronization, and suppressed scan assignments.
- Four tests cover a cross-clock cover match, comma-separated events in a positional argument, and modport visibility.
- Four tests exercise unknown bits in packed structure keys, semaphore arguments and return type, and negative cycle delays.
- Three tests cover package and compilation-unit sequences, assignment to a foreach index, and awaiting the current process.
- Four tests exercise the external name of an unnamed generate block, a reference to that name in source, nettype declaration locality, and VPI lookup of module members.
- Two tests check setuphold event roles with positive and negative limits and examine the timestamp and timecheck conditions.
- Seven tests cover the setuphold sum boundary, conditions at delayed edges, primitive arrays with interconnect widths, VPI type names, and a late VCD variable selection.
- Three tests check exclusive endpoints for negative timing windows, the shared delayed clock across two checks, and conditions driven by an explicit delayed signal.
- Six tests check let expansion and type checking, cancellation and control of case violation reports, and the return type and arity of weak_reference clear.
- Six tests check a single interconnect delay, composite associative keys, and process suspension from a function.
- Five tests cover case report cancellation on combinational and latch reentry, permitted references to incomplete class types, bind target lists and terminators, and property connections to checkers.
- Five tests cover an empty module item following a bind, typedef and nettype declarations in generate scopes, legacy array properties for modules and nets, and port bit properties.
- Six tests cover stopping upward lookup at nearby data objects, specify terminals reached through modports, and unpacked array ports in a non-ANSI function.
- Two tests exercise default bins and pending transition matches.
- Four tests exercise the coverage database, net expansion properties, and callbacks and delayed writes on automatic variables.
- Three tests cover diagnostics for priority and unique pattern cases and an extra destination for an assignment-suppressed sscanf conversion.
- Three tests check whole-value access to unpacked structures and unions and VPI writes through a side-effecting index.
- Four tests cover descending ranges, fixed-array overflow, real indexes and negative indexes in streaming assignments.
- Three tests use an incomplete sequence at simulation end to check default strength in assume and cover.
- Four tests check clamping of adjusted limits, single and repeated relaxation of inconsistent negative limits, and the propagation time of a specify path.
- Two tests check both endpoints of coverage bin ranges, explicit four-state literals, unknown bits from an evaluated expression, and all 16 binary inputs for a wildcard.
- Two tests check DPI language constants and C linkage names, and eligible objects for VPI bulk transfer.
- Five tests cover SDF configuration files and task arguments, annotation logs, and upward, downward, and overlapping interconnect annotations.
- Three tests check uwire bit drivers across nested ports and warnings when width conversion prevents port merging.
- Four tests check the recrem limit sum and condition arguments with negative recovery or removal.
- Three tests check a net in a PLA output concatenation and the update times of synchronous and asynchronous outputs.
- Five tests check switch terminal net types, an original nettype connected to its alias, and the turn-off time for unknown controls.
- Four tests check legacy DPI array transfer and version combinations, and a separate compiler test checks the deprecation diagnostic.
- Six tests check the DPI disable protocol and virtual interface access in procedural bodies.
- A formal case checks the finite-prefix holds classification for weak always.
- The existing 267 formal cases ran on SymbiYosys v0.68. At the default 30-second limit, 266 passed. The remaining f43 case passed on an individual rerun with a 120-second limit. [Full run](results/formal-recheck-20261124-sby.json) · [f43 rerun](results/formal-recheck-f43-20261124-sby.json)
- Two VPI cases check delayed writes and vector callback storage.
- A formal case checks that sequence delay binds before disjunction and associates to the left.
- Four Slang tests cover library maps. All passed for relative paths in included maps and hierarchical wildcards, priority from explicit filenames through directories, rejection of matches with equal priority, and declaration order with a command-line override. [Tests](../tools/test_slang_library_maps.py) · [Run record](qualification/slang-library-map-20261124.json)
- Four VPI tests check assertion-system notifications and scope controls.
- Five tests cover assertion identity and navigation, explicit EVCD termination, and a broadcast read.
- All 3,047 cases pinned to Verilator 5.052 passed on both seeds 1 and 73. The local build used the official tag and Homebrew Flex on macOS. Its lexer generator skipped the type substitution intended for the system Flex. [Official tag](https://github.com/verilator/verilator/releases/tag/v5.052) · [seed 1](results/pinned-recheck-20261124-verilator5.052-seed1.json) · [seed 73](results/pinned-recheck-20261124-verilator5.052-seed73.json)
- Four tests cover elaboration diagnostics and out-of-range enum memory words.
- An alias test chains a constant part select, a typed assignment pattern, and a swapped concatenation.
- Configuration tests exercised library resolution from a bind statement.
- Six tests check inactive tagged-union members, initialization RNGs, static-lifetime reference formals, and SDF pulse limits.
- Seven tests cover event operand types, covergroup type goals, and SDF transition limits and interconnects.
- Two VPI assertion tests check initialization and start callbacks.
- Four VPI tests check size-before-value callbacks, module-local driver and load iteration, UDP table value formats, and repeated assertion step enable requests.
- The port-coercion probe drives a declared input from inside and a declared output from outside.
- A constraint test uses a two-value `randc` cycle as a high-priority function argument and a lower group that accepts only zero.
- Three tests cover both ends of fixed-array stream unpacking and VPI access to property locals.
- Four VPI tests exercise unavailable whole values, class specializations, and merged interconnects.
- Four tests check clocking I/O edge constants, the null-object VPI compatibility query, and two checker connection forms.
- Two elaboration tests use generate loops that stall on one index or cycle through two.
- Four tests cover scope binds through indexed generate hierarchies, unnamed bidirectional switch arrays, and missing rise or fall delays before a trireg decay.
- Two tests check macro visibility across files and token boundaries among comments, strings, and escaped identifiers.
- Four tests check class construction and copy, frame and thread termination order, time supplied to object-end callbacks, and value-change callback eligibility.
- Two tests check clock arguments to sampled-value system functions and global-clock history.
- Six tests combine all seven design element kinds and check two addressed memory inputs and three DPI call boundaries.
- Five tests check weak-reference type and identity and name resolution for the standard process class.
- Four tests check VPI time words, notification counts after scheduled puts, expression and terminal notifications, and sequential UDP state updates.
- Three tests check VPI value-put and callback targets.
- Two tests check large integral delays.
- Three tests apply the same large odd integral delay to continuous assignments, gates, net declarations, and specify paths.
- Five tests check assignment-pattern output, a width-expanded unresolved-net port, and finish diagnostics.
- The Icarus debugger reported time 37 at suspension, resumed the same-tick statement after continuing, and executed the delayed statement at time 42. Stop level 0 omitted the task diagnostic, and the default and explicit level 1 identified the call location. [Test](../tools/test_icarus_simulation_control.py) · [Observations](qualification/icarus-simulation-control-20261124.json)
- Four tests check high impedance against the smallest nonzero strength, static program state and variable ports, VPI configuration properties, and VPI scalar values with ambiguous strength.
- Six tests check dynamic-array size conversion and copying, checker scheduling, and FSM enumeration binding and display names.
- Six tests check port resolution, VPI type names, intra-assignment delays, and a named event.
- Six tests check elaboration diagnostics, extended VCD timing, and DPI scopes.
- Five tests extend VPI force and release.
- Slang reparsed printed assignment patterns for string arrays.
- The same header name was placed in user and standard search paths.
- Five tests isolate sensitivity and wildcard binding.
- Two fixtures record the specification expectations with negative timing checks enabled.
- Runtime operator grouping was compared with explicit parentheses for 96-bit arithmetic and unknown predicates.
- Five delay tests exercise high unknown bits, package-specific precision, and virtual task dispatch across time scopes.
- Three time-literal cases and one real-output case compare lexical scaling, delay rounding, and propagation across two port boundaries.
- Five multidimensional array cases cover whole arrays, slices, and fixed rows in queues.
- Nonmonotonic timing alternatives exercise a constant and three delay contexts.
- Five tests cover nonblocking event triggers and repeat controls.
- Two tests cover indexed part-selects on 97-bit vectors with negative bounds.
- Overlapping nonblocking slices on 97-bit vectors check that each update captures its base and value and that whole-value writes respect the executed order.
- Two tests check seven-bit packing and unpacking of a 97-bit stream and assignment to fields with different state types.
- Four tests cover built-in strength and three delays, two user-nettype declarators, interconnect arrays and scalars, and array ports with different bounds.
- Two tests cover primitive families with three, two or no delays and their strength qualifiers.
- Three tests put unknown bits in wide wildcard keys, signed integral keys, and dynamic arrays nested in struct keys.
- Three new tests check self-await, partial unpack into a fixed array, and an out-of-range memory-file address.
- New tests exercise the compound assignments, parenthesized assignment expressions, concatenation and distribution weights.
- A level-two finish test requires time, location, and memory and CPU statistics.
- Two tests check that a default net type and a macro persist after a nested include until replaced.
- Five tests exercise VPI time callback registration.
- Two tests cover illegal bulk array flags, unsupported string data, and a shortreal format requested for integral elements.
- The waveform test compares two ports on one net with a separate port.
- The new grammar tests cover selections on constant concatenations and calls, type references, generate indices, sliced path delays, empty arrays, null, and tagged expressions.
- Three new tests check sequential UDP startup and delayed fanout, a real high-impedance input, and a forbidden high-impedance edge digit.
- Two scheduled writes check row, base and value capture through indexed slices of structs stored in an array. kirimasim matched.
- Three tests compare array-port ranges with the same and opposite directions.
- A concatenated NBA keeps the original bit alignment when either destination slice extends beyond its bounds.
- A second direct test for 31.9.3 observes two violations and an outside-window sample with negative timing checks enabled.
- Added 21 regression tests and extended three existing VPI tests to check diagnostics.
- Added 24 regressions and mapped 13 previously unmapped requirements.
- The existing compilation-unit include test shares an include search directory with a new test.
- Added 21 regression tests and mapped 15 previously unmapped requirements.
- Added 17 regressions and mapped 16 previously unmapped requirements.
- Imported eight SystemVerilog regressions and their expected output from the handoff.
- Added six namespace and VPI regressions, giving four requirements their first tests.
- On 2026-11-25, seven regressions exercised DPI and VPI declaration qualifiers, waiting and continuous drives through virtual interfaces, and exit behavior in a task shared by a program and a module.
- On 2026-11-25, ten regressions exercised scheduling and VPI save, restart and reset behavior, providing first test mappings for fifteen requirements.
- Two tests exercise default time scopes.
- Added accepted and rejected SVA cases using typed output locals.
- Four tests cover evaluation order for untimed blocking and nonblocking assignments and binary file I/O.
- The Slang library-map tests now check hierarchical wildcard matches at zero and nested depths and reject filenames with zero or two characters where one is required. They also check rejection of a module declaration within a map. All eight cases matched in each of two builds. [Slang](qualification/slang-library-map-boundaries-20261125.json)
- Two DPI binary compatibility tests check multidimensional packed inputs and outputs, reads from a three-dimensional fixed-size array, and 32-bit chunk transfers for 40-bit `bit` and `logic` arguments.
- Two new VPI tests exercise data transfer from the end of save to the start of restart and request the checkpoint location at all four action callbacks.
- A non-ANSI task test declares scalar, one-dimensional and two-dimensional arguments in one input declaration.
- A new DPI test round-trips 65-bit two-state and four-state values through package and module aliases for each C linkage name.
- The EVCD finalization check reads files after the simulator exits.
- An Icarus 13.0 interactive test stops twice in one simulation. Two continue commands resumed execution at times 7 and 11, and the simulation finished at time 14. A debugger finish command at the second stop prevented the second resume. [Run record](qualification/icarus-repeated-stop-20261125.json)
- The ledger now uses interactive evidence for the stop and resume checks. A second case verifies the optional diagnostic argument for both stop and finish. Icarus 13.0 reported the same time with the argument omitted and with explicit level 1, and omitted the task diagnostic at level 0. The case also exercises level 2. The existing level-2-specific test checks memory and CPU statistics. Run the interactive cases with `python3 tools/run_icarus_control.py --iverilog-bin /path/to/bin --json coverage/results/interactive-control-local.json`. The interactive requirements use the `icarus-interactive-control` evidence profile. [Run record](results/interactive-control-20261125-icarus.json)
- The 13 library-map tests cover 17 requirements for cell selection, paths and map syntax. Verilator 5.052 and 5.054 each had four matches, six differences and three unsupported map inclusions per seed. Adding an asterisk after a trailing slash also matched subdirectories. Both releases accepted the conflicting paths and the module declaration inside a map, and selected the same cell after the map order was reversed. Two Slang builds verified all 13 cases, including the binding change with reversed map order, values from per-library headers and the diagnostics for both illegal inputs. Reproduce the Verilator runs with `python3 tools/run_verilator_libmap.py --verilator /path/to/verilator --seed 1 --json coverage/results/library-map-local.json` and the Slang checks with `SLANG_EXECUTABLE=/path/to/slang PYTHONPATH=tools python3 -m unittest test_slang_library_maps`. [5.052 seed 1](results/library-map-20261125-verilator5.052-seed1.json) · [5.052 seed 73](results/library-map-20261125-verilator5.052-seed73.json) · [5.054 seed 1](results/library-map-20261125-verilator5.054-seed1.json) · [5.054 seed 73](results/library-map-20261125-verilator5.054-seed73.json) · [Slang](qualification/slang-library-map-suite-bindings-20261125.json)
- Twelve tests exercise 30 Chapter 34 requirements for protect pragma syntax.
- Ten tests cover five requirements for protect pragma evaluation order, envelope delimiters, input encoding and byte counts, the next-line data key, and command-line library search order.
- Two SDF interconnect tests with a single load and a fanout load cover 12 requirements for VPI delay devices, terminals, connections and values.
- Two Chapter 34 encryption-output fixtures provide first test mappings for 18 requirements.
- Four tests for Annex J DPI library loading give 13 requirements their first test mappings.
- Three Annex H DPI tests give four requirements their first test mappings.
- Two tests with independent C and C++ DPI libraries give three requirements for userdata keys and foreign-code inclusion their first test mappings.
- Two tests for the Chapter 36 and Annex L VPI compatibility headers give three requirements their first test mappings.
- Two new VPI tests check operation, timing-check and SDF delay subtypes.
- Three new tests for continuous-assignment bit loads and class scopes, along with existing tests, give four requirements their first mappings.
- Two tests check checkpoint writes and restores, and the existing location test now checks the filename.
- Added five tests for port coercion, the recommended `always` diagnostics, and legacy DPI migration, mapping five requirements.
- Added four tests for pragma encoding and diagnostic defaults, mapping four requirements.
- Added three tests for include search and tool defaults and mapped three new requirements.
- Added five file-level tests for VCD and extended VCD and linked five requirements.
- Added five tests for vector-net selection, drive strengths, and VPI expansion and mapped two requirements in §6.9.2.
- Added two VPI tests for user-defined net resolution and mapped two requirements in §§6.6.7 and 6.7.3.
- Added four negative timing tests and mapped five requirements in §31.9.1.
- Added an envelope test and mapped 17 requirements in §34.4.
- Added a cipher selection test and mapped 15 requirements in §34.5.11.2.
- Added two protected-envelope digest fixtures and mapped 21 Chapter 34 requirements.
- Added two tests for payload block placement and nested re-encryption, mapping nine Chapter 34 requirements. hdl-encrypt 0.1.0 exited successfully on four plaintext key or data block inputs and one nested plaintext input.
- Added two protect license tests and mapped ten Chapter 34 requirements.
- Added two protect encoding tests and mapped five Chapter 34 requirements.
- Added two author-encrypted body and digest tests and mapped eleven Chapter 34 requirements.
- Added four body, digest and exchange public-key tests and mapped nineteen Chapter 34 requirements.
- Added two tests for alternative recipient key blocks and mapped nine Chapter 34 requirements.
- Added two nested encryption and macro replacement tests and mapped ten Chapter 34 requirements.
- Added two protected envelope tests for OpenPGP RSA and ElGamal and mapped six Chapter 34 requirements.
- Added two VPI compatibility tests and mapped seven Table 36-10 requirements.
- Added two tests and mapped one requirement each in 37.25 and 37.29 for inline struct members and direct modport expressions.
- Added two VPI tests for the bodies of multiclock sequence segments and the uses of reference ports, mapping one requirement each in 37.56 and 37.58.
- Added two tests for the task and function forms of `$stacktrace`, covering two requirements in 20.17.2.
- Added three string and attribute tests, mapping one requirement each in 5.9, 5.9.1 and 5.12.
- Added VPI tests for nested option files and runtime errors, mapping two requirements in 38.17 and 38.36.3.
- Added two tests for directed FSM transitions and state concatenations, covering 40.2.1 and 40.4.3.
- Added three `vpiCoveredCount` tests to cover the aggregation requirement in 40.5.2.
- Added three tests for tool extensions and global system calls, covering 5.6.3, 5.6.4 and 5.13.
- Added two preprocessor tests covering 22.12 and 22.5.2.
- Added three tests covering real power, resizing a dynamic array during iteration, and the `forever` loop safeguards in 11.4.3, 12.7.3, and 12.7.6.
- Added three tests for task-disable effects, conflicting reads and writes in one expression, and an invalid `$sscanf` conversion.
- Added four tests and five mappings for disabling a caller from a function, event expression reevaluation, `unique if` and `unique case` overlap, and null event waits.
- Added three tests and six mappings for assignment patterns, tagged unions, and subroutines.
- Added four tests and six mappings for random state restoration, constructor seeding, outside-program `$exit`, and Active and Reactive observations.
- Added four tests and three mappings for assertion clocks, time-zero port events, and mailbox capacity.
- Added four tests for side effects in `with`, `defparam` in constant function dependencies, pre-generation `randsequence` returns, and dynamic array keys.
- Added four tests and four mappings for compilation and elaboration, drive strengths, pre-initialization properties, and `unique` and `unique0`.
- Added two tests for library map declarations and ordinary source grammar and mapped four Annex A requirements. Both Slang builds matched all 17 checks. Empty maps and valid declarations were accepted, and exchanging the input roles or omitting required paths or separators produced diagnostics on the relevant lines. All four simulators matched the ordinary output. The simulation execution metric excludes the map grammar qualification. [Slang checks](qualification/annex-library-map-20261125-slang.json) · [Second Slang build](qualification/annex-library-map-20261125-slang-a88.json) · [Ordinary runs](qualification/annex-library-map-20261125-ordinary.json)
- Added two tests for old style task ports and covergroup set bins and mapped two Annex A requirements.
- Added a test for the earlier soft equality and the later distribution and mapped the final requirement in 18.5.13.2.
- Added a test for calls in active constraints and mapped one requirement in 18.5.11.
- Added a test for VPI iterator cleanup and mapped two requirements in 37.2.2 and 38.40.
- Added a DPI output storage test and mapped two requirements in 35.5.1.2 and H.6.3.
- Added a pure DPI call and persistent-state test covering two requirements in 35.5.2.
- Added two tests for DPI file and external-state operations and mapped the remaining two requirements in 35.5.2.
- Added two Annex C tests covering three requirements for migration and competing overrides.
- Added three sequence completion tests and mapped two requirements in C.2.3 and 17.9.
- Added a DPI header test and mapped the I.3 requirement for the prototype guard.
- Added a class handle test and mapped the null instance-access requirement in 8.4.
- Added a queue allocation test for status 7 in 20.15.6.
- Added a test for the C++ linkage and exception boundary in 35.5.1.6.
- Added two DPI and VPI tests for 35.5.3.
- Added two tests for the DPI and VPI boundary in H.9.5.
- Added an Annex J.4 test for two compatible dependency versions and private C++ initializers.
- Added the interactive-scope handle test for 38.4.
- Added separate checks for thread and frame start callbacks in 38.36.1.
- Added a callback relationship test for 37.80.
- Added a frame and thread handle release test for 37.2.2.
- Mapped 38.36.3 using six existing tests for all seven required actions and a new test for the optional save and restart feature.
- Checked the vendor VPI startup file in 38.37.2. The checker builds the Icarus Verilog 13.0 source in a temporary directory. The original module ran the standard system task and rejected the two user tasks as undefined. Adding both registration functions to the startup table and rebuilding made all three tasks run on the same simulator. Replay using `python3 tools/run_icarus_vendor_startup.py --source-archive /path/to/iverilog-v13_0.tar.gz --iverilog-bin /path/to/iverilog/bin --json /tmp/vendor-startup.json --observations /tmp/vendor-startup-observations.json`. [Qualification results](qualification/vpi-vendor-startup-20261125.json) · [Icarus Verilog 13.0 source archive](https://codeload.github.com/steveicarus/iverilog/tar.gz/refs/tags/v13_0)
- Added two DPI imported function acknowledgement tests for 35.9 and I.3.
- Added the packed data compatibility and optional header checks for H.14, H.14.1 and I.3.
- The 5.6 check varies identifier length to find where the lexer reports an error. This Icarus Verilog 13.0 build distinguished two 16,382-character names by their final characters and reported a lexer diagnostic at 16,383 characters. A 32,846-character line assembled from short tokens also compiled and produced the expected output. Replay using `python3 tools/run_icarus_identifier_length.py --iverilog-bin /path/to/bin --json /tmp/identifier-result.json --observations /tmp/identifier-observations.json`. [Qualification results](qualification/identifier-length-boundary-20261125.json)
- The existing 1,024-character test uses a dedicated include directory so other tests added to the chapter do not affect its input fingerprint.
- Added checks for reserved ranges and deprecated constants in M.2.
- Corrected the Annex C.3 requirement wording to identify the legacy packed-data access semantics as deprecated.
- Observed side effects in coverpoint and cross bin filters for 19.5.1.1 and 19.6.1.2.
- Added the DPI layout check for 35.5.6.
- Added DPI storage evidence for 35.2.2.1.
- Added DPI export unwinding checks for 35.5.3 and H.9.2.
- Observed DPI values after a disable for 35.9.
- Added the DPI precondition check for 35.5.1.
- Added checks for the VPI compatibility scope and migration in 36.12.3.
- Added the valid-handle release check for 38.38.
- Observed class streaming with a self-reference for 11.4.14.1.
- Enumerated the order of two competing writes under the reference scheduler in 4.3 and 4.5.
- Checked the class-object lifetime in 8.4 and 8.29.
- Checked automatic storage management in 8.29 by running the same Verilator 5.054 executable with the class handle retained and with it cleared.
- Checked Annex A.1.5 configuration expansion with an independent ANTLR grammar.
- Checked mailbox bounds 2 and 0 under 15.4.1.
- Checked frame lifetime under Annex C.4.3.
- Compared the frame model in 37.43 with 37.41 of the 2017 edition.
- The §25.9 regressions check that the selected interface edge releases both a procedural wait inside `initial` and a task wait.
- Added five checker free-variable and assume-set tests and mapped six Chapter 17 requirements.
- Isolated retries and short controls reproduced both timeouts from the final full runs.
- `results/quality-persim-20261027-*.json`: pilot run of simulator-specific expected values (19 tests).
- `results/audit-oracle-20261026-icarus13.json`: rerun after adding `iverilog@13.0` to 277 spec-only tests whose output matched on Icarus 13.0 (277/277 pass).
- `results/regex-refinement-20261025-*.json`: reruns of 2 `ch16` tests after making diagnostic regular expressions independent of message formatting. Icarus 13.0 recorded 2 known results; Verilator 5.052 recorded 1 pass and 1 known result for both seeds 1/73. See [Revision records](../docs/lyra-disagreement-review-20261025.en.md).
- `results/oracle-refinement-20261025-*.json`: rerun after correcting `:oracle:` from `iverilog@13.0` to `spec` in 3 imported tests (`tests/imported/`). Icarus 13.0 and Verilator 5.052 (seeds 1/73) each recorded 3 known results.
- `results/sva-m3-corrections-20261026-*.json`: reruns of 2 tests whose expected-value and description errors were found by the independent SVA reference evaluator and corrected after user approval. Icarus 13.0 and Verilator 5.052 each recorded 2 known results for both seeds 1/73. Agreement with the reference evaluator does not count toward the verified-execution rate.
- `results/nightly-suite-corrections-20261027-*.json`: reruns of 28 tests corrected for Nightly diagnostic mismatches and other issues, plus 1 existing packed union negative test. Icarus 13.0 recorded 9 pass and 20 known results; Verilator 5.052 recorded 8 pass and 21 known results for both seeds 1/73. Local kirimasim recorded 27 pass, 1 unsupported, and 1 fail result; it is not approved as a fixed-version oracle for tests of standard violations. See [Correction rationale, oracle withdrawal for 11 tests, and remaining work](../docs/nightly-suite-corrections-20261027.en.md).
- `interaction-results/full-20261112-*.json` and `combination-results/issue21-20261112-*.json`: reruns with the same runners. kirimasim `7de185f776a1` ran the 4,416 selected cases in one run: 3,915 pass, 487 unsupported and 14 fail. Icarus Verilog 13.0 and Verilator 5.052 (seeds 1/73) ran the 4,690 available cases of the models. Icarus has 2,768 pass and 1,922 known; Verilator has 2,102 pass and 2,588 known for seed 1, and 2,097 pass and 2,593 known for seed 73. Of the 88 tests of Issue #21, Icarus has 11 pass and 77 known, Verilator has 27 pass and 61 known for both seeds, and kirimasim has 68 pass, 19 unsupported and 1 fail. The earlier files stay, but their runner hash differs, so they do not count as evidence.
- `interaction-results/full-20261112-kirimasim-7de185f7-edgedpiquery.json` and `interaction-results/edgedpiquery-20261112-*.json`: runs after two cross models were revised on 2026-11-12 so that they select no equal cases. kirimasim `7de185f776a1` ran the 4,413 selected cases in one run: 3,915 pass, 484 unsupported and 14 fail. Icarus Verilog 13.0 and Verilator 5.052 (seeds 1/73, `--all`) ran the 80 cases of the two models. Icarus has 64 pass and 16 known; Verilator has 22 pass and 58 known for both seeds. See the entry of 2026-11-12 in the [history](../docs/history.md).
- `results/oracle-tokens-20261112-*.json`: reruns after 254 `iverilog@13.0` tokens and 6 `verilator@5.052` tokens were removed from the `:oracle:` of 259 illegal tests. They cover the 273 tests whose input digest changed (the 259, 3 tests whose comment alone changed and 11 tests of `tests/ch22` that hash the whole directory) and 73 tests that share a check group with one of them, 346 in all. Icarus Verilog 13.0 has 305 pass and 41 known; Verilator 5.052 (`--all`) has 175 pass and 171 known for both seeds 1 and 73; kirimasim `7de185f776a1` has 303 pass, 33 unsupported and 10 fail. Every status equals that in `full-20261112-*.json`. See the [record](../docs/oracle-token-review-20261112.en.md).
- `results/oracle-tokens-2-20261112-*.json`: reruns after the second pass of the same day removed 8 `iverilog@13.0` tokens and 3 `verilator@5.052` tokens from the `:oracle:` of 10 illegal tests. They cover the 10 tests whose input digest changed and 1 test that shares a check group with one of them, 11 in all. Icarus Verilog 13.0 has 9 pass and 2 known; Verilator 5.052 (`--all`) has 9 pass and 2 known for both seeds 1 and 73; kirimasim `7de185f776a1` has 10 pass and 1 unsupported. Every status equals the one saved before. See the [record](../docs/oracle-token-review-20261112.en.md#second-pass).
- `results/oracle-tokens-3-20261112-*.json`: reruns after the third pass of the same day removed 9 `verilator@5.052` tokens from the `:oracle:` of 9 illegal tests. They cover the 9 tests whose input digest changed and 4 tests that share a check group with one of them, 13 in all. Icarus Verilog 13.0 has 11 pass and 2 known; Verilator 5.052 (`--all`) has 12 pass and 1 known for both seeds 1 and 73; kirimasim `7de185f776a1` has 12 pass and 1 unsupported. Every status equals the one saved before. See the [record](../docs/oracle-token-review-20261112.en.md#third-pass).
- `results/test-fixes-20261112-*.json`: reruns after 21 tests were corrected on 2026-11-12, following a review of the tests that no simulator passes. They cover the 21 tests whose input digest changed and 1 test that shares a check group with one of them, 22 in all. Icarus Verilog 13.0 has 22 known; Verilator 5.052 (`--all`) has 22 known for both seeds 1 and 73; kirimasim `7de185f776a1` has 22 unsupported. Every status equals the one saved before. See the [record](../docs/pass-nowhere-review-20261112.en.md).
- `results/runtime-errors-20261112-*.json`: runs of the 10 tests added on 2026-11-12 for seven run-time error requirements and for the destination requirement of 15.4.5. Icarus Verilog 13.0 has 10 known; Verilator 5.052 (`--all`) has 1 pass and 9 known for both seeds 1 and 73; kirimasim `7de185f776a1` has 1 pass and 9 unsupported. Verilator passes `ch6/test_cast_task_enum_value_runtime_error`, and kirimasim passes `ch7/test_dynamic_array_new_negative_size_runtime_error`. See the entry of 2026-11-12 in the [history](../docs/history.md).
- `interaction-results/full-20261112-kirimasim-7de185f7-dpi-array.json` and `interaction-results/dpi-array-20261112-*.json`: runs after the expected `svIncrement` of the cross model `dpi_openarray_shape` was corrected the same day. kirimasim `7de185f776a1` ran the 4,413 selected cases in one run: 3,915 pass, 484 unsupported and 14 fail. Icarus Verilog 13.0 and Verilator 5.052 (seeds 1/73) ran the 30 cases of the model. Icarus has 30 known; Verilator has 18 pass and 12 known for both seeds. The chapter CSVs now use the later run `interaction-results/full-20261114-kirimasim-77c27531-progmod.json` (see the [chapter matrices](../docs/chapter-cross-matrix.en.md)).
- `results/test-fix-20261113-*.json`: reruns after `ch31/test_31_extra_fullskew_active_flag` of #60 was corrected on 2026-11-13. Icarus Verilog 13.0 and Verilator 5.052 (seeds 1 and 73) have 1 pass, and kirimasim `7de185f776a1` has 1 unsupported; no status changed. See the entry of 2026-11-13 in the [history](../docs/history.md).
- `results/reqgap-20261114-*.json`: runs of the 41 tests added on 2026-11-14 for requirements without tests, and of one existing test (`ch3/test_include_text_joins_compilation_unit`) whose input digest changed because `tests/ch3` has new files. Icarus Verilog 13.0 records 15 pass and 27 known, Verilator 5.054 22 pass and 20 known at both seeds 1 and 73, and kirimasim `77c27531437c` 31 pass, 10 unsupported and 1 fail. Verilator ran as 5.054 because of [the interim pin](../docs/simulator-differences.md#verilator-5054-interim); the existing test keeps `verilator@5.052`, which the Check confirms with 5.052.
- `results/vifsense-20261114-*.json`: runs of the two illegal tests added on 2026-11-14 that put a component reached through a virtual interface in the sensitivity list of always and always_ff. Icarus Verilog 13.0 records 2 known (syntax errors at the declarations), Verilator 5.054 2 known at both seeds 1 and 73 (it accepts the designs), and kirimasim `77c27531437c` 2 unsupported.
- `results/reqgap2-20261114-*.json`: runs of the 60 tests added on 2026-11-14 for requirements without tests in clauses 6, 7, 8, 9 and 11. Icarus Verilog 13.0 records 22 pass and 38 known, Verilator 5.054 31 pass and 29 known at both seeds 1 and 73, and kirimasim `d1d8a1782d0a` 36 pass, 20 unsupported and 4 fail. Verilator ran as 5.054 because of [the interim pin](../docs/simulator-differences.md#verilator-5054-interim).
- `results/reqgap3-20261114-*.json`: runs of the 48 tests added on 2026-11-14 for the ledger rows that only a rejected design could show before the change of the same day (clauses 6, 7, 8 and 13). Icarus Verilog 13.0 records 28 pass and 20 known, Verilator 5.054 23 pass and 25 known at both seeds 1 and 73, and kirimasim `d1d8a1782d0a` 44 pass, 3 unsupported and 1 fail. Verilator ran as 5.054 because of [the interim pin](../docs/simulator-differences.md#verilator-5054-interim).
- `results/intcompat-20261114-*.json`: runs of the test added on 2026-11-14 for the narrowed row `SV2023-6.22.3-EXTRACT-INTEGRAL-COMPATIBILITY`. Icarus Verilog 13.0 and kirimasim `d1d8a1782d0a` record it as pass; Verilator 5.054, a 2-state simulator, records it as known at both seeds 1 and 73, since the test assigns x and z.
- `results/vpidpi-20261114-*.json`: runs of the 31 tests added on 2026-11-14 for clauses 6, 35, 37 and 38 and Annex H, most of them VPI and DPI tests. Icarus Verilog 13.0 records 9 pass and 22 known, Verilator 5.054 7 pass and 24 known at both seeds 1 and 73, and kirimasim `d1d8a1782d0a` 7 pass and 24 unsupported. Verilator ran as 5.054 because of [the interim pin](../docs/simulator-differences.md#verilator-5054-interim).
- `results/reqgap5-20261114-*.json`: runs of the 79 tests added on 2026-11-14 for clauses 3 to 5, 8 to 13, 16 to 22, 30, 31 and 33, and of 13 existing tests whose own directory gained new files, so that their input digests changed (11 include tests in ch22, `ch5/test_identifier_1024_characters` and `ch3/test_include_text_joins_compilation_unit`). Icarus Verilog 13.0 records 41 pass and 51 known, Verilator 5.054 36 pass and 56 known at both seeds 1 and 73, and kirimasim `d1d8a1782d0a` 47 pass, 42 unsupported and 3 fail. Verilator ran as 5.054 because of [the interim pin](../docs/simulator-differences.md#verilator-5054-interim).
- `results/c2tests-20261115-*.json`: runs of the 80 tests added on 2026-11-15 for the ledger rows rewritten that day (clauses 3 to 5, 8 to 10, 13, 16 to 22, 30 and 35), and of 13 existing tests whose own directory gained new files, so that their input digests changed (11 include tests in ch22, `ch5/test_identifier_1024_characters` and `ch3/test_include_text_joins_compilation_unit`). Icarus Verilog 13.0 records 49 pass and 44 known, Verilator 5.054 49 pass and 44 known at both seeds 1 and 73, and kirimasim `d1d8a1782d0a` 73 pass, 16 unsupported and 4 fail. Verilator ran as 5.054 because of [the interim pin](../docs/simulator-differences.md#verilator-5054-interim).
- `results/ch19-tables-20261115-*.json`: runs of the 20 tests added on 2026-11-15 for Tables 19-2 and 19-4 and clause 19.8. Icarus Verilog 13.0 records 17 pass and 3 known, but those 17 rejections arise from unsupported covergroups and do not count as executed error requirements. Verilator 5.054 records 2 pass and 18 known at both seeds 1 and 73, confirming rejection of `set_inst_name` on a coverpoint and a cross. kirimasim `d1d8a1782d0a` records 19 pass and 1 unsupported. The 17 generated tests list only spec as their oracle, so their kirimasim rejections do not count as execution evidence either.
- `results/strength-events-20261115-*.json`: runs of six tests: five for gate drive strengths and one showing that an event-array index change does not trigger an event. Icarus Verilog 13.0 records 5 pass and 1 known, Verilator 5.054 records 1 pass and 5 known at both seeds 1 and 73, and kirimasim `d1d8a1782d0a` records 6 pass. The five strength tests reproduce their expectations with Icarus, and the event test with Verilator 5.054.
- `results/keywords-inherited-20261115-*.json`: runs of 949 keyword-rejection tests (804 new inherited-keyword/noconfig cases and 145 existing edition-addition cases), covering the complete sets of 1364-2001, 1364-2001-noconfig, 1800-2005, 1800-2009 and 1800-2012. Icarus Verilog 13.0 and kirimasim `d1d8a1782d0a` each record 949 pass; Verilator 5.054 records 947 pass and 2 known at both seeds 1 and 73, accepting `global` as an identifier in the 2009 and 2012 modes. The three new `include` cases also receive unsupported-feature diagnostics from Verilator, so that release is not registered as their oracle even though the runner records pass. Each complete-set requirement uses an AND group, satisfied only when every member passes in a single saved run.
- `results/primitives-20261115-*.json`: runs of 81 primitive regressions: 56 illegal terminal-width mismatches on four-instance gate arrays, five legal range/broadcast cases, and 20 ambiguous-strength combinations. Icarus Verilog 13.0 and kirimasim `d1d8a1782d0a` each record 81 pass. Verilator 5.054 records 39 pass and 42 known at each of seeds 1 and 73: it accepts 20 output-width mismatches, and 22 legal tests require four-state or strength observations it does not reproduce. The 20 strength tests form one AND witness for the ambiguous-range union requirement. The other 61 add regressions without adding requirement mappings.
- `results/arrayfunc-20261115-*.json`: runs of 39 tests: 24 direct function-result selections and 15 VPI primitive-array identity cases. Verilator 5.054 records 24 pass and 15 known at both seeds 1 and 73; kirimasim `d1d8a1782d0a` records 24 pass and 15 unsupported; Icarus Verilog 13.0 records 39 known. The VPI cases fail at the fixed-release build stage, and kirimasim cannot load C helpers. Their C11/C++17 standard-header checks and independent mock-graph fault injection qualify the checker, not simulator execution. The 15 VPI tests form one AND design mapping; its execution remains unconfirmed. The 24 function tests add regressions without a new requirement mapping.
- `results/constcall-20261115-*.json`: runs of 60 legal function regressions: 30 runtime output/inout/ref argument cases and 30 constant-call cases in module, package and static-class contexts. Verilator 5.054 records 60 pass at both seeds 1 and 73, kirimasim `d1d8a1782d0a` records 60 pass, and Icarus Verilog 13.0 records 20 pass and 40 known. The Icarus matches are the module/package constant cases; its ordinary noninput formals and class-static calls are unsupported. Every constant-call actual is a literal or a parameter. These tests add regression cases without new requirement mappings, so requirement coverage and execution counts do not increase.
- `results/arrayrefs-20261115-*.json`: 80 dynamic/associative array element-reference lifetime regressions. They cross widths 1/8/32/33/65 and signedness with reallocation, same-value whole-array assignment, deletion/reinsertion and other-element updates. Verilator 5.054 records 16 pass and 64 known at each seed (34 observable mismatches and 30 unsupported associative-element ref actuals); kirimasim `d1d8a1782d0a` records 50 pass and 30 unsupported, and Icarus Verilog 13.0 records 80 known. Only the 16 cases matched at both Verilator seeds list that release as an oracle; the other 64 retain spec alone. There are no new requirement mappings, so coverage and execution numerators do not increase.
- `results/wide-boundaries-20261116-*.json`: seven snapshots for 42 new wide-value boundary regressions (255/256/257 and 511/512/513 bits): Icarus Verilog 13.0 records 30 pass/12 known, Verilator 5.054 records 18 pass/24 known at both seeds 1 and 73, and kirimasim 0.1.0 `cfa2ccd75989` records 42 pass in each of four runs. Fixed-release successful sets cover all 42 tests; four-state cases do not list Verilator as an oracle. [Qualification](qualification/wide-boundaries-20261116.json) records 42 actual source mutations with successful original controls and output-mismatch detection. No requirement mapping is added, so requirement-coverage counts do not increase.
- `results/bitquery-20261119-*.json`: four snapshots of 48 new wide bit-vector query regressions. Icarus Verilog 13.0 has 45 pass/3 known, Verilator 5.054 has 18 pass/30 known at seeds 1 and 73, and kirimasim 0.1.1 `441dddbd0fcd` has 48 pass. Oracle qualification is Icarus for 45 cases and Verilator for three two-state direct-function-result cases; no four-state case uses Verilator as an oracle. [Qualification](qualification/bitquery-20261119.json) records eight successful 65-bit controls and 16 compiled, executed source mutations detected by output mismatch. No new requirement mappings are claimed.
- `results/array-shape-20261119-*.json`: seven snapshots of 60 array-shape regressions. Icarus Verilog 13.0 records 60 known, Verilator 5.054 records 30 pass / 30 known at seeds 1 and 73, and kirimasim 0.1.1 `441dddbd0fcd` records 48 pass / 12 unsupported in each of four runs. Only the 30 matching Verilator cases gain its oracle; the remaining 30 are spec-only. Twelve runtime container `$bits` cases are isolated from geometry and their lack of support is not counted as success. [Qualification](qualification/array-shape-20261119.json) records eight successful controls and 16 source mutations that compile and exit normally but produce output differences. Requirement bindings, denominator and baseline are unchanged.
- `results/stream-boundaries-20261119a-*.json`: seven snapshots of 96 streaming boundary cases. Icarus Verilog 13.0 records 96 known, Verilator 5.054 records 61 pass / 35 known at seeds 1 and 73, and kirimasim 0.1.1 `441dddbd0fcd` passes all 96 in four runs. Only the 61 matching Verilator cases gain its fixed-release oracle; the remaining 35 are spec-only. None of the 24 four-state cases uses Verilator as an oracle. [Qualification](qualification/stream-boundaries-20261119a.json) records 16 successful controls and 32 actual source mutations that compile and exit normally but change output. Independent AI review checks 540 expected lines; no requirement mappings are added.
- `results/packed-lanes-20261119b-*.json`: seven 192-case nested packed-lane snapshots. Icarus 13.0: 192 known; Verilator 5.054 at seeds 1 and 73: 144 pass / 48 known each; kirimasim 0.1.1 `441dddbd0fcd` in four runs: 50 pass / 142 fail each. Offset-inner cases yield 2 pass / 94 fail, zero-origin controls 48 pass / 48 fail. Only the 144 two-state Verilator successes qualify its oracle; no four-state Verilator oracle. The [finite checks](qualification/packed-lanes-20261119b.json) cover eight successful 65-bit zero-origin descending-inner controls and 16 normally exiting compiled mutants with output differences. Independent AI review checks 3,456 expected lines in two separately sealed sets; no requirement mappings change.
- `results/division-boundaries-20261119c-*.json`: seven 72-case runtime division/remainder snapshots with recorded `+nonce=1`. Icarus 13.0: 63 pass / 9 known; Verilator 5.054 at seeds 1 and 73: 71 pass / 1 known each; kirimasim 0.1.1 `441dddbd0fcd` in four runs: 72 pass each. Fixed-release qualification uses 63 Icarus and nine Verilator-only successes. The [finite checks](qualification/division-boundaries-20261119c.json) record 16 successful signed/unsigned 65/257-bit controls and 32 normally exiting compiled mutations with output differences. Independent AI review checks all 1,410 expected lines; no requirement mappings change.
- `results/fourstate-boundaries-20261119d-*.json`: seven 54-case four-state boundary snapshots. Icarus 13.0: 45 pass / 9 known; Verilator 5.054 at seeds 1 and 73: 54 known each; kirimasim 0.1.1 `441dddbd0fcd` in four runs: 54 pass each. Only the 45 Icarus successes qualify its oracle; nine Z/Z merging differences remain spec-only, and no four-state case uses Verilator as an oracle. The [finite checks](qualification/fourstate-boundaries-20261119d.json) cover 12 successful 65/257-bit controls and 24 normally exiting compiled mutations with output differences. Independent AI review checks 14,651 expected lines from corrected sources; no requirement mappings change.
- `results/arithmetic-context-20261119e-*.json`: seven 90-case runtime arithmetic-context snapshots with `+nonce=1`. Icarus 13.0, Verilator 5.054 at seeds 1 and 73, and four kirimasim 0.1.1 `441dddbd0fcd` runs each record 90 pass. The oracle uses the 90 Icarus successes. The [finite checks](qualification/arithmetic-context-20261119e.json) cover 20 successful signed/unsigned 65/257-bit controls and 40 normally exiting compiled mutations that change a full result or narrow capture. Independent AI review checks 7,380 expected lines; no requirement mappings change.
- `results/power-boundaries-20261119f-*.json`: seven 72-case integral-power snapshots with `+nonce=1`. Icarus 13.0: 54 pass / 18 known; Verilator 5.054 at seeds 1 and 73: 36 pass / 36 known each; kirimasim 0.1.1 `441dddbd0fcd` in four runs: 72 pass each. Only the 54 Icarus matches qualify its oracle; no four-state Verilator oracle. The [finite checks](qualification/power-boundaries-20261119f.json) cover 16 successful signed/unsigned 65/257-bit controls and 32 normally exiting compiled result-corruption examples. Independent AI review checks 3,924 expected lines; no requirement mappings change.
- `results/wide-scan-20261119g-*.json`: seven snapshots of 180 numeric-text cases with original putc updates and direct-index controls. Icarus 13.0 records 36 pass / 144 known; Verilator 5.054 records 20 pass / 160 known at seeds 1 and 73; kirimasim 0.1.1 `441dddbd0fcd` passes all 180 in four runs. Fixed oracles cover 36 Icarus cases and ten original two-state Verilator cases; 134 remain spec-only. [Finite qualification](qualification/wide-scan-20261119g.json) records twenty successful signed 65/257-bit controls and forty compiled, normally exiting corruption examples. Independent AI review checks 5,688 lines in two preserved source-derived seals; no new requirement bindings.
- `results/nba-boundaries-20261119h-*.json`: seven snapshots of 192 static-destination wide nonblocking assignments. Icarus 13.0 passes all 192; Verilator 5.054 records 192 known at seeds 1 and 73; kirimasim 0.1.1 `441dddbd0fcd` passes all 192 in four runs. All programs observe four-state sources; only Icarus receives oracle tokens. [Finite qualification](qualification/nba-boundaries-20261119h.json) records 32 successful 65/513-bit controls and 64 compiled, normally exiting scheduling/value corruption examples. Independent AI review checks all 5,280 lines; no new requirement bindings.
- [`interaction-qualification/random-power-20261119/qualification.json`](interaction-qualification/random-power-20261119/qualification.json) stores an opt-in random profile's separate evidence: 288 saved programs, 2,304 vectors, 1,152 kirimasim `a6222f0656d4` passes, Icarus 240 pass / 48 known and Verilator 23 pass / 265 four-state exclusions at each of two initialization seeds. There are 2,016 outcome records and 1,486 actual simulator invocations; exclusions are not passes. Three sealed AI-derived sets check 18,432 lines, and sixteen successful controls / 32 compiled mutants supply finite observation checks. These data do not enter fixed-suite counts, requirement coverage or the unchanged default thirteen-profile Nightly allocation. [Method and saved replay](../docs/random-cross-verification.en.md#opt-in-power-profile).
- `results/memory-file-boundaries-20261119k-*.json`: seven snapshots of 138 wide typed memory-file programs. Icarus 13.0 records 90 pass / 48 known; Verilator 5.054 records 138 known at seeds 1 and 73; kirimasim 0.1.1 `a6222f0656d4` passes all 138 in four runs. Only the 90 matching Icarus programs gain its oracle. The extension-local comment scanner is corrected before source sealing, with original v2 evidence retained and all expectations unchanged. [Finite qualification](qualification/memory-file-boundaries-20261119k.json) covers 46 successful 257/513-bit controls and 92 compiled, normally exiting scanner/loaded-word mutations. Independent AI review checks 12,654 lines; no new finite-model or requirement bindings.
- `results/negative-power-controls-20261119l-*.json`: seven snapshots of 16 focused negative integral-power programs. Icarus 13.0 records 16 known; Verilator 5.054 records 12 pass / 4 known at seeds 1 and 73; kirimasim 0.1.1 `a6222f0656d4` passes all 16 in four runs. Only the 12 known-only matching Verilator cases gain its oracle. Independent AI derives 564 lines; [finite qualification](qualification/negative-power-controls-20261119l.json) records 16 passing originals and 32 compiled, normally exiting corruptions with the actual `+nonce=1` arguments. No requirement or finite-model bindings change.
- `results/wide-values-20261119m-*.json`: seven snapshots of 312 wide conditional/comparison programs. Icarus 13.0 records 300 pass / 12 known; Verilator 5.054 records 120 pass / 192 known at seeds 1 and 73; kirimasim 0.1.1 `a6222f0656d4` passes all 312 in four runs. Only 300 matching Icarus cases gain its oracle; 12 Z-merge cases remain spec-only. Independent AI derives 1,344 lines; [finite qualification](qualification/wide-values-20261119m.json) covers 104 passing 257/513-bit originals and 208 compiled, normally exiting result-observation corruptions. No finite-model rows or requirement bindings change.
- `results/constant-power-20261119n-*.json`: seven snapshots of sixteen paired constant/runtime power programs. Icarus 13.0 records sixteen known; Verilator 5.054 records twelve pass / four known at seeds1/73; kirimasim `a6222f0656d4` passes all sixteen in four runs. Additional complete Icarus captures show304constant results match versus247runtime differences/57matches, without granting an oracle to failing whole cases. Independent AI derives1,172lines. [Finite qualification](qualification/constant-power-20261119n.json) contains16passing originals/32compiled constant/runtime corruptions and source/binary/per-observation hashes. No requirement mappings or prior inputs change.
- [Opt-in wide value qualification](interaction-qualification/random-wide-values-20261119/qualification.json):288 saved random programs /2,304vectors, separate from fixed-suite counts. Twelve actual CLI invocations yield1,152kirimasim passes, Icarus281pass/7known and combined Verilator266pass/26known/284four-state exclusions. Keep26known-only wildcard build failures distinct from exclusions. Independent AI derives4,608lines;32finite originals/64compiled corruptions and14unit checks supplement the evidence. Raw private records are represented by hashes; all previous artifacts remain unchanged.
- `results/wide-shifts-20261119p-*.json`: seven snapshots of192wide shifts. Icarus13.0 passes all192; Verilator5.054 records120pass/72known at seeds1/73; kirimasim `a6222f0656d4` passes192 in each of four runs. All192gain Icarus tokens only. Independent AI derives768lines and validates runtime input dependencies; [finite qualification](qualification/wide-shifts-20261119p.json) records64passing257/513-bit originals and128compiled result-bit corruptions using `+nonce=1`. Old inputs, finite rows and requirement bindings remain unchanged.
- `results/wide-casts-20261119q-*.json`: seven snapshots of180wide explicit casts. Icarus13.0 passes180; Verilator5.054 records60pass/120known at seeds1/73; kirimasim `a6222f0656d4` passes180 in four runs. All180gain Icarus tokens only. Two independent AI source calculations derive900lines. [Finite qualification](qualification/wide-casts-20261119q.json) records60passing257/513-bit controls and120compiled intermediate/final observation corruptions with actual `+nonce=1` arguments. No prior input or finite-model binding changes.
- `results/wide-forces-20261119r-*.json`: seven snapshots of 108 wide force/release cases. Icarus 13.0 records 96 pass/12 known build failures; Verilator 5.054 records 72 pass/36 known at seeds 1/73; kirimasim `a6222f0656d4` passes 108 in four runs. Oracle tokens are 96 Icarus, six Verilator and six spec-only. Independent AI derives 816 lines. [Finite qualification](qualification/wide-forces-20261119r.json) records 36 passing 257/513-bit controls and 72 compiled force-value/post-release-update corruptions. Previous inputs and finite-model bindings are unchanged.
- `results/wide-constant-calls-20261119s-*.json`: seven snapshots of 36 known-only constant/runtime function cases. Icarus 13.0 records 24 pass/12 known class-form build failures; Verilator 5.054 passes 36 at seeds 1/73; kirimasim `a6222f0656d4` passes 36 in four runs. Oracle tokens are 24 Icarus and 12 Verilator. Two independent source calculations derive 720 lines. [Finite qualification](qualification/wide-constant-calls-20261119s.json) records 12 passing 257/513-bit controls and 48 compiled corruptions of folded/runtime/direct-leaf/caller-retention observations. Prior inputs are unchanged.
- [Opt-in wide shift/cast qualification](interaction-qualification/random-wide-bitops-20261119/qualification.json): 288 saved programs / 2,304 vectors, separate from fixed-suite counts. Twelve CLI invocations record 1,152 kirimasim passes, 288 Icarus passes and combined Verilator 300 passes / 276 four-state exclusions. The 1,740 runtimes and 588 comparator builds are retained separately; no build failure or output mismatch occurs in this cohort. Independent AI derives 5,760 lines; 32 successful finite controls / 64 compiled observation changes and fifteen unit checks supplement this evidence. All previous inputs/history/evidence remain unchanged.
- `results/wide-runtime-aliases-20261119u-*.json`: seven snapshots of 36 corrected legal runtime alias controls. Icarus 13.0 records 36 known build failures; Verilator 5.054 passes 36 at seeds 1/73; kirimasim `a6222f0656d4` passes 36 in four runs. All 36 gain Verilator tokens. The rejected reserved-name fixture is excluded; two independent methods recompute 648 lines from corrected source with prior knowledge disclosed. [Finite qualification](qualification/wide-runtime-aliases-20261119u.json) records 12 passing controls and 36 compiled pass-mode/return changes. Earlier inputs and ledgers remain unchanged.
- `results/wide-format-roundtrips-20261119v-*.json`: seven snapshots of 36 format/scan cases. Icarus 13.0 records 24 pass/12 known hex build failures; Verilator 5.054 records 24 pass/12 known decimal runtime differences at seeds 1/73; kirimasim `a6222f0656d4` passes 36 in four runs. Oracle tokens are 24 Icarus and 12 Verilator. Two AI source calculations derive 504 lines; the later hex-only normalization refinement preserves every expected byte. [Finite qualification](qualification/wide-format-roundtrips-20261119v.json) records 12 passing controls and 36 compiled input/value/count changes. Old inputs and ledgers remain unchanged.
- `results/packed-read-controls-20261119w-*.json`: seven snapshots of 96 new read-only programs. Icarus 13.0 records 48 row passes/48 bit build failures; Verilator 5.054 passes 96 at seeds 1/73; kirimasim `a6222f0656d4` retains 60 pass/36 output differences in four runs. Oracle tokens are 48 Icarus/48 Verilator. Independent AI derives 1,728 lines. [Finite Verilator checks](qualification/packed-read-controls-20261119w.json) record 32 passing controls/64 compiled changes. Separate [existing-B recheck](qualification/packed-lanes-a622-recheck-20261119w.json) adds four old-192-case snapshots with 50 pass/142 output differences each, zero new cases. Old inputs, ledgers and nonpasses remain unchanged.
- [Wide numeric format/scan random qualification](interaction-qualification/random-format-scan-20261119/qualification.json): 288 saved programs, 2,304 vectors and 7,200 independently derived lines, separate from fixed counts. Retained outcomes include 1,152 kirimasim passes, Icarus 185 passes/103 known build failures and Verilator 398 passes/178 known output mismatches; no exclusions. The 1,913 actual runtimes, 864 comparator builds and 103 failed builds stay distinct. Fifteen unit checks and 24 passing controls/72 compiled corruptions supplement the evidence; all old inputs/history remain unchanged.
- `results/wide-format-fields-20261119y-*.json`: seven snapshots of 72 positive field-width cases. Icarus 24 pass/24 known binary runtime differences/24 known hex build failures; Verilator each 48 pass/24 known decimal runtime differences; kirimasim four times 72 pass. Oracle tokens: 24 Icarus/48 Verilator. Two independent AI methods derive 1,008 lines. [Finite qualification](qualification/wide-format-fields-20261119y.json) retains 24 successful controls and 72 normally exiting compiled observation corruptions. No old input or ledger changes.
- `results/wide-bitvector-queries-20261119z-*.json`: seven snapshots of 48 full-width query cases (18 known-only/30 four-state). Icarus 48 pass; kirimasim four times 48 pass; Verilator each 18 pass/6 known build failures/24 known runtime differences. Oracle: Icarus48. Two source-only AI methods derive 276 lines; six later comment-only corrections preserve all module bodies/expectations. [Finite qualification](qualification/wide-bitvector-queries-20261119z.json) records 16 controls and 32 normally exiting compiled changes. No old input or ledger changes.
- [Random wide bit-query qualification](interaction-qualification/random-wide-queries-20261119/qualification.json): 288 saved programs / 2,304 vectors / 9,504 AI-derived lines, separate from fixed counts. Kirimasim records 1,152 passes; Icarus 288 passes; Verilator 0 passes / 262 known build failures / 314 four-state exclusions. The 1440 runtimes, 550 comparator builds and 262 failed builds remain distinct. Fifteen unit checks and 16 passing controls / 32 normally exiting compiled changes supplement immutable replay. Earlier inputs, history and ledgers are preserved.
- `results/wide-array-shapes-20261119ab-*.json`: seven snapshots / 420 records for 60 new shape cases. Icarus: 12 build failures / 36 runtime exit-1 failures / 12 exit-0 value mismatches; Verilator each 30 pass / 30 known; kirimasim four times 48 pass / 12 explicit unsupported. Oracle: Verilator30 / spec-only30. Independent AI derives 714 lines; [finite qualification](qualification/wide-array-shapes-20261119ab.json) retains 16 controls / 32 compiled corruptions. [Diagnostics](qualification/wide-array-shapes-diagnostics-20261119ab.json) separately retain 60 Icarus records and twelve KI unsupported commands. [Earlier unchanged-case rechecks](qualification/early-fixed-a622-recheck-20261119ab.json) add four times 756 current-core passes / 3,024 records, with zero new cases, mappings or verdicts. Earlier sources and histories remain intact.
- `results/reqgap6-20261120-*.json`: runs of the 27 tests added on 2026-11-20 for requirements without tests in clauses 2, 7, 14, 15, 23 to 29, 32, 39 and 40 and Annexes A, I, L, M and N. Icarus Verilog 13.0 records 8 pass and 19 known, Verilator 5.054 11 pass and 16 known at both seeds 1 and 73, and kirimasim `a6222f0656d4` 16 pass and 11 unsupported. Two of the Icarus passes are syntax errors from its missing clocking support that fall on the line of the violation; they are not recorded in `:oracle:` and do not count for execution coverage. Verilator ran as 5.054 under [the interim pin](../docs/simulator-differences.md#verilator-5054-interim).
- `results/sv2023-thin-20261121-*.json`: runs of the 28 tests added on 2026-11-21 for 11 features added by 1800-2023. Icarus Verilog 13.0 records 5 pass and 23 known, Verilator 5.054 13 pass and 15 known at both seeds 1 and 73, and kirimasim `a6222f0656d4` 11 pass, 16 unsupported and 1 fail.
- `results/reqgap7-20261121-*.json`: runs of the 12 tests added on 2026-11-21 for requirements without tests. Icarus Verilog 13.0 records 5 pass and 7 known, Verilator 5.054 3 pass and 9 known at both seeds 1 and 73, and kirimasim `a6222f0656d4` 9 pass and 3 unsupported.
- `results/vpi-io-decl-refinement-20261120-*.json`: runs of `ch37/test_vpi_io_decl_scope_typespec_ports` after its virtual interface port, which 25.9 forbids, was fixed on 2026-11-20. Icarus Verilog 13.0 and Verilator 5.054 (seeds 1 and 73) record known and kirimasim `a6222f0656d4` unsupported; none of them can run this test.
- `results/reqgap7-20261120-*.json`: twenty new tests and one unchanged existing test from the second pass over 269 language requirements. Fourteen requirements gain independently reviewed mappings. Icarus 13.0: ten nominal illegal passes caused by unsupported LHS syntax / eleven known; the ten are excluded from execution coverage by the unapproved-negative-oracle guard. Verilator 5.054 at both seeds: nine pass / twelve known, including four unsupported-syntax passes without approved oracles. kirimasim `a6222f0656d4`: five pass / sixteen unsupported / zero fail. Expectations are derived from the standard, and no old scoped hold is removed.
- `results/reqgap8-20261120-*.json`: four fresh snapshots / 28 results for seven new DPI/VPI tests and eight independently reviewed mappings. Icarus 13.0 records one pass / six known unsupported cases, Verilator 5.054 seeds 1/73 each seven known unsupported cases, and fixed kirimasim `a6222f0656d4` seven unsupported cases. Only the call-site test has an Icarus oracle; six remain spec-only. Separately, [native token-comparator qualification](qualification/signed-macro-token-audit-20261120.json) supports withdrawing one older I.3 mapping and adding scoped hold M130; it adds no simulator evidence and preserves old test inputs/results and requirement definitions.
- `slang/`: dated records of the [slang reference](../docs/slang-reference.en.md), run with the pinned slang. `tools/run_slang.py` writes them. They are not counted anywhere, and no coverage tool reads them. `tools/review_candidates.py` makes the [review candidates](../docs/review-candidates.en.md) from the Nightly results and puts them on the `results` branch.
- `behavior-summary.json`: current provisional/finalized values, per-chapter ratios, denominator SHA-256, and per-simulator breakdowns of failures, known mismatches, unsupported/unexecuted cases, stale evidence, and related statuses. Regenerate it with the summary Markdown using `--update`, and check consistency between the two with `--check`.
- `behavior-history/`: measurement history, one file a day (`YYYY-MM-DD.json`, the UTC date of the measurement), saved with the denominator and measurement-rule version. It was split from the single `behavior-history.json` on 2026-11-21 so that no file grows too large. Do not interpret a change in ratios across a denominator change directly as an improvement or regression. Each snapshot's `executed` list is stored once and later duplicates use a `same_as_sha256` reference. See the [method](../docs/requirements-to-tests-method.en.md#11-what-is-fixed-for-reproducibility) for restoration. Nightly uses the same format for the results history when run on a commit containing this change.

Input hashes include the test itself, expected values, `:files:`, DPI / VPI C sources, includes specified as string literals, and files in include search directories. Always declare macro-selected includes and external data in `:files:`. These hashes do not establish reproducibility of the entire compiler installation or operating system. Include search directories are handled conservatively by hashing every file.

Count only `pass` as successful execution. `known`, `unsupported`, `fail`, results from old runners or changed inputs, and legacy results without provenance do not count. A standard-violation test can be mistaken for an unsupported-syntax error, so use only results from the fixed versions Icarus 13.0 / Verilator 5.052 whose eligibility has been reviewed in the metadata (for a test whose `:oracle:` lists `verilator@5.054`, only results of 5.054). The diagnostic's meaning and error location still require review. Do not count rejection due merely to unsupported syntax as success.

Requirement mappings and extraction were reviewed by AI; they have not received independent human verification. After reviewing all source materials, we resolved pending interpretations, consolidated 21 duplicate rows, and approved the denominator. The registered units are requirements, conditions, and observation cases. This does not mean that all input combinations have been covered. See [Denominator review](../docs/denominator-review-20261028.en.md) and [Interpretation and Re-examination Record](../docs/requirement-extraction-notes.en.md) for the adopted interpretations and limitations, including 3 rows with only clause-level sources.

<a id="日常の更新"></a>

## Routine updates

First read the target clause's text and related figures, tables, syntax, and references, then decompose the requirements in your own words. Do not reproduce the standard text or sample code verbatim. Use the following command to inspect the source clause's own text. By default, the tool uses the supplied materials in a sibling directory.

```sh
python3 tools/requirement_source.py --show 10.9.1 10.9.2
```

Keyword extraction alone cannot capture every definition, table cell, syntax rule, and exception. Classify every source block, and register each requirement's clause and block ID in `source_spans`. An audit record for every block is required before marking a clause `complete` or `no_behavior`. Add `interpretation_issue` to requirements with unresolved interpretations and leave their clauses `in_progress`. Test mappings cannot be approved in this state. Use `modality: recommendation` for recommendations, distinguishing them from requirements and permissions. Automated checks validate the audit records' consistency; they do not approve semantic correctness.

Use the following command to list candidate existing tests. Listing candidates alone does not establish a mapping.

```sh
python3 tools/behavior_coverage.py --candidates 11.3.5
```

Check each requirement's stimuli and observations, then register the test and its evidence string in `checks`. Verify that each test directly cites its supporting clause, checks expected output for positive cases, and checks the intended diagnostic for standard-violation tests. After changing a test, review its mapping again before updating the hash and date.

```sh
python3 tools/behavior_coverage.py --test-digest tests/ch11/test_short_circuit_side_effects.sv
python3 tools/run_icarus.py --json /tmp/icarus.json tests/ch11/test_short_circuit_side_effects.sv
python3 tools/behavior_coverage.py --results /tmp/icarus.json \
  --output /tmp/behavior-coverage.md --json /tmp/behavior-coverage.json
```

`--results` replaces the default saved snapshots for that measurement and measures only the results supplied as arguments. Do not combine passes from different versions or runs of a simulator into a single-environment conformance rate. Add `--history /tmp/behavior-history.json` to append denominator identifiers and counts (a path that does not end in `.json` is a directory of daily files). When comparing ratios before and after requirement-ledger changes, check the denominators too. The denominator SHA-256 is calculated from requirement content and scope; changes only to mapped tests or execution results do not alter it. In the detailed JSON, use `requirements[].status` and each run's `outcomes` to extract outstanding requirement IDs. If multiple reviewed tests independently verify the same requirement, at least one valid pass is sufficient. For requirements split across multiple cases in `check_groups`, accept a group only when all its tests pass with the same simulator in the same run. Do not combine partial successes from different versions or runs. This extension is recorded in measurement-rule version 3; account for the rule change when comparing values with version 2. If no pass is available, choose the representative per-environment status in this order: failure, known mismatch, unsupported, unapproved judgment rationale for a standard-violation test, stale evidence, unexecuted. Count each registered row in exactly one status per environment.

```sh
python3 tools/behavior_coverage.py --update
python3 tools/requirement_matching.py --update
python3 tools/behavior_coverage.py --check --require-source-reviewed
python3 tools/requirement_matching.py --check
python3 -m unittest discover -s tools -p 'test_*.py'
```

To also record the measured state in the history:

```sh
python3 tools/behavior_coverage.py --update --json /tmp/behavior-coverage.json \
  --history coverage/behavior-history
```

Use `--summary-output` and `--summary-json` to specify summary output paths. Updating or checking the default detailed report also covers the summary Markdown and `coverage/behavior-summary.json`. Remeasuring without `--results` uses saved evidence; it does not run a new simulation.

The check does not fail merely because requirements lack mappings. It fails for invalid or stale records, regressed mappings, or stale generated reports. To require 100% for both requirement coverage (test design) and verified execution across the entire standard, use the following command. It also fails if the denominator has not been finalized. The denominator is now approved, but unmapped requirements and requirements without recorded passes remain, so a nonzero exit status is expected. `--require-source-reviewed` requires review of all source materials; it does not approve pending interpretations or test mappings.

```sh
python3 tools/behavior_coverage.py --check --require-complete
```

When a justified requirement correction or scope change requires a baseline update, review the diff and record the reason. Adding requirements, mappings, or completed investigations automatically raises the baseline through `--update`. `--check` also fails when additions have not been saved in the baseline, preventing later deletions from being missed. Regressions or corrections to requirement text require an explicit update with a reason. Do not lower the baseline merely to pass the check.

```sh
python3 tools/behavior_coverage.py --write-baseline --reason '具体的な規格根拠と変更理由' --update
```

<a id="規格資料の再照合"></a>

## Rechecking the standard materials

The source materials are not copied into the repository. You can check the supplied PDF's hash; `--verify-source` also checks the extracted-text hash. During the initial review, we confirmed that text freshly extracted from the PDF with `pdftotext -layout` matched the supplied extracted text.

The commands below use `IEEE_1800-2023_SystemVerilog` next to the repository as the source-material directory. This is also the default for `tools/requirement_source.py`; override it with the `IEEE1800_SOURCE` environment variable.

```sh
python3 tools/behavior_coverage.py --check \
  --verify-source ../IEEE_1800-2023_SystemVerilog
python3 tools/import_standard_sections.py ../IEEE_1800-2023_SystemVerilog --check
python3 tools/requirement_source.py --index /tmp/requirement-source-index.json
```

If you regenerate the source index, verify that its JSON content matches the saved index. Use `--cache /tmp/requirement-source.json` if a source-text cache is needed. The tool refuses to write that cache inside the repository. The baseline hash also fixes the set of source blocks, preventing changes that inflate the apparent completion rate by dropping source text from the index.

We corrected 5 index misidentifications and the omission of Section 8.23 using the text and table of contents, and included Chapter 41 and annexes without subheadings. Annex C is marked informative in the overview and table of contents but normative in its main-text heading; we conservatively use the main text's normative designation. After checking the text stating that Chapter 41 is withdrawn, we marked it `no_behavior` with supporting rationale. The 227 sections excluded from the earlier citation-coverage metric are not automatically excluded here.

<a id="ciとnightly"></a>

<a id="ci-とナイトリー"></a>

## VPI iterator release

For §38.38, a debugger distinguished two iterators that were live at the same time in Icarus Verilog 13.0. The first was explicitly released after reading the first child. The second was released by the scan that returned NULL after all three children. Each path invoked `operator delete` once with the corresponding iterator address. A control substituted an explicit release for the terminal scan. It produced the same normal output and failed the deallocation check. The tested Icarus implementation has no separate error path for a valid iterator. [Qualification results](qualification/vpi-iterator-release-20261126.json) · [Icarus 13.0 source](https://github.com/steveicarus/iverilog/blob/dfeee909ed9f20b4870dd93423156c0170c0e1ff/vvp/vpi_iter.cc#L27-L78)

Replay using `python3 tools/run_icarus_iterator_release.py --iverilog-bin /path/to/bin --json /tmp/iterator-release.json --observations /tmp/iterator-release-observed.json`.

## Protection pragma key selection

The tests map six key keywords from §34.4 and the digest key name from §34.5.18.2. The body controls verified the corresponding key when the name changed under one owner or the owner changed while the name stayed the same. Omitting just the digest key name inherited the data key name under the explicit digest key owner. When the inherited name was unknown to that owner, the check identified the owner and name in the rejection.

Replay using `python3 tools/run_protect_public_keys.py --python /path/to/venv/bin/python --iverilog-bin /path/to/bin --json /tmp/protect-public-keys.json`. Use `tools/run_protect_author_digests.py` with the same arguments for the session-key checks.

## Digest metadata in signed envelopes

The reference test checked the output placement of `digest_keyowner`, `digest_keyname`, `digest_key_method`, and `digest_method`. All four remained visible in the unsigned envelope. In the signed envelope, the recipient recovered them by opening the `key_block`. Changing the owner or name independently caused authentication to fail. A control duplicated the four signed fields in clear text. It recovered the body and digest, and failed the placement check. [Qualification record](qualification/protect-digest-placement-20261127.json)

## Implementation-defined protection algorithms

The test for §34.5.9.2, §34.5.11.2, and §34.5.21.2 checks standard encodings, required DES and optional CBC ciphers, and the standard digests. Its reference implementation explicitly registers three additional identifiers for hexadecimal encoding, AES-CTR, and SHA-256. Icarus ran the recovered body. Removing each registration separately identified the field with the unrecognized identifier. The AES-CTR control matched the first two blocks of the NIST known-answer vector. [Qualification record](qualification/protect-algorithm-extensions-20261127.json) · [NIST SP 800-38A F.5.1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38a.pdf#page=62)

hdl-encrypt 0.1.0 produced a recoverable body from the input requesting extra identifiers. Its output substituted `aes256-cbc` and omitted the encoding and digest identifiers. The same record includes replays of the existing format matrices and their direct output differences for the required methods.

Replay using `python3 tools/run_protect_algorithm_extensions.py --python /path/to/venv/bin/python --nettle-prefix /path/to/nettle --iverilog-bin /path/to/bin --json /tmp/protect-extensions.json`.

## Protected model isolation and comments

The tests for §34.5.1.2 and §34.5.30.2 use two owners with the same key name and different ciphers and encodings. The reference recovered each model on its own, adjacent to the other, and in reverse order. Removing a local cipher declaration caused rejection with the neighbor present. Comments before the opening, from included source, and before the closing appeared once as clear text immediately ahead of the matching `data_block`. The checks detected misplaced and missing comments. Icarus ran the recovered models. [Qualification record](qualification/protect-envelope-isolation-20261127.json)

The direct hdl-encrypt 0.1.0 output also recovered both models in isolation and reverse order. It omitted `begin_protected` and left the prefix comment outside its envelope. With the include expanded before encryption, the included note and the closing comment remained inside the encrypted body.

Replay using `python3 tools/run_protect_envelope_isolation.py --python /path/to/venv/bin/python --iverilog-bin /path/to/bin --json /tmp/protect-isolation.json`.

## Defaults for digest settings

The §34.4 test omits the digest key owner, name, public key, cipher, and decryption key one at a time. Decryption verifies inheritance from the current data settings. The two public-key contexts change the owner and name, and the two session-key contexts use AES-128 and AES-256. All ten reference checks matched, and Icarus ran the four reconstructed models. [Qualification record](qualification/protect-digest-defaults-20261127.json)

The direct hdl-encrypt 0.1.0 run recovered all four bodies. All four explicit digest requests remained in the recovered bodies, and the output envelopes omitted the digest blocks.

Replay using `python3 tools/run_protect_digest_defaults.py --python /path/to/venv/bin/python --iverilog-bin /path/to/bin --json /tmp/protect-defaults.json`.

## Protection key uniqueness per owner

The reference tests for §34.5.10.2 and §34.5.16.2 duplicate the key name, decryption key, and public key one field at a time for both data and digests. All six cases identify the duplicated field for the shared owner. Registering the same name and key material under a different owner permits AES and RSA decryption. The checks compare decoded material when one registration uses Base64 and another uses uuencode. All three reconstructed models also produce the expected Icarus output. [Qualification record](qualification/protect-owner-key-uniqueness-20261127.json)

hdl-encrypt 0.1.0 used the single CLI recipient key for all three models, and that key recovered every input body. The output envelopes omit both data and digest key owners. The reference test covers the owner-specific registrations.

Rerun with `python3 tools/run_protect_owner_key_uniqueness.py --python /path/to/venv/bin/python --iverilog-bin /path/to/bin --json /tmp/protect-owner-keys.json`.

## Viewport access to protected objects

The reference test for §34.4 and §34.5.32.2 uses Slang declaration locations to assign objects in two recovered models to their protected envelopes. An Icarus VPI probe reads a named object and denies reads through that viewport of an unlisted object and an object in the adjacent envelope. The same `access="tool access"` string selects read-only or read/write access in two reference policies. The VPI write leaves the value at `42` or changes it to `5b`, respectively. [Qualification record](qualification/protect-viewport-20261127.json)

The same results hold when both the envelope and instance order are reversed. In each order, the reference test rejects viewport declarations for an object in an adjacent envelope, an object in clear source, and an unknown name. The tested Slang build accepts all six variants. hdl-encrypt 0.1.0 encrypts both bodies for each fixture, and the viewport directives are present in the recovered models. The reference policies and VPI probe supply the access results.

Rerun with `python3 tools/run_protect_viewport.py --python /path/to/venv/bin/python --slang /path/to/slang --iverilog-bin /path/to/bin --json /tmp/protect-viewport.json`.

## PLI control points and event regions

The reference model rejects net and variable writes at Preponed and Pre-Observed, rejects the prohibited current-slot insertions, and runs the next-slot events. It rejects PLI callback placement in Observed while property evaluation proceeds. The Pre-Re-NBA and Post-Re-NBA controls read and write state and generate Reactive work that runs before pending Active work.

## Checker free-variable choices

The §17.7 and §17.7.2 test drives an assigned checker variable to 2 and then 1 on separate write and assumption clocks. The reference runner projects the four single-cycle assumption expressions onto a Yosys SAT model. It compares all 36 one-step witnesses and all 21 two-step traces with an independent exhaustive check. Allowing the constant to change adds 60 traces, and an extra contradictory assumption eliminates every two-step solution. [Qualification record](qualification/checker-free-choices-20261127.json)

## VPI base object type reservations

Rerun the compiler check with `python3 tools/run_vpi_base_object_codes.py --headers verilator=/path/to/vltstd --json /tmp/vpi-base-object-codes.json`. Repeat `--headers NAME=PATH` to compare more header sets.

## VPI port indices and input delays

For §37.14, the new test exercises single and multiple indices into ordinary ports with nonzero declared bounds. It programs separate rise and fall delays of 3 and 5 ticks on one module input and reads them back through a fresh handle lookup. The adjacent input uses the same source signal and retains zero delay. The existing interface-port test exercises the separate exception. [Qualification record](qualification/vpi-input-port-delays-20261127.json)

## Implementation limit on automatic coverage bins

Rerun with `python3 tools/run_verilator_automatic_bin_limit.py --verilator /path/to/verilator --json /tmp/automatic-bin-limit.json --observations /tmp/automatic-bin-limit-observed.json`.

## C layout of unpacked union members

Rerun with `python3 tools/run_unpacked_union_c_layout.py --verilator /path/to/verilator --json /tmp/union-layout.json --observations /tmp/union-layout-observed.json`.

## VPI host defaults and compile-bound modes

A second fixture reuses the same two unbound libraries with no compile-bound companion. Reversing their load order reverses their callback order. Both applications still report the selected mode and read `83` from the new design. This covers the default-only setup independently of the mixed-mode case.

## Weak references and class collection

The §§8.29, 8.30.1 and 8.30.5 test passes weak wrappers through a task and a containing class, then observes generated Verilator destructor calls with a reference weak-view adapter under AddressSanitizer. Creating the weak views leaves the strong counts unchanged. One wrapper is collected while its referent is still strongly reachable. After the last strong handle is removed, the two surviving views still reach the queued object at strong count zero. The native destructor hook clears both views with one atomic exchange. A peer object stays live. In the control, keeping one extra native strong handle prevents collection at that observation point. [Qualification record](qualification/weak-reference-collection-20261127.json)

Run `python3 tools/run_weak_reference_collection.py --json /tmp/weak-reference-collection.json` to compile and replay the reference and strong-control cases.

## Class reclaim callbacks and handle release

The §§37.2.2 and 38.36.1 test observes actual generated Verilator destructors under AddressSanitizer. A reference VPI adapter delivers the typespec subscription for both instances of the selected type and the object subscription for the selected instance alone. The independent class has no delivery. During a callback the client reads the class type, 64-bit identity, protection flag and allocation and lifetime properties. The delivered time pointer is null. After the callbacks return, the reference table retires both object handles, property and array-element handles, the method handle, and all four object-specific registrations. The typespec subscription stays active. Holding a real extra strong handle prevents that instance's destruction and delivery during the trial. [Qualification record](qualification/vpi-class-reclaim-20261127.json)

Run `python3 tools/run_vpi_class_reclaim.py --json /tmp/vpi-class-reclaim.json` to reproduce the reference and held cases.

## Automatic frame and thread lifetimes

The tests for §§37.3.7 and 37.3.8 pair the class collection fixture with a fixture that overlaps two calls to an automatic task. In AddressSanitizer-instrumented Verilator code, the reference VPI reads the actual integer, byte, and bit values during frame start and end callbacks. The frame's handles and subscriptions disappear after return, and the calling thread is still alive at the next sample. The reference observes thread creation and destruction and delivers `cbEndOfObject` for both frames and threads. [Qualification record](qualification/vpi-automatic-frame-lifetime-20261127.json)

Rerun with `python3 tools/run_vpi_automatic_frame_lifetime.py --json /tmp/vpi-automatic-frame-lifetime.json` and the class collection command.

## Pure constraint and structure pattern properties

The tests for §§37.34 and 37.72 use Slang to identify a pure constraint, its concrete implementation, and a final constraint that cannot be overridden. Slang diagnoses removing the implementation and overriding the final constraint in separate controls. The parser also identifies the nested structure patterns by their bound variables and analyzes both field arrangements. [Qualification record](qualification/vpi-pattern-constraint-20261127.json)

## Diagram notation and common VPI access

The §37.4.1 checker measures outlines and typefaces in the inventoried IEEE PDF. It classifies object and class definitions and references, the anonymous enclosure, and the symbols nested inside a class definition. The instance reference in a separate figure resolves to its named definition. The anonymous group cannot be resolved through a member name. Changing the solid stroke and the reference typeface causes the checker to reject the corresponding symbols. [Qualification record](qualification/vpi-diagram-key-20261127.json)

The diagram check uses Poppler's `pdftoppm`, pdfplumber, and Pillow. Run `python3 tools/run_vpi_diagram_key.py --pdf /path/to/IEEE_Std_1800-2023_SystemVerilog.pdf --json /tmp/vpi-diagram-key.json`. The licensed PDF and rendered pages remain outside the repository.

## CI and Nightly

Check verifies consistency among the ledger, baselines, hashes, observation points, and reports, and runs the aggregator's regression tests. Nightly recomputes metrics from all runner JSON files for that run and saves the following to the `results` branch:

- `behavior-coverage.md`: results by behavior and environment for that run. Test links point to the commit used for execution.
- `behavior-coverage.json`: aggregates, denominator identification, and mapping/verified-execution status for each behavior ID.
- `behavior-coverage-summary.md` / `behavior-summary.json`: provisional and finalized values, aggregated by chapter and environment.
- `behavior-history/`: counts, denominator identifiers, and execution environments for each run (one file a day).

The history stores aggregates; the detailed JSON for each run stores the status of every registered row. GitHub Actions run summaries also show provisional and finalized values and the number of outstanding items.

Nightly measures the suite commit used for that run. Changes on `main` appear in results only after a run using that commit has completed and its results have been published.

The finalized denominator is 12,332 requirements (the 12,298 approved on 2026-10-28, with 7 rows split on 2026-11-14 and 27 on 2026-11-15). See [Aggregated Summary](../docs/behavior-coverage-summary.en.md) for current design and verified-execution rates and their evidence, and [Denominator review](../docs/denominator-review-20261028.en.md) for the approval rationale.
