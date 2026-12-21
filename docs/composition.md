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
