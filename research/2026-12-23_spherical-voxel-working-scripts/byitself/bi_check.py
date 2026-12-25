"""A second working that shares nothing with bi_levels.py, bi_levels.c and bi_run.py: the hops are written out place by place in one sparse table, and scipy finds the lowest level.

Usage: bi_check.py <folder of outputs>
It works again, at the balance with a swap of 1.5, the closed nets of four voxels for all four vacuums and the levels of one voxel with its four neighbors, compares them with the
saved outputs and saves what it found as check.json."""
import itertools, json, math, os, sys

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh

folder = sys.argv[1]
M, S = 4.0, 1.5
PAULI = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
PORTS = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / math.sqrt(3)
UPDOWN = {"cube axis": (0, 0, 1), "port": (1, 1, 1), "any direction": (0, 0, 1)}
RULES = {"plain": (False, False), "turning": (False, True), "own": (True, False), "both": (True, True)}         # does it count minus on one voxel, and between voxels?


def hop(port, axis):
    """What a crossing does, from the four places on the second voxel to the four on the first: up and down in the plain pattern, then up and down in the turned one."""
    along = lambda n: np.einsum("i,ijk->jk", n, PAULI)
    table = np.kron(np.diag([-1, 1]), np.eye(2)) + 1j * S * np.kron([[0, 1], [1, 0]], along(PORTS[port]))
    read = np.kron(np.eye(2), np.linalg.eigh(along(np.array(UPDOWN[axis]) / np.linalg.norm(UPDOWN[axis])))[1])
    return read.conj().T @ table @ read


def level(contacts, voxels, vacuum, axis, phases=(1, 1, 1, 1)):
    """The lowest level with two charges for each voxel. contacts: (voxel of the first kind, voxel of the second, port)."""
    own, between = RULES[vacuum]
    ways = np.array([w for w in range(16 ** voxels) if bin(w).count("1") == 2 * voxels])
    before = lambda v, p: ((1 << p) - 1 << 4 * v if own else 0) | (16 ** v - 1 if between else 0)             # the filled places that a charge at this place is counted against
    odd = np.array([bin(x).count("1") & 1 for x in range(1 << 16)])
    sign = lambda w, mask: 1 - 2 * (odd[w & mask & 0xFFFF] ^ odd[(w & mask) >> 16])
    rest = sum(M * ((ways >> 4 * v + p) & 1) * (1 if p < 2 else -1) for v in range(voxels) for p in range(4))
    rows, columns, values = [], [], []
    for a, b, port in contacts:
        T = hop(port, axis) * phases[port]
        for p, q in itertools.product(range(4), repeat=2):
            if abs(T[p, q]) > 1e-14:
                here = np.flatnonzero((ways >> 4 * b + q & 1 == 1) & (ways >> 4 * a + p & 1 == 0))
                left = ways[here] ^ 1 << 4 * b + q
                rows.append(np.searchsorted(ways, left ^ 1 << 4 * a + p))
                columns.append(here)
                values.append(T[p, q] * sign(ways[here], before(b, q)) * sign(left, before(a, p)))
    H = sp.csr_matrix((np.concatenate(values), (np.concatenate(rows), np.concatenate(columns))), shape=(len(ways),) * 2)
    return float(eigsh(H + H.conj().T + sp.diags(rest.astype(float)), k=1, which="SA", tol=1e-9, return_eigenvectors=False)[0])


out, read = {}, lambda name: json.load(open(os.path.join(folder, name + ".json"), encoding="utf-8"))
for vacuum in RULES:
    known = read("closed_2_%s_4_1.5_4" % vacuum)
    for axis, found in known.items():
        if isinstance(found, dict):
            for (net, _), mean in zip(found["nets"], found["mean for each net"]):
                contacts = [(2 * i, 2 * ((i + j) % 2) + 1, k) for i in range(2) for j, ports in enumerate(net) for k in ports]
                grid = [np.exp(2j * math.pi * (np.array(n) + .5) / 4) for n in itertools.product(range(4), repeat=3) if n[0] < 2]
                mine = np.mean([level(contacts, 4, vacuum, axis, (1, *g)) for g in grid]) / 4
                out["%s, %s, closed net %s" % (vacuum, axis, net)] = {"for one voxel, here": mine, "saved": mean, "difference": abs(mine - mean)}
star = read("first_star")
for axis in ("cube axis", "port"):
    for vacuum, name in (("plain", "none"), ("both", "0 1 2 3 4")):
        mine, saved = level([(0, 1 + k, k) for k in range(4)], 5, vacuum, axis), star[axis]["level by voxels with both rules"][name]
        out["%s, %s, one voxel with its neighbors" % (vacuum, axis)] = {"here": mine, "saved": saved, "difference": abs(mine - saved)}
out["largest difference"] = max(x["difference"] for x in out.values())
json.dump(out, open(os.path.join(folder, "check.json"), "w", encoding="utf-8"), indent=1)
print(json.dumps(out, indent=1))
