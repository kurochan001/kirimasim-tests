# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Associative map results preserve the exact source index set."""

from itertools import product

from common import Case
from packed_lanes import pattern
from wide_literals import wrap_generated_unsigned_literals

NAME = "assoc_map_wide_keys"
VERSION = 1
CHAPTER = 7


def make_case(width, signedness, projection, state):
    name = f"test_gen_assoc_map_w{width}_{signedness}_{projection}_{state}"
    high = 1 << (width - 1)
    keys = (0x15, high | 0x15, high - 1, (high >> 1) | 0x15, (high << 1) - 1)
    key_qualifier = " signed" if signedness == "signed" else ""
    result_type, expression = {
        "slice": ("logic [6:0]", "item[6:0]"),
        "key": ("key_t", "item.index()"),
        "xor": ("payload_t", "item ^ payload_t'(item.index())"),
    }[projection]

    def key_bits(index):
        return f"{keys[index]:0{width}b}"

    def value(index):
        bits = pattern(width, 5 + index)
        return "xz" + bits[2:-2] + "zx" if state == "xz" else bits

    def expected_result(index):
        if projection == "slice":
            return value(index)[-7:]
        if projection == "key":
            return key_bits(index)
        return "".join(str(int(bit != mask)) if bit in "01" else "x"
                       for bit, mask in zip(value(index), key_bits(index)))

    definitions = "\n".join(f"  localparam key_t KEY_{i} = {width}'b{key_bits(i)};"
                            for i in range(len(keys)))
    writes = "\n".join(f"    source[KEY_{i}] = {width}'b{value(i)};" for i in (3, 0, 1, 2))
    checks = "\n".join(f"    show_key(KEY_{i});" for i in range(len(keys)))
    expected = []
    for phase, occupied in enumerate(({0, 1, 2, 3}, {0, 2, 3, 4})):
        expected.append(f"p{phase} size=4/4")
        for index in range(len(keys)):
            line = f"key={keys[index]:0{(width + 3) // 4}x}"
            if index in occupied:
                line += f" present=1/1 source={value(index)} result={expected_result(index)}"
            else:
                line += " present=0/0"
            expected.append(line)
    body = f"""module {name};
  typedef bit{key_qualifier} [{width - 1}:0] key_t;
  typedef logic [{width - 1}:0] payload_t;
  typedef {result_type} result_t;
{definitions}
  payload_t source[key_t];
  result_t result[key_t];

  task automatic show_key(input key_t key);
    $write("key=%h present=%0d/%0d", key, source.exists(key), result.exists(key));
    if (source.exists(key) && result.exists(key))
      $write(" source=%b result=%b", source[key], result[key]);
    $display("");
  endtask

  task automatic show(input int phase);
    $display("p%0d size=%0d/%0d", phase, source.num(), result.num());
{checks}
  endtask

  initial begin
{writes}
    result = source.map() with ({expression});
    show(0);
    source.delete(KEY_1);
    source[KEY_4] = {width}'b{value(4)};
    result = source.map() with ({expression});
    show(1);
    $finish(0);
  end
endmodule"""
    return Case(
        name, "Associative mapping preserves all key bits across insertion and deletion",
        "7.12.5 7.12.4 7.9.2 7.9.3 7.9.9",
        "Map payload bits, the iterator key, or both together. Three keys share "
        "low bits. Check every candidate key by exact lookup before and after "
        "replacing one source index. Observe both the source and result without "
        "depending on iteration order.",
        wrap_generated_unsigned_literals(body), "\n".join(expected) + "\n", fourstate=state == "xz",
    )


def cases():
    return [make_case(*row) for row in product(
        (31, 33, 65, 129, 257), ("signed", "unsigned"),
        ("slice", "key", "xor"), ("known", "xz"),
    )]
