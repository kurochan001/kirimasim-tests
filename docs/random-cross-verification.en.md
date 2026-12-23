<a id="モデルに基づくランダムクロス比較"></a>

# Model-based random cross comparisons

[日本語](random-cross-verification.md)

Bounded random comparisons supplement Check's fixed cross regressions in Nightly.
The same stimulus drives a SystemVerilog design and a Python reference, comparing outputs uniquely determined by the standard.
Existing cases, oracles and finite-model denominators remain intact. Random samples and their successes do not increase
fixed-suite test counts, chapter-matrix pass counts or requirement coverage.

As verified on 2026-11-05 JST, [Check and Nightly on `19cd790a`](nightly-results.en.md#latest-verified-checkpoint)
both succeeded. Nightly's thirteen profiles recorded **96 valid passes** on kirimasim `50a897dee62a`, seed `41941310616`.
The random comparison step also succeeded in the [Nightly of 2026-11-14](https://github.com/kurochan001/kirimasim-tests/actions/runs/43533749064) (suite `aef04b93`) and in [Nightly 44631823505](https://github.com/kurochan001/kirimasim-tests/actions/runs/44631823505) of 2026-11-20 JST (suite `03b2e107`), the first verified four-part run; the random comparison artifacts of these runs were not reviewed.
Default Nightly retains thirteen profiles while [targeted exploration and independent checks](#thirteen-profile-stabilization) supply further depth. Two [additional packed profiles](#opt-in-packed-profiles), an [integral-power profile](#opt-in-power-profile), two [wide value profiles](#opt-in-wide-value-profiles), two [wide bit-operation profiles](#opt-in-wide-bit-operation-profiles), a [wide numeric format and scan profile](#opt-in-wide-format-scan-profile) and a [wide bit-query profile](#opt-in-wide-bitquery-profile), nine in all, are available for explicitly selected exploration.

<a id="purpose-and-roles"></a>

## Purpose and roles

For why random inputs still have defined expectations and how this corresponds to an RTL predictor/scoreboard, see [the A5→A3 example](faq.en.md#q46-can-existing-models-support-random-verification-comparisons); [terminology](glossary.en.md#reference-model-and-scoreboard) defines the roles.

The goal is to search for counterexamples involving data-dependent bugs and feature interactions by varying
concrete input values, initial states and operation histories beyond the fixed representative cases.
With the same widths, signs and indexing forms, different values can expose overflow or extension errors;
different write orders can change later reads and observations of untouched bits.
Preserve failures as reproducible evidence and carry confirmed mechanisms into fixed regressions.

- **Fixed regressions and finite interaction models** repeatedly check selected factor combinations and mandatory boundaries.
  Do not replace them with a hope that random sampling will select those boundaries.
- **These random comparisons** explore additional values and sequences within supported profiles. Python generates randomness;
  simulators and references receive the same concrete stimuli. This does not test agreement between simulator random streams
  or the constraint solver behind `randomize()`.
- **Internal-model comparisons and libFuzzer in kirimasim** use the core repository's infrastructure for value semantics,
  scheduling, compilation and related mechanisms. Maintain them separately from this external comparison of SV inputs.
  See the [core validation policy](https://github.com/kurochan001/kirimasim/blob/main/docs/VALIDATION.md).

Passing samples do not prove correctness for all inputs/sequences, coverage of every factor combination or absence of undiscovered bugs.
Features outside the selected profiles are not automatically explored.
Generation uses a distribution defined in code and a seed; automatic adaptation using coverage feedback is not implemented.
Some reference calculations share functions with fixed interaction tests, so repeated random comparisons alone cannot rule out oracle defects.
Combine standard review, hand-calculated boundaries and [reference/runner regressions](../tools/test_random_cross.py).

<a id="verification-process"></a>

## Verification process

![The seed and profile fix the concrete stimuli. The simulator runs the SystemVerilog design and the Python reference computes the expected output. Only a match is a valid pass; anything else is kept, replayed and reviewed.](diagrams/random-cross-flow.en.svg)

1. **Choose legal conditions.** Allocate approximately equal case counts to supported profiles; the seed selects order and legal parameters.
   The [generator and reference module](../tools/random_cross_models.py) define scope and constraints.
2. **Materialize values and history.** For each arithmetic value, choose a boundary candidate with probability 1/4:
   zero, one, all-one bits, the MSB-only pattern or that pattern minus one. Otherwise draw a bit pattern of the selected width.
   Redraw a zero divisor as nonzero; choose array positions within the legal range for the selected slice width.
   Write sequences generate initial state, positions, data and operation order, also injecting X/Z.
   Writing A→reading→writing B→reading in one slice is distinct from reversing A and B.
3. **Create SV and expectations from identical stimuli.** Expose arithmetic results or whole-vector state after operations for comparison
   against standard-derived reference calculations. Check intermediate reads and untouched bits, not just a final value.
4. **Record execution conditions and compare.** Use kirimasim fetched/built immediately before execution and existing normalization/verdict logic.
   Optional comparators receive the same saved SV; compare each tool individually with its expectation.
   Simulator agreement or a majority vote alone is not a pass criterion.
5. **Save and replay.** Keep actual stimuli, SV, expectations, outputs, versions and fingerprints as well as the seed.
   Use [saved-stimulus replay](#immutable-replay) without redrawing. Unsupported, timed-out, unexecuted or stale evidence is not success.
6. **Carry failures into fixed regressions.** Distinguish specification, reference, runner and simulator problems;
   move confirmed mechanisms toward [fixed regression candidates](#failure-regression). Preserve original failure evidence after a successful retry.

Previously used widths or signedness remain eligible. [Duplicate admission](#exploration-admission) applies only to identical optional exploration jobs;
fixed regressions, formal Nightly and explicit replay execute again.

<a id="scope"></a>

<a id="対象と生成方法"></a>

## Scope and generation

The [small SV observation examples](faq.en.md#q50-sv-values-change-observations) explain how X/Z, bit/logic, width and signedness change these expectations.

There are thirteen default Nightly profiles and nine additional opt-in profiles described below. The default thirteen follow. This does not generalize every finite model to arbitrary inputs.

- `expression_context` crosses widths, signedness, destination width and addition/subtraction/multiplication with arbitrary known input bits.
  It reuses the reference in `generators/interaction_expr.py`.
- `division_context` compares natural-width and destination-width quotient/remainder results using
  `generators/interaction_divide.py`, including signed division toward zero. Inputs are known and divisors are nonzero;
  zero division and X/Z inputs remain in fixed regressions.
- `packed_write_sequence` crosses ascending/descending packed declarations, `+:`/`-:` and bit/logic storage.
  Each case fixes its slice width, varying legal positions, data and read/write sequences.
  Whole-vector observations also check preservation of unselected bits and conversion of X/Z in two-state storage.

- `conditional_context` supplies arbitrary four-state branch values to `?:`, crossing signs, destination width (including ±1 bit) and bit/logic storage.
  Known conditions select one branch; X/Z conditions merge bits after context extension, including Z/Z becoming X.
  Truncation and bit-storage conversion happen afterwards. Original branch values and conditions are displayed.
  Branches have equal original widths; one-bit narrow destinations are excluded.
- `package_change_sequence` crosses width, bit/logic, qualified/wildcard/explicit imports, scalar/fixed-array storage,
  blocking/NBA, whole-word/low-bit event sensitivity and logical/case-equality wait conditions.
  It varies initial shared/neighbor/control values and write sequences, comparing two observers and an independent control.
  Observations include always_comb sensitivity through external function reads, notification counts/times/whole-word history,
  current wait predicates and retained wake history. It shares the [fixed cross's mechanism and standard basis](interaction-verification.en.md#package-change-observers)
  without being limited to its eight fixed operations.

- `shift_context` applies `<<`/`>>`/`<<<`/`>>>` to arbitrary four-state source bits, crossing source signedness,
  destination width (±1 bit), bit/logic and 8/32/65-bit signed/unsigned counts.
  Counts mix 0/1, boundaries around original/evaluation widths, all ones, arbitrary bits and partially unknown values.
  Context extension precedes shifting; arithmetic right shifts replicate the sign bit, including X/Z.
  Counts are self-determined: a signed all-ones count is still a huge nonnegative amount and does not propagate its sign/width to the expression.
  Unknown counts produce all X before truncation and bit conversion. Grounds are IEEE 1800-2023 11.4.10, 11.6.1, 11.8.1/2 and 6.11.2.
- `cast_pipeline` exposes intermediate size, signed/unsigned and typed bit/logic casts, crossing source sign, cast width (±1 bit),
  a destination two bits wider than the original, an optional operation and bit/logic storage.
  Signing casts retain width; typed cast types are unsigned; one-bit narrow casts are excluded.
  The optional operation adds signed two-bit positive one, checking conversion into typed bit before subsequent arithmetic.
  Input, cast value and final result are displayed separately. Grounds are IEEE 1800-2023 6.24.1, 6.11.2, 11.6.1 and 11.8.1/2.

- `streaming_context` crosses left/right streaming, pack/unpack, positive slice size, optional three-bit tags and bit/logic storage.
  Inputs and tags are arbitrary; slice sizes include 1/2/3/4/7/8/16/17/32/33 and boundaries around the source width.
  Partial edge blocks are not padded; unpack applies the inverse pack permutation. Total input/output widths match.
  Grounds are IEEE 1800-2023 11.4.14.1/2/3 and 6.11.2. Dynamic arrays, with clauses and unequal-size padding/truncation are excluded.
- `concat_assignment_sequence` crosses total widths 2/32/33/64/65/129 and arbitrary positive two-way partitions,
  RHS width (±1 bit) and sign, each item's bit/logic state, member signedness and blocking/NBA updates.
  Initial values, input words, RHS changes immediately after scheduling, order and repeated writes are saved.
  The model resizes the RHS to the whole concatenation before partitioning and per-item conversion, comparing immediate/next-tick values,
  sign-extended item reads and unsigned concatenation reads. Grounds are IEEE 1800-2023 11.4.12, 10.7, 10.4.1/2, 6.11.2 and 11.8.1/2.
  Targets are distinct static whole variables; overlapping targets, slices and multiple-writer races are excluded.

- `comparison_context` covers ten operators: four relational, logical equality/inequality, case equality/inequality and wildcard equality/inequality.
  It crosses both operand signs, RHS width (±1 bit) and 1/7/33/65/130-bit destinations.
  Inputs are arbitrary four-state words; approximately one-quarter of RHS words are resized copies of the LHS.
  Operands determine the common comparison width/sign; the unsigned one-bit result is separately extended into logic and bit destinations.
  Checks include known mismatches resolving logical equality and RHS-only X/Z wildcards. Grounds are IEEE 1800-2023 11.4.4/5/6, 11.6.1, 11.8.2 and 6.11.2.
- `packed_logic_context` observes all six unary reductions and logical negation for each input.
  It crosses source bit/logic and sign, direct/arbitrary contiguous slice/known zero-or-one prefix, and destination state/width.
  Source bit conversion precedes expression formation; known zero controls AND, known one controls OR, and XOR propagates unknowns.
  Unsigned one-bit results are extended before destination bit conversion. Grounds are IEEE 1800-2023 11.4.9, 11.4.7, 11.6.1, 11.8.1 and 6.11.2.
  Binary logical operators, short-circuit side effects and out-of-range slices are excluded.

- `array_reduction_context` reduces 1–5 elements of fixed/dynamic arrays or queues using sum/product/and/or/xor.
  It crosses element width/sign/state and plain/width+1/int/integer with transformations, observing actual size, supplied/stored inputs, returned/widened values and expression width.
  Element conversion precedes with conversion, reduction in the return type and destination extension. A wider destination alone cannot prevent reduction overflow.
  A singleton returns its transformed element without introducing an extra operation that would turn Z into X. Grounds are IEEE 1800-2023 7.12.3, 6.24.1, 11.8.2 and 6.11.2.
- `unpacked_array_copy_sequence` combines whole/arbitrary legal partial copies between fixed arrays with individual source/target writes.
  It crosses 1–5 elements, nonzero ascending/descending indices and element width/sign/state, using equivalent element types.
  Saved positions are declaration-order ordinals mapped to actual indices. Whole arrays and widened reads expose untouched guards and independent value copies.
  Generation starts with a copy, then changes a copied source element when a second operation exists, followed by copies/writes/repetitions. Initial state and all ordered operations are retained.
  Grounds are IEEE 1800-2023 7.6, 7.4.6, 6.11.2 and 11.8.2. Different element types, overlapping self-copies and dynamic-array copies are excluded.

Most widths are 1/32/33/64/65/129; concatenated assignments start at total width 2. This includes the arithmetic models' legal one-bit operand/destination width differences.
Arithmetic mixes random values with zero, one and type boundaries; write, conditional, package, shift, cast, streaming, concatenation, comparison, reduction and array profiles also generate X/Z.
Profiles receive approximately equal case counts; a seed chooses their order and legal parameters.
For packed_write_sequence, the first operation is a write, the second a read when present, and subsequent operations choose read/write.
Combinations can repeat. Random sampling is not a guarantee of pairwise or three-factor coverage.

The package profile initializes at time zero, arms observers at time one and first writes at time five. One producer updates every five ticks; the immediate destination and next-tick observer state are sampled separately. An initially zero target completes its wait at time one; later changes do not overwrite that first wake history. The sequence starts with a shared-target write, mixes shared/neighbor/control writes with approximately one-quarter repeated writes, and ends with a known-zero shared-target write to check progress. A one-operation case contains only that final write.

Out-of-range or variable observer indices, empty containers, races between independent writers, arbitrary concurrent scheduling, classes, constraint solving and `randomize()` itself are outside scope.
Random generation with multiple legal solutions needs a separate constraint-satisfaction check rather than exact output equality.

The first 2026-11-03 addition expanded the default allocation from three to five profiles. That checkpoint allocated 96 cases as 20/19/19/19/19 to the first five profiles listed above, down from 32 each with three profiles. It retained the total case/vector budget while exploring more mechanisms and changed the default stimulus stream for the same seed.
The subsequent shift/cast checkpoint had seven profiles: 96 cases allocated 14 to each earlier profile and 13 to each new one. At that checkpoint each earlier profile received fewer samples and the default corpus changed from five profiles, while total case/vector, worker and timeout limits were retained.
The streaming/concatenation checkpoint had nine profiles: 96 cases allocated 11 to each of the first six and 10 to each remaining profile. It retained total case/vector, worker and timeout limits while extending scope and changing the default stimulus stream.
The comparison/reduction checkpoint had eleven profiles: 96 cases allocated nine to each of the first eight and eight to each remaining profile. It retained total case/vector, worker and timeout limits while extending scope and changing the default stimulus stream.
The array addition established the default set of thirteen profiles. The default 96 cases allocate eight to each of the first five profiles above and seven to each remaining profile. Each earlier profile receives fewer samples; total case/vector, worker and timeout limits remain unchanged. Default generation changes its stimulus stream for the same seed.
To regenerate the previous eleven-profile corpus, append `comparison_context packed_logic_context` to the nine-profile list below and pass it to `--models`. This explicit selection retains its previous streams, distribution and generated bytes.
To regenerate the previous nine-profile corpus, specify `--models expression_context division_context packed_write_sequence conditional_context package_change_sequence shift_context cast_pipeline streaming_context concat_assignment_sequence`. This explicit selection retains its previous streams, distribution and generated bytes.
To regenerate the previous seven-profile corpus, specify `--models expression_context division_context packed_write_sequence conditional_context package_change_sequence shift_context cast_pipeline`. This explicit selection retains its previous streams, distribution and generated bytes.
To regenerate the previous five-profile corpus, specify `--models expression_context division_context packed_write_sequence conditional_context package_change_sequence`. This explicit selection, like the original three-profile selection, preserves its previous streams, distribution and generated bytes.
To regenerate the old allocation, specify `--models expression_context division_context packed_write_sequence`.
Use `--replay` for saved stimuli rather than regenerating them. The manifest format and original profiles' materialized bytes remain compatible; existing source hashes and reference-drift reporting identify code changes.

```sh
# Explore only array reductions and copy sequences; fetch/build latest main immediately beforehand.
python3 tools/run_random_cross.py \
  --kirimasim /path/to/latest-build/kirimasim --commit VERIFIED_FULL_COMMIT \
  --seed 731 --models array_reduction_context unpacked_array_copy_sequence \
  --cases 96 --vectors 8 --jobs 4 --timeout 5 --time-budget 120 \
  --output my-results/array-profiles-731
```

<a id="limits-and-verdicts"></a>

<a id="件数制限と判定"></a>

## Limits and verdicts

| Setting | Nightly default | Largest value of the CLI |
| --- | ---: | ---: |
| Cases | 96 | 256 |
| Vectors or operations per case | 8 | 32 |
| Workers (`--jobs`) | 4 | 8 |
| Seconds per case (`--timeout`) | 5 | 30 |
| Seconds for all comparisons (`--time-budget`) | 120 | 600 |

Cases not started before the overall deadline become `not_run`; a running case that times out becomes `fail`.
Build time is outside that comparison budget; the complete additional Nightly step has a 15-minute limit.

- `pass`: zero exit, no error diagnostic, and normalized stdout equals the expectation.
- `fail`: output difference, nonzero exit, crash, error diagnostic, timeout or other execution failure.
- `known`: an Icarus/Verilator mismatch without a registered fixed-version oracle; never a pass.
- `unsupported`: kirimasim exits 2 with an unsupported diagnostic.
- `not_run`: the overall budget expires before starting the case.
- `stale`: SV, expectations, manifest, reference code or executable changes during execution.

The comparison CLI exits zero only if every case is a valid pass. Unsupported and unexecuted cases are never passes.
Zero exit from `--generate-only` means successful generation with zero execution passes.
Matching stdout with nonzero simulator exit still fails.

<a id="run-locally"></a>

<a id="最新ビルドで実行する"></a>

## Run a latest build locally

Fetch upstream main immediately before execution and build that commit. Use a dedicated clean simulator checkout to preserve
other work. From that checkout:

```sh
git fetch origin main
git switch --detach FETCH_HEAD
cmake --preset release
cmake --build --preset release
git rev-parse HEAD
build/release/src/driver/kirimasim --version
```

Pass the displayed full commit and its binary path from this repository:

```sh
python3 tools/run_random_cross.py \
  --kirimasim /path/to/kirimasim/build/release/src/driver/kirimasim \
  --commit VERIFIED_FULL_COMMIT --seed 731 \
  --cases 96 --vectors 8 --jobs 4 --timeout 5 --time-budget 120 \
  --output my-results/random-cross-731
```

`--commit` requires a 40-character commit matching the executable's version. This checks build identity, not upstream freshness;
the caller must fetch and build. Output directories must be new or empty so previous evidence is not overwritten.

<a id="replay"></a>

<a id="保存した刺激から再現する"></a>

## Replay saved stimuli

Output includes `manifest.json`, `run.json`, English/Japanese `report.md`/`report.ja.md`, `events.jsonl`, and SV, expectations,
stdout and stderr under `cases/`. The manifest records every actual input and operation, in addition to the seed.
The run records the suite commit and source-change flag, generator version, code hashes, simulator commit/version/binary hash,
input/expectation hashes, return codes and verdicts.

A seed alone may generate different stimuli after generator or environment changes; use the saved manifest for replay.
Again fetch/build immediately before execution and identify that simulator commit:

```sh
python3 tools/run_random_cross.py \
  --kirimasim /path/to/latest-build/kirimasim --commit VERIFIED_FULL_COMMIT \
  --replay my-results/random-cross-731/manifest.json \
  --case case_0007 --output my-results/random-cross-731-replay
```

Omit `--case` to rerun all saved cases. Replay rejects generation options such as seed, count or model selection.
It does not redraw stimuli. With the complete original artifact available, default to its SV and expectations and record differences from current reference materializations separately.
Explicitly select `--reference-policy current` to execute expectations from the current reference.
Manifest-only replay uses current materializations and cannot verify original SV/expectation bytes.
See [reference-change handling](#immutable-replay). Automatic counterexample minimization is not implemented.

Generation and inspection need no simulator:

```sh
python3 tools/run_random_cross.py --generate-only --seed 731 --cases 12 \
  --output my-results/random-cross-731-generated
```

<a id="ci"></a>

<a id="checkとnightlyの役割"></a>

## Check and Nightly responsibilities

[Check](../.github/workflows/check.yml) retains fixed regressions and consistency checks. New checks cover generation,
single-case replay from a saved manifest, byte-identical SV/expectations and tooling unit tests.
Check does not execute random cases on latest kirimasim.

The kirimasim job in [Nightly](../.github/workflows/nightly.yml) fetches/builds upstream main again after the fixed suite,
then immediately executes random comparisons. The seed is the GitHub run ID. A retry of the same run regenerates the same stimuli,
but a changed upstream revision means a new execution on that revision. Any non-pass fails the step;
the ordinary fixed-regression ratchet remains a separate check.

Replay data is saved in the dedicated `random-cross-kirimasim` artifact, and its English report enters Step Summary.
This artifact is outside the publisher's `results-*` selection and does not enter fixed history, charts or requirement coverage.
Local success or saved evidence is not a successful GitHub Nightly execution.

<a id="validation"></a>

<a id="導入時の検証"></a>

## Initial validation

The dated subsections below preserve introduction-time local evidence and its limits.
Their old counts and statements that formal CI had not yet run describe those checkpoints.
The artifact-reviewed formal result is recorded separately in the next subsection, and the later Nightly status at the top of this page.

See [qualification evidence](../coverage/interaction-qualification/random-cross.json) for actual revisions, counts, seeds,
fingerprints and fault detection. The [saved 96-case manifest](../coverage/interaction-qualification/random-cross-manifest.json)
can be supplied to `--replay`. These are not fixed-suite passes. Boundary witnesses and low-order coverage remain in fixed regressions.

<a id="formal-thirteen-profile-checkpoint"></a>

### Formal thirteen-profile verification (checked 2026-11-04 JST)

[Check 41718590448](https://github.com/kurochan001/kirimasim-tests/actions/runs/41718590448) and
[Nightly 41743702063](https://github.com/kurochan001/kirimasim-tests/actions/runs/41743702063) succeeded on suite `9926160a`.
The Nightly random step actually executed all 96 cases, using seed/run ID `41743702063` and attempt 1;
admission was `always_execute`. All thirteen profiles are represented: eight cases per profile for the first five, seven each for the other eight.
Evidence is valid and complete, with zero fail, known, unsupported, not_run or stale results.

The independently fetched/rebuilt random binary is kirimasim `9113955914d878437074f0e3b86a8dca38438080`, GNU 13.3.0;
its SHA-256 is `b348f74d38baa8da4e0d9fdb87c40966b3f6397328408bb340aec477a47f3852`.
The [verification record](../coverage/interaction-qualification/formal-ci-9926160a-20261104.json) records this build separately from the workflow seed,
artifact hashes, all 96 saved-source/expectation/output checks, and independent interpretation of 14 array and eight package SV programs.
Those checks read existing evidence without running a simulator again. The remaining profiles were not independently interpreted by these bounded qualifiers.
Use the run's `random-cross-kirimasim` artifact with `--replay`; do not regenerate its inputs from the seed.
This result does not increase fixed counts or replace the [fixed-suite verdicts](nightly-results.en.md#latest-verified-checkpoint).

The [previous checkpoint](nightly-results.en.md#previous-verified-checkpoint) retains the earlier `e8d991a9` run and its original evidence.

<a id="thirteen-profile-stabilization"></a>

### Stabilizing thirteen profiles and targeted exploration (2026-11-03)

Pause profile additions, maintain formal Check/Nightly, and prioritize deeper targeted exploration, independent checks and failure-to-regression follow-up.
The default 96 cases, eight vectors/operations and allocation remain unchanged; additional exploration supplies depth separately.
The [saved targeted-exploration record](../coverage/interaction-qualification/random-stabilization-20261103.json) runs array reductions,
array-copy sequences, package-change sequences and packed-write sequences at each of seeds 1/731/20261103, with 96 cases and 32 vectors/operations per job.
All 1,152 cases pass on kirimasim `d73d8922dfa2`, fetched, configured and built immediately beforehand.
Every job actually executed and retained admission history; no admission skip counts as a pass.

The new [independent array-SV qualifier](../tools/qualify_random_arrays.py) reads saved declarations, index directions, assignments,
partial copies, with casts, reductions and display expressions, without generator parameters, operation lists or reference helpers.
Only the existing literal decoder is shared; types, widths, signedness, value copies and singleton-aware reduction are implemented separately.
It matches all 576 array programs. The existing [package interpreter](../tools/qualify_pkgwatch.py) matches another 288,
for 864 independently checked actual saved programs. The other 288 packed-write cases use the existing execution/reference comparison,
not these array/package interpreters. The qualifier handles bounded emitted syntax and rejects unknown expressions, extra processes and out-of-range arrays;
it is not a general SystemVerilog implementation.

Original differences and fixed regressions remain intact. This exploration found no new discrepancy, so no fixed regression was added.
For a future difference, replay the saved manifest with the same SV, expectations and stdout/stderr, classify standard/reference/runner/simulator causes,
and carry confirmed mechanisms into the existing fixed regressions without weakening expectations.
Full local artifacts remain under `my-results/random-stabilization-20261103/`, outside fixed-suite, chapter-matrix and requirement coverage counts.

All 901 tool regressions and 13 consistency checks pass. The seven independent-qualifier tests forbid generator/reference helper calls during interpretation, detect changes to actual declarations/assignments and reject unknown syntax. All 115 language pairs and 53,301 local links were checked. These are the local checks at this stabilization checkpoint; the subsequent [formal confirmation](#formal-thirteen-profile-checkpoint) is recorded separately by suite and build revision.

```sh
# Fetch/build latest main immediately beforehand; choose a new output directory.
python3 tools/run_random_cross.py \
  --kirimasim /path/to/latest-build/kirimasim --commit VERIFIED_FULL_COMMIT \
  --models array_reduction_context --seed 731 --cases 96 --vectors 32 \
  --jobs 4 --timeout 5 --time-budget 120 \
  --explore --history my-results/deep-history.sqlite3 --output my-results/deep-array-731
python3 tools/qualify_random_arrays.py my-results/deep-array-731 \
  --output my-results/deep-array-independent-new.json
python3 -m unittest discover -s tools -p test_qualify_random_arrays.py
```

<a id="thirteen-profile-validation"></a>

### Array reduction/copy extension and validation (2026-11-03)

The [thirteen-profile qualification record](../coverage/interaction-qualification/random-cross-thirteen-profiles.json) and
[saved 96-case manifest](../coverage/interaction-qualification/random-cross-thirteen-profiles-manifest.json) preserve this addition.
kirimasim `d73d8922dfa2`, fetched, configured and built from upstream main immediately before execution, passes 352 cases:
96 mixed cases at each of seeds 1/731/20261103 and 32 cases per new profile at the maximum 32 vectors/operations.
No core code changes are introduced. Explicit selection of the previous three, five, seven, nine or eleven profiles retains previous
manifest/SV/expectation hashes at three seeds each. One saved replay per new profile passes with identical original bytes and no reference drift.

Reference checks cover both backgrounds of every fixed array-reduction row and both input phases of every fixed array-copy row.
Separate checks use integer calculations on arbitrary known values, four-state binary-operation tables, singleton X/Z values,
overflow and with-conversion order. Copy checks observe declaration-order mapping across opposite directions,
untouched guards, independence of source/target updates and sign extension. Empty-array results are outside this profile; zero elements are not generated.

Initial direct use of the three-element reduction helper on singletons produced five reference differences, turning Z into X.
Review of the element-value reduction definition in 7.12.3 and the same methods' joined-element expressions in 18.5.7.2 supports
folding only actual binary operations starting from the first element. This corrects the new reference, not kirimasim.
Original failing manifests, SV, expectations, output and reference code remain under `my-results/random-array-singleton-reference-20261103/`.
The same five saved programs pass with the current reference, recording unchanged SV and changed expectations for every case.
Default saved-expectation replay instead records five stale cases and zero passes; original failures are not rewritten as successes.
The qualification includes audit hashes and counts.

Four saved public-tool controls all pass on kirimasim. Fixed Icarus 13.0 records four known compilation rejections;
fixed Verilator 5.052 passes two known-input cases and excludes two X/Z cases as unsupported. No fixed oracles are registered automatically.
Four actual SV mutations all exit normally and differ from original expectations: wrong return width, an extra singleton operation,
wrong source-position mapping and a destroyed partial-copy guard.
Full local artifacts are under `my-results/random-array-20261103/`, outside fixed-suite, chapter-matrix and requirement-coverage counts.

All 894 tool regressions, including 144 random-related tests, and 13 consistency checks pass. The Check generation/single-case-replay CLI, explicit new-profile selection, 115 language pairs and 53,293 local links were checked. Formal GitHub Check and Nightly had not yet run at this introduction checkpoint; see the current formal verification above.

```sh
# Fetch/build latest main immediately beforehand; replay saved stimuli.
python3 tools/run_random_cross.py \
  --kirimasim /path/to/latest-build/kirimasim --commit VERIFIED_FULL_COMMIT \
  --replay coverage/interaction-qualification/random-cross-thirteen-profiles-manifest.json \
  --output my-results/thirteen-profiles-saved-replay
python3 -m unittest discover -s tools -p 'test_random_cross*.py'
```

<a id="eleven-profile-validation"></a>

### Comparison/reduction extension and validation (2026-11-03)

The [eleven-profile qualification record](../coverage/interaction-qualification/random-cross-eleven-profiles.json) and
[saved 96-case manifest](../coverage/interaction-qualification/random-cross-eleven-profiles-manifest.json) preserve this addition.
kirimasim `d73d8922dfa2`, fetched, configured and built from upstream main immediately before execution, passes 352 cases:
96 mixed cases at each of seeds 1/731/20261103 and 32 cases per new profile at the maximum 32 vectors.
No core code changes are introduced. Explicit selection of the previous three, five, seven or nine profiles retains previous
manifest/SV/expectation hashes at three seeds each. One saved replay per new profile passes with identical original bytes and no reference drift.

Reference checks cover every legal fixed comparison row with four inputs and every fixed logical-reduction row with known baselines.
Separate checks use integer comparisons on arbitrary known values, single-bit equality truth tables and independent reduction folds over
all four-state sequences of lengths 1–4. Hand-calculated cases cover RHS-only wildcards, known mismatches and unknowns,
AND/OR controlling values, slice/input-conversion order and unsigned one-bit results widened to 130 bits from signed inputs.
Each reduction vector observes seven operations; these are not counted as separate fixed tests.

Four saved controls all pass on kirimasim and fixed Icarus 13.0. Fixed Verilator 5.052 passes two known-input cases and excludes two X/Z cases as unsupported.
These are not all-simulator successes or automatic fixed-oracle registrations.
Four actual SV mutations all exit normally and differ from original expectations: wrong operand signedness, swapped wildcard operands,
early source bit conversion and incorrect sign extension of a one-bit result.
The qualification embeds the actual control manifest; full local artifacts are under `my-results/random-predicate-20261103/`.
Original inputs, expectations and failure outputs remain intact, outside fixed-suite, chapter-matrix and requirement-coverage counts.

All 878 tool regressions, including 128 random-related tests, and 13 consistency checks pass. The Check generation/single-case-replay CLI, explicit new-profile selection, 115 language pairs and 53,289 local links were checked. Formal GitHub Check and Nightly had not yet run at this introduction checkpoint; see the current formal verification above.

```sh
# Fetch/build latest main immediately beforehand; replay saved stimuli.
python3 tools/run_random_cross.py \
  --kirimasim /path/to/latest-build/kirimasim --commit VERIFIED_FULL_COMMIT \
  --replay coverage/interaction-qualification/random-cross-eleven-profiles-manifest.json \
  --output my-results/eleven-profiles-saved-replay
python3 -m unittest discover -s tools -p 'test_random_cross*.py'
```

<a id="nine-profile-validation"></a>

### Streaming/concatenation extension and validation (2026-11-03)

The [nine-profile qualification record](../coverage/interaction-qualification/random-cross-nine-profiles.json) and
[saved 96-case manifest](../coverage/interaction-qualification/random-cross-nine-profiles-manifest.json) preserve this addition.
kirimasim `d73d8922dfa2`, fetched, configured and built from upstream main immediately before execution, passes 352 cases:
96 mixed cases at each of seeds 1/731/20261103 and 32 cases per new profile at the maximum 32 vectors/operations.
No core code changes are introduced. Explicit selection of the previous three, five or seven profiles retains their
previous manifest/SV/expectation hashes at three seeds each. One saved replay per new profile passes with identical original bytes and no reference drift.

Reference checks cover every legal fixed streaming row, both input phases of every legal fixed concatenation row,
and separate integer calculations across arbitrary concatenation partitions and known values.
A separate block decoder checks streams of lengths 1–132; correctness is not based only on round trips.
Hand-calculated observations distinguish partial-block pack/unpack, old pre-NBA state, captured values after RHS changes,
mixed bit/logic conversion and member sign extension.
Four actual SV mutations all exit normally and differ from original expectations: wrong stream direction,
missing inverse permutation, early concatenation updates and missing per-item bit conversion.

Five saved public-tool controls all pass on kirimasim. Fixed Icarus 13.0 records one pass and four known:
three streaming compilation rejections and one concatenation retaining Z in a bit item.
Fixed Verilator 5.052 records two pass, one known partial-block unpack using the pack permutation,
and two unsupported X/Z cases. None is converted to success or automatically registered as a fixed oracle;
inputs and expectations are not weakened to match differences.
The qualification includes the actual control manifest; full local artifacts are under `my-results/random-struct-20261103/`.
These samples do not enter fixed-suite, chapter-matrix or requirement-coverage counts and are distinct from formal Check/Nightly runs.

All 862 tool regressions, including 112 random-related tests, and 13 consistency checks pass. The Check generation/single-case-replay CLI, explicit new-profile selection, 115 language pairs and 53,285 local links were checked. Formal GitHub Check and Nightly had not yet run at this introduction checkpoint; see the current formal verification above.

```sh
# Fetch/build latest main immediately beforehand; replay saved stimuli.
python3 tools/run_random_cross.py \
  --kirimasim /path/to/latest-build/kirimasim --commit VERIFIED_FULL_COMMIT \
  --replay coverage/interaction-qualification/random-cross-nine-profiles-manifest.json \
  --output my-results/nine-profiles-saved-replay
python3 -m unittest discover -s tools -p 'test_random_cross*.py'
```

<a id="seven-profile-validation"></a>

### Shift/cast extension and validation (2026-11-03)

The [seven-profile qualification record](../coverage/interaction-qualification/random-cross-seven-profiles.json) and
[saved 96-case manifest](../coverage/interaction-qualification/random-cross-seven-profiles-manifest.json) preserve this addition.
kirimasim `d73d8922dfa2`, fetched, configured and built from upstream main immediately before execution, passes 352 cases:
96 mixed cases at each of seeds 1/731/20261103 and 32 cases per new profile at the maximum 32 vectors.
No core code changes are introduced. Explicit selection of the previous five profiles, as well as the original three,
retains previous manifest/SV/expectation hashes at three seeds.
One saved replay per new profile passes with identical original bytes and no reference drift.

Reference checks cover every legal fixed shift/cast row and separate integer calculations on arbitrary known values.
Hand-calculated boundaries cover left shifts after evaluation-width extension, 65-bit all-ones counts,
arithmetic replication of X/Z, unknown counts, cast signedness and typed-bit conversion before addition.
Four actual SV mutations all exit normally and differ from original expectations: arithmetic-to-logical right shift,
ignored count, changed cast signedness and delayed bit conversion. Original inputs, expectations and failure outputs remain intact.

For four public-tool comparisons using the same saved stimuli, kirimasim and fixed Icarus 13.0 each pass all four;
fixed Verilator 5.052 passes two known-input cases and excludes two requiring X/Z as unsupported.
These are not all-simulator successes or automatic fixed-oracle registrations.
Local artifacts are under `my-results/random-bits-20261103/`, outside fixed-suite, chapter-matrix and requirement-coverage counts.

All 846 tool regressions, including 96 random-related tests, and 13 consistency checks pass. The Check generation/single-case-replay CLI, explicit new-profile selection, 115 language pairs and 53,277 local links were checked. Formal GitHub Check and Nightly had not yet run at this introduction checkpoint; see the current formal verification above.

```sh
# Fetch/build latest main immediately beforehand; rerun saved stimuli.
python3 tools/run_random_cross.py \
  --kirimasim /path/to/latest-build/kirimasim --commit VERIFIED_FULL_COMMIT \
  --replay coverage/interaction-qualification/random-cross-seven-profiles-manifest.json \
  --output my-results/seven-profiles-saved-replay
python3 -m unittest discover -s tools -p 'test_random_cross*.py'
```

<a id="five-profile-validation"></a>

### Five-profile extension and validation (2026-11-03)

The [new qualification record](../coverage/interaction-qualification/random-cross-five-profiles.json) and
[saved 96-case five-profile manifest](../coverage/interaction-qualification/random-cross-five-profiles-manifest.json) retain this extension's evidence.
Upstream main `d73d8922dfa2`, fetched, configured and built immediately before execution, passes 352 cases:
96 mixed cases at each of seeds 1/731/20261103 and 32 cases per new profile at the maximum 32 vectors/operations.
No core code changes are introduced. Explicitly selecting the original three profiles retains their previous manifest/SV/expectation hashes at three seeds.
Unit tests independently interpret 216 actual package programs using the [fixed cross's interpreter](../tools/qualify_pkgwatch.py),
in both forward and reverse observer-processing order. Conditional checks include all fixed-model boundary rows,
all single-bit input pairs and hand-calculated context-extension, Z/Z merge and bit-conversion examples.

Saved replay of one case from each new profile passes with identical original SV/expectation bytes and no reference drift.
Four separate saved controls all pass on kirimasim. Fixed Verilator 5.052 passes two known-input cases and excludes two requiring X/Z as unsupported;
fixed Icarus 13.0 passes one and retains three known differences: one conditional X/Z merge and two package compilation rejections.
Original outputs/diagnostics remain in local artifacts. These are not all-simulator successes or automatic fixed-oracle registrations.
Four actual SV faults also exit normally and differ from their original expectations: a wrong conditional branch,
function package binding, early wait and lost notification counts. Preserve original failures and expectations.
Local artifacts are under `my-results/random-profiles-20261103/`.

All 830 tool regressions, including 80 random-related checks, and 13 consistency checks pass. The Check generation/single-case-replay CLI and explicit new-profile selection also pass. All 115 language pairs and 53,273 local links were checked at this introduction checkpoint. Random additions do not increase fixed-suite, chapter-matrix or requirement-coverage counts. Formal GitHub Check and Nightly had not yet run at this introduction checkpoint; see the current formal verification above.

```sh
# Replay the published stimuli; fetch/build latest main immediately beforehand.
python3 tools/run_random_cross.py \
  --kirimasim /path/to/latest-build/kirimasim --commit VERIFIED_FULL_COMMIT \
  --replay coverage/interaction-qualification/random-cross-five-profiles-manifest.json \
  --output my-results/five-profiles-saved-replay
python3 -m unittest discover -s tools -p 'test_random_cross*.py'
```

<a id="exploration-admission"></a>

## Admission of additional exploration

The policy is to repeat fixed regressions and formal Nightly, and prevent only
identical completed **additional exploration jobs** from being submitted again.
No parameter tuple, width, sign, input value or operation is permanently removed
from generation. Explicitly selecting the original three, five, seven, nine or eleven profiles in their original order preserves their random streams and distributions; overall limits are unchanged. Ordered operations, repeated writes and initial state are input;
equal parameter tuples do not imply equal verification.

```sh
python3 tools/run_random_cross.py \
  --kirimasim /path/to/latest-build/kirimasim --commit VERIFIED_FULL_COMMIT \
  --seed 731 --explore --history my-results/exploration.sqlite3 \
  --output my-results/exploration-731-first
# Repeat with a new output directory. Add --force to execute it anyway.
```

The standard-library SQLite database serializes admission of the entire job.
A live owner produces `in_flight`; a dead local owner is marked interrupted and
can be retried. PID start time guards against PID reuse. Use a local database;
an unknown remote owner is never automatically displaced. `--force` permits an
intentional concurrent retry without borrowing any result. Keep interrupted
artifacts; a new run always uses another directory. Fixed-suite runners do not
use this database. `--run-kind nightly` and explicit `--replay` bypass it even
when exploration options are supplied.

Only a valid, complete run with every required simulator/case at `pass` and exit
0 is eligible. Before omission, all saved evidence bytes are checked again.
The latest failed/interrupted/invalid attempt prevents fallback to an older
success. `fail`, `known`, `unsupported`, `not_run`, `stale`, launch failures and
partial comparisons are never reusable. A duplicate or in-flight submission
writes an `admission-only` run and English/Japanese reports, with zero current
passes and no execution results. CLI exit **3** means admission omission, **0**
means all required comparisons passed (or generation-only succeeded), **1**
means a comparison did not pass, and **2** means an invalid request/setup.
Do not treat exit 3 as a successful verification.

Input identity and execution identity are separate. Existing
`stimulus_sha256` still includes the case ID; additive `content_sha256` excludes
only that ID and retains all ordered stimulus. Exact job matching conservatively
also includes administrative IDs, generated SV/expectation bytes, artifact-local
`suite_results.input_digest`, existing `runner_digest`, generator/reference/
normalizer/adapter code hashes, every selected simulator, actual executable and
dependency hashes, version/commit, seed and initialization seed, limits/options,
selection, OS/Python and a hash of the entire inherited environment. Environment
values are not saved. Even irrelevant environment changes may cause a rerun.
Output directory, history database and force are admission controls, not input.

Native shared libraries are discovered with `otool`/`ldd`; macOS shared-cache
libraries use the exact OS build identity. Incomplete dependency evidence always
causes execution, never omission. Icarus compiler backends/configuration and
Verilator's C++ toolchain require a complete inventory: repeated `--dependency
FILE` arguments and `--dependencies-complete` explicitly attest that closure.
Do not attest completeness without identifying those resources. External comparison jobs always execute even with that inventory: their generated
simulation binaries are identified only after compilation, so they cannot establish
an exact prior execution identity at admission. The inventory still strengthens
provenance and stale checks. No external implementation source inspection is needed. Files, code, environment and
executables are checked again after execution; changes invalidate the result.

<a id="immutable-replay"></a>

## Preserve replay evidence and identify reference changes

Supply the **original artifact's** `manifest.json` to `--replay`, with its
`run.json` and `cases/` beside it. Original hashes are verified first. The new
artifact keeps copies under `origin/`, current materializations under
`current-reference/`, and structured differences in `run.json.replay`. Saved SV
and expected bytes are executed by default; changed current SV/expectations
make that observation `stale`, preserving its `observed_status`. Code-hash
changes are separately reported even when materialization is identical.

`--reference-policy current` explicitly tests the saved stimulus against the
current materialization and expectations, while retaining the original evidence
and differences. It does not repair or overwrite the original failure. A lone
manifest can still be replayed without redrawing, but its baseline is
`manifest_only`: it cannot establish what SV/expectation bytes an older run used.
Keep the complete artifact when investigating a failure.

<a id="saved-stimulus-comparison"></a>

## Check the same saved stimulus with public simulators

```sh
python3 tools/run_random_cross.py \
  --kirimasim /path/to/latest-build/kirimasim --commit VERIFIED_FULL_COMMIT \
  --replay my-results/random-cross-731/manifest.json --case case_0007 \
  --icarus /path/to/icarus/bin/iverilog --verilator /path/to/verilator \
  --simulator-seed 1 --timeout 30 --time-budget 120 \
  --output my-results/random-cross-731-public-check
```

The optional adapters invoke existing `run_icarus.run`/`run_verilator.run` in
isolated, time-bounded workers. The saved SV bytes go directly to each runner, including its original helper
paths. Existing expectation metadata keeps priority; only absent metadata uses
the saved sidecar expectation. Stimuli and expectations are not redrawn. Compiler/runtime commands,
stdout/stderr (including partial timeout logs), exit codes and executable hashes
are retained under `comparisons/SIMULATOR/CASE/`. `builds` and `comparisons`
identify each tool; `results`/`counts` remain the kirimasim view for compatibility.
Every required simulator must independently satisfy its expectation for CLI 0.
The shared simulator-specific expectation precedence and known-difference
classification remain intact. Matching tools or a majority vote prove nothing
without the standard-derived model. No fixed-version oracle is auto-registered.

Any saved packed stimulus containing X/Z, including conversion to `bit`, is
conservatively `unsupported` for Verilator. Its two-state output cannot prove
four-state behavior. The Verilator initialization seed is recorded separately;
it does not generate the SV stimuli. No assumption is made about equal tool
PRNG streams or equal constraint solutions. Future `randomize()` exploration
must check constraint satisfaction/state retention instead of solution equality.
Lyra/Ghost runners and external-simulator policy are unchanged; these adapters
do not handle Ghost or expose its private build/profile/diagnostics. Past tool
observations remain dated/versioned evidence, never a current kirimasim pass.

<a id="failure-regression"></a>

## Triage failures and prepare mechanism regressions

Retain the original failed artifact even when a later replay passes. First
separate specification interpretation, reference-model errors, runner errors
and simulator errors. For a reviewed language-level simulator defect:

```sh
python3 tools/promote_random_cross.py \
  --artifact my-results/FAILED_RUN --case case_0007 --simulator kirimasim \
  --classification simulator --confirmed --mechanism context_width \
  --chapter ch11 --lrm '1800-2023 11.8.2' \
  --explanation 'Describe the reviewed rule and observed violation' \
  --output my-results/context-width-draft
```

This verifies original inputs and creates `triage.json` and a fixed `tests/chNN`
draft, retaining the HDL body/expectation and provenance. It does not install the
draft, weaken expectations or register an oracle. Review the cited clauses and
mechanism before moving the draft into the existing chapter/generator, then
run metadata, generator and the relevant simulator checks. The draft reports
`lint_problems` (also on stdout); long literals remain unchanged so formatting
cannot silently remove the failure trigger. Resolve those issues under review
and reconfirm the defect before installing the candidate. Only a valid recorded
fail/known observation with unchanged current reference can become that draft;
pass/unsupported/not_run/stale are rejected. Other classifications create triage
only. Reference/runner defects need tests in their owning Python components;
internal value/scheduler/libFuzzer findings belong to kirimasim's unit/mechanism
matrices, not an unrelated language test. No newly confirmed simulator defect
is implied by the tooling's synthetic failure fixtures.

Formal Check still executes pinned Icarus 13.0 / Verilator 5.052 (5.054 for the tests added until the pin moves); Nightly uses
development builds. Build caches/ccache save compilation, not execution.
Nightly records workflow run ID/attempt separately from the fresh random build
commit. The preceding fixed suite can use an earlier kirimasim revision in the
same workflow; inspect its own result version, not the later random build.
`results_ratchet.py` gates pass→fail and, since the owner's decision of
2026-11-21, pass→unsupported; other transitions are not silently added to that
gate. Fixed boundary witnesses,
fingerprint-qualified interaction snapshots and fixed history remain separate.

<a id="opt-in-packed-profiles"></a>

## Additional opt-in packed profiles (2026-11-17)

Two profiles are implemented in the [generator and reference](../tools/random_cross_packed.py). Select them with `--models`; the default thirteen, Nightly's 96 cases, operation count, worker count and time limits remain unchanged. Those twenty-one remain selectable together; adding the wide bit-query profile makes twenty-two selectable overall. The previous default manifests, SV and expected-output hashes remain unchanged at seeds 1, 731 and 20261117.

- `packed_bounds_sequence` reads and writes four-state packed vectors with negative, zero and nonzero declared bounds. It selects from 21 widths between 1 and 513 bits, with part widths up to 65, crossing ascending/descending declarations, `+:`/`-:`, bit/logic read destinations and signed 32-bit indices. In-range, partially/wholly out-of-range and X/Z indices produce whole-value, part-select and single-bit observations after each operation. Invalid writes are suppressed; partial writes affect only in-range bits. Known inputs that produce X through an out-of-range read are also classified as four-state observations. Grounds are IEEE 1800-2023 11.5.1, 7.4.1 and 6.11.2.
- `packed_field_sequence` combines whole/field assignments, differently sized field copies and whole-value shifts on three-field packed structures. It crosses ten layouts of 9–513 bits, each field's signing, aggregate signing and bit/logic storage. All fields use the same state type; mixed bit/logic fields are not generated. Whole values, individual fields and three-bit-widened field reads expose layout, preserved neighbors, copy extension/truncation and whole-structure arithmetic right shifts. Grounds are 7.2.1, 6.11.2, 10.7, 11.4.10 and 11.8.1.

References use MSB-first character strings. [Regression checks](../tools/test_random_cross_packed_profiles.py) compare 14,336 small three-bit write cases against a separate declared-label dictionary, and packed structures against a separate integer A/B-plane model. These are AI checks, not independent human review.

The [qualification record](../coverage/interaction-qualification/random-packed-20261117/qualification.json) runs 288 cases with eight operations each at seeds 1, 731 and 20261117 on kirimasim `c152d237ac8dbd1b81349e7d578c25504d4ae8d5` (Apple clang 21.0.0 release; release-flag check passed) and Icarus Verilog 13.0. Every case matches both. Expectations for the actual 144 struct cases also match the separate A/B-plane model. Eight actual SV fault mutations are detected by output differences with normal exits on both simulators, while their eight original controls pass both. These are ordered histories in one process, not proof for every input or concurrent behavior.

The [seed 1 manifest and saved SV/expectations](../coverage/interaction-qualification/random-packed-20261117/seed-1/manifest.json) are published. A 96-case saved-artifact replay also matches both simulators with no reference drift. The other two seeds publish manifests and fingerprint extracts; complete local execution artifacts remain in the private work folder. The public qualification record is an extract with original-run hashes, excluding executable paths and raw diagnostic logs. These results are separate from the fixed suite's 13,842 tests and 92.67% requirement design coverage.

```sh
# Explore only the two new profiles with a freshly fetched/built revision.
python3 tools/run_random_cross.py \
  --kirimasim /path/to/latest-build/kirimasim --commit VERIFIED_FULL_COMMIT \
  --seed 731 --models packed_bounds_sequence packed_field_sequence \
  --cases 96 --vectors 8 --jobs 3 --timeout 5 --time-budget 120 \
  --output my-results/random-packed-731

# Replay the published actual SV and expectations without redrawing.
python3 tools/run_random_cross.py \
  --kirimasim /path/to/latest-build/kirimasim --commit VERIFIED_FULL_COMMIT \
  --replay coverage/interaction-qualification/random-packed-20261117/seed-1/manifest.json \
  --jobs 3 --timeout 5 --time-budget 120 \
  --output my-results/random-packed-saved-replay
```

<a id="opt-in-power-profile"></a>

## Opt-in integral-power exploration (2026-11-19)

Select `integral_power_context` through `--models`. Its [stimulus and source writer](../tools/random_cross_power.py) reuses the [fixed integral-power reference](../generators/power_boundaries.py), grounded in IEEE 1800-2023 11.4.3/Table 11-4, 11.6.1, 11.8.1/2 and 6.11.2. It explores base widths 2, 7, 31/32/33, 63/64/65, 127/128/129 and 255/256/257; independently signed 3/8/32/65-bit exponents; W−1, W and 2W+1-bit destinations; and bit/logic storage. Concrete known and X/Z operands mix random bits and type boundaries. Natural-width, direct-context, later-extended captured results and final two-state conversion remain separate observations, alongside complete inputs and type widths.

An exponent is self-determined: its width/sign does not come from the base or assignment destination. A narrow destination does not truncate the base before evaluating a negative-exponent table case, and high unknown base bits still affect the arithmetic result before final truncation. Real operands and an unknown base raised to a known zero exponent are outside this bounded profile. The selected inputs, rather than simulator random streams, determine every expected value.

The default thirteen profiles, 96-case Nightly allocation, operation count and resource limits are unchanged. All fifteen previous profile paths and RNG calls remain intact. Nine representative selection/seed combinations retain their manifest and materialized-source/expectation hashes. The new profile is opt-in local exploration; this addition does not establish a new scheduled Nightly result. Changes to the implementation/dependency inventory are still visible in replay provenance even when an old saved corpus has unchanged bytes.

### Qualification and differences

[Saved inputs and qualification](../coverage/interaction-qualification/random-power-20261119/qualification.json) retain three 96-case corpora at seeds 1, 731 and 20261119, each with eight vectors per case: **288 distinct programs and 2,304 vectors**. These are separate from fixed-suite counts and requirement coverage. Each corpus ran through the actual CLI four times on an isolated Release build of kirimasim 0.1.1 [`a6222f0656d4`](https://github.com/kurochan001/kirimasim/commit/a6222f0656d46fbafc332ba8d8adaebb9273b964), resolved once from GitHub main before building. All **1,152 kirimasim executions pass**, with stable source, reference, input, environment and binary fingerprints. Later core changes are not included in this record.

- Icarus Verilog 13.0 records **240 pass / 48 known**, all with normal runtime exits. First differing vectors occur with negative exponents: base one in 19 cases, signed minus one in 13, zero in 11 and other bases in five. These are input categories, not a proven shared implementation root cause. For example, seed 1 `case_0002` expects integral `1 ** -3` to remain one, while the saved Icarus run returns zero. Seed 1 `case_0047` has an unsigned two-bit base three and a separately signed 32-bit exponent −2147483647; its natural-width result should be zero but is three. Expectations remain standard-derived and unchanged.
- Verilator 5.054 passes all **23 known-only programs at each initialization seed 1 and 73**. The other **265 programs per seed require four-state observations** and the existing random comparator explicitly excludes them as `unsupported`. Its 530 excluded outcome records are not executions or passes.
- Across four kirimasim runs, one Icarus comparison and two Verilator initialization seeds per corpus, the extract contains **2,016 outcome records**: 1,438 pass, 48 known and 530 unsupported. There are 1,486 actual simulator invocations. A comparison requesting Icarus/Verilator exits nonzero when any requested tool differs or is excluded; it is not reported as an all-tool success. Kirimasim-only saved replays exit zero.

Independent AI review interpreted the actual SV and primary clauses, sealing all three output sets before reading their new expected files or writer models. Earlier fixed-power semantics/model were already known. All **18,432 expected lines** and the classification of 265 four-state / 23 known-only cases match. This is AI review, not human review. Thirteen [unit checks](../tools/test_random_cross_power_profile.py) cover hand-derived boundaries, an independent repeated-squaring check, invalid inputs, immutable replay and injected reference drift. [Finite qualification](../coverage/interaction-qualification/random-power-20261119/qualification.json) additionally records sixteen successful wide-context controls and 32 one-edit programs that compile and exit normally but corrupt distinct direct/captured observations. Shared reference helpers, finite examples and passing samples do not prove all inputs correct.

The public extract contains versions, source/input/output hashes, per-case outcomes, original run hashes and all saved SV/expected files. Raw environment inventories, commands and logs remain private. No fixed test, requirement mapping, denominator, baseline, hold or previous random artifact was changed.

### Run and replay

Build and verify the desired core commit first; `--commit` must match the supplied executable. The qualification used three workers, a 30-second per-case bound and a 600-second comparison budget. A kirimasim-only example is:

```sh
python3 tools/run_random_cross.py \
  --kirimasim /path/to/verified-build/kirimasim --commit VERIFIED_FULL_COMMIT \
  --seed 731 --models integral_power_context --cases 96 --vectors 8 \
  --jobs 3 --timeout 30 --time-budget 600 --output my-results/power-731
```

Replay the committed seed 1 corpus without redrawing inputs:

```sh
python3 tools/run_random_cross.py \
  --kirimasim /path/to/verified-build/kirimasim --commit VERIFIED_FULL_COMMIT \
  --replay coverage/interaction-qualification/random-power-20261119/seed-1/manifest.json \
  --jobs 3 --timeout 30 --time-budget 600 --output my-results/power-replay-1
```

The corresponding `seed-731` and `seed-20261119` directories provide the other corpora. Add `--icarus /path/to/iverilog` or `--verilator /path/to/verilator --simulator-seed 73` to request the same additional comparisons; their non-pass outcomes retain the existing nonzero CLI contract. Always use a new output directory to preserve prior evidence.

<a id="opt-in-wide-value-profiles"></a>

## Opt-in wide conditional and comparison exploration (2026-11-19)

Select `wide_conditional_context` and `wide_comparison_context` with `--models`. They reuse the existing [random generation, validation and clause-based materializers](../tools/random_cross_models.py), with optional domains for source widths 255/256/257 and 511/512/513. Conditional destinations are W-1/W/W+1 bits; comparison operands can differ by one bit and unsigned one-bit results are separately observed in logic/bit destinations up to 514 bits. Complete inputs, joint signing, Table 11-20 branch merging, ten comparison operators, RHS wildcard semantics and storage conversion remain visible. A new case chooses known-only or four-state-enabled draws with equal probability; the actual saved X/Z inputs determine exclusion. No default profile, workload count or Nightly resource setting changes.

The [saved qualification](../coverage/interaction-qualification/random-wide-values-20261119/qualification.json) contains three 96-program corpora at stimulus seeds 1, 731 and 20261119, with eight vectors each: **288 programs / 2,304 vectors**, evenly split between the two families. Independent AI derived **4,608 lines** from actual SV before opening new expectations or sampling/model changes, retaining three seals and earlier knowledge of our reference semantics. The 142 four-state and 146 known-only classifications match independent source interpretation. Three initial private drafts preceded balanced sampling and were never adopted or claimed as reviewed. Twelve seed/selection combinations preserve every previous sixteen-profile manifest and source/expected byte, including the thirteen default profiles. Fourteen [unit checks](../tools/test_random_cross_wide_profiles.py) include hand-derived 255/513-bit X/Z results, independent Python integer comparisons for all ten known operators, immutable replay and injected reference drift.

The initial private trial omitted compiler phases under legacy capture and was retained without adoption or publication. The corrected worker captures actual adapter build calls separately from simulation and normalization, rejects nonzero normalization/helper exits, and adds nine subprocess regression tests for success/failure, timeout, restoration, drift and four-state exclusion. The accepted twelve CLI invocations repeat the same unchanged inputs with corrected capture.

Four actual CLI invocations per corpus use kirimasim 0.1.1 `a6222f0656d4`, resolved once from published main for this cohort and matched to the existing isolated Release binary: **1,152 kirimasim executions pass**. Icarus Verilog 13.0 records **281 pass / 7 known** across 288 comparisons. Across initialization seeds 1 and 73 together, Verilator 5.054 records **266 pass / 26 known / 284 unsupported**. The 284 unsupported records are four-state exclusions before compilation, not executions or passes. Separately, **26 known-only wildcard comparisons fail to build** because their RHS is a variable declared four-state, despite known actual values. These remain build failures with preserved compile exit/phase hashes; they are not reclassified as four-state exclusions. Other executed output differences retain their actual statuses. The extract has 2,016 outcomes, **1706 simulator runtime invocations** and 580 comparator build invocations. Kirimasim includes parsing/build work in its command; comparator build/runtime phases are recorded separately.

The first two CLI invocations per corpus request comparators and exit nonzero for differences/exclusions; the later kirimasim-only replays exit zero. Run four replays the saved public corpus, which is later frozen in this commit. All requested cases, input/reference/code/binary/environment fingerprints and raw-run hashes are retained; no failing repetition is dropped. Raw commands, paths, environment and logs stay private. [Finite qualification](../coverage/interaction-qualification/random-wide-values-20261119/qualification.json) adds 32 passing originals and 64 compiled, normally exiting edits that corrupt distinct result observations. These checks are finite and independent AI review is not human review or proof for every input. Random programs do not increase fixed-suite counts, requirement coverage or fixed behavioral history.

For local exploration, build/verify the desired core first:

```sh
python3 tools/run_random_cross.py --kirimasim /path/to/verified-build/kirimasim \
  --commit VERIFIED_FULL_COMMIT --seed 731 \
  --models wide_conditional_context wide_comparison_context --cases 96 --vectors 8 \
  --jobs 3 --timeout 30 --time-budget 600 --output my-results/wide-731
```

Use `--replay coverage/interaction-qualification/random-wide-values-20261119/seed-1/manifest.json` instead of generating inputs to replay the saved corpus; supply a new output directory. Add `--icarus /path/to/iverilog --verilator /path/to/verilator` for comparator evidence. The current driver hashes include the shared wide-literal formatter. Previously saved old-profile stimuli remain byte-identical while the changed driver/dependency provenance is visible.

<a id="opt-in-wide-bit-operation-profiles"></a>

## Opt-in wide shift and cast exploration (2026-11-19)

Select `wide_shift_context` and `wide_cast_pipeline` explicitly with `--models`. These reuse the existing [generation, validation and clause-based materializers](../tools/random_cross_models.py) with source widths 255/256/257 and 511/512/513. Shift destinations are W-1/W/W+1; counts are 32 or 65 bits, covering boundary, huge and partially unknown values. Declared signed counts are still interpreted as unsigned. Size/signing/typed bit/typed logic casts expose their intermediate value before optional signed positive-one addition and W+2-bit storage. Complete inputs and results remain visible, including X/Z removed by an early typed-bit cast. Literal chunking preserves the exact unsigned value. No previous profile, default allocation or resource limit changes.

The [saved qualification](../coverage/interaction-qualification/random-wide-bitops-20261119/qualification.json) contains three stimulus seeds (1, 731, 20261119), each with 96 programs and eight vectors: **288 programs / 2,304 vectors**, split evenly between the families. A new case chooses known-only or four-state-enabled draws with equal probability; actual saved X/Z inputs determine exclusion. There are **150 known-only and 138 four-state programs**. Independent AI seals all **5,760 lines** from actual source before expectations, manifests, the new writer or old helpers, then checks them using separate integer planes/carry calculations. Earlier fixed shift/cast rules were already known. This is AI review, not human review. The calculation covers 783 saturated shift counts, including 300 known counts at least 2^32 and 145 signed-declared negative counts interpreted unsigned; 73 unknown counts; 27 early typed-bit X/Z removals; 528 cast additions and 624 casts without addition. These observations describe these inputs, not exhaustive coverage.

Fifteen [unit checks](../tools/test_random_cross_wide_bitops.py) exercise independently calculated integer shifts, signed/unknown fill, context sizing, early versus late conversion, invalid domains, immutable replay and injected reference drift. Twelve selection/seed combinations retain every previous eighteen-profile manifest and materialized source/expected byte; golden hashes preserve the eighteen-profile stream. The original thirteen-profile Nightly remains unchanged. Three existing unit assertions change only the selectable-profile count from eighteen to twenty.

Four actual CLI invocations per corpus run kirimasim 0.1.1 `a6222f0656d4`, resolved once from published main before this cohort and matched to a rehashed isolated Release binary: **1,152 executions pass**. Icarus Verilog 13.0 compiles/runs all 288 and passes. At initialization seeds 1 and 73 together, Verilator 5.054 compiles/runs the 150 known-only programs per seed, producing **300 passes**. Its **276 four-state exclusions** happen before compilation and are neither executions nor passes. No comparator build failure, output mismatch or timeout occurs in this saved cohort. The extract retains 2,016 requested outcomes, **1,740 runtime invocations and 588 actual comparator builds**, with build/simulation/normalization phase hashes. Kirimasim's command includes parsing/build work; its integrated command is counted separately from comparator builds.

The first two CLI invocations per corpus exit nonzero because requested four-state Verilator comparisons are excluded; later kirimasim-only replays exit zero. Run four replays the saved public corpus, later frozen in this commit. All outcomes and input/reference/code/binary/environment checks remain recorded. Raw command lines, paths, environments and logs stay private; the public extract contains hashes and versions. [Finite qualification](../coverage/interaction-qualification/random-wide-bitops-20261119/qualification.json) adds 32 passing originals and 64 compiled, normally exiting observation changes. Each family includes both signs, storage states and actual known/four-state flags; all four shift operators and five cast kinds are represented. Shift changes corrupt separate low/high result observations. Cast changes corrupt the separately printed intermediate or final result. Finite observation checks do not prove all semantic faults. These random inputs do not increase fixed-suite counts, requirement coverage or fixed behavioral history.

```sh
python3 tools/run_random_cross.py --kirimasim /path/to/kirimasim --commit COMMIT \
  --models wide_shift_context wide_cast_pipeline --seed 1 --cases 96 --vectors 8 \
  --icarus /path/to/iverilog --verilator /path/to/verilator --simulator-seed 1 \
  --output my-results/wide-bit-operations
python3 tools/run_random_cross.py --kirimasim /path/to/kirimasim --commit COMMIT \
  --replay coverage/interaction-qualification/random-wide-bitops-20261119/seed-1/manifest.json \
  --output my-results/saved-wide-bit-operation-replay
```

<a id="opt-in-wide-format-scan-profile"></a>

## Opt-in wide numeric format and scan sequences (2026-11-19)

Select `wide_format_scan_sequence` with `--models`. The [small materializer](../tools/random_cross_format.py) reuses the existing scheduler, word draws, exact literal formatter, declared-sign decimal helper, validation, phase capture and replay CLI. Known-only bit vectors at 255/256/257 and 511/512/513 bits are formatted with `%0b`, `%0h` or `%0d`, then scanned into an equally typed destination reset to all ones. Only hex calls `tolower()`. Each vector separately exposes full input, formatted text and length, parsed bits, conversion count and unchanged source; a final observation checks both declared widths. X/Z, arbitrary format strings, files and floating point are outside this bounded profile.

[Saved inputs and qualification](../coverage/interaction-qualification/random-format-scan-20261119/qualification.json) contain seeds 1, 731 and 20261119, each with 96 programs and eight vectors: **288 programs / 2,304 vectors / 7,200 lines**, including 96 binary, 103 hex and 89 decimal programs. Independent AI sealed three actual-source derivations and a separate bit-string/manual-digit calculation before reading current expectations, manifests, the new writer or existing helpers. Earlier fixed format/scan semantics were already known. All expected bytes match both methods. The saved values include 161 negative decimal texts and 125 minimal zero texts. This is AI review, not human review or exhaustive language coverage.

Fifteen [new unit checks](../tools/test_random_cross_format_profile.py) cover independent digit calculations, signs, widths, zero, hex-only normalization, distinct observations, ordered/repeated vectors, bounded domains, deterministic generation, immutable replay and injected reference drift. Twelve selection/seed combinations preserve all prior twenty-profile source/expectation and manifest bytes. The thirteen defaults and Nightly allocation stay unchanged; selectable profiles increase from twenty to twenty-one. Four previous count assertions change only that total.

Twelve real CLI invocations (four per corpus) use the rehashed isolated kirimasim 0.1.1 `a6222f0656d4` Release binary: **1,152 executions pass**. Icarus Verilog 13.0 records **185 passes and 103 known hex build failures** because this build lacks `tolower()`; those failures never execute a simulation. Verilator 5.054 at initialization seeds 1 and 73 records **398 passes and 178 known decimal scan output mismatches**. All 288 programs are known-only, so none is excluded for four-state semantics. A known result is still a failure to match the normative expectation. No failed result is adopted as an oracle or silently corrected.

The extract retains **2,016 requested outcomes, 1,913 actual runtime invocations and 864 comparator builds**, including 103 failed builds, with raw-record, CLI-log, source/input and per-phase hashes. Successful comparator builds have build/simulation/normalization phases; failed Icarus builds have only a failing build phase. All started runtime and helper processes exit zero; no timeout occurs. Kirimasim's integrated command includes parsing/build work and is counted separately from comparator builds. Each corpus's first two CLI invocations exit nonzero for the retained comparator differences; its kirimasim-only replays exit zero. The fourth invocation replays the saved public corpus later committed here. Code, inputs, expected values, binaries, dependencies and environment remain stable during all runs. Raw paths, environments and logs remain private; public evidence retains hashes and versions.

Finite qualification adds **24 passing originals and 72 compiled, normally exiting corruptions**: both signs and all three radices at 257/513 bits, two programs each. Separate changes corrupt the formatted argument, a parsed middle bit, or the conversion count. These checks demonstrate observation liveness for this set, not all semantic faults. Random programs do not increase fixed-suite counts, requirement mappings or fixed behavioral history.

The Check documentation job's time budget increases from 45 to 60 minutes. Two earlier immutable candidates hit the documented 45-minute job limit; their original logs are retained and only failed jobs are retried at their original SHA. The pinned Ubuntu runner, commands, assertions, simulator jobs, Nightly and benchmark settings are unchanged. This budget change does not claim a proven host-level cause or successful completion of pending CI.

```sh
python3 tools/run_random_cross.py --kirimasim /path/to/kirimasim --commit COMMIT \
  --models wide_format_scan_sequence --seed 1 --cases 96 --vectors 8 \
  --icarus /path/to/iverilog --verilator /path/to/verilator --simulator-seed 1 \
  --output my-results/wide-format-scan
python3 tools/run_random_cross.py --kirimasim /path/to/kirimasim --commit COMMIT \
  --replay coverage/interaction-qualification/random-format-scan-20261119/seed-1/manifest.json \
  --output my-results/saved-wide-format-scan
```

<a id="opt-in-wide-bitquery-profile"></a>

## Opt-in wide bit-vector query sequences (2026-11-19)

Select `wide_bitquery_sequence` with `--models`. The [small bounded materializer](../tools/random_cross_queries.py) reuses the scheduler, existing word draws, exact literal chunking, validation dispatch, CLI phase capture and immutable replay. A logic source at 255/256/257 or 511/512/513 bits has either sign and either packed range direction. Three logic control variables are one bit or W bits wide. Queries count exact 0/1/X/Z states, test onehot/onehot0/unknown, and count the union selected by `a,b,c,a`. Only each control's LSB is used; repeated selected states count once. Inputs, histogram, predicates/selected counts and retained inputs are separate observations; all five return widths are printed. File I/O and arbitrary expressions are outside this bounded profile.

[Saved evidence](../coverage/interaction-qualification/random-wide-queries-20261119/qualification.json) contains seeds 1, 731 and 20261119, each with 96 programs and eight vectors: **288 programs / 2,304 vectors / 9,504 lines**. There are 157 actual four-state and 131 known-only programs, 142 scalar-control and 146 wide-control programs, and 138 ascending/150 descending sources. Full observed controls count toward four-state admission even if their upper X/Z bits would not affect a query. Repeated inputs are kept in order: 406 consecutive repeats and 2,222 vectors with duplicate control states; 82 select three distinct states. These describe this saved sample, not exhaustive coverage.

Independent AI seals three actual-source calculations and a separate reparsed state-plane/LSB-union calculation before current expectations, manifests, the new writer or helpers. Earlier Z query/parser/helper knowledge is disclosed. All 9,504 expected lines match, including 20,736 queries, 1,440 unevaluated width queries and 2,304 retained input groups; all 1,440 declaration positions are checked against reserved keywords. This is AI review, not human review. Fifteen [unit checks](../tools/test_random_cross_query_profile.py) independently use disjoint integer planes and exercise LSB conversion, de-duplication, unknown predicates, signs/directions, distinct observations, ordered repeats, bounded validation, deterministic generation, old-stream goldens, immutable replay and injected reference drift. Twelve named selection/seed combinations preserve all earlier twenty-one-profile manifest/source/expected bytes. Default thirteen and Nightly allocation are unchanged; selectable profiles become twenty-two. Five old count assertions update only that total, and the previous format profile retains its existing index 20.

Twelve actual CLI invocations (four per corpus) use the isolated, rehashed kirimasim 0.1.1 `a6222f0656d4` Release binary, reconfirmed against published main before qualification: **1,152 executions pass**. Icarus Verilog 13.0 compiles/runs and passes all 288. Verilator 5.054 at initialization seeds 1/73 together records **0 passes, 262 known build failures and 314 four-state exclusions**. Every known build failure reports `Unsupported: $countbits with more than 3 control fields` during Verilator's build. IEEE 1800-2023 20.9 allows a control followed by repeated comma-separated controls and removes duplicate selected states; it sets no three-control limit. The four-argument input remains unchanged. No known-only Verilator program in this cohort reaches simulation; the separate four-state exclusions are not build attempts. These legitimate input failures remain build failures, not unsupported exclusions, executed simulations or successful oracle matches. No expected values or simulator behavior are changed to match a tool.

The extract retains **2,016 requested outcomes / 1,440 runtime invocations / 550 actual comparator builds**, including 262 failed builds. Excluded X/Z inputs are never compiled; failed builds never start a simulation. Actual build/simulation/normalization roles, raw-file and CLI-log manifests, inputs, versions, driver hashes and live binary/companion fingerprints remain distinct. Every started runtime/helper process exits zero and no timeout occurs. Kirimasim's integrated command includes parsing/build work and is counted separately from comparator builds. The first two CLI invocations per corpus exit nonzero for retained comparator results; later kirimasim-only replays exit zero. The fourth replays the saved public corpus later committed here. Code, inputs, expected values, binaries, dependencies and environment stay stable. Large raw logs and private paths remain private; public files contain saved stimuli, small records, hashes and versions.

[Finite qualification](../coverage/interaction-qualification/random-wide-queries-20261119/qualification.json) uses **16 passing originals and 32 compiled, normally exiting corruptions**. Both signs, range directions, scalar/wide controls and actual known/four-state flags are represented. One edit changes a histogram count and another inverts a separate onehot0 observation, each in one vector. All changed observations differ from the original expectation. These finite checks do not establish exhaustive semantic fault detection. No fixed tests, mappings or fixed behavioral history are added; previous inputs, corpora, six protected ledgers, baselines, holds and denominators remain unchanged. The inherited Check time budget is unchanged from X.

```sh
python3 tools/run_random_cross.py --kirimasim /path/to/kirimasim --commit COMMIT \
  --models wide_bitquery_sequence --seed 1 --cases 96 --vectors 8 \
  --icarus /path/to/iverilog --verilator /path/to/verilator --simulator-seed 1 \
  --output my-results/wide-bitqueries
python3 tools/run_random_cross.py --kirimasim /path/to/kirimasim --commit COMMIT \
  --replay coverage/interaction-qualification/random-wide-queries-20261119/seed-1/manifest.json \
  --output my-results/saved-wide-bitqueries
```
