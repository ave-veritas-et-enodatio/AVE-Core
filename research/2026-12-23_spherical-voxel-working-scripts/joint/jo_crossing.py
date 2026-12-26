"""Q2070: does the light electron cross a wall as the rolling electron does?

At the balance four states stand at nought. All that carries charge from one voxel to the next across one wall is laid over these four.
The part that changes sign with the way is laid over i times the three slopes of the energy, each a half turn about its own axis,
opposite for the two halves. The part that does not is laid over the swap of the two halves. What is left is the miss.
Usage: jo_crossing.py kelvin | uneven <seed> <voxels> <balance>"""
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl

import jo_common as jo
from jo_light import balances

te = jo.te


def four(table):
    if table.n < 500:
        e, v = np.linalg.eigh(table.at())
        o = np.argsort(np.abs(e))[:4]
        return e[o], v[:, o]
    H = table.at(dense=False).tocsc()
    e, v = spl.eigsh(H + 1e-7 * sp.eye(H.shape[0]), k=4, sigma=0, which="LM")
    return e, np.linalg.qr(v)[0]


def split(table, V, wall_of, n_walls, way):
    """Each wall's own part of the table, over the four states."""
    out = np.zeros((n_walls, 4, 4), complex)
    move = np.linalg.norm(table.D, axis=1) > 1e-9
    R, C, X, D, W = table.R[move], table.C[move], table.V[move], table.D[move], wall_of[move]
    ahead = (D * way[W]).sum(1) > 0                         # charge goes the way the wall counts
    R, C, X, W = R[ahead], C[ahead], X[ahead], W[ahead]
    left = V.conj()[R]
    right = V[C]
    np.add.at(out, W, left[:, :, None] * right[:, None, :] * X[:, None, None])
    return out


def judge(M, way, G, L):
    """M = i b (n.G) + c L + miss, with G the three slopes and L the swap, all of size one."""
    n = way / np.linalg.norm(way, axis=1)[:, None]
    nG = np.einsum("ea,aij->eij", n, G)
    b = np.einsum("eij,eji->e", nG, M) / 4j
    c = np.einsum("ij,eji->e", L, M) / 4
    rest = M - 1j * b[:, None, None] * nG - c[:, None, None] * L
    all_ = np.linalg.norm(M, axis=(1, 2))
    return b, c, np.linalg.norm(rest, axis=(1, 2)), all_


def main():
    a = sys.argv[1]
    if a == "kelvin":
        foam = te.Foam(*te.kelvin(3))
        pl = jo.Places(foam)
        _, name = jo.one_voxel(foam, pl)
        price = balances(jo.fold(pl.table(0.), name, 24, foam.n))[0][0]
        t = jo.fold(pl.table(price), name, 24, foam.n)
        move = np.linalg.norm(t.D, axis=1) > 1e-9
        ways, wall = np.unique(np.round(t.D[move], 6) + 0.0, axis=0, return_inverse=True)
        W = np.full(len(t.R), -1)
        W[move] = wall.ravel()
        way = ways
    else:
        foam = te.Foam(*te.evened(int(sys.argv[3]), int(sys.argv[2])))
        pl = jo.Places(foam)
        price = float(sys.argv[4])
        t = pl.table(price)
        n = pl.n
        W = np.full(len(t.R), -1)
        at = n * 4                                          # the order in which Places.table puts its entries
        m = len(pl.wf)
        for _ in range(8):
            W[at:at + m] = pl.ww
            at += m
        at += 8 * len(pl.sf)
        m = len(pl.cw)
        for _ in range(4):
            W[at:at + m] = pl.cw
            at += m
        assert at == len(t.R)
        way = foam.way
    along = t.D[W >= 0]
    out_ways = np.abs(np.abs((along * way[W[W >= 0]]).sum(1)) - (way[W[W >= 0]] ** 2).sum(1)).max()        # every entry runs straight across its wall's way
    e, V = four(t)
    # the three slopes and the swap
    if a == "kelvin":
        G = [V.conj().T @ t.at(along=k) @ V for k in range(3)]
        up = V.conj().T @ np.diag(np.r_[np.ones(t.n // 2), -np.ones(t.n // 2)]) @ V          # what a higher price does
    else:
        G = [V.conj().T @ (t.at(along=k, dense=False) @ V) for k in range(3)]
        up = V.conj().T @ (np.r_[np.ones(t.n // 2), -np.ones(t.n // 2)][:, None] * V)
    G = np.array(G)
    out = {"price": price, "four levels": np.sort(np.abs(e)), "entries that move charge against the way across their wall, worst miss": out_ways}
    size = np.sqrt(np.einsum("aij,aji->", G, G).real / 12)
    out["speed, hops times d"] = size
    g = G / size
    ac = np.einsum("aij,bjk->abik", g, g)
    ac = ac + ac.transpose(1, 0, 2, 3)
    out["slopes square to one and count opposite in the two orders, miss"] = np.abs(ac - 2 * np.einsum("ab,ij->abij", np.eye(3), np.eye(4))).max()
    L = up / np.sqrt(np.trace(up @ up).real / 4)
    out["price against slopes: count opposite, miss"] = np.abs(np.einsum("aij,jk->aik", g, L) + np.einsum("ij,ajk->aik", L, g)).max()
    halves = -1j * g[0] @ g[1] @ g[2]
    # added after, on the other lane's word: which of the end's own marks goes with the halves
    m = t.n // 4
    mark = {"wire 1 against wire 2": np.r_[np.ones(m), -np.ones(m), np.ones(m), -np.ones(m)],
            "end against missing opposite end": np.r_[np.ones(2 * m), -np.ones(2 * m)],
            "both together": np.r_[np.ones(m), -np.ones(m), -np.ones(m), np.ones(m)]}
    for q, d_ in mark.items():
        A = V.conj().T @ (d_[:, None] * V)
        size_ = np.linalg.norm(A)
        out["on the four states, " + q + ": size, part that keeps the halves, part that trades them"] = \
            [size_, np.linalg.norm(A + halves @ A @ halves) / 2, np.linalg.norm(A - halves @ A @ halves) / 2]
    out["halves: sizes of the sorting table"] = np.sort(np.linalg.eigvals(halves).real)
    M = split(t, V, W, len(way), way)
    b, c, rest, all_ = judge(M, way, g, L)
    share = (4 * np.abs(b) ** 2 + 4 * np.abs(c) ** 2) / all_ ** 2
    if a == "kelvin":
        d = np.linalg.norm(way, axis=1)
        for kind, k in (("six sides", d < d.mean()), ("four sides", d > d.mean())):
            out["wall with %s: turned, swapped, rest" % kind] = [[b[k].real.min(), b[k].real.max(), np.abs(b[k].imag).max()], [c[k].real.min(), c[k].real.max(), np.abs(c[k].imag).max()], rest[k].max()]
        out["walls"] = len(way)
        # added after: which kind of step brings the turn and which the swap
        for kind, kw in (("walking", dict(tie=(0, 0), cut=0)), ("change of wires", dict(walk=(0, 0), cut=0)), ("cut", dict(walk=(0, 0), tie=(0, 0)))):
            u = jo.fold(pl.table(0., **kw), name, 24, foam.n)
            mv = (np.linalg.norm(u.D, axis=1) > 1e-9) & (np.abs(u.V) > 1e-12)
            u = jo.Table(u.R[mv], u.C[mv], u.V[mv], u.D[mv], u.n)
            wall_u = np.array([np.argmin(np.linalg.norm(way - q, axis=1)) for q in u.D])
            b1, c1, r1, _ = judge(split(u, V, wall_u, len(way), way), way, g, L)
            out["by kind, %s: turned and swapped at a wall with six sides, with four sides, rest" % kind] = [b1[k].real.mean(), c1[k].real.mean(), b1[~k].real.mean(), c1[~k].real.mean(), r1.max()] if (k := d < d.mean()).any() else None
        out["speed from the turned parts of all walls"] = (b.real * d * (way[:, 0] / d) ** 2).sum()
    else:
        w = all_ ** 2 / (all_ ** 2).sum()
        out["share of a wall's strength in the two parts, 10, 50, 90 walls in 100"] = np.percentile(share, (10, 50, 90))
        out["share over all walls together"] = (w * share).sum()
        out["turned part alone, over all walls"] = (4 * np.abs(b) ** 2).sum() / (all_ ** 2).sum()
        out["turned part by wall, middle"] = np.median(b.real)
        out["walls in 100 where the turned part has the sign of all"] = 100 * np.mean(b.real > 0) if np.median(b.real) > 0 else 100 * np.mean(b.real < 0)
    jo.save("crossing_%s.json" % "_".join(sys.argv[1:4]), out)
    for q, v in out.items():
        print(q, "|", v)


main()
