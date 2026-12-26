"""Do ends of rows exclude? Three moves in two orders, read at the voxel where they meet (Q2085). By hand first; this repeats it by numbers.

Voxel i touches j, l and k. One end sits on j, another on l. First order: the end from j goes over i on to k, then the end from l comes to
i. Second order: the end from l goes over i on to k, then the end from j comes to i. In both orders the same three walls carry a line, and
one end is on k and one on i. Things that do not exclude give the same state both times, things that exclude give it with a minus (Levin
and Wen, cond-mat/0302460, equation 4).
Voxel i then holds four halves: a toward j, b toward l, c toward k, and d, the loose half of the end that stays. First order: a with c make
the first whole unit, b with d the second. Second order: b with c the first, a with d the second. Voxel i puts its two units together to 0, 1
or 2 in all. Two kinds of voxel: one that only knows its total, and one that keeps its two units apart.
Rows go on beyond j and l (they are even ones, and see nothing); k's own unit hands the half c on to its far side, by -1/3 (the even row of 1987).
"""
import numpy as np

import re_common as re

S, L = re.SIGMA, re.L
r = 1 / np.sqrt(2)
UNIT = np.array([[1, 0, 0, 0], [0, r, r, 0], [0, 0, 0, 1]], complex)     # two halves to one whole unit, in the basis of L


def together(u):
    """Two whole units to u in all: one row for each state of the total."""
    J = [np.kron(l, np.eye(3)) + np.kron(np.eye(3), l) for l in L]
    e, v = np.linalg.eigh(sum(j @ j for j in J))
    return v[:, np.abs(e - u * (u + 1)) < 1e-9].conj().T


def order(first):
    """From the halves a, b, c, d to two whole units."""
    m = np.einsum("mac,nbd->mnabcd", UNIT.reshape(3, 2, 2), UNIT.reshape(3, 2, 2))
    if not first:
        m = m.transpose(0, 1, 3, 2, 4, 5)                               # a and b change roles
    return m.reshape(9, 16)


def compare(u, knows_total_only):
    C = together(u)
    keep = C if knows_total_only else C.conj().T @ C
    A, B = keep @ order(True), keep @ order(False)
    out = {}
    for name, sign in (("alike", 1.), ("opposite", -3.)):               # the loose half on k's far side, and d
        value = []
        for one, two in ((A, A), (A, B), (B, B)):
            Y = np.einsum("abcdabef->cdef", (one.conj().T @ two).reshape([2] * 8)).reshape(4, 4)
            plain = np.trace(Y).real / 4
            tied = sum(np.trace(np.kron(s, s) @ Y) for s in S).real / 12
            value.append(plain - tied * sign / 3)
        out[name] = float(value[1] / np.sqrt(value[0] * value[2]))
    return out


out = {"units put together to %d, %s" % (u, "voxel knows its total only" if t else "voxel keeps its two units apart"): compare(u, t) for u in (2, 1, 0) for t in (True, False)}
re.save("swap.json", out)
for k, v in out.items():
    print(k, {n: round(x, 12) for n, x in v.items()})
