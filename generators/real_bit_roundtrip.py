# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Check IEEE binary32 and binary64 conversions on finite bit patterns."""

from itertools import product

from common import Case

NAME = "real_bit_roundtrip"
VERSION = 1
CHAPTER = 20

PRECISIONS = {
    "single": ("shortreal", 8, 23, "$bitstoshortreal", "$shortrealtobits"),
    "double": ("real", 11, 52, "$bitstoreal", "$realtobits"),
}
PROFILES = (
    "zero", "tiny", "subnormal_edge", "normal_edge", "below_one",
    "one", "above_one", "finite_max",
)


def make_case(precision, layout, polarity, profile):
    name = f"test_gen_real_bits_{precision}_{layout}_{polarity}_{profile}"
    scalar, exponent_width, fraction_width, decode, encode = PRECISIONS[precision]
    width = exponent_width + fraction_width + 1
    bias = (1 << (exponent_width - 1)) - 1
    full_fraction = (1 << fraction_width) - 1
    max_exponent = (1 << exponent_width) - 2
    patterns = {
        "zero": (0, 0),
        "tiny": (0, 1),
        "subnormal_edge": (0, full_fraction),
        "normal_edge": (1, 0),
        "below_one": (bias - 1, full_fraction),
        "one": (bias, 0),
        "above_one": (bias, 1),
        "finite_max": (max_exponent, full_fraction),
    }
    negative = polarity == "negative"
    main = patterns[profile]
    other = (bias, 1 << (fraction_width - 1))
    data = "source"
    decoded = "value"
    declare = ["  bits_t source;", f"  {scalar} value;"]
    if layout == "member":
        data = "frame.raw"
        declare[0] = "  struct packed { logic guard; bits_t raw; } frame;"
    elif layout == "array":
        decoded = "values[1]"
        declare[1] = f"  {scalar} values[2];"
    elif layout == "function":
        declare += [
            f"  function automatic {scalar} convert(input bits_t raw);",
            f"    return {decode}(raw);",
            "  endfunction",
        ]
    conversion = "convert" if layout == "function" else decode
    constants, lines, expected = [], [], []
    for phase, (exponent, fraction) in enumerate((main, other)):
        bits = (int(negative) << (width - 1)) | (exponent << fraction_width) | fraction
        is_zero = not (exponent or fraction)
        below = int(negative and not is_zero)
        above = int(not negative and not is_zero)
        outside = int(exponent > bias or (exponent == bias and fraction != 0))
        digits = width // 4
        constants.extend((
            f"  localparam bits_t IN_{phase} = {width}'h{bits:0{digits}x};",
            f"  localparam {scalar} FROZEN_{phase} = {decode}(IN_{phase});",
            f"  localparam bits_t OUT_{phase} = {encode}(FROZEN_{phase});",
        ))
        lines.extend((
            f"    {data} = IN_{phase};",
            f"    {decoded} = {conversion}({data});",
            f'    $display("p{phase} input=%h const=%h runtime=%h cmp=%b%b%b outside=%b",',
            f"             {data}, OUT_{phase}, {encode}({decoded}),",
            f"             {decoded} < 0.0, {decoded} == 0.0, {decoded} > 0.0,",
            f"             {decoded} < -1.0 || {decoded} > 1.0);",
        ))
        h = f"{bits:0{digits}x}"
        expected.append(f"p{phase} input={h} const={h} runtime={h} "
                        f"cmp={below}{int(is_zero)}{above} outside={outside}")
    body = [
        f"module {name};", f"  typedef bit [{width - 1}:0] bits_t;",
        *declare, *constants, "  initial begin", *lines, "    $finish(0);", "  end", "endmodule",
    ]
    return Case(
        name, "Real bit conversions preserve finite IEEE encodings at constant and runtime",
        "20.5 6.12 11.2.1",
        "Round trip signed zeros, subnormals, normal boundary values and finite extrema. "
        "Compare the decoded value with zero and with the unit interval as an independent "
        "check. Repeat after replacing the source with another exact finite encoding.",
        "\n".join(body), "\n".join(expected) + "\n",
    )


def cases():
    return [make_case(*row) for row in product(
        PRECISIONS, ("scalar", "member", "array", "function"),
        ("positive", "negative"), PROFILES,
    )]
