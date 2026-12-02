import os
import sys

ENTRY = "WARNING: Opens the fridge, finds nothing, closes it, opens it again, then eats standing up so the calories don't count."

# Gate validation: the label must be one plain line, 1-180 chars, max 25 words.
if not (1 <= len(ENTRY) <= 180):
    sys.exit(f"entry must be 1-180 characters, got {len(ENTRY)}")
if len(ENTRY.split()) > 25:
    sys.exit(f"entry must be at most 25 words, got {len(ENTRY.split())}")
if "\n" in ENTRY or "\r" in ENTRY:
    sys.exit("entry must be a single line")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
