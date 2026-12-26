"""Electrons on the smallest whole foam, in full (Q1881 to Q1886): five voxels, each a tetrahedron, five corners with their four seams each.

Usage: co_smallest.py alike electrons A draws [first draw]    with an extra minus, do all spins alike lie lowest? (Q1882 to Q1884)
       co_smallest.py free electrons                          nothing turning, against halves that share or exclude, worked apart (Q1881)
       co_smallest.py hold                                    what a lit seam costs whose halves are not tied (Q1886)
       co_smallest.py trade [A ...]                           two held ends that trade places round a wall (Q1885)
The model, its signs and its words are those of co_few.py. Nothing is held by hand. The states are too many for its tables, so here each entry is
one place and one small number that says which ring, step or turning it belongs to; the strengths of a draw are filled in afterward.
"""
import itertools
import sys

import numpy as np
import scipy.sparse as sp

import co_few
from co_common import save
from co_few import Halves, Piece, low, trade

SEAMS = list(itertools.combinations(range(5), 2))
WALLS = list(itertools.combinations(range(5), 3))
VOXELS = list(itertools.combinations(range(5), 4))
co_few.PIECES["smallest"] = (5, SEAMS, WALLS)
RINGS, STEPS, TURN = 0, 10, 30                          # places in the list of strengths; a step stands at 10 to 19, or at 20 to 29 if the extra minus takes hold of it
CODES = 31


class Table(Halves):
    """All entries of rings, steps and turning, one row after the other. Codes over CODES carry a minus."""

    def __init__(self, places, up2):
        super().__init__(Piece("smallest"), places, up2)
        self.start, self.place, self.code, self.diag = [np.zeros(1, np.int64)], [], [], []
        for (A, p), masks in self.blocks.items():
            self.block(A, p, masks)
        self.start, self.place, self.code, self.diag = (np.concatenate(z) for z in (self.start, self.place, self.code, self.diag))
        assert len(self.place) == self.start[-1] < 2 ** 31
        self.start = self.start.astype(np.int32)

    def block(self, A, p, masks):
        n, x = len(masks), self.x
        rows, out = np.arange(n), []

        def add(where, m, amp, i, code):
            if where in self.blocks and len(m):
                j = self.at[where] + np.searchsorted(self.blocks[where], m)
                out.append((i.astype(np.int32), j.astype(np.int32), (code + CODES * (amp < 0)).astype(np.int8)))

        for q, rim in enumerate(x.rims):
            m, amp, i, now = masks, np.ones(n), rows, p
            for e, first in rim:
                m, amp, i = self.cross(m, amp, i, now, e, first)
                now ^= 1 << e
            add((A, now), m, amp, i, RINGS + q)
        for e, (a, b) in enumerate(x.seams):
            if (a in A) == (b in A):
                continue
            i, j = (a, b) if a in A else (b, a)
            m, amp, k = self.cross(masks, np.ones(n), rows, p, e, i == a)
            bit = m >> 2 * self.S + i & 1
            m = (m & ~(1 << 2 * self.S + i)) | bit << 2 * self.S + j
            odd = sum(min(i, j) < c < max(i, j) for c in A) % 2
            add((tuple(sorted(set(A) - {i} | {j})), p ^ 1 << e), m, amp, k, STEPS + 10 * odd + e)
        diag = np.zeros(n)
        for c in range(x.n):
            here = [2 * e + (x.seams[e][1] == c) for e in x.ports[c] if p >> e & 1] + ([2 * self.S + c] if c in A else [])
            diag += .75 * len(here)
            for s, t in itertools.combinations(here, 2):
                d = (masks >> s & 1) != (masks >> t & 1)
                diag += np.where(d, -.5, .5)
                add((A, p), masks[d] ^ (1 << s | 1 << t), np.ones(d.sum()), rows[d], TURN)
        i, j, code = (np.concatenate(z) for z in zip(*out))
        o = np.argsort(i, kind="stable")
        self.start.append(self.start[-1][-1] + np.cumsum(np.bincount(i, minlength=n)))
        self.place.append(j[o]), self.code.append(code[o]), self.diag.append(diag)

    def matrix_for(self, g, w, A, extra):
        """Read by rows, which is as good as by columns, since H is the same both ways. Every entry of a kind has one size."""
        size = np.r_[-np.asarray(g) * .5 ** 1.5, -np.asarray(w) * .5 ** .5, -np.asarray(w) * .5 ** .5 * (-1 if extra else 1), A]
        H = sp.csr_matrix((np.r_[size, -size][self.code], self.place, self.start), shape=(self.size,) * 2)
        return H, A * self.diag


def lowest(H, diag, seed=7, most=400, close=1e-4):
    """The lowest level, by Lanczos' way with three vectors. close bounds what is left over; the level is off by its square over the next gap."""
    v = np.random.default_rng(seed).normal(size=H.shape[0])
    v /= np.linalg.norm(v)
    old, a, b = np.zeros_like(v), [], []
    for k in range(most):
        u = H @ v
        u += diag * v
        a.append(float(u @ v))
        u -= a[-1] * v
        if b:
            u -= b[-1] * old
        b.append(float(np.linalg.norm(u)))
        if k > 20 and k % 5 == 0:
            T = np.diag(a) + np.diag(b[:-1], 1) + np.diag(b[:-1], -1)
            e, s = np.linalg.eigh(T)
            if b[-1] * abs(s[-1, 0]) < close:
                return float(e[0]), k + 1
        old, v = v, u / b[-1]
    raise RuntimeError("no level found")


def strengths(electrons, d, step=.6):
    """Drawn as in co_few.py: rings 0.5 to 1.5, steps the same times step."""
    rng = np.random.default_rng([155, 5, electrons, d])
    return rng.uniform(.5, 1.5, 10), step * rng.uniform(.5, 1.5, 10)


def both(electrons):
    places = list(itertools.combinations(range(5), electrons))
    return [Table(places, up2) for up2 in (0, electrons)]


# ---------------------------------------------------------------- worked apart: halves with nothing turning

def by_table(electrons, g, w, share, alike):
    """The best of all sets of ring signs: halves that step over seams with these signs, never two at one corner, and share or exclude."""
    places = list(itertools.combinations(range(5), electrons))
    spins = [(1,) * electrons] if alike else list(itertools.product((0, 1), repeat=electrons))
    states = {(A, s): k for k, (A, s) in enumerate(itertools.product(places, spins))}
    best, sets = np.inf, 0
    for free in itertools.product((1, -1), repeat=6):   # seams from corner 0 are plus; the other six may have either sign
        u = dict(zip(SEAMS, (1,) * 4 + free))
        ring = -sum(k * u[a, b] * u[b, c] * u[a, c] for k, (a, b, c) in zip(g, WALLS))
        h = np.zeros((len(states),) * 2)
        for (A, s), col in states.items():
            at = dict(zip(A, s))
            for e, (a, b) in enumerate(SEAMS):
                if (a in at) == (b in at):
                    continue
                i, j = (a, b) if a in at else (b, a)
                new = {c: v for c, v in at.items() if c != i} | {j: at[i]}
                key = tuple(sorted(new))
                passed = sum(a < c < b for c in at)
                h[states[key, tuple(new[c] for c in key)], col] -= w[e] * u[a, b] * (1 if share else (-1) ** passed)
        assert abs(h - h.T).max() == 0
        best, sets = min(best, ring + np.linalg.eigvalsh(h)[0]), sets + 1
    return best, sets, len(states)


def closed(x):
    """Four ring moves round each voxel, one after the other: one number for every pattern of lit seams?"""
    out = set()
    for v in VOXELS:
        for p in range(1 << 10):
            amp, now = 1, p
            for q, wall in enumerate(x.walls):
                if set(wall) <= set(v):
                    for e, first in x.rims[q]:
                        amp *= x.sign(now, e, first) * (-1 if now >> e & 1 else 1)
                        now ^= 1 << e
            assert now == p
            out.add(amp)
    return sorted(out)


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "alike":
        electrons, A, draws = int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
        first = int(sys.argv[5]) if len(sys.argv) > 5 else 0
        rows, tables = [], both(electrons)
        for d in range(first, first + draws):
            g, w = strengths(electrons, d)
            E, steps = zip(*(lowest(*t.matrix_for(g, w, A, True)) for t in tables))
            rows.append(dict(draw=d, least=E[0], alike=E[1], above=E[1] - E[0], rounds=steps))
            print(f"whole foam, {electrons} electrons, A = {A:g}, draw {d}: extra minus, all spins alike lie {E[1] - E[0]:.7f} above the lowest ({E[0]:.6f}; {steps} rounds)", flush=True)
        save(f"smallest_alike_{electrons}_{A:g}_{first}.json", dict(electrons=electrons, A=A, size=[t.size for t in tables], entries=[len(t.place) for t in tables], rows=rows))
    elif what == "free":
        electrons = int(sys.argv[2])
        rows, tables = [], both(electrons)
        g, w = strengths(electrons, 0)
        round_voxels = closed(Piece("smallest"))
        print("four ring moves round a voxel multiply to", round_voxels)
        for extra in (True, False):
            for t, alike in zip(tables, (False, True)):
                E, _ = lowest(*t.matrix_for(g, w, 0., extra), close=1e-5)
                want, sets, states = by_table(electrons, g, w, extra, alike)
                rows.append(dict(extra=extra, alike=alike, found=E, want=want, sets=sets, states=states))
                print(f"nothing turning, {electrons} electrons, extra minus {extra}, spins {'alike' if alike else 'free'}: {E:.8f} against {want:.8f} ({sets} sets of ring signs, {states} states each)", flush=True)
        save(f"smallest_free_{electrons}.json", dict(electrons=electrons, round_voxels=round_voxels, rows=rows))
    elif what == "hold":
        rows, x = [], Piece("smallest")
        for A in (0., .1, .3, .6, 1., 3.):
            E = []
            for up2 in (0, 2):
                h = Halves(x, [()], up2)
                E.append(float(low(h.rings(np.ones(10)) + A * h.turning())[0]))
            rows.append(dict(A=A, untied=E[1] - E[0], lowest=E[0]))
            print(f"A = {A:g}: a lit seam whose halves are not tied costs {E[1] - E[0]:.4f}; lowest level without electrons {E[0]:.4f}", flush=True)
        save("smallest_hold.json", rows)
    elif what == "trade":
        rows = []
        for A in map(float, sys.argv[2:]) if len(sys.argv) > 2 else (.01, .1, .3, .6, 1., 2., 3., 5., 10., 30.):
            r = dict(A=A, **trade("smallest", A))          # not at nought: sorting the equal levels there takes too much memory, and -1 and +1 are known
            rows.append(r)
            print({k: round(v, 4) if isinstance(v, float) else v for k, v in r.items()}, flush=True)
        save("smallest_trade" + "".join("_" + a for a in sys.argv[2:]) + ".json", rows)
