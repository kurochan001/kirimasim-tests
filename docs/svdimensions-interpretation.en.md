# The dimensions that `svDimensions` counts

[日本語](svdimensions-interpretation.md)

<a id="svdimensions-count"></a>

## Two readings

IEEE 1800-2023 H.12.2 models the functions that query an open array on the array query functions of SystemVerilog and gives them the same semantics (see 20.7). Of the dimension numbers it says that 0 refers to the packed part, which counts as one dimension, and that numbers above 0 refer to the unpacked part. It does not say whether the number that `svDimensions` returns includes the packed part.

- Reading a counts the unpacked dimensions only. The numbers from 1 to `svDimensions(h)` are then the unpacked dimensions that `svLeft` and the others take. The packed part always has the number 0 and is not counted.
- Reading b takes `$dimensions` of 20.7 as the function with the same semantics. `$dimensions` counts all packed and unpacked dimensions, so the result is one more than under reading a if the elements have a packed part. For `logic [7:0] a[]` it is 1 under reading a and 2 under reading b.

## Tests

The following 168 tests follow reading a. They and their expectations stay as they are, and the [ledger of contested readings](interpretation-splits.en.md) lists all of them. A result that differs in these tests is not by itself a defect of the simulator.

| Tests | Number | With a simulator that follows reading b |
| --- | ---: | --- |
| `gen/ch35/test_gen_dpi_packed_modes_*` | 120 | The C code returns without reading or writing an element if the number of dimensions is not the expected one, so the transfer of the values is not checked. |
| `gen/ch35/test_gen_cross_dpi_array_*` | 30 | The value after `dims=` is one more. Nothing else in the C code uses it. |
| `gen/ch20/test_gen_cross_dpiquery_*` | 16 | The C code queries a dimension that does not exist, or returns early because there are too many. |
| [`test_dpi_open_array_2d`](../tests/ch35/test_dpi_open_array_2d.sv) | 1 | The value of `svDimensions` is one more. |
| [`test_svdpi_h_open_array_queries_and_whole_pointer`](../tests/ch35/test_svdpi_h_open_array_queries_and_whole_pointer.sv) | 1 | The value of `svDimensions` is one more. |

Three of the tests in `gen/ch20` have been in the ledger since the [review of 2026-11-13](ghost-only-review-rest-20261113.en.md#contested).

## Observation

These are the results of the [Nightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/52020793986) that ended on 2026-12-27.

- kirimasim 0.7.4 `53a5c5595e45` follows reading a. It passes 161 tests; the other 7 use features that it does not support yet.
- The development version of Verilator 5.055 follows reading a too. It passes 100 tests, and the other 68 are known differences.
- Lyra `96aa6f7a33b4` passed all 168 tests. [#2787](https://github.com/hankhsu1996/lyra/commit/a0a0d6d7559d) changed it to reading b, and `fffc3532c392` differs in all 168. Lyra has a [test of its own](https://github.com/hankhsu1996/lyra/blob/fffc3532c392/conformance/cases/35_dpi/open_array_dimension_count/main.sv) for this reading.
