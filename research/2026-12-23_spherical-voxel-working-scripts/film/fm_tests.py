"""The matched surface: tests of the nine lines. Lengths in the formula's own units inside, in voxel radii (half the cube root of the space per voxel) in every output; levels in surface speed over voxel radius.
Usage: fm_tests.py level|zone|light|field|push|magnet <net> <share inside, or 0 for no bend> <grid> [more]"""
import warnings; warnings.filterwarnings("ignore")
import sys, json, math, itertools, numpy as np, scipy.sparse as sp, scipy.linalg as la
from scipy.sparse.linalg import eigsh, splu
from scipy.optimize import minimize, brentq
from skimage.measure import marching_cubes
from nk_tests import Surface, plain
SG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex); PI = math.pi
def gyr(x): s, c = np.sin(x), np.cos(x); return s[:, 0] * c[:, 1] + s[:, 1] * c[:, 2] + s[:, 2] * c[:, 0]
def iwp(x): c, d = np.cos(x), np.cos(2 * x); return 2 * (c[:, 0] * c[:, 1] + c[:, 1] * c[:, 2] + c[:, 2] * c[:, 0]) - d.sum(1)
FCC = PI * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0.]]); BCC = PI * np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1.]])
NETS = dict(four=(lambda x: plain(x + PI / 4)[0], FCC, 2), three=(gyr, BCC, 4), eight=(iwp, BCC, 1))
class Film:
    def __init__(s, net, share, n):
        F, s.A, vox = NETS[net]; s.V = abs(np.linalg.det(s.A)); s.R = .5 * (s.V / vox) ** (1 / 3); s.B = 2 * PI * np.linalg.inv(s.A).T; u = (np.array(list(itertools.product(range(64), repeat=3))) + .5) / 64; f = np.sort(F(u @ s.A)); free = share == 0; c = float(np.quantile(f, 1 - (.5 if free else share))) if not (net != "eight" and (free or share == .5)) else 0.
        g = np.arange(n + 1) / n; q = np.array(list(itertools.product(g, repeat=3))); v, t, _, _ = marching_cubes(F(q @ s.A).reshape(n + 1, n + 1, n + 1), c); v = v / n; key = np.round((v % 1.) * 1e5).astype(int) % 100000; _, first, inv = np.unique(key, axis=0, return_index=True, return_inverse=True); inv = inv.ravel(); s.x = (v[first] % 1.); off = np.round(v - s.x[inv]).astype(int); s.x = s.x @ s.A; s.T = inv[t]; s.S = off[t]; ok = (s.T[:, 0] != s.T[:, 1]) & (s.T[:, 1] != s.T[:, 2]) & (s.T[:, 2] != s.T[:, 0]); s.T, s.S = s.T[ok], s.S[ok]
        X = s.X(); m = X.mean(1); nt = np.cross(X[:, 1] - X[:, 0], X[:, 2] - X[:, 0]); e = 1e-3; d = F(m + e * nt / np.linalg.norm(nt, axis=1)[:, None]) - F(m)
        if d.sum() > 0: s.T, s.S = s.T[:, [0, 2, 1]], s.S[:, [0, 2, 1]]
        s.share = share if not free else float((f > c).mean()); s.H0 = 0.
        for it in range(40): s.flip(); s.even(); s.newton(free)
        for it in range(4): r = s.newton(free)
        s.left = r; X = s.X(); s.f = Surface(s.normals(), s.T, X, None, None); s.area = s.f.A.sum()
    def X(s): return s.x[s.T] + s.S @ s.A
    def normals(s): X = s.X(); nt = np.cross(X[:, 1] - X[:, 0], X[:, 2] - X[:, 0]); N = np.zeros_like(s.x); [np.add.at(N, s.T[:, a], nt) for a in range(3)]; return N / np.linalg.norm(N, axis=1)[:, None]
    def flip(s):
        """Swaps an edge for the other diagonal wherever that makes the covering better shaped."""
        for _ in range(8):
            X = s.X(); nT = len(s.T); keys = {}; co = np.empty((nT, 3))
            for a in range(3): i, j = (a + 1) % 3, (a + 2) % 3; p, q = X[:, i] - X[:, a], X[:, j] - X[:, a]; co[:, a] = np.einsum("ij,ij->i", p, q) / np.linalg.norm(np.cross(p, q), axis=1)
            T, S = s.T.tolist(), s.S.tolist()
            for t in range(nT):
                for a in range(3): i, j = (a + 1) % 3, (a + 2) % 3; vi, vj = T[t][i], T[t][j]; d = tuple(S[t][j][l] - S[t][i][l] for l in range(3)); w = (vi, vj, d) if (vi, d) < (vj, tuple(-x for x in d)) else (vj, vi, tuple(-x for x in d)); keys.setdefault(w, []).append((t, a))
            used = np.zeros(nT, bool); done = 0; assert all(len(v) == 2 for v in keys.values()), "covering not closed"
            for v in keys.values():
                (t, a), (u, b) = v
                if co[t, a] + co[u, b] < -1e-6 and not used[t] and not used[u]:
                    i, j = (a + 1) % 3, (a + 2) % 3; p = [k for k in range(3) if k != b and s.T[u, k] == s.T[t, i] and np.array_equal(s.S[u, (3 - b - k)] - s.S[u, k], s.S[t, j] - s.S[t, i])]
                    if not p: continue
                    sh = s.S[t, i] - s.S[u, p[0]]; vt, st = s.T[t].copy(), s.S[t].copy(); vd, sd = s.T[u, b], s.S[u, b] + sh
                    if vd == vt[a]: continue
                    s.T[t] = [vt[a], vt[i], vd]; s.S[t] = [st[a], st[i], sd]; s.T[u] = [vt[a], vd, vt[j]]; s.S[u] = [st[a], sd, st[j]]; used[t] = used[u] = True; done += 1
            if not done: break
    def even(s):
        X = s.X(); a = np.zeros_like(s.x); c = np.zeros(len(s.x)); N = s.normals(); ar = np.linalg.norm(np.cross(X[:, 1] - X[:, 0], X[:, 2] - X[:, 0]), axis=1)
        for i in range(3): np.add.at(a, s.T[:, i], ar[:, None] * (X.mean(1) - X[:, i])); np.add.at(c, s.T[:, i], ar)
        d = a / c[:, None]; d -= np.einsum("ij,ij->i", d, N)[:, None] * N; s.move(.7 * d)
    def move(s, d):
        X = s.X(); D = d[s.T]; nt = lambda t: np.cross((X + t * D)[:, 1] - (X + t * D)[:, 0], (X + t * D)[:, 2] - (X + t * D)[:, 0]) / 2; s.share += float(np.einsum("ij,ij->", D.mean(1), (nt(0) + 4 * nt(.5) + nt(1)) / 6)) / s.V; s.x = s.x + d
    def newton(s, free):
        if not hasattr(s, "want"): s.want = s.share
        N = s.normals(); f = Surface(N, s.T, s.X(), None, None); n = len(s.x); r = 2 * f.H - 2 * s.H0 * f.mass; H = f.H / f.mass; I, J, V = [np.arange(n)], [np.arange(n)], [-(4 * H * H * f.mass - 2 * f.bend)]
        for a in range(3): i, j = (a + 1) % 3, (a + 2) % 3; ti, tj = f.T[:, i], f.T[:, j]; w = f.cot[:, a] / 2; I += [ti, tj, ti, tj]; J += [ti, tj, tj, ti]; V += [w, w, -w, -w]
        L = sp.csc_matrix((np.concatenate(V), (np.concatenate(I), np.concatenate(J))), (n, n)); C = (N * f.mass[:, None]) if free else np.c_[N * f.mass[:, None], f.mass]; K = sp.bmat([[L, sp.csc_matrix(C)], [sp.csc_matrix(C.T), None]], format="csc"); b = np.r_[-r, np.zeros(3), [] if free else [(s.want - s.share) * s.V]]; z = splu(K).solve(b); u = z[:n]; top = abs(u).max(); u = u * min(1, .15 / max(top, 1e-12)); s.move(u[:, None] * N)
        if not free: s.H0 -= z[-1] / 2
        return float(top)
    def loc(s): p = np.zeros((len(s.x), 3)); return s.x
    def flat(s, k):
        """The plain (scalar) stiffness for waves with phase k across the repeat, as fields that carry the phase at each point's own place."""
        f = s.f; I, J, V = [], [], []
        for a in range(3): i, j = (a + 1) % 3, (a + 2) % 3; ti, tj = f.T[:, i], f.T[:, j]; r = np.exp(1j * (s.S[:, j] - s.S[:, i]) @ s.A @ k); w = f.cot[:, a] / 2; I += [ti, tj, ti, tj]; J += [ti, tj, tj, ti]; V += [w + 0j, w + 0j, -w * r, -w * r.conj()]
        return sp.csc_matrix((np.concatenate(V), (np.concatenate(I), np.concatenate(J))), (len(s.x), len(s.x)))
    def waves(s, k, want):
        """Waves with spin outward and with spin inward, their squared levels, and the rate between them. Values are spins at each point, phase carried."""
        k = np.asarray(k, float); f = s.f; q = np.sqrt(f.mass)[:, None]; at = np.exp(1j * s.x @ k)[:, None]; out = []
        for sign in (1, -1):
            L = f.squared(sign * k); e, u = eigsh(L, want, sigma=-.02, v0=np.ones(f.n) + 0j, tol=1e-10); o = np.argsort(e); e, u = e[o], u[:, o] / q
            if sign < 0: u = u.conj()
            ch = f.chi if sign > 0 else np.c_[-f.chi[:, 1].conj(), f.chi[:, 0].conj()]; out.append((e, (u * at)[:, None, :] * ch[:, :, None]))
        (e, U), (g, W) = out; ph = np.exp(1j * (s.S @ s.A) @ k); kp = np.zeros((len(f.T), 2, want), complex); av = np.zeros_like(kp)
        for a in range(3): c = ph[:, a][:, None, None]; kp += np.einsum("ti,iab,tbw->taw", np.cross(f.nt, f.g[a]), -1j * SG, U[f.T[:, a]] * c); av += W[f.T[:, a]] * c / 3
        return e, U, g, W, np.einsum("taw,tax,t->wx", av.conj(), kp, f.A)
def cut(e, want):
    """The largest number of waves up to want that does not split a set of equal levels."""
    d = np.diff(np.sqrt(np.clip(e, 0, None))); return int(max(i + 1 for i in range(want // 2, len(d)) if d[i] > .3 * d[want // 2:].max()))
def head(s, net, n): return {"net": net, "grid": n, "points": len(s.x), "share inside": s.share, "bend": s.H0 * s.R, "area over space, times radius": s.area / s.V * s.R, "whole bend over 2 pi": float(s.f.bend.sum() / 2 / PI), "last step of the search": s.left}
def level(net, share, n):
    s = Film(net, float(share), n); e = s.f.levels(np.zeros(3), 6); g = s.waves(np.zeros(3), 6); return dict(head(s, net, n), levels=(np.sqrt(np.clip(e, 0, None)) * s.R).tolist(), rate=(la.svdvals(g[4][:4, :4]) * s.R).tolist(), speeds=[float(math.sqrt(abs(s.f.levels(.1 / s.R * np.array(d) / np.linalg.norm(d), 2)[0] - e[0])) * s.R / .1) for d in ([1, 0, 0], [1, 1, 0], [1, 1, 1], [1, 2, 3])])
def zone(net, share, n, m=6):
    """The lowest level anywhere in the repeat further than 0.4 from the middle."""
    s = Film(net, float(share), n); sh = np.array(list(itertools.product((-2, -1, 0, 1, 2), repeat=3))) @ s.B; dist = lambda k: float(np.sqrt(((k - sh) ** 2).sum(1)).min()) * s.R; pts = [np.array(v) @ s.B for v in itertools.product((np.arange(m)) / m - .5, repeat=3)]; seen, keep = set(), []
    for k in pts:
        a = tuple(np.round((np.linalg.solve(s.B.T, k)) % 1, 6) % 1); b = tuple(np.round(-np.array(a) % 1, 6) % 1)
        if a in seen or b in seen: continue
        seen.add(a); keep.append(k)
    keep = [k for k in keep if dist(k) > .4]; f = lambda k: math.sqrt(max(0, s.f.levels(k, 2)[0])) * s.R; v = np.array([f(k) for k in keep]); o = np.argsort(v)[:3]; best = []
    for i in o: r = minimize(lambda k: f(k) + 10 * max(0, .4 - dist(k)), keep[i], method="Nelder-Mead", options=dict(maxiter=50, xatol=1e-3, fatol=1e-4, initial_simplex=keep[i] + np.r_[np.zeros((1, 3)), .15 / s.R * np.eye(3)])); best.append([float(r.fun), dist(r.x), (np.linalg.solve(s.B.T, r.x)).round(3).tolist()])
    return dict(head(s, net, n), places=len(keep), **{"least on them": np.sort(v)[:6].tolist(), "after a search": best})
def currents(s, k, near):
    """Currents on the surface that pile up no charge: smooth pushes with their piling-up part taken away. One value for each triangle."""
    f = s.f; X = s.X(); xc = X.mean(1); g = np.array(list(itertools.product((-3, -2, -1, 0, 1, 2, 3), repeat=3))) @ s.B; g = g[np.argsort((g ** 2).sum(1), kind="stable")][:near]; t = np.concatenate([np.exp(1j * xc @ (k + q))[:, None, None] * (np.eye(3) - f.nt[:, :, None] * f.nt[:, None, :]) for q in g], 2); ph = np.exp(1j * (s.S @ s.A) @ k); b = np.zeros((len(s.x), t.shape[2]), complex)
    for a in range(3): np.add.at(b, f.T[:, a], ph[:, a].conj()[:, None] * np.einsum("ti,tiw,t->tw", f.g[a], t, f.A))
    phi = splu(s.flat(k)).solve(b)
    for a in range(3): t = t - f.g[a][:, :, None] * (ph[:, a][:, None] * phi[f.T[:, a]])[:, None, :]
    M = np.einsum("tiw,tix,t->wx", t.conj(), t, f.A); e, v = la.eigh(M); v = v[:, e > 1e-4 * e.max()] / np.sqrt(e[e > 1e-4 * e.max()]); return np.einsum("tiw,wx->tix", t, v), xc
def light(net, share, n, near=27):
    s = Film(net, float(share), n); out = []; f = s.f; pred = math.sqrt(1.5 * s.V / s.area / s.R); far = 7
    for d in ([1, 0, 0], [1, 1, 0], [1, 1, 1]):
        k = .1 / s.R * np.array(d) / np.linalg.norm(d); J, xc = currents(s, k, near); nr = 14; q = np.array(list(itertools.product(range(-nr, nr + 1), repeat=3))) @ s.B + k; l = np.linalg.norm(q, axis=1); rim = nr * 2 * PI / np.linalg.norm(s.A, axis=1).max(); res = []; E = 0; prev = 0
        for cap in (rim / 2, rim):
            Q = q[(l < cap) & (l >= prev)]
            for z in np.array_split(Q, max(1, len(Q) // 400)): P = np.exp(-1j * z @ xc.T) * f.A; h = np.einsum("gt,tiw->giw", P, J); E = E + np.einsum("giw,gix,g->wx", h.conj(), h, 1 / (z ** 2).sum(1)) / s.V
            prev = cap; res.append(E.copy())
        last = 2 * res[1] - res[0]; w = np.sort(1 / np.sqrt(np.clip(la.eigvalsh(last), 1e-12, None))); w1 = np.sort(1 / np.sqrt(np.clip(la.eigvalsh(res[1]), 1e-12, None))); out.append({"direction": d, "rates": (w[:4] * math.sqrt(s.R)).tolist(), "rates before the tail is added": (w1[:4] * math.sqrt(s.R)).tolist(), "speeds over the formula": (w[:2] * math.sqrt(s.R) / .1 / pred).tolist(), "currents": J.shape[2]})
    return dict(head(s, net, n), **{"speed by the formula": pred, "waves": out})
def field(net, share, n):
    """Light held on the surface (the scalar waves' speed and the next rate) and the static field of a charge spread evenly."""
    s = Film(net, float(share), n); f = s.f; q = sp.diags(1 / np.sqrt(f.mass)); out = []
    for d in ([1, 0, 0], [1, 1, 0], [1, 1, 1]):
        d = np.array(d) / np.linalg.norm(d); k = .1 / s.R * d; e = np.sort(eigsh((q @ s.flat(k) @ q).tocsc(), 3, sigma=-1e-3, return_eigenvectors=False)); row = {"direction": d.tolist(), "speed of the free wave": float(math.sqrt(e[0]) * s.R / .1), "next rate": float(math.sqrt(e[1]) * s.R)}
        for kr in (.05, .1, .2, .4): k = kr / s.R * d; r = np.exp(1j * s.x @ k); ph = splu(s.flat(k)).solve(f.mass * r); row["field times square, over two thirds, at %s" % kr] = float((r.conj() * f.mass * ph).sum().real / s.area * (kr / s.R) ** 2 * 2 / 3)
        out.append(row)
    return dict(head(s, net, n), directions=out)
def push(net, share, n, m, want=60, part=0, of=1):
    """The level added by the charge's own field through exchange with the half-full sea, per unit of strength, on the wave whose spin points the same way everywhere. m^3 places, set off from the middle."""
    s = Film(net, float(share), n); f = s.f; tot = []; u = (np.arange(m) + .5) / m - .5; ks = [np.array(v) @ s.B for v in itertools.product(u, repeat=3) if v[2] > 0][part::of]
    for k in ks:
        e, U, g, W, M = s.waves(k, want + 8); c = min(cut(e, want), cut(g, want)) if cut(e, want) == cut(g, want) else want; a, _, b = la.svd(M[:c, :c]); Q = a @ b; lu = splu(s.flat(k)); row = 0
        for sp_ in (0, 1): r, h = U[:, sp_, :c], W[:, sp_, :c]; z = lu.solve(f.mass[:, None] * (r @ Q.conj().T)); row += np.einsum("iw,i,iw->", h, f.mass, z.conj()).real
        # <c|S|c> = 1/2 (term + its conjugate), averaged over the two spins; c is 1 over the root of the area
        tot.append(row / 2 / s.area)
    return dict(head(s, net, n), places=len(ks), waves=want, **{"level added per unit of strength": float(np.mean(tot)), "by place": tot})
def magnet(net, share, n, want=80):
    s = Film(net, float(share), n); f = s.f; e, U, g, W, M = s.waves(np.zeros(3), want); D = np.block([[np.zeros_like(M), M.conj().T], [M, np.zeros_like(M)]]); E, Y = la.eigh(D); psi = np.concatenate([U, W], 2) @ Y; con = np.zeros((f.n, 2, 2), complex); con[:, 0, 0] = con[:, 1, 1] = 1 / math.sqrt(s.area); low = np.argsort(abs(E))[:4]; own = [i for i in low if np.sign(E[i]) == (1 if s.H0 >= 0 else -1)]; rest = [i for i in range(len(E)) if i not in own]; H = float(E[own].mean())
    v = [np.einsum("tab,tbc->tac", np.einsum("ti,iab->tab", np.cross(f.D, np.eye(3)[j]), SG), con) for j in range(3)]; amp = [np.einsum("taw,tac,t->wc", psi[:, :, rest].conj(), x, f.mass) for x in v]; G = 1 / (H - E[rest]); A = np.array([[(amp[i].conj().T * G) @ amp[j] for j in range(3)] for i in range(3)]); sym = np.mean([np.trace(A[i, i]).real / 2 for i in range(3)]); anti = np.mean([np.trace((A[i, j] - A[j, i]) @ SG[l]).imag / 4 for i, j, l in ((0, 1, 2), (1, 2, 0), (2, 0, 1))]); top = f.levels(.1 / s.R * np.array([1, 0, 0]), 2)[0] - e[0]; top = math.sqrt(top) * s.R / .1
    return dict(head(s, net, n), level=H * s.R, **{"top speed": top, "inertia over level by top speed squared": float((2 / 3) ** 2 / (2 * H) / sym), "g": float(2 * anti / sym)})
if __name__ == "__main__":
    a = sys.argv[1:]; r = globals()[a[0]](*[(float(x) if "." in x else int(x)) if x.lstrip("-")[0].isdigit() else x for x in a[1:]]); json.dump(r, open("_".join(a) + ".json", "w"), indent=1); print("_".join(a), json.dumps({k: v for k, v in r.items() if k != "by place"})[:1800])
