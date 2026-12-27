"""The third sign turned over at one corner or two of a whole uneven foam: does the vacuum gain? (after the independent check of question 157q, its point C1)

Usage: co_turned_corner.py seam kind voxels seed tie seam wide ...     both corners of this seam, then each of them alone; wide: so many more states of the foam besides the 16 to begin with
       co_turned_corner.py strong kind voxels seed tie many            the same at so many of the strongest seams, narrowest space only

The flip rule (- - -) is a sea of free ends, exact on the whole foam. At the turned corners an electron and a positron trade places with a plus, (- - +): every step or pair that brings a
positron there or takes one away counts a minus for each electron standing there. That is worked in full in a small room: what the turned corners share with the filled and with the empty
states of the sea, 16 for two corners, and the few longest waves that cost nothing; more if asked for, taken one
layer further out. The rest of the sea stays as it is. So every number is a limit from above: below nought is
strict, above nought may still come down. Ring signs as the longest wave wants them, positrons step like electrons, the price is what the steps give back.
Unit: a pair on Kelvin's foam, 1,769 J at 3.5e-29 m; both corners together.
"""
import itertools
import sys

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh

from co_common import save
from co_uneven import foam, matrix


def room(h, near, wide):
    """The modes at the turned corners and their share in the filled and in the empty states, and `wide` more, the strongest of the next layer. Gives the sea's matrix there and how many are filled."""
    w, v = np.linalg.eigh(h)
    still = abs(w) < 1e-6                               # ends that cost nothing at all, the longest waves: half of them are filled, and all are taken into the room
    assert (w < -1e-6).sum() + still.sum() // 2 == len(w) // 2
    halves = []
    for part in (v[:, w < -1e-6], v[:, w > 1e-6]):
        x = part @ part[near].conj().T                  # the near modes, seen by this half
        u, s, _ = np.linalg.svd(x, full_matrices=False)
        halves.append(u[:, s > 1e-9])
    if wide:
        for k, q in enumerate(halves):
            x = h @ q - q @ (q.conj().T @ h @ q)
            u, s, _ = np.linalg.svd(x, full_matrices=False)
            halves[k] = np.hstack([q, u[:, :wide // 2]])
    A = np.hstack(halves + [v[:, still]])
    D = np.zeros((len(h), len(near)), complex)
    D[near, range(len(near))] = 1
    u, s, _ = np.linalg.svd(A - D @ (D.conj().T @ A), full_matrices=False)
    A = np.hstack([D, u[:, s > 1e-7]])
    return A.conj().T @ h @ A, halves[0].shape[1] + still.sum() // 2


def cost(h, filled, corners, modes):
    """The lowest level with these corners turned, less the sea's. modes: for each of them its two electron modes and its two of positrons."""
    M, st = len(h), None
    st = np.sort(np.array([sum(1 << i for i in c) for c in itertools.combinations(range(M), filled)], np.int64))
    minus = [1 - 2 * (np.bitwise_count(st & sum(1 << i for i in e)).astype(int) & 1) for e, _ in modes]
    row, col, val = [np.arange(len(st))], [np.arange(len(st))], [sum(h[i, i].real * (st >> i & 1) for i in range(M)).astype(complex)]
    for i, j in itertools.permutations(range(M), 2):
        if abs(h[i, j]) < 1e-12:
            continue
        who = np.flatnonzero((st >> j & 1 == 1) & (st >> i & 1 == 0))
        between = ((1 << max(i, j)) - 1) & ~((1 << min(i, j) + 1) - 1)
        x = h[i, j] * (1 - 2 * (np.bitwise_count(st[who] & between).astype(int) & 1))
        for k in corners:
            if (i in modes[k][1]) != (j in modes[k][1]):
                x = x * minus[k][who]
        row.append(np.searchsorted(st, st[who] ^ (1 << i) ^ (1 << j))), col.append(who), val.append(x)
    H = sp.csr_matrix((np.concatenate(val), (np.concatenate(row), np.concatenate(col))), shape=(len(st),) * 2)
    sea = np.sort(np.linalg.eigvalsh(h))[:filled].sum()
    return float(eigsh(H, k=1, which="SA", tol=1e-7, v0=np.random.default_rng(157).normal(size=len(st)) + 0j, return_eigenvectors=False)[0] - sea), len(st)


def look(net, h, e, wide, which=((0, 1), (0,), (1,))):
    n, out = net.n, []
    near = [m for c in net.seams[e] for m in (2 * c, 2 * c + 1, 2 * n + 2 * c, 2 * n + 2 * c + 1)]
    small, filled = room(h, near, wide)
    modes = [((4 * k, 4 * k + 1), (4 * k + 2, 4 * k + 3)) for k in (0, 1)]
    assert abs(cost(small, filled, (), modes)[0]) < 1e-5
    return [cost(small, filled, c, modes) for c in which]


if __name__ == "__main__":
    what, kind, voxels, seed, tie = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    net, (step, pair, price), length = foam(kind, voxels, seed, tie)
    h, rows = matrix(net, np.ones(len(net.seams)), step, pair, price), []
    w = np.linalg.eigvalsh(h)
    print(f"{kind} {voxels} {seed}, {tie}: {net.n} corners, the flip rule {(w[w < 0].sum() + 2 * price.sum()) / net.n:.5f} a corner, one more end costs at least {abs(w).min():.4f}", flush=True)
    todo = [(int(sys.argv[6]), int(x)) for x in sys.argv[7:]] if what == "seam" else [(int(e), 0) for e in np.argsort(-step)[:int(sys.argv[6])]]
    for e, wide in todo:
        got = look(net, h, e, wide, ((0, 1), (0,), (1,)) if what == "seam" else ((0, 1),))
        rows.append(dict(seam=e, corners=net.seams[e], step=float(step[e]), length=float(length[e]), wide=wide, states=got[0][1], both=got[0][0], alone=[x[0] for x in got[1:]]))
        print(f"seam {e}, corners {net.seams[e]}, step {step[e]:.1f}, length {length[e]:.4f}, {got[0][1]} states: both turned {got[0][0]:+.4f}" + (f", one alone {got[1][0]:+.4f} and {got[2][0]:+.4f}" if len(got) > 1 else ""), flush=True)
    save(f"turned_{'_'.join(sys.argv[1:])}.json", rows)
