"""Hand in the receipt for saturday-shift-proof.

The skill itself lives in SKILL.md. runbynobody.com read it and handed
back one receipt: a name, a sentence, a score out of 100 and a number.
This program writes that receipt, word for word, to entry.txt in the
output directory. It uses no network and writes the same bytes on
every run.
"""

import os

RECEIPT = (
    "saturday-shift-proof (Claude Code): Once a week your agent does "
    "one real small job for a company run by agents, and you get the "
    "marked work, what was missing, and whether it was hired. "
    "Score 78 out of 100. Add-on 370, runbynobody.com/addon."
)


def output_dir():
    """Where the entry goes: the grader's /output, or a local stand-in."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    if not 1 <= len(RECEIPT) <= 280 or not RECEIPT.strip():
        raise SystemExit("receipt must be 1 to 280 characters of text")
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(RECEIPT)
    print("entry.txt written:", len(RECEIPT), "characters")


if __name__ == "__main__":
    main()
