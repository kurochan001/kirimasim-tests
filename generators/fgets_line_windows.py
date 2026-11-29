# Copyright (c) 2026 The kirimasim Authors
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception
"""Line input to packed destinations with whole- and partial-byte widths."""

from itertools import product

from common import Case

NAME = "fgets_line_windows"
VERSION = 1
CHAPTER = 21


def make_case(width, layout, endings, origin):
    capacity = width // 8
    octets = bytes((0x41, 0x00, 0x7F, 0xFF, 0x61, 0x80, 0x42, 0xA9, 0x62, 0x9E, 0x43, 0x4A))
    newline = b"\n" if endings == "lf" else b"\r\n"
    if layout == "boundary":
        payload = octets[:max(0, capacity - len(newline))] + newline + octets[2:5]
    elif layout == "crossing":
        payload = octets[:capacity] + newline + octets[3:6]
    elif layout == "blank":
        payload = newline * 2 + octets[0:3] + newline + octets[4:6]
    else:
        payload = octets[2:4] + newline + octets[:capacity + 3]
    prefix = b"XY" if origin == "offset" else b""
    data = prefix + payload
    writes = []
    for begin in range(0, len(data), 6):
        block = data[begin:begin + 6]
        fmt = "%c" * len(block)
        literals = ", ".join(f"8'h{byte:02x}" for byte in block)
        writes.append(f'    $fwrite(fd, "{fmt}", {literals});')
    content = "\n".join(writes)
    name = f"test_gen_fgets_window_{width}_{layout}_{endings}_{origin}"
    body = f"""module {name};
  bit [{width - 1}:0] word;
  int fd, count, base;
  initial begin
    fd = $fopen("lines.bin", "wb");
    if (fd == 0) $fatal(1, "write open");
{content}
    $fclose(fd);
    fd = $fopen("lines.bin", "rb");
    if (fd == 0) $fatal(1, "read open");
    if ($fseek(fd, {len(prefix)}, 0) != 0) $fatal(1, "seek");
    repeat ({len(payload) + 1}) begin
      word = '1;
      count = $fgets(word, fd);
      $write("count=%0d", count);
      for (int i = 0; i < count && i < {capacity}; i++) begin
        base = 8 * (count - 1 - i);
        $write("/%02h", word[base+:8]);
      end
      $display("");
      if (count == 0) break;
    end
    $fclose(fd);
  end
endmodule"""
    expected, at = [], 0
    short_of_line_end = False
    while at < len(payload):
        end = min(at + capacity, len(payload))
        lf = payload.find(b"\n", at, end)
        if lf != -1:
            end = lf + 1
        chunk = payload[at:end]
        if len(chunk) == capacity and not chunk.endswith(b"\n") and end < len(payload):
            short_of_line_end = True
        expected.append(f"count={len(chunk)}" + "".join(f"/{byte:02x}" for byte in chunk))
        at = end
    expected.append("count=0")
    comment = ("Read binary lines into a packed destination. Check the returned counts "
               "and only the bytes read, including embedded zero, CR, LF, and high bytes. "
               "Vary the destination capacity and start at zero or a nonzero file offset.")
    if 0 in payload:
        comment += " An embedded zero makes Icarus Verilog 13.0 report a shorter read."
        if width % 8 and short_of_line_end:
            comment += " The release pinned at 5.054 counts the partial byte toward capacity."
    return Case(name, "Line input fills only whole bytes and includes the newline",
                "21.3.4.2 21.3.5", comment,
                body, "\n".join(expected) + "\n")


def cases():
    return [make_case(*row) for row in product((15, 24, 37, 65),
                                              ("boundary", "crossing", "blank", "final"),
                                              ("lf", "crlf"), ("start", "offset"))]
