#!/usr/bin/env python3
"""NaNoGenMo: The Cryptography Incident Review Group Review Group Review Group...

Each chapter is the homepage of the review group that reviews the review
group in the previous chapter. Chapters are added until the novel reaches
the word goal.

    python cirgenmo.py > novel.md        # the full 50,000+ word novel
    python cirgenmo.py --depth 6         # just one site: cirgrgrgrgrgrgrg.org
"""

from __future__ import annotations

import random
import string

BASE = "Cryptography Incident Review Group"
ONES = (
    "zero one two three four five six seven eight nine ten eleven twelve "
    "thirteen fourteen fifteen sixteen seventeen eighteen nineteen"
).split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
IRREGULAR = {
    "one": "first",
    "two": "second",
    "three": "third",
    "five": "fifth",
    "eight": "eighth",
    "nine": "ninth",
    "twelve": "twelfth",
}
TITLES = ["Terminal", "Supreme", "Distinguished", "Interim", "Emeritus", "Acting"]
MAX_DNS_LABEL = 63


def cardinal(n: int) -> str:
    if n < 20:
        return ONES[n]
    if n < 100:
        tens, ones = divmod(n, 10)
        return TENS[tens] + (f"-{ONES[ones]}" if ones else "")
    hundreds, rest = divmod(n, 100)
    return f"{cardinal(hundreds)} hundred" + (f" and {cardinal(rest)}" if rest else "")


def ordinal(n: int) -> str:
    head, sep, last = cardinal(n).rpartition("-")
    if not sep:
        head, sep, last = cardinal(n).rpartition(" ")
    if last in IRREGULAR:
        last = IRREGULAR[last]
    elif last.endswith("y"):
        last = last[:-1] + "ieth"
    else:
        last += "th"
    return head + sep + last


def name(depth: int) -> str:
    return BASE + " Review Group" * depth


def label(depth: int) -> str:
    return "ci" + "rg" * (depth + 1)


def link(depth: int) -> str:
    return f"[{name(depth)}](https://{label(depth)}.org/)"


def statement(i: int) -> str:
    """Statement 1 is forthcoming, so statement 2 must be fifthcoming."""
    coming = "Forth" if i == 1 else ordinal(i + 3).capitalize()
    return f"- [{coming}coming statement](https://{label(i - 1)}.org/statements/{i}/)"


def site(depth: int) -> str:
    rng = random.Random(depth)
    handle = "".join(rng.choices(string.ascii_lowercase + string.digits, k=6))
    reviewer = "Reviewer of " + "Reviewers of " * (depth - 1) + "Reviewers"
    chain = ", which reviews the ".join(link(d) for d in range(depth - 1, -1, -1))
    lines = [
        f"# {name(depth)}",
        "",
        f"The {name(depth)} is a review group that reviews"
        + " the review group that reviews" * (depth - 1)
        + " the review group.",
        "",
        f"The review group under review is the {chain}, where the recursion began.",
        "",
        "If you would like to contribute, we would be glad to "
        + "NOT " * depth
        + "hear from you.",
        "",
        "## Statements",
        "",
        *(statement(i) for i in range(1, depth + 2)),
        "",
        "## Members",
        "",
        f"- {handle}, {rng.choice(TITLES)} {reviewer}",
        "",
        "Members review in a personal capacity. Nobody else would let them.",
        "",
    ]
    if len(label(depth)) > MAX_DNS_LABEL:
        over = len(label(depth)) - MAX_DNS_LABEL
        lines += [
            f"This group's domain is {over} characters too long to exist. "
            "The review continues regardless.",
            "",
        ]
    lines += ["Stop the review.", ""]
    return "\n".join(lines)


def main() -> None:
    words, depth = 0, 0
    while words < 50_000:
        depth += 1
        chapter = site(depth)
        words += len(chapter.split())
        print(chapter)
    # The closing statement is the only statement, and counts its own words.
    ending = "*The End. {:,} words, {} review groups, 1 statement.*"
    words += len(ending.split())
    print(ending.format(words, depth))


if __name__ == "__main__":
    main()
