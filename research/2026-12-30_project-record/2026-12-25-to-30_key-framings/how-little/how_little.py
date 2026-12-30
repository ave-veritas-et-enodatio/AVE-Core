"""Two alike at one corner, after its check, and how little a corner has to hold: the simple numbers worked again.
Paper sums only, a program of its own. Needs numpy and scipy.   python3 -I how_little.py     (about a minute)

Setting (the spin thread's, sections 9ME and 9MJ): ends (electron or positron, half unit up or down) sit at corners, four seams each.
An end costs x pairs, a seam makes a pair on its two corners (pull 1, turned half a turn about the seam) and passes an end on (step 0.75).
Nobody but Claude has read this. It is a second look at simple numbers, no check of the whole.
"""
import itertools
import math

import numpy as np
import scipy.optimize as opt
import scipy.sparse as sp
import scipy.sparse.linalg as sla

HBARC, ALPHA = 3.16152677e-26, 1 / 137.036
WIDE, QUOTED, ELECTRON = 3.5e-29, 1e-31, 8.187e-14
PAIR_WIDE = 1769.0                                       # joules in one pair at the widest voxel
PAIR = PAIR_WIDE * WIDE / QUOTED                         # and at the size we quote
STEP = 0.75
SIG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def joules(p):
    return f"{p * PAIR_WIDE:,.0f} J at the widest voxel, {p * PAIR / 1000:,.0f} kJ at 1e-31 m"


print("1. What sharing a corner would have to cost, after the check of 11:45")
for p in (12, 19):
    print(f"   {p} pairs: {joules(p)}; {p / 0.1:.0f} times a push of 0.1 pairs ({0.1 * PAIR_WIDE:.0f} J, {0.1 * PAIR / 1000:.0f} kJ)")
print("   by hand, dear ends on a net without walls of three or four sides: O = 8x + 3C")
def level(o, c):                                         # Kelvin's foam: six pairs of seams meet at a corner, and half a four-sided wall belongs to it
    return 72 / (4 + o) - 24 / (4 + c) - (4.25 - 0.25) / 2
for text, f in (("C = 0", lambda o: level(o, 0)), ("C = 2x", lambda o: level(o, 2)), ("C = O", lambda o: level(o, o))):
    print(f"   Kelvin's foam, {text}: level at O = {opt.brentq(f, 0.1, 100):.3f} x")
print("   so for x = 3, x = 3 with C = 6, x = 6: 15, 24, 30 pairs (the thread had 24, 42, 48)")


# ------------------------------------------------------------------ the wall with four sides, by numbers: free ends (all flip) on a ring
def ring_free(n, sign, x, s=1):
    """All flip: levels of free ends on a ring of n corners. One matrix, electrons against missing positrons. s: sign of a positron's step."""
    way = [np.array(v, float) for v in ((1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0))]        # once round a square
    A = np.zeros((4 * n, 4 * n), complex)
    for i in range(n):
        j, g = (i + 1) % n, sign if i == n - 1 else 1
        for q, st in ((0, -STEP), (2 * n, s * STEP)):    # a missing positron steps the other way round in sign
            A[q + 2 * i:q + 2 * i + 2, q + 2 * j:q + 2 * j + 2] = st * np.eye(2) * g
        m = np.tensordot(way[i], SIG, 1) * g
        A[2 * i:2 * i + 2, 2 * n + 2 * j:2 * n + 2 * j + 2] = m
        A[2 * j:2 * j + 2, 2 * n + 2 * i:2 * n + 2 * i + 2] = -m
    A = A + A.conj().T
    A += np.diag(np.r_[x * np.ones(2 * n), -x * np.ones(2 * n)])
    e = np.linalg.eigvalsh(A)
    return e[e < 0].sum() + 2 * n * x


def open_free(n, x, s, angle=90):
    a = np.radians(180 - angle)                          # the second seam leaves the corner that the first one comes to
    way = [np.array(v, float) for v in ((1, 0, 0), (np.cos(a), np.sin(a), 0))][:n - 1]
    A = np.zeros((4 * n, 4 * n), complex)
    for i in range(n - 1):
        j = i + 1
        A[2 * i:2 * i + 2, 2 * j:2 * j + 2] = -STEP * np.eye(2)
        A[2 * n + 2 * i:2 * n + 2 * i + 2, 2 * n + 2 * j:2 * n + 2 * j + 2] = s * STEP * np.eye(2)
        m = np.tensordot(way[i], SIG, 1)
        A[2 * i:2 * i + 2, 2 * n + 2 * j:2 * n + 2 * j + 2] = m
        A[2 * j:2 * j + 2, 2 * n + 2 * i:2 * n + 2 * i + 2] = -m
    A = A + A.conj().T
    A += np.diag(np.r_[x * np.ones(2 * n), -x * np.ones(2 * n)])
    e = np.linalg.eigvalsh(A)
    return e[e < 0].sum() + 2 * n * x


x, corner = 60.0, {}
print("   a round of four seams with all flip, dear ends, times the price cubed (by hand 4.25 with one sign of the positron's step, 0.25 with the other):")
for s in (1, -1):
    two, three = open_free(2, x, s), open_free(3, x, s)
    part = [(ring_free(4, g, x, s) - 4 * two - 4 * (three - 2 * two)) * x ** 3 for g in (1, -1)]
    name = "with the electrons' sign" if s > 0 else "with the other sign"
    corner[s] = (2 * two + sum(many * (open_free(3, x, s, angle) - 2 * two) for many, angle in ((2, 90), (4, 120)))) * x ** 3
    print(f"     positrons {name}: {min(part):+.3f} with the better sign of the wall, {max(part):+.3f} with the other")
print(f"   and at one corner of Kelvin's foam (two seams of its own, two pairs of seams at 90 degrees, four at 120) the electrons' sign is better by {corner[-1] - corner[1]:.3f} (thread: 2.25)")


# ------------------------------------------------------------------ heaps
print("2. A minus between an electron and a positron at one corner as the only start: electrons alone on every other corner, positrons alone on the rest")
def heap(most, push=0.1, x=3.0):
    n = np.arange(most + 1.0)
    b = np.diag(np.sqrt(n[1:]), 1)
    best = 0
    for field in np.linspace(0.05, 6, 240):              # each corner in the best state of its own in the pull of its four neighbors
        for _ in range(200):
            e, v = np.linalg.eigh(np.diag(x * n + push * n * (n - 1) / 2) - 4 * field * (b + b.T))
            new = abs(v[:, 0] @ b @ v[:, 0])
            if abs(new - field) < 1e-10:
                break
            field = new
        g = v[:, 0]
        best = min(best, g @ np.diag(x * n + push * n * (n - 1) / 2) @ g - 4 * (g @ b @ g) ** 2)
    return best
print("   room for so many alike: " + ", ".join(f"{m}: {heap(m):.2f}" for m in (1, 2, 3, 4, 5, 6, 8, 12, 40)) + "   (all flip lies at -1.33 on Kelvin's foam)")
print(f"   by hand -N + N^2/20, lowest at N = 10: {-10 + 100 / 20:.1f}")


# ------------------------------------------------------------------ Kelvin's voxel closed on itself, at most one end at a corner
def kelvin():
    """Six corners and twelve seams of one voxel of Kelvin's foam that closes on itself."""
    base = np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]]) / 2
    inv = np.linalg.inv(base)
    spots = []
    for p in itertools.permutations((0.5, 0.25, 0.0)):
        for a in itertools.product((1, -1), repeat=3):
            q = np.array(p) * a
            if not any(np.allclose((q - r) @ inv, np.round((q - r) @ inv)) for r in spots):
                spots.append(q)
    seams = []
    for i, j in itertools.product(range(len(spots)), repeat=2):
        for c in itertools.product(range(-2, 3), repeat=3):
            d = spots[j] + np.array(c) @ base - spots[i]
            if abs(np.linalg.norm(d) - math.sqrt(2) / 4) < 1e-9 and (i < j):
                seams.append((i, j, d / np.linalg.norm(d)))
    return len(spots), seams


class OneSeat:
    """All states with at most one end at each corner. K kinds share the seat; more = electrons of the first kind too many."""

    def __init__(self, n, seams, kinds, more):
        rows = [()]
        for c in range(n):
            rows = [r + (v,) for r in rows for v in range(4 * kinds + 1) if self.open(r + (v,), kinds, more) <= n - 1 - c]
        self.names = {r: k for k, r in enumerate(rows)}
        self.many = np.array([sum(v > 0 for v in r) for r in rows], float)
        R, C, V = [], [], []
        for (i, j, d) in seams:
            m = np.tensordot(d, SIG, 1) @ np.array([[0, 1], [-1, 0]])
            for r, k in self.names.items():
                odd = (-1) ** sum(v > 0 for v in r[i + 1:j])                       # ends that trade places count a minus
                if r[i] and not r[j]:                                              # a step from i to j; the way back is the conjugate
                    t = list(r); t[j], t[i] = r[i], 0
                    R.append(self.names[tuple(t)]), C.append(k), V.append(-STEP * odd)
                if not r[i] and not r[j]:                                          # a pair
                    for f in range(kinds):
                        for a, b in itertools.product((0, 1), repeat=2):
                            if abs(m[a, b]) > 1e-12:
                                t = list(r); t[i], t[j] = 1 + 4 * f + a, 3 + 4 * f + b
                                R.append(self.names[tuple(t)]), C.append(k), V.append(m[a, b] * odd)
                                t = list(r); t[j], t[i] = 1 + 4 * f + a, 3 + 4 * f + b
                                R.append(self.names[tuple(t)]), C.append(k), V.append(m[a, b] * odd)      # seen from the other end: two minus signs, one for the order and one for the way
        H = sp.csr_matrix((V, (R, C)), shape=(len(rows),) * 2)
        self.H = H + H.conj().T

    @staticmethod
    def open(r, kinds, more):
        q = [0] * kinds
        q[0] -= more
        for v in r:
            if v:
                q[(v - 1) // 4] += 1 if (v - 1) % 4 < 2 else -1
        return sum(map(abs, q))

    def level(self, x):
        H = (self.H + sp.diags(x * self.many)).tocsr()
        if H.shape[0] < 400:
            return np.linalg.eigvalsh(H.toarray())[0]
        rng = np.random.default_rng(1)
        return sla.eigsh(H, k=1, which="SA", tol=1e-9, v0=np.exp(-self.many) * (1 + 0.1 * rng.normal(size=H.shape[0])) + 0j)[0][0]


n, seams = kelvin()
print(f"3. One seat at a corner. Kelvin's voxel closed on itself: {n} corners, {len(seams)} seams")
print("   one seam alone, K kinds on one seat: one more end over the lowest level is sqrt(x^2 + 4K) - t")
for K in (1, 2, 3):
    v, e = OneSeat(2, [(0, 1, np.array([0, 0, 1.0]))], K, 0), OneSeat(2, [(0, 1, np.array([0, 0, 1.0]))], K, 1)
    print(f"     K = {K}, x = 3: {e.level(3) - v.level(3):.6f}, by hand {math.sqrt(9 + 4 * K) - STEP:.6f}")
boxes = {(K, m): OneSeat(n, seams, K, m) for K in (1, 2, 3) for m in (0, 1)}
def lone(K, x):
    return boxes[K, 1].level(x) - boxes[K, 0].level(x)
print("   a lone electron at rest costs x - 4t + (8K - 2)/x, by hand; the last term times x at prices of 10, 20, 40:")
for K, said in ((1, "5.51, 5.85, 5.96"), (2, "12.0, 13.4, 13.8"), (3, "17.9, 20.6, 21.6")):
    print(f"     K = {K}: " + ", ".join(f"{(lone(K, x) - x + 4 * STEP) * x:.2f}" for x in (10, 20, 40)) + f"   by hand {8 * K - 2}   (thread: {said})")
for K, said in ((1, -0.590), (2, -0.057), (3, 0.642)):
    xs = np.arange(-4, 8.01, 0.5)
    ys = [lone(K, x) for x in xs]
    at = xs[int(np.argmin(ys))]
    best = opt.minimize_scalar(lambda x: lone(K, x), bounds=(at - 0.6, at + 0.6), method="bounded", options={"xatol": 1e-3})
    print(f"   {K} kind(s) on one seat: a lone electron comes down to {best.fun:+.3f} pairs at the best price, {best.x:.2f}   (thread: {said:+.3f})")
print(f"   one kind, price 3: {lone(1, 3):.3f} (thread: 1.236); price at which it costs nothing in this small box: {opt.brentq(lambda x: lone(1, x), 0.8, 2.5):.3f} (thread: 1.377)")
print(f"   by hand on a wide foam, x - 3 + 6/x: lowest {2 * math.sqrt(6) - 3:.2f} pairs at a price of {math.sqrt(6):.2f}")

print("4. In joules, and in electron weights")
for text, lo, hi in (("the flip rule under four plain switches, wide foams", 0.032, 0.091), ("one seat a kind, a lone electron", 0.7, 1.8),
                     ("one seat for three kinds", 0.642, 0.642), ("the smallest whole foam, plain switches win by", 0.144, 0.144),
                     ("one seat a kind, exclusion under the next best", 0.0025, 0.0347), ("the lead among ways that favor no direction", 0.161, 0.212),
                     ("from plain switches to the flip rule, foam with five-sided walls", 0.032, 0.066), ("from one seat to four", 0.38, 0.38)):
    print(f"   {text}: {lo * PAIR_WIDE:,.1f} to {hi * PAIR_WIDE:,.1f} J at the widest voxel, {lo * PAIR / 1000:,.1f} to {hi * PAIR / 1000:,.1f} kJ at 1e-31 m")
print(f"   0.7 pairs at 1e-31 m are {0.7 * PAIR / ELECTRON:.1e} electron weights, 1.8 are {1.8 * PAIR / ELECTRON:.1e}")
print(f"   kinds we know: 6 leptons and 6 quarks in 3 colors, {6 + 18}; four switches each: {4 * (6 + 18)}")
