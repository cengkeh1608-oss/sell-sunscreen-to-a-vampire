import os
import sys

# Gate (RULES.txt): /output/entry.txt must be UTF-8 text of
# 1 to 199 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 199

ENTRY = (
    "Marcus, rival vampires already hunt the 5:40 a.m. joggers "
    "\u2014 low cholesterol, high iron. SPF 100 sunscreen gets you "
    "there first and home before sunrise. Stop eating leftovers."
)


def check_gate(text):
    if not text.strip():
        return "entry is only white space"
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return "entry length %d outside %d..%d" % (
            len(text),
            MIN_CHARS,
            MAX_CHARS,
        )
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    return None


def main():
    problem = check_gate(ENTRY)
    if problem is not None:
        sys.stderr.write("gate check failed: " + problem + "\n")
        raise SystemExit(1)
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
