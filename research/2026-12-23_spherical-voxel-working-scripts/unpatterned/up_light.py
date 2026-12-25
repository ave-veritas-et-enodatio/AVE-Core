"""Q656, Q657 and the second half of Q663: sheets as they fell.

48, 32 and 16 random sheets with 3.1, 4 and 5 waves to a side of the box: area, handles and bend against the formulas for
random waves of one length; light's settled store for steady fields and between the twelve longest waves; the fog it makes.
Writes light.json. About a minute and a half on four cores.

`up_light.py mixed`, added after the lines were worked: 48, 32 and 16 sheets from waves of many lengths, which forget their
direction within a voxel or two. Writes light_mixed.json.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
from concurrent.futures import ProcessPoolExecutor

import sys

import numpy as np

import up_common as up

KINDS = {"small": (3.1, .12, 40, 48), "middle": (4.0, .08, 52, 32), "large": (5.0, .05, 66, 16)}
MIXED = {"mixed small": (3.0, .3, 46, 48), "mixed middle": (3.83, .3, 60, 32), "mixed large": (4.87, .3, 76, 16)}
SKY = 9.529e-109                    # m^3, what g times a voxel's space has to stay below (section 9EE)
PLANCK = 1.616255e-35


def fallen(kind, seed, grid=None):
    side, width, m, _ = {**KINDS, **MIXED}[kind]
    m = grid or m
    f = (up.mixed_film if kind in MIXED else up.random_film)(side, seed, width)
    s, t = up.mesh_of(f.on_grid(m))
    return f, f.onto(s), t


def one(job):
    kind, seed = job
    f, s, t = fallen(kind, seed)
    A = f.A
    chi, pieces = up.handles(s, t)
    N = -chi / 2
    R = .5 * N ** (-1 / 3)
    fc = up.faces(s, t, A)
    X, n, w, bend = up.on_film(f, s, t)
    S = w.sum()
    q2 = float((abs(f.a) ** 2 * (f.q ** 2).sum(1)).sum() / (abs(f.a) ** 2).sum())        # this sheet's own mean square wave number
    M3, raw, M12, raw12 = up.stores(s, t, A, fc)
    g, r = up.cloudiness(M12, N)
    return dict(kind=kind, seed=seed, corners=len(s), voxels=N, pieces=int(pieces), q2=q2, area=S, bend=float(w @ bend / S * R),
                bend2=float(w @ bend ** 2 / S * R ** 2), g=float(g), rates=r, store=M3, pull=raw,
                store12=[M12.real, M12.imag], pull12=[raw12.real, raw12.imag])


def fog_from_steady(rows, key):
    """g from the 3 x 3 store of whole boxes: a third of the voxels times the mean square stray of its entries"""
    M = np.array([r[key] for r in rows])
    N = np.array([r["voxels"] for r in rows])
    own = M / (np.trace(M, axis1=1, axis2=2) / 3)[:, None, None] - np.eye(3)            # each box against its own mean
    return float((N * (own ** 2).sum((1, 2))).mean() / 3)


def bend_formula(f):
    """Root mean square bend over the film where a random sum of f's waves is nought, for the lengths of wave that f has: the
    published way of averaging, worked for this by hand. For one length of wave it is q / sqrt(30)."""
    q2 = (f.q ** 2).sum(1)
    m2, m4 = q2.mean(), (q2 ** 2).mean()
    return np.sqrt(.25 * (8 / 15 * m4 - 4 / 9 * m2 ** 2) * 1.5 / m2)


def summary(rows):
    out = {}
    for kind in {r["kind"]: 0 for r in rows}:
        r = [q for q in rows if q["kind"] == kind]
        if not r:
            continue
        N, S, q2 = (np.array([q[k] for q in r]) for k in ("voxels", "area", "q2"))
        l2 = q2 / 3
        rates = np.array([q["rates"] for q in r])
        own = rates / rates.mean(1, keepdims=True) - 1
        M, T = np.array([q["store"] for q in r]), np.array([q["pull"] for q in r])
        g = np.array([q["g"] for q in r])
        bend = np.array([q["bend"] for q in r])
        out[kind] = dict(
            sheets=len(r), voxels=float(N.mean()), corners=float(np.mean([q["corners"] for q in r])),
            in_one_piece=int(sum(q["pieces"] == 1 for q in r)),
            area_over_formula=float((S / (2 / np.pi * np.sqrt(l2))).mean()),
            handles_over_formula=float((N / (l2 ** 1.5 / (4 * np.pi ** 2))).mean()),
            pieces=float(np.mean([q["pieces"] for q in r])),
            bend_rms=float(np.sqrt(np.mean([q["bend2"] for q in r]))),
            bend_rms_err=float(np.std([q["bend2"] for q in r]) / np.sqrt(len(r)) / 2 / np.sqrt(np.mean([q["bend2"] for q in r]))),
            bend_over_formula=float(np.sqrt(np.mean([q["bend2"] / (.25 * q["voxels"] ** (-2 / 3)) for q in r] / (q2 / 30)))),
            spread=float(np.sqrt((own ** 2).mean())), g=float(g.mean()), g_err=float(g.std() / np.sqrt(len(g))),
            g_low=float(g.min()), g_high=float(g.max()),
            g_steady=fog_from_steady(r, "store"), g_steady_pull=fog_from_steady(r, "pull"),
            store_over_pull=float((np.trace(M, axis1=1, axis2=2) / np.trace(T, axis1=1, axis2=2)).mean()),
            store_over_pull_range=[float(x) for x in np.percentile(np.trace(M, axis1=1, axis2=2) / np.trace(T, axis1=1, axis2=2), [0, 100])],
            mean_bend_rms=float(np.sqrt((bend ** 2).mean())), voxels_times_bend2=float((N * bend ** 2).mean()),
            voxels_times_bend2_err=float((N * bend ** 2).std() / np.sqrt(len(r))))
    if len(out) > 1:
        x = np.log([a["voxels"] ** (1 / 3) for a in out.values()])
        y = np.log([a["spread"] for a in out.values()])
        w = np.sqrt([a["sheets"] for a in out.values()])
        out["power"] = float(np.polyfit(x, y, 1, w=w)[0])
        g = list(out.values())[2]["g"]
        out["cube"] = dict(g=g, meters=(SKY / g) ** (1 / 3), over_planck=(SKY / g) ** (1 / 3) / PLANCK)
    return out


if __name__ == "__main__":
    mixed = sys.argv[1:] == ["mixed"]
    use = MIXED if mixed else KINDS
    jobs = [(k, i + 1) for k in reversed(use) for i in range(use[k][3])]
    with ProcessPoolExecutor(4) as pool:
        rows = list(pool.map(one, jobs))
    rows.sort(key=lambda r: list(use).index(r["kind"]))
    res = summary(rows)
    if not mixed:
        for k, (side, width, _, _) in KINDS.items():               # added after: the bend for the band of lengths each box can hold
            f = up.random_film(side, 1, width)
            m2 = (f.q ** 2).sum(1).mean()
            res[k]["bend_for_the_band"] = float(bend_formula(f) * .5 * ((m2 / 3) ** 1.5 / (4 * np.pi ** 2)) ** (-1 / 3))
    for k, a in res.items():
        print(k, a)
    slim = [{k: v for k, v in r.items() if k not in ("store12", "pull12")} for r in rows]
    up.save("light_mixed.json" if mixed else "light.json", dict(summary=res, sheets=slim))
