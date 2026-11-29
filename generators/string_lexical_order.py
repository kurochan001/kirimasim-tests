# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Check string comparisons at common prefixes and non-ASCII bytes."""

from itertools import product

from common import Case

NAME = "string_lexical_order"
VERSION = 1
CHAPTER = 6


def inputs(length, profile):
    prefix = b"kAz0" * (length // 4) + b"kAz0"[:length % 4]
    if profile == "same":
        return prefix, prefix
    if profile == "case":
        return prefix.lower(), prefix.upper()
    if profile == "prefix":
        return prefix, prefix + b"0"
    if profile == "empty":
        return b"", prefix
    if profile == "high_byte":
        return prefix + b"\x7fZ", prefix + b"\x80G"
    return prefix + b"1Z", prefix + b"2A"


def literal(data):
    return '"' + "".join(chr(b) if 32 <= b < 127 else f"\\x{b:02x}" for b in data) + '"'


def sign(a, b):
    return int(a > b) - int(a < b)


def make_case(length, storage, profile):
    name = f"test_gen_string_order_n{length}_{storage}_{profile}"
    declaration = "  string first_value, second_value;"
    left_storage, right_storage = "first_value", "second_value"
    if storage == "array":
        declaration = "  string values[2];"
        left_storage, right_storage = "values[0]", "values[1]"
    elif storage == "record":
        declaration = "  struct { string a, b; } pair;"
        left_storage, right_storage = "pair.a", "pair.b"
    left, right = left_storage, right_storage
    if storage == "function":
        declaration += (
            "\n  function automatic string read_left();\n"
            "    return first_value;\n  endfunction\n"
            "  function automatic string read_right();\n"
            "    return second_value;\n  endfunction"
        )
        left, right = "read_left()", "read_right()"
    statements, expected = [], []
    a, b = inputs(length, profile)
    for phase, (first, second) in enumerate(((a, b), (b, a))):
        lex = sign(first, second)
        relations = (first < second, first <= second, first == second,
                     first != second, first >= second, first > second)
        flags = "".join(str(int(flag)) for flag in relations)
        statements.extend((
            f"    {left_storage} = {literal(first)};",
            f"    {right_storage} = {literal(second)};",
            f"    show({phase});",
        ))
        expected.append(f"p{phase} lengths={len(first)}/{len(second)} "
                        f"compare={lex}/{-lex} rel={flags}")
        if profile != "high_byte":
            folded = sign(first.lower(), second.lower())
            equal = int(folded == 0)
            expected.append(f"casefold={folded}/{-folded} case_equal={equal}/{equal}")
    steps = "\n".join(statements)
    case_read = ""
    if profile != "high_byte":
        case_read = f"""
    $display("casefold=%0d/%0d case_equal=%b/%b",
             sign_of({left}.icompare({right})),
             sign_of({right}.icompare({left})),
             {left}.toupper() == {right}.toupper(),
             {left}.tolower() == {right}.tolower());"""
    body = f"""module {name};
{declaration}

  function automatic int sign_of(input int raw);
    return int'(raw > 0) - int'(raw < 0);
  endfunction

  task automatic show(input int phase);
    $display("p%0d lengths=%0d/%0d compare=%0d/%0d rel=%b%b%b%b%b%b",
             phase, {left}.len(), {right}.len(),
             sign_of({left}.compare({right})),
             sign_of({right}.compare({left})),
             {left} < {right}, {left} <= {right}, {left} == {right},
             {left} != {right}, {left} >= {right}, {left} > {right});{case_read}
  endtask

  initial begin
{steps}
    $finish(0);
  end
endmodule"""
    return Case(
        name, "String operators and methods agree on lexical order",
        "6.16 6.16.4 6.16.5 6.16.6 6.16.7",
        "Check the sign of both method comparisons and every relational operator. "
        "Use prefixes, empty strings, late differences and adjacent bytes across "
        "the signed-byte boundary. Case conversion and folding use only ASCII inputs. "
        "Swap the operands and read strings from each storage form again.",
        body, "\n".join(expected) + "\n",
    )


def cases():
    return [make_case(*row) for row in product(
        (1, 7, 8, 9, 17, 33), ("local", "array", "record", "function"),
        ("same", "case", "prefix", "empty", "high_byte", "late_diff"),
    )]
