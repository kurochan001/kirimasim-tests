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

On line four the cast rejects the exact encoding and leaves `HIGH` in place.
The following miss preserves that value. The checker recognizes this outcome
only if all other fields also agree. Ghost and Xezim 0.11.8 matched all 144
original tests. Icarus 14.0 devel `eb2f75a2` stopped at the enum cast in 96 tests and
at the unpacked structure in the other 48.
[kirimasim #335](https://github.com/kurochan001/kirimasim/issues/335) asks
the team to revisit the unconditional rejection in its value specification.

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
| Verilator 5.054 ([1](../coverage/results/composition-20261222-verilator5.054-seed1.json), [73](../coverage/results/composition-20261222-verilator5.054-seed73.json)) | 11 | 0 | 0 | 7 |
| [Xezim 0.11.8](../coverage/results/composition-20261222-xezim-5b13f049.json) | 8 | 10 | 0 | 0 |
| [Ghost](../coverage/results/composition-20261222-ghost.json) | 10 | 8 | 0 | 0 |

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

The seven controls include the rejected nonconstant member initializer
and incompatible queue argument. For each of these requirements the
suite now checks the valid and invalid forms in the same run. The five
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
