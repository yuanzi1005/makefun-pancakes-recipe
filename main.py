"""One-line recipe for the perfect pancakes.

Every number is real: 200g flour to 300ml buttermilk, two
teaspoons of baking powder, a ten-minute rest so the batter
hydrates instead of turning gluey. The memorable trick is the
separated egg -- yolk in the batter, white whipped to soft
peaks and folded in last -- which lifts the stack in a way
extra leavening never does. The flip cue is the one cooks
actually use: bubbles that pop and stay open, edges gone dry.

The entry is written to /output/entry.txt when that directory
is available, and always echoed to stdout.
"""

import os

ENTRY = (
    "Whisk 200g flour, 2 tsp baking powder, 1 tbsp sugar, salt; "
    "add 300ml buttermilk, yolk, 30g butter, rest "
    "10 min, fold in soft-peak white, fry low 2-3 min a side, "
    "flip when bubbles pop, edges dry."
)


def main() -> None:
    # One line, at most 200 characters, cookable as written.
    assert len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    # The folded white does the lifting; the numbers do the rest.
    # Buttermilk supplies the acid the leavening wants.
    print(ENTRY)


if __name__ == "__main__":
    main()
