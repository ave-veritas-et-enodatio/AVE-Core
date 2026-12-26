"""Added after the lines were run, second part of the weak point: how stiff has a voxel to be, does light that is sent in tip away in every build, and what does an even push do when the prestrain is stiff?"""
from lr_build import *
from scipy.optimize import minimize
from scipy.sparse.linalg import LinearOperator, eigsh


def softest(rule, box=(2, 2, 2), n=2, pattern=False):
    """Lowest second derivative of the hum over all patterns that repeat with the box, for each wall (gap build) or voxel (voxel build), against the square of the change of ln t. A holder on each has to be stiffer than minus that."""
    f = Foam(*box); T = [f.turn(k) for k in f.grid(n)]; N = f.nw if rule == "gap" else f.nv

    def slope(t):
        lc, ll = shift(f, rule, t, t); _, pc, pl = f.hum(lc, ll, T, True); z = np.exp(t); g = np.zeros(N)
        if rule == "gap": g += pc; np.add.at(g, f.cols, -pl[f.rows] / 3 * z[f.cols] / np.exp(ll)[f.rows])
        else:
            for i in range(2): np.add.at(g, f.wall_ends[:, i], pc / 2 * z[f.wall_ends[:, i]] / np.exp(-lc))
            for i in range(3): np.add.at(g, f.seam_vox[:, i], -pl / 3 * z[f.seam_vox[:, i]] / np.exp(ll))
        return g
    h = 1e-3; A = LinearOperator((N, N), matvec=lambda v: (slope(h * np.ravel(v)) - slope(-h * np.ravel(v))) / (2 * h), dtype=float)
    lo, vec = eigsh(A, k=3, which="SA", tol=1e-7); hi = eigsh(A, k=1, which="LA", tol=1e-5)[0]
    if pattern: return f, T, lo[0], vec[:, 0]
    return {"lowest three": lo, "highest": hi, "even way": float(np.ones(N) @ A.matvec(np.ones(N)) / N), "of the lowest, mean over the kind (six-sided, four-sided)": [float(np.sum(vec[:, 0][f.kind == k] ** 2)) for k in (0, 1)] if rule == "gap" else None}


def sent_in(rule, tries=20, x=.2):
    """Rate of the two longest waves of a box of 8 layers that is uneven from place to place: change against the even box, over the mean square of the unevenness."""
    f = Foam(2, 2, 4); k = np.array([0, 0, .05 / f.box[2]]); T = f.turn(k); rng = np.random.default_rng(12); w0 = f.modes(k)[0][f.nv:f.nv + 2].mean(); v = []
    for _ in range(tries):
        d = []
        t = rng.normal(size=f.nw if rule == "gap" else f.nv)
        for s in (x, -x):
            if rule == "free": lc, ll = -s * t[f.wall_ends].mean(1), s * t[f.seam_vox].mean(1)
            else: lc, ll = shift(f, rule, s * t, s * t)
            B = np.exp(-ll / 2)[:, None] * T * np.exp(-lc / 2)[None]; d.append(np.sort(np.linalg.svd(B, compute_uv=False))[f.nv:f.nv + 2].mean() / w0 - 1)
        v.append(np.mean(d) / x ** 2)
    return [int(sum(e < 0 for e in v)), tries, float(np.mean(v)), float(max(v))]


def push(k, M=8, ask=.1, on="both", rough=.2, seed=7, n=(3, 3, 1), places=False):
    """The foam with a hump again, its pulls following the law with k. The pull is eased so that an even foam would rise by `ask` at the top."""
    f = Foam(1, 1, M); T = [f.turn(q) for q in f.grid(n)]; e0, pc, pl = f.hum(np.zeros(f.nw), np.zeros(f.ns), T, True); H = f.box[2]; g0 = lambda z: ask * .5 * (1 + np.cos(2 * np.pi * (z - H / 2) / H)); zw, zs = f.wall_at[:, 2], f.seam_at[:, 2]
    aw, as_ = g0(zw), g0(zs); P = np.concatenate([pc * np.exp(-(1 + k) * aw), pl * np.exp(-(1 + k) * as_ * (on == "both"))]); v0 = rough * np.random.default_rng(seed).normal(size=f.nw + f.ns)

    def g(v):
        e, a, b = f.hum(v[:f.nw], v[f.nw:], T, True); return e + store(P, v, k), P * np.exp(k * v) - np.concatenate([a, b])
    r = minimize(g, v0, jac=True, method="L-BFGS-B", bounds=[(-4, 4)] * len(v0), options=dict(maxiter=600, maxcor=60, ftol=1e-15, gtol=1e-10)); lc, ll = r.x[:f.nw], r.x[f.nw:]
    if np.abs(r.x).max() > 3.99: return {"runs away until I stop it at +-4 (ln): walls least and most, seams least and most": [lc.min(), lc.max(), ll.min(), ll.max()], "energy less than in the even foam, per voxel": (r.fun - e0) / f.nv, "steps": r.nit}
    if places: return zw, zs, v0[:f.nw], v0[f.nw:], lc, ll, aw, as_
    A = np.stack([np.ones(f.nw), aw / ask], 1); B = np.stack([np.ones(f.ns), as_ / ask], 1); a, b = np.linalg.lstsq(A, lc, rcond=None)[0], np.linalg.lstsq(B, ll, rcond=None)[0]; P0 = np.concatenate([pc, pl])
    ledger = [(f.hum(lc, ll, T) - e0) / f.nv, store(P0, r.x, k) / f.nv]
    return {"asked at the top (ln)": ask, "rise at the top against far away, walls and seams": [a[1], b[1]], "far away, walls and seams": [a[0], b[0]], "largest miss from the hump's own shape": [float(np.abs(lc - A @ a).max()), float(np.abs(ll - B @ b).max())], "steps, slope left": [r.nit, float(np.abs(g(r.x)[1]).max())], "per voxel: hum, store of the even prestrain, paid by what eases it": ledger + [sum(ledger)]}


def zigzag(k, S=np.linspace(-.3, .3, 25), N=120):
    """Chain, ohms up and down by turns: hum and prestrain together, in share of the hum."""
    z = np.where(np.arange(N) % 2 == 0, 1., -1.); e0, pc, pl = hum(np.zeros(N), np.zeros(N), True); return [[s, (hum(-s * z, s * z) - e0 + store(pc, -s * z, k) + store(pl, s * z, k)) / e0] for s in S]


if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as ex:
        a = {(r, b): ex.submit(softest, r, b, m) for r in ("gap", "voxel") for b, m in (((2, 2, 2), 2), ((3, 3, 3), 1))}; b = {r: ex.submit(sent_in, r) for r in ("free", "gap", "voxel")}
        c = {(k, M, on): ex.submit(push, k, M, on=on) for k, M, on in ((0., 8, "both"), (.1, 8, "both"), (1., 8, "both"), (1., 12, "both"), (1., 8, "walls"), (-.1, 8, "both"))}; d = {k: ex.submit(zigzag, k) for k in (-1., 0., 1.)}
        save("build_added", {"softest": {"%s, %d voxels" % (r, 2 * b[0] ** 3): v.result() for (r, b), v in a.items()}, "light sent in: runs slower, of, mean change of rate over the mean square, highest": {r: v.result() for r, v in b.items()},
                             "even push": {"k = %+.1f, %d layers, eased on %s" % (k, 2 * M, on): v.result() for (k, M, on), v in c.items()}, "zigzag of the ohms on the chain, hum and prestrain over the hum, at s = 0.3": {"k = %+.0f" % k: v.result()[-1][1] for k, v in d.items()}})
