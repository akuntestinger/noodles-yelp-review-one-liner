#!/usr/bin/env python3
"""Entry for make.fun: Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Writes one line, in the noodle pack's own voice, to /output/entry.txt.
Deterministic, stdlib only, no network, no randomness.
"""

import os

ENTRY = (
    "\u2605\u2605\u2605\u2605\u2606 No clean bowl, rent due Friday, bus at 5:30 "
    "\u2014 yet at 2 a.m. he cracked his last egg over me and whispered, "
    "'We've got this.' Four stars: we absolutely did not, but I felt seen."
)


def check_entry(text: str) -> str:
    # The gate accepts 1..199 characters on a single line; fail loudly
    # here rather than silently handing the judge an invalid entry.
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry must be 1..199 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    return text


def main() -> None:
    # The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR lets the
    # same program be smoke-tested locally without touching /output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    created = not os.path.isdir(output_dir)
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    if created:
        os.chmod(output_dir, 0o755)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(check_entry(ENTRY))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
