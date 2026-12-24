"""The half-full sea's own answer to a slowly waving voltage, on a film. Static sums over pairs of a filled and an empty wave; nothing is stepped. The magnetic answer is in sp_mag.py; the one-cone sums used by both are here.
Lengths in voxel radii, speeds in the surface's signal speed. Stores are given as what they add to the inverse charge strength, with the electron's top speed as the speed.
Usage: sp_sea.py <net> <covering grid> <places m along each side of the zone> <waves kept> [steps of q]"""
import sys, json, math, itertools, numpy as np, scipy.linalg as la, time
from multiprocessing import Pool
sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/film" if "/" in __file__ else "../film")
from fm_tests import Film, SG
PI = math.pi; U0 = 2 / 3
STEP = dict(four=(0, 1, 1), three=(-1, 1, 1), eight=(-1, 1, 1))
fp = lambda E, c: -.5 * np.sign(E) * (1 - 2 * (E / c) ** 2) * np.exp(-(E / c) ** 2)
fpp = lambda E, c: -.5 * np.sign(E) * (-6 * E / c ** 2 + 4 * E ** 3 / c ** 4) * np.exp(-(E / c) ** 2)
def dd(x, y, c):
    """How the slope of the cut-off energy changes between two levels, over their distance."""
    d = x - y; near = abs(d) < 1e-3; return np.where(near, fpp((x + y) / 2, c), (fp(x, c) - fp(y, c)) / np.where(near, 1, d))
def ref(m, Br, qi, fine, kap):
    """One four-part cone of speed 2/3, summed on the same places (fine = 1) or on places fine times closer: electric, crosswise less its value at no wave number, lengthwise likewise (which must be nought)."""
    q = np.array(qi) @ Br / m; M = m * fine; u = (np.arange(M) + .5) / M - .5; k0 = np.stack(np.meshgrid(u, u, u, indexing="ij"), -1).reshape(-1, 3) @ Br; out = np.zeros(3); c = U0 * kap; ax = int(np.argmax(abs(q))); tr = [i for i in range(3) if i != ax]
    for G in itertools.product((-1, 0, 1), repeat=3):
        k = k0 + np.array(G) @ Br; k = k[(k ** 2).sum(1) < (5 * kap) ** 2]
        if not len(k): continue
        kp = k + q; a, b = np.linalg.norm(k, axis=1), np.linalg.norm(kp, axis=1); x, y = k / a[:, None], kp / b[:, None]; d = (x * y).sum(1); Ea, Eb = U0 * a, U0 * b; out[0] += (2 * (1 - d) * np.exp(-(Ea / c) ** 2 - (Eb / c) ** 2) / (Ea + Eb)).sum()
        for i in tr + [ax]:
            o = .5 * (1 + d - 2 * x[:, i] * y[:, i]); s = .5 * (1 - d + 2 * x[:, i] * y[:, i]); o0 = 1 - x[:, i] ** 2; s0 = x[:, i] ** 2
            out[2 if i == ax else 1] += U0 ** 2 * 2 / (1 if i == ax else 2) * (o * (dd(Eb, -Ea, c) + dd(-Eb, Ea, c)) + s * (dd(Eb, Ea, c) + dd(-Eb, -Ea, c)) - o0 * 2 * dd(Ea, -Ea, c) - s0 * 2 * dd(Ea, Ea, c)).sum()
    return out / M ** 3
S = None
def states(i, m=None, want=None):
    s, m, want = S; f = s.f; k = ((np.array(i) + .5) / m - .5) @ s.B; q = np.sqrt(f.mass)[:, None]; at = np.exp(1j * s.x @ k)[:, None]; r = []
    for sign in (1, -1):
        L = f.squared(sign * k); e, u = la.eigh(L.toarray(), subset_by_index=[0, want + 13], driver="evr"); u = u / q; u = u.conj() if sign < 0 else u; ch = f.chi if sign > 0 else np.c_[-f.chi[:, 1].conj(), f.chi[:, 0].conj()]; r.append((e, (u * at)[:, None, :] * ch[:, :, None]))
    (e, U), (g, W) = r; lv = np.sqrt(np.clip(.5 * (e + g), 0, None)); d = np.diff(lv); order = want - 11 + np.argsort(-d[want - 12:]); c = want + 14; ph = np.exp(1j * (s.S @ s.A) @ k); kp = np.zeros((len(f.T), 2, c), complex); av = np.zeros_like(kp)
    for a in range(3): z = ph[:, a][:, None, None]; kp += np.einsum("tab,tbw->taw", np.einsum("ti,iab->tab", np.cross(f.nt, f.g[a]), -1j * SG), U[f.T[:, a]] * z); av += W[f.T[:, a]] * z / 3
    M = np.tensordot(av.conj(), kp * f.A[:, None, None], ((0, 1), (0, 1)))
    # the set kept must not split a group of equal levels: try the widest gaps first and take the first whose lowest rates are right
    for c in order:
        P, E, Qh = la.svd(M[:c, :c]); off = float(abs(np.sort(E)[:4] - lv[:4]).max() * s.R)
        if off < .1: break
    return (U[:, :, :c] @ Qh.conj().T).astype(np.complex64), (W[:, :, :c] @ P).astype(np.complex64), E * s.R, off, float(lv[c - 1] * s.R)
def sea(net, n, m, want, steps=1):
    global S
    s = Film(net, 0., n); S = (s, m, want); f = s.f; qi = np.array(STEP[net]) * steps; q = qi @ s.B / m; ax = int(np.argmax(abs(q))); assert abs(np.delete(q, ax)).max() < 1e-9 * abs(q[ax]); idx = list(itertools.product(range(m), repeat=3)); mass = f.mass[:, None, None]
    first = [i for i in idx if i <= tuple(m - 1 - x for x in i)]
    with Pool(4) as p: got = dict(zip(first, p.map(states, first, chunksize=1)))
    st = {}; t = lambda z: np.stack([-z[:, 1].conj(), z[:, 0].conj()], 1)
    for i in idx:
        if i in got: st[i] = got[i][:3]
        else: a, b, E = got[tuple(m - 1 - x for x in i)][:3]; st[i] = (t(b), t(a), E)             # the wave run backward: spin turned over, conjugate
    top = min(x[4] for x in got.values()); cuts = [round(top / x, 3) for x in (4.2, 3.6, 3.1, 2.7)]; res = np.zeros((4, 3)); eq = (np.exp(1j * s.x @ q)[:, None, None] * mass).astype(np.complex64)
    el = lambda x, z: x.reshape(-1, x.shape[2]).conj().T @ z.reshape(-1, z.shape[2])
    for i in idx:
        a, b, E = st[i]; a1, b1, E1 = st[tuple((np.array(i) + qi) % m)]; r = abs(.5 * (el(a1, a * eq) - el(b1, b * eq))) ** 2
        for c, cut in enumerate(cuts):
            ea, eb = E[None], E1[:, None]; res[c, 0] += 2 * (r * np.exp(-(ea / cut) ** 2 - (eb / cut) ** 2) / (ea + eb)).sum()
    res /= m ** 3; V = s.V / s.R ** 3; Q = float(np.linalg.norm(q) * s.R); Br = s.B * s.R; kap = .25 * float(np.linalg.norm(Br, axis=1).min()); fi = (5, 7) if m > 6 else (8, 11); one, f1, f2 = ref(m, Br, qi, 1, kap), ref(m, Br, qi, fi[0], kap), ref(m, Br, qi, fi[1], kap); exact = f2 + (f2 - f1) / ((fi[1] / fi[0]) ** 3 - 1); corr = exact - one; fe = 4 * PI * U0 / V / Q ** 2
    tail = 4 * PI * U0 * (s.area / s.V * s.R) * (2 / 3) * math.sqrt(2 * PI) / (16 * PI)             # what a flat surface has beyond the cut-off, times the cut-off
    out = [dict(cut=c, electric=float((r[0] + corr[0]) * fe), electric_with_tail=float((r[0] + corr[0]) * fe + tail / c)) for c, r in zip(cuts, res)]
    return dict(net=net, grid=n, points=len(s.x), m=m, waves=want, steps=steps, qR=Q, top=top, mismatch=max(x[3] for x in got.values()), correction=float(corr[0] * fe), reference_error=float((f2 - f1)[0] * fe), results=out)
if __name__ == "__main__":
    a = sys.argv[1:]; t = time.time(); r = sea(a[0], *[int(x) for x in a[1:]]); r["seconds"] = time.time() - t; json.dump(r, open("sea_" + "_".join(a) + ".json", "w"), indent=1); print("_".join(a), "points", r["points"], "q %.3f top %.1f mismatch %.3f  %.0fs" % (r["qR"], r["top"], r["mismatch"], r["seconds"]), "corr", np.round(r["correction"], 4), np.round(r["reference_error"], 5)); [print("  cut %.2f  electric %.4f  with the tail %.4f" % tuple(x.values())) for x in r["results"]]
