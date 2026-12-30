"""Own check, built from the geometry of Kelvin's foam alone (a = 1): an electron = (corner v, one of the four voxels V round it).
Pairs of it made on a seam with the two charges in voxels V, V': p1 same voxel, p2 two different voxels round the seam, p4 one of them at the seam's end, p5 both at the ends.
Can it be light with NO pairs that have both charges in one voxel (p1 = 0) and no step of the charge by itself (u = 0)?   Units: p of the bare half; light = 4/3 p s, s = 1/(2 sqrt2)."""
import itertools, numpy as np
sig = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]]); I2 = np.eye(2)
s = 1 / (2 * np.sqrt(2)); light = 4 / 3 * s
corners = [np.array(c) for c in sorted({p for a in (1, -1) for p in itertools.permutations((0, .25 * a, .5))} | {p for a in (1, -1) for p in itertools.permutations((0, .25 * a, -.5))})]
bcc = [np.array(t) + d for t in itertools.product(range(-2, 3), repeat=3) for d in (np.zeros(3), np.full(3, .5))]
V0 = [c for c in corners]                                                       # the 24 corners of the voxel at the origin
key = lambda x: tuple(np.round(np.mod(x + 1e-9, 1) * 8).astype(int) % 8)
def voxels(c): return [b for b in bcc if min(np.linalg.norm(c - b - v) for v in V0) < 1e-6]
def nbrs(c):
    out = {}
    for b in voxels(c):
        for v in V0:
            if abs(np.linalg.norm(b + v - c) - s) < 1e-6: out[tuple(np.round(b + v, 6))] = b + v
    return list(out.values())
reps = {}
for c in V0: reps.setdefault(key(c), c)
C = list(reps.values()); K = {key(c): i for i, c in enumerate(C)}; assert len(C) == 12
vox = [voxels(c) for c in C]; assert all(len(v) == 4 for v in vox)
place = {}                                                                       # (corner, offset of the voxel from it)
for i, c in enumerate(C):
    for b in vox[i]: place[i, tuple(np.round(b - c, 6))] = len(place)
n = len(place); ways = {q: [] for q in ("p1", "p2", "p4", "p5", "u")}
for i, c in enumerate(C):
    ns = nbrs(c); assert len(ns) == 4
    for d in ns:
        j = K[key(d)]; vd = voxels(d); near = lambda b, vs: any(np.linalg.norm(b - x) < 1e-6 for x in vs)
        for b in vox[i]:
            for e in vd:
                rb, re = near(b, vd), near(e, vox[i])
                kind = ("p1" if np.linalg.norm(b - e) < 1e-6 else "p2") if rb and re else "p4" if rb or re else "p5"
                ways[kind].append((place[i, tuple(np.round(b - c, 6))], place[j, tuple(np.round(e - d, 6))], d - c))
    for b in vox[i]:
        for e in vox[i]:
            if np.linalg.norm(b - e) > 1e-6: ways["u"].append((place[i, tuple(np.round(b - c, 6))], place[i, tuple(np.round(e - c, 6))], np.zeros(3)))
print("ways a place:", {k: len(w) / n for k, w in ways.items()})
def q(k, P, r, u=0, **p):
    M = np.zeros((n, 2, n, 2), complex); M[range(n), :, range(n), :] = P * I2
    for a, b, d in ways["p1"]: M[b, :, a, :] -= r * np.exp(-1j * k @ d) * I2        # the half steps, the charge stays (same voxel)
    for a, b, d in ways["u"]: M[b, :, a, :] -= u * I2
    for t, x in p.items():
        for a, b, d in ways[t]: M[b, :, a, :] += x * np.exp(-1j * k @ d) * np.tensordot(d / s, sig, 1)
    return M.reshape(2 * n, 2 * n)
sv = lambda *a, **p: np.sort(np.linalg.svd(q(*a, **p), compute_uv=False))
if __name__ == "__main__":
    r = .7512; rng = np.random.default_rng(0)
    for name, p in (("one voxel only (the note's)", dict(p1=1.)), ("author's rule: along alike is not here, only p1", dict(p1=4 / 3)), ("p2 = p4 = 1/3, none in one voxel", dict(p2=1 / 3, p4=1 / 3)), ("p4 = p5/... balance 2 p2 = 2 p4 + p5: p2 = 1/2, p4 = 1/6, p5 = 2/3 -> speed 14/12", dict(p2=.5, p4=1 / 6, p5=2 / 3))):
        P = 3 * r; e0 = sv(np.zeros(3), P, r, **p); spd = [sv(.01 * np.array(d) / np.linalg.norm(d), P, r, **p)[0] / .01 / light for d in ((1, 0, 0), (1, 1, 0), (1, 1, 1), (3, 2, 1))]
        ks = rng.uniform(-2 * np.pi, 2 * np.pi, (4000, 3)); worst = 0; low2 = 9
        for k in ks:
            e = sv(k, P, r, **p); h = 1e-4; t = k / np.linalg.norm(k)
            worst = max(worst, max(np.linalg.norm([(sv(k + h * np.eye(3)[c], P, r, **p)[0] - sv(k - h * np.eye(3)[c], P, r, **p)[0]) / (2 * h) for c in range(3)]) / light, 0))
        print("%s: price 3r = %.4f, lowest %.1e, next %s, speed %s, fastest slope of the lowest level %.4f" % (name, P, e0[0], np.round(np.unique(np.round(e0[2:], 4))[:3], 3), np.round(spd, 4), worst), flush=True)
