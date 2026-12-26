"""Own second working of the points that an independent check raised on 2026-12-26 against section 9ZD (its page: independent-audit/trapped-2026-12-26/CHECK.md, numbers T1 to T8).
  T1  how far apart the resting points of the two halves may lie before the electron's gap is gone: plain table of four by four, scanned
  T2  two pieces of a row with a joint of 174.1 GeV, and a tie of each wave on itself: weight of the electron and of its partner. The numbers span 30 powers of ten, so all of it is
      worked with 60 digits (decimal), the lowest two levels by solving backward, over and over
  T3  Higgs particle into two lights with one or three charged leptons more that owe the coat all their weight (standard loops, W and top with them)
  T5  the leak of one row counted from one beat; T6 joint counted as a sum or for each step; T8 four ends of a cut row
Writes out/audit.json."""
import json
import os
from decimal import Decimal as D, getcontext

import numpy as np

getcontext().prec = 60
HERE = os.path.dirname(os.path.abspath(__file__))
A, B, BEAT = D("0.6327"), D("0.2582"), 1.973269804e-16 / 3.5e-29              # steps of the trial in beats, one beat in GeV at the widest voxel
ME, COAT = 0.51099895e-3, 174.1                                              # GeV
unit = lambda gev: D(repr(gev)) / D(repr(BEAT))


def solve(d, up, lo, y):
    """Tridiagonal table times x = y, with rows swapped where that is needed. d: middle, up: right of it, lo: under it"""
    n = len(d)
    rows = [[lo[i - 1] if i else D(0), d[i], up[i] if i < n - 1 else D(0), D(0)] for i in range(n)]   # places i-1, i, i+1, i+2
    y = list(y)
    cur = rows[0][1:] ; out = []                                              # what is left of row i, from place i on
    for i in range(n - 1):
        nxt = rows[i + 1][:]                                                  # from place i on
        if abs(nxt[0]) > abs(cur[0]):
            cur, nxt, y[i], y[i + 1] = nxt, cur + [D(0)], y[i + 1], y[i]
        cur = (cur + [D(0)] * 4)[:4]
        nxt = (nxt + [D(0)] * 4)[:4]
        f = nxt[0] / cur[0]
        out.append(cur)
        y[i + 1] -= f * y[i]
        cur = [nxt[j] - f * cur[j] for j in range(1, 4)]
    out.append((cur + [D(0)] * 4)[:4])
    x = [D(0)] * (n + 3)
    for i in range(n - 1, -1, -1):
        x[i] = (y[i] - sum(out[i][j] * x[i + j] for j in range(1, 4))) / out[i][0]
    return x[:n]


def lowest(pieces, own, joint_a, joint_b):
    """Two lowest levels at rest, in beats: sizes of the table left to right"""
    n1, n2 = pieces
    N = n1 + n2
    a, b = [-A] * (N - 1), [-B] * (N - 1)
    a[n1 - 1], b[n1 - 1] = -joint_a, -joint_b
    d = [D(repr(own))] * N
    if own == 0:
        d = [D("1e-55")] * N                                                  # nought would stop the solver; far under every level here
    dot = lambda u, v: sum(p * q for p, q in zip(u, v))
    rng = np.random.default_rng(3)
    V = [[D(repr(float(x))) for x in rng.normal(size=N)] for _ in range(2)]
    last = None
    for turn in range(60):
        W = [solve(d, a, b, solve(d, b, a, v)) for v in V]                    # (W^T W)^-1 = W^-1 W^-T
        s1 = dot(W[0], W[0]).sqrt()
        W[0] = [x / s1 for x in W[0]]
        for _ in range(2):
            c = dot(W[0], W[1])
            W[1] = [x - c * y for x, y in zip(W[1], W[0])]
            s2 = dot(W[1], W[1]).sqrt()
            W[1] = [x / s2 for x in W[1]]
        G = []
        for v in W:                                                           # size of W v
            r = [d[i] * v[i] + (a[i] * v[i + 1] if i < N - 1 else 0) + (b[i - 1] * v[i - 1] if i else 0) for i in range(N)]
            G.append(r)
        g11, g22, g12 = dot(G[0], G[0]), dot(G[1], G[1]), dot(G[0], G[1])
        t, det = g11 + g22, g11 * g22 - g12 * g12
        top = (t + (t * t - 4 * det).sqrt()) / 2
        now = ((det / top).sqrt(), top.sqrt())
        if last and abs(now[0] / last[0] - 1) < D("1e-12") and abs(now[1] / last[1] - 1) < D("1e-9"):
            break
        last, V = now, W
    return [float(x) * BEAT for x in now]                                     # GeV


def closes():
    """Halves at rest at +q/2 and -q/2 (beats, along z), tied by mu: least gap over all k"""
    s = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)]
    mu, rows = 1.0, []
    for q in (0, 0.5, 1.0, 1.5, 1.9, 2.0, 2.1, 3.0):
        k = np.linspace(-3, 3, 1201)
        H = np.array([np.block([[(z - q / 2) * s[2], mu * np.eye(2)], [mu * np.eye(2), -(z + q / 2) * s[2]]]) for z in k])
        rows.append([q, float(np.min(abs(np.linalg.eigvalsh(H))))])
    return rows


def lights():
    f = lambda t: np.arcsin(np.sqrt(t))**2
    half = lambda t: 2 * (t + (t - 1) * f(t)) / t**2
    one = lambda t: -(2 * t * t + 3 * t + 3 * (2 * t - 1) * f(t)) / t**2
    mh = 125.1
    tau = lambda m: mh * mh / (4 * m * m)
    sm = one(tau(80.4)) + 3 * (4 / 9) * half(tau(172.6))
    return dict(W=float(one(tau(80.4))), top=float(4 / 3 * half(tau(172.6))), one_lepton={m: float(((sm + half(tau(m))) / sm)**2) for m in (103, 124, 145, 174, 1000)},
                three=float(((sm + 3 * half(tau(145))) / sm)**2))


def main():
    out = dict(T1=closes(), T3=lights())
    print("T1: halves resting q apart, tie 1: least level", ", ".join(f"q {q}: {e:.3f}" for q, e in out["T1"]))
    print(f"    so the gap is gone from q = 2 x 0.511 MeV = {2 * ME / BEAT:.3e} beats on; 0.054 beats is {0.0543 / (2 * ME / BEAT):.1e} times that")
    J = unit(COAT)
    rows = []
    for name, pieces, ja, jb in (("15 + 15, 174.1 GeV on each middle step", (15, 15), J, J), ("15 + 15, 174.1 GeV as the sum of both", (15, 15), J * A / (A + B), J * B / (A + B)),
                                 ("15 + 15, strong middle step halved", (15, 15), J / 2, J), ("15 + 15, weak middle step halved", (15, 15), J, J / 2),
                                 ("14 + 14, 174.1 GeV on each", (14, 14), J, J), ("13 + 15, 174.1 GeV on each", (13, 15), J, J)):
        w = lowest(pieces, 0, ja, jb)
        rows.append([name, 0, *w])
        print(f"T6: {name}: electron {w[0] * 1e3:.4g} MeV, partner {w[1]:.4g} GeV")
    for m in (1e-13, 1e-12, 3e-12, 3.8e-12, 4e-12, 1e-11, 1e-9, 1e-4, 0.043):
        w = lowest((15, 15), m, J, J)
        rows.append(["15 + 15", m, *w])
        print(f"T2: 15 + 15, each wave tied to itself by {m:.1e} beats: lowest {w[0] * 1e3:.4g} MeV, next {w[1]:.4g} GeV")
    for n in (60, 64, 65, 66, 67, 68):
        r = [lowest((n, n), m, J, J) for m in (0, 0.01, 0.02, 0.043, 0.1)]
        rows += [[f"{n} + {n}", m, *w] for m, w in zip((0, 0.01, 0.02, 0.043, 0.1), r)]
        print(f"T2: {n} + {n}: electron in MeV at ties of 0, 0.01, 0.02, 0.043, 0.1 beats: " + ", ".join(f"{w[0] * 1e3:.3g}" for w in r) + f"; partner {min(w[1] for w in r):.0f} to {max(w[1] for w in r):.0f} GeV")
    up = [lowest((66, 66), 0.043, J * D(str(f)), J * D(str(f)))[0] for f in (0.99, 1.01)]
    print(f"    66 + 66: a coat 1 per cent up moves the electron by {(up[1] / up[0] - 1) / 2 * 100:+.2f} per cent (per cent of coat); with 15 + 15 and no own tie by +1")
    out["T2"], out["gain_66"] = rows, float((up[1] / up[0] - 1) / 0.02)
    rate = 20 * np.log10(np.sqrt(float(A / B)))
    leak = {n: float(np.min(np.linalg.svd(np.diag([-float(A)] * (n - 1), 1) + np.diag([-float(B)] * (n - 1), -1), compute_uv=False))) for n in (26, 27, 28)}
    out["T5"] = dict(dB_a_wave=rate, leak_beats=leak, dB_from_a_beat=20 * np.log10(BEAT / ME), waves=20 * np.log10(BEAT / ME) / rate)
    print(f"T5: {rate:.3f} dB a wave; one row of 28 leaks {leak[28]:.2e} beats = {leak[28] * BEAT:.2e} GeV, of 27 {leak[27]:.0e}; from one beat to 0.511 MeV {out['T5']['dB_from_a_beat']:.1f} dB, "
          f"{out['T5']['waves']:.1f} waves by the rate")
    t = out["T3"]
    print(f"T3: W {t['W']:.2f}, top {t['top']:.2f}; with one lepton more: " + ", ".join(f"{m} GeV {r:.3f}" for m, r in t["one_lepton"].items()) + f"; with three {t['three']:.3f}; measured 1.10 +- 0.06")
    print(f"T8: four ends of a cut row: {4 * 0.0524:.4f} beats, {4 * 0.0524 * BEAT * 1.602176634e-10:.0f} J")
    json.dump(out, open(os.path.join(HERE, "out", "audit.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
