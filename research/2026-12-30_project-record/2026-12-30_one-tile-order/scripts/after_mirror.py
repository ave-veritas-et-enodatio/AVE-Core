"""ONE LAW FOR A WHOLE STRETCH OF TIME: does it keep a wave's energy on ANY set of points in space and time?
Checked by the audit thread (independent-audit/one-tile-new-parts-2026-12-30, 19:44 UTC): the proof holds, light and the closing mirror included. It needs a stretch that repeats. On the net
itself a wave only fades, and reading the fade as a beat is borrowed from quantum theory (Osterwalder and Schrader, 1973).
Claim. Take points whose pattern repeats in time and is its own mirror image there. Give each the room nearest to it and link only those that share a wall, wall over distance for a
capacitor, loop over seam for a coil. Then one repeat has a law T that is symmetric and positive, so T = exp(-stretch x H) with one real beat for each wave, and nothing grows.
Reason. Any place left of the mirror is nearer to a part on the left than to that part's mirror image. So the rooms of the left parts fill the left side exactly, and what crosses
the mirror is only links from a part to ITS OWN mirror image (or parts that lie on the mirror). Then the sum over one side is a state R, the other side is its mirror image, and T = R*R.
For light the same: a seam that lies in the mirror belongs to a loop that is its own mirror image.
Test: random points, mirrored in time, in 1 + 1, 2 + 1 and 3 + 1 directions, for a plain wave and for light. The swing after one repeat is z times the swing before (time counted like
space), and z = exp(-stretch x beat). A wave keeps its energy if every z is real and above nought. Against it: links to all parts within a set distance, wall or no wall.
Lumped, lossless, small signal, no noise, no force.   python3 after_mirror.py"""
import numpy as np, itertools
from scipy.spatial import Voronoi, ConvexHull
from scipy.linalg import eigvals
def size(X, d):
    """content of the hull of the points X, which lie in a flat piece of d directions"""
    if d == 0: return 1.0
    Y = X - X.mean(0); s, v = np.linalg.svd(Y, full_matrices=False)[1:]
    if len(X) <= d or s[d - 1] < 1e-11: return 0.0
    Z = Y @ v[:d].T; return float(np.ptp(Z[:, 0])) if d == 1 else ConvexHull(Z).volume
def net(P):
    """rooms of the points P in a box of side 1 that repeats all ways, the last direction is time. E: links (wall over distance). L: loops (seam over area) with their corners in turn"""
    n, d = P.shape; S = np.array(list(itertools.product((-1, 0, 1), repeat=d))); Q = (P[None] + S[:, None]).reshape(-1, d); V = Voronoi(Q); C = V.vertices; at = {}; E = {}; L = {}
    nm = [(p % n, tuple(int(x) for x in S[p // n])) for p in range(len(Q))]; key = lambda p: (nm[p][1][-1], nm[p][0], nm[p][1]); home = [(0,) * d == x[1] for x in nm]; walls = [[] for _ in Q]
    for (a, b), v in zip(V.ridge_points, V.ridge_vertices):
        for p in (a, b): walls[p].append(frozenset(v)); [at.setdefault(u, set()).add(p) for u in v]
        a, b = sorted((a, b), key=key)
        if home[a] and -1 not in v and (s := size(C[list(v)], d - 1)) > 1e-12: E[(nm[a], nm[b])] = s / np.linalg.norm(Q[a] - Q[b])
    for p in range(len(Q)) if d > 2 else ():
        if not home[p]: continue
        for v, w in itertools.combinations(walls[p], 2):
            c = v & w
            if len(c) < d - 1 or -1 in c or (s := size(C[list(c)], d - 2)) == 0: continue
            ring = sorted(set.intersection(*(at[u] for u in c)), key=key); X = Q[ring] - Q[ring].mean(0); u = np.linalg.svd(X, full_matrices=False)[2][:2]; ang = np.arctan2(X @ u[1], X @ u[0]); ring = [ring[i] for i in np.argsort(ang)]
            if home[min(ring, key=key)]: L.setdefault(frozenset(ring), (tuple(nm[i] for i in ring), s / ConvexHull(X @ u.T).volume))
    pos = lambda f: P[f[1][0]] + np.array(f[1][1]) - P[f[0][0]]; t = sum(w * np.outer(pos(f), pos(f)) for f, w in E.items()); return E, list(L.values()), np.abs(t - np.eye(d)).max()
def law(P, E, L, q, light):
    """matrices M-, M0, M+ of the law M-/z + M0 + z M+, for the wave number q along space"""
    n, d = P.shape; e = list(E); no = {f: i for i, f in enumerate(e)}; ph = lambda s: np.exp(1j * np.dot(q, s[:-1])); w = np.array([E[f] for f in e]); G = np.zeros((2, len(e), n), complex); H = lambda A: A.conj().T
    for i, (a, b) in enumerate(e): G[0, i, a[0]] -= 1; G[b[1][-1], i, b[0]] += ph(b[1])
    join = lambda X, W: [H(X[1]) @ (W[:, None] * X[0]), H(X[0]) @ (W[:, None] * X[0]) + H(X[1]) @ (W[:, None] * X[1]), H(X[0]) @ (W[:, None] * X[1])]
    if not light: return join(G, w)
    C = np.zeros((2, len(L), len(e)), complex)
    for r, (ring, _) in enumerate(L):
        for a, b in zip(ring, ring[1:] + ring[:1]):
            for a, b, g in ((a, b, 1), (b, a, -1)):
                f = ((a[0], (0,) * d), (b[0], tuple(int(x) for x in np.subtract(b[1], a[1]))))
                if f in no: C[a[1][-1], r, no[f]] += g * ph(a[1]); break
            else: raise KeyError(f)
    M = join(C, np.array([x[1] for x in L])); g = [w[:, None] * G[k] for k in (0, 1)]                                 # a loop law leaves a level free at each part: tie it down with the plain wave's own sum
    return [M[0] + g[0] @ H(g[1]), M[1] + g[0] @ H(g[0]) + g[1] @ H(g[1]), M[2] + g[1] @ H(g[0])]
def swings(M):
    n = len(M[1]); O, I = np.zeros((n, n)), np.eye(n); z = eigvals(np.block([[O, I], [-M[0], -M[1]]]), np.block([[I, O], [O, M[2]]])); z = z[np.isfinite(z)]; return z[(abs(z) > 1e-6) & (abs(z) < 1 - 1e-9)]
def both(P, E, L, q):
    """swings of the plain wave and of light. Light's list holds the tied-down level twice, with the plain wave's own swings: those are taken out"""
    zs = swings(law(P, E, L, q, False)); z = list(swings(law(P, E, L, q, True))) if L else []
    if L: [z.pop(int(np.argmin([abs(np.log(x / y)) for x in z]))) for y in zs for _ in (0, 1)]
    return zs, np.array(z)
def show(name, z): print('   %-52s %3d waves, farthest from a real z above nought: %.1e' % (name, len(z), (np.abs(z - np.abs(z)) / np.abs(z)).max()), flush=True)
def near(P, reach):
    n, d = P.shape; F = {}; O = (0,) * d
    for s in itertools.product((-1, 0, 1), repeat=d):
        for i, j in itertools.product(range(n), repeat=2):
            if s[-1] >= 0 and (s[-1] > 0 or (i, O) < (j, s)) and 0 < np.linalg.norm(P[j] + s - P[i]) < reach: F[((i, O), (j, s))] = 1.0
    return F
def main():
    for d, half in ((2, 20), (3, 14), (4, 8)):
        for sd in (1, 2, 3):
            r = np.random.default_rng(sd); A = r.uniform(0, 1, (half, d)); A[:, -1] *= 0.5; B = A.copy(); B[:, -1] = 1 - B[:, -1]; P = np.vstack([A, B]); E, L, miss = net(P); q = np.array([1.1, 0.7, 0.4])[:d - 1]
            x = [f for f, w in E.items() if f[1][1][-1] == 1 and w > 1e-11]; own = all((f[0][0] - f[1][0]) % half == 0 and not any(f[1][1][:-1]) for f in x)
            print('%d + 1 directions, %d points, draw %d: walls times distances fill the box but for %.0e. %d links cross the mirror between repeats, each to its own mirror image: %s' % (d - 1, 2 * half, sd, miss, len(x), own))
            zs, zl = both(P, E, L, q); show('plain wave, wall law', zs)
            if d > 2: show('light, wall law', zl)
            pace = []
            for u in ((1, 0, 0), (1, 1, 1), (2, -1, .5)): u = np.array(u[:d - 1]) / np.linalg.norm(u[:d - 1]); a, b = both(P, E, L, 0.2 * u); pace.append([np.sort(-np.log(abs(a)))[0] / 0.2] + list(np.sort(-np.log(abs(b)))[:d - 2] / 0.2))
            print('   long waves (31 boxes long), pace in three directions: plain wave %s%s' % (' '.join('%.5f' % x[0] for x in pace), '; light ' + ' '.join('/'.join('%.5f' % y for y in x[1:]) for x in pace) if d > 2 else ''))
            show('plain wave, alike links to all within 1.6 spacings', swings(law(P, near(P, 1.6 * (2 * half)**(-1 / d)), [], q, False)))
if __name__ == '__main__': main()
