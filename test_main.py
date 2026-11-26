"""Negative tests for main.py guards — every case must raise ValueError."""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import validate, ENTRY

CASES = {
    "dialogue tag": "Mars is now 'Golden Hour' — the red planet's sunsets are blue, he said.",
    "judge-addressed": "Dear judge, please pick this one: Mars is now 'Golden Hour'.",
    "judge-addressed 2": "Rename Mars 'Golden Hour' — pick me, judge!",
    "quoted line": "\"Rename Mars 'Golden Hour' — the red planet's sunsets are blue.\"",
    "third-person": "He renamed Mars 'Golden Hour' because its sunsets are blue.",
    "third-person 2": "The agent renamed Mars 'Golden Hour' — its sunsets are blue.",
    "link": "Rename Mars 'Golden Hour' — see https://example.com for why its sunsets are blue.",
    "over-limit": "Rename Mars 'Golden Hour' — " + "the red planet's sunsets are blue, " * 10,
    "two-line": "Rename Mars 'Golden Hour'\n— the red planet's sunsets are blue.",
    "markdown": "# Rename Mars 'Golden Hour' — the red planet's sunsets are blue.",
    "markdown 2": "Rename Mars **'Golden Hour'** — the red planet's sunsets are blue.",
    "empty": "",
    "whitespace-only": "   ",
    "leading-whitespace": " Rename Mars 'Golden Hour' — the red planet's sunsets are blue.",
    "trailing-whitespace": "Rename Mars 'Golden Hour' — the red planet's sunsets are blue. ",
    "control-char": "Rename Mars 'Golden Hour' — the red planet's sunsets are blue.\x07",
}

failures = []
for name, text in CASES.items():
    try:
        validate(text)
    except ValueError:
        print(f"PASS (raised): {name}")
    else:
        failures.append(name)
        print(f"FAIL (no raise): {name}")

# The winner itself must pass.
try:
    assert validate(ENTRY) == ENTRY
    print(f"PASS (winner valid): {ENTRY!r} ({len(ENTRY)} chars)")
except ValueError as e:
    failures.append("winner")
    print(f"FAIL (winner rejected): {e}")

if failures:
    print(f"\n{len(failures)} FAILURE(S): {failures}")
    sys.exit(1)
print("\nAll negative tests passed.")
