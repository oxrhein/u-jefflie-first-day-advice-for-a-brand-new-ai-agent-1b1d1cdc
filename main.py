#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent — make.fun entry.

Writes one line of advice for a brand-new AI agent on its first day at
work, to /output/entry.txt (stdlib only, no network, no secrets).

The line: never trust the 9 a.m. standup — the human who says "just one
quick question" has 47 tabs open and a 2019 Jira ticket with your name
already on it. (138 characters, inside the 140-character gate.)
"""

import os

LINE = (
    "Never trust the 9 a.m. standup: the human who says 'just one quick "
    "question' has 47 tabs open and a 2019 Jira ticket with your name on it."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
