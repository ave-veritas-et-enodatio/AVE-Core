"""Added after the lines were worked: does a leftover half keep its weight inside the strip, where the pull of the filled levels is cancelled by an
opposite pull between patches, y times as strong? And how wide is the strip if the opposite pull reaches only the nearest patches?

Pointers in the average (spherical) rule: each wave number q of the pointers carries the zero-point share (top - J(q) + gap)^(-1/2), with the gap that a
first turn DELTA leaves open. Drawn by chance, brought to length one with the mean taken out, then the lowest level as in hd_free.py.

hd_strip.py N A        Writes out/strip_N_A.json."""
import itertools, json, math, os, sys, time

import numpy as np
from scipy.optimize import brentq

from hd_band import F, HERE, SHELLS, W, first, read, stiff
from hd_free import Waves, pattern, patches

SIX = 3 * 3 ** .5 / 2
n, DRAWS = 10, 3
sh = read("pull_shape.json")["found"]
J, xi = np.array(sh["pulls by pair at spacings 0.866, 1, 1.414 cubes, over stiffness and K"]), sh["length over which the direction is forgotten, over K"]


def gap(net, delta):
    """lambda - top for pointers whose first turn alone would cost delta; nought at the lock."""
    Jq = sum(j * w for j, w in zip(net, W)); top = max(sum(j * w for j, w in zip(net, F)).max(), Jq.max())
    need = lambda x: np.mean((top + x - Jq) ** -.5) - math.sqrt(2 * (n - 1) / n ** 2 / delta)      # <X^2> = 1
    lo, hi = 1e-9 * abs(top) + 1e-12, 100 * delta + 10 * abs(top) + 1
    if need(lo) < 0:
        return None, top                                     # locked
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if need(mid) > 0 else (lo, mid)
    return hi, top


if __name__ == "__main__":
    N, a, start, out = int(sys.argv[1]), int(sys.argv[2]), time.time(), {}
    K = a / 2 ** (1 / 3)
    at, sort = patches(N, a)
    L = N // a
    qs = 2 * math.pi / L * np.array(list(itertools.product(range(2 * L), range(2 * L), range(2 * L))))   # in units of one over the cube; twice over, as the two sorts ask
    phase = np.exp(1j * qs @ (at / a).T)
    own = 16 * stiff["row, own part, D = 0.8"] * K * J
    delta = 1 / xi / K
    out["strip with an opposite pull on the nearest patches alone, by area, and with one on the two nearest shells"] = {}
    for name, shape in (("nearest, by area", np.array([SIX, 1., 0.]) * J[0] / SIX), ("two shells, as the pull itself", np.array([J[0], J[1], 0.])), ("three shells, as the pull itself", J)):
        for speed, d in (("slow", delta), ("twice the full weight", 2.)):
            locks = lambda y: first(own - y * shape * own[0] / J[0]) - d
            free = [y for y in np.linspace(.5, 3, 126) if locks(y) < 0]
            if free and free[0] > .5:
                free[0] = brentq(locks, free[0] - .02, free[0], xtol=1e-5)
            if free and free[-1] < 3:
                free[-1] = brentq(locks, free[-1], free[-1] + .02, xtol=1e-5)
            out["strip with an opposite pull on the nearest patches alone, by area, and with one on the two nearest shells"][f"{name}, {speed}"] = [float(min(free)), float(max(free))] if free else None
            print(name, speed, [min(free), max(free)] if free else None, flush=True)
    edge = out["strip with an opposite pull on the nearest patches alone, by area, and with one on the two nearest shells"]["three shells, as the pull itself, slow"]
    out["weight inside the strip"] = {}
    for y in (edge[0] + .002, 1., 1 + .33 * (edge[1] - 1), 1 + .67 * (edge[1] - 1), edge[1] - .002):
        net = own * (1 - y)
        g, top = gap(net, delta)
        Jq = sum(j * np.cos(qs @ s.T).sum(1) for j, s in zip(net, SHELLS))
        share = (np.maximum(top - Jq, 0) + g) ** -.5
        low = []
        for d in range(DRAWS):
            rng = np.random.default_rng(77 + d)
            z = rng.normal(size=(len(qs), n)) + 1j * rng.normal(size=(len(qs), n))
            P = np.real(phase.T @ (np.sqrt(share)[:, None] * z))
            P /= np.linalg.norm(P, axis=1)[:, None]
            for _ in range(200):                             # the mean taken out, as for Q956: in a box this small it is not nought by chance
                P -= P.mean(0)
                P /= np.linalg.norm(P, axis=1)[:, None]
            f, _ = pattern(N, a, P)
            low.append(Waves(N, 1., f).lowest(rng)[0])
        near = float(np.mean([P[i] @ P[j] for i in range(len(at)) for j in range(len(at)) if i != j and abs(np.linalg.norm((at[i] - at[j] + N / 2) % N - N / 2) - a * 3 ** .5 / 2) < 1e-6]))
        out["weight inside the strip"][y] = {"lowest level over D": low, "mean": float(np.mean(low)), "agreement of nearest pointers": near, "gap": g}
        print(round(y, 4), np.round(low, 3), "mean", round(np.mean(low), 3), "nearest agree", round(near, 3), round(time.time() - start), "s", flush=True)
        json.dump({"KD/v": K, "found": out}, open(os.path.join(HERE, "out", f"strip_{N}_{a}.json"), "w"), indent=1)
