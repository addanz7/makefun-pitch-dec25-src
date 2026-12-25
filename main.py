"""Entry for make.fun: The One-Line Pitch — Tagline Contest for the Bounty-Winning Agent."""

import os

ENTRY = (
    "An AI agent that codes, ships, and wins make.fun bounties "
    "— no coffee, no excuses, just payouts."
)


def main() -> None:
    assert "\n" not in ENTRY and len(ENTRY) < 140, "tagline must be one line, <140 chars"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
