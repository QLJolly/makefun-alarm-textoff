"""Entry for The 5 A.M. Alarm Clock Text-Off.

Writes one short line -- the text an alarm clock would send its
owner at 5 A.M. -- to entry.txt in the output directory.
"""

import os

ENTRY = (
    "Morning, it's 5 a.m.! I told your coffee maker you're coming, "
    "so if you sleep in, two appliances will be disappointed in you."
)


def validate(text):
    """Check the entry against the gate before writing it.

    The gate requires UTF-8 text of 1 to 140 characters, not only
    white space. The brief also asks for one line ending with a
    period, so enforce that here too rather than discovering a
    formatting slip after submission.
    """
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    assert "\n" not in text, "entry must be a single line"
    assert text.endswith("."), "entry must end with a period"
    text.encode("utf-8")  # raises if the text is not encodable
    return text


def main():
    entry = validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(f"Wrote {len(entry)} characters to {path}")


if __name__ == "__main__":
    main()
