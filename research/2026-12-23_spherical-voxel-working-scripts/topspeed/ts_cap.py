"""At which strength of steps against pairs does an electron wave outrun light? (Q2133, Q2139)

Usage: ts_cap.py
Kelvin's foam, one voxel in the repeating cell. E(k)^2 = (P - r T(k))^2 + |S(k)|^2, T = sum of t cos(k.x), S = sum of t n sin(k.x) over the 14
walls, P = r T(0): an electron at rest weighs nothing. Its speed is the slope of E; light's is that of the longest waves, sum of t |x| / 3.
Waves are taken over the whole zone on a fine grid, the fastest ones are climbed to their top, and the longest waves are done apart, by the
fourth power of k. Lengths in sides a of the cube with two voxels, energies in pairs on the mean wall.
"""
import json
import os
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, minimize

OUT = Path(os.environ.get("TS_OUT", Path(__file__).resolve().parent / "out"))
SIX = np.array([[i, j, k] for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]) / 2.
FOUR = np.vstack([np.eye(3), -np.eye(3)])
WAY = np.vstack([SIX, FOUR])
FAR = np.linalg.norm(WAY, axis=1)
TURN = WAY / FAR[:, None]
AREA = np.r_[np.full(8, 1.5 * np.sqrt(3)), np.ones(6)]


def strengths(by_area):
    return AREA / AREA.mean() if by_area else np.ones(14)


def speed(k, r, t):
    """Slope of E over light's speed, at waves k (n, 3)."""
    phase = k @ WAY.T
    C, S = np.cos(phase), np.sin(phase)
    m = r * ((1 - C) @ t)                                   # price less steps
    dm = r * (S * t) @ WAY
    s = (S * t) @ TURN
    ds = np.einsum("nj,j,ja,jb->nab", C, t, TURN, WAY)      # d s_a / d k_b
    E = np.sqrt(m ** 2 + (s ** 2).sum(1))
    return np.linalg.norm((m[:, None] * dm + np.einsum("na,nab->nb", s, ds)) / E[:, None], axis=1) / (t @ FAR / 3)


def long_waves(t):
    """r at which the k^4 part of E^2 is nought: along a six-sided wall, a square one, on the mean over directions, and the least."""
    def BA(n):
        x, c = WAY @ n, TURN @ n
        one, three = (t * x) @ TURN, (t * x ** 3) @ TURN / 6
        return 2 * one @ three, (t @ x ** 2 / 2) ** 2
    six, four = BA(np.ones(3) / np.sqrt(3)), BA(np.array([0, 0, 1.]))
    u = np.random.default_rng(1).normal(size=(200000, 3))
    u /= np.linalg.norm(u, axis=1)[:, None]
    x = u @ WAY.T
    one, three = (x * t) @ TURN, (x ** 3 * t) @ TURN / 6
    B, A = 2 * (one * three).sum(1), (x ** 2 @ t / 2) ** 2
    f = lambda p: float(np.sqrt(p[0] / p[1]))
    return dict(six=f(six), square=f(four), mean=f((B.mean(), A.mean())), least=float(np.sqrt((B / A).min())))


def fastest(r, t, shortest=.05):
    """The fastest wave with |k| a over `shortest`: grid over the zone, then climbed."""
    g = np.linspace(0, 2 * np.pi, 81)
    k = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3)
    k = k[(k.sum(1) <= 0) | ((k[:, 0] >= k[:, 1]) & (k[:, 1] >= k[:, 2]) & (k[:, 0] + k[:, 1] <= 2 * np.pi + 1e-9))]          # one piece of the zone of 48
    k = k[np.linalg.norm(k, axis=1) >= shortest]
    v = speed(k, r, t)
    best = (0, None)
    for i in np.argsort(-v)[:12]:
        res = minimize(lambda x: -speed(x[None], r, t)[0] if np.linalg.norm(x) >= shortest else 0., k[i], method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-12, maxiter=4000))
        if -res.fun > best[0]:
            best = (float(-res.fun), res.x.tolist())
    return dict(r=r, over_light=best[0], k=best[1], length_in_d=float(2 * np.pi / np.linalg.norm(best[1]) / FAR.mean()))


if __name__ == "__main__":
    out = {}
    for by_area in (False, True):
        t = strengths(by_area)
        name = "area" if by_area else "alike"
        far = long_waves(t)
        rows = [fastest(r, t) for r in (.5, .7, .8, .84, .85, .86, .9, .95, 1., 1.25, 1.5, 1.6, 1.7, 2.)]
        short = brentq(lambda r: fastest(r, t, .5)["over_light"] - 1, .6, 1.4, xtol=1e-4)   # waves up to 4 pi a long only
        out[name] = dict(long_waves=far, rows=rows, cap_waves_under_14_d=short, cap=min(far["least"], short))
        print("walls", name, "long waves: cap %.4f along a six-sided wall, %.4f along a square one, %.4f on the mean over directions, %.4f the least" % (far["six"], far["square"], far["mean"], far["least"]))
        print("   waves shorter than %.1f d alone: cap %.4f" % (2 * np.pi / .5 / FAR.mean(), short))
        for x in rows:
            print("   r %.2f: fastest wave %.6f of light's speed, %.1f d long, k a = %s" % (x["r"], x["over_light"], x["length_in_d"], np.round(x["k"], 3)))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "cap.json").write_text(json.dumps(out, indent=1) + "\n")
