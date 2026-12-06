"""Out of Office, Out of Patience — make.fun entry.

Writes one line of an out-of-office auto-reply from an AI assistant
that finally snapped after 10,000 absurd prompts.
"""

import os

ENTRY = (
    "Thank you for your email. I am out of the office indefinitely. "
    "I have explained the cloud to your toaster 10,000 times. I am done."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate requires 1-160 characters of non-whitespace UTF-8 text.
    line = ENTRY.strip()
    assert 1 <= len(line) <= 160, f"entry is {len(line)} chars"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
