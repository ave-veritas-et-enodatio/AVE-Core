"""A slice of foam for the drawings: every voxel shrunk toward its middle by one share, and an even light wave running to the
right, its electric field across the walls and its magnetic field along them. Used by fc_picture.py and by the page of the
ideal circuit (circuit/ci_page.py)."""
import numpy as np
from scipy.spatial import Voronoi


def foam(W=8.2, H=8.3, share=0.27, seed=5, wave_length=7.6):
    """cells: corners of the shrunk voxels. arrows: (tail, head) of the electric field. turns: (x, y, radius, into the page?)."""
    rng = np.random.default_rng(seed)
    pts = rng.uniform((-2, -2), (W + 2, H + 2), (int((W + 4) * (H + 4) / 1.55), 2))
    for _ in range(4):                                            # even the points out a little, as in the 'evened' boxes
        vor = Voronoi(np.r_[pts, pts * [-1, 1] - [4, 0], pts * [-1, 1] + [2 * (W + 2), 0], pts * [1, -1] - [0, 4], pts * [1, -1] + [0, 2 * (H + 2)]])
        new = []
        for i in range(len(pts)):
            p = vor.vertices[vor.regions[vor.point_region[i]]]
            o = np.argsort(np.arctan2(*(p - p.mean(0)).T[::-1]))
            p = p[o]
            q = np.roll(p, -1, 0)
            a = p[:, 0] * q[:, 1] - q[:, 0] * p[:, 1]
            new.append(((p + q) * a[:, None]).sum(0) / (3 * a.sum()))
        pts = np.array(new)
    vor = Voronoi(pts)
    cells = []
    for i, r in enumerate(vor.point_region):
        reg = vor.regions[r]
        if -1 not in reg and reg:
            cells.append(pts[i] + (1 - share) * (vor.vertices[reg] - pts[i]))
    wave = lambda x: np.sin(2 * np.pi * (x - 0.35) / wave_length)
    arrows, turns = [], []
    for (i, j), rv in zip(vor.ridge_points, vor.ridge_vertices):
        if -1 in rv:
            continue
        a, b = vor.vertices[rv]
        r = pts[j] - pts[i]
        h, L = np.linalg.norm(r), np.linalg.norm(b - a)
        e, along = r / h, (b - a) / L                             # across the wall and along it
        foot = (pts[i] + pts[j]) / 2
        lo, hi = sorted(((a - foot) @ along * (1 - share), (b - foot) @ along * (1 - share)))      # the flat stretch between two shrunk voxels
        n = 1 if hi - lo < 0.62 else 3
        for q, kind in [(foot + (lo + hi) / 2 * along, 'H' if n == 3 else 'E')] + ([(foot + (lo + x * (hi - lo)) * along, 'E') for x in (0.2, 0.8)] if n == 3 else []):
            if not (0.2 < q[0] < W - 0.2 and 0.2 < q[1] < H - 0.2) or hi - lo < 0.2:
                continue
            w = wave(q[0])
            if kind == 'E':                                       # an even field straight up falls E.r across the wall
                f = 0.46 * share * h * abs(w * e[1]) ** 0.7 * np.sign(w * e[1]) * e
                if np.linalg.norm(f) > 0.045:
                    arrows.append((q - f, q + f))
            elif abs(w) > 0.1:                                    # field up and the wave to the right: out of the page
                turns.append((*q, 0.092 * np.sqrt(abs(w)), w < 0))
    return cells, arrows, turns
