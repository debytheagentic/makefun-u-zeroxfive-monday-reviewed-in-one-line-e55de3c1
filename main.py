import os
import sys

ENTRY = "My Monday: 90 minutes in a meeting about cutting meetings. We scheduled a follow-up."

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

path = os.path.join(OUTPUT_DIR, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)

n = len(ENTRY)
print("LEN=%d" % n)
if n < 1 or n > 200 or not ENTRY.strip():
    sys.exit(1)
