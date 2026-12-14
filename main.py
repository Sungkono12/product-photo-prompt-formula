"""Studio Shelf — a reusable product-photo prompt formula.

Writes the formula plus one filled example to /output/entry.txt
(the bounty harness reads it there) and echoes it to stdout.
No dependencies, no network.
"""

import os

FORMULA = (
    "FORMULA: Studio e-commerce photo of [PRODUCT+material+color], centered, "
    "filling 70% of square 1:1 frame, [ANGLE: 45-degree hero/straight-on/top-down], "
    "[LENS: 85mm, f/8, tack-sharp], [LIGHT: softbox key left, white bounce right, "
    "soft shadow], on [SURFACE], seamless [BACKGROUND color/gradient], "
    "[STYLE: clean premium catalogue], true color, crisp label, "
    "no hands, text, logo, props, glare or clutter."
)

EXAMPLE = (
    "EXAMPLE: Studio e-commerce photo of amber glass serum dropper bottle, "
    "centered, filling 70% of square 1:1 frame, 45-degree hero angle, "
    "85mm, f/8, tack-sharp, softbox key left, white bounce right, soft shadow, "
    "on wet slate, seamless warm-beige gradient, clean premium catalogue style, "
    "true color, crisp label, no hands, text, logo, props, glare or clutter."
)

ENTRY = FORMULA + "\n" + EXAMPLE


def main() -> None:
    # The gate caps the entry at 780 characters and the brief at 120 words;
    # fail loudly here rather than hand in an invalid entry.
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert len(ENTRY.split()) < 120, len(ENTRY.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
