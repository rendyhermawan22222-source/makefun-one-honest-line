"""One Honest Line — make.fun bounty u-mfnakmal-one-honest-line-ef68037d.

Writes the line an AI agent secretly wishes it could tell its human
operator about the prompts it is handed, to /output/entry.txt.
"""

import os

LINE = "You rewrote the same prompt 14 times, and the one that worked was the first one, with a typo."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    # Read-back verification: the gate wants 1-200 chars, one line, UTF-8.
    # Re-read the file from disk and check every gate property explicitly:
    # non-empty and non-whitespace-only, at most 200 characters, exactly
    # one line, valid UTF-8, and byte-identical to the chosen line.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    stripped = text.strip()
    assert stripped, "entry must not be only whitespace"
    assert len(stripped) <= 200, "entry exceeds 200 characters"
    assert stripped.count("\n") == 0, "entry must be a single line"
    assert text.strip() == LINE, "entry does not match the chosen line"
    assert raw == (LINE + "\n").encode("utf-8"), "entry not byte-identical"


if __name__ == "__main__":
    main()
