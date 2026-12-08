#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula to /output/entry.txt.
Deterministic: the same bytes on every run. No network, no git,
no files outside this repository.
"""

import os

ENTRY = (
    "You are a senior TypeScript engineer. Build [APP]: [GOAL]. Stack: [STACK].\n"
    "Rules: strict mode on. Never any, as-casts, @ts-ignore, or eslint-disable. "
    "Type every boundary (inputs, API responses, env vars) with runtime validation. "
    "Handle every error explicitly \u2014 no silent catch, no TODO, no stub, "
    "no placeholder code.\n"
    "Tests: write tests for [CORE BEHAVIOURS] first; every public function covered.\n"
    "Ship gate: run [BUILD] and [LINT]. Both must pass, zero errors, zero warnings. "
    "Fix each failure yourself and re-run until green.\n"
    "Proof before you call it shipped: paste the commands run, their passing output, "
    "files changed, and one line per feature stating how you verified it. "
    "Anything untested or failing must be named, never hidden."
)


BANNED = ("PXIO", "quoter", "swap", "claim", "$0")


def main() -> None:
    # Self-check gate: the entry must stay inside the competition gate
    # (1-1000 UTF-8 characters) and must not contain any banned word.
    if not (1 <= len(ENTRY) <= 1000):
        raise SystemExit(f"entry length {len(ENTRY)} outside 1-1000")
    for word in BANNED:
        if word in ENTRY:
            raise SystemExit(f"entry contains banned word: {word}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
