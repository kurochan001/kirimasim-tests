<a id="waveform-tests-read-with-wellen-2026-12-01"></a>

# Waveform tests read with wellen (2026-12-01)

[English](wave-tests-20261201.md) / [日本語](wave-tests-20261201.ja.md)

kirimasim's P13 connects it to the Surfer waveform viewer, which reads VCD and
FST files with the wellen library. These tests check what such a viewer sees:
each test is run once with a VCD dump and once with an FST dump, and both
files are read with wellen and compared with one expected text
([Issue #110](https://github.com/kurochan001/kirimasim-tests/issues/110)). They
cover the four items that the [FST tests](fst-tests-20261029.md#limits-and-next-tests)
left for later, and names that are easy to misread in a viewer.

The reader uses pywellen 0.25.7 (BSD-3-Clause, Python 3.9 or later), the
version checked on PyPI and approved by the maintainer on 2026-11-30. The runs
below used it on macOS (arm64) with Python 3.14.

<a id="the-reader"></a>

## The reader

`tools/wave_reader.py` opens a VCD or FST file with pywellen and prints a text
that is the same for both formats of one dump:

```text
timescale=1ns
scope top
scope top.c
var reg 4 top.c.cnt
var real - top.r
t=0 top.c.cnt=0010 top.r=1.5
t=10 top.c.cnt=1001
```

- `timescale` is the unit of the times in the file (21.7.2.3).
- `scope` lines name the scopes that hold a dumped variable. Their types are
  not printed: FST has types of its own (generate, interface, package) that
  tools use in different ways, and the scope types of VCD are checked by the
  tests that read a VCD file back inside the design.
- `var` lines give the type, the size and the name. A real has no size in
  wellen (`-`). Parameters are left out: `$dumpvars` dumps variables
  (21.7.1.2), and whether a tool also lists parameters is its choice.
- `t=` lines list, for each time at which a value changed, the variables whose
  value is not the one shown before. Vectors are written in full, with x and z
  in lower case; reals in the `%.16g` form (21.7.2.1).
- A name is the path of scope names and the variable name joined by dots,
  without the backslash of an escaped identifier (5.6.1). The scope lines tell
  a name that holds a dot from a scope.

Reading the files showed these limits of wellen. The tests avoid them:

- wellen keeps no record that repeats the value before, so most of a
  `$dumpall` section is not seen.
- A name that ends in `[n]`, such as `\c[0]`, is read as a bit select: the
  variable becomes `c`.
- A real has no size.
- An event has no value (its width is 0), so the text shows when it is
  declared but not when it is triggered. What a tool writes for an event in
  the `$dumpvars` section at time 0 also differs (1, 0 or nothing), so no
  test dumps an event.
- pywellen stops with a panic for a file that does not exist, so the reader
  checks the path first.

`tools/test_wave_reader.py` checks the reader without a simulator. It reads
the FST fixture of the libfst harness (`tools/fixtures/fst/simple.fst`) and a
VCD text of the same dump, which give the same text. When a libfst source
tree is also found, it reads the fixture with `tools/fst_reader.py` too,
rewrites that output into the reader's form (the type codes of `fstapi.h` as
names, the scope before each name) and requires the same text. Without
pywellen or libfst, these tests skip; the Check workflow installs neither.

<a id="the-runner"></a>

## The runner

`tools/run_wave.py` runs every test that has `:wave_expected:`:

```text
:wave_expected: @test_x.wave.expected   # the text of tools/wave_reader.py
:wave_file: wave.vcd                    # optional: the file of $dumpfile
:wave_formats: vcd                      # optional: vcd, fst or both
```

Each simulator chooses the format in its own way. The design names the file
with `$dumpfile`:

| Simulator | VCD | FST |
| --- | --- | --- |
| kirimasim | the design's own dump | `--wave=<file>.fst`, which dumps everything from time 0 and ignores the design's `$dumpfile` and `$dumpvars` |
| Icarus Verilog | `vvp` | `vvp ... -fst`, under the name of `$dumpfile` |
| Verilator | built with `--trace` | built with `--trace-fst`, under the name of `$dumpfile` |
| Ghost | the design's own dump | `--fst <file>.fst` |

Because of kirimasim's `--wave`, the tests that check FST call `$dumpfile` and
`$dumpvars` without arguments at time 0, which selects the same as `--wave`.
Verilator's FST writer needs liblz4; on macOS with Homebrew, set
`CPATH=/opt/homebrew/include` and `LIBRARY_PATH=/opt/homebrew/lib`. Ghost
runs with the arguments and environment of its private profile, as in
`tools/run_ghost.py`; its records keep only hashes of the executable and the
profile, and a failure says on which line the text differs, not what it holds.

The file has to be of the format asked for, and the run has to end with exit
code 0 (or that of `:expected_exit:`). The standard output is left to the
simulation runners, which run these tests as usual. `--json` records the input
fingerprint of each test and the digest of the runner, as the other runners
do. It also records the digest of each `:wave_expected:` file, which the input
fingerprint does not cover, and the reader's digest and the pywellen version in
`configuration`. The records are kept in [`coverage/wave/`](../coverage/wave/),
not in `coverage/results/`, because the coverage reports read every file
there.

```sh
python3 tools/run_wave.py --simulator kirimasim --exe /path/to/kirimasim
python3 tools/run_wave.py --simulator icarus --exe /path/to/iverilog
python3 tools/run_wave.py --simulator verilator --exe /path/to/verilator
python3 tools/run_wave.py --simulator ghost --exe /path/to/simulator \
  --profile /path/to/profile.json
```

`tools/test_wave_runner.py` checks the runner with a stand-in simulator.

<a id="tests"></a>

## Tests

The thirteen tests are written by hand in `tests/ch21/`; at this size a
generator in `generators/` was not needed. The last six, added later the same
day, check boundaries that the VCD tests reading the file in the design leave
open: those tests require only that every var type is one of the list of
21.7.2.1, and use `$dumpvars` levels 0 and 1 only. Each comment says which parts the clauses
decide and which parts are left to the tools.

| Test | What it checks | Formats |
| --- | --- | --- |
| [`test_wave_hierarchy_and_variable_count`](../tests/ch21/test_wave_hierarchy_and_variable_count.sv) | A module instance and a named block below the top, seven variables with the VCD types of 21.7.5, and an unpacked array that is not dumped | VCD, FST |
| [`test_wave_values_four_state_and_real`](../tests/ch21/test_wave_values_four_state_and_real.sv) | 1-bit and vector values with x and z, a real, and the values at the end of the time step of `$dumpvars` | VCD, FST |
| [`test_wave_dump_off_on_all_flush_timing`](../tests/ch21/test_wave_dump_off_on_all_flush_timing.sv) | x from `$dumpoff`, no change until `$dumpon`, the values of `$dumpon`, and no change at `$dumpall` and `$dumpflush` | VCD, FST |
| [`test_wave_dump_limit_stops_changes`](../tests/ch21/test_wave_dump_limit_stops_changes.sv) | No change after the file passes `$dumplimit` | VCD |
| [`test_wave_viewer_sensitive_names`](../tests/ch21/test_wave_viewer_sensitive_names.sv) | Escaped names with a dot or a dollar sign, an escaped instance name, generate blocks of a loop and of an if, interface and program instances, and a two-dimensional packed array | VCD, FST |
| [`test_wave_alias_nets_share_values`](../tests/ch21/test_wave_alias_nets_share_values.sv) | Both names of nets joined by `alias`, with the values of the one net | VCD, FST |
| [`test_wave_vcd_var_types_of_net_kinds`](../tests/ch21/test_wave_vcd_var_types_of_net_kinds.sv) | Each kind of net with its own var type and `uwire` as `wire`, with the resolved values of wired, pulled and supply nets | VCD, FST |
| [`test_wave_vcd_var_type_of_time_variable`](../tests/ch21/test_wave_vcd_var_type_of_time_variable.sv) | A `time` variable as `time` 64, next to `integer` and `real` | VCD, FST |
| [`test_wave_dumpvars_level_two_and_added_variable`](../tests/ch21/test_wave_dumpvars_level_two_and_added_variable.sv) | `$dumpvars` level 2 stops above the grandchildren, and a second call at the same time adds one deeper variable | VCD |
| [`test_wave_hierarchical_write_changes_one_instance`](../tests/ch21/test_wave_hierarchical_write_changes_one_instance.sv) | A write through a hierarchical name changes one instance's variable, not the same variable of another instance | VCD, FST |
| [`test_wave_interface_port_is_not_a_dumped_variable`](../tests/ch21/test_wave_interface_port_is_not_a_dumped_variable.sv) | An interface port is not dumped, and writes through it are dumped for the interface's variable | VCD, FST |
| [`test_wave_automatic_block_variables_are_not_dumped`](../tests/ch21/test_wave_automatic_block_variables_are_not_dumped.sv) | Variables declared `automatic` in blocks of static procedures, a class handle among them, are not dumped; a `static` one is | VCD, FST |
| [`test_wave_dumpon_dumps_values_written_through_hierarchical_names`](../tests/ch21/test_wave_dumpon_dumps_values_written_through_hierarchical_names.sv) | `$dumpon` dumps the values written while dumping was off, through a hierarchical name or a hierarchical task call as well as from inside the instance (added 2026-12-02) | VCD, FST |

The fourth item of the FST note, that the VCD and the FST file of one design
are the same apart from what only one format has, is checked by every test:
one expected text has to match both files.

The size of a file is fixed only for VCD text, so `$dumplimit` is checked with
VCD only. `$dumpfile` itself is not checked with FST, because kirimasim's
`--wave` ignores it.

<a id="results-2026-12-01"></a>

## Results (2026-12-01)

| Test | kirimasim `9d87e712` | Icarus Verilog 13.0 | Verilator 5.054 | Ghost | Ghost, later build |
| --- | --- | --- | --- | --- | --- |
| `test_wave_hierarchy_and_variable_count` | pass | pass | fail | fail (FST) | pass |
| `test_wave_values_four_state_and_real` | pass | pass | fail | fail (FST) | pass |
| `test_wave_dump_off_on_all_flush_timing` | pass | pass | fail | fail (FST) | pass |
| `test_wave_dump_limit_stops_changes` | pass | pass | fail | pass | pass |
| `test_wave_viewer_sensitive_names` | fail (FST) | pass | fail | fail | fail (FST) |
| `test_wave_alias_nets_share_values` | pass | fail (no `alias`) | fail | fail (FST) | pass |
| `test_wave_vcd_var_types_of_net_kinds` | pass | fail | fail | fail (FST) | fail (FST) |
| `test_wave_vcd_var_type_of_time_variable` | pass | fail | fail | fail (FST) | fail (FST) |
| `test_wave_dumpvars_level_two_and_added_variable` | pass | pass | fail | fail | pass |
| `test_wave_hierarchical_write_changes_one_instance` | pass | pass | fail | fail | pass |
| `test_wave_interface_port_is_not_a_dumped_variable` | pass | fail (no interface port) | fail | fail | pass |
| `test_wave_automatic_block_variables_are_not_dumped` | pass | fail (no `automatic` in a static block) | fail | fail | pass |

Records: [kirimasim](../coverage/wave/wave-20261201-kirimasim-9d87e712.json) (the first run, of six tests on `6703a5b0`: [record](../coverage/wave/wave-20261201-kirimasim-6703a5b0.json)),
[Icarus Verilog 13.0](../coverage/wave/wave-20261201-icarus13.json),
[Verilator 5.054](../coverage/wave/wave-20261201-verilator5.054.json),
[Ghost](../coverage/wave/wave-20261201-ghost.json),
[Ghost, later build](../coverage/wave/wave-20261201-ghost-59b6819e.json),
[Ghost, build of 2026-12-02](../coverage/wave/wave-20261202-ghost-a6bccd89.json).

- **kirimasim:** in FST, the escaped instance name `\u.x` is written with its
  backslash and the white space that ends it (`\u.x `), so a viewer shows a
  scope named `u.x ` with a space. The white space is not part of the name
  (5.6.1). The VCD file is right.
- **Icarus Verilog 13.0** does not support `alias`. It writes every net as
  `wire`, leaves `tri0` and `tri1` nets out, and writes a `time` variable as
  `reg` of size 64 ([differences](simulator-differences.md#waveforms-read-with-wellen-2026-12-01)). When `$dumplimit` is
  reached it also prints a warning on the standard output, so the simulation
  runner does not match that test, although the dump is right. Its FST file
  has an extra `$unit` scope without variables, and it lists parameters; the
  reader leaves out both.
- **Verilator 5.054** writes every variable as `wire` in VCD, writes an
  unpacked array, and ignores `$dumpoff` and `$dumplimit`
  ([differences](simulator-differences.md#waveforms-read-with-wellen-2026-12-01)).
  In FST it writes the types of SystemVerilog (`logic`, `int`, `bit`), which
  FST allows; the tests expect the VCD types of 21.7.5 there too. It is a
  two-state simulator.
- **Ghost** writes the VCD of the design's own dump as expected in seven tests.
  A write through a hierarchical name to one instance's variable is dumped as
  a change of the same variable in every instance of the module, although the
  other instance keeps its value in the simulation. Writes through an
  interface port are not dumped at all, and the port is dumped as a wire of
  value x. Variables declared `automatic` in a static block are dumped, and a
  class handle as a 1-bit reg.
  In VCD it splits an escaped instance name that holds a dot into nested
  scopes and declares parameters as `reg` variables. Its `--fst` dump leaves
  out the scopes of named blocks, dumps unpacked arrays, and, together with
  the design's own `$dumpvars`, declares every scope and variable twice. These
  were reported as private issues #4077 to #4084 (#4082 is not a waveform issue).
- **Ghost, later build** (after the fixes for #4077 to #4084) matches nine
  tests in both formats. Its FST still declares the nets `supply0`, `supply1`,
  `tri`, `tri0`, `tri1`, `triand` and `trior` and a `time` variable as `wire`,
  and it merges a generate block and the instance inside it into one scope
  named `gen[0].u`. The VCD is right in both. These were reported as private
  issues #4086 and #4087.
- **Ghost, build of 2026-12-02** (after the fixes for #4086 and #4087) matches
  all twelve tests in both formats.

The simulation runners matched the standard output of all twelve tests on
kirimasim and Ghost and of eight on Icarus Verilog 13.0. Six list
`iverilog@13.0` in `:oracle:`, because Icarus Verilog 13.0 also wrote the
expected VCD and FST files. The other six list `spec` only.

<a id="results-2026-12-02"></a>

## Results (2026-12-02)

The thirteenth test was added on 2026-12-02, and all thirteen were run again
on the builds of that day.

| Test | kirimasim `4133d0df` | Icarus Verilog 13.0 | Verilator 5.054 | Ghost, build of 2026-12-02 |
| --- | --- | --- | --- | --- |
| `test_wave_hierarchy_and_variable_count` | pass | pass | fail | pass |
| `test_wave_values_four_state_and_real` | pass | pass | fail | pass |
| `test_wave_dump_off_on_all_flush_timing` | pass | pass | fail | pass |
| `test_wave_dump_limit_stops_changes` | pass | pass | fail (VCD) | pass |
| `test_wave_viewer_sensitive_names` | fail (FST) | pass | fail | pass |
| `test_wave_alias_nets_share_values` | pass | fail (compile) | fail | pass |
| `test_wave_vcd_var_types_of_net_kinds` | pass | fail | fail | pass |
| `test_wave_vcd_var_type_of_time_variable` | pass | fail | fail (VCD) | pass |
| `test_wave_dumpvars_level_two_and_added_variable` | pass | pass | fail (VCD) | pass |
| `test_wave_hierarchical_write_changes_one_instance` | pass | pass | fail | pass |
| `test_wave_interface_port_is_not_a_dumped_variable` | pass | fail (compile) | fail | pass |
| `test_wave_automatic_block_variables_are_not_dumped` | pass | fail (compile) | fail | pass |
| `test_wave_dumpon_dumps_values_written_through_hierarchical_names` | pass | pass | fail | fail (VCD) |
Records: [kirimasim](../coverage/wave/wave-20261202-kirimasim-4133d0df.json),
[Icarus Verilog 13.0](../coverage/wave/wave-20261202-icarus13.json),
[Verilator 5.054](../coverage/wave/wave-20261202-verilator5.054.json),
[Ghost](../coverage/wave/wave-20261202-ghost-a6bccd89.json).

- **kirimasim `4133d0df`** still writes the escaped instance name `\u.x` with
  its ending white space in FST (kirimasim #147).
- **Icarus Verilog 13.0** and **Verilator 5.054** give the same results as on
  2026-12-01; Icarus Verilog matches the new test, so it lists
  `iverilog@13.0`.
- **Ghost** writes the new test's FST right, but its VCD keeps, after
  `$dumpon`, the value that `first.v` had before `$dumpoff`: a write through
  a hierarchical name while dumping is off does not reach the VCD writer,
  although the simulation has the new value. This came with the fix of the
  hierarchical-write issue and was reported as private issue #4093.

<a id="results-2026-12-03"></a>

## Results (2026-12-03)

- kirimasim `e8812898f6c5` matched 12 of 13 cases. A terminating space in an escaped FST scope name still reproduces. [Run evidence](../coverage/wave/wave-20261203-kirimasim-e8812898.json) · [kirimasim #147](https://github.com/kurochan001/kirimasim/issues/147)
- Ghost matched all 13 cases. Icarus Verilog 13.0 matched 8 of 13. The reader and runner unit tests passed all 17 checks, including the comparison with libfst. [Ghost results](../coverage/wave/wave-20261203-ghost.json) · [Icarus results](../coverage/wave/wave-20261203-icarus.json)

<a id="results-2026-12-05"></a>

## Results (2026-12-05)

- kirimasim `402f217b5605` (0.4.1) matched 12 of 13 cases. The escaped FST scope name still keeps its terminating space (kirimasim #147). [Run evidence](../coverage/wave/wave-20261205-kirimasim-402f217b.json)
- Ghost, build `bab5ba40edd9`, matched all 13 cases. Icarus Verilog 13.0 matched 8 of 13, the same eight as before. The reader and runner unit tests passed all 20 checks with pywellen 0.25.7, including the comparison with libfst. [Ghost results](../coverage/wave/wave-20261205-ghost.json) · [Icarus results](../coverage/wave/wave-20261205-icarus.json)

<a id="surfer-wcp-2026-12-05"></a>

## Surfer and WCP (2026-12-05)

This section checks what a WCP smoke test against a real Surfer needs. Surfer 0.7.0 was run as the Homebrew bottle on macOS arm64. It was also run as the release's Linux x86-64 build, in an Ubuntu 24.04 container under emulation. Its peer was a small TCP listener written for the check, and its input a VCD from Icarus Verilog 13.0. Surfer's WCP definitions were read, but no code was copied: `surfer-wcp/src/proto.rs` and `libsurfer/src/wcp/wcp_handler.rs` at the tag `v0.7.0`.

- `surfer --wcp-initiate PORT` connects to a client that listens on PORT. Each message is a JSON object ended by a NUL byte. The client sends its greeting first, naming the events it handles; Surfer then answers with its own greeting.
- These commands worked on both platforms. `load` answers `ack` and then sends the event `waveforms_loaded`. `add_variables`, `get_item_list`, `get_item_info`, `set_cursor`, `add_markers`, `set_viewport_range`, `add_scope` and `remove_items` also worked. `shutdown` ends Surfer without an answer. Item ids start at 1, and `get_item_info` names a vector with its declared range, such as `count [3:0]`.
- Surfer's greeting lists three names that its own parser rejects: `cursor_set`, `clear_item` and `set_viewport_range_to`. The accepted names are `set_cursor`, `remove_items` and `set_viewport_range`. A message that does not parse ends the connection without an error message. `shutdown` is accepted but not listed. A client should use the accepted names, not the greeting's list.
- Without a display, Surfer stops at start-up. On Linux with neither `DISPLAY` nor `WAYLAND_DISPLAY` set, it panics with exit code 101 (`neither WAYLAND_DISPLAY nor WAYLAND_SOCKET nor DISPLAY is set.`). `surfer server` is not a headless WCP host: it serves a waveform file to a remote Surfer. Under Xvfb, with Mesa's software renderer, the whole sequence above ran as on macOS. A smoke test can therefore run on a Linux machine without a screen if it starts Xvfb first.

<a id="not-covered"></a>

## Not covered yet

- Neither the Check workflow nor the Nightly runs `tools/run_wave.py`;
  pywellen is not installed there.
- The later steps wait for kirimasim and moved to
  [#130](https://github.com/kurochan001/kirimasim-tests/issues/130): a smoke test of
  WCP against a real Surfer (P13 M2), which can run under Xvfb
  ([above](#surfer-wcp-2026-12-05)), and a comparison of the CDSP bridge's
  `query_interval` with the FST file of the same run read with wellen (P13 M4).
