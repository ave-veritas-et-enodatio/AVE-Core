"""Two drawings for the page's section on the voxel as a cell of foam at one potential: a slice of foam with a light wave in
its walls (from foamcell/fc_slice.py) and one seam as a circuit. Plain SVG with classes; colors come from the page."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / 'foamcell'))
from fc_slice import foam                                         # noqa: E402

LABEL = 'role="img" aria-label="{}"'


def head(x0, y0, x1, y1, cls, size):
    """arrowhead at the end of a line"""
    a = math.atan2(y1 - y0, x1 - x0)
    p = [(x1, y1)] + [(x1 - size * math.cos(a + s * .42), y1 - size * math.sin(a + s * .42)) for s in (-1, 1)]
    return f'<path class="{cls}" d="M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in p) + ' Z"/>'


def slice_svg(px=70, lo=2.0, hi=7.2, W=8.2):
    """The slice between two heights, px units a length."""
    cells, arrows, turns = foam()
    X = lambda p: (p[0] * px, (hi - p[1]) * px)
    w, h = W * px, (hi - lo) * px
    b = [f'<svg viewBox="0 0 {w:g} {h:g}" ' + LABEL.format('A slice of foam. No field is inside the voxels. Arrows across the walls show the electric field, '
         'rings along the walls the magnetic field, for a wave that runs to the right') + '>']
    for c in cells:
        P = [X(p) for p in c]
        if min(x for x, _ in P) < w and max(x for x, _ in P) > 0 and min(y for _, y in P) < h and max(y for _, y in P) > 0:
            b.append('<path class="cell" d="M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in P) + ' Z"/>')
    for p, q in arrows:
        (x0, y0), (x1, y1) = X(p), X(q)
        if 8 < y0 < h - 8 and 8 < y1 < h - 8:
            d = math.hypot(x1 - x0, y1 - y0)
            s = min(9, .62 * d)
            b.append(f'<path class="across" d="M{x0:.1f} {y0:.1f} L{x1 - .7 * s * (x1 - x0) / d:.1f} {y1 - .7 * s * (y1 - y0) / d:.1f}"/>' + head(x0, y0, x1, y1, 'acrosshead', s))
    for x, y, r, into in turns:
        (x, y), r = X((x, y)), r * px
        if 10 < y < h - 10:
            b.append(f'<circle class="turn" cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}"/>')
            k = r * .64
            b.append(f'<path class="turn" d="M{x-k:.1f} {y-k:.1f} L{x+k:.1f} {y+k:.1f} M{x-k:.1f} {y+k:.1f} L{x+k:.1f} {y-k:.1f}"/>' if into else
                     f'<circle class="turnhead" cx="{x:.1f}" cy="{y:.1f}" r="{r*.36:.1f}"/>')
    return ''.join(b) + f'<rect class="frame" x=".5" y=".5" width="{w-1:g}" height="{h-1:g}"/></svg>'


def seam_svg(w=574, h=364):
    """Three voxels round a seam: a capacitor in each wall, the coil of the ring, and the lock's coil beside each capacitor."""
    cx, cy, R, r = w / 2, 214, 158, 43
    V = [(cx + R * math.cos(t), cy - R * math.sin(t)) for t in map(math.radians, (90, 210, 330))]
    b = [f'<svg viewBox="0 0 {w} {h}" ' + LABEL.format('Three voxels round one seam. Between each two a capacitor, inside a ring with a coil, and beside each capacitor a dashed coil that is there only when the voxels lock') + '>']
    for i in range(3):
        (x0, y0), (x1, y1) = V[i], V[(i + 1) % 3]
        d = math.hypot(x1 - x0, y1 - y0)
        a = math.degrees(math.atan2(y1 - y0, x1 - x0))
        out = 1                                                   # the outside of the triangle lies to the right of the way round
        m, g, p, o = d / 2, 5, 19, 34 * out
        s = [f'<g transform="translate({x0:.1f} {y0:.1f}) rotate({a:.2f})">',
             f'<path class="wire" d="M{r} 0 H{m-g:.1f} M{m+g:.1f} 0 H{d-r:.1f}"/>',
             f'<path class="across heavy" d="M{m-g:.1f} {-p} V{p} M{m+g:.1f} {-p} V{p}"/>']
        n, q = 4, 13
        c0 = m - n * q / 2
        s.append(f'<path class="lock" d="M{m-48:.1f} 0 V{o} H{c0:.1f} M{c0+n*q:.1f} {o} H{m+48:.1f} V0"/>')
        s.append(f'<path class="lock coil" d="M{c0:.1f} {o}' + ''.join(f' a{q/2} {q/2*1.2:.1f} 0 0 0 {q} 0' for _ in range(n)) + '"/>')
        s.append(f'<circle class="dot" cx="{m-48:.1f}" cy="0" r="2.6"/><circle class="dot" cx="{m+48:.1f}" cy="0" r="2.6"/></g>')
        b += s
    for (x, y), t in zip(V, 'ABC'):
        b.append(f'<circle class="cell" cx="{x:.1f}" cy="{y:.1f}" r="{r}"/><text class="th" x="{x:.1f}" y="{y+7:.1f}" text-anchor="middle">{t}</text>')
    # the ring that runs through all three walls, with its coil at the lower side
    q = 38
    P = lambda t: (cx + q * math.cos(math.radians(t)), cy - q * math.sin(math.radians(t)))
    (xa, ya), (xb, yb) = P(248), P(292)
    s = (xb - xa) / 3
    b.append(f'<path class="turn heavy" d="M{xa:.1f} {ya:.1f}' + ''.join(f' a{s/2:.1f} {s/2*1.3:.1f} 0 0 0 {s:.1f} 0' for _ in range(3)) + f' A{q} {q} 0 1 0 {xa:.1f} {ya:.1f}"/>')
    x1, y1 = P(178)
    x0, y0 = P(166)
    b.append(head(x0, y0, x1, y1, 'turnhead', 13))
    return ''.join(b) + '</svg>'


if __name__ == '__main__':
    print(len(slice_svg()), len(seam_svg()))
