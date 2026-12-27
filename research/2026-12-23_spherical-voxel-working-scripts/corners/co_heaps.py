"""Two points of the independent check of section 9ME (question 157p), tried again: walls with four sides for a dear electron (A1), and heaps of ends where no rule keeps two alike apart (A3, A4)

Usage: co_heaps.py wall price way mirror                what a wall with four sides gives ends that cost much, in 1/price^3, for either sign of the wall; way: -- all flip, ++ share, as in co_pair.py
       co_heaps.py dear price C O                       Kelvin's foam at order 1/price^3, all of it: two seams a corner, six pairs of seams that meet, half a wall with four sides.
                                                        C, O: what a closed and an open pair cost more, over the price of an end. Level of each way less that of all flip with positrons +1
       co_heaps.py alone                                Kelvin's foam, electrons alone on every other corner, positrons alone on the rest: does every seam pull in full, and how low does that lie
                                                        with room for so many alike at a corner, each two of them paying 0.1
       co_heaps.py share net ...                        ends that share freely (no minus anywhere), any number at a corner, each two pay 0.1: lowest state in which every corner has a state of its own
The last two are upper bounds: the true level can only lie lower. Step 0.75, price 3 where none is named. Unit: a pair. Levels for one corner.
"""
import itertools
import sys

import numpy as np
import scipy.optimize
import scipy.sparse as sp
import scipy.sparse.linalg

from co_common import save
from co_pair import MANY, crossing
from co_seat import cell
from co_settle import Net, turned

SQUARE = [(0, 1), (1, 2), (2, 3), (3, 0)], [np.array(d, float) for d in ((1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0))]


def level(seams, way_of, way, mirror, s, x, C=0., O=0., step=.75):
    """Lowest level of a few corners with at most two ends of either charge in all: good to order 1/x^3 for one round."""
    at = sorted({c for e in seams for c in e})
    net = Net(len(at), [(at.index(a), at.index(b)) for a, b in seams], way_of)
    ends = [(MANY[k // 7], MANY[k % 7]) for k in range(49)]
    states = [d for d in itertools.product(range(49), repeat=net.n) if sum(sum(ends[k]) for k in d) <= 4 and sum(ends[k][0] - ends[k][1] for k in d) == 0]
    where, row, col, val = {d: i for i, d in enumerate(states)}, [], [], []
    for e, (a, b) in enumerate(net.seams):
        W = sp.csc_matrix(crossing(net, e, way, step, 1., mirror, 1.)) * s[e]
        for i, d in enumerate(states):
            k = d[a] * 49 + d[b]
            g = -1 if way[0] == "-" and sum(sum(ends[q]) for q in d[min(a, b) + 1:max(a, b)]) % 2 else 1
            for t, y in zip(W.indices[W.indptr[k]:W.indptr[k + 1]], W.data[W.indptr[k]:W.indptr[k + 1]]):
                new = list(d)
                new[a], new[b] = t // 49, t % 49
                j = where.get(tuple(new))
                if j is not None:
                    row.append(j), col.append(i), val.append(y * g)
    H = sp.csr_matrix((val, (row, col)), shape=(len(states),) * 2)
    cost = [x * sum(ends[k]) + C * ((k // 7 == 3) + (k % 7 == 3)) + O * ((k // 7 > 3) + (k % 7 > 3)) for k in range(49)]
    still, v, E = sp.diags([float(sum(cost[k] for k in d)) for d in states[1:]]), H[1:, 0].toarray()[:, 0], 0.
    for _ in range(6):                                      # the empty net is state 0; its level by turns
        E = -np.vdot(v, scipy.sparse.linalg.spsolve(sp.csc_matrix(H[1:, 1:] + still - E * sp.eye(len(v))), v)).real
    return E


def wall(x, way, mirror):
    seams, v = SQUARE
    out = []
    for last in (1, -1):
        s, adds = [1, 1, 1, last], {}
        for m in (1, 2, 3):                                 # its connected open pieces
            for k in range(4):
                who = [(k + j) % 4 for j in range(m)]
                adds[tuple(who)] = level([seams[i] for i in who], [v[i] for i in who], way, mirror, [s[i] for i in who], x) - sum(z for y, z in adds.items() if set(y) < set(who))
        out.append((level(seams, v, way, mirror, s, x) - sum(adds.values())) * x ** 3)
    return out


def dear(x, C, O):
    """The walls by hand: a round of four counts 2 + 4 t^2 or 2 - 4 t^2, with t the step, for whichever sign suits it; the command wall finds the same."""
    t2, rows = .75 ** 2, []
    for way, mirror in (("--", 1), ("--", -1), ("++", 1), ("++", -1)):
        one = level([(0, 1)], [np.array([1., 0, 0])], way, mirror, [1], x, C * x, O * x)
        pairs = [(2, np.array([0, 1., 0])), (4, np.array([.5, np.sqrt(.75), 0]))]                   # seams that meet at 90 and at 120 degrees
        E = 2 * one + sum(k * (level([(0, 1), (1, 2)], [np.array([1., 0, 0]), d], way, mirror, [1, 1], x, C * x, O * x) - 2 * one) for k, d in pairs)
        rows.append(dict(way=way, mirror=mirror, corners=E * x ** 3, walls=-abs(2 + 4 * mirror * t2) / 2))
    for r in rows:
        r.update(corners_over=r["corners"] - rows[0]["corners"], over=r["corners"] + r["walls"] - rows[0]["corners"] - rows[0]["walls"])
        print(f"price {x:g}, C = {C:g} x, O = {O:g} x, {'all flip' if r['way'] == '--' else 'share'}, positrons {r['mirror']:+d}: {r['corners_over']:+.3f} without the walls, {r['over']:+.3f} with them, in 1/x^3 above all flip", flush=True)
    return rows


def alone(price=3., push=.1):
    P, seams = cell("kelvin")
    X, side, spin, todo = turned([v for *_, v in seams]), {0: 0}, {0: np.array([1, 1j]) / np.sqrt(2)}, [0]
    while todo:                                             # sides by turns, and the spin that fits, carried from corner to corner
        c = todo.pop(0)
        for (i, j, _, _), x in zip(seams, X):
            for a, b in ((i, j), (j, i)):
                if a == c:
                    assert side.setdefault(b, 1 - side[a]) != side[a]
                    if b not in spin:
                        spin[b] = (x.T if side[a] == 0 else x) @ spin[a].conj()
                        todo.append(b)
    pulls = [abs(spin[i if side[i] == 0 else j].conj() @ x @ spin[j if side[i] == 0 else i].conj()) for (i, j, _, _), x in zip(seams, X)]
    print(f"Kelvin's cell: {len(P)} corners, half of them for electrons; every seam joins the two sorts; pull on a seam from {min(pulls):.6f} to {max(pulls):.6f}", flush=True)
    rows = [dict(least_pull=min(pulls))]
    for room in (1, 2, 3, 4, 5, 6, 8, 12, 16, 24, 40):      # one spin only, so a corner is a ladder; four seams, each pulls 2 a^2, half of it for this corner
        k = np.arange(room + 1)
        A, still, best = np.diag(np.sqrt(k[1:]), 1), price * k + push * k * (k - 1) / 2, (0., 0.)
        for a in np.linspace(.05, 5, 100):
            for _ in range(300):
                x = np.linalg.eigh(np.diag(still) - 4 * a * (A + A.T))[1][:, 0]
                a, last = x @ A @ x, a
                if abs(a - last) < 1e-10:
                    break
            best = min(best, (float(x ** 2 @ still - 4 * a ** 2), float(x ** 2 @ k)))
        rows.append(dict(room=room, level=best[0], ends=best[1]))
        print(f"  room for {room} alike: {best[0]:.4f} with {best[1]:.2f} ends at a corner", flush=True)
    return rows


def heaps(name, mirror, quarter, starts=12, push=.1, price=3., step=.75):
    P, seams = cell(name)
    n, X, (a, b) = len(P), np.array(turned([v for *_, v in seams])), np.array([(i, j) for i, j, _, _ in seams]).T
    unit, g = (1j if quarter else 1.), (1 if quarter else -1)

    def ask(y):
        z = y.reshape(2, 2, n, 2)
        e, p = z[0, 0] + 1j * z[0, 1], z[1, 0] + 1j * z[1, 1]
        q = (abs(e) ** 2 + abs(p) ** 2).sum(1)
        E = 2 * (-step * unit * (e[b].conj() * e[a]).sum(1) - mirror * step * unit * (p[b].conj() * p[a]).sum(1)
                 + unit * np.einsum("si,sij,sj->s", e[a].conj(), X, p[b].conj()) + unit * g * np.einsum("si,sij,sj->s", e[b].conj(), X, p[a].conj())).real
        u = unit * np.where(E > 0, -1., 1.)[:, None]        # each seam takes the sign that suits it
        de, dp = (price + push * q)[:, None] * e, (price + push * q)[:, None] * p
        np.add.at(de, b, -step * u * e[a]), np.add.at(de, a, -step * u.conj() * e[b]), np.add.at(dp, b, -mirror * step * u * p[a]), np.add.at(dp, a, -mirror * step * u.conj() * p[b])
        np.add.at(de, a, u * np.einsum("sij,sj->si", X, p[b].conj())), np.add.at(dp, b, u * np.einsum("sij,si->sj", X, e[a].conj()))
        np.add.at(de, b, g * u * np.einsum("sij,sj->si", X, p[a].conj())), np.add.at(dp, a, g * u * np.einsum("sij,si->sj", X, e[b].conj()))
        return price * q.sum() + push / 2 * (q ** 2).sum() - abs(E).sum(), 2 * np.array([[de.real, de.imag], [dp.real, dp.imag]]).ravel(), q.mean()
    best = min((scipy.optimize.minimize(lambda y: ask(y)[:2], 2 * np.random.default_rng([157, 47, k]).normal(size=8 * n), jac=True, method="L-BFGS-B", options=dict(maxiter=3000, maxfun=4000)) for k in range(starts)), key=lambda r: r.fun)
    return best.fun / n, ask(best.x)[2]


if __name__ == "__main__":
    what, arg = sys.argv[1], sys.argv[2:]
    if what == "wall":
        got = wall(float(arg[0]), arg[1], int(arg[2]))
        rows = [dict(price=float(arg[0]), way=arg[1], mirror=int(arg[2]), gives=got)]
        print(f"price {arg[0]}, {'all flip' if arg[1] == '--' else 'share'}, positrons {int(arg[2]):+d}: a wall with four sides gives {got[0]:+.3f} or {got[1]:+.3f}, by its sign, in 1/x^3", flush=True)
    elif what == "dear":
        rows = dear(*map(float, arg))
    elif what == "alone":
        rows = alone()
    elif what == "share":
        rows = []
        for name, (mirror, quarter) in itertools.product(arg, itertools.product((1, -1), (True, False))):
            E, N = heaps(name, mirror, quarter)
            rows.append(dict(net=name, mirror=mirror, quarter=quarter, level=E, ends=N))
            print(f"{name}, positrons {mirror:+d}, {'a quarter' if quarter else 'plain'}: {E:.3f} with {N:.1f} ends at a corner", flush=True)
    save(f"heaps_{'_'.join(sys.argv[1:])}.json", rows)
