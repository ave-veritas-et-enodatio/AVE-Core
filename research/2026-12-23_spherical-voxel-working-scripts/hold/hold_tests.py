"""What holds the balance: tests of the nine lines. Lengths in contact lengths, energies in plain hops unless said.
Usage: hold_tests.py gauge | figures | mirror | stops | reach | row <waves> | exclusion | even"""
import sys, json, itertools, numpy as np
from scipy.optimize import minimize
from store_net import E4, SG, G, RT3, TZ, hops, matrix, crowded
AL, LAM, D0 = 1 / 137.035999, 3.8615927e-13, 5e-28
KEEP = [np.array(n) @ G / 2 for n in itertools.product((0, 1), repeat=3)]                      # the eight places left alone when the net is turned inside out
HAND = np.kron(np.eye(2), np.kron(np.array([[0, 1], [1, 0]]), np.eye(2))).astype(complex)
def sign(H): e, U = np.linalg.eigh(H); return (U * np.sign(e)[..., None, :]) @ U.conj().swapaxes(-1, -2)
def gauge():
    out = {}; ks, w = crowded(24, .9)
    for s in (1., 1.5, 3.):
        v = []
        for R in (-.05, 0, .05): _, U = np.linalg.eigh(matrix(hops(s), 4 + R + 1e-9, ks)); n = np.einsum("k,kan->a", w, abs(U[:, :, :4]) ** 2); v.append(float((n[[2, 3, 6, 7]].sum() - n[[0, 1, 4, 5]].sum()) / 2))
        out[str(s)] = {"difference in load at -0.05, 0, 0.05": v, "bend over change": abs(v[0] + v[2] - 2 * v[1]) / abs(v[2] - v[0])}
    return out
def figures():
    out = {}; push = {1.: .00766525478880059, 1.5: .00981430924269354, 3.: .014147615450517369}; k = 1e-6
    for s, p in push.items(): R = 4 * s / 3 * D0 / LAM; out[str(s)] = {"leftover, hops": R, "gain of a regulator, to a hundredth": p / (.01 * R), "gain of a soft stop": float(np.log(2 / R) / 2), "hop, eV": 510998.95 / R, "ports and store alike to": k * R / 4}
    R = out["1.0"]["leftover, hops"]; n = np.log(R) / np.log(.3); out["row"] = {"waves, no field": float(n), "alike to": float(k * .3 / (n * 4.3))}; out["threshold a contact, eV"] = 1e-11 * D0; return out
def mirror():
    C = np.kron(np.ones((4, 1)) / 2, np.eye(2)); F = np.concatenate([np.tensordot(e, SG, 1) / 2 for e in E4]); PC, PF = C @ C.conj().T, F @ F.conj().T; P8 = np.eye(8) - PC - PF; stand = []
    for a in itertools.product((1, -1), repeat=3): S = a[0] * PC + a[1] * PF + a[2] * P8; stand.append(int((np.linalg.svd(np.eye(8) - S @ S, compute_uv=0) < 1e-9).sum()))
    pts = list(itertools.product((0, 1), repeat=3)); chi = np.array([[(-1) ** (np.dot(a, b)) for b in pts] for a in pts]); g = np.array(list(itertools.product(range(-2, 3), repeat=8))); ok = ((g @ chi.T) % 4 == 0).all(1); tot = abs(g).sum(1); good = tot[ok & (tot > 0)]
    one = [m for m in range(1, 9) if all((m * c) % 4 == 0 for c in chi[:, 0])]; return {"standing in step, eight patterns": stand, "patterns tried": len(g), "allowed": int(ok.sum()), "least number of electrons": int(good.min()), "counts met": sorted(set(good.tolist())), "all at the middle, least": one[0]}
def low(f, r0=.5, n=14, best=6):
    """Least distance of a level from the middle, away from the middle of the repeat: a grid, then a search from its lowest points."""
    u = (np.arange(n) + .5) / n - .5; ks = np.array(list(itertools.product(u, repeat=3))) @ G; sh = np.array(list(itertools.product((-1, 0, 1), repeat=3))) @ G; dist = lambda k: np.sqrt(((np.atleast_2d(k)[:, None] - sh[None]) ** 2).sum(2)).min(1)
    v = np.concatenate([f(x) for x in np.array_split(ks, max(1, len(ks) // 500))]); v[dist(ks) < r0] = 9; far = lambda k: float(f(k[None])[0]) + 10 * max(0, r0 - dist(k)[0]); return min(minimize(far, ks[i], method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-8, maxiter=250)).fun for i in np.argsort(v)[:best])
def stops():
    out = {}
    for s in (1., 1.5, 3.):
        h = hops(s); H = lambda k, M: TZ + sign(matrix(h, M, k))
        for M in (3.1, 3.3, 3.5, 3.7, 3.9):
            f = lambda k: abs(np.linalg.eigvalsh(H(k, M))).min(1); a = np.sort(abs(np.linalg.eigvalsh(H(KEEP[0], M)[0]))); others = [float(f(k)[0]) for k in KEEP[1:]]; gap = lambda k: abs(np.linalg.eigvalsh(matrix(h, M, k))).min(1); sp = [np.linalg.eigvalsh(H(1e-3 * np.array(d) / np.linalg.norm(d), M)[0])[4] / 1e-3 for d in ([1, 0, 0], [1, 1, 0], [1, 1, 1], [1, 2, 3])]
            out["%g, %g" % (s, M)] = {"four in the middle": float(a[3]), "the next": float(a[4]), "least at the other seven": min(others), "least anywhere else": low(f), "least gap of the ports' own medium": low(gap, 0.), "speed unevenness": float(max(sp) / min(sp) - 1)}
    r = np.linalg.eigvalsh(TZ + 1.01 * sign(matrix(hops(1.), 3.3, np.zeros(3)))[0]); out["rails one per cent apart"] = float(abs(r).min()); return out
def reach():
    """The hop that a hard stop makes, by true distance between voxels, both kinds of voxel."""
    N = 24; n = np.array(list(itertools.product(range(N), repeat=3))) / N; ks = n @ G; S = sign(matrix(hops(1.), 3.3, ks)); a = np.array([E4[0] - E4[i] for i in (1, 2, 3)]); C = np.array(list(itertools.product(range(-8, 9), repeat=3))); best = {}
    for i, j, off in ((0, 0, 0 * E4[0]), (0, 1, E4[0])):
        R = np.fft.fftn((S[:, 4 * i:4 * i + 4, 4 * j:4 * j + 4] * np.exp(-1j * ks @ off)[:, None, None]).reshape(N, N, N, 4, 4), axes=(0, 1, 2)) / N ** 3; size = np.linalg.norm(R[C[:, 0], C[:, 1], C[:, 2]], 2, axis=(1, 2)); far = np.linalg.norm(C @ a + off, axis=1)
        for x, y in zip(np.round(far, 2), size): best[float(x)] = max(best.get(float(x), 0), float(y))
    d = np.array(sorted(x for x in best if x <= 10)); v = np.array([best[x] for x in d]); m = d > 3; p = np.polyfit(d[m], np.log(v[m]), 1); return {"distance and size": [[float(x), float(y)] for x, y in zip(d, v)][:20], "factor a contact length": float(np.exp(p[0])), "largest from six on": float(v[d >= 6].max())}
def rowed(h, M, ks, n):
    ks = np.atleast_2d(ks); H = np.zeros((len(ks), 8 * n, 8 * n), complex); on = matrix(h, M + 1, ks); up = -TZ @ (np.eye(8) - HAND) / 2
    for l in range(n): H[:, 8 * l:8 * l + 8, 8 * l:8 * l + 8] = on
    for l in range(n - 1): H[:, 8 * l:8 * l + 8, 8 * l + 8:8 * l + 16] = up; H[:, 8 * l + 8:8 * l + 16, 8 * l:8 * l + 8] = up.conj().T
    return H
def coulomb(ks): S = np.exp(1j * ks @ E4.T).sum(1); det = 16 - abs(S) ** 2; U = np.empty((len(ks), 2, 2), complex); U[:, 0, 0] = U[:, 1, 1] = 4 / det; U[:, 0, 1] = S / det; U[:, 1, 0] = S.conj() / det; return U
def row(n):
    s, M = 1., 3.3; h = hops(s); H0 = rowed(h, M, np.zeros(3), n)[0]; assert np.allclose(H0, H0.conj().T); a = np.sort(abs(np.linalg.eigvalsh(H0))); out = {"no field": float(a[0]), "four alike to": float(a[3] - a[0]), "the next": float(a[4])}
    for N in (16, 20):
        ks, w = crowded(N, .9); Sig = np.zeros((8 * n, 8 * n), complex)
        for p in np.array_split(np.arange(len(ks)), max(1, len(ks) // 400)): _, U = np.linalg.eigh(rowed(h, M, ks[p], n)); P = np.einsum("kan,kbn->kab", U[:, :, :4 * n], U[:, :, :4 * n].conj()).reshape(-1, n, 2, 4, n, 2, 4); Sig -= np.einsum("k,kij,kliamjb->liamjb", w[p], coulomb(ks[p]).conj(), P).reshape(8 * n, 8 * n)
        Sig *= 4 * np.pi * AL * (4 * s / 3) * RT3 / 4; e = np.linalg.eigvalsh(H0 + Sig); mid = (e[4 * n - 1] + e[4 * n]) / 2; e = np.sort(abs(e - mid)); out["with the field, %d" % N] = float(e[0]); out["four alike to, %d" % N] = float(e[3] - e[0])
    if n <= 6: out["least anywhere else"] = low(lambda k: abs(np.linalg.eigvalsh(rowed(h, M, k, n))).min(1), .5, 10, 3)
    return out
def exclusion():
    out = {}; ks, w = crowded(20, .9); S = sign(matrix(hops(1.), 3.3, ks)).reshape(-1, 2, 4, 2, 4); U = coulomb(ks); on = float(np.einsum("k,kii->", w, U).real / 2)
    one = np.einsum("k,kiaib->iab", w, S); X = np.zeros((2, 4, 2, 4), complex); X[0, :, 0], X[1, :, 1] = one[0], one[1]; out["on one voxel only"] = float(abs(np.linalg.eigvalsh(TZ + X.reshape(8, 8))).min())
    X = np.einsum("k,kij,kiajb->iajb", w, U.conj(), S).reshape(8, 8) / on; out["one over distance"] = float(abs(np.linalg.eigvalsh(TZ + X)).min()); out["alike at all distances"] = float(abs(np.linalg.eigvalsh(TZ + sign(matrix(hops(1.), 3.3, np.zeros(3)))[0])).min()); return out
def even():
    """Added after the lines were fixed: the row electron's speed by direction, eight waves, in units of the even medium's 4s/3."""
    r = {}
    for q in (.02, .04): r[str(q)] = [float(np.sort(abs(np.linalg.eigvalsh(rowed(hops(1.), 3.3, q * np.array(d) / np.linalg.norm(d), 8)[0])))[0] / q / (4 / 3)) for d in ([1, 0, 0], [1, 1, 0], [1, 1, 1], [1, 2, 3], [3, -1, 2])]
    return r
if __name__ == "__main__": a = sys.argv[1:]; r = globals()[a[0]](*map(int, a[1:])); nm = "_".join(a); json.dump(r, open(nm + ".json", "w"), indent=1); print(nm, json.dumps(r)[:3000])
