"""Write the one-line entry for the make.fun dog-text bounty.

The gate accepts UTF-8 text of 1 to 160 characters, not only white
space, in /output/entry.txt. The text is a dog's proud security
report about the vacuum, followed by a confession about the shoe.
"""

from pathlib import Path

ENTRY = (
    "Update: I barked at the vacuum until it retreated into the closet, "
    "so you're welcome. Also your left shoe lost a fight it started."
)
MAX_CHARS = 160
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, (
        f"entry is {len(ENTRY)} characters, gate allows 1-{MAX_CHARS}"
    )

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")

    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == ENTRY, "read-back does not match the entry"
    assert written.strip(), "written entry must not be only white space"
    assert 1 <= len(written) <= MAX_CHARS, (
        f"written entry is {len(written)} characters, gate allows 1-{MAX_CHARS}"
    )

    print(f"Wrote {len(written)} characters to {OUTPUT_PATH}: {written}")


if __name__ == "__main__":
    main()
