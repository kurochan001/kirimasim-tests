# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Formatted field suppression, early mismatches, and subsequent file reads."""

from itertools import product
import json

from common import Case

NAME = "scan_failure_cursor"
VERSION = 1
CHAPTER = 21

FIELDS = {"b": (2, "101011", "101"), "o": (8, "635271", "251"),
          "d": (10, "583291", "487"), "h": (16, "8e3f2c", "4d9")}


def make_case(code, limit, outcome, whitespace):
    base, number, second = FIELDS[code]
    ws = " " if whitespace == "space" else "\t"
    template = f"%*{limit}{code}%{code}:%%%{code};"
    tails = {"separator": "/~", "field": ":%!;~",
             "terminator": f":%{second}!~", "complete": f":%{second};{ws}~"}
    source_text = ws + number + tails[outcome]
    first = int(number[limit:], base)
    count = 1 if outcome in ("separator", "field") else 2
    value = int(second, base) if count == 2 else -92
    prefix_length = len(ws + number)
    stop = prefix_length + {"separator": 0, "field": 2, "terminator": 2 + len(second),
                            "complete": 3 + len(second)}[outcome]
    name = f"test_gen_scan_cursor_{code}_{limit}_{outcome}_{whitespace}"
    body = f"""module {name};
  string data;
  int fd, first, second, code, position, trailing;

  initial begin
    data = {json.dumps(source_text)};
    first = -91;
    second = -92;
    code = $sscanf(data, "{template}", first, second);
    $display("string=%0d first=%0d second=%0d", code, first, second);

    fd = $fopen("scan.txt", "wb");
    if (fd == 0) $fatal(1, "write open");
    $fwrite(fd, "%s", data);
    $fclose(fd);
    fd = $fopen("scan.txt", "rb");
    if (fd == 0) $fatal(1, "read open");
    first = -91;
    second = -92;
    code = $fscanf(fd, "{template}", first, second);
    position = $ftell(fd);
    trailing = $fgetc(fd);
    $display("file=%0d first=%0d second=%0d", code, first, second);
    $display("position=%0d next=%02h", position, trailing[7:0]);
    $fclose(fd);
  end
endmodule"""
    assignments = f"{count} first={first} second={value}"
    expected = (f"string={assignments}\nfile={assignments}\n"
                f"position={stop} next={ord(source_text[stop]):02x}\n")
    return Case(name, "A scan leaves the first conflicting character unread after bounded suppression",
                "21.3.4.3 21.3.5",
                "Skip a limited prefix without assigning it, then scan the remaining digits. "
                "Check both assignment counts, unchanged destinations after failure, "
                "and the next file byte after literal matches, digit conversions or trailing whitespace.",
                body, expected)


def cases():
    return [make_case(*row) for row in product(FIELDS, (1, 3),
                                              ("separator", "field", "terminator", "complete"),
                                              ("space", "tab"))]
