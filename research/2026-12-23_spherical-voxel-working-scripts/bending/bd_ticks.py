"""Q1449 and Q1450: the same two shares when time is cut into equal ticks.

With ticks of length T a wave of rate w has, in place of the rate p of smooth time, P(p) = (2/T) sin(pT/2). A contact stores between two ticks, a seam
springs at a tick. The cost of a slow change of the net is the part of second order in its own rate, of
    -(1/4) sum over pairs of waves, integral dp/2pi, of V^2/((P^2 + w_m^2)(P'^2 + w_n^2)),    V = -P P' A_mn + w_m w_n B_mn,
with A and B as in section 9WC (how a contact's gap/area and a seam's length/area change).

bd_ticks.py cube      the cubic net, stretched along one axis and squeezed along the next, evenly in space but not in time, or the other way round
bd_ticks.py foams     the cost of sliding on foams as they fell, for each tick; walls under 0.2 by themselves with whole lines and the same tick
bd_ticks.py noise     what whole lines add to the noise of the walls in bent and in flat space, for each tick"""
import json
import sys
import time
from multiprocessing import Pool

import bd_lib as bd
import bd_slide as bs
import numpy as np
import scipy.linalg as sla
import scipy.sparse as sp
from scipy.special import ive

wh = bd.wh
TICKS = (0.25, 0.5, 1.0, 1.5, 2.0)
CUT = 0.2


def cost(w, A, B, T, points=None):
    """twice the part that goes with the square of the change's own rate"""
    points = points or max(48, int(60 / (T * w.min())))
    aa, ab, bb = A * A, A * B * np.outer(w, w), (B * np.outer(w, w)) ** 2
    ps = 2 * np.pi / T * (np.arange(points) + 0.5) / points

    def f(o):
        lo, hi = 2 / T * np.sin((ps - o / 2) * T / 2), 2 / T * np.sin((ps + o / 2) * T / 2)
        g, k = 1 / (lo[:, None] ** 2 + w ** 2), 1 / (hi[:, None] ** 2 + w ** 2)
        s = (lo * hi)[:, None]
        return -0.25 * ((s * s * (g @ aa) - 2 * s * (g @ ab) + g @ bb) * k).sum() / points / T
    h = 0.1 * w.min()
    f0 = f(0.0)
    a, b, c = [(f(q * h) - f0) / (q * h) ** 2 for q in (1, 2, 3)]
    return 2 * (15 * a - 6 * b + c) / 10


def smooth(w, A, B):
    F = (B - A) * np.sqrt(np.outer(w, w))
    return 0.25 * (F ** 2 / (w[:, None] + w[None, :]) ** 3).sum()


# ---------------------------------------------------------------- one wall by itself, whole lines, with ticks

def step(C, around, T, N=40):
    """from half a tick to the next in whole lines: turning by half, storing, turning by half"""
    n = np.arange(-N, N + 1)
    k, ec = around / bd.E2, bd.E2 / C
    half = ive(n[:, None] - n[None, :], T * k / 2)                           # exp(-T k (1 - cos)/2) between whole lines
    return n, k, ec, half, (half * np.exp(-T * ec * n * n / 2)) @ half


def alone(C, around, dC, dK, T):
    """the cost when ln(gap/area) and ln(around) change at the rates dC and dK (lists)"""
    n, k, ec, half, S = step(C, around, T)
    e, v = np.linalg.eigh(S)
    q, v0, vn = np.maximum(e[:-1], 0) / e[-1], v[:, -1], v[:, :-1]
    D = (half * (0.5 * ec * n * n * np.exp(-T * ec * n * n / 2))) @ half @ v0 / e[-1]
    V = k * (v0 - 0.5 * (np.append(v0[1:], 0) + np.append(0, v0[:-1])))
    d, u = vn.T @ D, vn.T @ V
    s1, s2, s3 = q * (1 + q) / (1 - q) ** 3, (1 + q) / (1 - q) ** 3, (1 + 6 * q + q * q) / (4 * (1 - q) ** 3)
    return T ** 3 * np.array([((b * u) ** 2 * s1 + (a * d) ** 2 * s2 + 2 * a * b * d * u * s3).sum() for a, b in zip(dC, dK)])


def one(job):
    n, seed = job
    f = bd.Flat(bd.throw("flat", n, 200000 + seed, 0.8))
    gs = [wh.by_strain(f.raw, G) for G in bs.WAYS]
    width = np.sqrt(f.area * 4 / np.sqrt(3))
    around = np.asarray(abs(f.ring).T @ f.K).ravel()
    small = width < CUT
    keep = np.asarray(abs(f.ring[:, small]).sum(1)).ravel() == 0
    L = bs.Rest(f.C[~small], f.K[keep], f.ring[keep][:, ~small])
    Gs = [(g["len"] - g["dual_area"]) for g in gs]
    Ks = [(g["dual_len"] - g["area"]) for g in gs]
    As = [(L.U * G[~small][:, None]).T @ L.U for G in Gs]
    Bs = [(L.V * K[keep][:, None]).T @ L.V for K in Ks]
    row = [np.mean([smooth(L.w, A, B) for A, B in zip(As, Bs)])] + [np.mean([cost(L.w, A, B, T) for A, B in zip(As, Bs)]) for T in TICKS]
    put = np.zeros(1 + len(TICKS))
    for c in np.nonzero(small)[0]:
        col = abs(f.ring[:, [c]])
        dC, dK = [G[c] for G in Gs], [float((col.T @ (f.K * K))[0]) / around[c] for K in Ks]
        put[0] += bs.alone(f.C[c], around[c], np.array(dC) - np.array(dK)).mean()
        put[1:] += [alone(f.C[c], around[c], dC, dK, T).mean() for T in TICKS]
    return ((np.array(row) + put) / n).tolist() + (put / n).tolist()


# ---------------------------------------------------------------- the cubic net

def cube(L, Lt, T, along):
    """light on a cubic net with ticks: rings 01, 02 (a contact between two ticks) and 13, 23 (a seam), all stretched by -h, +h, -h, +h.
    Returns the cost of h changing along `along` (0 time, 3 the third axis), for a voxel"""
    n = [Lt, L, L, L]
    g = np.meshgrid(*[2 * np.pi * np.fft.fftfreq(m) for m in n], indexing="ij")
    P = [2 * np.sin(x / 2) for x in g]
    # stores 1/T for a ring with time, T for one without; the propagator of the potentials in the gauge that treats all axes alike
    b0, b1 = 1 / T, T
    den = P[0] ** 2 / T ** 2 + P[1] ** 2 + P[2] ** 2 + P[3] ** 2
    den[0, 0, 0, 0] = np.inf
    # <a_i a_j> = delta_ij / (T den), <a_0 a_0> = T / den (a_0 is the potential times the tick)
    prop = {0: T / den, 1: 1 / (T * den), 2: 1 / (T * den), 3: 1 / (T * den)}
    rings = [(0, 1, -1, b0), (0, 2, 1, b0), (3, 1, -1, b1), (3, 2, 1, b1)]
    total = 0.0
    x = [np.fft.fftfreq(m) * m for m in n]
    for (m1, n1, s1, w1) in rings:
        for (m2, n2, s2, w2) in rings:
            # F = P_m a_n - P_n a_m; phases of half a step are left out here and put back as a shift of the place
            f = 0
            if n1 == n2:
                f = f + P[m1] * P[m2] * prop[n1]
            if m1 == m2:
                f = f + P[n1] * P[n2] * prop[m1]
            if isinstance(f, int):
                continue
            # a ring's middle lies half a step on along both of its axes
            ph = 1.0
            for ax in range(4):
                sh = 0.5 * ((ax in (m1, n1)) - (ax in (m2, n2)))
                if sh:
                    ph = ph * np.exp(1j * g[ax] * sh)
            G = np.fft.ifftn(f * ph)
            d = x[along] + 0.5 * ((along in (m1, n1)) - (along in (m2, n2)))
            m = n[along]
            d = d - m * np.round(d / m)
            shape = [1] * 4
            shape[along] = m
            total += s1 * s2 * w1 * w2 * float((np.abs(G) ** 2 * (d ** 2).reshape(shape)).sum())
    return 0.25 * total * (T if along == 0 else 1 / T)


# ---------------------------------------------------------------- what whole lines add to the noise of a wall, with ticks

RS, KS = np.logspace(-4, 6, 61), np.logspace(-3, 5, 49)                      # charge over turning, turning times tick


def grid():
    out = np.zeros((len(RS), len(KS)))
    n = np.arange(-60, 61)
    for i, r in enumerate(RS):
        for j, k in enumerate(KS):                                           # here the tick is 1
            half = ive(n[:, None] - n[None, :], k / 2)
            top = sla.eigvalsh((half * np.exp(-0.5 * r * k * n * n)) @ half, subset_by_index=(120, 120))[0]
            out[i, j] = -np.log(top) / k - np.arcsinh(np.sqrt(r) * k / 2) / k
    return out


def added(f, T, G):
    k = np.asarray(abs(f.ring).T @ f.K).ravel() / bd.E2
    r = bd.E2 / f.C / k
    x = np.interp(np.log(r), np.log(RS), np.arange(len(RS)))
    y = np.interp(np.log(k * T), np.log(KS), np.arange(len(KS)))
    i, j = np.minimum(x.astype(int), len(RS) - 2), np.minimum(y.astype(int), len(KS) - 2)
    u, v = x - i, y - j
    return (k * ((1 - u) * (1 - v) * G[i, j] + u * (1 - v) * G[i + 1, j] + (1 - u) * v * G[i, j + 1] + u * v * G[i + 1, j + 1])).sum()


def extra(job):
    space, n, seed, G = job
    f = bd.FOAM[space](bd.throw(space, n, seed, 0.8))
    return [added(f, T, G) / n for T in TICKS]


if __name__ == "__main__":
    t0 = time.time()
    if sys.argv[1] == "cube":
        out = dict(tick_one={}, smooth={})
        for L in (8, 16, 24, 32):
            out["tick_one"][str(L)] = dict(sliding=cube(L, L, 1.0, 0), bending=cube(L, L, 1.0, 3))
        for L in (16, 24):
            r = {T: [cube(L, int(L / T), T, 0), cube(L, int(L / T), T, 3)] for T in (1.0, 0.5, 0.25, 0.125)}
            to = [r[0.125][c] + (r[0.125][c] - r[0.25][c]) / 3 for c in (0, 1)]
            out["smooth"][str(L)] = dict(by_tick={str(T): v for T, v in r.items()}, sliding=to[0], bending=to[1], ratio=to[1] / to[0])
        json.dump(out, open(f"{bd.OUT}/ticks_cube.json", "w"), indent=1)
        print(json.dumps(out, indent=1))
    elif sys.argv[1] == "foams":
        m = 160
        with Pool(4) as p:
            v = np.array(p.map(one, [(125, i) for i in range(m)], chunksize=1))
        c = 1 + len(TICKS)
        mean, err = v.mean(0), v.std(0, ddof=1) / np.sqrt(m)
        out = {str(T): dict(sliding=float(mean[i]), error=float(err[i]), on_small_walls=float(mean[c + i])) for i, T in enumerate((0.0,) + TICKS)}
        json.dump(out, open(f"{bd.OUT}/ticks_foams.json", "w"), indent=1)
        for T, r in out.items():
            print(f"tick {T}: sliding {r['sliding']:.4f}({r['error']:.4f}), of it {r['on_small_walls']:.4f} on small walls")
    else:
        import bd_bend as bb
        G = grid()
        plan = [("bent", 700, 48), ("bent", 400, 160), ("bent", 250, 400), ("bent", 150, 800), ("bent", 100, 1200), ("bent", 70, 1600), ("flat", 216, 480), ("flat", 400, 120)]
        with Pool(4) as p:
            v = p.map(extra, [(s, n, i, G) for s, n, m in plan for i in range(m)], chunksize=4)
        k, x, M, E = 0, [], [], []
        for s, n, m in plan:
            q = np.array(v[k:k + m])
            k += m
            x.append(0.0 if s == "flat" else bd.bend_of(n))
            M.append(q.mean(0))
            E.append(q.std(0, ddof=1) / np.sqrt(m))
        out = {}
        for i, T in enumerate(TICKS):
            b, db, chi = bb.slope(x, np.array(M)[:, i], np.array(E)[:, i])
            out[str(T)] = dict(flat=float(b[0]), slope=float(b[1]), slope_error=float(db[1]), second=float(b[2]), chi=chi)
            print(f"tick {T}: whole lines add {b[0]:+.4f} to the noise at rest, {b[1]:+.4f} +- {db[1]:.4f} for each R s^2")
        json.dump(out, open(f"{bd.OUT}/ticks_noise.json", "w"), indent=1)
    print(f"{time.time()-t0:.0f} s")
