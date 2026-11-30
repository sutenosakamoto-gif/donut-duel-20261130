"""Donut Duel entry: write the full 1 kg high-protein donut recipe to /output/entry.txt.

The recipe text is embedded below as a constant. The program writes it as
UTF-8 to /output/entry.txt, falling back to a local output/ directory next
to this script when /output is not writable.

The text is length-checked before writing: the bounty accepts entries of
1 to 1000 characters, and this recipe is 929 characters, so any accidental
edit that pushes it out of range fails loudly instead of submitting badly.
The output is deterministic: every run writes exactly the same bytes.
"""

from pathlib import Path

RECIPE = """Fluffy Fried Donuts - makes 24 (1 kg strong flour)
Dough: bread flour 1000 g; instant yeast 14 g; sugar 110 g; salt 18 g; eggs 4 (200 g); warm milk 380 ml (35C); soft butter 120 g; 1 tsp vanilla.
1. Stir flour, yeast, sugar, salt. Add eggs, milk, vanilla; mix, then rest 20 min so the strong flour hydrates.
2. Knead 10 min. Add butter; knead 8 min to a smooth windowpane.
3. Cover and rise 1 hour at 26C, until doubled.
4. Roll 1 cm thick, cut rings, rest 40 min until puffy.
5. Fry at 180C, 75 seconds per side, until golden. Drain on a rack.
Glaze A (vanilla): 200 g icing sugar, 3 Tbsp milk, 1 tsp vanilla. Dip while warm.
Glaze B (chocolate): melt 100 g dark chocolate with 60 ml cream. Dip; rest 10 min.
Tips: 1) Hold oil at 180C: cooler oil soaks in and makes donuts greasy. 2) Proof until a fingertip dent springs back slowly, or rings stay dense. 3) Store airtight once glazed; the egg-and-milk crumb stays soft all day."""


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, f"recipe length out of range: {len(RECIPE)}"
    data = RECIPE.encode("utf-8")
    primary = Path("/output/entry.txt")
    fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_bytes(data)
        out = primary
    except OSError:
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_bytes(data)
        out = fallback
    print(f"wrote {len(data)} bytes ({len(RECIPE)} chars) to {out}")


if __name__ == "__main__":
    main()
