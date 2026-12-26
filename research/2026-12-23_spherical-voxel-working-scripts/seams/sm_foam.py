"""Rows with half a unit at their ends on the whole of Kelvin's foam, lines settled in one pattern of signs (two voxels to a cell, all 14 walls).
One step for every wall, energies in steps, an end costs E. Ends are free but for exclusion; neutral ends (one kind), charged ones count twice.

rows with exclusion (port rule): steps plain and real, pairs half-turned, X c+_i (n.sigma i sigma_y) c+_j
rows without it:                 steps i times a sign that turns round with the direction, pairs the same, and the ends share places
walls with heads, no exclusion:  steps plain again, pairs count the way of the head

vacuum   energy of the vacuum per voxel, with exclusion and without, by price
breakup  without exclusion: the price at which the vacuum breaks up, and what gets light there
turned   the cure of the second-reader page: exclusion on the charges, the wall's arrow turned round with the charge
heads    no exclusion, but walls with a head and a tail
sm_foam.py <part> > out/<part>.txt       half a minute to a minute and a half each"""
import itertools
import sys

import numpy as np
from scipy.optimize import minimize

from sm_common import IY, SIGMA

eight = np.array(list(itertools.product((-.5, .5), repeat=3)))                  # from voxel A to its eight B, and
six = np.eye(3)                                                                 # to its next A along x, y, z (and B to B)
WALLS = [(0, 1, d, d / np.linalg.norm(d)) for d in eight] + [(a, a, d, d) for a in (0, 1) for d in six]
SIGNS = np.array([(1,) + x for x in itertools.product((1, -1), repeat=13)])     # 8 A-B, 3 A-A, 3 B-B; the first may be fixed
ALIKE = np.ones(14)
TOP = 6 + 4 * np.sqrt(2)


def grid(m):
    return np.array(list(itertools.product((np.arange(m) + .5) * 2 * np.pi / m, repeat=3)))


def tables(kind, X, k, heads=ALIKE, charged=False):
    """step and pair tables at waves k, voxels A and B times two states of the half unit"""
    st, pa = (np.zeros((len(k), 2, 2, 2, 2), complex) for _ in range(2))
    s = {"port": 1., "plain": 1j, "heads": 1.}[kind]
    for (a, b, d, n), x, h in zip(WALLS, X, heads):
        ph = np.exp(1j * k @ d)[:, None, None]
        Q = np.tensordot(n, SIGMA, 1) @ (np.eye(2) if charged else IY)
        st[:, b, :, a, :] += s * x * ph.conj() * np.eye(2)
        st[:, a, :, b, :] += np.conj(s) * x * ph * np.eye(2)
        if charged:                                                             # an end on b, a missing opposite end on a
            pa[:, b, :, a, :] += x * ph.conj() * Q
            pa[:, a, :, b, :] += (-1. if kind == "port" else 1.) * x * ph * Q
        else:
            pa[:, a, :, b, :] += h * x * ph * Q
            pa[:, b, :, a, :] += (-1. if kind == "port" else 1.) * h * x * ph.conj() * Q.T
    return st.reshape(-1, 4, 4), pa.reshape(-1, 4, 4)


def stacked(kind, E, X, k, heads=ALIKE):
    st, pa = tables(kind, X, k, heads)
    back = tables(kind, X, -k, heads)[0].transpose(0, 2, 1)
    sign = -1 if kind == "port" else 1
    return np.block([[E * np.eye(4) - st, -pa], [-pa.conj().transpose(0, 2, 1), sign * (E * np.eye(4) - back)]]), 4 * E - np.trace(st, axis1=1, axis2=2).real


ETA = np.diag([1.] * 4 + [-1.] * 4)


def vacuum(kind, E, X, k, heads=ALIKE):
    """energy per voxel; nan where the vacuum has broken up"""
    M, trace = stacked(kind, E, X, k, heads)
    if kind == "port":
        return (trace / 2 - np.abs(np.linalg.eigvalsh(M)).sum(1) / 4).mean() / 2
    if np.linalg.eigvalsh(M).min() <= 1e-9:
        return np.nan
    low = np.linalg.cholesky(M)
    return (np.abs(np.linalg.eigvalsh(low.conj().transpose(0, 2, 1) @ ETA @ low)).sum(1) / 4 - trace / 2).mean() / 2


def top(X, k, heads=ALIKE, kind="plain"):
    """without exclusion the vacuum holds at price E as long as E is over this at every wave"""
    return -np.linalg.eigvalsh(stacked(kind, 0., X, np.atleast_2d(k), heads)[0])[:, 0]


def part_vacuum():
    K = grid(6)
    rng = np.random.default_rng(0)
    some = SIGNS[rng.permutation(len(SIGNS))[:500]]
    for E in (60., 30., 20., 16., 14., 12.):
        e = np.array([vacuum("plain", E, X, K) for X in some])
        others = min(vacuum("port", E, X, K) for X in some[:150])
        F = vacuum("port", E, ALIKE, K)
        print("price %4.0f: with exclusion %.5f (signs alike; best of 150 other patterns %.5f), without %.5f (best of 500, %d hold): lower by %.4f step a voxel, %.1f over the price squared; twice that with charge" % (
            E, F, others, np.nanmin(e), np.isfinite(e).sum(), np.nanmin(e) - F, (np.nanmin(e) - F) * E * E), flush=True)


def part_breakup():
    quarter = np.array(list(itertools.product(np.arange(0, 4, .5) * np.pi, repeat=3)))
    k = np.r_[quarter, np.random.default_rng(2).uniform(0, 4 * np.pi, (60, 3))]
    t = np.array([top(X, k).max() for X in SIGNS])
    o = np.argsort(-t)
    best = []
    for i in o[:8]:
        v = top(SIGNS[i], k)
        r = minimize(lambda x: -top(SIGNS[i], x)[0], k[int(np.argmax(v))] + .01, method="Nelder-Mead", options=dict(xatol=1e-8, fatol=1e-11))
        best.append((-r.fun, i, r.x))
    v, i, x = max(best, key=lambda b: b[0])
    print("all %d patterns: the first breaks up at price %.4f (6 + 4 sqrt 2 = %.4f), the last near %.2f" % (len(SIGNS), v, TOP, t.min()))
    steps = max(np.linalg.eigvalsh(tables("plain", X, quarter)[0]).max() for X in SIGNS)
    print("a step is worth %.4f at most, over all patterns, where a plain one is worth 14" % steps)
    lines = []
    for away in (0., .05, .1, .2):
        M = stacked("plain", TOP + 1e-3, SIGNS[i], (x + away * np.array([1, 0, 0]))[None])[0][0]
        lines.append(np.sort(np.abs(np.linalg.eigvals(ETA @ M).real))[:3])
    M = stacked("plain", TOP + 1e-3, SIGNS[i], -x[None])[0][0]
    e = np.linalg.eigvals(ETA @ M).real
    print("a thousandth above it: lowest levels at that wave and 0.05, 0.1, 0.2 away", [np.round(l, 4).tolist() for l in lines], "| lowest end at the opposite wave %.2f" % e[e > 0].min())


def charged(E, X, k, kind):
    st, pa = tables(kind, X, k, charged=True)
    h = E * np.eye(4) - st
    return np.linalg.eigvalsh(np.block([[h, pa], [pa.conj().transpose(0, 2, 1), -h]])), np.trace(h, axis1=1, axis2=2).real


def part_turned():
    K = grid(6)
    vac = lambda E, X, kind: (lambda e, tr: (tr - np.abs(e).sum(1) / 2).mean() / 2)(*charged(E, X, K, kind))
    low = lambda E, X, k, kind: np.sort(np.abs(charged(E, X, np.atleast_2d(k), kind)[0]), 1)
    for E, count in ((14., 700), (TOP, 700)):
        some = SIGNS[np.random.default_rng(0).permutation(len(SIGNS))[:count]]
        e = np.array([vac(E, X, "plain") for X in some])
        X = some[int(np.argmin(e))]
        k = np.random.default_rng(4).uniform(0, 4 * np.pi, (4000, 3))
        r = min((minimize(lambda x: low(E, X, x, "plain")[0, 0], k[j], method="Nelder-Mead", options=dict(xatol=1e-8, fatol=1e-11, maxiter=2000)) for j in np.argsort(low(E, X, k, "plain")[:, 0])[:6]), key=lambda r: r.fun)
        speed = [low(E, X, r.x + 1e-3 * d, "plain")[0, 0] / 1e-3 for d in np.eye(3)]
        print("price %.3f: same arrow for all, port rule: vacuum %.4f, levels at rest %s | turned arrow: vacuum %.4f (best of %d patterns), least levels %s%s" % (
            E, vac(E, ALIKE, "port"), np.round(low(E, ALIKE, np.zeros(3), "port")[0, :5], 3), e.min(), count, np.round(low(E, X, r.x, "plain")[0, :5], 3), ", light there, slope along x y z %s" % np.round(speed, 2) if r.fun < 1e-3 else ""), flush=True)
    print("port rule at price 14: slope along x y z", np.round([low(14., ALIKE, 1e-3 * d, "port")[0, 0] / 1e-3 for d in np.eye(3)], 3))


def part_heads():
    K = grid(8)
    some = SIGNS[np.random.default_rng(0).permutation(len(SIGNS))[:250]]
    for E in (60., 30., 22., 21., 20., 18., 16., 14.):
        e = np.array([vacuum("heads", E, ALIKE, K, h) for h in some])
        print("price %3.0f: with exclusion, walls alike %.5f | without, walls with heads: %3d of %d patterns hold, best %.5f" % (E, vacuum("port", E, ALIKE, K), np.isfinite(e).sum(), len(e), np.nanmin(e) if np.isfinite(e).any() else np.nan), flush=True)


if __name__ == "__main__":
    {"vacuum": part_vacuum, "breakup": part_breakup, "turned": part_turned, "heads": part_heads}[sys.argv[1]]()
