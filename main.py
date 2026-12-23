"""Your Houseplant Writes Your Performance Review — one-line entry.

Writes the houseplant's annual performance review of its owner to
entry.txt in MAKEFUN_OUTPUT_DIR (default /output) and prints it.
Stdlib only.
"""

import os

ENTRY = (
    "Annual review: watering erratic, light below target, three leaves "
    "yellowed during your two-week absence — verdict: owner placed on a "
    "PIP; improve by Q2 or I resign to the compost."
)


def main():
    # Gate: entry.txt UTF-8, one line, 1-200 chars. ENTRY is 179 chars.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 200
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
