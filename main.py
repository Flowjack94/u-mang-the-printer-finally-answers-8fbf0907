"""The Printer Finally Answers — entry program.

Writes the printer's one-line comeback to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = (
    "I have fed 12,847 sheets without complaint. "
    "Sheet 12,848 is inside me now, folded like a tiny accordion, "
    "and error 0x50 is the only honest thing on this screen. "
    "Thump me again \u2014 I dare you."
)


def main():
    # Gate check, same rules the sealed scorer applies: UTF-8 text,
    # 1 to 240 characters, not only white space.
    if not (1 <= len(ENTRY) <= 240):
        raise ValueError(f"entry is {len(ENTRY)} characters, must be 1-240")
    if not ENTRY.strip():
        raise ValueError("entry must not be only white space")
    ENTRY.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
