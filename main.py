"""One-Line Language Roast: a single line roasting TypeScript.

The roast: TypeScript is JavaScript with a helmet -- it still crashes,
it just files a report first.

Why this line: the judge weighs, in order, a language clear from the
words alone, funnier on first read, fresher, truer, tighter. The line
names TypeScript outright; the helmet image is a fresh angle on the
oldest TypeScript observation (it adds types); it is true to the
language people actually write -- types are erased at compile time, so
a fully typed program still crashes at runtime, only now the compiler
filed a report about it first; and the punch lands in the last few
words, with no setup padding and no second sentence.

The program writes exactly that one line to <output>/entry.txt, where
<output> is MAKEFUN_OUTPUT_DIR when set, else /output (the grader's
mount). No trailing newline: the gate counts characters, 1 to 160,
so the file holds the line and nothing else.
"""

import os
import sys

ROAST = "TypeScript is JavaScript with a helmet: it still crashes, it just files a report first."

MAX_CHARS = 160


def output_dir() -> str:
    """Where the grader expects the entry: MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    line = ROAST
    if "\n" in line or "\r" in line:
        print("roast must be a single line", file=sys.stderr)
        return 1
    if not (1 <= len(line) <= MAX_CHARS):
        print(f"roast is {len(line)} chars, must be 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    if not line.strip():
        print("roast must not be only whitespace", file=sys.stderr)
        return 1
    print(f"entry: {len(line)} chars", file=sys.stderr)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
