"""Q2009, Q2010. The odd-or-even kind on the five bubbles of a swap, with electrons.

rule      electrons as charges that keep out of each other's place, and a crossing that counts
          minus if the lines at the ports before it, on both bubbles, are odd in number (the rule
          of section 9CL, written anew), each crossing a quarter turn, one way +i, the other -i
real      electrons that change sign when two change places, and a sign +1 or -1 on each contact
Both with Kirchhoff's law, odd or even, at each bubble.
"""
import itertools

import numpy as np
from scipy.linalg import eigh

import ho_common as h

V = 5
C = list(itertools.combinations(range(V), 2))
NEW = C.index((3, 4))
TRI3 = list(itertools.combinations(range(V), 3))
fresh = [r for r in TRI3 if 3 in r and 4 in r]
rng = np.random.default_rng(11)


def states(ne):
    out = []
    for occ in itertools.combinations(range(V), ne):
        for w in range(1 << 10):
            if all(sum((w >> i) & 1 for i, c in enumerate(C) if v in c) % 2 == (v in occ) for v in range(V)):
                out.append((occ, w))
    return out, {s: i for i, s in enumerate(out)}


def odd_before(order, i, w):
    """Lines at the ports before contact i, on both its bubbles, odd (1) or even (0)."""
    return sum((w >> j) & 1 for v in C[i] for j in order[v][:order[v].index(i)]) & 1


def cross(order, a, b, w):
    """What one crossing from b to a counts by the rule: a quarter turn, and the lines before it."""
    i = C.index((min(a, b), max(a, b)))
    return (1j if a < b else -1j) * (-1) ** odd_before(order, i, w), w ^ (1 << i)


def hop_rule(S, at, order, i):
    T = np.zeros((len(S),) * 2, complex)
    a, b = C[i]
    for (occ, w), k in at.items():
        if b in occ and a not in occ:
            f, u = cross(order, a, b, w)
            T[at[tuple(sorted(set(occ) - {b} | {a})), u], k] = f
    return T + T.conj().T


def ring_rule(S, at, order, r):
    """What a charge led round the ring by three crossings counts: the ring's own move. It is the
    same on a ring where the charge has not been, and there it moves the line only."""
    W = np.zeros((len(S),) * 2, complex)
    a, b, c = r
    for (occ, w), k in at.items():
        f1, u = cross(order, b, a, w)
        f2, u = cross(order, c, b, u)
        f3, u = cross(order, a, c, u)
        W[at[occ, u], k] = f1 * f2 * f3
    return W


def hop_real(S, at, i):
    """c+_a c_b with the sign for passing the electrons in between, times the contact's sign,
    which turns its line from odd to even and back."""
    T = np.zeros((len(S),) * 2)
    a, b = C[i]
    for (occ, w), k in at.items():
        if b in occ and a not in occ:
            sgn = (-1) ** occ.index(b)
            rest = [x for x in occ if x != b]
            sgn *= (-1) ** sum(x < a for x in rest)
            T[at[tuple(sorted(rest + [a])), w ^ (1 << i)], k] = sgn
    return T + T.conj().T


def ring_real(S, at, r):
    W = np.zeros((len(S),) * 2)
    f = sum(1 << C.index(p) for p in itertools.combinations(r, 2))
    for (occ, w), k in at.items():
        W[at[occ, w ^ f], k] = 1
    return W


hops = rng.uniform(0.6, 1.4, 10)                                    # no two contacts alike
grip = rng.uniform(0.7, 1.3, 10)
cost = rng.uniform(0.7, 1.3, 10)
alpha, beta = 0.5 * h.G / h.TRI, 3 / 0.5 / h.G                      # light's strengths, as in ho_one.py
out = dict(levels=[], sign=[])

for ne in (2, 4):
    S, at = states(ne)
    order = {v: rng.permutation([i for i, c in enumerate(C) if v in c]).tolist() for v in range(V)}
    Tr = [hop_rule(S, at, order, i) for i in range(10)]
    Wr = [ring_rule(S, at, order, r) for r in TRI3]
    Tf = [hop_real(S, at, i) for i in range(10)]
    Wf = [ring_real(S, at, r) for r in TRI3]
    # both name a ring by the same thing: what a single charge brings back that is led round it
    assert max(abs(w - w.conj().T).max() for w in Wr) < 1e-12
    top = lambda M: np.linalg.eigvalsh(M)[-1]                       # noqa: E731
    print(f"{ne} electrons: {len(S)} states; all ten rings right at once: rule {top(sum(Wr)):.6f}, "
          f"real {top(sum(Wf)):.6f}; the rule's rings square to one: "
          f"{max(abs(w @ w - np.eye(len(S))).max() for w in Wr) < 1e-12}")
    num = np.array([[(w >> i) & 1 for w in (s[1] for s in S)] for i in range(10)], float)
    worst = 0
    for s in (0.03, 0.1, 0.3, 1.0):
        for u0, K0 in ((alpha, beta / 3), (0.5, 1.0), (0.0, 0.1)):
            t = hops.copy()
            t[NEW] *= s * s
            line = u0 * cost
            line[NEW] /= s * s
            k = np.array([K0 * g * (s if r in fresh else 0.5) for g, r in zip(grip, TRI3)])
            k[TRI3.index((0, 1, 2))] = 0.0                          # its seam is the one that shrank
            D = np.diag((line[:, None] * num).sum(0))
            Hr = D - sum(t[i] * Tr[i] for i in range(10)) - sum(k[j] * Wr[j] for j in range(10))
            Hf = D - sum(t[i] * Tf[i] for i in range(10)) - sum(k[j] * Wf[j] for j in range(10))
            er, ef = np.linalg.eigvalsh(Hr), np.linalg.eigvalsh(Hf)
            worst = max(worst, abs(er - ef).max())
    print(f"   largest difference of any level, rule against real electrons, 12 settings: {worst:.2e} hop")
    out["levels"].append((ne, len(S), worst))

# ---- Q2010: which sign the new contact takes, with and without electrons
sets = {}
for ne in (0, 2, 4):
    S, at = states(ne)
    sets[ne] = (S, np.array([[(w >> i) & 1 for w in (x[1] for x in S)] for i in range(10)], float),
                [hop_real(S, at, i) for i in range(10)], {r: ring_real(S, at, r) for r in TRI3})
print("\nQ2010  side, chance of the wrong sign (0, 2, 4 electrons), gap above the lowest level (beats)")
for u0, text in ((alpha, "an odd line costs what a line of light costs"), (0.0, "an odd line costs nothing")):
    print(" ", text)
    for s in (0.01, 0.03, 0.05, 0.1, 0.2, 0.3, 0.5, 1.0):
        row = [s]
        gaps = []
        for ne in (0, 2, 4):
            S, num, Tf, Wf = sets[ne]
            t = hops * 1.0
            t[NEW] *= s * s
            line = u0 * cost
            line[NEW] = u0 / s**2
            H = np.diag((line[:, None] * num).sum(0))
            for i in range(10):
                if ne:
                    H -= t[i] * Tf[i]
            for j, r in enumerate(TRI3):
                if r != (0, 1, 2):
                    H -= beta / 3 * grip[j] * (s if r in fresh else 0.5) * Wf[r]
            e, v = eigh(H, subset_by_index=[0, 1])
            if u0 == 0:                                             # start as it opens: even, so both signs alike
                start = np.where(num[NEW] == 0, 1.0, 0.0)
                H0 = H + 1e6 * np.diag(num[NEW])
                g = eigh(H0, subset_by_index=[0, 0])[1][:, 0]
            else:
                g = v[:, 0]
            wrong = np.mean([0.5 * (1 - np.real(g.conj() @ Wf[r] @ g)) for r in fresh])
            row.append(wrong)
            gaps.append(e[1] - e[0])
        out["sign"].append((u0, *row, *gaps))
        print("   " + "  ".join(f"{x:9.3g}" for x in row) + "   |  " + "  ".join(f"{x:7.3f}" for x in gaps))
h.save("ho_signs.json", out)
