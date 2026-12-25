"""The trial's row, and a ladder: the same kind of row with its waves spread over the scales. Lines Q925, Q926 and Q929.

The ladder has N + 1 places on the voxel's side and as many on the gap's, on the four-port net of ../ohms/oh_load.py. From place n to the next the step
is `step` times f^n, half of it through the ports and half wound, so that it takes one hand only. The store of place n is off its balance by r times that
step. One half of the electron then sits at the far end and falls by r from place to place, on each side. At the last places the two rows meet. There the
two halves that the electron does not use, the twins, are joined by step times f^N, and the electron's own two by the coat, `coat` times as much.
Spread: the decades from the first place's level to the twins', -N log10 f.

joint            Q925: the joint of the electron's two halves at the far ends of the trial's row of six, by beat. The same for ladders.
rest             Q926: the ladder's loss for spreads of 0 to 3 decades, from full matrices at rest.
load S           Q926: both loads on light's line with a spread of S decades, for light much longer than the lightest wave of the ladder.
one              Q929: a single wave by its weight, the electric load in a steady field.
plain S          added after: as load, with steps that do not go through a port. Then every place runs at the same top speed.
Writes out/ladder_<task>.json."""
import json, math, os, sys, time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "ohms")]
from oh_load import CELL, E4, I2, LINE, SG, UP, VOLUME, WAYS, X, Z, ZX, across, at, cells, filled, hop, load, parts, speed     # noqa: E402

N = 6
LOSS = math.log(174.1 / 510998.95e-9)                        # nepers


def ladder(r, spread, step=.9, coat=.1, N=N, through=True):
    n, f = N + 1, 10 ** (-spread / N)
    s = step * f ** np.arange(n)
    T, m = np.zeros((9, 16 * n, 16 * n), complex), 8 * n
    up = np.diag(s[:-1], 1)
    along, turn, off = np.eye(n) + through * (up + up.T) / 8, (up - up.T) / 2, np.diag(np.append(r * s[:-1], 0))
    off = off - (not through) * (up + up.T) / 2
    for a, sign in ((0, 1), (1, -1)):
        b = slice(a * m, (a + 1) * m)
        T[0][b, b] = np.kron(4 * np.eye(n) + off, np.kron(I2, np.kron(Z, I2))) - sign * np.kron(turn, np.kron(I2, np.kron(ZX, I2)))
        for i in range(4):
            h, (out, back) = hop(sign * E4[i]), ((1 + i, 5 + i) if sign > 0 else (5 + i, 1 + i))
            T[out][b, b], T[back][b, b] = np.kron(along, np.kron(UP, h)), np.kron(along, np.kron(UP.T, h.conj().T))
    own = np.kron(np.eye(2) + X, I2) / 2                      # the hand that the electron's half has on the voxel's side
    pick = s[-1] * (coat * own + np.eye(4) - own)
    for i, g in ((0, -1), (1, 1)):
        a, b = slice(2 * m - 8 + 4 * i, 2 * m - 4 + 4 * i), slice(m - 8 + 4 * i, m - 4 + 4 * i)
        for p in range(4):
            M = (np.kron(Z, I2) + 1j * np.kron(X, np.tensordot(g * E4[p], SG, 1))) @ pick / 4
            T[(5 if g > 0 else 1) + p][a, b], T[(1 if g > 0 else 5) + p][b, a] = M, M.conj().T
    return T


def rest(T):
    return float(np.min(abs(np.linalg.eigvalsh(at(T, np.zeros(3))))))


def ratio(coat=.1):
    """The part of the step by which each store is off, for which the ladder's loss is what the electron asks for."""
    from scipy.optimize import brentq
    return brentq(lambda r: math.log(.9 * coat / rest(ladder(r, 0., coat=coat))) - LOSS, .2, .6, xtol=1e-12)


def joint(T, beats):
    """What joins the two halves at the far ends, once every other wave has been taken into account, at each beat."""
    H = at(T, np.zeros(3))
    m = len(H) // 2
    even = np.kron([1, 1], np.kron([1, 1], [1, 0])) / 2       # both voxels of a cell alike, hand +, spin up
    odd = np.kron([1, 1], np.kron([1, -1], [1, 0])) / 2
    P = np.zeros((len(H), 2), complex)
    P[:8, 0], P[m:m + 8, 1] = even, odd
    out = []
    for w in beats:
        G = np.linalg.inv(P.conj().T @ np.linalg.solve(1j * w * np.eye(len(H)) - H, P))
        out.append(float(abs(G[0, 1]) / abs(G[0, 0] * G[1, 1] / (1j * w) ** 2) ** .5))
    return out


def steady(T, scale, v=4 / 3, m=6, fine=.7):
    """The electric load in a steady field along (1, 0, 0), for waves none of which is lighter than `scale`."""
    S = 0.
    for k, w in cells(m, scale, fine):
        v0, c0, F, C = filled(at(T, k))
        S += w * across(at(T, k, 1j * WAYS @ np.array([1., 0, 0])), C, F, c0[:, None] - v0[None, :], 3)
    return 4 * math.pi * v * S / VOLUME


def lowered(a, b):
    """Nepers by which all heavy waves of the ladder together come down when the spread goes from a to b decades."""
    return (b - a) * math.log(10) * (2 * sum(n / N for n in range(N)) + 1)


if __name__ == "__main__":
    task, start = sys.argv[1], time.time()
    if task == "joint":
        beats, r = (1e-4, 1e-3, .003, .01, 1 / 30, .1, .3, 1., 3.), ratio()
        out = {"beats, in hops": beats, "trial's row of six": joint(parts(6), beats), "its level at rest": rest(parts(6))} | {f"ladder, {s:g} decades": joint(ladder(r, s), beats) for s in (0., 1., 2., 3.)}
        out |= {"over the joint at the slowest beat": {k: [x / v[0] for x in v] for k, v in out.items() if k not in ("beats, in hops", "its level at rest")}}
    elif task == "rest":
        r = ratio()
        out = {"store off its balance over step": r, "nepers at each place": -math.log(r), "asked for": LOSS}
        for s in (0., .5, 1., 1.5, 2., 2.5, 3.):
            T = ladder(r, s)
            e = np.unique(np.round(np.sort(abs(np.linalg.eigvalsh(at(T, np.zeros(3))))), 12))
            low = .9 * 10. ** -s
            out[f"{s:g} decades"] = {"loss, nepers": math.log(.1 * low / rest(T)), "loss with half the coat": math.log(.05 * low / rest(ladder(r, s, coat=.05))), "lightest levels but the electron's": e[1:8].tolist(), "twins' joint": low}
    elif task in ("load", "plain"):
        s, r = float(sys.argv[2]), ratio()
        T = ladder(r, s, through=task == "load")
        q = .9 * 10. ** -s / 25
        v = float(np.mean([np.min(abs(np.linalg.eigvalsh(at(T, q * np.array(u) / np.linalg.norm(u))))) for u in ((0, 0, 1.), (1, 1, 1.), (2, -1, .5))]) / q)
        out = {"spread, decades": s, "level at rest": rest(T), "electron's speed for waves so long": v, "q": q} | load(T, (2 * q, q), v)
        out |= {"without the electron's own part": {side: out[f"q = {q:g}"][side] - LINE * math.log(1 / q) for side in ("electric", "magnetic")}, "at 2 q": {side: out[f"q = {2 * q:g}"][side] - LINE * math.log(1 / (2 * q)) for side in ("electric", "magnetic")}}
    elif task == "one":
        out = {}
        for sign in (1, -1):
            w = [(M, steady(parts(1, gap=False, store=4 + sign * M), M)) for M in (.3, .1, .03, .01, .003, .001)]
            out["store above the balance" if sign > 0 else "store below"] = {"weight in hops and load": w, "per neper, from each to the next": [(b[1] - a[1]) / math.log(a[0] / b[0]) for a, b in zip(w, w[1:])],
                                                                         "offset": [x[1] + LINE * math.log(x[0]) for x in w]}
        out["expected per neper"] = LINE
        out["finer covering, a weight of 0.01"] = [steady(parts(1, gap=False, store=4.01), .01, m=m, fine=f) for m, f in ((6, .7), (8, .5))]
    out["seconds"] = round(time.time() - start, 1)
    print(json.dumps(out, indent=1, default=float))
    json.dump(out, open(os.path.join(HERE, "out", "ladder_" + "_".join(sys.argv[1:]) + ".json"), "w"), indent=1, default=float)
