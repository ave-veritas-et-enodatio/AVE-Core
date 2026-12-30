"""One electron goes once round a seam, one way or the other, and comes back to its voxel (its row runs on to a far partner that rests).
Firm contacts, crossings add up. How do the two outcomes compare, with nothing put in and with exclusion read from the lines?"""
import numpy as np
from firm import *

rng = np.random.default_rng(11)
worst = {False: [], True: []}
square = {False: [], True: []}
for t in range(60):
    # u far partner, v start, x and w the two others at the seam; y a fourth voxel for a ring of four
    v, x, w = np.zeros(3), np.array([1., 0, 0]) + .1 * rng.normal(size=3), np.array([.5, .87, 0]) + .1 * rng.normal(size=3)
    y = np.array([.5, -.87, 0]) + .1 * rng.normal(size=3)
    d = rng.normal(size=3); u = d / np.linalg.norm(d)
    P = Firm(np.array([u, v, x, w]), [(0, 1), (1, 2), (2, 3), (1, 3)])
    mv = {(a, c): (to, M) for a, c, to, M in P.moves()}
    def go(P, mv, start, order, exclude):
        c, M = start, np.eye(P.states[start].shape[-1])
        for a in order:
            to, m = mv[a, c]
            M = m @ M * ((-1) ** P.before(c, a) if exclude else 1)
            c = to
        return M
    for ex in (False, True):
        f, r = go(P, mv, 1, (1, 2, 3), ex), go(P, mv, 1, (3, 2, 1), ex)
        worst[ex].append((np.vdot(f, r) / np.sqrt(np.vdot(f, f) * np.vdot(r, r))).real)
    # ring of four v x w' y without its own seams: walls v-x, x-q, q-y, y-v with q far side
    q = x + y - v + .1 * rng.normal(size=3)
    P4 = Firm(np.array([u, v, x, q, y]), [(0, 1), (1, 2), (2, 3), (3, 4), (1, 4)])
    m4 = {(a, c): (to, M) for a, c, to, M in P4.moves()}
    for ex in (False, True):
        f, r = go(P4, m4, 1, (1, 2, 3, 4), ex), go(P4, m4, 1, (4, 3, 2, 1), ex)
        square[ex].append((np.vdot(f, r) / np.sqrt(np.vdot(f, f) * np.vdot(r, r))).real)
for ex in (False, True):
    print("exclusion read from the lines" if ex else "nothing put in", "| ring of three, one way against the other: from %+.6f to %+.6f" % (min(worst[ex]), max(worst[ex])), "| ring of four: from %+.6f to %+.6f" % (min(square[ex]), max(square[ex])))
