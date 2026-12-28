"""Q2649 and Q2650: a wave meets a place where voxels change their width along its way. How much comes back?
A closed row of 2n layers, one half a little wider along the row than the other. The wave with half a length to a row (and 3, 5, ... halves) feels both places where the width changes:
its level splits in two, and |r| = (pi/4)(2j+1)(split over level). Levels only, nothing is sent through."""
import copy

from se_lib import *

a0 = 2 ** (1 / 3)
PRIM = np.array([[-.5, .5, .5], [.5, -.5, .5], [.5, .5, -.5]]) * a0
ROW = {"edge": (np.array([[1, 0, 0], [0, 1, 0]]) * a0, PRIM[0]), "face": (np.array([[.5, -.5, .5], [.5, -.5, -.5]]) * a0, PRIM[2]), "corner": (np.array([[1, -1, 0], [0, 1, -1]]) * a0, PRIM[0])}


def row(way, n, step):
    """2n layers, one voxel to a layer; the first n layers wider along the row by step/2, the others narrower by as much"""
    A2, up = ROW[way]
    nor = np.cross(*A2)
    nor /= np.linalg.norm(nor)
    h = up @ nor
    side = up - h * nor                                                       # each layer stands aside from the last by this
    gaps = np.r_[np.full(n, h * (1 + step / 2)), np.full(n, h * (1 - step / 2))]
    z = np.r_[0, np.cumsum(gaps)]
    X = np.array([k * side + z[k] * nor for k in range(2 * n)])
    L = np.vstack([A2, 2 * n * side + z[-1] * nor])
    # shorter sides across, so that a small range of images will do
    c = np.linalg.solve(A2 @ A2.T, A2 @ L[2])
    L[2] -= np.round(c) @ A2
    for i in range(2 * n):
        c = np.linalg.solve(A2 @ A2.T, A2 @ X[i])
        X[i] -= np.floor(c + 1e-9) @ A2
    return X, L, nor, z[-1], h


def levels(F, nor, length, turns=.5):
    k = nor * 2 * np.pi * turns / length
    w = np.sort(F.light(k[None], full=True)[1][0])
    return w[F.n:]


def back(w, j, length, way, apart=None):
    """along the face diagonal the two ways to swing have paces of their own, so each has its own pair of levels; else both split alike. Returns the wave number and what comes back.
    apart: how far apart the two paces put the levels where nothing changes along the row; it tells which two levels are a pair"""
    four = w[4 * j:4 * j + 4]
    q = (2 * j + 1) * np.pi / length
    if way == "face":
        ways = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
        pick = ways[0] if apart is None else min(ways, key=lambda p: abs(abs(four[list(p[0])].mean() - four[list(p[1])].mean()) - apart))
        s = [abs(four[a] - four[b]) for a, b in pick]
    else:
        s = [four[2:].mean() - four[:2].mean()]
    return q, np.array(s) / four.mean() * np.pi / 4 * (2 * j + 1)


if __name__ == "__main__":
    say = Say("se_step.txt")
    allb = []
    for way in ("edge", "face", "corner"):
        for n in (6, 10):
            for step in (.01, .02):
                X, L, nor, length, h = row(way, n, step)
                F = hd.Foam(X, np.zeros(2 * n), L, (2, 2, 1))
                assert abs(F.V.sum() - 2 * n) < 1e-6
                w = levels(F, nor, length)
                t = []
                for j in range(3):
                    q, r = back(w, j, length, way)
                    t.append((q, r))
                    allb += list(r / step / q ** 2)
                say("along the cube's %-6s, %2d + %2d layers, step in width %g: " % (way, n, n, step) + "; ".join("2 pi s/wavelength %.3f, comes back %s = %s x step x that squared" % (q, " and ".join("%.2e" % x for x in r), " and ".join("%.4f" % (x / step / q ** 2) for x in r)) for q, r in t))
    say("Q2649 factor from %.4f to %.4f" % (min(allb), max(allb)))
    ks = 2 * np.pi * S / 400e-9
    say("  violet light, 400 nm, at %.0e m: (2 pi s/wavelength)^2 = %.2e, so at most %.1e of a step; the shortest waves seen, photons of 1e20 eV: %.2e" % (S, ks ** 2, max(allb) * ks ** 2, (1e20 * 1.602176634e-19 * S / HC) ** 2 * max(allb)))
    say("\nthe pace on evenly stretched foam (does a wave bend where width changes?): stretched by 1 per cent along z at the same room along and across")
    for q in (.25, .5, 1.0):
        res = []
        for f in (1.0, 1.01):
            A2 = np.array([[a0, 0, 0], [0, a0, 0]])
            Y, M = np.array([[0, 0, 0], [a0 / 2, a0 / 2, a0 / 2 * f]]), np.diag([a0, a0, a0 * f])
            F = hd.Foam(Y, np.zeros(2), M)
            res.append([np.sort(F.light(np.array([k]) * q, full=True)[1][0])[2:4].mean() / q for k in ([0, 0, 1.], [1., 0, 0])])
        say("  2 pi s/wavelength %.2f: pace along %.6f, across %.6f; stretched %.6f and %.6f; change %.2e and %.2e = %.4f and %.4f x step x that squared" % (
            q, *res[0], *res[1], res[1][0] - res[0][0], res[1][1] - res[0][1], (res[1][0] - res[0][0]) / .01 / q ** 2, (res[1][1] - res[0][1]) / .01 / q ** 2))
    say("\nQ2650 the same rows with all voxels alike, but in one half each wall's gap is a thing of its own, 1 per cent over the way")
    for way in ("edge", "face", "corner"):
        X, L, nor, length, h = row(way, 10, 0.0)
        F = hd.Foam(X, np.zeros(20), L, (2, 2, 1))
        g = np.where((F.i < 10) & (F.j < 10), 1.01, np.where((F.i >= 10) & (F.j >= 10), 1.0, 1.005))
        H = copy.copy(F)
        H.l = F.l * g                                                         # capacity A/(way times g), coil times the mean g of its three walls
        H.K = F.K / g[F.tc].mean(1)
        w, w0 = levels(H, nor, length), levels(F, nor, length)
        say("  along the cube's %-6s: " % way + "; ".join("at %.3f comes back %s" % (q, " and ".join("%.5f" % x for x in r)) for q, r in (back(w, j, length, way, w0[4 * j + 3] - w0[4 * j]) for j in range(4))))
    say.keep()
