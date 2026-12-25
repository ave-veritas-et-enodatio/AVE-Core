"""Version 2 as a drawing: a patch of foam as a circuit. Each voxel a node, each wall a capacitor whose plates are the two faces, each seam a coil on
the ring through its three walls. Numbered marks for what is missing. Plain SVG with the classes of the page. No numbers are worked here."""
import math
import sys
from pathlib import Path
import numpy as np
from scipy.spatial import Voronoi
sys.path.insert(0, str(Path(__file__).parent.parent / 'circuit'))
from ci_draw import Sheet                                                               # noqa: E402


def patch(w, h, pitch, row, off, jitter, seed, share=.86):
    """a flat foam on a hexagon pattern pushed about a little; voxels shrunk towards their middles by one share"""
    rng = np.random.default_rng(seed)
    pts = []
    for j in range(-1, int(h / row) + 3):
        for i in range(-2, int(w / pitch) + 3):
            pts.append((off[0] + (i + .5 * (j % 2)) * pitch, off[1] + j * row))
    pts = np.array(pts) + rng.uniform(-jitter, jitter, (len(pts), 2))
    v = Voronoi(pts)
    cells = {}
    for n, reg in enumerate(v.point_region):
        r = v.regions[reg]
        if -1 in r or not r:
            continue
        P = v.vertices[r]
        c = pts[n]
        P = P[np.argsort(np.arctan2(P[:, 1] - c[1], P[:, 0] - c[0]))]
        cells[n] = c + share * (P - c)
    walls = []
    for (a, b), (p, q) in zip(v.ridge_points, v.ridge_vertices):
        if p < 0 or q < 0 or a not in cells or b not in cells:
            continue
        walls.append((a, b, v.vertices[p], v.vertices[q], p, q))
    seams = {}
    for n, (a, b, P, Q, p, q) in enumerate(walls):
        seams.setdefault(p, []).append(n), seams.setdefault(q, []).append(n)
    return pts, cells, walls, {k: (v.vertices[k], m) for k, m in seams.items() if len(m) == 3}


def head(s, x0, y0, x1, y1, cls, size=9):
    a = math.atan2(y1 - y0, x1 - x0)
    p = [(x1, y1)] + [(x1 - size * math.cos(a + k * .45), y1 - size * math.sin(a + k * .45)) for k in (-1, 1)]
    s.add(f'<path class="{cls}" d="M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in p) + ' Z"/>')


def arrow(s, x0, y0, x1, y1, cls, hcls, size=9):
    d = math.hypot(x1 - x0, y1 - y0)
    k = .7 * size / d
    s.add(f'<path class="{cls}" d="M{x0:.1f} {y0:.1f} L{x1 - k * (x1 - x0):.1f} {y1 - k * (y1 - y0):.1f}"/>')
    head(s, x0, y0, x1, y1, hcls, size)


def ring(s, x, y, r, cls='tie', bumps=4, at=90):
    """a ring round a seam with a coil in it"""
    half = 48
    P = lambda t: (x + r * math.cos(math.radians(t)), y + r * math.sin(math.radians(t)))
    (xa, ya), (xb, yb) = P(at - half), P(at + half)
    dx, dy = (xb - xa) / bumps, (yb - ya) / bumps
    d = math.hypot(dx, dy)
    rot = math.degrees(math.atan2(dy, dx))
    s.add(f'<path class="{cls}" d="M{xa:.1f} {ya:.1f}' + ''.join(f' a{d/2:.1f} {d/2*1.35:.1f} {rot:.0f} 0 0 {dx:.2f} {dy:.2f}' for _ in range(bumps)) + f' A{r:g} {r:g} 0 1 1 {xa:.1f} {ya:.1f}"/>')


def mark(s, x, y, n, r=13):
    s.add(f'<circle class="mark" cx="{x:.1f}" cy="{y:.1f}" r="{r}"/><text class="mk" x="{x:.1f}" y="{y+5.5:.1f}" text-anchor="middle">{n}</text>')


def foam_circuit(narrow=False):
    top = 62
    if narrow:
        w, h = 372, 548
        pts, cells, walls, seams = patch(w, h, 190, 164, (-4, 28), 10, 5)
    else:
        w, h = 760, 786
        pts, cells, walls, seams = patch(w, h, 190, 164, (0, 30), 12, 11)
    s = Sheet(w, h + top)
    cid = 'fcs' if narrow else 'fcb'
    s.add(f'<clipPath id="{cid}"><rect x="0" y="0" width="{w}" height="{h}" rx="10"/></clipPath><g transform="translate(0 {top})"><g clip-path="url(#{cid})">')
    seen = lambda p, m=0: -m < p[0] < w + m and -m < p[1] < h + m
    for n, P in cells.items():
        if any(seen(p, 60) for p in P):
            s.add('<path class="cell2" d="M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in P) + ' Z"/>')
    mids = []
    for a, b, P, Q, p, q in walls:
        A, B = pts[a], pts[b]
        # where the line of the middles crosses the wall, kept off its ends
        u = (Q - P) / np.linalg.norm(Q - P)
        t = np.clip((A - P) @ u, .5 * np.linalg.norm(Q - P) - 14, .5 * np.linalg.norm(Q - P) + 14)
        M = P + t * u
        n = (B - A) / np.linalg.norm(B - A)
        g = .5 * .14 * np.linalg.norm(B - A)
        mids.append((M, u, n, g, np.linalg.norm(Q - P)))
        if not seen(M, 40):
            continue
        for X, k in ((A, -1), (B, 1)):
            f = M + k * g * n
            s.add(f'<path class="wire thin" d="M{X[0]:.1f} {X[1]:.1f} L{f[0]:.1f} {f[1]:.1f}"/>')
            e = f - 19 * u, f + 19 * u
            s.add(f'<path class="plate" d="M{e[0][0]:.1f} {e[0][1]:.1f} L{e[1][0]:.1f} {e[1][1]:.1f}"/>')
    for k, (x, m) in seams.items():
        if seen(x, 30):
            ring(s, x[0], x[1], 21, 'coil2')
    for n, P in cells.items():
        if seen(pts[n], 6):
            s.add(f'<circle class="node" cx="{pts[n][0]:.1f}" cy="{pts[n][1]:.1f}" r="5"/>')
    s.add('</g>')
    marks(s, pts, mids, seams, MARKS[narrow])
    names(s, pts, mids, seams, MARKS[narrow], narrow, top)
    s.add('</g>')
    return s, pts, cells, walls, seams, mids


# which wall, seam or voxel carries which mark, by its place in the patch (nearest one is taken)
MARKS = {False: dict(halves=(278, 356), gap=(384, 194), color=(478, 350), turn=(177, 471), sag=(660, 414), node=(186, 32), wall=(327, 113), seam=(480, 82)),
         True: dict(halves=(87, 356), gap=(191, 181), color=(282, 352), turn=(183, 465), sag=(280, 411), node=(189, 20), wall=(136, 100), seam=(282, 74))}


def marks(s, pts, mids, seams, at):
    near = lambda P, q: int(np.argmin([np.hypot(*(np.asarray(p) - q)) for p in P]))
    M = [m[0] for m in mids]
    S = [v[0] for v in seams.values()]
    # 1. what holds a wall open: push outwards, pull inwards
    c, u, n, g, l = mids[near(M, at['gap'])]
    for k in (-1, 1):
        a, b = c - 11 * u + k * (g + 5) * n, c - 11 * u + k * (g + 34) * n
        arrow(s, *a, *b, 'elec', 'elechead')
        a, b = c + 11 * u + k * (g + 34) * n, c + 11 * u + k * (g + 5) * n
        arrow(s, *a, *b, 'light', 'lighthead')
    q = c + (g + 52) * n
    mark(s, q[0], q[1] - 2, 1)
    # 2. the electron's two halves: both ways along one wall
    c, u, n, g, l = mids[near(M, at['halves'])]
    for k in (-1, 1):
        a, b = c + k * 5.5 * n - k * 27 * u, c + k * 5.5 * n + k * 27 * u
        arrow(s, *a, *b, 'elec dash', 'elechead', 8)
    mark(s, *(c + 34 * (g / 12) * n), 2)
    # 3. three phases: three strokes across the wire, as on a one-line diagram
    c, u, n, g, l = mids[near(M, at['color'])]
    for k in (-1, 0, 1):
        q = c - (g + 22 + 7 * k) * n
        d = 9 * (u * .85 + n * .5)
        s.add(f'<path class="elec" d="M{q[0]-d[0]:.1f} {q[1]-d[1]:.1f} L{q[0]+d[0]:.1f} {q[1]+d[1]:.1f}"/>')
    mark(s, *(c - (g + 22) * n - 27 * u * np.sign(u[1])), 3)
    # 4. a rotor that looks the same after half a turn
    x = S[near(S, at['turn'])]
    s.add(f'<ellipse class="rotor" cx="{x[0]:.1f}" cy="{x[1]:.1f}" rx="14.5" ry="6" transform="rotate(-38 {x[0]:.1f} {x[1]:.1f})"/>')
    r = 33
    P = lambda t: (x[0] + r * math.cos(math.radians(t)), x[1] + r * math.sin(math.radians(t)))
    (xa, ya), (xb, yb), (xc, yc) = P(-150), P(15), P(4)
    s.add(f'<path class="elec" d="M{xa:.1f} {ya:.1f} A{r} {r} 0 0 1 {xc:.1f} {yc:.1f}"/>')
    head(s, xc, yc, xb, yb, 'elechead', 10)
    mark(s, x[0] + 52, x[1] - 6, 4)
    # 5. gravity: coil and capacitor both up
    x = S[near(S, at['sag'])]
    arrow(s, x[0] - 7, x[1] + 13, x[0] - 7, x[1] - 14, 'elec', 'elechead', 9)
    arrow(s, x[0] + 7, x[1] + 13, x[0] + 7, x[1] - 14, 'elec', 'elechead', 9)
    mark(s, x[0] + 40, x[1] - 14, 5)


def names(s, pts, mids, seams, at, narrow, top):
    """the names of the three parts above the patch, each with a line down to one of them"""
    near = lambda P, q: np.asarray(P[int(np.argmin([np.hypot(*(np.asarray(p) - q)) for p in P]))])
    v = near(pts, at['node'])
    c, u, n, g, l = min(mids, key=lambda m: np.hypot(*(m[0] - at['wall'])))
    x = near([q[0] for q in seams.values()], at['seam'])
    if narrow:
        rows = (('Wall', 'a capacitor', 44, c - g * n, 'start', 8), ('Voxel', 'a node', v[0], v, 'middle', v[0]), ('Seam', 'a coil', x[0] + 34, x + (12, -18), 'middle', x[0] + 34))
    else:
        rows = (('Voxel', 'a node, at one potential', v[0] - 30, v, 'start', 24), ('Wall', 'a capacitor, 1 to 2.9 × 10^{−43} F', c[0] + 8, c + g * n * np.sign(-n[1]), 'middle', c[0] + 20),
                ('Seam', 'a coil round three walls, 1.1 × 10^{−37} H', x[0] + 60, x + (15, -15), 'start', x[0] + 8))
    for a, b, lx, to, anchor, tx in rows:
        s.text(tx, -42, a, 'th', anchor), s.text(tx, -23, b, 'ts', anchor)
        s.add(f'<path class="lead2" d="M{lx:.1f} -14 L{to[0]:.1f} {to[1]:.1f}"/>')


if __name__ == '__main__':
    out = Path(sys.argv[1])
    style = '''text{font-family:Arial;fill:#fff}.bg{fill:#0f3a63}.cell2{fill:#fff;fill-opacity:.10;stroke:#fff;stroke-opacity:.35;stroke-width:1}.thin{stroke-width:1.1;stroke-opacity:.75}
.wire{fill:none;stroke:#c9d9e8;stroke-linecap:round}.plate{fill:none;stroke:#a9d3f7;stroke-width:4;stroke-linecap:round}.coil2{fill:none;stroke:#ffd9a0;stroke-width:2}.node{fill:#fff}.elec{fill:none;stroke:#ffab97;stroke-width:2.4;stroke-linecap:round}.light{fill:none;stroke:#a9d3f7;stroke-width:2.4;stroke-linecap:round}.elechead{fill:#ffab97}.lighthead{fill:#a9d3f7}.dash{stroke-dasharray:1 5}.rotor{fill:#ffab97}.lead2{fill:none;stroke:#fff;stroke-width:1;stroke-opacity:.8}.th{font-size:18px;font-weight:600}.ts{font-size:14.5px;fill:#dbe8f5}
.mark{fill:#c1121f;stroke:#fff;stroke-width:1.5}.mk{font-size:15px;font-weight:600}'''
    for nm, nar in (('big', False), ('small', True)):
        s, pts, cells, walls, seams, mids = foam_circuit(nar)
        for i, (M, u, n, g, l) in enumerate(mids if len(sys.argv) > 2 else []):
            if 0 < M[0] < s.w and 0 < M[1] < s.h:
                s.text(M[0], M[1] + 4, str(i), 'ts', 'middle')
        for k, (x, m) in (seams.items() if len(sys.argv) > 2 else []):
            if 0 < x[0] < s.w and 0 < x[1] < s.h:
                s.text(x[0], x[1] + 4, f's{k}', 'ts', 'middle')
        for n, p in enumerate(pts if len(sys.argv) > 2 else []):
            if 0 < p[0] < s.w and 0 < p[1] < s.h:
                s.text(p[0] + 8, p[1] - 6, f'v{n}', 'ts')
        s.b.insert(0, f'<rect class="bg" width="{s.w}" height="{s.h}"/>')
        (out / f'draw_{nm}.html').write_text(f'<body style="margin:0">{s.svg(style, f"width={s.w} height={s.h}")}')
