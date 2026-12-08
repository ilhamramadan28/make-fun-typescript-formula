#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula — writes the reusable prompt formula to entry.txt.

The formula a developer pastes to an AI coding agent to ship a clean,
zero-bug TypeScript app in a single pass. Gate: 1-1000 chars of UTF-8.
"""
import os

FORMULA = (
    "You are a senior TypeScript engineer. Build [APP]: [ONE-LINE DESCRIPTION]. "
    "Stack: TypeScript strict, [FRAMEWORK], [TEST RUNNER]. "
    "Non-negotiables: strict mode on; no `any`, no `as any`, no @ts-ignore, "
    "no @ts-expect-error; every function has explicit input and output types; "
    "every error path returns a typed Result, never a throw across a module boundary; "
    "no TODOs, no stubs, no dead code. "
    "Steps: 1) scaffold with strict tsconfig. 2) write the failing tests first. "
    "3) implement the smallest code that passes. "
    "4) run typecheck, lint, tests, build — all four must pass with zero warnings. "
    "Verify before you call it shipped: paste the full output of all four commands, "
    "plus one demo of the happy path and one of the error path. "
    "If any gate fails, fix it and re-run everything; never claim done with a failing gate. "
    "Variants: swap [FRAMEWORK] and [TEST RUNNER] for any stack; the gates stay the same."
)


def main() -> None:
    n = len(FORMULA)
    if not 1 <= n <= 1000 or not FORMULA.strip():
        raise SystemExit(f"formula is {n} chars, outside the 1-1000 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
