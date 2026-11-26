import os
import sys

ENTRY = "My Monday was a meeting about reducing meetings. It's now every Monday."


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    size = len(ENTRY)
    print(f"LEN={size}")
    if not 1 <= size <= 200 or not ENTRY.strip():
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
