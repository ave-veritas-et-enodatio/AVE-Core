"""Which rule lies lower on small pieces, no exclusion (plain) or exclusion read from the lines (port)? Units in full, moves of strength g.
Level = price of an end E, price of a unit U = 1, contacts J (rolling, L.TL), moves.

voxel     one voxel with its walls and no seams: three walls on one side, or four to six all round. A unit for every row, and one unit at most
balance   three voxels round a seam: contacts near the point where a closed ring just pays for its three units
rules     all 512 clean rules on a corner of four voxels, some of them on five: moves over ports a and b of a voxel trade with t g_a g_b, where
          t = -1 is exclusion and g is the side of a wall (a wall whose two g differ has a head and a tail). Rows in their lowest states
phases    any phase for a move that reads the lines at the other ports of its two voxels, brought down from random starts
sm_small.py <part> > out/<part>.txt      a minute or less each, rules two"""
import itertools
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
from scipy.optimize import least_squares, minimize, minimize_scalar

from sm_common import CORNER, SEAM, Bare, Firm, Piece, low, pieces, touching, unit


def closed(z, seed):
    """z ways without order that add up to nought"""
    f = lambda x: sum(unit(w) for w in x.reshape(z, 3))
    x = least_squares(f, np.random.default_rng(seed).normal(size=3 * z), xtol=1e-15, ftol=1e-15, gtol=1e-15).x.reshape(z, 3)
    return np.array([unit(w) for w in x])


def voxel():
    stars = {"3 walls on one side, Kelvin's corner": CORNER[1:] - CORNER[0], "3 walls on one side, even corner": np.ones((3, 3)) - np.eye(3),
             "4 walls all round": np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]), "5 walls all round, no order": closed(5, 4),
             "6 walls all round": np.r_[np.eye(3), -np.eye(3)], "6 walls all round, no order": closed(6, 5)}
    for name, ways in stars.items():
        n = np.array([unit(w) for w in ways])
        walls = [(0, k + 1, w) for k, w in enumerate(n)]
        cosines = ((n @ n.T).sum() - len(n)) / 2
        for most in (9, 1):
            P = Piece(len(n) + 1, walls, most=most)
            M = {r: P.moving(r) for r in ("plain", "port")}
            units, table = P.units.sum(1), []
            for E in (0., 1., 4., 14.):
                for J in (0., .7, 1.5, 5.):
                    H = P.still(E * P.ends + units) + J * P.contacts
                    table += [(E, J, g, low(H - g * M["port"])[0] - low(H - g * M["plain"])[0]) for g in (.3, 1.)]
            t = np.array(table)
            weak = t[(t[:, 0] >= 4) & (t[:, 1] <= 1.5) & (t[:, 2] == 1)]
            print("%-38s cosines %+.2f, %-19s: port lower in %2d of %d | dear ends, moves 1, port minus plain over the cosines: price 4 %s, price 14 %s" % (
                name, cosines, "a unit for each row" if most > 1 else "one unit at most", (t[:, 3] < 0).sum(), len(t), np.round(weak[:3, 3] / cosines, 4), np.round(weak[3:, 3] / cosines, 6)), flush=True)
            if most == 1 and (np.sign(t[:, 3]) != np.sign(cosines)).any():
                print("      turned over at (price, contact, moves):", [tuple(float(y) for y in x[:3]) for x in t if np.sign(x[3]) != np.sign(cosines)])


def balance():
    P = Piece(*touching(SEAM, ((0, 1), (1, 2), (2, 0))))
    ring = slice(P.start[7], P.start[8])
    J0 = -3 / np.linalg.eigvalsh(P.contacts[ring, ring].toarray())[0]
    print("a closed ring of three just pays for its three units at a contact of %.4f" % J0)
    M = {r: P.moving(r) for r in ("plain", "port")}
    for E in (1., 4., 14.):
        for g in (.1, .3, 1.):
            def gain(x):
                H = P.still(E * P.ends + P.units.sum(1)) + x * J0 * P.contacts
                return low(H - g * M["port"])[0] - low(H - g * M["plain"])[0]
            x = 1 - np.r_[0, np.geomspace(1e-5, .4, 60)]
            v = np.array([gain(y) for y in x])
            i = int(np.argmin(v))
            best = minimize_scalar(gain, bounds=(x[min(i + 1, 60)], x[max(i - 1, 0)]), method="bounded", options=dict(xatol=1e-12))
            print("  price %4.1f moves %.1f: port minus plain at its best %+.2e (over the moves cubed %+.4f), lower from %.4f to 1 of that contact; without contacts %+.1e, at 0.9 %+.1e, at 1.1 %+.1e" % (
                E, g, min(best.fun, v[i]), min(best.fun, v[i]) / g ** 3, x[v < 0].min(), gain(0.), gain(.9), gain(1.1)), flush=True)


def clean(net, t, side):
    first = [min(a for a in range(net.m) if m >> a & 1) for m in net.at]
    def sign(s, a):
        x = 1
        for v in net.walls[a][:2]:
            for b in range(a):
                if s & net.at[v] & 1 << b and t * side[v, a] * side[v, b] < 0:
                    x = -x
        return x
    return sign, first


def rules():
    rng = np.random.default_rng(0)
    for name, (voxels, walls) in pieces().items():
        for units in (True, False):
            net = Firm(voxels, walls) if units else Bare(voxels, walls)
            ports = [(v, a) for v in range(voxels) for a in range(net.m) if net.at[v] >> a & 1]
            free = [p for p in ports if p[1] != min(a for v, a in ports if v == p[0])]                 # only products of two sides count
            every = 1 << len(free)
            for E in (4., 8.) if voxels == 4 else (4.,):
                m = {True: .75 if "touch" not in name else 1., False: 0.}[units] / (3 * E)              # price of a line, near its balance
                H = net.still(E * net.ends + m * net.nlines)
                picks = range(every) if voxels == 4 else [0] + rng.permutation(min(every, 1 << 20))[:40].tolist()
                res = []
                for t in (1, -1):
                    for k in picks:
                        side = dict.fromkeys(ports, 1)
                        side.update({p: -1 if k >> q & 1 else 1 for q, p in enumerate(free)})
                        res.append((low(H - net.moving(clean(net, t, side)[0]))[0], t, k))
                res.sort()
                like = {t: next(r[0] for r in res if r[1:] == (t, 0)) for t in (1, -1)}
                print("%-36s %-8s price %2.0f: %d rules | sides alike: none %.6f, exclusion %.6f | lowest of all %.6f: %s, sides %s; next %.6f" % (
                    name, "units" if units else "no units", E, len(res), like[1], like[-1], res[0][0], "exclusion" if res[0][1] < 0 else "none", "alike" if res[0][2] == 0 else "with heads", res[1][0]), flush=True)


def phases():
    P = Firm(*pieces()["corner of Kelvin's foam, 4 voxels"])
    key, row, col, val, which, port, seen = {}, [], [], [], [], {}, []
    for a, s, r, c, x in P.moves:
        i, j = P.walls[a][:2]
        q = key.setdefault((a, s & (P.at[i] | P.at[j]) & ~(1 << a)), len(key))
        port[q] = P.port_sign(s, a)
        row.append(r); col.append(c); val.append(x); which.append(np.full(len(x), q))
    row, col, val, which = map(np.concatenate, (row, col, val, which))
    for E in (4., 8.):
        d = np.repeat(E * P.ends + .75 / (3 * E) * P.nlines, P.dims)
        def level(phi):
            up = sp.csr_matrix((val * np.exp(1j * phi[which]), (row, col)), (P.size,) * 2)
            e, u = np.linalg.eigh((sp.diags(d) - up - up.conj().T).toarray())
            return e[0], u[:, 0]
        def slope(phi):
            e, u = level(phi)
            z = u[row].conj() * val * np.exp(1j * phi[which]) * u[col]
            return e, np.bincount(which, weights=2 * z.imag, minlength=len(key))
        rng = np.random.default_rng(3)
        found = [minimize(slope, rng.uniform(0, 2 * np.pi, len(key)), jac=True, method="L-BFGS-B", options=dict(maxiter=600, ftol=1e-13, gtol=1e-8)) for _ in range(6)]
        best = min(found, key=lambda r: r.fun)
        plain, port_level = level(np.zeros(len(key)))[0], level(np.array([0. if port[q] > 0 else np.pi for q in range(len(key))]))[0]
        u = level(best.x)[1]
        weight = [np.sum(np.abs(u[P.start[s]:P.start[s + 1]]) ** 2) for s in P.sets]
        phi = lambda a, s: best.x[key[a, s & (P.at[P.walls[a][0]] | P.at[P.walls[a][1]]) & ~(1 << a)]]
        table = {0: [], 1: []}
        for v in range(P.n):
            for a, b in itertools.combinations([a for a in range(P.m) if P.at[v] >> a & 1], 2):
                for s in P.sets:
                    if not s & (1 << a | 1 << b):
                        w = np.angle(np.exp(1j * (phi(a, s) + phi(b, s | 1 << a) - phi(b, s) - phi(a, s | 1 << b))))
                        table[int(bool(s & P.at[v]))].append((abs(np.degrees(w)) > 150, weight[s] + weight[s | 1 << a | 1 << b]))
        share = {k: np.average([x[0] for x in t], weights=[x[1] for x in t]) for k, t in table.items()}
        print("corner of Kelvin's foam, price %.0f, %d phases: none %.6f, exclusion %.6f, lowest of any phases %.6f (%d of 6 starts); it trades with half a turn, to 30 degrees, in %.2f of the cases without a third line at the voxel and %.2f with one" % (
            E, len(key), plain, port_level, best.fun, sum(r.fun < best.fun + 1e-6 for r in found), share[0], share[1]), flush=True)


if __name__ == "__main__":
    dict(voxel=voxel, balance=balance, rules=rules, phases=phases)[sys.argv[1]]()
