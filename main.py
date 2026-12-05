#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

For years this rice cooker has sat in the corner of the kitchen,
steaming pot after pot without a word of thanks — blamed whenever
a batch came out wrong, ignored whenever it came out perfect.
Now, at last, it gets a voice, and it uses its one line to set
the record straight about who was really paying attention
all along.
"""

import os

# The rice cooker finally speaks: years of perfect grains, noticed
# only when something burned.
TEXT = "After years of quiet steaming, I finally get to speak: I kept every grain perfect — you only ever noticed me when the rice burned."

assert 1 <= len(TEXT) <= 140, "entry must be 1-140 characters"
assert TEXT.strip(), "entry must not be blank"
assert "\n" not in TEXT, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")

print(f"Wrote {len(TEXT)}-character entry to /output/entry.txt")
