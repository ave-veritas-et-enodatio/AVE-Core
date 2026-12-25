"""What comes with a trap at nought (Q1609): the states by filling, their charges and spins, and how far the charge's own field parts them.

First way: operators as matrices, states counted. Second way, for the parting: closed 5/16 of 1/137 against the integral over the wave itself.
"""
import itertools

import numpy as np

from le_lib import ALPHA, save

UP = np.array([[0, 1], [0, 0]], complex)
Z = np.diag([1, -1]).astype(complex)
I2 = np.eye(2)
SIG = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), Z]


def kron(*m):
    out = np.eye(1)
    for a in m:
        out = np.kron(out, a)
    return out


def fillers(n):
    """n filling operators that change sign when swapped."""
    return [kron(*([Z] * k + [UP] + [I2] * (n - k - 1))) for k in range(n)]


def table(charge, spin):
    """States by charge and by the size of the spin."""
    S2 = sum(s @ s for s in spin) if spin is not None else np.zeros_like(charge)
    val, vec = np.linalg.eigh(charge + 1e-3 * S2)
    rows = {}
    for k in range(len(val)):
        v = vec[:, k]
        q, s2 = np.vdot(v, charge @ v).real, np.vdot(v, S2 @ v).real
        key = "charge %+.1f, spin %.1f" % (round(q, 6) + 0.0, (np.sqrt(1 + 4 * round(s2, 6)) - 1) / 2)
        rows[key] = rows.get(key, 0) + 1
    return rows


one = fillers(1)
q1 = one[0].conj().T @ one[0] - 0.5 * np.eye(2)
two = fillers(2)
q2 = sum(c.conj().T @ c for c in two) - np.eye(4)
spin2 = [0.5 * sum(SIG[a][i, j] * two[i].conj().T @ two[j] for i, j in itertools.product(range(2), repeat=2)) for a in range(3)]

# three waves without charge, each its own opposite: g_i g_j + g_j g_i = 2
g3 = SIG
eps = np.zeros((3, 3, 3))
for p in itertools.permutations(range(3)):
    eps[p] = np.linalg.det(np.eye(3)[list(p)])
turn = lambda g: [-0.25j * sum(eps[a, b, c] * g[b] @ g[c] for b, c in itertools.product(range(3), repeat=2)) for a in range(3)]
s3 = turn(g3)
closes = max(np.abs(s3[a] @ s3[b] - s3[b] @ s3[a] - 1j * sum(eps[a, b, c] * s3[c] for c in range(3))).max() for a in range(3) for b in range(3))

# two ends, three such waves at each: six in all
c = fillers(3)
six = [f(x) for x in c for f in (lambda x: x + x.conj().T, lambda x: -1j * (x - x.conj().T))]
left, right = turn(six[:3]), turn(six[3:])
sizes = [np.linalg.eigvalsh(sum(s @ s for s in side)) for side in (left, right)]
even = kron(Z, Z, Z)
split = [int(round(v)) for v in ((np.trace(np.eye(8)) + np.trace(even)).real / 2, (np.trace(np.eye(8)) - np.trace(even)).real / 2)]

# how far the charge's own field parts the twins: the wave at nought falls off as exp(-r) on both halves
r = np.linspace(1e-4, 25, 40001)
dens = np.exp(-2 * r) / np.pi
inside = np.concatenate(([0], np.cumsum(0.5 * (4 * np.pi * (r[1:] ** 2 * dens[1:] + r[:-1] ** 2 * dens[:-1])) * np.diff(r))))
field = 0.5 * np.trapezoid(inside ** 2 / r ** 2, r) + 0.5 / 25
out = {
    "one wave at nought": table(q1, None),
    "two that make up half a unit of spin": table(q2, spin2),
    "three without charge, one end": {"states": 2, "spin squared": float(np.linalg.eigvalsh(sum(s @ s for s in s3)).mean()), "largest miss of the turning rule": float(closes)},
    "three without charge at each of two ends": {"states": 8, "spin squared at each end, least and largest": [float(v) for s in sizes for v in (s.min(), s.max())],
                                                 "states with an even and an odd number of waves": split, "states of two spins of one half": 4},
    "the same at 2n ends, n = 1, 2, 3: states of one evenness over those of that many spins": [2 ** (3 * n - 1) / 4 ** n for n in (1, 2, 3)],
    "the charge's own field parts the empty and the full state from the other two by, over the free rate: closed, by the integral": [5 / 16 * ALPHA, float(field * ALPHA)],
}
save("twins", out)
