"""Q2073: whatever state the shared part is in, wire 2's levels are wire 1's turned upside down.

Prices are drawn by chance place by place, walking and cutting step by step. What a plus end in wire 1 sees, the minus end in wire 2 sees
too, and the other way round. Usage: lp_image.py kelvin | wp | uneven <first seed> <last seed>"""
import sys

import numpy as np

import lp_common as lp

te, jo = lp.te, lp.jo


def table_of(pl, wire, fold=lambda t: t):
    return fold(pl.table(6.5, tie=(0., 0.), wires=(wire,)))


def look(one, two, k, rng, strengths=(.3, 2., 9.), levels=True):
    n = one.n // 2
    H1, H2 = one.at(k), two.at(k)
    M = rng.uniform(.2, 3., size=H1.shape)
    M = np.triu(M) + np.triu(M, 1).T
    r = np.r_[n:2 * n, 0:n]
    H1, H2 = H1 * M, H2 * M[np.ix_(r, r)]
    miss = np.abs(H2 + H1[np.ix_(r, r)]).max()                       # the image's table, with the same phase at every place
    out = {"wire 2 against wire 1 turned upside down, worst miss": miss}
    film = np.abs(two.at(k) - one.at(-k).conj()).max()
    out["wire 2 against the film image of wire 1, worst miss"] = film
    V = np.zeros((2 * n, 2 * n))
    V[r, range(2 * n)] = 1.                                          # the tie of each place with its own image
    out["the tie under a film run backwards, plus itself"] = np.abs(-V.T + V).max()
    if levels:
        e = np.linalg.eigvalsh(H1)
        worst, least = 0., []
        for F in strengths:
            full = np.linalg.eigvalsh(np.block([[H1, F * V], [F * V.T, H2]]))
            want = np.sort(np.r_[np.sqrt(e ** 2 + F ** 2), -np.sqrt(e ** 2 + F ** 2)])
            worst = max(worst, np.abs(full - want).max())
            least.append([F, np.abs(full).min()])
        out["levels against sqrt(E^2+F^2), worst miss"] = worst
        out["least level without a tie, and with F"] = [np.abs(e).min(), least]
    return out


def mirror_kelvin():
    """On Kelvin's foam: the mirror through the middle of a voxel, which trades the wires. Is the filling its own mirror image?"""
    net = lp.Net("kelvin", 2)
    n, x, z = net.n, net.x, net.z
    to = np.array([np.argmin(np.linalg.norm(x + q, axis=1)) for q in x])
    one, two = (net.fold(net.places.table(6.5, tie=(0., 0.), wires=(w,))) for w in (1, 2))
    g = jo.over(jo.other(z), z[to])                                  # wire 1 at x to wire 2 at -x: the pointer turns round, the lean stays
    best = {}
    k = np.array([.3, .1, -.2])
    for s in (1, -1):                                                # the sign that minus ends pick up beside plus ends
        A = np.zeros((2 * n, 2 * n), complex)
        A[to, range(n)] = g
        A[n + to, n + np.arange(n)] = s * g.conj()                   # holes of minus ends
        B = np.zeros((2 * n, 2 * n), complex)
        B[to, range(n)] = -g.conj()                                  # wire 2 to wire 1
        B[n + to, n + np.arange(n)] = -s * g
        miss = max(np.abs(A @ one.at(k) @ A.conj().T - two.at(-k)).max(), np.abs(B @ two.at(k) @ B.conj().T - one.at(-k)).max())
        V = np.zeros((2 * n, 2 * n), complex)
        V[np.r_[n:2 * n, 0:n], range(2 * n)] = 1.                    # rows wire 1, columns wire 2
        W = A @ V @ B.conj().T                                       # now rows wire 2, columns wire 1
        ratio = np.vdot(V.conj().T, W) / np.vdot(V, V)
        best["sign %+d" % s] = {"mirror leaves the wires, worst miss": miss, "the filling against its mirror image, worst miss, up to one phase": np.abs(W - ratio * V.conj().T).max(), "that phase": [ratio.real, ratio.imag]}
    return best


if __name__ == "__main__":
    a = sys.argv[1]
    rng = np.random.default_rng(11)
    out = {}
    if a == "kelvin":
        foam = te.Foam(*te.kelvin(3))
        pl = jo.Places(foam)
        _, name = jo.one_voxel(foam, pl)
        fold = lambda t: jo.fold(t, name, 24, foam.n)
        one, two = table_of(pl, 1, fold), table_of(pl, 2, fold)
        for i in range(5):
            out["wave %d" % i] = look(one, two, rng.normal(size=3), rng)
        out["mirror"] = mirror_kelvin()
    elif a == "wp":
        pl = jo.Places(te.Foam(*te.weaire_phelan(2)))
        out["box of 64 voxels"] = look(table_of(pl, 1), table_of(pl, 2), rng.normal(size=3), rng, strengths=(2.,), levels=False)
    else:
        for seed in range(int(sys.argv[2]), int(sys.argv[3])):
            pl = jo.Places(lp.uneven(seed, 30))
            out["foam %d" % seed] = look(table_of(pl, 1), table_of(pl, 2), rng.normal(size=3), rng, strengths=(2.,))
    lp.save("image_%s.json" % "_".join(sys.argv[1:]), out)
    for q, v in out.items():
        print(q, "|", v)
