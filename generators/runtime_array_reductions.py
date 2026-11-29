# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Runtime reduction results retain their declared or projected value type."""

from itertools import product
from math import prod

from common import Case

NAME = "runtime_array_reductions"
VERSION = 1
CHAPTER = 7

METHODS = ("sum", "product", "and", "or", "xor")


def reduce_words(words, operation):
    width = len(words[0])
    if operation in ("sum", "product"):
        if any(set(word) - {"0", "1"} for word in words):
            return "x" * width
        numbers = [int(word, 2) for word in words]
        total = (sum if operation == "sum" else prod)(numbers)
        return f"{total & ((1 << width) - 1):0{width}b}"

    def fold(column):
        if operation == "and" and "0" in column:
            return "0"
        if operation == "or" and "1" in column:
            return "1"
        if set(column) - {"0", "1"}:
            return "x"
        if operation == "xor":
            return str(column.count("1") % 2)
        return "1" if operation == "and" else "0"

    return "".join(fold(column) for column in zip(*words))


def make_case(width, container, sign, state, projection):
    mask = (1 << width) - 1
    high = 1 << (width - 1)
    raw = (high | (0x3A4719EC673AC7B9 & mask),
           0x73AD1398048AE20F & (high - 1),
           high | (0x66E8AD13BC66557D & mask),
           0x47BC3751F32A9B25 & (high - 1))
    words = [f"{word:0{width}b}" for word in raw]
    if state == "xz":
        words[0] = "x" + words[0][1:]
        words[2] = words[2][:-4] + "z" + words[2][-3:]
    result_width = width + {"direct": 0, "widen": 4, "narrow": -3}[projection]
    result_words = [word[-result_width:].rjust(result_width, word[0] if sign == "signed" else "0")
                    for word in words]
    name = f"test_gen_array_reduce_{width}_{container}_{sign}_{state}_{projection}"
    base = "logic" if state == "xz" else "bit"
    signed = " signed" if sign == "signed" else ""
    dimension = {"fixed": "[4:1]", "dynamic": "[]", "queue": "[$]"}[container]
    setup = []
    if container == "dynamic":
        setup.append("    words = new[4];")
    for i, word in enumerate(words):
        value = f"{width}'b{word}"
        if container == "queue":
            setup.append(f"    words.push_back({value});")
        else:
            index = 4 - i if container == "fixed" else i
            setup.append(f"    words[{index}] = {value};")
    report = []
    for method in METHODS:
        expression = f"words.{method}()"
        if projection != "direct":
            expression += " with (result_t'(item))"
        report.extend([
            f"    measured_width = $bits({expression});",
            f"    result = {expression};",
            f'    $display("{method} width=%0d value=%b", measured_width, result);',
        ])
    statements = "\n".join(setup + report)
    body = f"""module {name};
  typedef {base}{signed} [{width - 1}:0] word_t;
  typedef {base}{signed} [{result_width - 1}:0] result_t;
  word_t words{dimension};
  result_t result;
  int measured_width;
  initial begin
{statements}
  end
endmodule"""
    expected = [f"{method} width={result_width} value={reduce_words(result_words, method)}"
                for method in METHODS]
    return Case(name, "Array reductions use the element or projected type at runtime",
                "7.12.3 6.24.1 20.6.2",
                "Check the actual expression width and values for all five reductions. "
                "Project each operand to a wider or narrower type, or keep the element type. "
                "The four-state cases exercise controlling bits and unknown arithmetic.",
                body, "\n".join(expected) + "\n", fourstate=state == "xz")


def cases():
    return [make_case(*row) for row in product((9, 33, 65), ("fixed", "dynamic", "queue"),
                                              ("signed", "unsigned"), ("known", "xz"),
                                              ("direct", "widen", "narrow"))]
