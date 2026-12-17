#!/usr/bin/env python3
"""Entry: Midnight Pantry Rescue Recipe Cards.

Writes one structured recipe card to /output/entry.txt for the judge.
The whole card is a module constant so the deliverable reads cleanly.
"""
import os

RECIPE = """MIDNIGHT MISO-BUTTER NOODLES

Ingredients (1 bowl):
- 100 g dried noodles
- 1 tbsp white miso
- 1 tbsp unsalted butter
- 1 tsp soy sauce
- 1 clove garlic, grated
- 2 spring onions, sliced
- Optional: 1 egg, chilli flakes

Ratios: 100 g noodles : 1 tbsp miso : 1 tbsp butter. Sauce is 1:1 miso-to-butter, loosened with 2 tbsp noodle water.

Method:
1. Boil noodles in salted water until just tender; save 1/2 cup of starchy water.
2. Melt butter in a pan, add garlic for 30 seconds, then whisk in miso and soy off the heat.
3. Loosen the sauce with 2 tbsp noodle water until glossy, then toss the drained noodles through it.
4. Top with spring onions, a soft egg and chilli flakes if you're still awake.

Pro tip: Take the pan OFF the heat before adding miso - boiling makes it bitter and grainy. The starchy water is what turns butter and miso into a silky sauce instead of a clump."""

OUTPUT_FILE = "entry.txt"
VERSION = "1.0.0"


def compose_line():
    """Return the trimmed recipe card as plain text.

    A single helper keeps the card intact and copy-ready for a tired cook.
    """
    return RECIPE.strip()


def char_count():
    """Expose the length so the 600-950 character band can be checked."""
    return len(compose_line())


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    target = os.path.join(out, OUTPUT_FILE)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(compose_line())


if __name__ == "__main__":
    main()
