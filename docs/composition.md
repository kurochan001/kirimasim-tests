# Checking combinations of SystemVerilog features

[English](composition.md) / [日本語](composition.ja.md)

These external checks follow the [composition proposal](https://github.com/kurochan001/kirimasim/blob/e7a1e0c8ec14/docs/notes/composition-proposal.md).
They use the simulator's public commands. The proposal's 9,750 combinations,
compiler diagnostics, build checks and performance measurements belong to
the simulator project. This suite checks observable values and separates
a tool's unsupported syntax from an output mismatch.

<a id="enum"></a>

## Four-state enum membership

For [#163](https://github.com/kurochan001/kirimasim-tests/issues/163) we
keep the [generator's](../generators/enum_runtime_casts.py) expected values.
The source and destination have equal width and signedness. For this case
the suite treats a value as a member when every bit, including X and Z,
matches a declared encoding. X and Z are distinct. Neither acts as a wildcard.

IEEE 1800-2023 §6.19 permits a four-state enumeration to name such a value.
§6.19.4 distinguishes conversion to the base type from checking a value's
validity. §6.24.2 describes checking membership and relates it to a hand-written
case statement. It leaves the comparison operator implicit. We use plain
`case` (§12.5) as a control for this reading. This does not decide the rules
for mixed widths, different signedness or a two-state destination.

[The checker](../tools/compare_enum_casts.py) runs the original and a temporary
copy with each cast replaced by a plain case. Each branch assigns the named
enumerator. A miss returns zero without writing. Both programs must match the
same six lines, including the adjacent guard and the count of calls to the
source function.

```sh
python3 tools/compare_enum_casts.py --kirimasim "$KIRIMASIM" --json enum-check.json
```

The command exits with status 1 for any difference. The
[2026-12-22 record](../coverage/qualification/enum-runtime-20261222.json)
contains the input hashes and outcomes for kirimasim 0.7.1 `e7a1e0c8ec14`.
The counts below apply separately to the VM, a native request and replay
of saved SIR. A native request can still use the VM for some operations.

| Input group | Tests | Cast matches | Plain case matches |
|---|---:|---:|---:|
| Known values | 72 | 72 | 72 |
| Declared X/Z and a one-bit miss | 72 | 0 | 72 |

In `e7a1e0c8ec14` the cast on line four rejects the exact encoding and leaves `HIGH` in place.
The following miss preserves that value. The checker recognizes this outcome
only if all other fields also agree. Ghost and Xezim 0.11.8 matched all 144
original tests. Icarus 14.0 devel `eb2f75a2` stopped at the enum cast in 96 tests and
at the unpacked structure in the other 48.

The [decision in kirimasim #335](https://github.com/kurochan001/kirimasim/issues/335)
and the [updated value specification](https://github.com/kurochan001/kirimasim/blob/76cc86356/docs/spec/VALUE_SEMANTICS.md)
use exact four-state membership. The [recheck at `76cc86356`](../coverage/qualification/enum-runtime-20261222-76cc86356.json)
used the same checker and identical hashes for all 144 inputs. Both groups
now match in all three execution modes, with 864 matches across the two
forms. We kept every generated test and expected value unchanged.

<a id="focused"></a>

## Focused examples and controls

We added 18 simulations on 2026-12-22. Each linked run also includes seven
existing controls. The counts here cover the 18 new tests and show the
statuses written by each runner. In particular, `known` can include a
compile failure, timeout or result outside the tool's oracle set. A zero
in the fail column alone says little about support.

| Run | Pass | Fail | Unsupported | Known |
|---|---:|---:|---:|---:|
| [kirimasim 0.7.1](../coverage/results/composition-20261222-kirimasim-e7a1e0c8.json) | 6 | 4 | 8 | 0 |
| [Icarus 13.0](../coverage/results/composition-20261222-icarus13.json) | 2 | 0 | 0 | 16 |
| [Icarus 14.0 devel](../coverage/results/composition-20261222-icarus14-eb2f75a2.json) | 4 | 0 | 0 | 14 |
| Verilator 5.054 ([1](../coverage/results/composition-20261222-verilator5.054-seed1.json), [73](../coverage/results/composition-20261222-verilator5.054-seed73.json)) | 10 | 0 | 0 | 8 |
| [Xezim 0.11.8](../coverage/results/composition-20261222-xezim-5b13f049.json) | 8 | 10 | 0 | 0 |
| [Ghost](../coverage/results/composition-20261222-ghost.json) | 10 | 8 | 0 | 0 |

Verilator’s known differences include a [queue row reference](simulator-differences.md#queue-row-20261222)
checked at two positions with the standard as the oracle.

For kirimasim `e7a1e0c8ec14` the four mismatches and eight unsupported cases
break down as follows.

- [One-bit updates](../tests/ch11/test_constant_function_scalar_one_bit_update.sv)
  yield 2 and 3 after postfix operations. The prefix operations and
  [selected bit](../tests/ch11/test_constant_function_selected_one_bit_update.sv)
  give 0 and 1. See [#336](https://github.com/kurochan001/kirimasim/issues/336).
- Both the [sequence](../tests/ch16/test_sequence_formal_cast_sum_width.sv)
  and [property](../tests/ch16/test_property_formal_cast_sum_width.sv)
  lose the carry in a two-bit formal and let a wider comparison propagate
  through a one-bit formal. The untyped and explicit-cast controls pass.
  See [#337](https://github.com/kurochan001/kirimasim/issues/337).
- A [standalone matrix](../tests/ch7/test_structure_matrix_member_defaults.sv)
  takes its defaults and preserves them on a copy. Seven container cases
  stop with unsupported diagnostics. Four require a multidimensional member,
  two pass a one-dimensional member by reference and one formats an entire
  associative array. The reference tests alter other entries while a task
  waits. Pattern checks use the field names and valid enum names for
  `%p`. Only the surrounding markers and original data are checked for
  `%0p` because its spelling is implementation specific.
  See [#338](https://github.com/kurochan001/kirimasim/issues/338).
- Two imports read identical arrays indexed from 3 down to −1.
  The [open formal](../tests/ch35/test_dpi_open_formal_descending_negative_index.sv)
  preserves both bounds and gives 35 then 45. The
  [fixed formal](../tests/ch35/test_dpi_fixed_formal_descending_negative_index.sv)
  is unsupported. See [#339](https://github.com/kurochan001/kirimasim/issues/339).
- The [SV_MASK tokens](../tests/ch35/test_svdpi_h_mask_expansion_only.c)
  differ. The existing [signed macro check](../tests/ch35/test_svdpi_h_signed_bits_macro_tokens.c)
  also differs. The [numeric checks](../tests/ch35/test_svdpi_h_mask_numeric_boundaries.c)
  pass. They cover masks at 0, 1, 30 and 31, both choices of bit N at 0, 1
  and 30, and both full-word extractions at 32. We avoid a direct mask at
  32 and a signed shift into the sign bit in C. See
  [#271](https://github.com/kurochan001/kirimasim/issues/271).

The seven controls include a nonconstant member initializer and the
original queue argument. The latter had an [incorrect rejection criterion](#arguments).
Use suite revision `4c95b1ca5` to reproduce the historical inputs. The five
DPI controls check macros, sized imports and range conventions.
To repeat the 25 tests, point the two variables at the binary and the
directory containing its headers. The command exits with status 1 for
mismatches.

```sh
python3 tools/run_kirimasim.py --kirimasim "$KIRIMASIM" \
  --include "$KIRIMASIM_INCLUDE" --json recheck.json -j 3 \
  $(python3 -c 'import json
p = "coverage/results/composition-20261222-kirimasim-e7a1e0c8.json"
for name in json.load(open(p))["tests"]:
    print("tests/" + name + ".sv")')
```

<a id="division"></a>

## Wide division

[Seed 20261221040](../tests/ch11/test_unsigned_divmod_seed_20261221040.sv)
has a 192-bit dividend and a 65-bit divisor.
[Seed 20261221054](../tests/ch11/test_unsigned_divmod_seed_20261221054.sv)
has two 128-bit operands. The [unit test](../tools/test_composition_division.py)
reads the actual literals, computes Python `divmod`, verifies reconstruction
and the remainder bound, then compares both padded hexadecimal results.

```sh
python3 -m unittest discover -s tools -p 'test_composition_division.py'
```

Both reductions matched kirimasim. With Icarus 14.0 devel `eb2f75a2`,
the original 300 RTL programs from 20261221000 also agreed. All 300
object programs matched the Python model. The
[13.0 observations](simulator-differences.md#composition-20261222)
remain separate.

[Division by a selected one](../tests/ch11/test_continuous_division_by_selected_one.sv)
reduces seeds 20300009788 and 20300009857. It samples a continuous assignment
and evaluates the same division procedurally after one time unit. Both
forms must retain the full dividend. A 64-bit input and a divisor of three
serve as controls. The unit test reads the three literals and checks the
selected bits, the padded quotients and the remainders using Python integers.
See the [Icarus results](simulator-differences.md#selected-one).

<a id="widths"></a>

## Repeating the width checks after a front-end change

[The width checker](../tools/check_composition_widths.py) generates 88 small
modules. A source hash and the names and values of failed observations are
recorded for each. Use `--list` to find case names and `--case` to isolate
one. A difference or an incomplete run exits with status 1.

```sh
python3 tools/check_composition_widths.py --kirimasim "$KIRIMASIM" --json widths.json
python3 tools/check_composition_widths.py --case sequence_logic_128_forward --print
```

The assertion matrix covers 2 declaration kinds × 2 operand types (`bit`
and `logic`) × 7 operand widths (1, 7, 31, 32, 63, 64, 128) × 3 routes
(named, default and forwarding through the same formal type) × 3 expressions
(add, subtract and left shift) × 6 contexts. The wider formal reaches 129 bits.
These are 1,512 independently chosen observations. The proposal's original
matrix has the same count but different inputs, so the two failure counts
cannot measure a change over time.

Each expression crosses the original width. The two typed checks test a
wider destination inside a concatenation and a matching destination
inside a wider comparison. Two untyped checks expect the expression's
own width in both contexts (§16.8, F.4.1.1). Two explicit casts supply
controls. The update matrix checks both initial values, both operators,
prefix and postfix, scalar and selected operands, and both types. It
observes each once at elaboration and once in a procedural call.

| Run on 2026-12-22 | Assertion matches | Differences | No result | Update matches | Differences |
|---|---:|---:|---:|---:|---:|
| [kirimasim 0.7.1](../coverage/qualification/composition-widths-20261222.json) | 1,008 | 504 | 0 | 60 | 4 |
| [kirimasim `c0d876873`](../coverage/qualification/composition-widths-20261222-c0d876873.json) | 1,512 | 0 | 0 | 64 | 0 |
| Ghost | 1,260 | 252 | 0 | 60 | 4 |
| Xezim 0.11.8 | 840 | 672 | 0 | 56 | 8 |
| Verilator 5.054 | 840 | 96 | 576 | 64 | 0 |

For kirimasim `e7a1e0c8ec14` all 88 modules gave the same individual results
in the four-state VM, the two-state VM, a native request and saved SIR
replay. All 252 wide and 252 narrow checks differed. Both untyped and
both explicit controls always passed. The four update differences were
postfix operations on scalar constants, increment from 1 and decrement
from 0 for each type. The selected bits and procedural calls passed.
The other simulators were checked separately with the same generated
sources. Verilator could not build 28 modules with default arguments and
four one-bit property modules. Each accounts for 18 unobserved values.

After [#336](https://github.com/kurochan001/kirimasim/issues/336) and
[#337](https://github.com/kurochan001/kirimasim/issues/337), we compared
source hashes for all 88 modules. The same 1,576 observations matched
in each of the four modes at `c0d876873` with slang `56f69139b`.

<a id="targets"></a>

## Target selection and conversions

The next eleven tests complement the array examples. A delayed assignment
to [part of a class property](../tests/ch10/test_nba_instance_part_rebind.sv)
must use the object and offset captured before a handle switch.
[Property references](../tests/ch13/test_ref_class_property_rebind_wait.sv)
are also checked in both directions while the task is live.
[A queue record](../tests/ch6/test_cast_queue_record_integral_slice.sv)
combines an integral cast with an indexed part write. A legal
[scope randomization](../tests/ch18/test_scope_randomize_identifier_then_array_write.sv)
selects an index before a separate assignment. Three negative examples
pass a member, element or property directly. The inventory has no separate
error requirement for this grammar restriction. We keep those three
outside the reviewed mappings. Icarus rejects the syntax of the positive
control too, so its three diagnostic matches do not establish support.

kirimasim passed ten tests. The one unsupported case is an
[indexed part through a virtual interface](../tests/ch10/test_nba_virtual_interface_concat_rebind.sv).
The [fixed-slice control](../tests/ch10/test_nba_virtual_interface_fixed_parts_rebind.sv)
passes. See [#340](https://github.com/kurochan001/kirimasim/issues/340).
The two arithmetic conversions are reductions of seeds 20300002522 and
20300003545. Both require a two-state input copy before reading a
function parameter. See the [comparison notes](simulator-differences.md#target-capture-20261222).

Raw results for these eleven tests are available for
[kirimasim](../coverage/results/composition-targets-20261222-kirimasim-e7a1e0c8.json),
[Ghost](../coverage/results/composition-targets-20261222-ghost.json),
[Xezim](../coverage/results/composition-targets-20261222-xezim-5b13f049.json),
[Icarus 13.0](../coverage/results/composition-targets-20261222-icarus13.json),
[Icarus 14.0 devel](../coverage/results/composition-targets-20261222-icarus14-eb2f75a2.json),
[Verilator 5.054 (1)](../coverage/results/composition-targets-20261222-verilator5.054-seed1.json),
[Verilator 5.054 (73)](../coverage/results/composition-targets-20261222-verilator5.054-seed73.json).

<a id="macro-values"></a>

## Isolated header checks

[The optional header tests](../tools/test_svdpi_header_preprocessing.py)
read active macro definitions with the C preprocessor. They normalize
parameter names and keep shift operators distinct from adjacent tokens.
A separate C++20 program checks numeric values against Python at every
N from 0 through 32. For each N it uses 68 words covering both polarities
of each single-bit change, both alternating patterns, zero and all ones.
At 32 it checks only the two extraction macros. At 31 the C++20 run also
checks signed extraction, which the portable DPI test leaves out.

```sh
cd tools
export SVDPI_INCLUDE="$KIRIMASIM_INCLUDE"
python3 -m unittest test_svdpi_header_preprocessing.SvdpiHeaderPreprocessing.test_numeric_boundaries
python3 -m unittest test_svdpi_header_preprocessing.SvdpiHeaderPreprocessing
```

All 2,244 pairs of N and input matched on kirimasim, Verilator 5.054 and
Ghost ([per-header results](../coverage/qualification/svdpi-header-preprocessing-20261222.json)). Both kirimasim builds differed on the two macro definitions. The
`XXTERN` declaration check failed at `e7a1e0c8e` and passed at `c4081323f`.
Verilator
differed on the `SV_MASK` definition. Those failures remain visible even
when every numeric check passes.

<a id="recheck"></a>

## Rechecking fixed inputs

We ran all 22,893 simulation tests at each revision. The runner, configuration
and input hashes matched. Each linked file contains a 37-test extract of
that run, covering the 18 initial tests, 11 target and conversion tests,
the division by one test and seven existing controls. The first three
columns of counts cover the 30 additions. The last four include the entire
suite, including the controls.

| kirimasim | Added pass | Added fail | Added unsupported | All pass | All fail | All unsupported | All known |
|---|---:|---:|---:|---:|---:|---:|---:|
| [`e7a1e0c8e`](../coverage/results/composition-recheck-20261222-kirimasim-e7a1e0c8e.json) | 17 | 4 | 9 | 21,251 | 640 | 1,001 | 1 |
| [`c0d876873`](../coverage/results/composition-recheck-20261222-kirimasim-c0d876873.json) | 20 | 1 | 9 | 21,326 | 565 | 1,001 | 1 |

At `c0d876873` only 75 results changed. All went from fail to pass,
including 72 existing enum tests, the scalar constant update and the two
typed assertion tests. The remaining mismatch among the additions was the
[`SV_MASK` expansion](#macro-values). Use suite revision `4c95b1ca5` for these 37 tests and the same build
for the executable and headers. The [updated run](#arguments) uses the
corrected queue test.

```sh
python3 tools/run_kirimasim.py --kirimasim "$KIRIMASIM" \
  --include "$KIRIMASIM_INCLUDE" --json recheck.json -j 3 \
  $(python3 -c 'import json
p = "coverage/results/composition-recheck-20261222-kirimasim-e7a1e0c8e.json"
for name in json.load(open(p))["tests"]:
    print("tests/" + name + ".sv")')
```

<a id="arguments"></a>

## Typed arguments and queue sampling

We corrected the negative test for a queue actual. An `int` queue is a
bit-stream type. With one element it can supply exactly 32 bits to an
`int`. IEEE 1800-2023 §§6.22.4 and 6.24.3 admit that conversion when
checking the type of a sequence or property argument (§§16.8.1 and
16.12.18). An empty or longer queue would raise a separate question of
size at conversion. The original test had no clock edges and could not
establish a size error from the argument type alone.

- The [negative test](../tests/ch16/test_illegal_typed_formal_queue_actual.sv)
  now uses a queue of `real` elements, which cannot form that bit stream.
  Separate tests pass a fixed array of two integers (64 bits) or an
  `event` to each kind of declaration. All five include a legal literal
  call and require a diagnostic at the invalid call.
- The [explicit cast](../tests/ch6/test_integer_queue_single_element_bitstream.sv)
  reads 37 and then −2 from a queue of length one. The
  [sequence](../tests/ch16/test_sequence_int_formal_one_element_queue.sv)
  and [property](../tests/ch16/test_property_int_formal_one_element_queue.sv)
  read the same queue values on two edges. The success action must run
  once, then the failure action once. Both counts are observed after
  each edge.

The [previous set](#recheck) now has one corrected input and seven new
tests. [kirimasim `efc4dcdb1`](../coverage/results/composition-arguments-20261222-kirimasim-efc4dcdb1.json) matched 39 of 44. All five invalid
calls and the explicit cast passed. The two queue samples reported
unsupported ([#341](https://github.com/kurochan001/kirimasim/issues/341)).
Three [DPI token checks](#macro-values) differed. All 30 earlier additions
except the `SV_MASK` token check passed, including the container rows,
fixed DPI import and virtual interface update.

```sh
python3 tools/run_kirimasim.py --kirimasim "$KIRIMASIM" \
  --include "$KIRIMASIM_INCLUDE" --json recheck.json -j 3 \
  $(python3 -c 'import json
p = "coverage/results/composition-arguments-20261222-kirimasim-efc4dcdb1.json"
for name in json.load(open(p))["tests"]:
    print("tests/" + name + ".sv")')
```

The six other runs below cover only the eight argument tests. Both
Verilator runs rejected the fixed pairs and the real queue at the call
site, accepted both event arguments and could not run the three positive
tests. Icarus stops before the invalid calls or lacks the queue conversion.
A `known` result alone cannot confirm a type error.

[Verilator 5.054 (1)](../coverage/results/composition-arguments-20261222-verilator5.054-seed1.json) · [Verilator 5.054 (73)](../coverage/results/composition-arguments-20261222-verilator5.054-seed73.json) · [Icarus 13.0](../coverage/results/composition-arguments-20261222-icarus13.json) · [Icarus 14.0 devel](../coverage/results/composition-arguments-20261222-icarus14-eb2f75a2.json) · [Ghost](../coverage/results/composition-arguments-20261222-ghost.json) · [Xezim](../coverage/results/composition-arguments-20261222-xezim-5b13f049.json)

<a id="open-output"></a>

## Unsized DPI outputs

The [original negative test](https://github.com/kurochan001/kirimasim-tests/blob/483b61270/tests/ch7/test_illegal_dynamic_array_to_dpi_open_output.sv)
omitted the C implementation. After support for dynamic inputs landed, the
first legal call failed to resolve its symbol. That could hide acceptance
of a later illegal call. Three tests now use [the same C functions](../tests/ch7/dpi_open_output_controls.c).

- [Legal calls](../tests/ch7/test_dpi_open_output_fixed_controls.sv) pass
  a dynamic array and a queue to the open input. The values 301 and 207
  encode both lengths and first elements. C writes 40 through 43 into a
  **fixed** four-element array via the open output.
- The two negative tests also make legal calls, then pass a
  [dynamic array](../tests/ch7/test_illegal_dynamic_array_to_dpi_open_output.sv)
  or a [queue](../tests/ch7/test_illegal_queue_to_dpi_open_output.sv)
  to `output int a[]`. Both need a diagnostic on that last call. Section
  7.7 restricts this direction when the DPI formal has an unsized dimension.
  These cases do not test `inout` or sized formals.

[kirimasim `112ca85b5`](../coverage/results/composition-open-output-20261222-kirimasim-112ca85b5.json) passed both queue samples from
[#341](https://github.com/kurochan001/kirimasim/issues/341) and the new
legal control. Of 47 tests, 42 passed. Three DPI token checks differed and
both prohibited calls ran ([#342](https://github.com/kurochan001/kirimasim/issues/342)).
To repeat all 47 use the [44-test command](#arguments) with the linked
47-test file as `p`.

The other runs cover just these three DPI tests. Both Verilator runs
and Ghost passed all three. Xezim accepted both illegal calls. Icarus
did not reach those calls.

[Verilator 5.054 (1)](../coverage/results/composition-open-output-20261222-verilator5.054-seed1.json) · [Verilator 5.054 (73)](../coverage/results/composition-open-output-20261222-verilator5.054-seed73.json) · [Icarus 13.0](../coverage/results/composition-open-output-20261222-icarus13.json) · [Icarus 14.0 devel](../coverage/results/composition-open-output-20261222-icarus14-eb2f75a2.json) · [Ghost](../coverage/results/composition-open-output-20261222-ghost.json) · [Xezim](../coverage/results/composition-open-output-20261222-xezim-5b13f049.json)

<a id="fixed-revisions"></a>

## Comparison after the DPI fix

We ran the same 22,902 simulations from [suite `46859c371`](https://github.com/kurochan001/kirimasim-tests/tree/46859c371)
with each release build and its own headers. The [comparison record](../coverage/qualification/composition-revisions-20261222.json)
lists every changed status. The 39 new tests and the 47 focused tests
are subsets of the full run. The latter also include eight existing controls.

| kirimasim | New pass / 39 | Focused pass / 47 | All pass | All fail | Unsupported | Known |
|---|---:|---:|---:|---:|---:|---:|
| `e7a1e0c8e` | 22 | 25 | 21,257 | 640 | 1,004 | 1 |
| [`112ca85b5`](../coverage/results/composition-open-output-20261222-kirimasim-112ca85b5.json) | 37 | 42 | 21,371 | 563 | 967 | 1 |
| [`cd76fe861`](../coverage/results/composition-recheck-20261222-kirimasim-cd76fe861.json) | 38 | 44 | 21,388 | 546 | 967 | 1 |
| [`c4081323f`](../coverage/results/composition-recheck-20261222-kirimasim-c4081323f.json) | 38 | 44 | 21,416 | 518 | 967 | 1 |

After [#342](https://github.com/kurochan001/kirimasim/issues/342), both
prohibited calls were rejected at their call sites and the legal control
still passed. Of the 159 gains from `e7a1e0c8e` to `c4081323f`, 122 were
previously failing and 37 were unsupported. No previous pass was lost. These totals include
unrelated simulator changes. The three remaining focused failures check
`SV_MASK` twice and `SV_GET_SIGNED_BITS` once. All 2,244 numeric
[header checks](#macro-values) passed again at `c4081323f`.

On the same revision the simulator's composition tests gave the expected
results for 8,485 legal and 1,979 illegal combinations. The DPI checks
passed 48 fixed and 66 open array designs and rejected 45 invalid calls
with unsized outputs. The checks for 6,240 assertion arguments, 792 enum
membership cases and 96 record shapes also passed.

To repeat the full comparison run the command below once per build using
a separate output file. The recorded input digest hashes the UTF-8 lines
`test_id inputs_sha256`, sorted by ID with one space and a final LF per line.

```sh
python3 tools/run_kirimasim.py --kirimasim "$KIRIMASIM" \
  --include "$KIRIMASIM_INCLUDE" --json full.json -j 3
```

<a id="random-checkpoint"></a>

## Random comparison through 20:19 JST on 2026-12-22

The [622 completed batches](../coverage/qualification/composition-random-20261222.json)
pin [kirimasim `e7a1e0c8e`](https://github.com/kurochan001/kirimasim/blob/e7a1e0c8e/tools/random_programs.py)
and [suite `f56cbf556`](https://github.com/kurochan001/kirimasim-tests/blob/f56cbf556/tools/run_random_cross.py).
Batch 0 used 300 seeds starting at 20261222000. Batches 1 through 621
each used 180 consecutive seeds, covering 20300000000 through 20300111779.

- All 112,080 RTL programs agreed between the VM, native request, saved
  SIR and equivalent spelling on the VM. All 112,080 object programs
  matched the independent Python model in the three execution modes.
- A separate comparison used each batch's first seed with 22 suite models,
  six cases per model and eight vectors per case. All 82,104 cases passed.
- Every fifth batch from 0 through 615 also used Icarus 13.0. Of 22,440 RTL
  programs, 22,382 matched, 39 differed, 11 stopped on a `vvp` assertion
  and eight reached the 120-second timeout.

We replayed all 58 exceptions with Icarus 14.0 devel `eb2f75a2`.
Twenty-six matched. In each of the other 32, the first differing field
came from a continuous assignment containing division or remainder. At
the same sample we assigned the same right-hand side to a variable with
the same type in the procedure. Both Icarus versions then agreed with
kirimasim on that field. This control checks the first discrepancy only.
The same 58 replays against `c4081323f` produced the same split. The
record includes each seed, source hashes and outcomes.

To replay batch 0 set `KIRIMASIM_SOURCE` to the simulator checkout and
`IVERILOG` to the compiler executable. For one exception set `--first`
to its seed and `--count` to 1. Omit `--iverilog` on the other batches.

```sh
python3 "$KIRIMASIM_SOURCE/tools/random_programs.py" \
  --kirimasim "$KIRIMASIM" --first 20261222000 --count 300 --jobs 3 \
  --iverilog "$IVERILOG" --out differences

python3 tools/run_random_cross.py --seed 20261222000 --output cross-check \
  --cases 132 --vectors 8 --jobs 3 --kirimasim "$KIRIMASIM" \
  --commit e7a1e0c8ec14e071816d09c5d89eeeda22cd0157 \
  --models $(PYTHONPATH=tools python3 -c 'from random_cross_models import SUPPORTED_PROFILES; print(*SUPPORTED_PROFILES)') \
  --time-budget 180
```
