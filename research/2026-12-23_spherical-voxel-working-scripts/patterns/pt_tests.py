"""The higher surface patterns in the full coat: tests of the seven lines. The store (wave speed over radius) is 1.
Usage: pt_tests.py settle <twice the largest j> <patch in degrees> | full <sheets> | one | rule | grow"""
import sys, json, itertools, math, numpy as np
from scipy.linalg import eigh, eigvalsh
from scipy.optimize import minimize
from store_net import E4, G
from coat_tests import names, waves, turns, cap, net
KEEP = {"middle": np.zeros(3), "face": G[0] / 2, "edge": (G[0] + G[1]) / 2}                    # places left alone when the net is turned inside out, one of each kind
def patch(J2, e, a):
    """What a port passes, with enough points on the patch for the finest pattern let in."""
    x, w = cap(e, a, max(14, J2 // 2 + 6)); y = x - 2 * (x @ e)[:, None] * e; return np.einsum("i,isa,isb->ab", w, waves(J2, x).conj(), waves(J2, y), optimize=True) * 4 * np.pi / w.sum()
def patch_kept(J2, e, a):
    """Added after. The same, but the spin keeps its angle to the surface as it passes: it is turned by the least turn that takes the outward direction here into the inward direction there. Then the two hands (spin outward, spin inward) trade places exactly, as on one smooth surface."""
    x, w = cap(e, a, max(14, J2 // 2 + 6)); y = x - 2 * (x @ e)[:, None] * e; dot = lambda v: np.array([[v[:, 2], v[:, 0] - 1j * v[:, 1]], [v[:, 0] + 1j * v[:, 1], -v[:, 2]]]); U = np.eye(2)[:, :, None] + np.einsum("sti,tui->sui", dot(-y), dot(x)); U = U / np.sqrt(abs(np.einsum("sti,sti->i", U.conj(), U)) / 2); return np.einsum("i,isa,tsi,itb->ab", w, waves(J2, x).conj(), U.conj(), waves(J2, y), optimize=True) * 4 * np.pi / w.sum()
def spin_out(J2): x, w = cap(np.array([0, 0, 1.]), np.pi, max(24, J2 + 4)); s = np.array([[x[:, 2], x[:, 0] - 1j * x[:, 1]], [x[:, 0] + 1j * x[:, 1], -x[:, 2]]]); return np.einsum("i,isa,sti,itb->ab", w, waves(J2, x).conj(), s, waves(J2, x), optimize=True)
def halves(J2, tp, k):
    """The net at such a place, split by what turning inside out does: level of the sheet, less strength times these two matrices."""
    s = np.array([(-1.) ** q[0] for q in names(J2)]); g = np.exp(1j * k @ E4[0]); Q = np.einsum("p,pab->ab", np.exp(1j * k @ E4.T), np.array(tp)) * s[None] * g.conjugate(); assert abs(Q - Q.conj().T).max() < 1e-8, abs(Q - Q.conj().T).max(); return (Q + Q.conj().T) / 2
def settle(J2, deg):
    """At each strength: how many of the filled half are odd, at each kind of place. One electron has passed when the total change over the eight places, over four, is odd."""
    K = turns(J2); tp = [patch(J2, e, math.radians(deg)) for e in E4]; n = len(K); Q = {p: halves(J2, tp, k) for p, k in KEEP.items()}; many = {"middle": 1, "face": 4, "edge": 3}
    def odd(p, t): a = eigvalsh(np.diag(K) - t * Q[p]); b = eigvalsh(np.diag(K) + t * Q[p]); e = np.concatenate([a, b]); o = np.argsort(e); return int((o[:n] >= n).sum()), float(e[o[n]] - e[o[n - 1]])
    base = {p: odd(p, 1e-6)[0] for p in KEEP}; ts = np.r_[np.arange(.1, 1.2, .05), np.arange(1.2, 4.01, .1)] if J2 > 15 else np.arange(.05, 4.01, .05); rows = [(float(t), *[odd(p, t)[0] - base[p] for p in KEEP]) for t in ts]; val = lambda r: (sum(many[p] * r[i + 1] for i, p in enumerate(KEEP)) // 4) % 2; out = {"patterns": n, "changes": []}; last = (0., 0, 0, 0)
    for r in rows:
        if r[1:] != last[1:]:
            a, b = last[0], r[0]
            for _ in range(12):
                m = (a + b) / 2; c = tuple(odd(p, m)[0] - base[p] for p in KEEP); a, b = (m, b) if c == last[1:] else (a, m)
            out["changes"].append([(a + b) / 2, list(r[1:]), "one electron" if val(r) else "even"])
        last = r
    return out
def kept(J2, deg):
    """Added after. Balances with the spin kept to the surface: the middle cannot shift, so a balance is a level of one half passing nought. Counted by how many levels of that half have changed sign."""
    K = turns(J2); tp = [patch_kept(J2, e, math.radians(deg)) for e in E4]; n = len(K); out = {"patterns": n}; ts = np.r_[np.arange(.05, 1.5, .05), np.arange(1.5, 4.01, .1)]; many = {"middle": 1, "face": 4, "edge": 3}; Q = {p: halves(J2, tp, k) for p, k in KEEP.items()}; pos = lambda p, t: int((eigvalsh(np.diag(K) - t * Q[p]) > 0).sum()) - n // 2; ch = []; last = None
    for t in np.r_[1e-6, ts]:
        v = tuple(pos(p, t) for p in KEEP)
        if last and v != last[1]:
            a, b = last[0], t
            for _ in range(14): m = (a + b) / 2; c = tuple(pos(p, m) for p in KEEP); a, b = (m, b) if c == last[1] else (a, m)
            ch.append([float((a + b) / 2), list(v), "one electron" if (sum(many[p] * x for p, x in zip(KEEP, v)) // 2) % 2 else "even"])
        last = (t, v)
    out["changes"] = ch; return out
def parts(J2, deg, port=None): return turns(J2), [(port or patch)(J2, e, math.radians(deg)) for e in E4], spin_out(J2)
def coat(pt, n, t, k, c=.1, w=.125, store=1.):
    """n sheets with all these patterns. Order: sheet, voxel kind, pattern. The step along the wave's spin is -i w S up and +i w S down."""
    K, tp, S = pt; m = len(K); store = np.broadcast_to(store, n); A = -t * np.einsum("p,pab->ab", np.exp(1j * E4 @ k), np.array(tp)); hp = np.block([[np.zeros((m, m)), A], [A.conj().T, np.zeros((m, m))]]); D = np.kron(np.eye(2), np.diag(K)); up = np.eye(n, k=1); Z = np.kron(np.eye(2), S)
    return np.kron(np.diag(store), D) + np.kron(np.eye(n) + c * (up + up.T), hp) + np.kron(-1j * w * up + 1j * w * up.T, Z)
def near(H, want=8, vec=False):
    """Levels nearest the half-full mark, measured from the middle of the two on either side of it."""
    N = len(H) // 2; r = eigh(H, subset_by_index=[N - want // 2, N + want // 2 - 1], eigvals_only=not vec, driver="evr"); e = r[0] if vec else r; mid = (e[want // 2 - 1] + e[want // 2]) / 2; return (e - mid, r[1]) if vec else e - mid
def first(J2, deg):
    d = json.load(open("settle_%d_%d.json" % (J2, deg))); one = [c for c in d["changes"] if c[2] == "one electron"]; return one[0][0] if one else None
def full(n):
    pt = parts(9, 54); t = first(9, 54); e = near(coat(pt, n, t, np.zeros(3))); out = {"port strength": t, "leftover": float(abs(e[3:5]).max()), "levels near the middle": e.tolist()}
    if n == 6: q = .05; out["speed by direction"] = [float((lambda v: math.sqrt(max(v[4] ** 2 - out["leftover"] ** 2, 0)) / q)(near(coat(pt, n, t, q * np.array(d) / np.linalg.norm(d))))) for d in ([1, 0, 0], [1, 1, 0], [1, 1, 1], [1, 2, 3])]
    if n == 4: v = near(coat(pt, n, t, np.zeros(3)), 4, True)[1]; m = len(pt[0]); p = (abs(v) ** 2).sum(1).reshape(n, 2, m).sum((0, 1)) / 4; J = np.array([q[1] for q in names(9)]); out["share of the wave by pattern"] = {str(int(j)): float(p[J == j].sum()) for j in sorted(set(J))}
    return out
def one():
    pt = parts(9, 54); t = first(9, 54); f = lambda k: near(coat(pt, 4, t, k), 2)[1]; u = (np.arange(5) + .5) / 5 - .5; fr = [x for x in itertools.product(u, repeat=3) if x[::-1] >= x[::1]]; sh = np.array(list(itertools.product((-1, 0, 1), repeat=3))) @ G; dist = lambda k: float(np.sqrt(((k - sh) ** 2).sum(1)).min()); pts = [np.array(x) @ G for x in fr] + [G[0] / 2, (G[0] + G[1]) / 2]; pts = [k for k in pts if dist(k) > .5]; v = [f(k) for k in pts]; i = np.argsort(v)[:2]; far = lambda k: f(k) + 10 * max(0, .5 - dist(k)); r = [minimize(far, pts[j], method="Nelder-Mead", options=dict(xatol=1e-3, fatol=1e-5, maxiter=45)) for j in i]
    return {"places tried": len(pts), "least on them": float(min(v)), "least after a search": float(min(x.fun for x in r)), "at a distance from the middle": [dist(x.x) for x in r], "face": float(f(G[0] / 2)), "edge": float(f((G[0] + G[1]) / 2))}
def rule():
    rows = []
    for deg in (54, 40):
        pt = parts(9, deg); b = first(9, deg)
        for x, c in ((.75, .1), (.9, .1), (1.15, .1), (1.35, .1), (.9, .03), (1.35, .2)):
            v = [float(near(coat(pt, n, x * b, np.zeros(3), c), 2)[1]) for n in (4, 8)]; rows.append([deg, x, c, *v, bool(1 - 2 * c < 1 / x < 1 + 2 * c), bool(v[1] < v[0] / 3)])
    return {"rows": rows, "held exactly when inside": all(r[5] == r[6] for r in rows)}
def grow():
    n = 20; pt = parts(9, 54); t = first(9, 54); x = np.arange(n) / (n - 1); base = 1.3 / (1 + x * .5); out = {"stores": base.tolist()}
    for f in (.9, 1., 1.1): e, v = near(coat(pt, n, t, np.zeros(3), store=f * base), 8, True); V = v[:, 2:6]; p = np.linalg.eigvalsh(V.conj().T @ (np.repeat(np.arange(1, n + 1), 2 * len(pt[0]))[:, None] * V)); out[str(f)] = {"leftover": float(e[4]), "next level": float(e[6]), "places of the hands": p.tolist()}
    return out
def first_kept(J2, deg): return [c for c in json.load(open("kept_%d_%d.json" % (J2, deg)))["changes"] if c[2] == "one electron"][0][0]
def coats(J2, deg):
    """Added after. The full coat with the spin kept to the surface at the ports: leftover by number of sheets, next level, speeds."""
    pt = parts(J2, deg, patch_kept); t = first_kept(J2, deg); ns = (4, 6, 8, 10, 12) if J2 < 12 else (4, 6, 8); ev = {n: near(coat(pt, n, t, np.zeros(3))) for n in ns}; left = [float(ev[n][4]) for n in ns]; out = {"port strength": t, "sheets": list(ns), "leftover": left, "next level": [float(ev[n][6]) for n in ns], "factor a sheet": [(b / a) ** .5 for a, b in zip(left, left[1:])]}
    n, q = 8, .02; out["speed by direction, 8 sheets"] = [float(math.sqrt(near(coat(pt, n, t, q * np.array(d) / np.linalg.norm(d)))[4] ** 2 - left[2] ** 2) / q) for d in ([1, 0, 0], [1, 1, 0], [1, 1, 1], [1, 2, 3])]
    v = near(coat(pt, 4, t, np.zeros(3)), 4, True)[1]; m = len(pt[0]); p = (abs(v) ** 2).sum(1).reshape(4, 2, m).sum((0, 1)) / 4; J = np.array([q_[1] for q_ in names(J2)]); out["share of the wave by pattern"] = {str(int(j)): float(p[J == j].sum()) for j in sorted(set(J))}; return out
def rule_kept():
    pt = parts(9, 54, patch_kept); b = first_kept(9, 54); rows = []
    for x, c in ((.6, .1), (.75, .1), (.9, .1), (1.15, .1), (1.35, .1), (1.6, .1), (.9, .03), (1.15, .03), (1.35, .2), (1.6, .2), (.75, .2), (.6, .2)): v = [float(near(coat(pt, n, x * b, np.zeros(3), c), 2)[1]) for n in (6, 12)]; rows.append([x, c, *v, bool(1 - 2 * c < 1 / x < 1 + 2 * c), bool(v[1] < v[0] / 5)])
    return {"rows": rows, "held exactly when inside": all(r[4] == r[5] for r in rows)}
def one_kept(part, of):
    pt = parts(9, 54, patch_kept); t = first_kept(9, 54); f = lambda k: near(coat(pt, 4, t, k), 2)[1]; u = (np.arange(6) + .5) / 6 - .5; fr = [x for x in itertools.product(u, repeat=3) if x[0] > 0][part::of]; sh = np.array(list(itertools.product((-1, 0, 1), repeat=3))) @ G; dist = lambda k: float(np.sqrt(((k - sh) ** 2).sum(1)).min()); pts = [k for k in [np.array(x) @ G for x in fr] + [G[0] / 2, (G[0] + G[1]) / 2] if dist(k) > .5]; v = [f(k) for k in pts]; far = lambda k: f(k) + 10 * max(0, .5 - dist(k)); r = minimize(far, pts[int(np.argmin(v))], method="Nelder-Mead", options=dict(xatol=1e-3, fatol=1e-5, maxiter=60)); return {"places tried": len(pts), "least on them": float(min(v)), "least after a search": float(r.fun), "at a distance from the middle": dist(r.x), "at half a unit from the middle": float(f(np.array([.5, 0, 0])))}
def grow_kept(J2=9):
    n = 20; pt = parts(J2, 54, patch_kept); t = first_kept(J2, 54); x = np.arange(n) / (n - 1); base = 1.3 / (1 + x * .5); out = {"stores": base.tolist()}
    for f in (.9, 1., 1.1): e, v = near(coat(pt, n, t, np.zeros(3), store=f * base), 8, True); V = v[:, 2:6]; p = np.linalg.eigvalsh(V.conj().T @ (np.repeat(np.arange(1, n + 1), 2 * len(pt[0]))[:, None] * V)); out[str(f)] = {"leftover": float(e[4]), "next level": float(e[6]), "places of the hands": p.tolist()}
    return out
def edge_kept(i):
    """Added after. Four settings near the rim of the window, with longer coats."""
    x, c = ((1.6, .2), (.75, .2), (.9, .03), (.6, .2))[i]; pt = parts(9, 54, patch_kept); b = first_kept(9, 54); v = [float(near(coat(pt, n, x * b, np.zeros(3), c), 2)[1]) for n in (12, 18, 24)]; return {"share": x, "leak": c, "leftover, 12, 18, 24 sheets": v, "inside": bool(1 - 2 * c < 1 / x < 1 + 2 * c)}
def swap(J2=9):
    """Added after. The mirror joined with a swap of filled and empty, for every pattern: does it turn the coat into itself, and so keep light without a hand? And the shift of the middle."""
    x, w = cap(np.array([0, 0, 1.]), np.pi, 24); F = waves(J2, x); isy = np.array([[0, 1.], [-1, 0]]); T = np.einsum("i,isa,st,itb->ab", w, F.conj(), isy, F.conj()); S = spin_out(J2); s = np.diag([(-1.) ** q[0] for q in names(J2)]); X = np.kron(np.array([[0, 1.], [1, 0]]), s @ S @ T); rng = np.random.default_rng(4); out = {}
    for nm, port in (("spin unchanged", patch), ("spin kept to the surface", patch_kept)):
        pt = parts(J2, 54, port); d = 0
        for _ in range(4): k = rng.normal(size=3); H = coat(pt, 3, .4, k, store=rng.uniform(.8, 1.2, 3)); U = np.kron(np.eye(3), X); d = max(d, abs(U @ H.conj() @ U.conj().T + H).max())
        e = eigvalsh(coat(pt, 1, .36, np.zeros(3))); n = len(e) // 2; out[nm] = {"off by": float(d), "middle at a strength of 0.36": float(e[n] + e[n - 1]) / 2}
    return out
def shift(J2):
    """Added after. With the spin unchanged: how fast the two levels part as the strength passes the balance, and how fast their middle moves, per share of strength, by width."""
    out = {}
    for deg in (40, 44, 48, 52, 54):
        K = turns(J2); tp = [patch(J2, e, math.radians(deg)) for e in E4]; n = len(K); Q = halves(J2, tp, np.zeros(3))
        def lev(t): e = np.r_[eigvalsh(np.diag(K) - t * Q), eigvalsh(np.diag(K) + t * Q)]; o = np.argsort(e); return int((o[:n] >= n).sum()), (e[o[n]] - e[o[n - 1]]) / 2, (e[o[n]] + e[o[n - 1]]) / 2
        b0 = lev(1e-6)[0]; a, b = 0., next(t for t in np.arange(.1, 4, .05) if lev(t)[0] != b0)
        for _ in range(18): m = (a + b) / 2; a, b = (m, b) if lev(m)[0] == b0 else (a, m)
        t = (a + b) / 2; lo, hi = lev(.98 * t), lev(1.02 * t); out[str(deg)] = {"balance": t, "parting": (lo[1] + hi[1]) / .04, "shift": (hi[2] - lo[2]) / .04, "shift over parting": abs(hi[2] - lo[2]) / (lo[1] + hi[1])}
    return out
if __name__ == "__main__": a = sys.argv[1:]; r = globals()[a[0]](*map(int, a[1:])); nm = "_".join(a); json.dump(r, open(nm + ".json", "w"), indent=1); print(nm, json.dumps(r)[:1800])
