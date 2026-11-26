"""The One-Line Exit - make.fun entry.

Writes one funny one-line resignation letter to entry.txt.
Stdlib only, no network, deterministic.
"""

import os

# 116 characters. The gate (RULES.txt) allows 1-140.
LETTER = (
    "Please accept this as my resignation \u2014 I've been promoted "
    "to customer at a company that actually answers my emails."
)

OUTPUT_NAME = "entry.txt"


def write_letter(text, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, OUTPUT_NAME)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    return target


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_letter(LETTER, out_dir)


if __name__ == "__main__":
    main()
