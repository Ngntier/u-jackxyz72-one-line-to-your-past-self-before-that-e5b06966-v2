"""One Line to Your Past Self Before That Trade (v2).

Writes exactly one line to <MAKEFUN_OUTPUT_DIR>/entry.txt: the warning
I wish I could send back to myself at 3 a.m., moments before aping
$1,000 into BONK on the strength of my cousin's 40x story.

Stdlib only. Deterministic: the same bytes on every run.
"""

import os

LINE = (
    "Don't ape $1,000 into BONK at 3 a.m. just because your cousin "
    "turned $200 into $8,000 \u2014 he bought at $0.0000008, "
    "you're buying his exit."
)


def main() -> None:
    # The gate requires exactly one line of 1-280 chars: LINE has no
    # embedded newline, and we append a single trailing newline only.
    assert "\n" not in LINE and 1 <= len(LINE) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
