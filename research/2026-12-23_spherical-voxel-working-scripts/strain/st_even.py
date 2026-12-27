"""Q2702, Q2703: what an electron's own field does to its pace on an even net of cubes, for one electron wave p at its own energy. Writes out/even.json.

The electron without weight: H(p) = sum_j a_j sin p_j + b r sum_j (1 - cos p_j), a_1..3 and b anticommuting; hops of length 1, light's speed 1, no beat for the net.
Light: rates squared sum_j 4 sin^2(q_j/2). The field takes hold of a link at the middle momentum, V_j = cos(p_j - q_j/2) a_j + r sin(p_j - q_j/2) b.
First order in the strength e^2. For each of light's waves q the time part is closed; what is left is a sum over q:

  steady   1/2 sum 1/q^2 (n.m)                                                       n, m: directions of H(p) and H(p - q), as four numbers
  moving   sum 1/(2w) [ T+ /(E - e' - w) + T- /(E + e' + w) ]                         T: the two vertices between the own state and the states at p - q
  link     1/2 sum_j <a_j^2> n.H''_j                                                  two lines of light on one link
  less the push on the weight, d m, which is set off by hand: - dm M(p)/E(p).

Coulomb's way: light across the way it runs, and the steady part. Feynman's way: all three directions, and minus the same for the time direction.
On the electron's own energy the two have to agree, and that is the check.

The sum over q: a smooth cut parts the zone in two. Near the way from q = 0 to q = p egg-shaped coordinates with these two points as centers take away
both corners and the thin seam where light runs along with the electron. The rest is smooth and repeats, so even steps do. For r = 0 seven more corners have balls of their own."""
import json
import os
import sys
import time
from multiprocessing import Pool

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[v] = "1"
import numpy as np                                                                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
E2 = 4 * np.pi / 137.035999
BEND = 0.0                                                                # used by st_log.py only: light's rates squared times 1 + BEND q^2, Coulomb's way


def four(p, r):
    """H(p) as four numbers"""
    return np.concatenate([np.sin(p), r * (1 - np.cos(p)).sum(-1, keepdims=True)], -1)


def dens(q, p, r, weight=False):
    """for waves q (n x 3): the parts of the energy added, per e^2, before the measure. weight=True: the push on the weight, at p = 0, instead"""
    h = four(p, r)
    pp = p - q
    hp = four(pp, r)
    ep = np.sqrt((hp ** 2).sum(-1))
    m = hp / ep[:, None]
    qh = 2 * np.sin(q / 2)
    w2 = (qh ** 2).sum(-1)
    w = np.sqrt(w2 * (1 + BEND * w2))
    c, d = np.cos(p - q / 2), r * np.sin(p - q / 2)                       # V_j = c_j a_j + d_j b
    mV = m[:, :3] * c + m[:, 3:] * d
    VV = (c ** 2 + d ** 2).sum(-1)
    W = h - hp                                                            # sum_j qh_j V_j, exactly
    WW = (W ** 2).sum(-1)
    mW = (m * W).sum(-1)
    if weight:                                                            # E = 0, projected on b
        nV, nm, nW = d, m[:, 3], W[:, 3]
        F = 2 * (nV * mV).sum(-1) - nm * VV
        L = (2 * nW * mW - nm * WW) / w2
        g = -1 / (2 * w * (ep + w))
        link = 0.5 * r / (2 * w)
        return np.stack([0.5 * nm / w2, g * (F - L), link * 2, g * F, g * (-nm), link * 3], -1)
    E = np.sqrt((h ** 2).sum())
    n = h / E
    nV, nm, nW = n[:3] * c + n[3] * d, m @ n, W @ n
    f, l = 2 * (nV * mV).sum(-1) - nm * VV, 2 * nW * mW - nm * WW
    Fp, Fm = (VV + f) / 2, (VV - f) / 2
    Lp, Lm = (WW + l) / 2 / w2, (WW - l) / 2 / w2
    Np, Nm = (1 + nm) / 2, (1 - nm) / 2
    gp, gm = 1 / (2 * w) / (E - ep - w), 1 / (2 * w) / (E + ep + w)
    curv = n[:3] * -np.sin(p) + n[3] * r * np.cos(p)                      # n . H''_j
    across = 1 - qh ** 2 / w2[:, None]
    return np.stack([0.5 * nm / w2, gp * (Fp - Lp) + gm * (Fm - Lm), 0.5 * (across @ curv) / (2 * w),
                     gp * Fp + gm * Fm, -(gp * Np + gm * Nm), 0.5 * curv.sum() / (2 * w)], -1)


def bump(x, lo, hi):
    """1 below lo, 0 above hi, smooth to all orders between"""
    t = np.clip((np.asarray(x) - lo) / (hi - lo), 0, 1)
    out = np.where(t <= 0, 1.0, 0.0)
    mid = (t > 0) & (t < 1)
    tm = t[mid]
    out[mid] = 1 / (1 + np.exp(np.clip(1 / (1 - tm) - 1 / tm, -700, 700)))
    return out


def gauss(a, b, n):
    x, w = np.polynomial.legendre.leggauss(n)
    return (b - a) / 2 * x + (a + b) / 2, (b - a) / 2 * w


LO, HI = 0.55, 2.55
CORNERS = np.array([c for c in np.ndindex(2, 2, 2) if any(c)], float) * np.pi


def egg(p, r, fine=1, weight=False):
    """the part round the way from 0 to p"""
    P = np.linalg.norm(p) if np.any(p) else 0.0
    if P == 0:                                                            # a ball
        ed = [0, 0.02, 0.1, 0.4, 1.0, HI]
        x, wx = map(np.concatenate, zip(*[gauss(a, b, 10 * fine) for a, b in zip(ed[:-1], ed[1:])]))
        y, wy = gauss(-1, 1, 20 * fine)
        nf = 32 * fine
        f = (np.arange(nf) + 0.5) * 2 * np.pi / nf
        X, Y, F = np.meshgrid(x, y, f, indexing="ij")
        W = (wx * x ** 2)[:, None, None] * wy[None, :, None] * np.ones(nf) * 2 * np.pi / nf
        st = np.sqrt(1 - Y ** 2)
        q = np.stack([X * st * np.cos(F), X * st * np.sin(F), X * Y], -1).reshape(-1, 3)
        rho = X
    else:
        top = np.sqrt((2 * HI / P) ** 2 + 1) - 1
        ed = [0.0] + [t for t in 10.0 ** np.arange(-7, 4, 0.5) if t < top * 0.7] + [top]
        t, wt = map(np.concatenate, zip(*[gauss(a, b, 6 * fine) for a, b in zip(ed[:-1], ed[1:])]))
        u, wu = gauss(-np.pi / 2, np.pi / 2, 28 * fine)                   # y = sin u: thick at both ends
        y, wy = np.sin(u), wu * np.cos(u)
        nf = 32 * fine
        f = (np.arange(nf) + 0.5) * 2 * np.pi / nf
        T, Y, F = np.meshgrid(t, y, f, indexing="ij")
        X = 1 + T
        W = (P / 2) ** 3 * (X ** 2 - Y ** 2) * wt[:, None, None] * wy[None, :, None] * 2 * np.pi / nf
        e3 = p / P
        e1 = np.cross(e3, [0.0, 0.0, 1.0] if abs(e3[2]) < 0.9 else [1.0, 0.0, 0.0])
        e1 /= np.linalg.norm(e1)
        e2 = np.cross(e3, e1)
        s = P / 2 * np.sqrt(T * (2 + T) * (1 - Y ** 2))
        q = (s * np.cos(F))[..., None] * e1 + (s * np.sin(F))[..., None] * e2 + (P / 2 * (1 + X * Y))[..., None] * e3
        q = q.reshape(-1, 3)
        rho = P / 2 * np.sqrt(X ** 2 + Y ** 2 - 1)
    ww = (W * bump(rho, LO, HI)).reshape(-1)
    keep = ww != 0
    return sum_up(q[keep], ww[keep], p, r, weight)


def sum_up(q, w, p, r, weight, chunk=200000):
    out = 0.0
    for i in range(0, len(q), chunk):
        out = out + w[i:i + chunk] @ dens(q[i:i + chunk], p, r, weight)
    return out / (2 * np.pi) ** 3


def corner_balls(p, r, fine=1, weight=False):
    """r = 0 only: the other seven places where a wave of the net is slow; p - q there"""
    ed = [0, 0.1, 0.4, 0.9]
    x, wx = map(np.concatenate, zip(*[gauss(a, b, 8 * fine) for a, b in zip(ed[:-1], ed[1:])]))
    y, wy = gauss(-1, 1, 16 * fine)
    nf = 32 * fine
    f = (np.arange(nf) + 0.5) * 2 * np.pi / nf
    X, Y, F = np.meshgrid(x, y, f, indexing="ij")
    W = ((wx * x ** 2 * bump(x, 0.2, 0.9))[:, None, None] * wy[None, :, None] * np.ones(nf) * 2 * np.pi / nf).reshape(-1)
    st = np.sqrt(1 - Y ** 2)
    v = np.stack([X * st * np.cos(F), X * st * np.sin(F), X * Y], -1).reshape(-1, 3)
    return sum(cut_ball(p, r, weight, v, W, c) for c in CORNERS)


def cut_ball(p, r, weight, v, W, c):
    q = p - c - v
    q = q - 2 * np.pi * np.round(q / 2 / np.pi)
    rho = np.linalg.norm(q - p / 2, axis=1)
    w = W * (1 - bump(rho, LO, HI))
    return sum_up(q, w, p, r, weight)


def rest(p, r, n=72, weight=False):
    """what is left: even steps over the zone"""
    g = (np.arange(n) + 0.5) * 2 * np.pi / n - np.pi
    out = 0.0
    for i in range(n):
        q = np.stack(np.meshgrid([g[i]], g, g, indexing="ij"), -1).reshape(-1, 3)
        w = 1 - bump(np.linalg.norm(q - p / 2, axis=1), LO, HI)
        if r == 0:
            for c in CORNERS:
                v = p - q - c
                v = v - 2 * np.pi * np.round(v / 2 / np.pi)
                w = w * (1 - bump(np.linalg.norm(v, axis=1), 0.2, 0.9))
        k = w != 0
        out = out + sum_up(q[k], w[k] * (2 * np.pi / n) ** 3, p, r, weight)
    return out


def whole(p, r, fine=1, n=72, weight=False):
    p = np.asarray(p, float)
    s = egg(p, r, fine, weight) + rest(p, r, n, weight)
    return s + corner_balls(p, r, fine, weight) if r == 0 else s


NAMES = ["steady", "moving", "link", "all three directions", "time direction", "link, Feynman"]


def added(p, r, dm, fine=1, n=72):
    """energy added over the bare energy, both ways, per e^2, push on the weight set off"""
    s = whole(p, r, fine, n)
    h = four(np.asarray(p, float)[None], r)[0]
    E = np.sqrt((h ** 2).sum())
    off = dm * h[3] / E
    return (s[0] + s[1] + s[2] - off) / E, (s[3] + s[4] + s[5] - off) / E, (s / E).tolist(), E


def job(a):
    r, way, P, dm, fine, n = a
    d = np.array(way, float)
    d /= np.linalg.norm(d)
    c, f, parts, E = added(P * d, r, dm, fine, n)
    return dict(r=r, way="".join(map(str, way)), p=P, coulomb=c, feynman=f, parts=parts, bare=E)


PS = [0.02, 0.03, 0.045, 0.07, 0.1, 0.14, 0.2, 0.28, 0.4]
WAYS = [(0, 0, 1), (0, 1, 1), (1, 1, 1)]


def fit(p, y):
    """y = c0 + p^2 (A + B ln p) + p^4 (C + D ln p)"""
    p = np.array(p)
    X = np.stack([np.ones_like(p), p ** 2, p ** 2 * np.log(p), p ** 4, p ** 4 * np.log(p)], 1)
    s = np.abs(X).max(0)
    c, *_ = np.linalg.lstsq(X / s / p[:, None] ** 1.5, np.array(y) / p ** 1.5, rcond=None)
    return c / s, float(np.abs(X @ (c / s) - y).max())


if __name__ == "__main__":
    t = time.time()
    out = {"e2": E2, "names": NAMES, "weight": {}, "rows": [], "fits": []}
    for r in (1.0, 0.5):
        a, b = whole(np.zeros(3), r, 1, 72, True), whole(np.zeros(3), r, 2, 96, True)
        out["weight"][str(r)] = dict(coulomb=float(b[:3].sum()), feynman=float(b[3:].sum()), parts=b.tolist(), change=float(abs(a - b).max()))
        print(f"r {r}: push on the weight per e^2 {b[:3].sum():.8f} and {b[3:].sum():.8f}, times e^2 {E2*b[:3].sum():.7f} beats; finer steps change it by {abs(a-b).max():.1e}")
    out["weight"]["0.0"] = dict(coulomb=0.0)
    jobs = [(r, w, P, out["weight"][str(r)]["coulomb"], 2, 80) for r in (1.0, 0.5, 0.0) for w in WAYS for P in PS]
    jobs += [(1.0, WAYS[0], P, out["weight"]["1.0"]["coulomb"], 3, 88) for P in (0.02, 0.1, 0.4)]          # finer steps, as a check
    jobs += [(0.0, WAYS[0], P, 0.0, 3, 112) for P in (0.02, 0.1, 0.4)]
    with Pool(4) as pool:
        got = pool.map(job, jobs, chunksize=1)
    n = len(jobs) - 6
    out["rows"], out["finer"] = got[:n], got[n:]
    for x in out["finer"]:
        y = next(z for z in out["rows"] if z["r"] == x["r"] and z["way"] == x["way"] and z["p"] == x["p"])
        x["changed by"] = [x["coulomb"] - y["coulomb"], x["feynman"] - y["feynman"]]
        print(f"r {x['r']} p {x['p']}: finer steps change it by {x['changed by'][0]:.1e} {x['changed by'][1]:.1e}, two ways differ by {x['coulomb']-x['feynman']:.1e}")
    for r in (1.0, 0.5, 0.0):
        for w in WAYS:
            g = [x for x in out["rows"] if x["r"] == r and x["way"] == "".join(map(str, w))]
            p, y = [x["p"] for x in g], [x["coulomb"] for x in g]
            c, off = fit(p, y)
            c7, _ = fit(p[1:], y[1:])
            bare = [(1 - (x["bare"] / x["p"]) ** 2) / x["p"] ** 2 for x in g]
            share = [-2 * E2 * (q - c[0]) / P ** 2 for q, P in zip(y, p)]                # the strain's part of b, top speed set anew
            rec = dict(r=r, way=g[0]["way"], top_speed=float(E2 * c[0]), v2=float(2 * E2 * c[0]), p=p, bare_b=bare, strain_b=[float(q) for q in share],
                       per_e=float(2 * E2 * c[2]), per_e_without_first=float(2 * E2 * c7[2]), at_1=float(-2 * E2 * c[1]), misfit=off, two_ways=float(max(abs(x["coulomb"] - x["feynman"]) for x in g)))
            out["fits"].append(rec)
            print(f"r {r} way {rec['way']}: top speed {rec['top_speed']:+.6f}; bare b {bare[0]:.4f} to {bare[-1]:.4f}; strain's b " + " ".join(f"{q:+.5f}" for q in share)
                  + f"; a wave e times longer changes it by {rec['per_e']:+.5f} ({rec['per_e_without_first']:+.5f}); two ways differ by {rec['two_ways']:.0e}")
    json.dump(out, open(os.path.join(HERE, "out", "even.json"), "w"), indent=1)
    print(f"{time.time()-t:.0f} s")
