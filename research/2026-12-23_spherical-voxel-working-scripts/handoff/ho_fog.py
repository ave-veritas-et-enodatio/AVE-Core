"""Q2728, Q2730 (next level), Q2731 and Q2732: long waves on uneven foams with the triangle's strengths, for three rules. Writes out/fog_<kind>.json.

stop       ends at corners, tie of strength 1 by area over gap, stores by room (rule 2 of section 9UB)
through    no stop, times on the seams by their length (a third of it, so that long waves run at light's speed), quarter turn
ticks      no stop, all seams one tick alike, the same in every box (TICK, from foams of 2,000 voxels)

Halves are taken as in section 3e of the test note, tau_x for what ties them and tau_y for the way they run: E u = tau_y (k.spin) u on the longest waves.
With the corner equation D(E) = 0 written out to second order in the wave number, a wave k goes over into a wave k' of the same level with the amplitude
  first order   sum over seams of w {tau_x [(k.l)(k'.l) - E^2 t^2]/2 - i E t tau_z (n.spin)(k'-k).l / 2}      (through; l the way along the seam, t its time)
                sum over seams of tie x tau_x (k.l)(k'.l)                                                       (stop)
  second order  - <what k' leaves over at the corners| D(0)^-1 |what k leaves over>
over the box's room. What differs from box to box without memory throws a wave off: 1/way = W k^6 / 6 pi (lengths in s), W = 6 x voxels x <sum over both kinds of wave of
|amplitude|^2> for k and k' of length one, over all directions. For `ticks` the first order in k does not add up to the same in every box, and k^4 takes the lead."""
import json
import os
import sys
import time
from multiprocessing import Pool

import ho_net as ho
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

K = lambda t, s: np.kron(t, s)
AX = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 0], [1, 0, 1], [0, 1, 1], [1, 1, 1], [1, -1, 1], [-1, 1, 1], [1, 1, -1]], float)
AX /= np.linalg.norm(AX, axis=1)[:, None]
KIND = np.array(["edge"] * 3 + ["face"] * 3 + ["body"] * 4)
TXS, TZN = K(ho.TX, ho.S0), np.array([K(ho.TZ, s) for s in ho.SIG])
TYN = np.array([K(ho.TY, s) for s in ho.SIG])
TICK = dict(evened=1 / 7.526, fell=1 / 7.602, kelvin=1 / 6.734772289856239)
SX, S1 = sp.csr_matrix(TXS), sp.identity(4)


def parts(net, name):
    """tie of each seam, time of each seam (nought with a stop), store of each corner that is not on its seams"""
    w, l = net["w"], net["length"]
    if name == "stop":
        return 0.5 * net["cube"] * w / l, np.zeros_like(l), net["room"]
    t = l / 3 if name == "through" else np.full_like(l, TICK[net["kind"]])
    return 0.5 * w, t, np.zeros(net["N"])


def flat(net, tie):
    """B, 2N x 2N, not over the stores: D(0) = [[0, B+], [B, 0]]"""
    R = dict(w=net["w"], t=tie, store=np.ones(net["N"]))
    return ho.table(net, R)


def amplitude(net, name):
    """C_ij, 4 x 4 on (half, up or down), per room of the box: amplitude = k'_i k_j C_ij + the part with k'-k, C'_ij"""
    a, b, N, w, l, n = net["a"], net["b"], net["N"], net["w"], net["length"], net["n"]
    tie, t, store = parts(net, name)
    way = l[:, None] * n
    nT = np.einsum("ei,ihg->ehg", n, TYN)                                                      # tau_y n.spin
    nZ = np.einsum("ei,ihg->ehg", n, TZN)
    # what the wave k leaves over at each corner, for k along j; E u = tau_y spin_j u
    R = np.zeros((3, N, 4, 4), complex)
    for j in range(3):
        for c, s in ((a, 1), (b, -1)):
            x = -1j * (tie * s * way[:, j])[:, None, None] * TXS + 0.5 * (w * way[:, j])[:, None, None] * nT              # s x s = 1 for the run
            x = x - 0.5 * (w * t)[:, None, None] * ((np.eye(4) + s * nZ) @ TYN[j])
            np.add.at(R[j], c, x)
        R[j] -= store[:, None, None] * TYN[j]
    e = np.kron(np.ones((N, 1)) / np.sqrt(N), ho.S0)
    B = flat(net, tie)
    scale = abs(B.diagonal()).mean()
    lu = ho.factor(B + 1e-9 * scale * sp.identity(2 * N))
    clean = lambda y: y - e @ (e.T @ y)
    C = np.zeros((3, 3, 4, 4), complex)
    Y = []
    for j in range(3):
        up, dn = R[j][:, :2].reshape(2 * N, 4), R[j][:, 2:].reshape(2 * N, 4)
        # D y = r:  B+ y_dn = r_up,  B y_up = r_dn
        yd = clean(lu.solve(clean(up).astype(complex), trans="H"))
        yu = clean(lu.solve(clean(dn).astype(complex)))
        Y.append(np.concatenate([yu.reshape(N, 2, 4), yd.reshape(N, 2, 4)], 1))
    for i in range(3):
        for j in range(3):
            C[i, j] = -np.einsum("chg,chf->gf", R[i].conj(), Y[j])
    Q = np.einsum("e,ei,ej->ij", (tie if name == "stop" else 0.5 * w), way, way)
    C += Q[:, :, None, None] * TXS
    same = -0.5 * (w * t ** 2).sum() * TXS                                                       # times E^2 = k^2
    G = -0.5j * np.einsum("e,ei,ej->ij", w * t, way, n)                                         # E (k'-k)_i tau_z spin_j
    sums = np.array([R[j].sum(0) for j in range(3)])                                            # first order in k: has to be nought
    V = net["V"]
    return C / V, same / V, G / V, float(abs(sums).max() / V)


def waves(kh):
    """the two waves with E = +|k|: tau_y = +1 with spin along k, tau_y = -1 with spin against"""
    th, ph = np.arccos(np.clip(kh[..., 2], -1, 1)), np.arctan2(kh[..., 1], kh[..., 0])
    p = np.stack([np.cos(th / 2) + 0j, np.exp(1j * ph) * np.sin(th / 2)], -1)
    m = np.stack([-np.exp(-1j * ph) * np.sin(th / 2), np.cos(th / 2) + 0j], -1)
    y = np.array([[1, 1j], [1, -1j]]) / np.sqrt(2)
    return np.stack([np.einsum("h,...s->...hs", y[0], p), np.einsum("h,...s->...hs", y[1], m)], -3).reshape(kh.shape[:-1] + (2, 4))


def cloud(C, S, G, voxels, m=3000):
    """W from many boxes, less their mean"""
    rng = np.random.default_rng(3)
    k, q = rng.standard_normal((2, m, 3))
    k /= np.linalg.norm(k, axis=1)[:, None]
    q /= np.linalg.norm(q, axis=1)[:, None]
    C, S, G = C - C.mean(0), S - S.mean(0), G - G.mean(0)
    u, v = waves(q).conj(), waves(k)
    A = np.einsum("pi,pj,pxs,bijst,pyt->bpxy", q, k, u, C, v, optimize=True) + np.einsum("pxs,bst,pyt->bpxy", u, S, v, optimize=True)
    A += np.einsum("pi,bij,pxs,jst,pyt->bpxy", q - k, G, u, TZN, v, optimize=True)
    per = 6 * voxels * (abs(A) ** 2).sum(2).mean((1, 2)) * len(C) / (len(C) - 1)
    return float(per.mean()), float(per.std(ddof=1) / np.sqrt(len(C)))


# ---------------------------------------------------------------- levels at a small twist of phase

def D(net, name, E, k):
    a, b, N, w, l, n = net["a"], net["b"], net["N"], net["w"], net["length"], net["n"]
    tie, t, store = parts(net, name)
    ph = np.exp(1j * l * (n @ k)) / np.cos(E * t)
    ns = np.einsum("ei,ist->est", n, ho.SIG)
    J = -np.einsum("e,hg->ehg", tie * ph, TXS) - 0.5j * np.einsum("e,hg,est->ehsgt", w * ph, ho.TY, ns).reshape(-1, 4, 4)
    tan = 0.5 * w * np.tan(E * t)
    H = np.zeros((N, 4, 4), complex)
    H -= (E * store)[:, None, None] * np.eye(4)
    nZ = np.einsum("ei,ihg->ehg", n, TZN)
    for c, s in ((a, 1), (b, -1)):
        np.add.at(H, c, tie[:, None, None] * TXS - tan[:, None, None] * (np.eye(4) + s * nZ))
    h, g = np.meshgrid(range(4), range(4), indexing="ij")
    blk = lambda c, d, X: (X.ravel(), ((4 * c[:, None, None] + h).ravel(), (4 * d[:, None, None] + g).ravel()))
    i = np.arange(N)
    x = [blk(a, b, J), blk(b, a, J.conj().transpose(0, 2, 1)), blk(i, i, H)]
    return sp.csc_matrix((np.concatenate([y[0] for y in x]), (np.concatenate([y[1][0] for y in x]), np.concatenate([y[1][1] for y in x]))), shape=(4 * N, 4 * N))


def slope(net, name, E, V):
    """- dD/dE on the vectors V, by a small step"""
    h = 1e-5
    return (V.conj().T @ ((D(net, name, E - h, slope.k) - D(net, name, E + h, slope.k)) @ V)) / (2 * h)


def level(net, name, k, guess=None, steps=4):
    """the two levels E near |k| that belong to the even wave: roots of D(E) by subspace iteration from the even waves"""
    N = net["N"]
    slope.k = np.asarray(k, float)
    E = float(np.linalg.norm(k)) if guess is None else guess
    kh = slope.k / np.linalg.norm(slope.k)
    V = np.kron(np.ones((N, 1)) / np.sqrt(N), waves(kh).T)                                       # both waves with E = +|k|
    for _ in range(steps):
        M = D(net, name, E, slope.k)
        lu = spla.splu(M + 1e-9 * abs(M.diagonal()).mean() * sp.identity(4 * N), permc_spec="MMD_AT_PLUS_A", diag_pivot_thresh=0.01, options=dict(SymmetricMode=True))
        for _ in range(3):
            V = np.linalg.qr(lu.solve(V))[0]
        m, z = V.conj().T @ (M @ V), slope(net, name, E, V)
        dE = np.linalg.eigvals(np.linalg.solve(z, m)).real
        E = E + dE.mean()
        if abs(dE).max() < 1e-11:
            break
    return E + np.sort(dE - dE.mean())


def job(a):
    kind, vox, seed, what = a
    net = ho.foam(kind, vox, seed)
    out = dict(kind=kind, voxels=net["voxels"], corners=net["N"], cube=net["cube"])
    for name in ("stop", "through"):
        C, S, G, off = amplitude(net, name)
        out[name] = dict(C=C, S=S, G=G, off=off)
    # one tick alike: store of a corner w's share, at the longest waves of the box
    w, V = net["w"], net["V"]
    tick = 0.5 * w * V / w.sum()
    m = np.zeros(net["N"])
    np.add.at(m, net["a"], tick), np.add.at(m, net["b"], tick)
    by = 0.5 * w * net["length"] / 3
    q = np.zeros(net["N"])
    np.add.at(q, net["a"], by), np.add.at(q, net["b"], by)
    g = np.array([x for x in np.ndindex(3, 3, 3)]) - 1
    q2 = (g ** 2).sum(1)
    g, q2 = g[(q2 > 0)], q2[q2 > 0]
    F = np.exp(-2j * np.pi / net["side"] * net["place"] @ g.T)
    out["ticks"] = {s: [float((abs(F[:, q2 == s].T @ x) ** 2).mean() / V) for x in (m, q, net["room"])] for s in (1, 2)}
    if what:
        ks = 0.1 / net["cube"]
        out["b"] = {name: [(1 - (level(net, name, ks * d).mean() / ks) ** 2) / 0.1 ** 2 for d in (AX if net["N"] < 500 else AX[[0, 3, 6, 7]])] for name in ("stop", "through")}
        k0 = 1e-3 / net["cube"]
        out["speed"] = {name: float(level(net, name, k0 * AX[6]).mean() / k0) for name in ("stop", "through")}
        out["speed"]["ticks"] = float(level(net, "ticks", k0 * AX[6], guess=k0 * V / w.sum() / TICK[kind]).mean() / k0)
        out["speed"]["by sum"] = float(V / w.sum() / TICK[kind])
    return out


if __name__ == "__main__":
    t = time.time()
    part = sys.argv[1] if len(sys.argv) > 1 else "evened"
    PLAN = {64: (48, 12), 125: (24, 0), 216: (12, 0)}
    if part == "kelvin":
        PLAN = {54: (1, 1)}
    jobs = [(part, vox, s, s < few) for vox, (many, few) in PLAN.items() for s in range(many)]
    with Pool(2) as p:
        got = p.map(job, jobs, chunksize=1)
    res = {}
    for vox, (many, few) in PLAN.items():
        g = [x for x in got if x["voxels"] == vox]
        cube = float(np.mean([x["cube"] for x in g]))
        row = dict(corners=float(np.mean([x["corners"] for x in g])), cube=cube)
        for name in ("stop", "through"):
            row[name] = dict(first_order_adds_up_to=max(x[name]["off"] for x in g))
            if many > 1:
                W, pm = cloud(np.array([x[name]["C"] for x in g]), np.array([x[name]["S"] for x in g]), np.array([x[name]["G"] for x in g]), vox)
                row[name].update(W=W, W_pm=pm, w0_corner=W / cube ** 5)
            if few:
                b = np.array([x["b"][name] for x in g if "b" in x])
                names = KIND if b.shape[1] == len(KIND) else KIND[[0, 3, 6, 7]]
                by = np.stack([b[:, names == q].mean(1) for q in ("edge", "face", "body")], 1)
                m = by @ np.array([10, 16, 9]) / 35
                row[name].update(b=float(m.mean()), b_pm=float(m.std(ddof=1) / np.sqrt(len(m))) if len(m) > 1 else 0.0, by_way=by.mean(0).tolist())
        for i, name in enumerate(("ticks", "by length", "room")):
            row[f"longest waves, store {name}"] = [float(np.sqrt(np.mean([x["ticks"][s][i] for x in g]))) for s in (1, 2)]
        if few:
            for name in ("stop", "through", "ticks"):
                v = np.array([x["speed"][name] for x in g if "speed" in x])
                row[f"speed {name}"] = [float(v.mean()), float(v.max() - v.min())]
            row["speed ticks off its sum"] = max(abs(x["speed"]["ticks"] / x["speed"]["by sum"] - 1) for x in g if "speed" in x)
        res[vox] = row
        print(part, vox, json.dumps(row), f"{time.time()-t:.0f} s", flush=True)
    json.dump(res, open(os.path.join(ho.OUT, f"fog_{part}.json"), "w"), indent=1)
