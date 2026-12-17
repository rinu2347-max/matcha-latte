#!/usr/bin/env python3
"""Perfect Iced Matcha Latte in Grams: a weighed, layered recipe."""

import os
from pathlib import Path

ENTRY = (
    "Perfect Iced Matcha Latte (350g): Sift 4g ceremonial matcha into a bowl; "
    "whisk with 60g water at 75°C in fast W motions for 20s until glossy foam "
    "forms, no lumps. Stir in 12g honey (or 10g sugar) while warm. Fill glass "
    "with 120g ice, pour 180g cold whole milk (or 170g oat milk) over the ice, then "
    "float the matcha slowly on top. Stir once before drinking. Result: vivid green "
    "layers, creamy first, grassy-sweet, lightly bitter finish; never use boiling "
    "water—it turns dull and harsh."
)


def main() -> None:
    """Print the entry and save it for the grader."""
    assert len(ENTRY) + 1 <= 500, "entry.txt must stay within 500 characters"
    print(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
