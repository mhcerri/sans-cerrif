"""Render a self-contained SVG preview from the built TrueType fonts."""

from pathlib import Path
from xml.sax.saxutils import escape

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont


ROOT = Path(__file__).parent
SAMPLE = "À mão, café e coração! 0123456789"
SCALE = 0.065
WIDTH = 1100
LABELS = ("Faithful", "Refined", "Mono")


def outlines(variant):
    font = TTFont(ROOT / f"SansCerrif{variant}.ttf")
    glyphs = font.getGlyphSet()
    cmap = font.getBestCmap()
    metrics = font["hmtx"].metrics
    pen = SVGPathPen(glyphs)
    advance = 0
    for character in SAMPLE:
        name = cmap.get(ord(character))
        if name is None:
            raise ValueError(f"{variant} has no glyph for {character!r}")
        glyphs[name].draw(TransformPen(pen, (1, 0, 0, 1, advance, 0)))
        advance += metrics[name][0]
    font.close()
    if advance * SCALE > WIDTH - 100:
        raise ValueError(f"{variant} sample does not fit the preview")
    return pen.getCommands()


def main():
    rows = []
    for index, variant in enumerate(LABELS):
        top = 25 + index * 170
        baseline = top + 125
        rows.append(
            f'<rect x="20" y="{top}" width="1060" height="150" rx="12" fill="#fff"/>'
            f'<text x="48" y="{top + 35}" font-family="sans-serif" font-size="19" '
            f'fill="#53606b">Sans Cerrif {escape(variant)}</text>'
            f'<path d="{outlines(variant)}" transform="translate(48 {baseline}) '
            f'scale({SCALE} -{SCALE})" fill="#202124"/>'
        )
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="545" '
        'viewBox="0 0 1100 545" role="img" aria-label="Samples of Sans Cerrif '
        'Faithful, Refined, and Mono">\n'
        '<rect width="1100" height="545" fill="#f3f4f6"/>\n'
        + "\n".join(rows)
        + "\n</svg>\n"
    )
    (ROOT / "preview.svg").write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    main()
