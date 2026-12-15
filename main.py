#!/usr/bin/env python3
# Revision 2026-12-15: submission revision, logic unchanged.
"""Kitchen Perfumery entry: emit the recipe, handwritten dec15 v2."""
# Revision dec15 v2: fresh writer structure, entry line unchanged.
import os
import sys

ENTRY_LINE = (
    "Inspired-by (original blend from public notes only), 30 g total in perfumer's alcohol:\n"
    "Top: blackcurrant accord 1.2 g, pear accord 1.8 g. Heart: iris 1.5 g, jasmine 2.4 g, orange blossom 1.8 g. Base: praline accord 3.0 g, vanilla 2.7 g, patchouli 1.2 g, tonka bean 1.5 g. Perfumer's alcohol 12.9 g.\n"
    "Method: weigh base into a clean glass bottle, add heart, then top; swirl, add alcohol, cap. Rest in a dark cupboard 14 days, swirling daily; rest 48 hours more, then decant into a spray bottle. Sweet, powdery, warm - use one spray first.\n"
    "Safety: patch-test on the inner elbow and wait 24 hours; do not use on broken skin, and stop if irritation occurs."
)
CHAR_CAP = 800


def validate_line(line):
    """Reject blank or over-long entry text before writing anything."""
    if line.strip() == "":
        return "entry text must not be blank"
    if len(line) > CHAR_CAP:
        return f"entry text has {len(line)} chars, cap is {CHAR_CAP}"
    return None


def emit_line(line, folder):
    """Atomically place entry.txt inside folder and read it back."""
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    staging = target + ".part"
    payload = (line + "\n").encode("utf-8")
    with open(staging, "wb") as handle:
        handle.write(payload)
    os.chmod(staging, 0o644)
    os.replace(staging, target)
    with open(target, "rb") as handle:
        if handle.read() != payload:
            print("read-back mismatch for entry.txt", file=sys.stderr)
            return 1
    print(f"entry.txt written ({len(line)} chars) to {folder}")
    return 0


def run():
    problem = validate_line(ENTRY_LINE)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return emit_line(ENTRY_LINE, destination)


if __name__ == "__main__":
    sys.exit(run())
