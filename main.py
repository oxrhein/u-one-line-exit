"""The One-Line Exit - make.fun entry.

Writes one funny one-line resignation letter to entry.txt.
Stdlib only, no network, deterministic.
"""

import os

# One line, built by a tiny helper so the text lives in one place.
def build_line():
    return (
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
    write_letter(build_line(), out_dir)


if __name__ == "__main__":
    main()
