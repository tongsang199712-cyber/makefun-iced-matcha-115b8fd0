"""make.fun entry: writes the entry text to /output/entry.txt.

Falls back to $MAKEFUN_OUTPUT_DIR/entry.txt when set (local runs).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Every quantity in grams, weighed for one 350 ml glass: the 4:60 matcha
# slurry is strong enough to layer over 180g of milk without turning thin.
ENTRY = (
    "Iced Matcha Latte (1 glass): 4g ceremonial matcha, 60g water at 80°C, "
    "180g cold milk, 10g honey, 120g ice. 1) Sift matcha into a bowl, add water, "
    "whisk fast in a W motion 20 seconds until frothy, no lumps. 2) Fill a glass "
    "with ice, add milk and honey, stir. 3) Slowly pour the matcha over the milk "
    "so it layers; stir before drinking. Tip: keep the water at 80°C (175°F), "
    "never boiling — hotter water makes ceremonial matcha bitter and dulls its green."
)

LIMIT = 500


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, f"entry length {len(text)} outside 1..{LIMIT}"
    assert text.strip(), "entry must not be only white space"
    for token in ("4g ceremonial matcha", "60g water", "180g cold milk", "10g honey",
                  "whisk", "layers", "80°C"):
        assert token in ENTRY, f"missing: {token}"
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"\n[chars: {len(text)} / {LIMIT}] written to {out}")


if __name__ == "__main__":
    main()
