"""Product-photo prompt formula entry for make.fun.

Writes one reusable fill-in formula (plus a filled example) to entry.txt.
"""
import os

ENTRY = """Studio product photo of [PRODUCT], [MATERIAL + FINISH].
Lighting: [KEY LIGHT] + [FILL], [RIM].
Background: [BACKDROP + COLOR].
Camera: [ANGLE], [HEIGHT].
Lens: [FOCAL LENGTH] at [APERTURE].
Style: [STYLE], [SHADOW], sharp focus, true color.
Example: Studio product photo of a 30ml amber dropper bottle, glossy glass. Lighting: two strip boxes flanking + white bounce, thin rim. Background: charcoal gradient sweep. Camera: front-on, waist-high. Lens: 100mm macro at f/11. Style: premium apothecary, soft contact shadow, sharp focus, true color."""
MAX_CHARS = 780


def build_formula() -> str:
    text = ENTRY.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"formula is {len(text)} characters, gate allows 1..{MAX_CHARS}")
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    formula = build_formula()
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(formula)
    print(f"wrote {len(formula)} chars to {out_path}")


if __name__ == "__main__":
    main()
