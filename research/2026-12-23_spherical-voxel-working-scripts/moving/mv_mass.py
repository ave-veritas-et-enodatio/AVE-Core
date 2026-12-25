"""Q1731: do the electron and light share one slow-down where there are more voxels and each runs slower?

A box of foam with a sag u = u0 cos(q x), q = (1, -1, 0) 2 pi/side. Where the sag is u, there are 1 + 3u times as many bubbles to the box's room, so
that each keeps its own size: own lengths are exp(u) times the box's. Each contact's pace is exp(-u). So
  the electron's hop      own area x pace                    on own rooms
  its second tie          own area over own gap x pace       on own rooms
  its weight              m x pace
  light's store, spring   (own area over gap)/pace, (own line's length over own area) x pace
The twelve lowest running waves go along the three axes, both ways, two kinds each. The sag couples the ways a quarter turn apart in the
plane of q and leaves the pair along z alone. For +u0 and -u0 the twelve levels are brought to the basis of the twelve plain waves; half the difference over u0 and over
the level is the slow-down's matrix. The smooth theory gives it the values +-0.50 (light) and +-0.7071 (a weightless half), four each, and four
noughts. How the extra bubbles are put in: `along q` (middles moved along q), `along x` (moved along x only, to the same crowd), `anew` (thrown again
with the new crowd), `stretched` (no bubble more, each one larger). Writes out/mass.json."""
import itertools
import json
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mv_net as mv                                                                                           # noqa: E402
import numpy as np                                                                                            # noqa: E402
import scipy.sparse as sp                                                                                     # noqa: E402
import scipy.sparse.linalg as spla                                                                            # noqa: E402

cl, fn = mv.cl, mv.fn
SIG = cl.SIG
AXES = [np.array(k, float) for k in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
Q = np.array([1.0, -1.0, 0.0])


def polar(S):
    a, _, b = np.linalg.svd(S)
    return a @ b


def spinors(k, m, r):
    """the two positive levels of a plain wave k: weight m, second tie r k^2/2"""
    M = m + r * (k @ k) / 2
    P = np.einsum("i,ist->st", k, SIG)
    w, v = np.linalg.eigh(np.block([[P, M * np.eye(2)], [M * np.eye(2), -P]]))
    return w[2:], v[:, 2:]


def smooth(k0, m, r, reads=1.0):
    """what the smooth theory gives for the electron's slow-down matrix, on the twelve plain waves (first order in u0). The weight falls by `reads`
    times the sag: 1 if it reads the pace alone, 2 if it read the crowd as well"""
    ks = [k0 * a for a in AXES]
    lev, vec = zip(*[spinors(k, m, r) for k in ks])
    M = np.zeros((12, 12), complex)
    for i, j in itertools.product(range(6), range(6)):
        d = (ks[i] - ks[j]) / k0
        if not (np.allclose(d, Q) or np.allclose(d, -Q)):
            continue
        P = np.einsum("i,ist->st", ks[i] + ks[j], SIG)
        W = (reads * m + 1.5 * r * (ks[i] @ ks[i] + ks[j] @ ks[j]) / 2) * np.eye(2)
        M[2 * i:2 * i + 2, 2 * j:2 * j + 2] = vec[i].conj().T @ (-0.5 * np.block([[P, W], [W, -P]])) @ vec[j]
    return np.linalg.eigvalsh(M) / np.mean(lev), float(np.mean(lev))


def electron(raw, pts, u, k0, m, r=1.0):
    """effective 12 x 12 matrix of the electron's lowest running waves"""
    net = mv.on(raw, "foam")
    a, b = net["a"], net["b"]
    uc, ub = u(pts[a] + raw["e_vec"] / 2), u(pts)
    net = dict(net, area=net["area"] * np.exp(uc), room=net["room"] * np.exp(3 * ub))
    P = cl.bare(net)
    net["gap"] = net["gap"] * np.exp(uc)
    W = 0.5 * r * cl.slope(net) + m * sp.diags(np.exp(-ub))
    N = net["N"]
    A = (P + 1j * sp.kron(W, sp.identity(2))).tocsc()
    lu = spla.splu(A, permc_spec="MMD_AT_PLUS_A", diag_pivot_thresh=0.01, options=dict(SymmetricMode=True))
    op = spla.LinearOperator((2 * N, 2 * N), matvec=lambda v: lu.solve(lu.solve(v, trans="H")), dtype=complex)
    w, V = spla.eigsh(op, k=14, which="LA", tol=1e-9, v0=np.random.default_rng(3).standard_normal(2 * N) + 0j, ncv=48)
    o = np.argsort(-w)
    lev, V = 1 / np.sqrt(w[o]), V[:, o]
    U = (A @ V) / lev                                                        # U = a + ib, V = a - ib
    Phi = np.vstack([(U + V) / 2, (U - V) / 2j])[:, 2:]
    root = np.sqrt(net["room"])
    ref = []
    for ax in AXES:
        _, s = spinors(k0 * ax, m, r)
        wave = root * np.exp(1j * k0 * (pts @ ax))
        for c in range(2):
            ref.append(np.concatenate([np.kron(wave, s[:2, c]), np.kron(wave, s[2:, c])]))
    ref = np.array(ref).T / np.sqrt(root @ root)
    R = polar(ref.conj().T @ Phi)
    return R @ np.diag(lev[2:]) @ R.conj().T, lev, np.linalg.svd(ref.conj().T @ Phi, compute_uv=False).min()


def light(raw, pts, u, k0):
    C, K, ring = mv.light_parts(raw)
    a = raw["e_ends"][:, 0]
    mid = pts[a] + raw["e_vec"] / 2
    place = np.zeros((raw["nf"], 3))
    for c, f in enumerate(raw["ftrip"]):
        place[raw["f_of_t"][:, c]] = raw["x"][:, list(f)].mean(1)
    C = C * np.exp(2 * u(mid))
    K = K * np.exp(-2 * u(place))
    X = sp.diags(1 / np.sqrt(C)) @ ring @ sp.diags(np.sqrt(K))
    G = sp.diags(np.sqrt(C)) @ raw["end"]
    A = (X @ X.T + 3.0 * G @ G.T + 0.05 * k0 ** 2 * sp.identity(raw["ne"])).tocsc()
    lu = spla.splu(A, permc_spec="MMD_AT_PLUS_A", diag_pivot_thresh=0.01, options=dict(SymmetricMode=True))
    op = spla.LinearOperator(A.shape, matvec=lu.solve, dtype=float)
    w, V = spla.eigsh(op, k=15, which="LA", tol=1e-9, v0=np.random.default_rng(3).standard_normal(raw["ne"]), ncv=50)
    o = np.argsort(-w)
    w2, V = 1 / w[o] - 0.05 * k0 ** 2, V[:, o]
    lev, Phi = np.sqrt(np.maximum(w2[3:], 0)), V[:, 3:]
    ref = []
    for ax in AXES:
        for e in AXES[::2]:
            if abs(e @ ax) < 0.5:
                ref.append(np.sqrt(C) * (raw["e_vec"] @ e) * np.exp(1j * k0 * (mid @ ax)))
    ref = np.array(ref).T
    ref = ref @ np.linalg.inv(np.linalg.cholesky(ref.conj().T @ ref)).conj().T
    S = ref.conj().T @ Phi
    R = polar(S)
    return R @ np.diag(lev) @ R.conj().T, np.concatenate([np.sqrt(np.abs(w2[:3])), lev]), np.linalg.svd(S, compute_uv=False).min()


def crowd(n, side, u0, way, base, seed):
    """middles whose number to the box's room is 1 + 3u"""
    kap = 2 * np.pi / side
    if way == "stretched":
        return base
    if way in ("along q", "along x"):
        d = Q / 2 if way == "along q" else np.array([1.0, 0, 0])
        return base - 3 * u0 / kap * np.sin(kap * (base @ Q))[:, None] * d
    rng = np.random.default_rng(90000 + 10 * seed + (u0 > 0))
    pts = np.empty((n, 3))
    have = 0
    while have < n:
        x = rng.random(3) * side
        uu = u0 * np.cos(kap * (x @ Q))
        if rng.random() > (1 + 3 * uu) / (1 + 3 * abs(u0)):
            continue
        if have:
            d = pts[:have] - x
            d -= side * np.round(d / side)
            if (d * d).sum(1).min() < (0.8 * np.exp(-uu)) ** 2:
                continue
        pts[have] = x
        have += 1
    return pts


KINDS = (("light", None, None), ("electron", 0.15, 1.0), ("electron, weak second tie", 0.15, 0.25), ("slow electron", 3.0, 0.25))
U0 = 0.03


def case(job):
    n, seed, way = job
    base, side = mv.throw(n, 300 + seed)
    k0 = 2 * np.pi / side
    H = {}
    for sgn in (1, -1):
        pts = crowd(n, side, sgn * U0, way, base, seed)
        raw = mv.settle(pts, side)

        def u(x, s=sgn):
            return s * U0 * np.cos(k0 * (x @ Q))
        for kind, m, r in KINDS:
            H[sgn, kind] = light(raw, pts, u, k0) if m is None else electron(raw, pts, u, k0, m * k0, r)
    row = dict(n=n, seed=seed, way=way, ks=k0)
    for kind, m, r in KINDS:
        A, B = H[1, kind], H[-1, kind]
        mean = np.trace(A[0] + B[0]).real / 24
        e = np.linalg.eigvalsh((A[0] - B[0]) / (2 * U0 * mean))
        row[kind] = dict(split=e.tolist(), size=float(abs(np.r_[e[:4], e[-4:]]).mean()), least=float(min(-e[3], e[-4])), most=float(max(-e[0], e[-1])),
                         left_alone=float(abs(e[4:8]).max()), level_over_k=float(mean / k0), overlap=float(min(A[2], B[2])),
                         smooth=0.5 if m is None else float(smooth(k0, m * k0, r)[0][-1]))
    return row


if __name__ == "__main__":
    import multiprocessing as mp
    t0 = time.time()
    jobs = [(n, seed, way) for n, seeds in ((4096, 1), (1728, 2), (512, 4)) for seed in range(seeds) for way in ("along q", "along x", "anew", "stretched")]
    rows = []
    with mp.get_context("fork").Pool(4) as pool:
        for row in pool.imap_unordered(case, jobs):
            rows.append(row)
            print(row["n"], row["seed"], row["way"], *[f"{k}: {row[k]['size']:.3f} ({row[k]['least']:.3f} to {row[k]['most']:.3f}; smooth {row[k]['smooth']:.3f})"
                                                       for k, _, _ in KINDS], f"{time.time()-t0:.0f} s", flush=True)
    rows.sort(key=lambda r: (r["n"], r["way"], r["seed"]))
    summ = {}
    for n in (512, 1728, 4096):
        rr = [r for r in rows if r["n"] == n]
        s = dict(ks=rr[0]["ks"])
        for kind, m, r_ in KINDS:
            v = [r[kind] for r in rr]
            s[kind] = dict(size=[min(x["size"] for x in v), float(np.mean([x["size"] for x in v])), max(x["size"] for x in v)],
                           each=[min(x["least"] for x in v), max(x["most"] for x in v)], left_alone=max(x["left_alone"] for x in v), smooth=v[0]["smooth"],
                           by_way={w: float(np.mean([r[kind]["size"] for r in rr if r["way"] == w])) for w in ("along q", "along x", "anew", "stretched")},
                           overlap=min(x["overlap"] for x in v))
        s["ratio"] = {k: [float(min(r[k]["size"] / r["light"]["size"] for r in rr)), float(max(r[k]["size"] / r["light"]["size"] for r in rr)), s[k]["smooth"] / 0.5]
                      for k, _, _ in KINDS[1:]}
        summ[n] = s
    print(json.dumps(summ, indent=1))
    json.dump(dict(u0=U0, rows=rows, summary=summ), open(os.path.join(mv.OUT, "mass.json"), "w"), indent=1)
