# Shine: kis karika kurzor (natív CSS kurzor, nulla késés). 22 px (1x) és 44 px (2x), középpont 11 11.
# Két szín: -s = sötét karika a világos (filc) részekre, -v = világos karika a sötét fotókra. teli = kis telt pont linkek fölött.
from PIL import Image, ImageDraw
import pathlib
OUT = pathlib.Path(__file__).resolve().parents[2] / 'site' / 'img' / 'kurzor'
INK, LIG = (36, 27, 20), (244, 240, 232)
def draw(scale, r, w, col, halo, fill):
    k = 8 * scale; c = 11 * k
    im = Image.new('RGBA', (22 * k, 22 * k), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def disc(rad, colr):
        d.ellipse([c - rad * k, c - rad * k, c + rad * k, c + rad * k], fill=colr)
    if fill:
        disc(r + .8, halo + (95,)); disc(r, col + (255,))
    else:
        disc(r + w / 2 + .7, halo + (80,)); disc(r + w / 2, col + (255,))
        disc(r - w / 2, halo + (80,)); disc(r - w / 2 - .7, (0, 0, 0, 0))
    return im.resize((22 * scale, 22 * scale), Image.LANCZOS)
for name, r, w, fill in [('gyuru', 5.2, 1.2, False), ('teli', 2.9, 0, True)]:
    for suf, col, halo in [('s', INK, LIG), ('v', LIG, INK)]:
        draw(1, r, w, col, halo, fill).save(OUT / f'{name}-{suf}.png', optimize=True)
        draw(2, r, w, col, halo, fill).save(OUT / f'{name}-{suf}@2x.png', optimize=True)
for old in ['gyuru.png', 'gyuru@2x.png', 'teli.png', 'teli@2x.png']:
    (OUT / old).unlink(missing_ok=True)
print(sorted(p.name for p in OUT.iterdir()))
