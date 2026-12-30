"""After the second reading, 2026-12-30: the way round with few partners, worked again from scratch, and what 2,000 sets with weights of both signs do.
A plain wave: one number at each event of the whole-number grid in space and time. Law: sum over partners n of a(n) [phi(x+n) - phi(x)] = 0, a(n) = a(-n).
1  Whole-number changes of observer B at 0.87 of light's speed that undo themselves (B B = 1, right-handed). 2  The smallest sets of partners, closed under B and under n -> -n,
that allow  sum a(n) n n^T = diag(1,-1,-1,-1), so that long waves run at light's pace in every direction. 3  Is the law kept by B, and how far from the cone at the next step?"""
import itertools, numpy as np
J = np.diag([1, -1, -1, -1]); u = np.array([2, 1, 1, 1])
dot = lambda a, b: a[0]*b[0] - a[1]*b[1] - a[2]*b[2] - a[3]*b[3]
cols = [c for c in itertools.product(range(-3, 4), repeat=4) if dot(c, c) == -1 and dot(u, c) == 0]
B = [np.array([u, a, b, c]).T for a in cols for b in cols if dot(a, b) == 0 for c in cols if dot(a, c) == 0 and dot(b, c) == 0]
inv = [M for M in B if (M @ M == np.eye(4, dtype=int)).all() and round(np.linalg.det(M)) == 1]
print(f'whole-number changes of observer that carry rest to (2,1,1,1): {len(B)}, of them undoing themselves and right-handed: {len(inv)}')
steps = [n for n in itertools.product(range(-2, 3), repeat=4) if any(n) and n > tuple(-x for x in n)]                  # one of each pair n, -n
def orbit(M, n): m = M @ np.array(n); m = tuple(int(x) for x in (m if tuple(m) > tuple(-m) else -m)); return tuple(sorted({n, m}))
best = None
M = inv[0]; orbs = sorted({orbit(M, n) for n in steps if max(map(abs, orbit(M, n)[-1])) <= 2 and max(map(abs, orbit(M, n)[0])) <= 2}, key=lambda o: (len(o), sum(abs(x) for n in o for x in n)))
tri = np.triu_indices(4); vec = lambda o: sum(np.outer(n, n)[tri] for n in map(np.array, o)).astype(float); V = {o: vec(o) for o in orbs}; want = J[tri].astype(float)
print('orbits of partner pairs with no step longer than 2:', len(orbs))
found = None
for size in range(1, 7):                                                                     # that many pairs n, -n
    for r in range(1, size + 1):
        for S in itertools.combinations(orbs[:40], r):
            if sum(map(len, S)) != size: continue
            A = np.array([V[o] for o in S]).T; a, res, rk, _ = np.linalg.lstsq(A, want, rcond=None)
            if np.abs(A @ a - want).max() < 1e-9 and np.abs(a).min() > 1e-9: found = (S, a); break
        if found: break
    if found: break
if found:
    S, a = found; print(f'fewest partners found: {2 * sum(map(len, S))}'); [print('   weight %+.4f for' % w, o) for o, w in zip(S, a)]
    P = [(np.array(n), w) for o, w in zip(S, a) for n in o]; K = lambda p: sum(w * 2 * (1 - np.cos(n @ p)) for n, w in P)
    r = np.random.default_rng(0); worst = 0; back = 0
    for _ in range(2000):
        q = r.normal(size=3); q /= np.linalg.norm(q); k = 1e-2; lo, hi = 0.9 * k, 1.1 * k                             # the beat at which a wave with this direction runs
        f = lambda w: K(np.array([w, *(-k * q)]))
        for _ in range(60): mid = (lo + hi) / 2; lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
        worst = max(worst, abs(lo / k - 1)); p = r.normal(size=4); back = max(back, abs(K(p) - K(M.T @ p)))
    print(f'2,000 directions at k = 0.01: beat over k misses 1 by at most {worst:.1e}; the law before and after that change of observer differs by at most {back:.1e}')
    neg = [w for w in a if w < 0]; print('weights of both signs:', bool(neg) and bool([w for w in a if w > 0]))
    T = sum(np.outer(n, n) for n, _ in P); e, U = np.linalg.eig(T @ J); t = [i for i in range(4) if (U[:, i].conj() @ J @ U[:, i]).real > 1e-9]; x = U[:, t[0]].real; print('the one direction in time that their spread shares with the cone:', np.round(x / x[0], 4), ' = the axis that B keeps' if np.allclose(M @ x, x) or np.allclose(M @ x, -x) else '')
# weights of both signs: does the egg argument still hold?
r = np.random.default_rng(1); n = 2000; miss = 0; missplus = 0
for _ in range(n):
    N = r.integers(-3, 4, (12, 4)).astype(float); w = r.normal(size=12)
    for sign, ww in ((True, np.abs(w)), (False, w)):
        T = (N.T * ww) @ N; e, U = np.linalg.eig(T @ J); ok = any(abs(e[i].imag) < 1e-9 and (U[:, i].conj() @ J @ U[:, i]).real > 1e-9 * (np.abs(U[:, i])**2).sum() for i in range(4))
        if not ok: miss += (not sign); missplus += sign
print(f'{n} random sets of 12: no shared direction in time with weights all plus {missplus}, with weights of both signs {miss} ({100 * miss / n:.0f} percent)')
# is such a rule calm? all beats real for every real wave vector, or do some waves grow without end?
def growth(P, k):
    m = max(abs(n[0]) for n, _ in P); c = np.zeros(2 * m + 1, complex)
    for n, w in P: ph = np.exp(1j * (np.array(n[1:]) @ k)); c[m] += 2 * w; c[m + n[0]] -= w * ph; c[m - n[0]] -= w * np.conj(ph)
    z = np.roots(np.trim_zeros(c[::-1])); z = z[np.abs(z) > 1e-12]; return np.abs(np.log(np.abs(z))).max() if len(z) else 0.0
def calm(P, name):
    r = np.random.default_rng(0); g = np.array([growth(P, r.uniform(-np.pi, np.pi, 3)) for _ in range(4000)]); far = 0.0
    for q in np.arange(.05, 3.2, .05):
        if max(growth(P, q * v / np.linalg.norm(v)) for v in r.normal(size=(150, 3))) > 1e-6: break
        far = q
    print(f'{name}: {100 * np.mean(g > 1e-7):.1f} percent of all waves grow, by up to {g.max():.2f} e-folds a step. Calm for wave numbers up to about {far:.2f}')
if found: calm([(n, w) for o, w in zip(*found) for n in o], 'eight partners')
unit = sorted({orbit(M, n) for n in ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))}); A = np.array([vec(o) for o in unit]).T; a, *_ = np.linalg.lstsq(A, want, rcond=None)
print('one step in time and three in space, with their images:', 2 * sum(map(len, unit)), 'partners, misses the cone by', f'{np.abs(A @ a - want).max():.1e}', [(o, round(float(w), 4)) for o, w in zip(unit, a)])
if np.abs(A @ a - want).max() < 1e-9: calm([(n, w) for o, w in zip(unit, a) for n in o], 'that rule')
