"""Q2736, Q2737, Q2739, Q2742, Q2743 on boxes of voxels. Usage: lf_uneven.py own | stages | level. Writes out/own.json, out/stages.json, out/level.json.

own      what stays on the electron's own voxel, voxel by voxel: halves apart by the plain hop, by a row, and tied by rule 2; and the vacuum's own flicker
stages   the push on the weight and on the level for 1 to 12 stages, from box to box
level    the push on the level with many drawings, for the scatter of a push without memory"""
import json
import os
import sys
import time
from multiprocessing import Pool

import lf_box as lb
import numpy as np

sb, E2, OUT = lb.sb, lb.E2, os.path.join(lb.HERE, "out")


def make(kind, n, seed):
    return sb.bubbles(n, seed) if kind == "bubbles" else sb.cubes(n) if kind == "cubes" else sb.kelvin(n)


def own(a):
    """the share of each voxel's own bill, 1/2 V_ii, that an electron at rest keeps: u+ (1 - 2P)_ii u over u+ u, u with both halves alike"""
    kind, n, seed = a
    box = make(kind, n, seed)
    bill = 0.5 * np.diag(box["volt"]) * E2
    out = dict(kind=kind, n=int(box["N"]), bill=[float(bill.mean()), float(bill.std() / bill.mean())])
    p = lb.plain(box)
    # both halves alike: the left half's a_i and the right one's -a_i, each worked by itself
    K = lb.net(box, 0.0)[2]
    N = box["N"]

    def share(M):
        ev, U = np.linalg.eigh(M)
        s = np.where(abs(ev) < 1e-9, 0.0, np.sign(ev))
        S = ((U * s) @ U.conj().T).reshape(N, 2, N, 2)
        return S[np.arange(N), 0, np.arange(N), 0].real
    kept = 0.5 * (share(K) + share(-K))
    out["plain hop"] = dict(kept=float(abs(kept).max()), one_half_alone=float(np.sqrt((p["a"] ** 2).mean())), square=[float(p["square"].mean()), float(p["square"].min())], field=p["field"] * E2, spin=p["off"])
    for r, stages in ((1.0, 1), (0.5, 1), (1.0, 6)):
        g = lb.row_push(box, stages, r)
        out[f"tie {r:g}, stages {stages}"] = dict(c=[float(g["c"].mean()), float(g["c"].min()), float(g["c"].max())], one_half_alone=float(np.sqrt((g["a"] ** 2).mean())),
                                                  kept=float((2 * bill * box["room"] * g["c"]).sum() / (2 * bill * box["room"]).sum()), weight=E2 * g["weight"])
    return out


def stages(a):
    n, seed, Ns = a
    box = sb.bubbles(n, seed)
    got = [lb.row_push(box, N) for N in Ns]
    rec = dict(n=n, seed=seed, stages=list(Ns), weight=[E2 * g["weight"] for g in got], level=[E2 * g["level"] for g in got], c=[float(g["c"].mean()) for g in got], next=[g["next"] for g in got],
               off=max(g["off"] for g in got), left=max(g["left"] for g in got), still=max(g["still"] for g in got))
    if n == 64:
        m = lb.row_push(sb.mirrored(box), 5)
        rec["mirror"] = [E2 * m["weight"], E2 * m["level"]]
    return rec


def level(a):
    n, seed = a
    g = lb.row_push(sb.bubbles(n, 1000 + seed), 4)
    return [E2 * g["level"], E2 * g["weight"], E2 * g["level_parts"][0], E2 * g["level_parts"][1]]


def scatter(v, n):
    v = np.array(v)
    s = v.std(ddof=1) * np.sqrt(n)
    return dict(mean=float(v.mean()), a_voxel=float(s), pm=float(s / np.sqrt(2 * (len(v) - 1))))


if __name__ == "__main__":
    t0, what = time.time(), sys.argv[1]
    with Pool(4) as pool:
        if what == "own":
            jobs = [("bubbles", 64, s) for s in range(24)] + [("cubes", 4, 0), ("cubes", 5, 0), ("kelvin", 2, 0), ("kelvin", 3, 0)]
            got = pool.map(own, jobs, chunksize=1)
            foam = [g for g in got if g["kind"] == "bubbles"]
            print(f"{len(foam)} foams of 64: own voxel's bill {np.mean([g['bill'][0] for g in foam]):.5f} beats, differs by {np.mean([g['bill'][1] for g in foam]):.4f} of itself from voxel to voxel")
            print(f"halves apart, plain hop: kept on the own voxel at most {max(g['plain hop']['kept'] for g in foam):.1e}; one half alone keeps {np.sqrt(np.mean([g['plain hop']['one_half_alone']**2 for g in foam])):.4f};"
                  f" mean square of the count {np.mean([g['plain hop']['square'][0] for g in foam]):.5f}, least {min(g['plain hop']['square'][1] for g in foam):.5f}; its field {np.mean([g['plain hop']['field'] for g in foam]):.5f} beats a voxel")
            for k in ("tie 1, stages 1", "tie 0.5, stages 1", "tie 1, stages 6"):
                print(f"{k}: definiteness mean {np.mean([g[k]['c'][0] for g in foam]):.4f}, from {min(g[k]['c'][1] for g in foam):.4f} to {max(g[k]['c'][2] for g in foam):.4f}; share kept {np.mean([g[k]['kept'] for g in foam]):.4f}; one half alone {np.sqrt(np.mean([g[k]['one_half_alone']**2 for g in foam])):.1e}; push {np.mean([g[k]['weight'] for g in foam]):.6f}")
            for g in got[len(foam):]:
                print(g)
            json.dump(got, open(os.path.join(OUT, "own.json"), "w"), indent=1)
        elif what == "stages":
            jobs = [(125, s, (5, 8)) for s in range(20)] + [(64, s, (1, 2, 3, 4, 5, 6, 8, 10, 12)) for s in range(24)]
            got = pool.map(stages, jobs, chunksize=1)
            rec = []
            for n in (64, 125):
                g = [x for x in got if x["n"] == n]
                for j, N in enumerate(g[0]["stages"]):
                    w, l = scatter([x["weight"][j] for x in g], n), scatter([x["level"][j] for x in g], n)
                    rec.append(dict(n=n, N=N, weight=w, level=l, c=float(np.mean([x["c"][j] for x in g])), next=float(min(x["next"][j] for x in g))))
                    print(f"{n} bubbles, {N:2d} stages: push on the weight {w['mean']:.4e}, uneven by {w['a_voxel']:.2e} +- {w['pm']:.0e} a voxel; on the level {l['mean']:+.2e}, uneven by {l['a_voxel']:.3e} +- {l['pm']:.0e}; c {rec[-1]['c']:.2e}; next level {rec[-1]['next']:.3f}")
                print(f"   checks: off {max(x['off'] for x in g):.0e} left {max(x['left'] for x in g):.0e} still {max(x['still'] for x in g):.0e}")
            f = [x for x in rec if x["n"] == 64]
            print("dB a stage:", " ".join(f"{p['N']}-{q['N']}: {20*np.log10(p['weight']['mean']/q['weight']['mean'])/(q['N']-p['N']):.2f} (uneven {20*np.log10(p['weight']['a_voxel']/q['weight']['a_voxel'])/(q['N']-p['N']):.2f})" for p, q in zip(f[:-1], f[1:])))
            m = [x for x in got if x["n"] == 64]
            j5, j8 = m[0]["stages"].index(5), m[0]["stages"].index(8)
            print("mirror: weight off by", max(abs(x["mirror"][0] / x["weight"][j5] - 1) for x in m), " level sum over difference", max(abs((x["mirror"][1] + x["level"][j5]) / x["level"][j5]) for x in m))
            print("level at 8 stages over 5:", [round(x["level"][x["stages"].index(8)] / x["level"][x["stages"].index(5)], 4) for x in got][:44])
            json.dump(dict(table=rec, all=got), open(os.path.join(OUT, "stages.json"), "w"), indent=1)
        else:
            out = {}
            for n, many in ((64, 200), (125, 80), (216, 32)):
                got = np.array(pool.map(level, [(n, s) for s in range(many)], chunksize=1))
                out[n] = dict(drawings=many, level=scatter(got[:, 0], n), weight=scatter(got[:, 1], n), steady=scatter(got[:, 2], n), moving=scatter(got[:, 3], n), all=got[:, 0].tolist())
                print(n, many, {k: {a: float(f"{b:.3e}") for a, b in out[n][k].items()} for k in ("level", "steady", "moving", "weight")}, f"{time.time()-t0:.0f} s", flush=True)
            json.dump(out, open(os.path.join(OUT, "level.json"), "w"), indent=1)
    print(f"{time.time()-t0:.0f} s")
