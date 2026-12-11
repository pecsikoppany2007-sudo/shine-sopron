# A Shine logó vektorizálása a saját étlapjuk 4x-es felskálázott képéből (két szín: sötétbarna + borostyán).
import sys, numpy as np, potrace
from PIL import Image, ImageFilter
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGB')
im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
a = np.array(im).astype(float)
lum = 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
sat = a.max(2) - a.min(2)
def smooth(mask, r=1.8):
    m = Image.fromarray((mask * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(r))
    return np.array(m) > 127
dark = smooth(lum < 125, 1.3)
amber = smooth((lum >= 105) & (lum < 205) & (sat > 55)) & ~dark
def trace(mask):
    bm = potrace.Bitmap(~mask)
    p = bm.trace(turdsize=60, alphamax=1.0, opticurve=True, opttolerance=0.25)
    d = []
    for c in p:
        s = c.start_point; d.append(f'M{s.x:.1f} {s.y:.1f}')
        for seg in c.segments:
            if seg.is_corner:
                d.append(f'L{seg.c.x:.1f} {seg.c.y:.1f}L{seg.end_point.x:.1f} {seg.end_point.y:.1f}')
            else:
                d.append(f'C{seg.c1.x:.1f} {seg.c1.y:.1f} {seg.c2.x:.1f} {seg.c2.y:.1f} {seg.end_point.x:.1f} {seg.end_point.y:.1f}')
        d.append('Z')
    return ''.join(d)
ys, xs = np.where(dark | amber)
x0, y0, x1, y1 = xs.min() - 6, ys.min() - 6, xs.max() + 6, ys.max() + 6
w, h = x1 - x0, y1 - y0
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} {w} {h}">'
       f'<path fill="#b9864f" d="{trace(amber)}"/>'
       f'<path fill="#35230f" fill-rule="evenodd" d="{trace(dark)}"/></svg>')
open(out, 'w').write(svg)
print(w, h, len(svg))
