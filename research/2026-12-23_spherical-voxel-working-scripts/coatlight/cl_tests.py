"""Light with the coat in place: tests of the seven lines. Lengths in contact lengths, energies in plain hops unless said.
Usage: cl_tests.py count | step | others | sea <points a side> | hand <points a side> <alike|twoway|oneway> | push <sheets> <points a side>
Added after: exact | tie <sheets> <points a side> | long <points a side>"""
import sys, json, itertools, math, numpy as np
from scipy.linalg import eigh
from store_net import E4, G, RT3, TZ, VOL, hops, matrix, crowded
AL, LAM, D0 = 1 / 137.035999, 3.8615927e-13, 5e-28
HAND = np.kron(np.eye(2), np.kron(np.array([[0, 1], [1, 0]]), np.eye(2))).astype(complex)
DIRS = {"cube axis": [1, 0, 0], "diagonal": [1, 1, 0], "port": [1, 1, 1], "other": [1, 2, 3]}
SHEETS = dict(alike=[4.2] * 6, twoway=[5., 4.4, 4., 4., 4.4, 5.], oneway=[5., 4.8, 4.6, 4.4, 4.2, 4.])
RING = []                                                                                       # the six-rings of the net, each leaving out one port
for o in range(4):
    a, b, c = [i for i in range(4) if i != o]; x = np.zeros(3); r = []
    for m, sg in ((a, 1), (b, -1), (c, 1), (a, -1), (b, 1), (c, -1)): r.append((m, sg, x + sg * E4[m] / 2)); x = x + sg * E4[m]
    assert np.linalg.norm(x) < 1e-12; RING.append(r)
def network(n, C, kap, D, tie, q, J=None, Jb=0.):
    """Stiffness and stores of light on n sheets at wavenumber q. Numbers: 4 contacts a sheet, then 2 steps (at A, at B) between neighboring sheets. Voxel A sits at nought, B at the end of each contact."""
    nv = 4 * n + 2 * (n - 1); rows, stiff = [], []; mid = lambda p: np.exp(1j * q @ E4[p] / 2)
    for l in range(n):
        for r in RING:
            v = np.zeros(nv, complex)
            for m, sg, at in r: v[4 * l + m] += sg * np.exp(1j * q @ at)
            rows.append(v); stiff.append(kap[l])
    for l in range(n - 1):
        for p in range(4): v = np.zeros(nv, complex); v[4 * l + p] = mid(p); v[4 * l + 4 + p] = -mid(p); v[4 * n + 2 * l] = -1; v[4 * n + 2 * l + 1] = np.exp(1j * q @ E4[p]); rows.append(v); stiff.append(tie[l])
    R = np.array(rows); K = R.conj().T @ (np.array(stiff)[:, None] * R); S = np.concatenate([np.repeat(C, 4), np.repeat(D, 2)]) if n > 1 else np.repeat(C, 4)
    if J is not None: K = K + np.diag(np.concatenate([np.repeat(J, 4), np.zeros(2 * (n - 1))]))
    return K + Jb * np.diag(np.concatenate([np.zeros(4 * n), np.ones(2 * (n - 1))])), S
def rates(K, S): t = 1 / np.sqrt(S); return np.sort(np.linalg.eigvalsh(t[:, None] * K * t))
def sorts(f, q=1e-3):
    """How many levels stay at nought by the free choice of angles, how many are free waves (their rate squared falls as the wavenumber squared) and the lowest of the rest."""
    a, b = [f(x * np.array([1, 2, 3]) / 14 ** .5) for x in (q, 2 * q)]; still = int((abs(a) < 1e-10).sum()); w = a[still:]; free = int((abs(b[still:] / w - 4) < .05).sum()); return dict(still=still, free=free, lowest_other=float(math.sqrt(w[free])) if free < len(w) else None, biggest_still=float(abs(a[:still]).max()))
def count():
    rng = np.random.default_rng(5); out = {"tied": {}, "untied": {}}; c0 = {d: math.sqrt(rates(*network(1, [1.], [1.], [], [], 1e-3 * np.array(v) / np.linalg.norm(v)))[2]) / 1e-3 for d, v in DIRS.items()}; out["even net's speed"] = c0; worst = [0., 0.]
    for n in (2, 4, 8):
        t, u = [], []
        for _ in range(12):
            C, kap, D, tie = rng.uniform(.3, 3, n), rng.uniform(.3, 3, n), rng.uniform(.3, 3, n - 1), rng.uniform(.3, 3, n - 1); t.append(sorts(lambda q: rates(*network(n, C, kap, D, tie, q)))); u.append(sorts(lambda q: rates(*network(n, C, kap, D, 0 * tie, q))))
            for d, v in DIRS.items():
                q = 1e-3 * np.array(v) / np.linalg.norm(v); w = rates(*network(n, C, kap, D, tie, q))[2 * n:2 * n + 2]; worst[0] = max(worst[0], *abs(np.sqrt(w) / 1e-3 / (c0[d] * math.sqrt(kap.sum() / C.sum())) - 1))
                L = np.zeros((2 * n, 2 * n), complex); s = np.exp(1j * E4 @ q).sum()
                for l in range(n): L[2 * l:2 * l + 2, 2 * l:2 * l + 2] = C[l] * np.array([[4, -s], [-s.conjugate(), 4]])
                for l in range(n - 1): L[2 * l:2 * l + 4, 2 * l:2 * l + 4] += D[l] * np.kron([[1, -1], [-1, 1]], np.eye(2))
                U = np.linalg.inv(L); g = abs(U).ravel(); worst[1] = max(worst[1], g.max() / g.min() - 1); out["far field over the even net's"] = float(g.mean() * C.sum() / (np.abs(np.linalg.inv(np.array([[4, -s], [-s.conjugate(), 4]])))).mean())
        out["tied"][n] = dict(free=sorted({x["free"] for x in t}), still=sorted({x["still"] for x in t}), least_other=min(x["lowest_other"] for x in t)); out["untied"][n] = dict(free=sorted({x["free"] for x in u}), still=sorted({x["still"] for x in u}))
    out["speed differs by at most"], out["far field differs by at most"] = map(float, worst); return out
def step():
    n = 8; one = np.ones(n); s = np.ones(n - 1); out = {}
    for J in (1e-3, .1, 1.): j = np.zeros(n); j[3] = J; f = lambda q: rates(*network(n, one, one, s, s, q, j)); out["ports of one sheet in step, %g" % J] = dict(sorts(f), rest_rate=float(math.sqrt(f(1e-6 * np.ones(3))[2 * n - 2])), by_head=math.sqrt(J / n))
    for Jb in (.1, 1., 10.): f = lambda q: rates(*network(n, one, one, s, s, q, None, Jb)); out["sheets in step on each voxel, %g" % Jb] = sorts(f)
    f = lambda q: rates(*network(n, one, one, s, 0 * s, q, None, 1.)); out["sheets in step on each voxel, no tie"] = sorts(f); return out
def others():
    n = 43; one = np.ones(n); s = np.ones(n - 1); q = 1e-3 * np.array([1, 2, 3]) / 14 ** .5; w = np.sqrt(np.clip(rates(*network(n, one, one, s, s, q)), 0, None)); c = w[2 * n] / 1e-3; low = np.sqrt(np.clip(rates(*network(n, one, one, s, s, 1e-7 * np.ones(3))), 0, None)); low = low[low > 1e-4]; return {"light's speed": float(c), "lowest others": low[:8].tolist(), "electrons": float(low[0] / c * LAM / D0), "tie that would bring it to 1e13 electrons": float((1e13 / (low[0] / c * LAM / D0)) ** 2), "number below one per cent of a hop above it": int((low < 1.01 * low[0]).sum())}
def big(M, c, w, ks):
    n = len(M); hp = matrix(hops(1.), 0, ks); up = np.eye(n, k=1); C1 = np.eye(n) + c * (up + up.T); return np.kron(np.diag(M), TZ) + np.kron(up, w * TZ @ HAND) + np.kron(up, w * TZ @ HAND).conj().T + np.einsum("lm,kab->klamb", C1, hp).reshape(len(hp), 8 * n, 8 * n), C1
def sea(N, n=6, c=.1, w=.5, M=4.2):
    """Second-order cost in the filled sea of every steady set of numbers, alike at every voxel: 4 contacts a sheet, 2 steps between sheets."""
    ks, wt = crowded(N, .9); Ro, Co, St, Am = hops(1.); nv = 4 * n + 2 * (n - 1); K = np.zeros((nv, nv)); K2 = np.zeros((nv, nv)); up = np.eye(n, k=1); A = np.zeros((8, 8)); A[:4, 4:] = 1; port = np.array([np.argmin(np.linalg.norm(E4 - (e if r < 4 else -e), axis=1)) for r, e in zip(Ro, St)])
    g = np.zeros((nv, 4, 8 * n, 8 * n)); gs = np.zeros((nv, 8 * n, 8 * n)); AT = A - A.T                             # share of each number in the phase of each hop, by port; and of the steps
    for l in range(n):
        for p in range(4):
            e = np.zeros((n, n)); e[l, l] = 1; g[4 * l + p, p] += np.kron(e, AT)
            for m in (l - 1, l + 1):
                if 0 <= m < n: e = np.zeros((n, n)); e[l, m] = e[m, l] = .5; g[4 * l + p, p] += np.kron(e, AT)
    for l in range(n - 1):
        e = np.zeros((n, n)); e[l, l + 1] = .5; Z = np.kron(e, A) - np.kron(e.T, A); Z = Z - Z.T
        for v in (0, 1): j = 4 * n + 2 * l + v; g[j] += Z; d = np.zeros((8, 8)); d[4 * v:4 * v + 4, 4 * v:4 * v + 4] = 1; o = np.kron(2 * e, d); gs[j] += o - o.T
    steps = np.kron(up, w * TZ @ HAND); steps = steps + steps.conj().T; C1 = np.eye(n) + c * (up + up.T)
    for i in np.array_split(np.arange(len(ks)), max(1, len(ks) // 100)):
        k = ks[i]; H, _ = big([M] * n, c, w, k); W, U = np.linalg.eigh(H); O, E = U[:, :, :4 * n], U[:, :, 4 * n:]; P = O @ O.conj().swapaxes(1, 2); hp = np.zeros((len(k), 4, 8, 8), complex); np.add.at(hp, (slice(None), port, Ro, Co), np.exp(1j * k @ St.T) * Am); X = np.einsum("lm,kpab->kplamb", C1, hp).reshape(len(k), 4, 8 * n, 8 * n)
        Y = np.einsum("k,kpab,kba->pab", wt[i], X, P).real; YS = np.einsum("k,ab,kba->ab", wt[i], steps, P).real; K -= np.einsum("xpab,ypab,pab->xy", g, g, Y, optimize=True) + np.einsum("xab,yab,ab->xy", gs, gs, YS, optimize=True); V = 1j * (np.einsum("xpab,kpab->kxab", g, X, optimize=True) + gs[None] * steps); m = E.conj().swapaxes(1, 2)[:, None] @ V @ O[:, None]; r = 1 / (W[:, 4 * n:, None] - W[:, None, :4 * n]); K -= 2 * np.einsum("k,kxab,kyab,kab->xy", wt[i], m.conj(), m, r, optimize=True).real
    gauge = np.zeros((nv, 2 * n))
    for l in range(n): gauge[4 * l:4 * l + 4, 2 * l] -= 1; gauge[4 * l:4 * l + 4, 2 * l + 1] += 1
    for l in range(n - 1):
        for v in (0, 1): gauge[4 * n + 2 * l + v, 2 * l + v] -= 1; gauge[4 * n + 2 * l + v, 2 * l + 2 + v] += 1
    q, s, _ = np.linalg.svd(gauge); rank = int((s > 1e-9).sum()); Q = q[:, rank:]; even = np.array([np.concatenate([np.tile(E4[:, d], n), np.zeros(2 * (n - 1))]) for d in range(3)]).T; e = np.linalg.eigvalsh(Q.T @ K @ Q)
    V3 = np.array([np.concatenate([np.outer(np.eye(n)[l], E4[:, 0]).ravel(), np.zeros(2 * (n - 1))]) for l in range(n)]).T; return {"points a side": N, "free choices cost": float(abs(K @ gauge).max()), "free choices": rank, "even shift costs": float(abs(K @ even).max()), "costs, lowest first": e.tolist(), "shift of single sheets, matrix": (V3.T @ K @ V3).tolist()}
def hand(N, kind, c=.1, w=.5):
    """How the sea answers the two circular states of light with all sheets alike in phase, at rest and at an imaginary rate, so that no level is met. The difference between them is the hand."""
    ks, wt = crowded(N, .9); M = SHEETS[kind]; n = len(M); Ro, Co, St, Am = hops(1.); C1 = big(M, c, w, ks[:1])[1]; f = 4 * np.pi * AL * (4 / 3) / VOL; out = {"sheets": M, "points a side": N}; xis = (0., .1, .2); x, y, z = np.eye(3); p1 = np.ones(3) / RT3; a1 = np.array([1, -1, 0]) / 2 ** .5
    runs = {(d, q): np.zeros(3) for d in ("cube axis", "port") for q in (.2, .4)}; siz = np.zeros(3)
    for i in np.array_split(np.arange(len(ks)), max(1, len(ks) // 250)):
        k = ks[i]; W0, U0 = np.linalg.eigh(big(M, c, w, k)[0]); O = U0[:, :, :4 * n]; ph = np.exp(1j * k @ St.T) * Am
        for (d, q), acc in runs.items():
            qd, u, v = (x, y, z) if d == "cube axis" else (p1, a1, np.cross(p1, a1))
            for sq in (1, -1):
                Q = sq * q * qd; W1, U1 = np.linalg.eigh(big(M, c, w, k + Q)[0]); E = U1[:, :, 4 * n:]; D = W1[:, 4 * n:, None] - W0[:, None, :4 * n]
                for sp in (1, -1):
                    V = np.zeros((len(k), 8, 8), complex); np.add.at(V, (slice(None), Ro, Co), 1j * ph * np.exp(1j * St @ Q / 2) * (St @ (u + sp * 1j * v)) / 2 ** .5); CO = np.einsum("lm,kmbj->klbj", C1, O.reshape(len(k), n, 8, -1)); m = E.conj().swapaxes(1, 2) @ np.einsum("kab,klbj->klaj", V, CO).reshape(len(k), 8 * n, -1); m2 = abs(m) ** 2
                    for j, xi in enumerate(xis): t = -2 * np.einsum("k,kab->", wt[i], m2 * D / (D * D + xi * xi)); acc[j] += .5 * sq * sp * t
                    if d == "cube axis" and q == .2 and sq == sp == 1: siz[0] += np.einsum("k,kab->", wt[i], m2 / D ** 3) * 2
    for (d, q), v in runs.items(): gb = f / (16 / 9) * v[0] / q ** 3 / 2; ge = [f * (v[0] - v[j]) / xis[j] ** 2 / q / 2 for j in (1, 2)]; out["%s, %g" % (d, q)] = {"difference at rest": float(v[0]), "magnetic part": float(gb), "electric part": [float(t) for t in ge], "hand": float(gb + ge[0])}
    out["electric answer of the sea"] = float(f * siz[0]); return out
def push(n, N, c=.1, w=.5, M=4.2):
    """The leftover at the middle with the first-order push of all the lights, each sheet at 43 times the measured strength, or none."""
    H0 = big([M] * n, c, w, np.zeros((1, 3)))[0][0]; ks, wt = crowded(N, .9); ch = np.split(np.arange(len(ks)), range(200, len(ks), 200)); path = 2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1); path[0, 0] = path[-1, -1] = 1; Sg = {(r, t): np.zeros((n, 2, 4, n, 2, 4), complex) for r in (.1, 1., 10.) for t in (0,)}; dens = np.zeros(8 * n); S = np.exp(1j * ks @ E4.T).sum(1); left = lambda H: (lambda e: (lambda m: [float(np.sort(abs(e - m))[0]), float(np.sort(abs(e - m))[3] - np.sort(abs(e - m))[0]), float(np.sort(abs(e - m))[4])])((e[4 * n - 1] + e[4 * n]) / 2))(np.linalg.eigvalsh(H))
    for i in ch:
        _, U = np.linalg.eigh(big([M] * n, c, w, ks[i])[0]); O = U[:, :, :4 * n]; P = O @ O.conj().swapaxes(1, 2); dens += np.einsum("k,kaa->a", wt[i], P).real; P = P.reshape(-1, n, 2, 4, n, 2, 4); B = np.zeros((len(i), 2, 2), complex); B[:, 0, 0] = B[:, 1, 1] = 4; B[:, 0, 1] = -S[i]; B[:, 1, 0] = -S[i].conj()
        for (r, _t), acc in Sg.items(): L = np.einsum("lm,kij->klimj", np.eye(n), B).reshape(-1, 2 * n, 2 * n) + r * np.kron(path, np.eye(2)); V = np.linalg.inv(L).reshape(-1, n, 2, n, 2); acc -= np.einsum("k,klimj,kliamjb->liamjb", wt[i], V.conj(), P, optimize=True)
    out = {"sheets": n, "points a side": N, "no field": left(H0), "load a sheet, less 4": (dens.reshape(n, 8).sum(1) - 4).tolist()}
    for (r, _t), acc in Sg.items():
        s = 4 * np.pi * AL * (4 / 3) * RT3 / 4 * acc.reshape(8 * n, 8 * n); mid = n // 2; blk = s[8 * mid:8 * mid + 8, 8 * mid:8 * mid + 8]; st = float(np.trace(blk @ TZ).real / 8); hh = matrix(hops(1.), 0, np.zeros(3))[0]; ho = float(np.trace(blk @ hh).real / np.trace(hh @ hh).real); out["steps' stores %g" % r] = {"measured strength on each sheet": left(H0 + s), "43 times": left(H0 + 43 * s), "10 times": left(H0 + 10 * s), "store and hop gained at 43 times": [43 * st, 43 * ho]}
    return out
def exact(N=10, c=.1, w=.5):
    """Added after the first pass. A mirror together with a swap of filled and empty turns any coat into itself; and the hand worked at steps that fit an even grid, where that swap is exact point by point."""
    rng = np.random.default_rng(7); coats = dict(SHEETS, random=rng.uniform(3.4, 4.6, 6).tolist()); Y = np.kron(np.array([[0, 1], [1, 0]]), np.kron(np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]))); out = {}; Ro, Co, St, Am = hops(1.); f = 4 * np.pi * AL * (4 / 3) / VOL; ks = (np.array(list(itertools.product(range(N), repeat=3))) + .5) / N @ G
    for kind, M in coats.items():
        n = len(M); H, C1 = big(M, c, w, rng.normal(size=(20, 3))); U = np.kron(np.eye(n), Y); PM = np.kron(np.eye(n)[::-1], np.kron(np.array([[0, 1], [1, 0]]), np.diag([1, 1, -1, -1]))); k0 = rng.normal(size=(20, 3)); plain = float(abs(PM @ big(M, c, w, k0)[0] @ PM.T - big(M, c, w, -k0)[0]).max()); r = {"mirror with filled and empty swapped, off by": float(abs(U @ H.conj() @ U.conj().T + H).max()), "mirror with the sheets turned over, off by": plain}
        for d, m in (("port", G[0]), ("cube axis", G[0] + G[1])):
            q = m / N; qn = np.linalg.norm(q); qd = q / qn; t = np.cross(qd, [.3, .5, .8]); t /= np.linalg.norm(t); b = np.cross(qd, t); T = {}; W0, U0 = np.linalg.eigh(big(M, c, w, ks)[0]); O = U0[:, :, :4 * n]; ph = np.exp(1j * ks @ St.T) * Am; CO = np.einsum("lm,kmbj->klbj", C1, O.reshape(len(ks), n, 8, -1))
            for sq in (1, -1):
                W1, U1 = np.linalg.eigh(big(M, c, w, ks + sq * q)[0]); E = U1[:, :, 4 * n:]; D = W1[:, 4 * n:, None] - W0[:, None, :4 * n]
                for sp in (1, -1):
                    V = np.zeros((len(ks), 8, 8), complex); np.add.at(V, (slice(None), Ro, Co), 1j * ph * np.exp(1j * sq * St @ q / 2) * (St @ (t + sp * 1j * b)) / 2 ** .5); m2 = abs(E.conj().swapaxes(1, 2) @ np.einsum("kab,klbj->klaj", V, CO).reshape(len(ks), 8 * n, -1)) ** 2
                    for xi in (0., .2): T[sq, sp, xi] = float(-2 * (m2 * D / (D * D + xi * xi)).sum() / len(ks))
            h = [.5 * (T[1, 1, x] + T[-1, -1, x] - T[1, -1, x] - T[-1, 1, x]) for x in (0., .2)]; one = T[1, 1, 0.] - T[1, -1, 0.]; r[d] = {"wavenumber": float(qn), "difference at rest": h[0], "one time order alone": one, "hand": f * (h[0] / qn ** 3 * 9 / 16 + (h[0] - h[1]) / .04 / qn) / 2}
        out[kind] = r
    return out
def tie(n, N, c=.1, w=.5, M=4.2):
    """Added after the first pass. What the sea charges for shifting single sheets, for more sheets; and the weight that this alone gives the other lights when each sheet has n times the measured strength."""
    ks, wt = crowded(N, .9); C1 = np.eye(n) + c * (np.eye(n, k=1) + np.eye(n, k=-1)); Ro, Co, St, Am = hops(1.); K = np.zeros((n, n)); sh = [np.where(np.eye(n) > 0, np.eye(n)[l][:, None], .5 * (np.eye(n)[l][:, None] + np.eye(n)[l][None])) * C1 for l in range(n)]; sh2 = np.array(sh)
    for i in np.array_split(np.arange(len(ks)), max(1, len(ks) // 64)):
        k = ks[i]; W, U = np.linalg.eigh(big([M] * n, c, w, k)[0]); O, E = U[:, :, :4 * n], U[:, :, 4 * n:]; r = 1 / (W[:, 4 * n:, None] - W[:, None, :4 * n]); ph = np.exp(1j * k @ St.T) * Am; v = np.zeros((len(k), 8, 8), complex); np.add.at(v, (slice(None), Ro, Co), 1j * ph * St[:, 0]); d = np.zeros((len(k), 8, 8), complex); np.add.at(d, (slice(None), Ro, Co), -ph * St[:, 0] ** 2); Or = O.reshape(len(k), n, 8, -1); vO = np.einsum("kab,kmbj->kmaj", v, Or); D2 = np.einsum("klaj,kab,kmbj->klm", Or.conj(), d, Or, optimize=True).real; w2 = np.array([np.where(C1 > 0, s / np.where(C1 > 0, C1, 1), 0) for s in sh]); K += np.einsum("xlm,ylm,lm,k,klm->xy", w2, w2, C1, wt[i], D2, optimize=True)
        m = [E.conj().swapaxes(1, 2) @ np.einsum("lm,kmaj->klaj", s, vO).reshape(len(k), 8 * n, -1) for s in sh]; A = np.array([np.sqrt(r) * x for x in m]).reshape(n, len(k), -1); K -= 2 * np.einsum("xkj,ykj,k->xy", A.conj(), A, wt[i], optimize=True).real
    K *= 3 / 4; e = np.linalg.eigvalsh(K); g = 4 * np.pi * AL * n * (4 / 3) * RT3 / 4; R = 4 / 3 * D0 / LAM; mid = K[n // 2]; soft = -sum((j - n // 2) ** 2 * mid[j] for j in range(n)) / 2; low = 2 * soft * (1 - math.cos(math.pi / 43)); return {"sheets": n, "points a side": N, "costs": e.tolist(), "stiffness of the depth": float(soft), "lowest by the chain rule": float(2 * soft * (1 - math.cos(math.pi / n))), "for 43 sheets: lightest of the others, hops": float(math.sqrt(low * g * 43 / n)), "the same in electrons": float(math.sqrt(low * g * 43 / n) / R)}
def long(N, c=.1, w=.5):
    """Added after the first pass. Longer coats from the middle of a coat of twelve: the factor a sheet when the strength on each sheet is x times the measured one, and the number of sheets that agrees with its own strength."""
    n0 = 12; ks, wt = crowded(N, .9); path = 2 * np.eye(n0) - np.eye(n0, k=1) - np.eye(n0, k=-1); path[0, 0] = path[-1, -1] = 1; S = np.exp(1j * ks @ E4.T).sum(1); acc = {r: np.zeros((n0, 2, 4, n0, 2, 4), complex) for r in (.1, 1., 10.)}; R = 4 / 3 * D0 / LAM; out = {}
    for i in np.array_split(np.arange(len(ks)), max(1, len(ks) // 150)):
        _, U = np.linalg.eigh(big([4.2] * n0, c, w, ks[i])[0]); O = U[:, :, :4 * n0]; P = (O @ O.conj().swapaxes(1, 2)).reshape(-1, n0, 2, 4, n0, 2, 4); B = np.zeros((len(i), 2, 2), complex); B[:, 0, 0] = B[:, 1, 1] = 4; B[:, 0, 1] = -S[i]; B[:, 1, 0] = -S[i].conj()
        for r in acc: V = np.linalg.inv(np.einsum("lm,kij->klimj", np.eye(n0), B).reshape(-1, 2 * n0, 2 * n0) + r * np.kron(path, np.eye(2))).reshape(-1, n0, 2, n0, 2); acc[r] -= np.einsum("k,klimj,kliamjb->liamjb", wt[i], V.conj(), P, optimize=True)
    for r, a in acc.items():
        a = 4 * np.pi * AL * (4 / 3) * RT3 / 4 * a.reshape(n0, 8, n0, 8).swapaxes(1, 2); band = {j: (a[5, 5 + j] + a[6 - j, 6] if j else a[5, 5] + a[6, 6]) / 2 for j in range(-4, 5) if 0 <= 6 - j < n0}
        def left(n, x, M):
            H = big([M] * n, c, w, np.zeros((1, 3)))[0][0]
            for j, b in band.items():
                for l in range(n):
                    if 0 <= l + j < n: H[8 * l:8 * l + 8, 8 * (l + j):8 * (l + j) + 8] += x * b
            H = (H + H.conj().T) / 2; e = np.linalg.eigvalsh(H); m = (e[4 * n - 1] + e[4 * n]) / 2; return float(abs(e - m).min())
        rows = []
        for M in (4.2, 3.6):
            for x in (0, 20, 43, 60, 80, 100, 120): u, v = left(16, x, M), left(24, x, M); rows.append([M, x, u, v, (v / u) ** .125])
        out["steps' stores %g" % r] = rows
        for M in (4.2, 3.6):
            t = [q for q in rows if q[0] == M]; own = lambda n: n * math.log(np.interp(n, [q[1] for q in t], [q[4] for q in t])) + math.log(t[2][2] / t[2][4] ** 16) - math.log(R); z = [n for n in range(20, 121) if own(n) <= 0]; out["steps' stores %g, bare store %g: sheets needed at their own strength" % (r, M)] = z[0] if z else None
    return out
if __name__ == "__main__":
    a = sys.argv[1]; r = dict(count=count, step=step, others=others, sea=lambda: sea(int(sys.argv[2])), hand=lambda: hand(int(sys.argv[2]), sys.argv[3]), push=lambda: push(int(sys.argv[2]), int(sys.argv[3])), exact=exact, tie=lambda: tie(int(sys.argv[2]), int(sys.argv[3])), long=lambda: long(int(sys.argv[2])))[a](); json.dump(r, open("_".join(sys.argv[1:]) + ".json", "w"), indent=1); print(json.dumps(r)[:2600])
