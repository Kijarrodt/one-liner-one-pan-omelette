"""Write one entry line to /output/entry.txt.

This script exists for a make.fun one-liner bounty. It keeps a single
line of text, checks the line fits inside the bounty's length limit,
and writes it out as UTF-8 with no trailing newline. It needs nothing
beyond the Python standard library, so it runs wherever python3 is installed.
"""

import os

LINE = "Golden French Omelette — 3 large eggs, 1 tbsp cold butter, 1 tbsp milk, 1/4 tsp salt, 30g grated cheddar, 1 tbsp chopped chives. 1. Whisk eggs, milk, salt 30 sec until uniform. 2. Melt butter in a nonstick pan on medium-low until foaming, 1 min. 3. Pour eggs; stir slowly with a spatula 45 sec until creamy curds form. 4. Add cheddar and chives, fold in thirds, slide onto a plate. Variations: (a) mushroom-spinach — saute 50g mushrooms first; (b) chili-crisp — 1 tsp chili oil in the eggs. Tips: 1. Low heat keeps it golden, never brown. 2. Take it off just before it looks done — it finishes on the plate. 3. Cold butter in the pan, not oil, for shine."

MAX_LEN = 1000


def main():
    """Check the line length, then write it to /output/entry.txt."""
    if not 1 <= len(LINE) <= MAX_LEN:
        raise ValueError(
            f"LINE must be between 1 and {MAX_LEN} characters, got {len(LINE)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
