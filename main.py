"""What Your Rice Cooker Has Been Waiting to Say — make.fun entry.

The rice cooker finally speaks: one line, written to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt by default).
"""

import os

ENTRY = "Six years, same rice, same button, and you still lift my lid mid-cook like you don't trust me."

# The competition gate: /output/entry.txt must be UTF-8 text of
# 1 to 140 characters, not only white space. Enforce it here so a
# bad line fails loudly at build time instead of at grading time.
assert "\n" not in ENTRY.strip(), "entry must be a single line"
assert 1 <= len(ENTRY.strip()) <= 140, "entry must be 1-140 characters"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
