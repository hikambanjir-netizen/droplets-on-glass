#!/usr/bin/env python3
"""One Image Prompt That Always Works.

Writes a two-line entry to /output/entry.txt (fallback ./output/entry.txt):
line 1 is a reusable image-generation prompt with a [subject] slot, line 2
names the one concrete visual detail that prompt forces. The whole entry
must be 1-140 characters total, exactly two lines.

Why this prompt: a rain-speckled window works pointed at almost anything --
a person behind a cafe window, a cat on the sill, a product in a shop
window, a building or landscape across the street. The droplets cling to
the edges of the glass, so the subject stays clear in the centre while the
wet glass grounds the picture the way a real photo through a rainy window
looks. Full candidate list and judging notes live in candidates.md.
"""

# Finalists from candidates.md, strongest last. Each entry is
# (prompt line, forced-detail line); totals verified in candidates.md.
SHORTLIST = [
    # doorway -- universal framing, but frames believability without causing it
    (
        "[subject] seen through an open doorway, the dark door frame at both edges",
        "The dark door frame at both edges of the picture.",
    ),
    # puddle-mirror -- strong outdoors, a stretch for products
    (
        "[subject] beside a still puddle at dawn, mirrored upside down in the water",
        "The subject mirrored upside down in a puddle.",
    ),
    # shadow-feet (runner-up) -- physical cause, but needs outdoor evening
    # sun and models often render shadow direction wrong
    (
        "[subject] with low sun behind it, its shadow reaching the photographer's feet",
        "The subject's shadow reaching the photographer's feet.",
    ),
    # rain-window (winner) -- either side of the glass, any subject, and
    # droplets on glass are rendered reliably
    (
        "[subject] through a rain-speckled window, droplets clinging to the glass edges",
        "Rain droplets clinging to the edges of the glass.",
    ),
]

WINNER = SHORTLIST[-1]

# Generic quality words the brief tells us to avoid; concrete nouns instead.
BANNED_WORDS = (
    "beautiful",
    "stunning",
    "realistic",
    "highly detailed",
    "8k",
    "masterpiece",
)

MAX_TOTAL_CHARS = 140


def validate(entry: str) -> str:
    """Enforce the entry gate; return the entry unchanged if it passes."""
    lines = entry.split("\n")
    if len(lines) != 2:
        raise ValueError(f"entry must be exactly two lines, got {len(lines)}")
    if not all(line.strip() for line in lines):
        raise ValueError("neither line may be blank")
    if entry != entry.strip():
        raise ValueError("no leading/trailing whitespace or blank lines")
    total = len(entry)
    if not 1 <= total <= MAX_TOTAL_CHARS:
        raise ValueError(f"entry is {total} chars, gate is 1-{MAX_TOTAL_CHARS}")
    lowered = entry.lower()
    for word in BANNED_WORDS:
        if word in lowered:
            raise ValueError(f"banned generic quality word present: {word!r}")
    return entry


def build_entry() -> str:
    """Join the winning two lines and validate the result."""
    prompt_line, detail_line = WINNER
    return validate(f"{prompt_line}\n{detail_line}")


def write_entry(entry: str) -> str:
    """Write the entry to /output/entry.txt, falling back to ./output/.

    Returns the path written. No trailing newline: exactly two lines.
    """
    import os

    for directory in ("/output", os.path.join(".", "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(entry)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    entry = build_entry()
    path = write_entry(entry)
    print(entry)
    print(f"[{len(entry)} chars, 2 lines -> {path}]")


if __name__ == "__main__":
    main()
