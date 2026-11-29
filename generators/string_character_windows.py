# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""String character edits and substring extraction at both boundaries."""

from itertools import product

from common import Case

NAME = "string_character_windows"
VERSION = 1
CHAPTER = 6

TEXTS = {"empty": "", "short": "Ab", "mixed": "aQ9_b", "long": "aBC_09iJ-kLm"}


def make_case(profile, position, spelling, edit):
    original = TEXTS[profile]
    length = len(original)
    index = {"first": 0, "last": length - 1, "before": -2, "after": max(1, length)}[position]
    replacement = {"letter": 0x5A, "zero": 0}[edit]
    edited = original
    if 0 <= index < length and replacement:
        edited = original[:index] + chr(replacement) + original[index + 1:]
    before = ord(original[index]) if 0 <= index < length else 0
    after = ord(edited[index]) if 0 <= index < length else 0
    window = edited[index:index + 2] if 0 <= index < length - 1 else ""
    singleton = edited[index:index + 1] if 0 <= index < length else ""
    name = f"test_gen_string_window_{profile}_{position}_{spelling}_{edit}"
    statement = (f"value.putc(index, 8'h{replacement:02x});" if spelling == "method"
                 else f"value[index] = 8'h{replacement:02x};")
    source = f"""module {name};
  string value, saved, window, singleton, reversed;
  byte before_method, before_index, after_method, after_index;
  int index;
  initial begin
    value = "{original}";
    saved = value;
    index = {index};
    before_method = value.getc(index);
    before_index = value[index];
    {statement}
    after_method = value.getc(index);
    after_index = value[index];
    window = value.substr(index, index + 1);
    singleton = value.substr(index, index);
    reversed = value.substr(index + 1, index);
    $display("before=%02h/%02h after=%02h/%02h",
             before_method, before_index, after_method, after_index);
    $display("len=%0d value=<%s> saved=<%s>", value.len(), value, saved);
    $display("window=<%s> singleton=<%s> reversed=<%s>", window, singleton, reversed);
  end
endmodule"""
    expected = (f"before={before:02x}/{before:02x} after={after:02x}/{after:02x}\n"
                f"len={length} value=<{edited}> saved=<{original}>\n"
                f"window=<{window}> singleton=<{singleton}> reversed=<>\n")
    return Case(name, "String edits and substring extraction respect index boundaries",
                "6.16.2 6.16.3 6.16.8 6.16.1",
                "Compare method and indexed reads after a method or indexed write. "
                "Check length, an earlier copy, and valid or invalid substring endpoints.",
                source, expected)


def cases():
    return [make_case(*row) for row in product(TEXTS, ("first", "last", "before", "after"),
                                              ("method", "index"), ("letter", "zero"))]
