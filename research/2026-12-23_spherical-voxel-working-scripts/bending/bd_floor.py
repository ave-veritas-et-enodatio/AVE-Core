"""Added after an independent check (its first point): what does a slide cost a foam that goes on lying as it fell, whatever its voxels do?

If the foam's statistics stay the same while space slides, then for every function phi of the places the mean of its change is nought: carried along
evenly it changes by p, by the voxels' own moves v by g.v, and <p + g.v> = 0. The least cost under a few of these conditions is a floor for every rule
of motion that keeps them all. With the cost C/2 + c.v + v.M.v/2 for a slide at the rate one and moves v, the floor is
    <C - c.M^-1.c> + b.S^-1.b,    b = <p - g.M^-1.c>,  S = <g.M^-1.g>        (*standard*, least cost under conditions).
The first part is the easiest road of all, on which nothing is asked of the foam. The weights S^-1.b are fitted on one half of the foams and used on
the other, so that chance does not raise the floor. All costs are those of bd_slide.py, small walls by themselves with whole lines.

The functions phi: for each of the five ways G to slide a sum over pairs, walls or seams of (direction . G . direction) times a function of the pair's
distance, of the wall's area and gap, or of the seam's length and its triangle's area. All of them go to nought with the wall or the seam, so they do not
jump when neighbors change. (Area times gap and length times triangle are left out: with these directions both sums are nought on every foam.) For
points strewn by plain chance even motion keeps the statistics, so there <p> has to be nought: that is the check.

bd_floor.py foams [a] [processes]      writes out/floor_<a>.json
bd_floor.py check                      slopes and changes of all functions against plain differences"""
import json
import os
import sys
import time
from multiprocessing import Pool

import bd_lib as bd
import numpy as np

sys.path.insert(0, os.path.join(bd.HERE, "..", "holdtime"))
import ht_lib as ht                                                                                           # noqa: E402
from bd_slide import WAYS                                                                                     # noqa: E402

wh, N = bd.wh, 64
SHELLS = (0.8, 0.87, 0.95, 1.05, 1.18, 1.33, 1.5, 1.7, 1.95)
WIDTHS = (0.06, 0.12, 0.2, 0.35, 0.6)


def pair_functions(x, side):
    """for each shell: the value's change under each slide (p) and its slopes with the places (g)"""
    i, j = np.triu_indices(len(x), 1)
    d = x[j] - x[i]
    d -= side * np.round(d / side)
    r = np.linalg.norm(d, axis=1)
    on = r < SHELLS[-1]
    i, j, d, r = i[on], j[on], d[on], r[on]
    u = d / r[:, None]
    p, g = [], []
    for k in range(len(SHELLS) - 1):
        lo, at, hi = SHELLS[max(k - 1, 0)], SHELLS[k], SHELLS[k + 1]
        f = np.where(r < at, np.where(k == 0, 1.0, (r - lo) / max(at - lo, 1e-9)), (hi - r) / (hi - at))
        df = np.where(r < at, 0.0 if k == 0 else 1 / max(at - lo, 1e-9), -1 / (hi - at)) * (f > 0)
        f = np.maximum(f, 0)
        for G in WAYS:
            Gu = u @ G
            q = (Gu * u).sum(1)
            p.append((df * r * q * q + f * 2 * ((Gu ** 2).sum(1) - q * q)).sum())
            slope = (df * q)[:, None] * u + (2 * f / r)[:, None] * (Gu - q[:, None] * u)
            s = np.zeros_like(x)
            np.add.at(s, j, slope)
            np.add.at(s, i, -slope)
            g.append(s.ravel())
    return p, g


def wall_functions(A, L):
    """(value, A d/dA, L d/dL) of a few functions of a wall's area and gap, each nought with the area"""
    out, w = [], np.sqrt(A * 4 / np.sqrt(3))
    for c in WIDTHS:
        e = np.exp(-(w / c) ** 2)
        out.append((w * e, w * e * (0.5 - (w / c) ** 2), 0 * A))
    out += [(A, A, 0 * A), (A / L, A / L, -A / L), (np.sqrt(A) / L, 0.5 * np.sqrt(A) / L, -np.sqrt(A) / L)]
    return out


def seam_functions(l, f):
    return [(l, l, 0 * l), (l / f, l / f, -l / f), (l * np.exp(-(l / 0.1) ** 2), l * np.exp(-(l / 0.1) ** 2) * (1 - 2 * (l / 0.1) ** 2), 0 * l),
            (l * np.exp(-(l / 0.3) ** 2), l * np.exp(-(l / 0.3) ** 2) * (1 - 2 * (l / 0.3) ** 2), 0 * l)]


def look(job):
    a, seed = job
    f = bd.Flat(bd.throw("flat", N, 700000 + seed, a))
    raw, side = f.raw, N ** (1 / 3)
    n, (ea, eb) = N, raw["e_ends"].T
    moves = np.eye(3 * n).reshape(3 * n, n, 3)
    gs = [wh.by_strain(raw, G) for G in WAYS] + [wh.by_way(raw, d) for d in moves]
    T = ht.light_drag(raw, gs)[0]
    C, c, M = T[:5, :5], T[:5, 5:], T[5:, 5:]
    w, v = np.linalg.eigh(0.5 * (M + M.T))                                   # the even drift of all costs nothing
    inv = (v[:, 3:] / w[3:]) @ v[:, 3:].T
    easy = np.diag(C - c @ inv @ c.T) / n
    p, g = functions(f, gs, moves)
    K = len(p)
    b = np.array([[p[q, k] - g[q, k] @ inv @ c[k] for k in range(5)] for q in range(K)]).mean(1)
    S = np.mean([g[:, k] @ inv @ g[:, k].T for k in range(5)], 0)
    return np.diag(C).mean() / n, easy.mean(), b, S, p.mean(1)


def functions(f, gs, moves):
    """the functions' change under each slide, kinds x 5, and their slopes with the places, kinds x 5 x 3n"""
    raw, n, side = f.raw, f.n, f.n ** (1 / 3)
    ea, eb = raw["e_ends"].T
    p, g = pair_functions(raw_places(raw, n), side)
    e = raw["e_vec"]
    L = np.linalg.norm(e, axis=1)
    u = e / L[:, None]
    de = np.concatenate([np.array([e @ G.T for G in WAYS]), moves[:, eb] - moves[:, ea]])            # how the ways between middles change, for each motion
    rate = {k: np.array([q[k] for q in gs]) for k in ("len", "dual_area", "dual_len", "area")}
    ring = f.ring.tocsr()
    e1, e2 = e[ring.indices[0::3]], e[ring.indices[1::3]]
    nrm = np.cross(e1, e2)
    size = np.linalg.norm(nrm, axis=1)
    m = nrm / size[:, None]
    dn = np.cross(de[:, ring.indices[0::3]], e2) + np.cross(e1, de[:, ring.indices[1::3]])
    for dirs, ddirs, funcs, r1, r2 in ((u, de / L[:, None], wall_functions(f.area, f.gap), rate["dual_area"], rate["len"]),
                                       (m, dn / size[:, None], seam_functions(f.seam, f.face), rate["dual_len"], rate["area"])):
        for val, d1, d2 in funcs:
            for k, G in enumerate(WAYS):
                Gu = dirs @ G
                q = (Gu * dirs).sum(1)
                ch = (q * (d1 * r1 + d2 * r2)).sum(1) + 2 * (val * ((ddirs * Gu).sum(-1) - q * (ddirs * dirs).sum(-1))).sum(1)
                p.append(ch[k])
                g.append(ch[5:])
    return np.array(p).reshape(-1, 5), np.array(g).reshape(-1, 5, 3 * n)


def values(x, side, F):
    """the functions themselves, on the foam of holdtime/ht_lib.py in a sheared box: kinds x 5"""
    f = ht.Foam(x, side, F=F)
    i, j = np.triu_indices(len(x), 1)
    d = x[j] - x[i]
    d = (d - side * np.round(d / side)) @ F.T
    r = np.linalg.norm(d, axis=1)
    out = []
    for k in range(len(SHELLS) - 1):
        lo, at, hi = SHELLS[max(k - 1, 0)], SHELLS[k], SHELLS[k + 1]
        v = np.maximum(np.where(r < at, np.where(k == 0, 1.0, (r - lo) / max(at - lo, 1e-9)), (hi - r) / (hi - at)), 0)
        out.append([(v * ((d @ G) * d).sum(1) / r ** 2).sum() for G in WAYS])
    e = f.c["e_vec"][f.ring]                                                                    # lines x 3 x xyz
    m = np.cross(e[:, 0], e[:, 1])
    m /= np.linalg.norm(m, axis=1)[:, None]
    for dirs, funcs in ((f.u, wall_functions(f.A, f.L)), (m, seam_functions(f.l, f.f))):
        out += [[(val * ((dirs @ G) * dirs).sum(1)).sum() for G in WAYS] for val, _, _ in funcs]
    return np.array(out)


def check(a, seed, h=2e-6):
    """slopes and changes against plain differences on one foam"""
    f = bd.Flat(bd.throw("flat", N, 700000 + seed, a))
    n, side = N, N ** (1 / 3)
    x, moves = raw_places(f.raw, n), np.eye(3 * n).reshape(3 * n, n, 3)
    gs = [wh.by_strain(f.raw, G) for G in WAYS] + [wh.by_way(f.raw, d) for d in moves]
    p, g = functions(f, gs, moves)
    v = np.random.default_rng(3).standard_normal(x.shape)
    by_moves = (values(x + h * v, side, np.eye(3)) - values(x - h * v, side, np.eye(3))) / (2 * h)
    worst = [np.abs(g @ v.ravel() - by_moves).max(1) / np.abs(by_moves).max(1)]
    carried = np.array([(values(x, side, np.eye(3) + h * G) - values(x, side, np.eye(3) - h * G))[:, k] / (2 * h) for k, G in enumerate(WAYS)]).T
    worst.append(np.abs(p - carried).max(1) / np.abs(carried).max(1))
    return np.array(worst)


def raw_places(raw, n):
    """the middles, from the ways between neighbors (the box repeats, so any image will do)"""
    x = np.full((n, 3), np.nan)
    x[raw["t"].ravel()] = raw["x"].reshape(-1, 3)
    return x


def floor(rows, fit, read):
    """per voxel: weights from `fit`, costs from `read`"""
    b = np.mean([rows[i][2] for i in fit], 0)
    S = np.mean([rows[i][3] for i in fit], 0)
    d = 1 / np.sqrt(np.diag(S))
    lam = d * np.linalg.lstsq(d[:, None] * S * d, d * b, rcond=1e-6)[0]
    each = np.array([rows[i][1] + (2 * lam @ rows[i][2] - lam @ rows[i][3] @ lam) / N for i in read])
    return each


if __name__ == "__main__":
    if sys.argv[1] == "check":
        for a in (0.0, 0.8):
            w = check(a, 1)
            print(f"evenness {a}: largest miss of a slope {w[0].max():.1e}, of a change when carried evenly {w[1].max():.1e}, over the largest of its kind")
        sys.exit()
    foams, a = int(sys.argv[1]), float(sys.argv[2]) if len(sys.argv) > 2 else 0.8
    t0 = time.time()
    with Pool(int(sys.argv[3]) if len(sys.argv) > 3 else 4) as pool:
        rows = pool.map(look, [(a, s) for s in range(foams)], chunksize=1)
    half = [list(range(0, foams, 2)), list(range(1, foams, 2))]
    each = np.concatenate([floor(rows, half[0], half[1]), floor(rows, half[1], half[0])])
    even_, easy = np.array([r[0] for r in rows]), np.array([r[1] for r in rows])
    p = np.array([r[4] for r in rows])
    err = lambda v: float(v.std(ddof=1) / np.sqrt(len(v)))
    out = dict(evenness=a, voxels=N, foams=foams, conditions=len(rows[0][2]), carried_evenly=[float(even_.mean()), err(even_)], easiest_road=[float(easy.mean()), err(easy)],
               floor=[float(each.mean()), err(each)], change_when_carried_evenly_over_its_error=(p.mean(0) / (p.std(0, ddof=1) / np.sqrt(foams))).round(1).tolist())
    print("evenness {evenness}, {foams} foams of {voxels}, {conditions} conditions: carried evenly {carried_evenly[0]:.2f} +- {carried_evenly[1]:.2f}, easiest road "
          "{easiest_road[0]:.2f} +- {easiest_road[1]:.2f}, floor for a foam that lies as it fell {floor[0]:.2f} +- {floor[1]:.2f}; {0:.0f} s".format(time.time() - t0, **out))
    out["change_when_carried_evenly"] = p.mean(0).tolist()
    print("   change of each function when carried evenly, over its error:", out["change_when_carried_evenly_over_its_error"])
    json.dump(out, open(os.path.join(bd.OUT, f"floor_{a}.json"), "w"), indent=1)
