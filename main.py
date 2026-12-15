"""Write the inspired-by perfume recipe to entry.txt."""

import os

ENTRY = """Kitchen Perfumery: La Vie Est Belle, inspired-by
Weigh into a clean glass bottle:
Perfumer's alcohol 45g
Blackcurrant accord 3g
Pear accord 3g
Iris butter 2g
Jasmine absolute 2g
Orange blossom absolute 1g
Praline accord 2g
Vanilla extract 1g
Patchouli oil 0.5g
Tonka bean absolute 0.5g
Total 60g.
1. Add patchouli, tonka, vanilla, praline; swirl.
2. Add iris, jasmine, orange blossom; swirl.
3. Add blackcurrant, pear, then alcohol.
4. Cap, shake 30 seconds.
5. Rest dark and cool 14 days, shake daily.
6. Chill overnight, filter through coffee paper into spray bottle.
Patch-test on inner elbow and wait 24 hours; do not use if it burns, itches, or reddens."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
