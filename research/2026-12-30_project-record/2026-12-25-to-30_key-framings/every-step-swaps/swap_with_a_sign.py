"""Second reading of the swap whose sign is put in by hand (every crossing trades the two wires and turns the whirl; a film run backwards twice counts -1).
A. Own code, no foam file: the two ways of making a pair at a cut, for random places of two voxels v, w and two corners c, c' of their wall. They cancel if the wall lies halfway.
B. The other thread's tables, own test of the signs: film twice, line turned round twice, mirror. Then own count of what four levels may do under those signs."""
import sys, itertools
import numpy as np
rng = np.random.default_rng(7)
def pointer(d):                                                              # spin-half state along the direction d, with a random phase
    d = d / np.linalg.norm(d); t, f = np.arccos(d[2]), np.arctan2(d[1], d[0])
    return np.array([np.cos(t / 2), np.exp(1j * f) * np.sin(t / 2)]) * np.exp(1j * rng.uniform(0, 7))
other = lambda u: np.array([-u[1].conj(), u[0].conj()]); ph = lambda x: x / abs(x); ov = lambda a, b: np.vdot(a, b)
def rest(halfway_miss):
    n = rng.normal(size=3); n /= np.linalg.norm(n); h = rng.uniform(.3, 1.); v, w = np.zeros(3), 2 * h * n
    def corner():
        r = rng.normal(size=3); r -= n * (r @ n); return (h * (1 + halfway_miss)) * n + r / np.linalg.norm(r) * rng.uniform(.2, 1.5)
    c, k = corner(), corner(); a, b, g, e = pointer(c - v), pointer(c - w), pointer(k - v), pointer(k - w)
    ua, ub, ug, uh = a, other(b), other(g), e                                # both steps trade: the middle places carry the other lean
    one = ph(ov(ua, ub)) * ph(ov(ub, other(ug))) * ph(ov(uh, ug)); two = -ph(ov(ua, ug)) * ph(ov(ug, other(ub))) * ph(ov(uh, ub))
    return abs(one + two) / 2, (one * two.conj()).imag
print("A. size of the pair made at a cut, 4,000 random walls")
for miss in (0., .02, .1, .3):
    s = np.array([rest(miss) for _ in range(4000)]); print(f"   wall off halfway by {miss:4.0%}: median {np.median(s[:,0]):.2e}, largest {s[:,0].max():.2e}, mean of its signed part {s[:,1].mean():+.1e} +- {s[:,1].std()/63:.1e}")
print("C. Four levels that run straight, H = k.(tx s), under a film (twice -1) and a line turned round (twice c): which weights are allowed?")
s0, sx, sy, sz = np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]); S = (sx, sy, sz); P = (s0, sx, sy, sz)
run = [np.kron(sx, s) for s in S]; weights = {"tz": np.kron(sz, s0), "ty": np.kron(sy, s0)}
for q in ("tz", "ty"): assert all(abs(weights[q] @ r + r @ weights[q]).max() < 1e-12 for r in run)
found = set()
for i, j in itertools.product(range(4), repeat=2):
    T = np.kron(P[i], P[j])
    if any(abs(T @ r.conj() @ T.conj().T + r).max() > 1e-12 for r in run): continue
    for a, b in itertools.product(range(4), repeat=2):
        X = np.kron(P[a], P[b])
        if any(abs(X @ r.conj() @ X.conj().T - r).max() > 1e-12 for r in run): continue
        ok = [q for q, m in weights.items() if abs(T @ m.conj() @ T.conj().T - m).max() < 1e-12 and abs(X @ m.conj() @ X.conj().T + m).max() < 1e-12]
        found.add((int(round((T @ T.conj())[0, 0].real)), int(round((X @ X.conj())[0, 0].real)), tuple(ok)))
for f in sorted(found): print("   film twice", f[0], "| line turned round twice", f[1], "| weights allowed for one light electron:", ", ".join(f[2]) or "none")
