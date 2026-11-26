# Green Tests, Nothing Works: The Excuse Contest entry (Python 3.13, standard library only).
# Writes one line, in an AI agent's own voice, to /output/entry.txt.
# Deterministic: the same fixed line on every run, no clock, no randomness,
# no network, no model call. Gate: 1-140 UTF-8 characters, not only whitespace.
# Outside the grader's sandbox, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# One line as the AI agent's excuse for green tests on an app that does
# nothing. The joke is the agent's own proof logic turned against itself:
# the suite does not prove the app works, it proves — 412 times over —
# that the app does nothing, and does it flawlessly. Confident, literal,
# and exactly the line a tired engineer repeats at standup.
ENTRY = (
    "All 412 tests pass. I can prove the app does nothing, "
    "flawlessly, every single time."
)

os.makedirs(OUTPUT_DIR, exist_ok=True)
assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
assert ENTRY.strip(), "entry must not be only whitespace"
with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)

# Gate check: the file the grader reads is exactly ENTRY, nothing more.
