"""Q2641 and Q2642: what a cut through a foam costs for each square meter of new surface.
The cut runs between voxels. Both sides keep a film on their outer walls. No line of light runs through an outer wall (open ports), and a seam on the outside has no ring of
three voxels round it, so it carries no coil. Noise from the levels of the circuit with whole lines, slab against the endless foam. The foam stays as it was; se_skin2.py lets it settle."""
import copy
import itertools

from se_lib import *

a0 = 2 ** (1 / 3)
PRIM = np.array([[-.5, .5, .5], [.5, -.5, .5], [.5, .5, -.5]]) * a0
ROW = {"edge": (np.array([[1, 0, 0], [0, 1, 0]]) * a0, PRIM[0]), "face": (np.array([[1, -1, 0], [0, 0, 1]]) * a0, PRIM[2]), "corner": (np.array([[1, -1, 0], [0, 1, -1]]) * a0, PRIM[0])}


def cutfoam(F, keep):
    """the same foam with some walls shut to light, and the seams that lose a voxel of their three"""
    G = copy.copy(F)
    at = np.full(F.m, -1)
    at[keep] = np.arange(keep.sum())
    ok = keep[F.tc].all(1)
    G.tc, G.tg, G.tt, G.K, G.nt = at[F.tc[ok]], F.tg[ok], F.tt[ok], F.K[ok], int(ok.sum())
    G.A, G.l, G.m = F.A[keep], F.l[keep], int(keep.sum())
    return G


def pile(way, n):
    A2, step = ROW[way]
    L = np.vstack([A2, n * step])
    inv = np.linalg.inv(L)
    pts = []
    for t in itertools.product(range(-30, 31), repeat=3):
        p = np.array(t) @ PRIM
        f = p @ inv
        if (f > -1e-9).all() and (f < 1 - 1e-9).all():
            pts.append(p)
    X = np.array(pts)
    normal = np.cross(*A2)
    area = np.linalg.norm(normal)
    return X, L, area, normal / area


if __name__ == "__main__":
    say = Say("se_skin.txt")
    say("noise of the endless foam %.6f beats a voxel" % NW)
    res = {}
    for way, q, ns in (("edge", 10, (2, 4, 6, 8, 12)), ("face", 8, (2, 4, 6, 8)), ("corner", 8, (4, 6, 9, 12))):
        for n in ns:
            X, L, area, nor = pile(way, n)
            F = hd.Foam(X, np.zeros(len(X)), L, (2, 2, 1) if n > 3 else (2, 2, 2))
            assert abs(F.V - 1).max() < 1e-9
            keep = F.t[:, 2] == 0
            G = cutfoam(F, keep)
            ks = hd.grid((q, q, 1), L)
            w = G.light(ks, full=True)[1]
            assert (np.sort(w, 1)[:, len(X)] > 1e-3).all(), "a loose tie"          # just one still wave for each voxel
            E = G.lightw(ks, tol=1e-10)
            E1 = F.lightw(hd.grid((q, q, max(2, 24 // n)), L), tol=1e-10)
            noise = (E - E1) / (2 * area)
            film = F.A[~keep].sum() / (2 * area)                                   # film on both sides where one was: half of the cut walls is new for each side
            res[way] = (noise, film)
            say("cut square to the cube's %-6s, %2d voxels deep a column of %.3f s^2: walls cut %d of areas %s; waves lost %d; noise %.4f beats/s^2, film %.4f s^2 of new film for each s^2 = %.4f x (its strength in N) beats/s^2; nought at a film of %.3f N" % (
                way, len(X), area, (~keep).sum(), np.round(np.sort(F.A[~keep]), 4).tolist() if (~keep).sum() < 14 else "...", F.m - G.m, noise, film, film / A1 * NW, -noise / (film / A1 * NW)))
    for seed in (3, 4, 5):
        X, L = hd.dart(36, 0.82, seed)
        F = hd.rooms(X, np.zeros(36), L, np.ones(36))
        for ax in range(3):
            keep = F.t[:, ax] == 0
            G = cutfoam(F, keep)
            qs = [2, 2, 2]
            qs[ax] = 1
            ks = hd.grid(tuple(qs), L)
            area = L[0, 0] ** 2
            E, E1 = G.lightw(ks, tol=1e-6), F.lightw(hd.grid(2, L), tol=1e-6)
            film = F.A[~keep].sum() / (2 * area)
            noise = (E - E1) / (2 * area)
            res["%d %d" % (seed, ax)] = (noise, film)
            say("foam without order %d, cut %d: %d walls cut; noise of the endless foam %.4f a voxel; noise %.4f beats/s^2, film %.4f s^2 for each s^2 = %.4f x strength; nought at %.3f N" % (seed, ax, (~keep).sum(), E1 / 36, noise, film, film / A1 * NW, -noise / (film / A1 * NW)))
    np.savez(os.path.join(OUT, "skin.npz"), names=list(res), noise=[v[0] for v in res.values()], film=[v[1] for v in res.values()])
    say.keep()
