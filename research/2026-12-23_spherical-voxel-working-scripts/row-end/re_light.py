"""One light electron from steps and pairs that are plain or half-turned, on foams (Q2082 to Q2084).

Usage: re_light.py <kelvin|seed>
Ends hop over every wall with strength t, and pairs are made across every wall with strength p; both are 1 on the mean. Two ways for the
strengths: alike on all walls, or by area. Levels are those of the table for ends and for missing opposite ends, two states each, at rest
(all voxels of the box in step). Energies in steps.
"""
import sys

import numpy as np
from scipy.optimize import minimize, minimize_scalar

import re_common as re

S = re.SIGMA


def tables(f, by_area, k=np.zeros(3)):
    """Tables over all voxels: steps and pairs, plain and half-turned, for waves of wave number k."""
    n = f.n
    t = f.area / f.area.mean() if by_area else np.ones(f.nw)
    plain, turned = np.zeros((2 * n, 2 * n), complex), np.zeros((2 * n, 2 * n), complex)
    for (i, j), way, s in zip(f.ends, f.way, t):
        sn = np.tensordot(re.straight(way), S, 1)
        for a, b, d in ((i, j, 1.), (j, i, -1.)):       # from a to b along d * way
            e = s * np.exp(-1j * d * (way @ k))
            plain[2 * b:2 * b + 2, 2 * a:2 * a + 2] += e * np.eye(2)
            turned[2 * b:2 * b + 2, 2 * a:2 * a + 2] += e * d * sn
    return plain, turned


def table(price, step, pair):
    """step: a table that is its own turned-round; pair: ends from missing opposite ends."""
    n = len(step)
    one = price * np.eye(n) - step
    return np.block([[one, pair], [pair.conj().T, -one]])


CASES = {"step plain, pair half-turned": ("plain", "turned"), "both plain": ("plain", "plain"),
         "step half-turned, pair plain": ("turned", "plain"), "both half-turned": ("turned", "turned")}


def parts(tabs, case, p):
    plain, turned = tabs
    step = plain if CASES[case][0] == "plain" else 1j * turned
    pair = p * (plain if CASES[case][1] == "plain" else turned)
    return step, pair


def sizes(price, step, pair):
    """Levels without their sign, smallest first. The table is off-diagonal in the right basis, so these are the sizes of q."""
    if np.abs(pair + pair.conj().T).max() < 1e-9:       # half-turned pairs
        q = price * np.eye(len(step)) - step + pair
        return np.sort(np.repeat(np.linalg.svd(q, compute_uv=False), 2))
    return np.sort(np.abs(np.linalg.eigvalsh(table(price, step, pair))))


def at_rest(price, step, pair):
    """How much of the four lowest levels is the wave with all voxels in step."""
    n = len(step) // 2
    e, v = np.linalg.eigh(table(price, step, pair))
    v = v[:, np.argsort(np.abs(e))[:4]]
    u = np.kron(np.eye(2), np.kron(np.ones((n, 1)) / np.sqrt(n), np.eye(2)))
    return float((np.abs(u.conj().T @ v) ** 2).sum() / 4)


def holds_from(f, by_area, p, starts=24):
    """The lowest price at which ends that do not exclude leave the vacuum in one piece: over all waves of the box repeated."""
    def top(k):
        step, pair = parts(tables(f, by_area, k), "step plain, pair half-turned", p)
        return float(np.linalg.eigvalsh(np.block([[step, -pair], [-pair.conj().T, step]]))[-1])
    rng = np.random.default_rng(2)
    ks = rng.uniform(-np.pi / f.side, np.pi / f.side, (starts, 3)) * 1.0
    values = np.array([top(k) for k in ks])
    best = max((-minimize(lambda k: -top(k), ks[i], method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-7, maxiter=300)).fun for i in np.argsort(-values)[:4]))
    return float(best)


def run(which):
    f = re.foam(which)
    out = dict(foam=which, voxels=f.n, walls=f.nw)
    for by_area in (False, True):
        tabs = tables(f, by_area)
        assert np.abs(tabs[0] - tabs[0].conj().T).max() < 1e-12 and np.abs(tabs[1] + tabs[1].conj().T).max() < 1e-12
        for p in (0.5, 1., 2.):
            row = {}
            for case in CASES:
                step, pair = parts(tabs, case, p)
                grid = np.arange(1., 30.01, 0.25)
                low = np.array([sizes(E, step, pair)[0] for E in grid])
                i = int(np.argmin(low))
                best = minimize_scalar(lambda E: sizes(E, step, pair)[0], bounds=(max(1., grid[i] - .3), min(30., grid[i] + .3)), method="bounded", options=dict(xatol=1e-7))
                E = float(best.x) if best.fun < low[i] else float(grid[i])
                lv = sizes(E, step, pair)
                row[case] = dict(price=E, lowest=float(lv[0]), fourth=float(lv[3]), next=float(lv[4]), in_step=at_rest(E, step, pair))
            if which != "kelvin":
                row["without exclusion the vacuum holds from"] = holds_from(f, by_area, p)
            out["%s, pairs %g" % ("by area" if by_area else "alike", p)] = row
    if which == "kelvin":                               # all waves, one voxel to a cell
        n14 = np.array([w for w in np.r_[f.way, -f.way]])
        key = np.unique(np.round(n14, 6), axis=0)
        assert len(key) == 14
        area = {tuple(np.round(w, 6)): a for w, a in zip(np.r_[f.way, -f.way], np.r_[f.area, f.area])}
        rng = np.random.default_rng(1)
        k = rng.uniform(-8, 8, (400000, 3))
        for by_area in (False, True):
            t = np.array([area[tuple(w)] for w in key])
            t = t / t.mean() if by_area else np.ones(14)
            C = np.cos(k @ key.T) @ t
            V = np.linalg.norm((np.sin(k @ key.T) * t) @ (key / np.linalg.norm(key, axis=1)[:, None]), axis=1)
            for p in (0.5, 1., 2.):
                top = lambda q: -float(np.cos(key @ q) @ t + p * np.linalg.norm((np.sin(key @ q) * t) @ (key / np.linalg.norm(key, axis=1)[:, None])))
                best = minimize(top, k[np.argmax(C + p * V)], method="Nelder-Mead", options=dict(xatol=1e-6, fatol=1e-10))
                out["%s, pairs %g" % ("by area" if by_area else "alike", p)].update({"without exclusion the vacuum holds from": -float(best.fun), "at a wave number of": float(np.linalg.norm(best.x))})
    re.save("light_%s.json" % which, out)
    for key, row in out.items():
        if isinstance(row, dict):
            a = row["step plain, pair half-turned"]
            print(which, key, "price %.3f lowest %.4f fourth %.4f next %.3f" % (a["price"], a["lowest"], a["fourth"], a["next"]),
                  "in step %.3f" % a["in_step"], "| others lowest, in step", [(round(row[c]["lowest"], 3), round(row[c]["in_step"], 3)) for c in list(CASES)[1:]],
                  "| no exclusion: +%.3f" % (row["without exclusion the vacuum holds from"] - a["price"]))


if __name__ == "__main__":
    run(sys.argv[1])
