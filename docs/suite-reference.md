# Test format, runners and contribution rules

[日本語](suite-reference.ja.md) · [README](../README.md) · [Documentation](README.md)

Run the commands from the repository root. Start with [one test](../README.md#quick-start) or go directly to the [metadata](#metadata), [runners](#running-the-suite), [CI jobs](#workflows) or [contribution rules](#contributing).

<a id="ディレクトリ構成"></a>

## Layout

```text
tests/chNN/<name>.sv            a test, with its metadata header
tests/chNN/<name>.expected      its expected standard output
tests/chNN/<name>.c             C code of a DPI or VPI test
tests/chNN/<other>.sv, .svh     a source or include file that a test names in :files:
tests/chNN/<dir>/               an include directory that a test names in :incdirs:
tests/gen/chNN/<name>.sv        a generated test (do not edit; see "Generated tests")
generators/<generator>.py       a generator of tests and its reference model
generators/generate.py          writes tests/gen/, or checks it with --check
generators/oracles.txt          which releases produce each generated test's output
docs/simulator-differences.md   where Icarus Verilog 13.0 and Verilator 5.052 (and 5.054) differ from the standard
docs/slang-reference.en.md      how the pinned slang is run as a reference, and what its verdicts mean
docs/review-candidates.en.md    how the list of expected results to review is made and read
docs/changing-the-suite.md      what to update and check after a change to a test or document
docs/diagrams/                  the diagrams of these documents, in English and Japanese
docs/suite-reference.md         suite layout, test format, commands and contribution rules
docs/history.md                 records of earlier work, measurements and checks
docs/README.md                  bilingual document index
docs/generators.md              complete generated-test inventory and observation scopes
docs/tests/                     the catalog: every test with what it checks, by chapter
docs/tests/clauses.md           which clauses of the standard the tests cite
docs/glossary.en.md            terminology and abbreviations used by this suite
docs/faq.en.md                 questions about expectations, results, coverage and verification
docs/coverage-depth.md          how many tests each clause has, and the priority gaps
docs/behavior-coverage-summary.en.md requirement coverage, by chapter and simulator
docs/interaction-verification.en.md feature-interaction models, focused execution and evidence rules
docs/interaction-coverage.en.md     planned and executed coverage of registered interaction models
docs/p1-combination-regressions-20261030.en.md reviewed boundaries and run evidence for Issue #21
coverage/combination-gaps.json   reviewed links from Issue #21 candidates to regression tests
docs/requirements-to-tests-method.en.md the method from the standard's PDF to requirements, tests and coverage
coverage/behavior-summary.json  the current behavior measurements and denominator identity
coverage/behavior-history/      saved measurement history with denominator identities (one file a day)
coverage/slang/                 dated records of the slang reference, which are not counted
coverage/human-review.json      the verdicts a person recorded in the sampled human review
coverage/interpretation-splits.json the ledger of tests with contested readings
coverage/sv2023-features.json   the ledger of the features added by 1800-2023 and their tests
tools/run_icarus.py             runs the suite with Icarus Verilog
tools/run_verilator.py          runs the suite with Verilator
tools/run_kirimasim.py          runs the suite with kirimasim
tools/run_lyra.py               runs the suite with Lyra
tools/run_xezim.py              runs the suite with Xezim
tools/run_ghost.py              runs the unreleased guest under its public alias
tools/run_ghost_nightly.py      runs Ghost in Nightly, including the fixtures that need special setup
tools/run_program_vpi.py        records Nightly program/interface VPI probe results, including unsupported cases
tools/suite_progress.py         draws the README's test progress chart from each published Nightly
tools/run_slang.py              runs the pinned slang as a reference that is not counted
tools/normalize_output.py       normalizes a simulator's output before it is compared
tools/suite_results.py          the JSON form of a runner's results (--json)
tools/results_history.py        keeps the nightly history and draws its charts
tools/results_ratchet.py        lists the tests that matched in the previous run and differ now
tools/file_sizes.py             checks that no tracked file exceeds 40 MiB (Check)
tools/differences_status.py     reports the tests of docs/simulator-differences.md on the latest master
tools/review_candidates.py      lists the tests and clauses whose expected results a person should review
tools/review_sample.py          draws the sample for the human review, records verdicts and bounds error rates
tools/interpretation_splits.py  checks the ledger of contested readings and writes its report
tools/sv2023_features.py        checks the ledger of the features added by 1800-2023 and writes its report
tools/metamorphic.py            compares a test with a copy transformed without changing its meaning
tools/draw_diagrams.py          draws the paired diagrams of docs/diagrams/ that have a script
tools/suite_stats.py            counts the tests and keeps both README language versions' tables
tools/suite_catalog.py          writes the catalog of the tests, docs/tests/
tools/coverage_depth.py         writes docs/coverage-depth.md, the depth report
tools/interaction_coverage.py   selects focused cross tests and checks execution coverage
tools/combination_gaps.py       lists Issue #21 regression tests and checks the registry/report
tools/clauses.txt               the clause numbers of the standard, for docs/tests/clauses.md
tools/lint_metadata.py          checks the metadata and the form of the tests
tools/lint_baseline.txt         the problems of existing tests that the check reports as known
tools/new_test.py               writes the skeleton of a new test
tools/matching_kit/             proposes, checks, judges and merges links between requirements and tests
.github/workflows/check.yml     checks the expected outputs with the releases
.github/workflows/nightly.yml   the nightly run
```

The `results` branch holds
`history.json` (one entry per run), `latest/<simulator>.json` (test-by-test
results from each simulator's latest saved run), `charts/*.svg` and the report,
`README.md` (English) and `README.ja.md` (Japanese). Charts have matching
Japanese `.ja.svg` versions. The charts and the report show only the simulators that `tools/`
has a runner for. The history keeps the earlier results only of a simulator that
`RETIRED` in `tools/results_history.py` lists, without drawing them, and drops the
results of any other simulator without a runner. The publish job also writes `behavior-coverage-summary.md`,
`behavior-coverage.md`, `behavior-summary.json`, `behavior-coverage.json`
and `behavior-history/` (one file a day) for behavioral coverage of that run, plus
`interaction-coverage.md` and `interaction-coverage.json` for each simulator's
feature-interaction coverage. It also writes the review candidates,
`review-candidates.md` (English), `review-candidates.ja.md` (Japanese) and
`review-candidates.json`. These three coverage Markdown reports retain
Japanese `.md` filenames and have English `.en.md` counterparts, linked in both
directions. Both languages use the same execution data. The
[Nightly guide](nightly-results.en.md) explains how these differ from the
saved evidence on `main`.
The Nightly publish job normally updates this branch. Local results can also
be imported with their execution time, suite commit and `--source local`.

## Reading the evidence

The suite follows the [sv-tests metadata format](https://github.com/chipsalliance/sv-tests). The first clause in `:lrm:` determines the chapter directory. An implementation-defined format needs an explicit assumption. Test observations avoid unspecified process order, raw random values, default time units and exact diagnostic wording.

### Waveforms

The two [FST header tests](fst-tests-20261029.md) call `$dumpfile("wave.fst")`. The kirimasim runner reads `:fst_file: wave.fst` and passes `--wave=wave.fst` to select FST output.
The thirteen [waveform tests](wave-tests-20261201.md) are also read back as a viewer reads them: `tools/run_wave.py` dumps each design as VCD and as FST and compares both files, read with wellen (the reader of the Surfer viewer), with one expected text.

### From clauses to requirements

The [clause depth report](coverage-depth.md) covers leaves selected by `tools/clauses.txt` in clauses 3–40. A parent citation does not count toward the minimum of two direct tests for each selected leaf. Exclusions include general text, clause 34, some implementation-defined behavior and parts of VCD. The [VCD readback test](../tests/ch21/test_vcd_dump_readback.sv) covers 21.7.2.1–21.7.2.3 and 21.7.5.

The [requirement ledger](../coverage/README.en.md) covers clauses 1–41 and annexes A–Q, including introductions and material excluded from the depth report. The source review covered 1,740 sections. The [summary](behavior-coverage-summary.en.md) counts each requirement once. A [reviewed mapping](test-requirement-matching.en.md) connects the input and expected observation to a requirement. A passing record counts only when the runner and test inputs still match. For an AND group, all members must pass in one run on the same simulator.

See the [denominator review](denominator-review-20261028.en.md), [detailed evidence](behavior-coverage.en.md) and [history](history.md) for the unit of review, later splits and remaining interpretation questions.

The [method from the PDF to tests](requirements-to-tests-method.en.md) describes,
step by step, how the requirements were extracted from the standard, how existing
tests are matched to them and new tests written, how an independent reviewer checks
both, and how the results are merged and measured, with the
[matching kit](../tools/matching_kit/README.md) that the steps use.

### Additional checks

[Random comparisons](random-cross-verification.en.md) use 13 profiles by default. Nine more are available via `--models`. The Nightly job saves stimuli and the seed for replay. [Metamorphic checks](metamorphic.en.md) compare two versions of the same design with changes that should preserve its behavior. These additional checks do not increase the inventory or requirement denominator.

<a id="テストの形式"></a>

## Test format

A test is one SystemVerilog file (a few also have C code, other source files
or include files next to them, see `:dpi_c:`, `:vpi_c:`, `:files:` and
`:incdirs:`). It starts with a
metadata comment, followed by a comment that explains what the test checks,
and then the design.

Start with [this real short test](../tests/ch10/test_declaration_initialization_is_not_driver.sv) and the [input→observation→expectation walkthrough](faq.en.md#q49-read-a-real-test). It explains how the runner can pass a test that never prints PASS.

<a id="メタデータ"></a>

### Metadata

The metadata comment is compatible with sv-tests, which ignores the fields
it does not know.

| Field | Meaning |
| --- | --- |
| `:name:` | Test name, unique in the suite, the same as the file name |
| `:description:` | What the test checks |
| `:tags:` | Directory: `chNN`, the chapter of the first clause in `:lrm:` |
| `:type:` | `simulation` for simulation tests, `elaboration` for illegal designs that must be rejected, or `formal` for SymbiYosys model checks |
| `:formal_case:` | For `:type: formal`, the case in `tools/sva_reference/formal_cases.py` that `tools/run_sby.py` checks; no expected standard output is required |
| `:lrm:` | IEEE 1800-2023 clauses the test checks, for example `1800-2023 11.4.3` |
| `:oracle:` | Where the expected output comes from: `spec` (it was checked against the cited clauses of the standard; `:spec_check:` says by whom), `iverilog@13.0` (Icarus Verilog 13.0 produced it), `verilator@5.052` (Verilator 5.052 produced it), `verilator@5.054` (Verilator 5.054 produced it; only tests added while the pin moves to 5.054, see [the interim pin](simulator-differences.md#verilator-5054-interim)) |
| `:spec_check:` | Who checked a `spec` expectation against the standard: `ai` (an AI model read the cited clauses; no person has checked this test yet) or `human` (a person checked it) |
| `:fourstate:` | Whether the result depends on x or z values (`yes` / `no`). It usually does when the test has x or z literals, tri-state or strength constructs, or x or z in its expected output; a test that applies `$isunknown` or `casex`/`casez` only to known values can be `no`. The lint checks only the x and z literals |
| `:nondeterministic:` | Whether the result can depend on an ordering the standard leaves open |
| `:expected_stdout:` | Expected standard output, or `@<file>` naming a file next to the test. It is the fallback for every simulator that has no field of its own. An empty file is permitted when the test requires a diagnostic that cannot match empty text |
| `:expected_stdout_<simulator>:` | Expected standard output for one simulator: `<simulator>` is `icarus`, `verilator`, `kirimasim` or `lyra`. It wins over `:expected_stdout:`, which may stay as the fallback for the other simulators. Add it only when the difference follows from the standard, such as a form the standard leaves to the tool, and say in the test comment why. Every referenced expectation file is part of the input fingerprint, so a change to any of them invalidates the stored execution evidence |
| `:dpi_c:` | `@<file>`: C code next to the test that implements its DPI imports and calls its exports (chapter 35) |
| `:vpi_c:` | `@<file>`: a VPI application next to the test, which registers its system tasks and callbacks from `vlog_startup_routines` (chapters 36 to 40) |
| `:should_fail_because:` | The design is illegal, for the reason given, and a simulator has to reject it. Such a test has `:type: elaboration`, no expected output (`:expected_stdout:` or a simulator-specific field), and an `:expected_stderr_regex:` that names the place of the error |
| `:expected_exit:` | The exit code that the simulation has to end with: `0`, `nonzero` (above 0) or a number. The standard fixes only that `$fatal` ends the run with an error code (20.10), so the tests use `nonzero` for it |
| `:expected_stderr_regex:` | A Python regular expression for the diagnostic text passed by the runner (see "How a test is judged" below). For an illegal design, an error line must match the reviewed source locations, such as `test_x\.sv:12:`, and any required diagnostic concepts. Appropriate alternative locations can be accepted; unsupported syntax is not evidence of the intended violation. For other tests, the run's messages must match the pattern. The full diagnostic text is not fixed |
| `:args:` | Arguments for the simulation, separated by spaces: plusargs such as `+count=3` |
| `:generator:` | `<generator>@<version>`: the test was written by `generators/<generator>.py` (see "Generated tests") |
| `:interaction_model:` | `<model>@<version>`: the registered interaction model for a generated cross test |
| `:interaction_values:` | `factor=value` assignments for that model; coverage also verifies the generator and execution fingerprints |
| `:issue:` | The issue of this repository that asked for a generated test: its number or its URL. The combination regression tests of Issue #21 have it |
| `:combination_gap:` | The candidate of Issue #21 that a generated test was written for: its identifier in `coverage/combination-gaps.json`, such as `U01`. `tools/combination_gaps.py --check` fails when the identifier or the test is not registered there |
| `:files:` | Other files next to the test, separated by spaces: sources (`.sv`, `.v`), compiled before the test in the order written, and files that the design includes with `` `include ``, whose directory becomes an include directory. Their names do not start with `test_`. Whether the files form one compilation unit or several is left to the tool (3.12.1), and the tests do not depend on it, except the tests with `:compilation_unit:` |
| `:compilation_unit:` | `single`: the test needs use model a) of 3.12.1, in which all files of one command line form one compilation unit. A tool has to provide this use model and use model b), in which each file is its own unit, and it may take either by default. No other value is allowed. A test without the field does not depend on the choice |
| `:fst_file:` | Name of the FST output file. The kirimasim runner selects FST at that path with `--wave=`. |
| `:defines:` | Macros that the simulator defines before the first source file, separated by spaces: `NAME` or `NAME=VALUE` (the `-D` or `+define+` option of a tool). The standard leaves such options to the tool; the tests use them only to set macros that `` `ifdef `` and macro uses then see as if `` `define `` had set them (22.5.1) |
| `:incdirs:` | Include directories, relative to the directory of the test, separated by spaces, where `` `include "<file>" `` looks after the current working directory (22.4); a runner gives them to the simulator after the directories of the include files in `:files:` |
| `:top_module:` | The top-level module or configuration to elaborate. Without it, every module that nothing instantiates is a top-level module (23.3.1). A module selects it and its hierarchy; a configuration selects the design and binding rules it declares (33.4, 33.5.3) |

<a id="合否の判定方法"></a>

### How a test is judged

![A legal design must match normalized output and any requested exit-code and diagnostic checks. An intentionally illegal design must be rejected with the expected error.](diagrams/test-verdict.en.svg)

For how X/Z, bit/logic, width and signedness change observations, see [small SV examples](faq.en.md#q50-sv-values-change-observations); [Q4](faq.en.md#q4-are-expected-outputs-copied-from-a-simulator) explains `:lrm:` versus `:oracle:`.

A test passes when the simulator's standard output, after removing blank lines (including whitespace-only lines)
and the simulator's own banners (see `tools/normalize_output.py` and the
runners), is exactly the expected output. On lines containing text, spaces are preserved. The messages of the severity tasks
(`$info`, `$warning`, `$error` and `$fatal`), whose form the standard leaves to
the tool (20.10), are removed as well, since Icarus Verilog and Verilator
print them on standard output. The exit code and runtime messages are checked
only when the test asks for it with `:expected_exit:` or
`:expected_stderr_regex:`. For runtime checks, Icarus, Verilator, Lyra, Ghost
and Xezim match standard output plus standard error before those messages are
removed; the kirimasim runner matches standard error only.
The new associative-array diagnostic tests therefore detect a missing warning,
or an unwanted warning, even when the normalized standard output matches.
They recognize warning severity markers without fixing the complete message
wording or a source location; see the
[test addition report](associative-gap-tests-20261023.en.md).

An illegal design (`:should_fail_because:`) passes when the simulator rejects
it with an error at the place that `:expected_stderr_regex:` names, and fails
when the simulator accepts it or reports its error somewhere else. For
kirimasim, an error saying that the design uses a construct it does not
support yet makes the test unsupported, as for other tests.

A run that a signal ends (a crash) fails, even when it printed the expected
output first. A compiler that a signal ends fails as well: it did not reject
an illegal design. Every step has a time limit: with Icarus Verilog, 300
seconds for the compilation and for the VPI build and 60 seconds for the run;
with Verilator, 900 seconds for the build and 60 seconds for the run; with
kirimasim, 60 seconds for the C build and 120 seconds for the run; with Lyra, 300 seconds; with Xezim, 120 seconds for the
VPI build and 120 seconds for the run. Ghost allows 60 seconds for the C build and 90 seconds per
simulation, or 180 seconds for the [33-bit unsigned dynamic array product constraint test](../tests/gen/ch18/test_gen_cross_randreduce_33_unsigned_dynamic_product_wide_3_fail_sat_fail.sv).
Nightly temporarily allows 180 seconds each for [constraint block forms](../tests/ch18/test_constraint_block_all_forms.sv)
and the [8-bit signed dynamic array sum constraint](../tests/gen/ch18/test_gen_cross_randreduce_8_signed_dynamic_sum_wide_2_fail_sat_fail.sv)
because both have repeatedly timed out during parallel runs. A step that takes longer
fails as "timed out". The Icarus, Verilator, kirimasim, Lyra and Xezim runners catch unexpected per-test exceptions and continue. An unexpected exception in the Ghost runner can stop the run. The reasons that the runners record name no directory of the machine: a
file of the repository is named relative to it, and the temporary directory,
the directory of the simulator and the home directory appear as `<tmp>`,
`<icarus>` (or `<verilator>`, `<kirimasim>`, `<lyra>`, `<xezim>`) and `<home>`. A
directory name that a simulator cut short in a message appears as `<path>`.

A test whose output depends on the time unit or precision (a nonzero time
printed with `%t`, `$timeformat`, `$printtimescale`, fractional delays or
delays with time units) sets them with `` `timescale `` before its first design
element: the default time unit and precision are implementation-specific
(IEEE 1800-2023 3.14.2.3).

Tests of file input and output (IEEE 1800-2023 21.3 to 21.5) and of SDF
annotation (chapter 32), which write the SDF file they annotate, create files
named after the test in the current directory, and `$coverage_save`
(40.3.2.5) can store coverage data there. The runners run every test in a
temporary directory.

<a id="cコードを伴うテスト"></a>

### Tests with C code

A test with `:dpi_c:` or `:vpi_c:` is the SystemVerilog file together with
its C file, which has the same name. The C file includes only the standard
headers `svdpi.h` (Annex I), `vpi_user.h` (Annex K) or `sv_vpi_user.h`
(Annex M) and those of the C library, and it compiles both as C and as C++
(Verilator compiles it as C++). Guard the opening and closing of
`extern "C"` with `#ifdef __cplusplus` so they are enabled only for C++.
Results are returned to SystemVerilog and printed with `$display` where
possible; C code that prints uses `vpi_printf`, or `printf` followed by
`fflush(stdout)`. The system tasks and functions that a VPI application
registers are named `$vt_...`, except in the test of overriding built-in ones.
sv-tests' runners do not know these fields and compile only
the SystemVerilog file, so such a test fails there.

<a id="期待出力の決め方"></a>

### Where the expected outputs come from

![The expected output is decided from the clauses. The fixed Icarus Verilog release, then the fixed Verilator release with two seeds, may confirm it. Otherwise the oracle is spec alone.](diagrams/oracle-decision.en.svg)

Each expected output is decided from the cited clauses of the standard first.
The test is then run with Icarus Verilog 13.0:

1. If Icarus Verilog produces the expected output, `:oracle:` lists
   `iverilog@13.0` next to `spec`.
2. If it cannot compile the test, or does not follow the standard there, the
   test is run with Verilator 5.052 with two different random seeds for the
   initial values. If Verilator produces the expected output both times,
   `:oracle:` lists `verilator@5.052`. Verilator is a two-state simulator, so
   such tests have `:fourstate: no`. A test that was also run with the other
   release lists both when both produce its expected output. Tests added from
   2026-11-14 until the pin moves to Verilator 5.054 are run with 5.054 and
   list `verilator@5.054` instead
   ([the interim pin](simulator-differences.md#verilator-5054-interim)).
3. If neither simulator follows the standard, `:oracle:` is `spec` alone, and
   the comment of the test says what the standard requires.

A test may keep a separate expectation for one simulator with
`:expected_stdout_icarus:`, `:expected_stdout_verilator:`,
`:expected_stdout_kirimasim:` or `:expected_stdout_lyra:`. That field wins
over `:expected_stdout:`, which stays the fallback for the other simulators.
Add it only when both outputs follow the standard and differ in a form the
standard leaves to the tool, such as the white space of `%p`; the test comment
says why. Every expectation file that any of these fields names is part of the
test's input fingerprint, so changing one invalidates the stored result even
when another simulator uses a different file.

For an illegal design (`:should_fail_because:`), the expected result is that
the design is rejected with an error at the place the test names, and
`iverilog@13.0`, `verilator@5.052` or `verilator@5.054` in `:oracle:` means that the release
rejects it there. A tool that rejects the design for another reason, such as
a construct it does not support, does not count. When such an error falls on
the line the test names, the runner cannot tell the difference: the comment of
the test says so, and `tools/run_icarus.py` shows the test as `NOW MATCHES`
without its `:oracle:` listing `iverilog@13.0`.

A disagreement between a simulator and the expected output is never resolved
by copying the simulator's output: the clause decides. The places found so
far where Icarus Verilog 13.0 or Verilator 5.052 differs from the standard,
and those found with Verilator 5.054 in the tests added while the pin moves, are
listed in [docs/simulator-differences.md](simulator-differences.md).

<a id="svaの独立確認とフォーマルモデル"></a>

### Independent SVA checks and formal models

The [SVA reference evaluator](../tools/sva_reference/README.md) computes results from sampled inputs. [SymbiYosys](#symbiyosys) compares the reference model with independent RTL for the 272 formal cases. The [boundary sweep](sva-formal-expansion-20261026.en.md) overlaps this catalog. Its 111 cases cover Boolean sequence calculations, so the suite counts them separately.

See the [verification guide](sva-reference-formal-verification.en.md) for scope and commands, the [technical report](../tools/sva_reference/FORMAL_REVIEW.md) for saved evidence and the [earlier measurements](readme-records-20261230.md) for the original subsets.

<a id="自動生成テスト"></a>

### Generated tests

The tests under `tests/gen/` are written by the generators in `generators/`.
Each generator has a reference model of the clauses it tests, written from the
standard in Python. The model computes the expected outputs for many small
variations of a test.

![The Python generator writes the test and expected output. Fixed simulator releases check those files and matching cases receive release tokens in the regenerated metadata.](diagrams/generated-test-flow.en.svg)

The [generator catalog](generators.md) lists every current generator, its test count, chapters and observation scope. Counts and both language versions are generated from current metadata.

The docstring of each generator says which rules its model follows and which
combinations it leaves out because the standard does not decide them. Make
changes in the generator and regenerate its files.

```sh
python3 generators/generate.py            # write tests/gen/
python3 generators/generate.py --check    # check that tests/gen/ is up to date
```

The runner JSON files confirm which releases match the model's output.
`generators/record_oracles.py` records matching Icarus 13.0 and Verilator
5.052 or 5.054 releases in `generators/oracles.txt`. The tool updates entries
only for the supplied simulators and selected cases. For Verilator, run the
same cases twice with seeds 1 and 73. A match requires success in both runs.
Cases that depend on X/Z receive no Verilator token. `:oracle: spec` means
the standard-derived model supplies the expectation and no simulator release
is recorded for that case. Use the applicable clause to resolve differences.

To preview changes to the release tokens for one case, set `IVERILOG_BIN` to the
directory containing Icarus 13.0's tools and `VERILATOR_TOOL` to the
Verilator 5.054 executable. Run these commands from the repository root.

```sh
test_file=tests/gen/ch20/test_gen_clog2_limits_w65_signed_variable_top.sv
python3 tools/run_icarus.py --iverilog-bin "$IVERILOG_BIN" --json out/oracle-icarus.json "$test_file"
for seed in 1 73; do
  python3 tools/run_verilator.py --verilator "$VERILATOR_TOOL" --seed "$seed" \
    --json "out/oracle-verilator-$seed.json" "$test_file"
done
python3 generators/record_oracles.py --icarus out/oracle-icarus.json \
  --verilator out/oracle-verilator-1.json out/oracle-verilator-73.json --dry-run
```

Read the per-test `status` in the Verilator result JSON. The runner's terminal
tally counts entries pinned to 5.052, so this 5.054 example can print `0/0`
with a `pass` in the JSON.

Apply the reviewed changes by removing `--dry-run`, then regenerate the tests
and update the README tables and catalogs. If you are saving execution evidence
for the final files, run them again after regeneration. An oracle metadata edit
also changes the input fingerprint. [Contributing](#contributing) ·
[Comparing run snapshots](nightly-results.en.md#compare-run-snapshots)

<a id="スイートの実行"></a>

## Running the suite

The simulation runners need Python 3.10 or later, and have these options in common:

| Option | Meaning |
| --- | --- |
| `TEST ...` | Run only these test files. Every simulation runner excludes `:type: formal`, even when explicitly named. Verilator defaults to tests tagged `verilator@5.052`; `--all` selects all non-formal tests. Icarus, kirimasim, Lyra, Ghost and Xezim default to all non-formal tests |
| `-j N`, `--jobs N` | Run N tests at once (default: 1) |
| `--json FILE` | Also write the result of every test to FILE (see `tools/suite_results.py`) |

The runners differ in the tests they select, the C interfaces they can use and how they classify a test that does not match. Times are limits per test, in seconds.

| Simulator | Runner | Tests run by default | DPI | VPI | Time limits | A mismatch that is not `fail` |
| --- | --- | --- | --- | --- | --- | --- |
| [Icarus Verilog](#icarus-verilog) | `run_icarus.py` | all non-formal | no | yes | VPI build 300, compile 300, run 60 | `known` without `iverilog@13.0` in `:oracle:` |
| [Verilator](#verilator) | `run_verilator.py` | those with `verilator@5.052`; all non-formal with `--all` | yes | without user-defined system tasks | build 900, run 60 | `known` without `verilator@5.052` in `:oracle:` |
| [kirimasim](#kirimasim) | `run_kirimasim.py` | all non-formal | yes | yes | C build 60, run 120 | `unsupported` construct or setup; `known` when only another simulator has an expectation |
| [Lyra](#lyra) | `run_lyra.py` | all non-formal | yes | no | 300 | `unsupported` construct, or any test with `:vpi_c:` |
| [Xezim](#xezim) | `run_xezim.py` | all non-formal | yes | yes | VPI build 120, run 120 | `unsupported` construct or setup |
| [Ghost](#ghost) | `run_ghost.py` | all non-formal | yes | yes | C build 60, run 90 | `unsupported` setup |
| [SymbiYosys](#symbiyosys) | `run_sby.py` | only `:type: formal` | – | – | `--timeout`, 30 by default, for each formal job | none |

[How a test is judged](#how-a-test-is-judged) lists the few tests with a longer limit.

The five runners below pass setup metadata using these options. The [Ghost runner](#ghost) also reads its private runtime profile.

| Field | Icarus Verilog | Verilator | kirimasim | Lyra | Xezim |
| --- | --- | --- | --- | --- | --- |
| `:files:` (sources) | before the test | before the test | before the test | before the test | before the test |
| `:files:` (include files) and `:incdirs:` | `-I` | `-I` | `+incdir+` | `-I` | `-I` |
| `:defines:` | `-D` | `-D` | `+define+` | `-D` | `-D` |
| `:top_module:` | `-s` | `--top-module` | `--top=` | `--top` | `-s` |
| `:compilation_unit: single` | the default | the default | `--single-unit` | not selected | the default |
| `:args:` | to `vvp` | to the model | after the test | after `--` | after the test |

Icarus Verilog and Verilator take use model a) of 3.12.1 by default, so their
runners honour `:compilation_unit: single` without an option. The kirimasim runner
also maps `--compilation-unit=single` and `--compilation-unit=per-file` in
`:args:` to its single-unit option and its per-file default, respectively.

A runner prints one line for each test that does not match (`FAIL`, or
`KNOWN` for a known difference, `UNSUPPORTED` for kirimasim, Lyra and Xezim), and
`tools/run_icarus.py` one for each known difference that matches (`NOW
MATCHES`), then a summary line, and exits with 1 if a test it counts does not
match.

The Icarus and Verilator terminal summaries count tests tagged with `iverilog@13.0` and `verilator@5.052`, respectively. Their JSON output also records an untagged test as
`pass` when it matches. Nightly reads all recorded results, so its denominator
and matching count can differ from the terminal summary. Oracle metadata is
not changed automatically.

### Icarus Verilog

```sh
python3 tools/run_icarus.py -j 8
python3 tools/run_icarus.py --iverilog-bin /path/to/icarus-13.0/bin
```

Each test is compiled with `iverilog -g2012 -gspecify -ginterconnect`: without
`-gspecify` Icarus Verilog ignores specify blocks, and `-ginterconnect` lets it
annotate SDF interconnect delays. For a test with `:vpi_c:`, the C file is
built with `iverilog-vpi` and loaded with `vvp -m`, that is, only when the
design runs. Icarus Verilog takes the return types of user-defined system
functions from a `.sft` file when it compiles, and the runner gives it none:
it takes a call in procedural code as a 32-bit result, and it does not
compile a call in a continuous assignment. Icarus Verilog has no DPI, so the
tests with `:dpi_c:` are known differences. The expected outputs were
checked with Icarus Verilog 13.0; another version can differ, so name the
directory of 13.0 with `--iverilog-bin` when the `iverilog` on `PATH` is
another one.

Where Icarus Verilog 13.0 does not follow the standard, the expected output
follows the standard and `:oracle:` does not list `iverilog@13.0`.
`tools/run_icarus.py` reports such a test as a known difference and does not
count it as a failure (or as `NOW MATCHES` if it matches). The same applies to
tests that Icarus Verilog 13.0 cannot compile; their `:oracle:` lists
`verilator@5.052` (`verilator@5.054` for a test added while the pin moves)
when that release was confirmed, or remains `spec` alone
when neither fixed-release oracle is recorded.

### Verilator

```sh
python3 tools/run_verilator.py -j 8
python3 tools/run_verilator.py --seed 7
python3 tools/run_verilator.py --all -j 8
```

By default this runs only the tests whose `:oracle:` lists `verilator@5.052`
with no test paths. For 5.054, pass the tagged test paths and `--json FILE` to a 5.054 build. Check that every selected entry in `tests` has `"status": "pass"`.

`--all` runs every non-formal test, and counts mismatches without `verilator@5.052` as known differences, including tests tagged only with `verilator@5.054`. Each test is built with
`verilator --binary --timing --coverage-user` and run with random initial
values (`--seed` chooses them); without `--coverage-user`, Verilator does not
run cover statements. Verilator's own lines are removed before comparing: its
banners and its run-time warnings (`%Warning-...`), which it prints on
standard output, for example when the constraints of a `randomize()` call
cannot be met. The runner also filters Verilator's complete bounded queue
overflow warning (§7.10.5) from the output comparison. Diagnostic checks
still see the original messages, and other lines starting with `%Warning:`
remain in the comparison. The model runs with `+verilator+error+limit+1000000`: by
default Verilator stops at the first `$error`, which the standard has report
an error and go on (20.10). Tests whose results depend on random values print only what
the standard fixes, such as whether every constraint held. The C file of a
test with `:dpi_c:` is built into the model; for `:vpi_c:` the model is also
built with `--vpi` and `--public-flat-rw`, but Verilator does not support
user-defined system tasks, which the VPI tests use. Verilator solves the
constraints of `randomize()` with an SMT solver, `z3` by default, which has to
be on `PATH`; without it the tests of randomization do not match.

Most of the time of a test goes into compiling the runtime library of
Verilator, which is the same for every test. With `OBJCACHE=ccache` in the
environment, the makefile of each model compiles through
[ccache](https://ccache.dev), so the library is compiled once, and a later run
also reuses the C++ of the tests that did not change; both workflows do this.

### kirimasim

```sh
python3 tools/run_kirimasim.py --kirimasim /path/to/kirimasim -j 8
```

Each test runs as `kirimasim <test>.sv` in a temporary directory. kirimasim
prints only what the design prints on standard output, so nothing of its own
needs to be removed. A test that uses a construct kirimasim does not support
yet (exit code 2 with an `error: unsupported:` message) is reported as
unsupported. The runner selects non-formal tests. No oracle is based on kirimasim.

**Tests with C code.** The [suite runner](../tools/run_kirimasim.py) compiles the C code of `:dpi_c:` and `:vpi_c:` into a shared library and loads it with `-sv_lib` or `--vpi=`. It uses kirimasim's own `svdpi.h`, `vpi_user.h` and `sv_vpi_user.h`, which it finds from the executable in an installation or a source build; `--include DIR` names another directory. C code that does not compile fails the test, as with the other runners. This happens when these headers do not declare a name that the test uses.

A legal test that reaches a randomization error tagged
`kirima-randomize-no-solver` is unsupported on that build.
A test with `:negative_timing: enabled` runs with
`--negative-timing-checks=on` (§31.9) once a control shows that the build has
the option and that the option, and only the option, delays the references of
negative limits. kirimasim before 0.6.0 has no such option and uses a negative
limit as 0, so on those builds the test is unsupported without running it.
A test marked `:requires_vectored_select: yes` is also unsupported if the only errors prohibit selects on vectored nets. For SDF probes, the runner recognizes specific diagnostics for LABEL annotation of specparams, PORT delays on variable-driven loads and named configuration files. Other SDF errors still fail the probes.

The runner checks the available options and applies each only to the tests that
need it. It enables VPI delay writes with `--vpi-delays` and selects assertion
or FSM measurement with `--code-coverage=assertion` or `--code-coverage=fsm`.
The two interactive tests use `--stop=suspend` to check stop and resume times
and compare the default diagnostics with explicit levels. The include test
separates the working directory, `+incdir+` and `--isystem`. The keyword test
uses `--keywords=1364-2005` and checks rejection under `1800-2023`.
Missing options are reported as unsupported, as are the 18 tests in
`DEDICATED_SETUP` that require library maps or separately compiled cells.

The two `$system` tests are unsupported by default. On a trusted, isolated host,
pass `--allow-system` to `tools/run_kirimasim.py` to run them. The runner checks
the source hashes and passes the option only for temporary copies of those
reviewed inputs. Review any change to the inputs before updating the hashes.
Nightly opts in on `main` only.

When a test has only another simulator's expectation and neither a common
nor a kirimasim-specific expectation, it is `known` and excluded from the
terminal match-rate denominator. Its status is still recorded in JSON.
The two stacktrace fixtures compare the ordered frame names. Source paths
and line numbers in the rendered trace can vary between runs.

### Lyra

```sh
python3 tools/run_lyra.py --lyra /path/to/lyra --commit SHA --cxx c++ -j 8
```

[Lyra](https://github.com/hankhsu1996/lyra) compiles a design through slang
and LLVM into a program and runs it. It builds only on x86-64 Linux and has
no releases, so `--commit` names the commit that was built, which the results
record as the version. Each test runs in a temporary directory as `lyra run`;
without `:top_module:`, slang takes every module that nothing instantiates,
the C file of `:dpi_c:` is given with `--dpi-link`, and the arguments of
`:args:` follow `--`. Lyra keeps what it builds for reuse in a cache
directory that the tests share (`--cache-dir`, or a temporary directory),
and each test is built with `-j 1`. Lyra builds a design with a C++
compiler: the first `clang++` or `c++` on `PATH`, or the one `--cxx` names.
Its libstdc++ has to be 13.2 or newer, and the compiler has to see the C++23
parts of it that Lyra's runtime uses, such as `std::expected`; clang 18 with
libstdc++ 13 does not. The nightly job gives `--cxx c++`, the runner's GCC,
and the results record the compiler and its version. When Lyra cannot
compile what it generated, the reason of the failure also gives the first
error of the C++ compiler. Lyra prints its diagnostics on standard
error and says of every construct it does not carry out yet that it "is not
yet supported", which makes the test unsupported. The lines that Lyra prints
on standard output itself, which open with the place they are about (such as
the count of a cover statement), are removed before comparing, and the lines
that the test prints are kept. An illegal design
is checked with `lyra check`. Lyra has no VPI, so the tests with `:vpi_c:`
are unsupported. No expected output was recorded with Lyra, so every non-formal test
counts.

### Xezim

```sh
python3 tools/run_xezim.py --xezim /path/to/xezim --include /path/to/xezim/include \
  --commit SHA -j 8 --json out/xezim.json
```

[Xezim](https://github.com/aionhw/xezim) is an open-source SystemVerilog
simulator written in Rust, with its own front end (it does not use slang). It
preprocesses, elaborates and simulates in one command. The results record the
first line of `xezim -V` and the commit that was built (`--commit`, or else the
one that `xezim -V` names). Each test runs in its own temporary directory,
which is also Xezim's cache directory. Without a limit Xezim stops at 100 ms
of simulated time, so the runner gives the limit of Xezim's own `run -all`;
a design that calls `$dumpfile` or `$dumpvars` gets `--wave`, without which
Xezim compiles no waveform support. Xezim builds the C file of `:dpi_c:`
itself; the runner builds the C file of `:vpi_c:` against the headers of the
`include` directory of Xezim's source (`--include`) and loads it with
`--vpi-lib`. In `:args:`, kirimasim's `--logfile FILE` becomes `--tee FILE`
and `--compilation-unit=single` is dropped; a test that needs one compilation
unit per file is unsupported, as is one with only another simulator's
expected output or with `:negative_timing: enabled`. The two lines with which
Xezim opens a simulation, the line with which it ends one, its own `[xezim]`
messages and the severity messages are removed from standard output before
comparing; an error saying that a construct "is not supported" makes the test
unsupported. No expected output was recorded with Xezim, so every non-formal
test counts.

### Ghost

Use a private profile with strict LRM checking enabled for every Ghost run,
including single-test reproductions. The same rule applies to Nightly's `GHOST_PROFILE`.

```sh
python3 tools/run_ghost.py --simulator /path/to/simulator \
  --profile /path/to/private-strict-profile.json --include /path/to/include -j 8 \
  --json out/ghost.json
```

Ghost is the runner's label for the configured simulator. In the runs
recorded here, it refers to the private build that was used. The private
runtime profile supplies `arguments`, `environment`, `include_subdirs`, `trailer`,
`banner_pattern` and `severity_pattern`; it stays outside this repository.
The runner uses the common `:expected_stdout:`, checks exit codes and required
diagnostics, and compiles DPI/VPI C sources into shared libraries. Every non-formal test
counts; there are no known-difference exclusions. Tool banners and severity
messages are removed as the profile specifies, while test output is kept.
For the two `$stacktrace` fixtures, the runner compares the ordered frames
and the fixture's other observations. Use the dedicated checkers for
[library maps](../tools/run_verilator_libmap.py) and
[precompiled cells](../tools/run_config_precompiled_cells.py).
The generic Ghost run records these setup requirements as unsupported.
It also records unsupported setup for tests requiring an interactive resume,
a selected keyword set, or staged standard include paths. The dedicated
[Icarus control](../tools/run_icarus_control.py),
[language defaults](../tools/run_language_defaults.py), and
[Slang source](../tools/run_slang_source_checks.py) checkers exercise those cases.
Tests with expectations specific to another simulator are reported as unsupported.
Tests with `:negative_timing: enabled` use the private profile's
`negative_timing_arguments` only after a control verifies the default edge
copies and the enabled shifts for both `$setuphold` and `$recrem`. Without
qualified options their setup is reported as unsupported. A diagnostic restricting
bit or part selection on a vectored net is also a valid unsupported verdict for
tests marked `:requires_vectored_select: yes` (§6.9.2).
The [SDF configuration checker](../tools/run_sdf_config_override.py) qualifies
its reference file syntax before it checks explicit argument overrides.
The [ch32 scale-type test](../tests/ch32/test_sdf_scale_type_members.sv) exercises
the portable task arguments.
Only generic failure reasons and a hash identifying the executable enter
public results. The executable's version and private diagnostics stay private.
If the executable or profile changes during a run, its results are discarded.
Use the simulator commit and binary hash to identify the build when replaying
a result. [Comparing run snapshots](nightly-results.en.md#compare-run-snapshots)

The nightly job reads `GHOST_REPOSITORY`, `GHOST_DEPLOY_KEY`,
`GHOST_PARSER_REPOSITORY`, `GHOST_PARSER_REF`, `GHOST_PARSER_PATH`,
`GHOST_BUILD_TARGET`, `GHOST_EXECUTABLE` (relative to the private checkout)
and `GHOST_PROFILE` from repository secrets. It runs only in this repository;
forks can still run the public simulators. To end the guest appearance, remove
the job and its entry in `publish.needs`, and remove the runner. Its history
will remain saved, following the same rules as other retired participants.

### SymbiYosys

Check [bounded, proof and cover PASS versus expected FAIL](faq.en.md#q21-do-bmc-and-pdr-pass-mean-the-same-thing) before selecting a model and verification scope.

The suite includes 272 tests with `:type: formal`. They name a `:formal_case:`
and are run by `tools/run_sby.py`, which compares the reference evaluator with
an independent RTL model. The Icarus, Verilator, kirimasim, Lyra, Ghost and
Xezim runners exclude them.

```sh
python3 tools/run_sby.py --sby "$SBY_BIN" --json /tmp/sby.json
```

This runner needs Python 3.10 or later and a working SymbiYosys/Yosys/solver
environment. It runs cases sequentially. `--no-prove` omits PDR proofs;
BMC, registered cover jobs and deliberate-error checks still run.
`--timeout N` is passed as the timeout for each formal job. See the
[runner selection record](runner-selection-20261028.en.md) and
[formal verification guide](sva-reference-formal-verification.en.md).

<a id="他のシミュレータ"></a>

### Other simulators

A runner for another simulator needs to do four things for each test: run it
in an empty temporary directory, with the sources, macros, include
directories, top-level module and arguments of its metadata (see the table
above), remove the lines the simulator prints on
standard output by itself, pass the rest through `tools/normalize_output.py`,
and compare the result with the expected output. The runners above are short
and can serve as templates; with `--json` and `tools/suite_results.py`, the
results of a new runner can be added to the nightly history as well.

<a id="ローカルでの結果記録とグラフ生成"></a>

### Recording and drawing results locally

The nightly history can be built from local runs too. For example, to keep a
history in `my-results/`:

```sh
python3 tools/run_icarus.py -j 8 --json out/icarus.json
python3 tools/run_kirimasim.py --kirimasim /path/to/kirimasim -j 8 --json out/kirimasim.json
python3 tools/results_history.py update --history my-results --source local out/*.json
```

`update` compares each simulator with its previous run in the same history,
adds the run to `my-results/history.json`, and draws English/Japanese charts
and `my-results/README.md` / `my-results/README.ja.md`. The example directory
`my-results/` is ignored by Git. A simulator that `tools/` no longer has a runner
for is dropped from the history, unless `RETIRED` in `tools/results_history.py`
lists it; then its results stay but are not drawn. `python3 tools/results_history.py render
--history my-results` draws them again from the history alone.
The defaults use the current time and suite `HEAD`. When importing earlier
results, pass `--time`, `--suite-commit` and `--run-url` with the actual
execution time, suite commit and result location.
The history is kept in the order of the times, and the latest run and each
simulator's latest result are those with the newest time. A run with a time
before a simulator's latest recorded run goes to its place in the history; it
is not compared with another run, and `latest/<simulator>.json` stays that of
the newest run. A `--time` without a UTC offset is read as UTC.

<a id="ワークフロー"></a>

## Workflows

`.github/workflows/check.yml` runs on every push to `main` and every pull
request that changes `tests/`, `tools/`, `generators/`, `docs/`, this
README or its Japanese version, `coverage/`, `bench/`, the speed-benchmark
workflow, the Nightly or parser-checkout workflows,
or the Check workflow itself, and can be started by hand from the Actions
tab (`workflow_dispatch`). It runs these jobs:

- **icarus** builds Icarus Verilog 13.0 from its `v13_0` tag (kept in the
  Actions cache). It runs the [VCD reader controls](../tools/test_vcd_scope_reader.py) with that build before running every non-formal test. Every test whose `:oracle:` lists
  `iverilog@13.0` must match. An untagged test that matches is recorded as `pass` in JSON when requested. An untagged mismatch is `known`.
- **verilator** builds Verilator 5.052 from its `v5.052` tag (kept in the
  cache), installs `z3` for `randomize()` and ccache, whose cache it keeps for
  the next run, and runs the tests whose `:oracle:` lists `verilator@5.052`,
  which must all match.
- **verilator-5054** builds Verilator 5.054 from its `v5.054` tag in the same
  way and checks the JSON for every test tagged `verilator@5.054`. Any result
  other than `pass` fails the job. The step summary gives the match count and
  lists each mismatch with its reason.
  See [the interim pin](simulator-differences.md#verilator-5054-interim).
- **readme** checks that the tables of both README language versions are up
  to date
  (`tools/suite_stats.py --check`), that the generated tests are what the
  generators write (`generators/generate.py --check`), that the catalog
  in `docs/tests/` is up to date (`tools/suite_catalog.py --check`), that
  `docs/coverage-depth.md` is up to date and every in-scope leaf clause has
  two direct tests (`tools/coverage_depth.py --check --minimum-tests 2`),
  and that no test breaks a rule of the metadata or of "Contributing" that
  `tools/lint_metadata.py` checks, other than the known problems of existing
  tests in `tools/lint_baseline.txt`. It also runs the tooling unit tests,
  validates behavioral coverage and its baseline with source review required,
  and checks the freshness of the requirement-matching inventory. It checks the
  ledger of the sampled human review (`tools/review_sample.py check`) and the
  ledgers of contested readings and of the features added by 1800-2023 with
  their reports (`tools/interpretation_splits.py --check`,
  `tools/sv2023_features.py --check`). It validates the
  interaction models, selected witnesses and saved execution report
  (`tools/interaction_coverage.py --check`), the chapter matrices and zero-cell
  triage (`tools/chapter_cross_matrix.py --check`, `tools/chapter_cross_triage.py --check`)
  and the Issue #21 combination ledger (`tools/combination_gaps.py --check`). It also checks the complete generator
  catalog and every English/Japanese document pair, including handwritten-page
  fingerprints and generated translations. It also checks random stimulus generation
  and saved-manifest replay, requiring byte-identical SV and expectations.

`.github/workflows/nightly.yml` is scheduled at 19:23 UTC every day
(04:23 JST the following day), and can be
started by hand as well. For a fresh run of the latest suite and settings,
[dispatch it on `main`](nightly-results.en.md#starting-a-new-run-on-current-main).
GitHub can start a scheduled run hours late when it is busy. Runs do not overlap: one that starts while another is running waits
for it, and a newer one replaces a run that is still waiting. Its results are
reported for the fixed suite, with the kirimasim ratchet and bounded random comparisons
as additional gates. It has these jobs:

- **icarus** builds the latest `master` of Icarus Verilog (kept in the cache
  by its commit) and runs every non-formal test.
- **verilator** builds the latest `master` of Verilator (kept in the cache
  by its commit), installs `z3` and ccache, whose cache it keeps for the next
  night, and runs every non-formal test with `--all`. Each process of the run gets at
  most 6 GB of address space (`ulimit -v`): a design that makes Verilator
  recurse without end would otherwise take all the memory of the runner,
  which stops the job.
- **kirimasim** builds the latest `main` of kirimasim with its `release`
  preset and runs every non-formal test. Then it compares the results with
  `latest/kirimasim.json` of the `results` branch, the previous night's, with
  `tools/results_ratchet.py`, and fails when a test that matched there now
  fails or is unsupported; new tests, known differences and a night without
  previous results do not count. The results are uploaded before, so the night's
  entry has them either way. After the fixed suite it fetches/builds upstream main again
  and runs bounded random comparisons, failing on any non-pass. Replay data uses the
  separate `random-cross-kirimasim` artifact and does not enter fixed-result publication.
- **lyra-build** resolves the latest `main` commit of Lyra in every run and
  passes that SHA to the lyra-shards jobs. The same SHA selects the source checkout,
  build cache and commit recorded with the results. An uncached commit is
  built with Bazel, including LLVM. The executable and its runfiles are copied out of Bazel's tree
  without its location-dependent manifest and saved in the cache.
- **lyra-shards** restores that build in four parallel jobs. Each runs a disjoint part of
  the non-formal tests, selected by the SHA-256 of each portable test id, with the same
  `LYRA_COMMIT`. Each test step stops after 345 minutes and fails, retaining its partial
  log. Shard artifacts are separate from the publishable simulator results.
  Historical timings are in the [archived Lyra notes](readme-records-20261101.md#lyra-runtime-records).
- **lyra** combines the four shards only after all succeed. It checks the exact test
  assignment and input/runner fingerprints, and requires the same version and compiler
  configuration. Missing, duplicate, partial or stale shards fail before a combined
  result is written. Publication receives one complete `lyra.json`.
- **xezim-build** resolves the latest `main` commit of Xezim in every run and
  passes that SHA to the xezim job. Xezim's `Cargo.toml` pins the commit of its
  `xezim-core` dependency, so the SHA names the whole source. An uncached commit
  is built with `cargo build --release` (Clang, the LLVM archive tools and the
  stable Rust toolchain), and the executable and the C headers of `include/`
  are saved in the cache.
- **xezim** restores that build and runs every non-formal test, with each
  process limited to 6 GB of address space as in the Verilator job. The test
  step stops 15 minutes before the job's limit, so the partial log is kept.
- **ghost** privately builds the unreleased guest and runs every non-formal test
  with `tools/run_ghost_nightly.py`. It hands the ordinary tests to the generic
  runner and runs the fixtures that need special setup itself: library maps,
  precompiled cells, an interactive resume, staged standard include paths and a
  selected default keyword set. A contested ch37 program VPI test whose output
  is the verified alternative reading is recorded as a known difference, and a
  test with only another simulator's expected output as not applicable (an
  unsupported test in the counts). Its checkout locations and runtime profile come from secrets. Only
  the public alias, build hash and test verdicts are uploaded; source, checkout
  and build output stay on the runner.
- **publish** collects the `--json` results of the jobs that finished, adds
  them to the history on the `results` branch with
  `tools/results_history.py update`, measures behavioral coverage using only
  that run's result files, writes `differences-on-master.md`, the result on
  the latest `master` of each test that
  [docs/simulator-differences.md](simulator-differences.md) names
  (`tools/differences_status.py`), writes the [review candidates](review-candidates.en.md),
  `review-candidates.md`, `review-candidates.ja.md` and `review-candidates.json`
  (`tools/review_candidates.py`), and pushes the branch. The summary of the run
  lists each simulator's counts, tests whose result changed and behavioral
  coverage. Publishing waits for all six simulator jobs to finish, including
  failed jobs; a successful publish is what updates the chart and report.
  Only a run of `main` publishes: a run started by hand on another branch
  runs the simulators and uploads their results without publishing them.

The [program/interface VPI checker](../tools/run_program_vpi.py) reports observations from the suite’s two [contested tests](../coverage/interpretation-splits.json) separately from [two independent probes](../tests/ch37/program_vpi/) outside the suite. For Lyra, it verifies that the runner skipped both original tests because Lyra has no VPI. It then records the extra probes as unsupported without running them.

The report on the `results` branch and
the progress chart show, apart from the historical counts, a **normative test
match rate**: the applicable tests plus the two probes, without the contested
tests and tool-specific expectations. Unsupported features stay in its
denominator, and a missing result withholds the rate.

A simulator whose nightly job fails before it has results is left out of
that night's entry, and its next run is compared with its last results.
Fixed-suite differences are normally reported without failing the job. A regression from a previous match on kirimasim, a non-pass in the random comparisons or a runner that stops without writing results fails the job.

<a id="変更への参加"></a>

## Contributing

Do not include commercial simulator outputs or diagnostics in issues or comments,
including attachments, screenshots, waveforms, external links, anonymized excerpts
or summaries. Use IEEE 1800-2023 clause references and independently written examples
to explain expected behavior. See the [issue posting policy](faq.en.md#q45-may-i-post-commercial-simulator-output-or-diagnostics-in-an-issue).
The [issue form](../.github/ISSUE_TEMPLATE/report.yml) presents this policy before submission.

Changes that modify, remove, or relax an existing expected result must say
why and cite the IEEE 1800-2023 clause. Do not copy text, figures, or example
code from the standard; describe behavior in your own words and cite clause
numbers.

`tools/new_test.py` writes the skeleton of a new test, with its metadata
and an empty `.expected` file, and TODO where the test still needs its
description, its comment, its design and its expected output:

```sh
python3 tools/new_test.py ch16 test_sequence_and --lrm "16.9.5"
python3 tools/new_test.py ch9 test_illegal_always_comb_delay --lrm "9.2.2.2" --illegal
```

A new test should:

- be named `test_<what it checks>.sv` and placed in `tests/chNN/`, where NN is
  the chapter of the first clause in its `:lrm:`;
- start with the metadata comment and a comment of lines of at most 80
  columns that explains what the cited clauses require and how the test
  observes it; lines of code are at most 100 columns. No comment line starts
  with the word "Verilator": Verilator reads a comment that starts with it as
  a directive and stops with BADVLTPRAGMA;
- print only what the standard fixes, and end with `$finish` or by running
  out of events. An event control on a signal and on a value computed from
  it, such as the output of a continuous assignment, can wake once or twice
  in the same time step, so print such values at fixed times instead;
- be a legal design apart from the one error of an illegal design. In
  particular, an input port in an ANSI port list needs the keyword `var`
  (`input var bit d`) when a net cannot have its type, such as a two-state
  type or a virtual interface: an input port without a port kind is a net,
  and a net has a four-state integral type or an array or structure of them
  (23.2.2.3, 6.7.1);
- if it is an illegal design, give the reason in `:should_fail_because:` and
  anchor `:expected_stderr_regex:` to the error's file and line. For a
  library-map diagnostic about an entire source file, anchor it to the
  declared source file and the specific error. Accept every valid diagnostic
  location and keep the design free of other errors. If a release rejects
  the design because the construct is unsupported, record that in the test;
- have its expected output decided from the standard and, where possible,
  confirmed with Icarus Verilog 13.0 or with Verilator (5.054 until the pin
  moves from 5.052, see [the interim pin](simulator-differences.md#verilator-5054-interim))
  as described in
  "Where the expected outputs come from"; where either release does not follow
  the standard, the place goes into
  [docs/simulator-differences.md](simulator-differences.md) and the
  comment of the test says so.

For each newly reviewed behavior, record its requirement and observation in
[`coverage/behaviors.json`](../coverage/behaviors.json), including boundary and illegal
cases. Keep unreviewed requirements visible rather than inferring behavioral
coverage from the clause citation.

After adding or changing a test, [regenerate the reports](changing-the-suite.md#regenerate-the-reports)
in the order given there and [run the checks](changing-the-suite.md#run-the-checks) of the check
workflow. [Changing the suite](changing-the-suite.md) also covers mapped tests, saved
results, generators, runners and documents.

Update both language versions of handwritten documents, then run
`python3 tools/documentation_languages.py --record` and `--check`. See the
[translation guide](../tools/doc_locales/README.md) and [document index](README.md).
Keep current status in the [README](../README.md) and put dated work and measurements in the [history](history.md).

`tools/lint_metadata.py` reports what a script can check of the rules above:
the fields and their values, a field without a value, a field written twice, a `:name:` that another
test has, an `:expected_stderr_regex:` that does not compile, `:lrm:`, its clauses and the directory, x or z literals in a
test with `:fourstate: no`, the expected output, the fields of an illegal
design and its diagnostic location, the files that the metadata names, the line lengths, comment lines
that start with the word Verilator, a `` `timescale `` when a time is printed,
and TODO left from the skeleton. Its docstring lists the rules.
`tools/lint_baseline.txt` holds, for each test and rule, the number of known
problems; a test that has more problems of a rule than that number is
reported, also when the rule is already listed for it.

Most of the material here was produced with AI assistance (Claude Code,
Codex and OpenCode); people are responsible for checking the expected results
against the standard.
