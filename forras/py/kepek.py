# Shine képek: nyers forrás (../shine-raw, git-en kívül) -> site/img/<nev>-<w>.avif|jpg, egységes enyhe tónus.
import sys, pathlib
from PIL import Image, ImageEnhance, ImageFilter
RAW = pathlib.Path('/home/user/shine-raw'); OUT = pathlib.Path(__file__).resolve().parents[2] / 'site' / 'img'
OUT.mkdir(parents=True, exist_ok=True)
def grade(im, sat=0.94, con=1.02):
    im = ImageEnhance.Color(im).enhance(sat); return ImageEnhance.Contrast(im).enhance(con)
def crop(im, aspect, cx=.5, cy=.5):
    w, h = im.size
    if w / h > aspect: nw, nh = int(h * aspect), h
    else: nw, nh = w, int(w / aspect)
    x = int(min(max(cx * w - nw / 2, 0), w - nw)); y = int(min(max(cy * h - nh / 2, 0), h - nh))
    return im.crop((x, y, x + nw, y + nh))
def save(im, name, widths, q=58, jq=80):
    for w in widths:
        if w > im.width: w = im.width
        r = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        if w >= 2000: r = r.filter(ImageFilter.UnsharpMask(1.2, 30, 2))
        r.save(OUT / f'{name}-{w}.avif', quality=q, speed=6)
        r.save(OUT / f'{name}-{w}.jpg', quality=jq, optimize=True, progressive=True)
    print(name, im.size, widths)
J = {}
def job(src, name, aspect, widths, cx=.5, cy=.5, sat=.94):
    im = grade(Image.open(RAW / src).convert('RGB'), sat)
    if aspect: im = crop(im, aspect, cx, cy)
    save(im, name, widths)
only = sys.argv[1:]
L = [
  ('t-ger-kod.png', 'sztyepp', None, (1280, 1920, 2560, 2880)),
  ('t-ger-kod.png', 'sztyepp-allo', .62, (750, 1125, 1500), .585, .5),
  ('t-racs.png', 'racs', 16 / 10, (1280, 1920, 2560), .5, .5),
  ('t-racs.png', 'racs-allo', .62, (750, 1125, 1500), .5, .5),
  ('t-ajto.png', 'ajto', 4 / 5, (800, 1280, 1600, 2000), .5, .55),
  ('t-feherlo.png', 'lo', 3 / 2.1, (800, 1280, 1920, 2560), .5, .5),
  ('t-lovas.png', 'iras', None, (1280, 1920, 2560, 2880)),
  ('t-lovas.png', 'iras-allo', .62, (750, 1125, 1500), .8, .5),
  ('g15.png', 'bodz', None, (800, 1280, 1920, 2560)),
  ('g08.png', 'hosor', None, (800, 1280, 1920, 2560)),
  ('g11.png', 'cuvan', None, (800, 1280, 1920, 2560)),
  ('g17.png', 'harsol', None, (800, 1280, 1920, 2560)),
  ('g12.png', 'benstesol', None, (800, 1280, 1920, 2560)),
  ('hoce.png', 'hoce', None, (800, 1280, 1920, 2560)),
  ('g14.png', 'niszlel', None, (800, 1280, 1920, 2560)),
  ('g07.png', 'kaposzta', None, (800, 1280, 1920, 2560)),
  ('g13.png', 'repa', None, (800, 1280, 1920, 2560)),
  ('g10.png', 'baarcag', None, (800, 1280, 1920, 2560)),
]
for t in L:
    if only and t[1] not in only: continue
    job(*t)
