"""Test 3b, "why never two alike at one corner?": its simple numbers worked again, with a program of its own.
Paper sums only. Needs numpy and scipy.  python3 -I price_or_rule.py [three]     (3 seconds; with "three" some 6 minutes)

The setting is the spin thread's (section 9ME, question sheet ../../never-two-alike-rule-or-price/QUESTION.md):
ends (electron or positron, half unit up or down) sit at corners and step along seams; a pair on a seam counts 1, a step 0.75,
an end costs x (3: a light electron). Two ends of one charge at one corner may be closed (one way, +C) or open (three ways, +O).
ALL FLIP: ends that trade places count a minus. SHARE: they count a plus, and each crossing a quarter of a cycle.
"""
import itertools
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sla

PAIR = 1769.0                                   # joules in one pair at the widest voxel, 3.5e-29 m
HBARC, ALPHA, WIDE = 3.16152677e-26, 1 / 137.036, 3.5e-29
SIG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
SEAMS = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)   # four even seams at a corner


# ------------------------------------------------------------------ one corner: 7 states for each charge
def comes():
    """An end comes with its half unit up (0) or down (1). Two half units in the order (new, old), times sqrt 2 because the two are alike,
    taken apart into closed = (ud - du)/sqrt 2 and open = uu, (ud + du)/sqrt 2, dd."""
    r = 1 / np.sqrt(2)
    two = {(0, 1): r, (1, 0): -r}, {(0, 0): 1}, {(0, 1): r, (1, 0): r}, {(1, 1): 1}        # closed, then the three open ones
    out = np.zeros((2, 7, 7))
    for new in (0, 1):
        out[new, 1 + new, 0] = 1
        for old in (0, 1):
            for s, parts in enumerate(two):
                out[new, 3 + s, 1 + old] = np.sqrt(2) * parts.get((new, old), 0)
    return out


COME = comes()
ENDS = np.array([0, 1, 1, 2, 2, 2, 2])
CLOSED, OPEN = (np.arange(7) == 3) * 1, (np.arange(7) > 3) * 1
QE, QP = np.repeat(ENDS, 7), np.tile(ENDS, 7)                       # electrons and positrons in each of the 49 states of a corner
CORNER_CLOSED, CORNER_OPEN = np.repeat(CLOSED, 7) + np.tile(CLOSED, 7), np.repeat(OPEN, 7) + np.tile(OPEN, 7)


def seam_table(way, v, step, positron):
    """What one seam can do to its two corners (first one earlier in the row). way = (sign for trading places, sign for two unlike ends at one corner)."""
    trade, unlike = way
    one = np.eye(7)
    el = [np.kron(m, one) for m in COME]
    po = [np.kron(np.diag((-1.0) ** ENDS) if unlike < 0 else one, m) for m in COME]
    z = np.diag((-1.0) ** (QE + QP)) if trade < 0 else np.eye(49)
    quarter = 1 if trade < 0 else 1j
    pair = np.tensordot(v, SIG, 1) @ np.array([[0, 1], [-1, 0]])    # closed, then turned half a turn about the seam
    out = sp.csr_matrix((2401, 2401), dtype=complex)
    for k in (0, 1):
        for m, s in ((el, 1), (po, positron)):                      # a step from the first corner to the second: come there, after going here
            out = out - s * step * quarter * sp.kron(sp.csr_matrix(z @ m[k].T), sp.csr_matrix(m[k]))
        for l in (0, 1):
            out = out + quarter * pair[k, l] * sp.kron(sp.csr_matrix(el[k] @ z), sp.csr_matrix(po[l]))
            out = out + (-1 if trade < 0 else 1) * quarter * pair[k, l] * sp.kron(sp.csr_matrix(z @ po[l]), sp.csr_matrix(el[k]))
    out = (out + out.conj().T).tocsc()
    out.eliminate_zeros()
    return out


class Piece:
    """A few corners joined by seams, all states without charge in sum. most: at most so many ends (for dear ends)."""

    def __init__(self, n, seams, way, step=0.75, positron=1, most=99):
        self.n, names, charge, ends = n, np.zeros(1, np.int64), np.zeros(1, int), np.zeros(1, int)
        for c in range(n):
            names = np.add.outer(names, np.arange(49) * 49 ** c).ravel()
            charge = np.add.outer(charge, QE - QP).ravel()
            ends = np.add.outer(ends, QE + QP).ravel()
            keep = (abs(charge) <= 2 * (n - 1 - c)) & (ends + abs(charge) <= most)
            names, charge, ends = names[keep], charge[keep], ends[keep]
        self.names = names = np.sort(names)
        N = len(names)
        digit = np.array([names // 49 ** c % 49 for c in range(n)])
        self.ends, self.closed, self.open = (q[digit].sum(0) for q in (QE + QP, CORNER_CLOSED, CORNER_OPEN))
        odd = (QE + QP)[digit] % 2
        H = sp.csr_matrix((N, N), dtype=complex)
        for (a, b), v in seams:
            assert a < b
            W = seam_table(way, v, step, positron)
            key = digit[a] * 49 + digit[b]
            many = np.diff(W.indptr)[key]
            col = np.repeat(np.arange(N), many)
            at = np.repeat(W.indptr[key] - np.r_[0, np.cumsum(many)[:-1]], many) + np.arange(many.sum())
            new, value = W.indices[at], W.data[at]
            to = names[col] + (new // 49 - digit[a][col]) * 49 ** a + (new % 49 - digit[b][col]) * 49 ** b
            row = np.minimum(np.searchsorted(names, to), N - 1)
            ok = names[row] == to
            if way[0] < 0 and b - a > 1:
                value = value * (1 - 2 * (odd[a + 1:b].sum(0) % 2))[col]          # ends that stand between the two in the row
            H = H + sp.csr_matrix((value[ok], (row[ok], col[ok])), shape=(N, N))
        self.H = H

    def level(self, x, C=0.0, O=0.0):
        """Lowest level."""
        keep = np.flatnonzero(self.open == 0) if np.isinf(O) else np.arange(len(self.names))
        still = x * self.ends[keep] + C * self.closed[keep] + (0 if np.isinf(O) else O * self.open[keep])
        H = self.H[keep][:, keep] + sp.diags(still.astype(float))
        if len(keep) < 600:
            return np.linalg.eigvalsh(H.toarray())[0]
        v0 = np.zeros(len(keep), complex)
        v0[np.flatnonzero(self.names[keep] == 0)[0]] = 1
        return sla.eigsh(H.astype(np.complex128), k=1, which="SA", v0=v0 + 1e-3, tol=1e-7, ncv=14)[0][0]

    def dear(self, C=0.0, O=0.0):
        """Fourth order for dear ends, times the price cubed. C and O in prices."""
        keep = np.flatnonzero(self.open == 0) if np.isinf(O) else np.arange(len(self.names))
        still = self.ends[keep] + C * self.closed[keep] + (0 if np.isinf(O) else O * self.open[keep])
        H, zero = self.H[keep][:, keep], self.names[keep] == 0
        g = np.where(zero, 0, -1 / np.where(zero, 1, still))
        first = H @ zero.astype(complex)
        E2 = np.vdot(first, g * first).real
        second = H @ (g * first)
        return np.vdot(second, g * second).real - E2 * np.vdot(first, g * g * first).real


FLIP, SHARE, SEED = (-1, -1), (1, 1), (1, -1)
one = [((0, 1), SEAMS[0])]
two = [((0, 1), SEAMS[0]), ((1, 2), -SEAMS[1])]                     # corner 1 is the shared one; a seam's way as it leaves its first corner


def endless(pieces):
    """Fourth order needs one seam and two seams that meet. A corner of the endless net has four seams, each shared by two corners, and six pairs of seams."""
    e1, e2 = pieces
    return (2 * e1 + 6 * (e2 - 2 * e1)) / 6


print("1. Dear ends, by hand: how much lower all flip lies for each two seams that meet at a corner, in units of 1/x^3, on a net where every corner has four even seams")
CASES = (((0, np.inf), 1), ((0, 0), -2), ((0, 8), 0), ((4, 4), -1), ((4, 20), 0))
low = {co: endless([Piece(n, s, FLIP, most=4).dear(*co) for n, s in ((2, one), (3, two))]) for co, _ in CASES}
for name, way in (("sharing", SHARE), ("a minus for two unlike ends only", SEED)):
    for positron in (-1, 1):
        rows = [endless([Piece(n, s, way, positron=positron, most=4).dear(*co) for n, s in ((2, one), (3, two))]) - low[co] for co, _ in CASES]
        print(f"   against {name}, positrons {'alike' if positron > 0 else 'with the other sign'}: " + "; ".join(f"C={c:g}x O={o:g}x {r:+.4f}" for ((c, o), _), r in zip(CASES, rows)))
print("   the formula 1/(1+C/4x) - 3/(1+O/4x) says " + ", ".join(f"{h:+d}" for _, h in CASES))


def told(text, here, there):
    print(f"   {text}: {here}   (thread: {there})")


print("2. A light electron, x = 3: level at one corner of the endless net, added up from pieces with one and two seams"
      + (", then three" if "three" in sys.argv else ""))
three = {"star": (4, [((0, 1), SEAMS[0]), ((1, 2), -SEAMS[1]), ((1, 3), -SEAMS[2])]),
         "straight": (6, [((0, 1), SEAMS[0]), ((1, 2), -SEAMS[1]), ((2, 3), SEAMS[0])]),
         "bent": (12, [((0, 1), SEAMS[0]), ((1, 2), -SEAMS[1]), ((2, 3), SEAMS[2])])}
COSTS = ((0.1, 0.1), (0, 12), (0, 24), (0, np.inf))
SAID = {("all flip", 1): "-1.4004, -1.2949, -1.3598", ("sharing", -1): "-1.4004, -1.7392, -1.8389", ("sharing", 1): "-1.5067, -1.7088, -1.6971"}
for (name, positron), way in ((("all flip", 1), FLIP), (("sharing", -1), SHARE), (("sharing", 1), SHARE)):
    small = [Piece(n, s, way, positron=positron) for n, s in ((2, one), (3, two))]
    big = {k: Piece(4, s, way, positron=positron) for k, (_, s) in three.items()} if "three" in sys.argv else {}
    for C, O in COSTS if not big else COSTS[:3]:
        e1, e2 = (p.level(3, C, O) for p in small)
        w2 = e2 - 2 * e1
        sums = [2 * e1, 2 * e1 + 6 * w2]
        if big:
            sums.append(sums[1] + sum(three[k][0] * (p.level(3, C, O) - (3 if k == "star" else 2) * w2 - 3 * e1) for k, p in big.items()))
        print(f"   {name}, positrons {positron:+d}, C = {C:g}, O = {O:g}: " + ", ".join(f"{x:.4f}" for x in sums)
              + (f"   (thread: {SAID[name, positron]})" if C else ""))
