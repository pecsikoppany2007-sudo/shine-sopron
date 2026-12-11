# Shine logó v2: tiszta újrarajzolás (kopi 2026-12-11: hullámos csíkok, lyukak, ugráló láng volt a v1-ben).
# - A nagy betűk (S, h, i, N, E, alsó vonal, hold) egyetlen sziluettként: sötét kitöltés, rajta a borostyán belső csíkok.
#   Így a két szín között nem maradhat rés (ez látszott lyuknak a világos lábléc-logón).
# - 3x felskálázás + simítás után potrace, nagy apró-folt szűréssel: egyenes szárak, sima ívek.
# - Az i pontja mértani: borostyán korong + sötét közép (a forrásból mérve). A láng külön, simítva, álló.
# - A „MONGOL BISTRO” valódi betűből (Cinzel 400) görbévé alakítva, a forrás méretére és szélességére illesztve.
# Futtatás: python3 forras/py/logo2.py <logo-crop.png> <cinzel-400.woff2> forras/logo-symbol.html forras/logo-shine.svg
import sys, numpy as np, potrace
from PIL import Image
from scipy import ndimage as nd
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

src, fontf, out_sym, out_svg = sys.argv[1:5]
S = 3
im = Image.open(src).convert('RGB')
im = im.resize((im.width * S, im.height * S), Image.LANCZOS)
a = np.array(im).astype(float)
lum = 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
sat = a.max(2) - a.min(2)
dark = lum < 120
amber = ~dark & (sat > 40) & (lum < 228)
ink = dark | amber

def box(x0, y0, x1, y1):
    m = np.zeros_like(ink); m[y0 * S:y1 * S, x0 * S:x1 * S] = True; return m
yy, xx = np.mgrid[0:ink.shape[0], 0:ink.shape[1]]
RING = (xx - 760.75 * S) ** 2 + (yy - 180.4 * S) ** 2 <= (31.0 * S) ** 2
DOT = RING | box(722, 66, 800, 148)   # láng + pont: külön kezeljük (kör alakú kivágás, hogy a hold csúcsai megmaradjanak)

lab, n = nd.label(ink & ~DOT)
sizes = nd.sum(ink, lab, range(1, n + 1))
body = lab == (np.argmax(sizes) + 1)   # a fő test: betűk + alsó vonal + hold

def fill_small_holes(m, maxa):
    holes = nd.binary_fill_holes(m) & ~m
    hl, hn = nd.label(holes)
    if hn:
        hs = nd.sum(holes, hl, range(1, hn + 1))
        for i, s in enumerate(hs):
            if s < maxa: m = m | (hl == i + 1)
    return m

def smooth(m, sigma):
    return nd.gaussian_filter(m.astype(float), sigma) > 0.5

def drop_specks(m, mina):
    l, k = nd.label(m)
    if not k: return m
    s = nd.sum(m, l, range(1, k + 1))
    keep = np.zeros(k + 1, bool); keep[1:] = s >= mina
    return keep[l]

sil = smooth(fill_small_holes(body, 4000 * S * S // 9), 2.4)
amb = amber & body
amb = drop_specks(smooth(amb, 2.2), 900)
amb &= nd.binary_erosion(sil, iterations=2 * S)   # a sötét körvonal mindenhol megmarad

# láng: a pont fölötti rész, simítva
fl = ink & box(722, 66, 800, 146)
fl = drop_specks(smooth(fill_small_holes(fl, 300), 2.0), 400)

def trace(mask, alphamax=1.15, opt=0.35, turd=120):
    bm = potrace.Bitmap(~mask)
    p = bm.trace(turdsize=turd, alphamax=alphamax, opticurve=True, opttolerance=opt)
    d = []
    for c in p:
        s = c.start_point; d.append(f'M{s.x:.0f} {s.y:.0f}')
        for seg in c.segments:
            if seg.is_corner:
                d.append(f'L{seg.c.x:.0f} {seg.c.y:.0f}L{seg.end_point.x:.0f} {seg.end_point.y:.0f}')
            else:
                d.append(f'C{seg.c1.x:.0f} {seg.c1.y:.0f} {seg.c2.x:.0f} {seg.c2.y:.0f} {seg.end_point.x:.0f} {seg.end_point.y:.0f}')
        d.append('Z')
    return ''.join(d)

# i pontja (forrásból mérve: középpont 760.75, 180.4; külső sugár 29.6, belső 13.8)
cx, cy, R, r = 760.75 * S, 180.4 * S, 29.6 * S, 13.8 * S
def circle(x, y, rad):
    return f'M{x - rad:.1f} {y:.1f}a{rad:.1f} {rad:.1f} 0 1 0 {2 * rad:.1f} 0a{rad:.1f} {rad:.1f} 0 1 0 {-2 * rad:.1f} 0Z'

# „MONGOL BISTRO” Cinzel betűvel: nagybetű-magasság a forrás szerint (439–477 → 38 px), szélesség 375–1156
f = TTFont(fontf)
gs, cmap, upm = f.getGlyphSet(), f.getBestCmap(), f['head'].unitsPerEm
cap = f['OS/2'].sCapHeight or 700
txt = 'MONGOL BISTRO'
scale = 38.0 * S / cap
adv = [gs[cmap[ord(ch)]].width * scale for ch in txt]
x_left, x_right, base = 375 * S, 1156 * S, 477 * S
# betűköz: a teljes szélesség kitöltése (az utolsó betű saját szélessége nem kap utána közt)
track = ((x_right - x_left) - sum(adv[:-1]) - adv[-1]) / (len(txt) - 1)
sub, x = [], x_left
for ch, w in zip(txt, adv):
    if ch != ' ':
        pen = SVGPathPen(gs)
        gs[cmap[ord(ch)]].draw(TransformPen(pen, (scale, 0, 0, -scale, x, base)))
        sub.append(pen.getCommands())
    x += w + track
subtitle = ''.join(sub)
import re
subtitle = re.sub(r'-?\d+\.\d+', lambda m: f'{float(m.group()):.0f}', subtitle)

# közös vászon: minden koordinátát az origóba tolunk (külső svg viewBox mindig 0 0 W H)
ys, xs = np.where(sil | fl)
x0 = min(xs.min(), x_left) - 6; y0 = min(ys.min(), cy - R) - 6
x1 = max(xs.max(), x_right) + 6; y1 = max(ys.max(), base + 2) + 6
W, H = int(x1 - x0), int(y1 - y0)
tr = f'translate({-x0:.0f} {-y0:.0f})'
body_d, amb_d, fl_d = trace(sil), trace(amb), trace(fl, 1.0, 0.3, 60)
dark_d = body_d + subtitle
sym = (f'<svg class="logo-def" aria-hidden="true" focusable="false" width="0" height="0"><symbol id="logo" viewBox="0 0 {W} {H}">'
       f'<g transform="{tr}"><path class="lg-d" d="{dark_d}"/><path class="lg-a" d="{amb_d}"/>'
       f'<path class="lg-a" d="{fl_d}{circle(cx, cy, R)}"/><path class="lg-d" d="{circle(cx, cy, r)}"/></g></symbol></svg>')
open(out_sym, 'w').write(sym)
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><g transform="{tr}">'
       f'<path fill="#35230f" d="{dark_d}"/><path fill="#b9864f" d="{amb_d}"/>'
       f'<path fill="#b9864f" d="{fl_d}{circle(cx, cy, R)}"/><path fill="#35230f" d="{circle(cx, cy, r)}"/></g></svg>')
open(out_svg, 'w').write(svg)
print('viewBox 0 0', W, H, '| bytes', len(sym))
