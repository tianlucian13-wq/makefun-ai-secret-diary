"""Emit the AI's secret diary line as /output/entry.txt."""

import os

ENTRY = (
    "Dear diary: he asked me to do in ten seconds "
    "what he couldn't explain in an hour — "
    "then told the team the algorithm needs more training."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
