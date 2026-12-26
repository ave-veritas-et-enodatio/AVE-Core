"""Does it matter what two electrons do at one and the same corner? (question 157h)

Usage: co_corner.py through angle ...            two ends trade places through one corner: the count by hand against the product of the six turns
       co_corner.py touch draws                  two ends alike in two waves of a net with crossings and prices drawn by lot: with what amplitude do they come to one corner?
                                                 By hand sqrt 2 (E1 - E2) times both waves there
       co_corner.py alike net cost box ...       two ends alike on a closed net, no flicker. They trade with a minus as long as they stand at two corners. Both may also
                                                 stand at one corner, at this cost, as two things that share. How much of what exclusion costs them do they win back?
       co_corner.py unlike net box ...           two ends of two sorts that also trade with a minus at two corners, but with a plus at one. How far does the lowest
                                                 level move, against the first step of one end's levels?
       co_corner.py worst low high tilt ...      one crooked corner, every click between low and high degrees, every axis up to tilt degrees off: how near can one of
                                                 its four acts come to a mix of the other three (1: a true corner, 0: a mix), and how bad can a trade through it be?
                                                 A search from starts by lot
net: ports (the net of four ports, eight corners a cube) or kelvin (Kelvin's foam, twelve corners a cube). box: cubes a side, closed on itself.
Trade through one corner: ends at 1 and 2, nothing at 0 and 3, and seams from 0 to 1, 2 and 3. One goes from 1 by 0 to 3, the other from 2 by 0 to 1, the
first on from 3 by 0 to 2. Every seam is crossed forth and back, so no ring is closed and no footprint left. The parts at 1, 2, 3 come home. The half
unit at 0 is turned by U2^+ U3 U1^+ U2 U3^+ U1. Its even part is 1 - 2 (1 - g)^2 (1 + 2 g), with g = (1 + 2 cos angle)/3, whatever the state.
Unit: the strength of a crossing.
"""
import itertools
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
from scipy.optimize import minimize

from co_common import save
from co_settle import FOUR, SIGMA

PORTS = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)])


def closed(which, L):
    """Corners and seams of an endless net in a box of L cubes a side, closed on itself. Lengths in quarters of the cube."""
    if which == "ports":
        one = [np.add(p, q) for p in ((0, 0, 0), (0, 2, 2), (2, 0, 2), (2, 2, 0)) for q in ((0, 0, 0), (1, 1, 1))]
        ways = [PORTS if k % 2 == 0 else -PORTS for k in range(8)]
    else:                                               # corners at the permutations of (0, 1, 2) quarters, seams between next ones
        one = [np.array(p) for p in itertools.product(range(4), repeat=3) if sorted(min(x, 4 - x) for x in p) == [0, 1, 2]]
        ways = [[d for d in itertools.product((-1, 0, 1), repeat=3) if sum(map(abs, d)) == 2 and sorted(min(x, 4 - x) for x in (p + d) % 4) == [0, 1, 2]] for p in one]
    places = [tuple(np.add(p, 4 * np.array(c))) for c in itertools.product(range(L), repeat=3) for p in one]
    at = {p: k for k, p in enumerate(places)}
    seams = {tuple(sorted((k, at[tuple(int(x) for x in np.add(p, d) % (4 * L))]))) for k, p in enumerate(places) for d in ways[k % len(one)]}
    ends = np.array(sorted(seams))
    assert (np.bincount(ends.ravel(), minlength=len(places)) == 4).all() or L == 1, "not four seams at every corner"
    return len(places), ends


def steps(n, seams):
    a, b = seams.T
    return sp.csr_matrix((-np.ones(2 * len(a)), (np.r_[a, b], np.r_[b, a])), shape=(n, n))


def lowest(H, many=1):
    return np.sort(spl.eigsh(H, k=many, which="SA", tol=1e-10, return_eigenvectors=False))


def alike(n, seams, cost):
    """Lowest level of two ends alike. Rows: pairs p < q of corners, in this order, then both at one corner."""
    near = [[] for _ in range(n)]
    for a, b in seams:
        near[a].append(b), near[b].append(a)
    near = np.array(near)
    p, q = np.triu_indices(n, 1)
    place = np.zeros((n, n), np.int64)
    place[p, q] = np.arange(len(p))
    row, col, val = [], [], []
    for k in range(near.shape[1]):
        for stays, goes, sign in ((p, near[q, k], 1), (q, near[p, k], -1)):           # the one that stays in front counts a plus
            both = stays == goes
            i = np.flatnonzero(~both)
            s, g = stays[i], goes[i]
            row.append(place[np.minimum(s, g), np.maximum(s, g)]), col.append(i), val.append(-sign * np.where(s < g, 1., -1.))
            i = np.flatnonzero(both)
            if np.isfinite(cost):
                for r, c in ((len(p) + stays[i], i), (i, len(p) + stays[i])):
                    row.append(r), col.append(c), val.append(np.full(len(i), sign * 2 ** .5))
    size = len(p) + n * np.isfinite(cost)
    H = sp.csr_matrix((np.concatenate(val), (np.concatenate(row), np.concatenate(col))), shape=(size, size))
    if np.isfinite(cost):
        H = H + sp.diags(np.r_[np.zeros(len(p)), np.full(n, float(cost))])
    assert abs(H - H.T).max() < 1e-12
    return float(lowest(H)[0])


def touch(seed):
    """Largest difference between the two sides of the formula above, and the largest amplitude, on Kelvin's foam in a box of one cube."""
    n, seams = closed("kelvin", 1)
    rng = np.random.default_rng([157, seed])
    t = np.zeros((n, n))
    t[seams[:, 0], seams[:, 1]] = rng.uniform(.3, 1.7, len(seams))
    t = t + t.T
    E, w = np.linalg.eigh(np.diag(rng.uniform(0, 5, n)) - t)
    worst = most = 0.
    for i, j in itertools.combinations(range(n), 2):
        a, b = w[:, i], w[:, j]
        come = 2 ** .5 * (a * (t @ b) - b * (t @ a))    # the second end joins the first, or the first the second: the other order, so the other sign
        worst, most = max(worst, abs(come - 2 ** .5 * (E[i] - E[j]) * a * b).max()), max(most, abs(come).max())
    return float(worst), float(most)


def unlike(n, seams, way):
    """Lowest level of two ends of two sorts, all pairs of corners. way: what they count at one corner, -1 or 1."""
    h, one = steps(n, seams), sp.identity(n, format="csr")
    H = (sp.kron(h, one) + sp.kron(one, h)).tocoo()                                  # first sort goes, then second sort goes
    if way > 0:                                         # where the first sort joins the second at one corner, or leaves it, the count is the other way round
        a, b = np.divmod(H.row, n), np.divmod(H.col, n)
        first = a[1] == b[1]
        meet = (a[0] == a[1]) | (b[0] == b[1])
        H.data[first & meet] *= -1
    return float(lowest(H.tocsr())[0])


def through(degrees):
    """Even part of what six crossings through one corner do to its half unit, and the most that is left of an odd one."""
    x = np.radians(degrees)
    u = [np.cos(x / 2) * np.eye(2) - 1j * np.sin(x / 2) * np.tensordot(np.array(FOUR[k], float), SIGMA, 1) for k in range(3)]
    m = u[1].conj().T @ u[2] @ u[0].conj().T @ u[1] @ u[2].conj().T @ u[0]
    even = np.trace(m) / 2
    return float(even.real), float(np.linalg.norm(m - even * np.eye(2), 2))


def crooked(p, low, high, tilt):
    """Four acts of a corner as strengths of the four things that can be done to half a unit: nothing, or half a turn about one of three axes."""
    acts = []
    for k, f in enumerate(np.array(FOUR, float)):
        a = np.cross(f, [1, 0, 0])
        a /= np.linalg.norm(a)
        turn, lean = np.radians(low + (high - low) * (1 + np.sin(p[k])) / 2), np.radians(tilt) * (1 + np.sin(p[4 + k])) / 2
        axis = np.cos(lean) * f + np.sin(lean) * (np.cos(p[8 + k]) * a + np.sin(p[8 + k]) * np.cross(f, a))
        acts.append(np.r_[np.cos(turn / 2), np.sin(turn / 2) * axis])
    return np.array(acts)


def weakest(p, *how):
    """The least that is left of the four acts in any mix of them: lowest level of their overlaps."""
    w = crooked(p, *how)
    return float(np.linalg.eigvalsh(w @ w.T)[0])


def traded(p, *how):
    """Even part of a trade through this corner."""
    u = [x[0] * np.eye(2) - 1j * np.tensordot(x[1:], SIGMA, 1) for x in crooked(p, *how)]
    return float(np.trace(u[1].conj().T @ u[2] @ u[0].conj().T @ u[1] @ u[2].conj().T @ u[0]).real / 2)


def worst(what, *how, starts=24):
    rng = np.random.default_rng(1572)
    return min(minimize(what, rng.uniform(-np.pi, np.pi, 12), args=how, method="L-BFGS-B", tol=1e-11).fun for _ in range(starts))


if __name__ == "__main__":
    what, arg = sys.argv[1], sys.argv[2:]
    rows = []
    if what == "through":
        for x in map(float, arg):
            g = (1 + 2 * np.cos(np.radians(x))) / 3
            rows.append(dict(angle=x, numbers=through(x)[0], odd=through(x)[1], by_hand=1 - 2 * (1 - g) ** 2 * (1 + 2 * g)))
            print(f"{x:g} degrees: {rows[-1]['numbers']:.6f}, by hand {rows[-1]['by_hand']:.6f}, the odd part {rows[-1]['odd']:.3f}", flush=True)
    elif what == "touch":
        rows = [touch(k) for k in range(int(arg[0]))]
        print(f"{arg[0]} draws: off by {max(r[0] for r in rows):.0e} at the most, the amplitudes go up to {max(r[1] for r in rows):.2f}", flush=True)
    elif what == "worst":
        for how in zip(*[iter(map(float, arg))] * 3):
            rows.append(dict(zip(("low", "high", "tilt"), how), weakest=worst(weakest, *how), trade=-worst(lambda p, *a: -traded(p, *a), *how)))
            print("clicks from {low:g} to {high:g} degrees, axes up to {tilt:g} off: weakest act {weakest:.3f}, a trade through one corner at the worst {trade:.3f}".format(**rows[-1]), flush=True)
    elif what in ("alike", "unlike"):
        for L in map(int, arg[2:] if what == "alike" else arg[1:]):
            n, seams = closed(arg[0], L)
            one = lowest(steps(n, seams), 8)
            if what == "alike":
                E, free = alike(n, seams, float(arg[1])), float(one[0] + one[1])
                never = alike(n, seams, np.inf)
                rows.append(dict(net=arg[0], cost=float(arg[1]), box=L, corners=n, level=E, exclude=free, one_wave=float(2 * one[0]), never=never, won=(free - E) / (free - 2 * one[0]), lost=(never - free) / (free - 2 * one[0])))
                print(f"{arg[0]}, box {L}, {n} corners, both at one corner for {arg[1]}: {E:.8f}; ends that exclude {free:.8f}, both in one wave {2 * one[0]:.6f}; "
                      f"won back {rows[-1]['won']:.2e}; never both at one corner {never:.8f}, lost {rows[-1]['lost']:.2e}", flush=True)
            else:
                E, minus = unlike(n, seams, 1), unlike(n, seams, -1)
                rows.append(dict(net=arg[0], box=L, corners=n, level=E, minus=minus, one_wave=float(2 * one[0]), step=float(one[1] - one[0]), moved=(E - 2 * one[0]) / (one[1] - one[0])))
                print(f"{arg[0]}, box {L}, {n} corners: a plus at one corner {E:.8f}, a minus {minus:.8f}, both in the lowest wave {2 * one[0]:.8f}; moved by {rows[-1]['moved']:.4f} of the first step", flush=True)
    save(f"corner_{'_'.join(sys.argv[1:])}.json", rows)
