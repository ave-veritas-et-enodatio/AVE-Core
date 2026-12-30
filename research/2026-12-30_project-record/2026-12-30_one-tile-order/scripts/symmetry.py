"""Which order hides its directions, and up to which power of (wave number x part size)?

Idea: the pace of a long wave is a power series in the wave vector k. Every term is a polynomial in k that must
look the same after each turn (or boost) the order allows. A term that is not just a power of k.k shows a direction.
So: for each order's group, count the polynomials of each degree that the group leaves alone, and compare with
the round case, which has exactly one for each even degree (a power of k.k) and none for odd degree.
Nothing is fitted. The group is given by a few turns; invariants are found by linear algebra.

For events in space-time the group holds boosts and is endless. A polynomial left alone by the generators is left
alone by the whole group, so the generators are enough there too.
"""
import itertools, sys, json
import numpy as np
from math import comb, sqrt, cos, sin, pi

def monos(n, d):
    return [m for m in itertools.product(range(d + 1), repeat=n) if sum(m) == d]

def action(g, n, d, ms, idx):
    """matrix of p(x) -> p(g x) on the polynomials of degree d"""
    import functools
    lin = [{tuple(1 if a == j else 0 for a in range(n)): g[i, j] for j in range(n) if abs(g[i, j]) > 1e-15} for i in range(n)]
    def mul(p, q):
        r = {}
        for a, x in p.items():
            for b, y in q.items():
                c = tuple(u + v for u, v in zip(a, b)); r[c] = r.get(c, 0) + x * y
        return r
    pw = []
    for i in range(n):
        l = [{(0,) * n: 1.0}]
        for _ in range(d): l.append(mul(l[-1], lin[i]))
        pw.append(l)
    M = np.zeros((len(ms), len(ms)))
    for c, m in enumerate(ms):
        p = {(0,) * n: 1.0}
        for i, e in enumerate(m):
            if e: p = mul(p, pw[i][e])
        for a, x in p.items(): M[idx[a], c] = x
    return M

P = 2147483647                                                          # a prime, for exact counting with whole numbers
def rank_mod(A):
    """exact rank of a whole-number table, counted modulo a large prime (it can only come out too low, never too high)"""
    A = [[int(x) % P for x in r] for r in A]; A = np.array(A, dtype=object); r = 0
    A = A.astype(np.int64)
    for c in range(A.shape[1]):
        nz = np.nonzero(A[r:, c])[0]
        if not len(nz): continue
        q = r + nz[0]
        if q != r: A[[r, q]] = A[[q, r]]
        A[r] = A[r] * pow(int(A[r, c]), P - 2, P) % P
        o = np.nonzero(A[:, c])[0]; o = o[o != r]
        A[o] = (A[o] - (A[o, c][:, None] * A[r][None]) % P) % P
        r += 1
        if r == A.shape[0]: break
    return r

def invariants(gens, n, d, exact=False):
    ms = monos(n, d); idx = {m: i for i, m in enumerate(ms)}
    if exact:                                                            # all turns and boosts are tables of whole numbers
        A = np.concatenate([np.rint(action(np.array(g, float), n, d, ms, idx)) - np.eye(len(ms)) for g in gens])
        assert np.abs(A).max() < 2**52
        return len(ms) - rank_mod(A), None
    A = np.concatenate([action(np.array(g, float), n, d, ms, idx) - np.eye(len(ms)) for g in gens])
    A = A / max(1, np.abs(A).max())
    s = np.linalg.svd(A, compute_uv=False); s = np.concatenate([s, np.zeros(max(0, len(ms) - len(s)))])
    tol = 1e-9 * max(1.0, s[0]); k = int((s < tol).sum()); live = s[s >= tol]
    return k, (float(live.min() / s[0]) if len(live) else None)

def turn2(a): return [[cos(a), -sin(a)], [sin(a), cos(a)]]
def flip(v, metric=None):
    """mirror across the plane square to v (for space-time: with the given metric)"""
    v = np.array(v, float); G = np.eye(len(v)) if metric is None else np.diag(np.array(metric, float))
    return np.eye(len(v)) - 2 * np.outer(v, G @ v) / (v @ G @ v)
t = (1 + sqrt(5)) / 2
def rot3(axis, a):
    u = np.array(axis, float); u /= np.linalg.norm(u); K = np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]])
    return np.eye(3) + sin(a) * K + (1 - cos(a)) * K @ K

GROUPS = [
  # name, dimension, generators, what it stands for
  ('4-fold', 2, [turn2(pi / 2)], 'square rows on a floor'),
  ('6-fold', 2, [turn2(pi / 3)], 'honeycomb, and the hat and spectre orders on a floor'),
  ('10-fold', 2, [turn2(pi / 5)], 'Penrose order on a floor (two shapes)'),
  ('12-fold', 2, [turn2(pi / 6)], 'square-triangle order on a floor'),
  ('one axis, 6-fold', 3, [rot3((0, 0, 1), pi / 3), rot3((1, 0, 0), pi)], 'hat floors stacked in space'),
  ('cube turns only', 3, [rot3((0, 0, 1), pi / 2), rot3((1, 1, 1), 2 * pi / 3)], 'the one-handed 3D shape (44 contacts) on its cube grid'),
  ('cube', 3, [rot3((0, 0, 1), pi / 2), rot3((1, 1, 1), 2 * pi / 3), -np.eye(3)], 'neat rows: cubes, Kelvin, every cubic crystal'),
  ('icosahedron turns only', 3, [rot3((0, 1, t), 2 * pi / 5), rot3((1, 1, 1), 2 * pi / 3)], 'icosahedral order with one hand'),
  ('icosahedron', 3, [rot3((0, 1, t), 2 * pi / 5), rot3((1, 1, 1), 2 * pi / 3), -np.eye(3)], 'icosahedral order'),
  ('4 directions: cube', 4, [flip((1, -1, 0, 0)), flip((0, 1, -1, 0)), flip((0, 0, 1, -1)), flip((0, 0, 0, 1))], 'four-dimensional cubes'),
  ('4 directions: 24-cell', 4, [flip((0, 1, -1, 0)), flip((0, 0, 1, -1)), flip((0, 0, 0, 1)), flip((1, -1, -1, -1))], 'four-dimensional, 24 neighbors'),
  ('4 directions: 600-cell', 4, [flip((1, 0, 0, 0)), flip((t, 1, 1 / t, 0)), flip((0, 1, 0, 0)), flip((0, t, 1, 1 / t)) if False else flip((1, 1, 1, 1))], 'four-dimensional, 120 neighbors'),
]
# events: whole-number points with length  -t^2 + x^2 + y^2 (+ z^2); the turns, mirrors and boosts that keep them (Vinberg's mirrors)
ev3 = [flip((0, 1, -1), (-1, 1, 1)), flip((0, 0, 1), (-1, 1, 1)), flip((1, 1, 1), (-1, 1, 1))]
ev4 = [flip((0, 1, -1, 0), (-1, 1, 1, 1)), flip((0, 0, 1, -1), (-1, 1, 1, 1)), flip((0, 0, 0, 1), (-1, 1, 1, 1)), flip((1, 1, 1, 1), (-1, 1, 1, 1))]
GROUPS += [
  ('events, 2 directions of space', 3, ev3, 'whole-number points of space-time, boosts included'),
  ('events, 3 directions of space', 4, ev4, 'whole-number points of space-time, boosts included'),
  ('events, only the turns and mirrors', 4, ev4[:3], 'the same points if each event is linked to finitely many others at rest'),
]

if __name__ == '__main__':
    out = []; top = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    for name, n, gens, what in GROUPS:
        if name == '4 directions: 600-cell':
            a = np.array([[1, 0, 0, 0], [0.5, 0.5, 0.5, 0.5], [t / 2, 0.5, 1 / (2 * t), 0]])
            # unit icosians: left and right multiplication by two of them generate the turns
            def L(q): a0, b, c, d = q; return np.array([[a0, -b, -c, -d], [b, a0, -d, c], [c, d, a0, -b], [d, -c, b, a0]])
            def R(q): a0, b, c, d = q; return np.array([[a0, -b, -c, -d], [b, a0, d, -c], [c, -d, a0, b], [d, c, -b, a0]])
            gens = [L(a[1]), L(a[2]), R(a[1]), R(a[2])]
        row = {}; first = None; mindgap = 1
        dmax = top if n < 4 else min(top, 12)
        for d in range(1, dmax + 1):
            k, gap = invariants(gens, n, d, exact=name.startswith('events')); row[d] = k
            if gap is not None: mindgap = min(mindgap, gap)
            if first is None and k != (1 if d % 2 == 0 else 0): first = d
        out.append(dict(name=name, dims=n, what=what, count=row, first=first, checked_to=dmax, sharpness=mindgap))
        print(f"{name:36s} n={n} first skew at degree {first}   counts {[row[d] for d in range(1, dmax + 1)]}   " + ("(counted exactly, whole numbers)" if name.startswith('events') else f"(smallest live/size {mindgap:.1e}, cut at 1e-9)"))
    json.dump(out, open('/tmp/work/out/symmetry.json', 'w'), indent=1)
