# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Typed let formals convert before expansion and bind defaults where declared."""

from itertools import product

from common import Case
from packed_lanes import pattern
from wide_literals import wrap_generated_unsigned_literals

NAME = "let_formal_conversion"
VERSION = 1
CHAPTER = 11
TO_BIT = str.maketrans("xz", "00")
TYPES = {"signed": "logic signed", "unsigned": "logic", "bit": "bit"}


def make_case(width, scope, kind, style, state):
    name = f"test_gen_let_formal_w{width}_{scope}_{kind}_{style}_{state}"
    source_width = width + 3
    extra = 5
    package = f"pkg_{name.removeprefix('test_gen_')}"
    declaration = [
        f"  typedef {TYPES[kind]} [{width - 1}:0] form_t;",
        f"  logic signed [{source_width - 1}:0] seed;",
        "  let view(form_t item = seed) = item;",
        "  let pair(form_t item, form_t other = seed) = {view(item), view(other)};",
        f"  task automatic set_seed(input logic signed [{source_width - 1}:0] value);",
        "    seed = value;",
        "  endtask",
    ]
    body = []
    if scope == "package":
        body += [f"package {package};", *declaration, "endpackage"]
    body.append(f"module {name};")
    if scope == "package":
        body.append(f"  import {package}::*;")
    else:
        body.extend(declaration)

    body += [
        f"  logic signed [{source_width - 1}:0] source, alternate;",
        f"  logic signed [{width + extra - 1}:0] widened, defaulted;",
        f"  logic [{2 * width - 1}:0] bundled, overridden;",
        "  initial begin : caller",
        f"    logic [{source_width - 1}:0] seed;",
        "    seed = '1;",
    ]
    if style == "named":
        calls = ("view(.item(source))", "view(.item())",
                 "pair(.other(), .item(source))", "pair(.other(alternate), .item(source))")
    else:
        calls = ("view(source)", "view()", "pair(source)", "pair(source, alternate)")
    direct, default, bundle, override = calls

    def stimulus(prefix, salt):
        payload = pattern(width - 1, salt)
        if state == "xz":
            payload = payload[:-1] + ("z" if salt % 2 else "x")
        return "101" + prefix + payload

    def formal(bits):
        value = bits[-width:]
        return value.translate(TO_BIT) if kind == "bit" else value

    def extend(value):
        leading = value[0] if kind == "signed" else "0"
        return leading * extra + value

    expected = []
    for phase in range(2):
        leading = ("10", "01", "11") if state == "known" else ("xz", "zx", "xz")
        source, seed, alternate = [
            stimulus(states[phase], salt + 5 * phase)
            for states, salt in zip(leading, (2, 6, 9))
        ]
        body += [
            f"    source = {source_width}'b{source};",
            f"    set_seed({source_width}'b{seed});",
            f"    alternate = {source_width}'b{alternate};",
            f"    widened = {direct};",
            f"    defaulted = {default};",
            f"    bundled = {bundle};",
            f"    overridden = {override};",
            f'    $display("p{phase} width=%0d/%0d shadow=%b",',
            f"             $bits({direct}), $bits({bundle}), &seed);",
            '    $display("wide=%b default=%b", widened, defaulted);',
            '    $display("pair=%b override=%b", bundled, overridden);',
        ]
        direct_value, default_value, explicit = map(formal, (source, seed, alternate))
        expected += [
            f"p{phase} width={width}/{2 * width} shadow=1",
            f"wide={extend(direct_value)} default={extend(default_value)}",
            f"pair={direct_value}{default_value} override={direct_value}{explicit}",
        ]
    body += ["    $finish(0);", "  end", "endmodule"]
    return Case(
        name, "Typed let formals convert before expansion and bind defaults in scope",
        "11.12 6.24.1 6.11.2 11.8.1",
        "Pass wider values through typed formals and a nested let. Observe the formal "
        "width, extension in an assignment, and state conversion in a concatenation. "
        "The default uses the declaration's live seed despite a caller variable with "
        "the same name. Repeat with changed inputs and an explicit override.",
        wrap_generated_unsigned_literals("\n".join(body)), "\n".join(expected) + "\n",
        fourstate=state == "xz",
    )


def cases():
    return [make_case(*row) for row in product(
        (7, 31, 32, 33, 65, 129), ("module", "package"), TYPES,
        ("positional", "named"), ("known", "xz"),
    )]
