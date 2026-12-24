"""The half-full sea's magnetic answer on a film, from the sea's whole energy by the squared rate, with the field put on every edge of the covering. A lengthwise field is then exactly no field, and gives nought: the check.
The covering's roughness lifts the two levels that ought to be nought at the middle by a little; that same small amount is taken off every squared rate, which leaves the check exact.
Lengths in voxel radii, speeds in the surface's signal speed; the store is given as what it adds to the inverse charge strength (with the electron's top speed).
Usage: sp_mag.py <net> <covering grid> <places m along each side of the zone> <waves kept, 0 for all: needed for the check> [steps of q] [spin: 1 or -1]"""
import sys, json, math, itertools, numpy as np, scipy.linalg as la, scipy.sparse as sp, time
from multiprocessing import Pool
sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/film" if "/" in __file__ else "../film")
from fm_tests import Film
from sp_sea import ref, STEP, U0, PI
S = None; LOW = 0.
def slope(l, c): l = np.maximum(l, 1e-6); return (1 - 2 * l / c ** 2) / (2 * np.sqrt(l)) * np.exp(-l / c ** 2)
def curve(l, c): l = np.maximum(l, 1e-6); return (-1 / (4 * l ** 1.5) - 1 / (c * c * np.sqrt(l)) + np.sqrt(l) / c ** 4) * np.exp(-l / c ** 2)
def dd(x, y, c): d = x - y; near = abs(d) < 1e-3 * (1 + abs(x + y)); return np.where(near, curve((x + y) / 2, c), (slope(x, c) - slope(y, c)) / np.where(near, 1, d))
def waves(i):
    s, m, want, sign = S; k = ((np.array(i) + .5) / m - .5) @ s.B; L = s.f.squared(k) if sign > 0 else s.f.squared(-k).conj(); e, u = la.eigh(L.toarray(), subset_by_index=[0, want - 1], driver="evr"); return e * s.R ** 2 - LOW, u.astype(np.complex64)
def edges(s, k, sign):
    """Every edge with its way, its weight and its phase, for places with the phase k. Two entries for each edge."""
    f = s.f; I, J, W, Dv, Mx = [], [], [], [], []; X = f.X
    for a in range(3):
        i, j = (a + 1) % 3, (a + 2) % 3; ti, tj = f.T[:, i], f.T[:, j]; r = np.einsum("ij,ij->i", f.chi[ti].conj(), f.chi[tj]); r = r / abs(r); r = r if sign > 0 else r.conj(); d = X[:, j] - X[:, i]; w = f.cot[:, a] / 2; I += [ti, tj]; J += [tj, ti]; W += [-w * r * np.exp(1j * d @ k), -w * r.conj() * np.exp(-1j * d @ k)]; Dv += [d, -d]; Mx += [d / 2, -d / 2]
    return np.concatenate(I), np.concatenate(J), np.concatenate(W), np.concatenate(Dv), np.concatenate(Mx)
def pairs(i):
    """For one place: the crosswise and lengthwise answers at q and at nought, for each cut-off."""
    s, m, want, sign, st, qi, ax, cuts = G; f = s.f; R = s.R; q = np.array(qi) @ s.B / m; k = ((np.array(i) + .5) / m - .5) @ s.B; j = tuple((np.array(i) + qi) % m); wrap = np.round((np.array(i) + qi - np.array(j)) / m).astype(int) @ s.B; e, u = st[i]; e1, u1 = st[j]; I, J, W, Dv, Mx = edges(s, k, sign); n = f.n; ms = 1 / np.sqrt(f.mass); tr = [a for a in range(3) if a != ax]; out = np.zeros((len(cuts), 2)); x = s.x
    # waves at the place j are kept with the phase of the zone's own copy; carry them over to k + q
    u1 = u1 * np.exp(-1j * (x @ wrap))[:, None].astype(np.complex64); qd = Dv @ q / 2; sinc = np.sinc(qd / PI); flux = np.zeros((n, 3)); cen = f.X.mean(1)
    for a in range(3): np.add.at(flux, f.T[:, a], f.nt * (f.A / 3)[:, None])
    # a field exp(i q x) along b: the edge from j to i takes the phase of the way from i to j
    base = np.exp(1j * Mx @ q) * sinc                                                            # the field's phase at the middle of the edge, less that at its first point
    for b in tr + [ax]:
        phi = Dv[:, b] * base; L1 = sp.csr_matrix((W * 1j * phi * ms[I] * ms[J], (I, J)), (n, n)); L2 = sp.csr_matrix((-W * .5 * 2 * abs(Dv[:, b] * sinc) ** 2 * ms[I] * ms[J], (I, J)), (n, n)); L10 = sp.csr_matrix((W * 1j * Dv[:, b] * ms[I] * ms[J], (I, J)), (n, n)); L20 = sp.csr_matrix((-W * abs(Dv[:, b]) ** 2 * ms[I] * ms[J], (I, J)), (n, n))
        B = 1j * np.cross(q, np.eye(3)[b]); L1 = L1 + sp.diags(sign * SGN * (flux @ B) * ms ** 2)
        # the wave at k + q is stored as its slow part, so the field's own phase at the first point is taken up by it
        M = abs(u1.conj().T @ (L1 @ u)) ** 2 * R * R; M0 = abs(u.conj().T @ (L10 @ u)) ** 2 * R * R; d2 = np.einsum("iw,iw->w", u.conj(), (L2 - L20) @ u).real; c_ = 0 if b != ax else 1; wt = .5 if b != ax else 1.
        for c, cut in enumerate(cuts): out[c, c_] -= wt * ((slope(e, cut) * d2).sum() + (M * dd(e1[:, None], e[None], cut)).sum() - (M0 * dd(e[:, None], e[None], cut)).sum())
    return out
G = None; SGN = 1.
def mag(net, n, m, want, steps=1, sign=1):
    global S, G, LOW
    s = Film(net, 0., n); want = len(s.x) if not want else want; S = (s, m, want, sign); LOW = float(np.mean(la.eigvalsh(s.f.squared(np.zeros(3)).toarray(), subset_by_index=[0, 1]))) * s.R ** 2; qi = np.array(STEP[net]) * steps; q = qi @ s.B / m; ax = int(np.argmax(abs(q))); idx = list(itertools.product(range(m), repeat=3))
    with Pool(4) as p: st = dict(zip(idx, p.map(waves, idx, chunksize=2)))
    top = math.sqrt(min(x[0][-1] for x in st.values())); cuts = [2., 2.5, 3., 3.5, 4., 5.]; G = (s, m, want, sign, st, qi, ax, cuts)
    with Pool(4) as p: res = np.mean(p.map(pairs, idx, chunksize=2), 0)
    V = s.V / s.R ** 3; Q = float(np.linalg.norm(q) * s.R); Br = s.B * s.R; kap = .25 * float(np.linalg.norm(Br, axis=1).min()); fi = (5, 7) if m > 6 else (8, 11); one, f1, f2 = ref(m, Br, qi, 1, kap), ref(m, Br, qi, fi[0], kap), ref(m, Br, qi, fi[1], kap); exact = f2 + (f2 - f1) / ((fi[1] / fi[0]) ** 3 - 1); corr, cl = (exact - one)[1], -one[2]; fb = 4 * PI / U0 / V / Q ** 2
    return dict(net=net, grid=n, points=len(s.x), m=m, waves=want, steps=steps, sign=sign, taken_off=LOW, qR=Q, top=top, correction=float(corr * fb), reference_error=float((f2 - f1)[1] * fb), results=[dict(cut=c, magnetic=float((r[0] + corr) * fb), lengthwise=float((r[1] + cl) * fb)) for c, r in zip(cuts, res)])
if __name__ == "__main__":
    a = sys.argv[1:]; t = time.time(); r = mag(a[0], *[int(x) for x in a[1:]]); r["seconds"] = time.time() - t; json.dump(r, open("mag_" + "_".join(a) + ".json", "w"), indent=1); print("_".join(a), "points", r["points"], "q %.3f top %.1f  %.0fs" % (r["qR"], r["top"], r["seconds"]), "corr %.4f %.5f" % (r["correction"], r["reference_error"])); [print("  cut %.2f  magnetic %.4f  lengthwise %.4f" % tuple(x.values())) for x in r["results"]]
