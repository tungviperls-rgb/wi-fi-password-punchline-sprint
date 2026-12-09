"""Wi-Fi Password Punchline Sprint — one-line comedy entry.

Writes a single joke line about Wi-Fi passwords to $MAKEFUN_OUTPUT_DIR/entry.txt.
Gate (verified from the fresh kit's RULES.txt): UTF-8 text, 1-140 characters,
one single line, not only whitespace.
"""

import os

LINE = (
    "I'm the sticky note under the router — 'Fluffy2021!' — and three "
    "routers later, I'm still the only password this house trusts."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
