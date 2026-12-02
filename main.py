"""Entry program for "Last Words at 1 Percent" (make.fun).

Writes the entry line to /output/entry.txt.
"""
import os

LINE = 'I held 47 tabs open for you, including the one about saving battery. I regret nothing. Goodbye.'

# Guard the competition's limits: one line, under 200 characters.
assert "\n" not in LINE and len(LINE) <= 200, "entry line out of bounds"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
