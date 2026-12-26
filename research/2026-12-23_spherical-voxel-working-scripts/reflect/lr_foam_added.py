"""Added after the lines were run. The main question in three dimensions: a foam 16 voxel layers deep, started 20 per cent uneven, whose steady counter-pull is eased a little in a broad hump, as beside a mass.

Eased by the same share on walls and seams: do they go up together? Eased on the walls alone: what then? Each part is compared with what is asked for at its own place."""
from lr_foam_lib import *
from scipy.optimize import minimize


def eased(M=8, top=.1, on="both", seed=7, n=(4, 4, 1), rough=.2, places=False):
    f = Foam(1, 1, M); T = [f.turn(k) for k in f.grid(n)]; e0, pc, pl = f.hum(np.zeros(f.nw), np.zeros(f.ns), T, True); H = f.box[2]; ask = lambda z: top * .5 * (1 + np.cos(2 * np.pi * (z - H / 2) / H))
    zw, zs = f.wall_at[:, 2], f.seam_at[:, 2]; aw, as_ = ask(zw), ask(zs); v0 = rough * np.random.default_rng(seed).normal(size=f.nw + f.ns)
    if on == "both": pull = np.concatenate([pc * np.exp(-aw), pl * np.exp(-as_)])
    else: pull = np.concatenate([pc * (1 - (aw - pc @ aw / pc.sum())), pl])                       # walls only; the mean is taken off, or the overall value of the ohms, which nothing holds, would run away

    def g(v):
        e, a, b = f.hum(v[:f.nw], v[f.nw:], T, True); return e + pull @ v, pull - np.concatenate([a, b])
    r = minimize(g, v0, jac=True, method="L-BFGS-B", options=dict(maxiter=400, maxcor=60, ftol=1e-15, gtol=1e-9)); lc, ll = r.x[:f.nw], r.x[f.nw:]; free = .5 * ((ll - as_).mean() - (lc - aw).mean()) if on == "both" else 0.; lc, ll = lc + free, ll - free
    if places: return zw, zs, v0[:f.nw], v0[f.nw:], lc, ll, aw, as_
    out = {"steps downhill": r.nit, "slope left": float(np.abs(g(r.x)[1]).max()), "hum per voxel less that of the even foam": (f.hum(lc, ll, T) - e0) / f.nv, "store of the even counter-pull per voxel": float(pc @ lc + pl @ ll) / f.nv}
    out["paid by what eases the pull, per voxel"] = out["hum per voxel less that of the even foam"] + out["store of the even counter-pull per voxel"]
    if on == "both": out.update({"asked for at the top (ln)": top, "walls less what is asked for at their place, largest": float(np.abs(lc - aw).max()), "seams less what is asked for at theirs, largest": float(np.abs(ll - as_).max()), "unevenness at the start": rough})
    else: out.update({"asked for at the top, walls (ln)": top, "walls, least and most": [lc.min(), lc.max()], "seams, least and most": [ll.min(), ll.max()]})
    return out


if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(2) as ex:
        a, b = ex.submit(eased), ex.submit(eased, on="walls", rough=0.); save("foam_added", {"pull eased on walls and seams by the same share": a.result(), "eased on the walls alone": b.result()})
