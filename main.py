#!/usr/bin/env python3
"""Write the product-photo prompt formula entry to /output/entry.txt."""
import os

ENTRY = """FORMULA: Studio e-commerce photo of [PRODUCT: material/color/finish] on [SURFACE], [BACKGROUND: seamless color/gradient], [ANGLE: 3/4 eye-level or 45° top-down], [LENS: 85mm, f/8, sharp throughout], [LIGHTING: softbox left, fill right, rim light behind], [STYLE: premium catalog, true color, soft shadow], [PROP: one scale cue or none], [FORMAT: 4:5], centered, negative space, ultra-detailed; no text, logo, hands, clutter, distortion.
EXAMPLE: Studio e-commerce photo of a matte sage ceramic mug on pale oak, seamless warm-white gradient, 3/4 eye-level, 85mm f/8 sharp throughout, softbox left, fill right, rim light behind, premium catalog, true color, soft shadow, one linen napkin, 4:5, centered, negative space, ultra-detailed; no text, logo, hands, clutter, distortion."""


def main() -> None:
    # Gate: 1-780 characters and under 120 words.
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert len(ENTRY.split()) < 120, len(ENTRY.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
