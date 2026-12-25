"""The waves' own inertia, and the pull in turning, at the inner end of the row of waves on the four-port net. Line Q964 and the last clause of Q965.

The row, its steps and the part of its last place that the rotor holds are those of ../hidden/hd_pull.py ("own", D = 0.8 hop). A slow turn of the
rotor by a small angle changes h = [[row, M], [M, -row]] by V = [[0, iM], [-iM, 0]]. Summed over filled levels m and empty ones n, for a two-part wave:
    g       = 1/2 sum |<m|V|n>|^2 / (e_n - e_m)^2      how fast the filled state changes (each pair of waves is counted twice, hence the half)
    inertia =     sum |<m|V|n>|^2 / (e_n - e_m)^3      so that a turn at the rate w stores inertia w^2 / 2
Both are given for a volume, in port lengths. A patch of the size K holds K^3 of it, sixteen two-part waves a family, and turns the place r by a share
that depends on its neighbors: c = mean |dX|^2 a direction, for rotors that point by chance, from ../cogging/cg_turn.py.

cg_row.py [WAVES IN THE ROW] [CELLS A SIDE]     writes out/row_N_M.json"""
import json, math, os, sys, time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "hidden"), os.path.join(HERE, "..", "node")]
import cg_turn as ct                                          # noqa: E402
from hd_free import draw, patches                             # noqa: E402
from hd_pull import row                                       # noqa: E402
from nd_step import VOLUME, WAYS, zone                        # noqa: E402

GRIP = .8
BOXES = [(16, 2), (16, 4), (24, 6), (24, 8)]


def row_sums(N, m):
    T, keep = row("own", N)
    k, n = zone(m), 8 * N
    V = np.block([[np.zeros((n, n)), 1j * GRIP * keep], [-1j * GRIP * keep, np.zeros((n, n))]])
    g, inertia, by_cost = 0., 0., np.zeros(60)
    for q in np.array_split(k, max(1, len(k) // 24)):
        h = np.einsum("kb,bij->kij", np.exp(1j * q @ WAYS.T), T)
        M = np.broadcast_to(GRIP * keep, h.shape)
        e, U = np.linalg.eigh(np.block([[h, M], [M, -h]]))
        x = abs(U[:, :, :n].conj().swapaxes(1, 2) @ V @ U[:, :, n:]) ** 2
        gap = e[:, None, n:] - e[:, :n, None]
        g += (x / gap ** 2).sum() / 2 / len(k)
        inertia += (x / gap ** 3).sum() / len(k)
        by_cost += np.histogram(gap, bins=60, range=(0, 12), weights=x / gap ** 3)[0] / len(k)
    return g / VOLUME, inertia / VOLUME, by_cost / VOLUME


def share(N, a, sharp, draws=12):
    """Mean |dX|^2 a place and direction when rotors point by chance."""
    at, _ = patches(N, a)
    rng = np.random.default_rng(11)
    return float(np.mean([ct.local(N, a, sharp, draw(len(at), rng, mean_out=False)) for _ in range(draws)])) / 9 / (N ** 3 / len(at))


if __name__ == "__main__":
    N, m = [int(x) for x in (sys.argv[1:] + ["12", "12"][len(sys.argv) - 1:])]
    start = time.time()
    d = json.load(open(os.path.join(HERE, "..", "hidden", "out", "pull_stiff_own.json")))["found"]
    v, full = d["speed, hop port lengths"], d["found"]["0.8"]["leftovers' weight, hops"]
    long, stiffness = v / full, d["found"]["0.8"]["stiffness times speed over weight squared"]
    g, inertia, by = row_sums(N, m)
    k = 2 * math.pi * np.fft.fftfreq(16)
    G0 = 4 * float((1 / (1 + k[:, None, None] ** 2 + k[None, :, None] ** 2 + k[None, None] ** 2)).mean())
    out = {"waves in the row": N, "cells a side": m, "speed": v, "full weight, hops": full, "own length, ports": long, "g a volume and two-part wave": g, "inertia a volume and two-part wave, a hop": inertia,
           "the row's pull in turning over the box's, same size in own lengths": 16 * g * long ** 3 / G0, "share of the inertia by what the change costs, steps of 0.2 hop": (by / by.sum()).tolist(), "found": {}}
    print(N, m, {a: b for a, b in out.items() if not isinstance(b, (list, dict))}, flush=True)
    for sharp in (2., 8.):
        for box in BOXES:
            K = box[1] / 2 ** (1 / 3)
            c = share(*box, sharp)
            I = 16 * inertia * (K * long) ** 3 * c
            out["found"][f"{sharp:g} at {K:.3f}"] = r = {"share of a place that turns along": c, "waves' own inertia, a hop": I, "first turn over the full weight": 9 / 2 / I / full, "voxels": 2 * (K * long) ** 3 / VOLUME}
            print(sharp, box, {a: round(b, 4) for a, b in r.items()}, round(time.time() - start), "s", flush=True)
    json.dump(out, open(os.path.join(HERE, "out", f"row_{N}_{m}.json"), "w"), indent=1)
