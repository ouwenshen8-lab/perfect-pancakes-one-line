#!/usr/bin/env python3
"""One-line recipe for the perfect pancakes (make.fun entry).

Writes a single line (at most 200 characters) to /output/entry.txt.
The output directory can be overridden for local testing with the
MAKEFUN_OUTPUT_DIR environment variable or a positional argument.
Run with --self-test to validate the line without writing the entry.
"""

import os
import sys

LINE = (
    "Mix 150g flour, 15g sugar, 2 tsp baking powder, ½ tsp soda, "
    "½ tsp salt, 180ml buttermilk, 1 yolk, 30g melted butter; "
    "rest 10 min, fold in whipped egg white, fry at 375°F till "
    "bubbles pop, flip once."
)

MAX_CHARS = 200


def validate(line):
    """Raise ValueError unless line passes the competition gate."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(line)}")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    for ch in line:
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            raise ValueError(f"entry contains control character U+{ord(ch):04X}")
    line.encode("utf-8")  # must be encodable as UTF-8
    return line


REQUIRED_DETAILS = (
    "150g flour",        # flour amount (ratio numerator)
    "180ml buttermilk",  # liquid amount + acid for the soda
    "baking powder",     # leavening
    "soda",              # leavening, activated by the buttermilk
    "rest 10 min",       # resting time
    "375°F",             # pan heat
    "bubbles pop",       # flip cue
    "whipped egg white", # the memorable trick, folded in after the rest
)


def check_recipe_details(line):
    """Every element the brief asks for must be named in the line."""
    missing = [detail for detail in REQUIRED_DETAILS if detail not in line]
    if missing:
        raise ValueError(f"recipe is missing: {', '.join(missing)}")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("recipe must be one sentence ending in a full stop")
    return line


def self_test():
    validate(LINE)
    check_recipe_details(LINE)
    bad_lines = [
        "",                      # empty
        "   ",                   # only whitespace
        " leading space",        # leading whitespace
        "trailing space ",       # trailing whitespace
        "two\nlines",            # multi-line
        "tab\there",             # control character
        "x" * (MAX_CHARS + 1),   # over the gate limit
    ]
    for bad in bad_lines:
        try:
            validate(bad)
        except ValueError:
            continue
        raise AssertionError(f"validate accepted a bad line: {bad!r}")
    print(f"self-test ok: {len(LINE)} characters, single line, "
          f"{len(REQUIRED_DETAILS)} recipe details present, "
          f"{len(bad_lines)} bad lines rejected")
    return 0


def output_dir(argv):
    if len(argv) > 1:
        return argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(directory):
    """Write entry.txt atomically and verify the exact bytes on disk."""
    validate(LINE)
    check_recipe_details(LINE)
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    payload = (LINE + "\n").encode("utf-8")
    tmp_path = path + ".tmp"
    with open(tmp_path, "wb") as fh:
        fh.write(payload)
    os.replace(tmp_path, path)
    with open(path, "rb") as fh:
        written = fh.read()
    if written != payload:
        raise IOError(f"entry.txt verification failed: {written!r} != {payload!r}")
    return path


def main(argv):
    args = argv[1:]
    if args == ["--self-test"]:
        return self_test()
    if any(arg.startswith("-") for arg in args):
        print(f"usage: {argv[0]} [--self-test | output-dir]", file=sys.stderr)
        return 2
    if len(args) > 1:
        print(f"usage: {argv[0]} [--self-test | output-dir]", file=sys.stderr)
        return 2
    path = write_entry(output_dir(argv))
    print(f"wrote {path}: {len(LINE)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
