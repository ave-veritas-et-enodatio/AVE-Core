"""Added after the lines were fixed: would charges that count plain in every way take up the voxels' turning, and the voxel's own rule, by themselves?

Usage: ok_weak.py <command> <folder for the output>
  plain_star, plain_block   charges with neither rule against charges with both, at the balance, for swaps from 0 to 3; one voxel with its four neighbors and ten charges,
                            or the closed block of 4 with eight. neither: no voxel turns and none has a rule of its own, so charges only keep out of each other's place,
                            up and down read along two directions. both: charges that exclude everywhere, from the levels of one charge
  weak                      a weak swap: what it brings to second order, in units of the hop times the swap squared, with each rule and without
                            (1) by hand, for a voxel of the endless net   (2) from one charge lifted out, on closed nets of L^3 cells
                            (3) the same on the two small systems, against exact levels at a swap of 0.1

With the store at the balance or above it and no swap, every voxel holds two charges in the turned pattern and nothing moves. A weak swap lifts one of them into the
plain pattern on a neighbor and leaves an empty place. Both run on by plain hops, the charge with -1. The empty place runs with +1 if charges on different voxels count
plain, and with -1 if they count minus (voxels that turn). If the rule on one voxel differs from the rule between voxels, a move of the empty place that begins or ends
on the charge's voxel gets one more minus.
Energies are in units of the plain hop."""
import os, sys
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import minres

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "notch")]
from nt_voxel import patterns  # noqa: E402
from ok_voxel import PORTS, Voxels, block, excluding, one_charge, save  # noqa: E402

STAR = [(0, 1 + k, k) for k in range(4)]
RULES = {"both rules": (True, True), "turning alone": (True, False), "own rule alone": (False, True), "neither": (False, False)}      # voxels turn, voxels have their own rule


def run_plain(which, folder):
    contacts, V, n = (STAR, 5, 10) if which == "star" else (block(4), 4, 8)
    out = {}
    for s in (0.0, 0.5, 1.0, 1.25, 1.5, 2.0, 3.0):
        both = np.linalg.eigvalsh(one_charge(contacts, V, np.ones(4), s=s))[:n].sum() if which == "star" else min(v[0] for v in excluding(contacts, V, n, True, s=s).values())
        neither = {"up and down along %s" % (axis,): Voxels(contacts, [0] * V, n, s=s, own=False, axis=axis).lowest(1e-9, 1e-5) for axis in ((0, 0, 1), (1, 1, 1))}
        out["swap %g" % s] = {"both": float(both), "neither": neither, "neither lies higher by": min(neither.values()) - float(both)}
    save(folder, "plain_" + which, out)


def by_hand(M, points):
    """For a voxel of the endless net. f is the sum of the four hops of a wave, |f| exp(i phi). The swap pairs a charge and an empty place in waves alike by the slope of |f|,
    and in waves of opposite step by |f| times the slope of phi. The first kind is cheap (2M - 2|f|) if voxels turn, the second if they do not."""
    t = (np.arange(points) + .5) / points
    x = np.stack(np.meshgrid(t, t, t, indexing="ij"), -1).reshape(-1, 3)
    k = x @ (2 * np.pi * np.linalg.inv(PORTS[:3] - PORTS[3]).T)
    e = np.exp(1j * k @ PORTS.T)
    f = e.sum(1)
    r = abs(f)
    slope = (e @ PORTS) * (f.conj() / r)[:, None]
    alike, opposite = (slope.imag ** 2).sum(1), (slope.real ** 2).sum(1)
    cheap = M / (M * M - r * r)
    return {"voxels turn": float(-np.mean(alike * cheap + opposite / M)), "voxels do not turn": float(-np.mean(alike / M + opposite * cheap))}


def solved(H, source):
    x, bad = minres(H, source, rtol=1e-11, maxiter=20000)
    assert bad == 0 and np.linalg.norm(H @ x - source) < 1e-6
    return float(source @ x)


def on_net(L, M, turns, own):
    """One charge lifted out of a closed net of L^3 cells, the whole at rest: the state is told by the kinds of voxel (p of the charge, h of the empty place) and the cell r of the empty place seen from the charge."""
    r = np.stack(np.meshgrid(*[np.arange(L)] * 3, indexing="ij"), -1).reshape(-1, 3)
    cell = lambda q: np.mod(q, L) @ (L * L, L, 1)
    at = lambda p, h, q: (2 * p + h) * L ** 3 + cell(q)
    here = lambda p, h, q: (p == h) & (cell(q) == 0)
    H, source = 2 * M * sp.identity(4 * L ** 3, format="csr"), np.zeros(4 * L ** 3)
    for k, t in enumerate(np.vstack([np.eye(3, dtype=int), np.zeros(3, int)])):                       # port k joins a voxel of the first kind to one of the second in the cell t further on
        for p in (0, 1):
            for h in (0, 1):
                start = at(p, h, r)
                there = r + t if p else r - t                                                         # the charge goes over
                H = H + sp.csr_matrix((-np.ones(L ** 3), (at(1 - p, h, there), start)), shape=H.shape)
                there = r - t if h else r + t                                                         # the empty place goes over
                size = (-1 if turns else 1) * np.where((here(p, h, r) | here(p, 1 - h, there)) & (turns != own), -1.0, 1.0)
                H = H + sp.csr_matrix((size, (at(p, 1 - h, there), start)), shape=H.shape)
        source[at(0, 1, t)] += PORTS[k][0]
        source[at(1, 0, -t)] -= PORTS[k][0]
    assert abs(H - H.T).max() < 1e-13
    return -2 * 3 * solved(H, source) / 2                                                             # two half units and three axes alike; two voxels to a cell


def on_block(contacts, V, M, turns, own, u):
    """The same for any closed set of contacts with signs u: the charge on voxel i, the empty place on voxel j. For all its voxels together."""
    at = lambda i, j: i * V + j
    H, source, all_ = 2 * M * np.eye(V * V), np.zeros((3, V * V)), np.arange(V)
    for (a, b, k), sign in zip(contacts, u):
        for x, y in ((a, b), (b, a)):                                                                  # from y to x
            H[at(x, all_), at(y, all_)] -= sign
            H[at(all_, x), at(all_, y)] += (-1 if turns else 1) * sign * np.where(((all_ == x) | (all_ == y)) & (turns != own), -1, 1)
        source[:, at(a, b)] += sign * PORTS[k]
        source[:, at(b, a)] -= sign * PORTS[k]
    return -2 * sum(solved(H, v) for v in source if abs(v).max())


def run_weak(folder):
    out = {"by hand, a voxel of the endless net": {}, "closed nets, a voxel": {}, "small systems, all together": {}}
    for M in (4.0, 4.5, 5.0, 6.0):
        out["by hand, a voxel of the endless net"]["store %g" % M] = {"%d points a side" % n: by_hand(M, n) for n in (48, 96)}
        out["closed nets, a voxel"]["store %g" % M] = {"%d cells a side" % L: {name: on_net(L, M, *rule) for name, rule in RULES.items()} for L in (6, 8, 12)}
    s = 0.1
    for name, contacts, V, n in (("one voxel with its four neighbors", STAR, 5, 10), ("closed block of 4", block(4), 4, 8)):
        found = out["small systems, all together"][name] = {}
        for rule, (turns, own) in RULES.items():
            signs = list(patterns(contacts, V)) if turns and V == 4 else [np.ones(len(contacts))]
            seats = [0.5 * turns] + [0] * 4 if V == 5 else [0.5 * turns] * 4
            found[rule] = {"second order": min(on_block(contacts, V, 4.0, turns, own, u) for u in signs), "exact, at a swap of 0.1": (Voxels(contacts, seats, n, s=s, own=own).lowest(1e-10, 1e-5) + 8 * V) / s ** 2}
    save(folder, "weak", out)


if __name__ == "__main__":
    command, folder = sys.argv[1:3]
    run_weak(folder) if command == "weak" else run_plain(command.split("_")[1], folder)
