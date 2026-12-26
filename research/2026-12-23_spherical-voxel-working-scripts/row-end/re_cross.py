"""What does a voxel do where two rows meet (Q2086)?

Usage: re_cross.py <magnet|store> [voxels in an arm]
One voxel in the middle, four arms of voxels with one unit each, every arm closed by half a unit that stands for the rest of its row. A cross
has no closed loop, so with even contacts the half turns can be taken out by turning frames, and all couplings read S . S.
  magnet  neighbors want opposite units: J S . S on every contact. The middle voxel takes L units at a price of U L (L + 1) / 2.
  store   contacts that only store, as a flywheel or a coil: energy U/2 sum K_uv S_u . S_v, K the inverse of 1 + nu D, D the table of who
          touches whom (rows/rw_rows.py has the same for one row). nu: the contact's inertia over the voxel's.
Energies in U, the price of one unit on one voxel.
"""
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl

import re_common as re


def states(sizes):
    """All states with no unit left over along the axis; sizes are twice the units of each voxel. Rows: voxels, entries twice the part along."""
    grids = [np.arange(-s, s + 1, 2, dtype=np.int8) for s in sizes]
    left = np.zeros((1, 0), np.int8)
    for i, g in enumerate(grids):
        left = np.concatenate([np.repeat(left, len(g), 0), np.tile(g, len(left))[:, None]], 1)
        rest = sum(sizes[i + 1:])
        left = left[np.abs(left.sum(1, dtype=int)) <= rest]
    return left


def lowest(sizes, coupling, k=1):
    """Lowest level of sum over pairs coupling[u, v] S_u . S_v."""
    m = states(sizes)
    weight = np.cumprod([1] + [s + 1 for s in sizes[:-1]]).astype(np.int64)
    code = ((m + np.array(sizes)) // 2).astype(np.int64) @ weight
    order = np.argsort(code)
    m, code = m[order].astype(float) / 2, code[order]
    size = len(code)
    diag = np.zeros(size)
    H = sp.csr_matrix((size, size))
    for u in range(len(sizes)):
        for v in range(u + 1, len(sizes)):
            J = coupling[u, v]
            if abs(J) < 1e-14 or not sizes[u] or not sizes[v]:
                continue
            diag += J * m[:, u] * m[:, v]
            su, sv = sizes[u] / 2, sizes[v] / 2
            ok = np.nonzero((m[:, u] < su) & (m[:, v] > -sv))[0]
            amp = J / 2 * np.sqrt(su * (su + 1) - m[ok, u] * (m[ok, u] + 1)) * np.sqrt(sv * (sv + 1) - m[ok, v] * (m[ok, v] - 1))
            to = np.searchsorted(code, code[ok] + weight[u] - weight[v])
            hop = sp.csr_matrix((amp, (to, ok)), (size, size))
            H = H + hop + hop.T
    H = H + sp.diags(diag)
    if size < 400:
        return float(np.linalg.eigvalsh(H.toarray())[0])
    return float(spl.eigsh(H, k=k, which="SA", v0=np.random.default_rng(1).normal(size=size), return_eigenvectors=False)[0])


def tree(length):
    """Who touches whom: voxel 0 in the middle, four arms of `length` voxels and one closing half unit each."""
    n = 1 + 4 * (length + 1)
    touch = np.zeros((n, n))
    for arm in range(4):
        before = 0
        for i in range(length + 1):
            at = 1 + arm * (length + 1) + i
            touch[before, at] = touch[at, before] = 1
            before = at
    return touch


def run(kind, length):
    touch = tree(length)
    out = dict(kind=kind, voxels_in_an_arm=length)
    arm = ([2] * length + [1]) * 4
    if kind == "magnet":
        e = [lowest([2 * u] + arm, touch) for u in (0, 1, 2)]              # in J
        out["lowest_in_J"] = e
        out["adding_beats_cancelling_from"] = 3 / (e[0] - e[2])
        out["one_unit_beats_none_from"] = 1 / (e[0] - e[1])
        out["two_units_beat_one_from"] = 2 / (e[1] - e[2])
        out["a_row_pays_for_itself_from"] = 1 / 1.40148404
        for J in (0.3, 0.5, 1 / 1.40148404, 1., 2., 5.):
            out["J = %.4f" % J] = [J * e[u] + u * (u + 1) / 2 for u in (0, 1, 2)]
    else:
        lap = np.diag(touch.sum(1)) - touch
        for nu in (0.1, 0.3, 1., 3., 10., 30.):
            K = np.linalg.inv(np.eye(len(touch)) + nu * lap)
            e = []
            for u in (0, 1, 2):
                sizes = np.array([2 * u] + arm)
                own = 0.5 * float(np.diag(K) @ (sizes / 2 * (sizes / 2 + 1)))
                e.append(own + lowest(list(sizes), K))
            out["strength %g" % nu] = e
    re.save("cross_%s_%d.json" % (kind, length), out)
    for key, v in out.items():
        print(key, np.round(v, 4) if isinstance(v, list) else v, "" if not (isinstance(v, list) and len(v) == 3) else "lowest with %d units" % int(np.argmin(v)))


if __name__ == "__main__":
    run(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2)
