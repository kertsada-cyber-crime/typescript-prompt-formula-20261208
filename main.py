#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula a developer pastes to an AI coding
agent to ship a clean, zero-bug TypeScript app in a single pass.

Deterministic: the same fixed text is written on every run.
"""

import os

ENTRY = (
    "You are a senior staff TypeScript engineer. Build [APP] \u2014 [ONE-LINE GOAL] "
    "\u2014 in TypeScript 5 strict mode, [STACK]. Rules: 1) No `any`, `as any`, "
    "`@ts-ignore`, or `eslint-disable`. Use `unknown` + type guards; every "
    "function has explicit parameter and return types; handle null/undefined "
    "explicitly. 2) Validate all external input at the boundary (zod or "
    "hand-written guards); never trust unvalidated data. 3) Every error path "
    "returns a typed Result or throws a named Error \u2014 no silent catches, no "
    "empty catch blocks. 4) Cover the happy path, edge cases, and every error "
    "branch with tests; no new dependency without a one-line justification. "
    "Verify before you call it done: run `tsc --noEmit`, `eslint .`, and the "
    "test suite; fix every failure yourself and re-run until all three are "
    "green. Then report the commands run, their outputs, and the test count. "
    "If any gate is red, the app is NOT shipped. Fill-ins: [APP] [GOAL] "
    "[STACK] [TEST RUNNER]."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
