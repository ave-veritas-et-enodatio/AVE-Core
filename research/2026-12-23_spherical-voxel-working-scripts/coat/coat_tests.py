"""Does a voxel's surface carry the row: tests of the eight lines. Lengths in contact lengths, energies in plain hops unless said.
Usage: coat_tests.py medium | label | lead | more <twice the largest j> <patch in degrees> | touching | through | needs | taper | turned <twice the largest j>"""
import sys, json, itertools, math, numpy as np
from scipy.optimize import minimize, brentq
from scipy.special import lpmv
from store_net import E4, SG, G, TZ, hops, matrix
HAND = np.kron(np.eye(2), np.kron(np.array([[0, 1], [1, 0]]), np.eye(2))).astype(complex); PATCH = np.radians(30)
def ylm(l, m, x):
    a = abs(m); ph = np.arctan2(x[:, 1], x[:, 0]); y = math.sqrt((2 * l + 1) / (4 * math.pi) * math.factorial(l - a) / math.factorial(l + a)) * lpmv(a, l, np.clip(x[:, 2], -1, 1)) * np.exp(1j * a * ph); return y if m >= 0 else (-1) ** a * y.conj()
def names(J2): return [(l, j2, m2) for j2 in range(1, J2 + 1, 2) for l in ((j2 - 1) // 2, (j2 + 1) // 2) for m2 in range(j2, -j2 - 1, -2)]
def waves(J2, x):
    """Two-part patterns on the sphere, at directions x: [direction, part, pattern]."""
    out = np.zeros((len(x), 2, len(names(J2))), complex)
    for i, (l, j2, m2) in enumerate(names(J2)):
        mu, md = (m2 - 1) // 2, (m2 + 1) // 2; q = 2 * l + 1; u, d = (math.sqrt((l + m2 / 2 + .5) / q), math.sqrt((l - m2 / 2 + .5) / q)) if j2 == 2 * l + 1 else (-math.sqrt((l - m2 / 2 + .5) / q), math.sqrt((l + m2 / 2 + .5) / q))
        if abs(mu) <= l: out[:, 0, i] = u * ylm(l, mu, x)
        if abs(md) <= l: out[:, 1, i] = d * ylm(l, md, x)
    return out
def turns(J2): return np.array([float(l + 1) if j2 == 2 * l + 1 else -float(l) for l, j2, m2 in names(J2)])     # level on the sheet, spin tied to motion
def cap(e, a, n=14):
    """Directions within the angle a of e, and weights that add to the cap's share of the sphere times 4 pi."""
    g, w = np.polynomial.legendre.leggauss(n); c = (1 + math.cos(a)) / 2 + g * (1 - math.cos(a)) / 2; w = w * (1 - math.cos(a)) / 2; ph = 2 * np.pi * (np.arange(2 * n) + .5) / (2 * n); t = np.cross(e, [0, 0, 1.] if abs(e[2]) < .9 else [1., 0, 0]); t /= np.linalg.norm(t); b = np.cross(e, t)
    x = np.array([ci * e + math.sqrt(1 - ci * ci) * (math.cos(p) * t + math.sin(p) * b) for ci in c for p in ph]); return x, np.repeat(w, 2 * n) * np.pi / n
def passes(J2, e, a):
    """What a port passes from one voxel to the next: the facing points of the two patches, spin unchanged. A lone point if a is 0. Scaled so that the plain pattern passes 1."""
    x, w = (e[None], np.array([1.])) if a == 0 else cap(e, a); y = x - 2 * (x @ e)[:, None] * e; return np.einsum("i,isa,isb->ab", w, waves(J2, x).conj(), waves(J2, y)) * 4 * np.pi / w.sum()
def medium():
    rng = np.random.default_rng(1); K = turns(1); tp = [passes(1, e, 0) for e in E4]; h = hops(1.); worst = []
    for sg in (1, -1):
        Q = np.kron(np.eye(2), np.diag([1, 1, sg * 1j, sg * 1j])); d = 0
        for k in rng.normal(size=(20, 3)): A = -sum(np.exp(1j * k @ e) * t for e, t in zip(E4, tp)); H = np.block([[4.1 * np.diag(K), A], [A.conj().T, 4.1 * np.diag(K)]]); d = max(d, abs(Q.conj().T @ H @ Q - matrix(h, 4.1, k)[0]).max())
        worst.append(float(d))
    x, w = cap(np.array([0, 0, 1.]), np.pi, 24); o = np.einsum("i,isa,isb->ab", w, waves(9, x).conj(), waves(9, x)); return {"levels of the two patterns": sorted(set(K.tolist())), "differs from the even medium by at most": worst, "patterns orthogonal to": float(abs(o - np.eye(len(o))).max())}
def label():
    J2 = 7; K = np.diag(turns(J2)).astype(complex); ops = [K]
    for e in E4: x, w = cap(e, PATCH); ops.append(np.einsum("i,isa,isb->ab", w, waves(J2, x).conj(), waves(J2, x)))
    n = len(K); I = np.eye(n); Z = np.zeros((n * n, n * n), complex)
    for O in ops: C = np.kron(O, I) - np.kron(I, O.T); Z += C.conj().T @ C
    v = np.linalg.eigvalsh(Z); return {"patterns": n, "things kept by both": int((v < 1e-9).sum()), "the next, squared": float(v[1]), "kept by the motion alone": int(sum((abs(turns(J2) - t) < 1e-9).sum() ** 2 for t in set(turns(J2))))}
def lead():
    mark = {l: float(math.sqrt(sum(abs(sum(ylm(l, m, E4))) ** 2 for m in range(-l, l + 1)))) for l in range(1, 7)}; x, w = cap(np.array([0, 0, 1.]), np.pi, 24); J2 = 9; P = waves(J2, x); X = np.einsum("i,isa,isb->ab", w * x[:, 0] * x[:, 1] * x[:, 2], P.conj(), P); nm = names(J2); tie = {j2: float(max(np.linalg.norm(X[np.ix_([i for i, q in enumerate(nm) if q[1] == 1], [i for i, q in enumerate(nm) if q[1] == j2])], 2) for _ in (0,))) for j2 in (1, 3, 5, 7, 9)}
    Q = passes(J2, E4[0], 0); far = {j2: float(np.linalg.norm(Q[np.ix_([i for i, q in enumerate(nm) if q[1] == 1], [i for i, q in enumerate(nm) if q[1] == j2])], 2)) for j2 in (1, 3, 5, 7, 9)}; return {"mark by degree": mark, "third-degree mark ties j = 1/2 to 2j =": tie, "a point contact ties j = 1/2 to 2j =": far}
def sheet(J2, a): return np.diag(turns(J2)).astype(complex), [passes(J2, e, a) for e in E4]
def net(K, tp, t, ks): ks = np.atleast_2d(ks); A = -t * np.einsum("kp,pab->kab", np.exp(1j * ks @ E4.T), np.array(tp)); n = len(K); H = np.zeros((len(ks), 2 * n, 2 * n), complex); H[:, :n, :n] = H[:, n:, n:] = K; H[:, :n, n:] = A; H[:, n:, :n] = A.conj().swapaxes(1, 2); return H
def more(J2, deg=30):
    """The leftover here is half the distance between the two levels on either side of half full, since round patches shift the middle itself. The balance is where it closes."""
    K, tp = sheet(J2, np.radians(deg)); n = len(K); half = lambda H: (lambda e: (e[..., n] - e[..., n - 1]) / 2)(np.linalg.eigvalsh(H)); f = lambda t: float(half(net(K, tp, t, np.zeros(3)))[0]); ts = np.arange(.005, 8.001, .005 if J2 < 7 else .01); v = half(np.concatenate([net(K, tp, t, np.zeros(3)) for t in ts])); out = {"patterns": n, "largest port strength tried": float(ts[-1])}
    for i in range(1, len(v) - 1):
        if v[i] <= v[i - 1] and v[i] <= v[i + 1] and v[i] < .05:
            a, b = ts[i - 1], ts[i + 1]
            for _ in range(60): c, d = a + .382 * (b - a), a + .618 * (b - a); a, b = (a, d) if f(c) < f(d) else (c, b)
            if f((a + b) / 2) < 1e-9: break
    else: return out | {"least leftover": float(v.min()), "at": float(ts[v.argmin()]), "balance at a hop of": None}
    t0 = float((a + b) / 2); u = np.arange(10) / 10; ks = np.array(list(itertools.product(u, repeat=3))) @ G; zone = lambda t: float(min(half(net(K, tp, t, p)).min() for p in np.array_split(ks, 20))); e = np.linalg.eigvalsh(net(K, tp, t0, np.zeros(3))[0]); mid = (e[n] + e[n - 1]) / 2
    return out | {"balance at a hop of": t0, "left there": f(t0), "levels that meet": int((abs(e - mid) < 1e-6).sum()), "middle moved to": float(mid), "10 per cent weaker": f(.9 * t0), "10 per cent stronger": f(1.1 * t0), "same, least on a grid of the zone": [zone(.9 * t0), zone(1.1 * t0)]}
def coat(n, M, c, w, k, through=True):
    ks = np.atleast_2d(k); M = np.broadcast_to(M, n); hp = matrix(hops(1.), 0, ks); H = np.zeros((len(ks), 8 * n, 8 * n), complex)
    for l in range(n): H[:, 8 * l:8 * l + 8, 8 * l:8 * l + 8] = M[l] * TZ + (hp if through or l == n - 1 else 0)
    for l in range(n - 1): T = (c * hp if through else 0) + w * TZ @ HAND; H[:, 8 * l:8 * l + 8, 8 * l + 8:8 * l + 16] = T; H[:, 8 * l + 8:8 * l + 16, 8 * l:8 * l + 8] = np.conj(np.swapaxes(T, -1, -2))
    return H
def core(n, M, c, w):
    """The same at the middle of the repeat, for the four levels nearest it: two numbers a sheet."""
    M = np.broadcast_to(M, n); H = np.zeros((2 * n, 2 * n)); z = np.diag([1., -1]); y = np.array([[0, 1.], [-1, 0]])
    for l in range(n): H[2 * l:2 * l + 2, 2 * l:2 * l + 2] = (M[l] - 4) * z
    for l in range(n - 1): T = -4 * c * z + w * y; H[2 * l:2 * l + 2, 2 * l + 2:2 * l + 4] = T; H[2 * l + 2:2 * l + 4, 2 * l:2 * l + 2] = T.T
    return H
least = lambda H: float(abs(np.linalg.eigvalsh(H)).min())
def touching(): return {str(n): least(coat(n, 4.2, 0, .5, np.zeros(3), False)[0]) for n in (4, 8, 12, 16)}
def low(f, r0=.5, n=10, best=3):
    u = (np.arange(n) + .5) / n - .5; ks = np.array(list(itertools.product(u, repeat=3))) @ G; sh = np.array(list(itertools.product((-1, 0, 1), repeat=3))) @ G; dist = lambda k: np.sqrt(((np.atleast_2d(k)[:, None] - sh[None]) ** 2).sum(2)).min(1); v = np.concatenate([f(x) for x in np.array_split(ks, 10)]); v[dist(ks) < r0] = 9; far = lambda k: float(f(k[None])[0]) + 10 * max(0, r0 - dist(k)[0]); return min(minimize(far, ks[i], method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-8, maxiter=250)).fun for i in np.argsort(v)[:best])
def through():
    out = {}
    for n in (4, 8, 12, 16): e = np.sort(abs(np.linalg.eigvalsh(coat(n, 4.2, .1, .5, np.zeros(3))[0]))); out[str(n)] = [float(e[0]), float(e[3] - e[0]), float(e[4]), least(core(n, 4.2, .1, .5))]
    out["least anywhere else, 6 sheets"] = low(lambda k: abs(np.linalg.eigvalsh(coat(6, 4.2, .1, .5, k))).min(1)); v = [out[str(n)][0] for n in (4, 8, 12, 16)]; out["factor a sheet"] = [(b / a) ** .25 for a, b in zip(v, v[1:])]; R = 4 / 3 * 5e-28 / 3.8615927e-13; out["sheets to the electron's weight"] = 16 + math.log(R / v[-1]) / math.log(out["factor a sheet"][-1])
    q = .02; out["speed by direction, 12 sheets"] = [float(np.sort(abs(np.linalg.eigvalsh(coat(12, 4.2, .1, .5, q * np.array(d) / np.linalg.norm(d))[0])))[0] / q / (4 / 3)) for d in ([1, 0, 0], [1, 1, 0], [1, 1, 1], [1, 2, 3])]; return out
def needs():
    rows = []
    for c, w, M in itertools.product((0, .05, .1), (.25, .5, 1.), (3.4, 3.7, 4.3, 4.6)): a, b = [least(core(n, M, c, w)) for n in (40, 120)]; rows.append([c, w, M, a, b, abs(M - 4) < 8 * c - 1e-12, bool(a < 1e-12 or b < a / 10), bool(abs(b / a - 1) < 1 / 3)])
    return {"rows": rows, "held exactly when within 8c": all(r[6] == r[5] for r in rows), "others change by less than a third": all(r[7] for r in rows if not r[5])}
def taper():
    out = {}; n = 48; x = np.arange(n) / (n - 1); base = 5.4 / (1 + x * (5.4 / 4 - 1))
    for f in (.98, 1., 1.02):
        e, U = np.linalg.eigh(core(n, f * base, .1, .5)); i = np.argsort(abs(e))[:2]; V = U[:, i]; p = np.linalg.eigvalsh(V.T @ np.diag(np.repeat(np.arange(1, n + 1), 2)) @ V); out[str(f)] = {"leftover": float(abs(e[i]).min()), "next level": float(np.sort(abs(e))[2]), "places of the two hands": p.tolist(), "store passes 4.8 at sheet": float(1 + (n - 1) * (5.4 * f / 4.8 - 1) / (5.4 / 4 - 1))}
    out["by number of sheets"] = {str(m): least(core(m, 5.4 / (1 + np.arange(m) / (m - 1) * .35), .1, .5)) for m in (12, 24, 36, 48, 60, 72, 84, 96)}; return out
def turned(J2):
    """Added after. Where, as the ports are opened, the filled half changes its count under turning the net inside out about a contact. An odd change is one electron passing through the balance."""
    KP = [np.array(n) @ G / 2 for n in itertools.product((0, 1), repeat=3)]; nm = names(J2); s0 = np.kron(np.array([[0, 1.], [1, 0]]), np.diag([(-1.) ** q[0] for q in nm])); out = {}; ts = np.arange(.02, 4.001, .02)
    for a in (10, 20, 30, 40, 54):
        K, tp = sheet(J2, np.radians(a)); n = len(K); signs = []
        for k in KP:
            g = np.exp(2j * k @ E4[0]); P = s0 @ np.diag(np.r_[np.ones(n), np.full(n, g)]); H = net(K, tp, .3, k)[0]; P = P if abs(P @ H - H @ P).max() < 1e-9 else s0 @ np.diag(np.r_[np.ones(n), np.full(n, g.conjugate())]); assert abs(P @ H - H @ P).max() < 1e-9; P = P / np.sqrt((P @ P)[0, 0]); assert np.allclose(P @ P, np.eye(2 * n)) and np.allclose(P, P.conj().T); row = []
            for t in ts: e, U = np.linalg.eigh(net(K, tp, t, k)[0]); V = U[:, :n]; row.append((int(round(np.trace(V.conj().T @ P @ V).real)), float(e[n] - e[n - 1])))
            signs.append(row)
        kinds = []; last = None
        for i, t in enumerate(ts): v = tuple(r[i][0] for r in signs); odd = (sum(n - x for x in v) // 4) % 2; kinds.append((round(float(t), 2), odd, v))
        ch = [kinds[0]] + [y for x, y in zip(kinds, kinds[1:]) if y[2] != x[2]]; out[str(a)] = [[t, "one electron passed" if odd else "even", list(v)] for t, odd, v in ch][:7]
    return out
if __name__ == "__main__": a = sys.argv[1:]; r = globals()[a[0]](*map(int, a[1:])); nm = "_".join(a); json.dump(r, open(nm + ".json", "w"), indent=1); print(nm, json.dumps(r)[:2600])
