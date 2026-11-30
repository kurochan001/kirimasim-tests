#!/usr/bin/env python3
"""Read a VCD or FST file with wellen, the reader of the Surfer viewer.

The waveform tests compare what a viewer sees, not the bytes of the file. This
reader opens a file with pywellen (the Python binding of wellen) and prints a
deterministic text view that is the same for a VCD and an FST file of the same
dump:

    timescale=1ns
    scope top
    scope top.c
    var reg 4 top.c.cnt
    var real - top.r
    t=0 top.c.cnt=0000 top.r=1.5
    t=15 top.c.cnt=0111

- `timescale` is the unit of the times of the file (21.7.2.3).
- `scope` lines name the scopes that hold a dumped variable, at any depth.
  Their types are left out: FST has types of its own (generate, interface,
  package) that tools use in different ways, and the scope types of a VCD file
  are checked by the tests that read the VCD text back in the design.
- `var` lines give the type, the size and the name of each variable. A real
  has no size in wellen (`-`). Parameters are left out: $dumpvars dumps
  variables (21.7.1.2), and whether a tool also lists the parameters is left
  to the tool.
- `t=` lines give, for each time at which a value changed, the variables whose
  value is not the one shown before, with their values: the bits of a vector
  with x and z in lower case, and a real in the %.16g form of 21.7.2.1.
  wellen does not keep a record that repeats the value before, such as most of
  a $dumpall section, so such a record is not seen here either.

A name is the path of scope names and the variable name, joined by dots. The
backslash of an escaped identifier is not part of it (5.6.1). A name may hold
a dot itself; the scope lines tell such a name from a scope.

Usage:
    python3 tools/wave_reader.py FILE

pywellen is not part of the Check workflow. Without it, the reader raises
ImportError, and the tests that need it skip.
"""

import argparse
import math
import sys
from dataclasses import dataclass, field
from pathlib import Path

try:
    import pywellen
except ImportError:  # the callers skip or report it
    pywellen = None


@dataclass
class Variable:
    name: str
    kind: str
    size: int | None
    real: bool
    signal: object = field(repr=False)


@dataclass
class Wave:
    file_format: str
    timescale: str
    timescale_exponent: int
    scopes: list[str]
    variables: list[Variable]
    times: list[int]


def version() -> str | None:
    """The installed pywellen version, or None."""
    if pywellen is None:
        return None
    try:
        from importlib.metadata import version as package_version
        return package_version("pywellen")
    except Exception:
        return "unknown"


def _component(name: str) -> str:
    return name[1:] if name.startswith("\\") else name


def load(path: str | Path) -> Wave:
    """Open a VCD or FST file. RuntimeError if wellen cannot read it."""
    if pywellen is None:
        raise ImportError("pywellen is not installed")
    path = Path(path)
    if not path.is_file():
        # wellen panics on a missing file; say it plainly instead.
        raise RuntimeError(f"no such file: {path}")
    try:
        wave = pywellen.Waveform(str(path))
        scale = wave.timescale
        unit = str(scale.unit)
        exponent = scale.unit.to_exponent() + round(math.log10(scale.factor))
        timescale = f"{scale.factor}{unit}"
        scopes, variables = [], []

        def walk(scope, prefix):
            path_name = prefix + [_component(scope.name)]
            found = False
            for var in scope.vars():
                kind = str(var.var_type).lower()
                if kind in ("parameter", "realparameter"):
                    continue
                variables.append(Variable(".".join(path_name + [_component(var.name)]), kind,
                                          None if var.is_real else var.bitwidth, var.is_real,
                                          var.signal))
                found = True
            for child in scope.scopes():
                found = walk(child, path_name) or found
            if found:
                scopes.append(".".join(path_name))
            return found

        for top in wave.scopes():
            walk(top, [])
        times = []
        wave.stream_time_steps(lambda time, *_: times.append(time), None)
    except Exception as error:  # wellen reports a bad file as Exception
        raise RuntimeError(f"wellen cannot read {path.name}: {error}") from None
    return Wave(wave.file_format, timescale, exponent, sorted(scopes),
                sorted(variables, key=lambda v: v.name), sorted(set(times)))


def _extend(bits: str, size: int) -> str:
    """Left-extend a shortened vector as 21.7.2.2 does: 1 with 0, else itself."""
    if len(bits) >= size:
        return bits
    fill = "0" if bits[0] == "1" else bits[0]
    return fill * (size - len(bits)) + bits


def value_text(variable: Variable, value) -> str | None:
    if value is None:
        return None
    if isinstance(value, float):
        return "nan" if math.isnan(value) else "%.16g" % value
    if isinstance(value, int):
        if variable.size is None:
            return str(value)
        return format(value, f"0{variable.size}b")
    text = str(value).lower()
    return _extend(text, variable.size) if variable.size and text else text


def text(wave: Wave) -> str:
    """The text view described in the module docstring."""
    lines = [f"timescale={wave.timescale}"]
    lines += [f"scope {name}" for name in wave.scopes]
    lines += [f"var {v.kind} {'-' if v.size is None else v.size} {v.name}"
              for v in wave.variables]
    shown: dict[str, str | None] = {}
    for time in wave.times:
        changes = []
        for variable in wave.variables:
            value = value_text(variable, variable.signal.value_at(time))
            if value is not None and value != shown.get(variable.name):
                changes.append(f"{variable.name}={value}")
                shown[variable.name] = value
        if changes:
            lines.append(f"t={time} " + " ".join(changes))
    return "".join(line + "\n" for line in lines)


def read(path: str | Path) -> str:
    """The text view of a VCD or FST file."""
    return text(load(path))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file", type=Path)
    args = ap.parse_args()
    try:
        sys.stdout.write(read(args.file))
    except (ImportError, RuntimeError) as error:
        print(f"wave_reader: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
