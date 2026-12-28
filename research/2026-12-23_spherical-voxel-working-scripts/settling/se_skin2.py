"""Q2641 and Q2642, once more with the skin allowed to settle: a pile of n layers of Kelvin's foam between two flat outer walls, square to the cube's face diagonal (one voxel to a layer).
The heights and sizes of all layers and the thickness are free; the way along the layers stays that of the resting foam. The outer walls hold the same film as the inner ones.
Trick: the pile and its mirror image fill a box that repeats, so the outer walls are the walls between a voxel and its own image. No line of light runs through them.
usage: se_skin2.py STRENGTH KIND LAYERS   (KIND 'heat' = vapor at one temperature, 'wave' = a trapped wave);   se_skin2.py read"""
from se_lib import *                                                          # first, for it sets one thread for each script
import copy
import json

from scipy.optimize import minimize
from wl_lib import noise, slopes

a0 = 2 ** (1 / 3)
Q = 6                                                                         # wave numbers along each side of a layer
AREA = a0 ** 2 / np.sqrt(2)
HAIR = np.array([3e-6, 2e-6])                                                 # the image stands a hair aside, so that no more than four voxels meet at a point


def pile(x, n):
    """heights as shares of the thickness, sizes, thickness"""
    z, w, H = x[:n] * x[2 * n], x[n:2 * n], x[2 * n]
    flat = np.array([[a0 / 2, a0 / np.sqrt(2)], [a0 / 2, -a0 / np.sqrt(2)]])
    xy = np.array([[a0 / 2 * (i % 2), 0.0] for i in range(n)])
    X = np.r_[np.c_[xy, z], np.c_[xy + HAIR, -z]]
    L = np.zeros((3, 3))
    L[:2, :2], L[2, 2] = flat, 2 * H
    return hd.Foam(X, np.r_[w, w], L, (2, 2, 1))


def part(F, n):
    """the pile without its image, for light: walls between two voxels of the pile"""
    inner = (F.i < n) & (F.j < n) & (F.t[:, 2] == 0)
    outer = (F.i < n) != (F.j < n)
    G = copy.copy(F)
    at = np.full(F.m, -1)
    at[inner] = np.arange(inner.sum())
    ok = inner[F.tc].all(1)
    G.tc, G.tg, G.tt, G.K, G.nt = at[F.tc[ok]], F.tg[ok], F.tt[ok], F.K[ok], int(ok.sum())
    G.A, G.l, G.m, G.n, G.V = F.A[inner], F.l[inner], int(inner.sum()), n, F.V[:n]
    G.ok, G.inner, G.outer = ok, inner, outer
    return G


class Cost:
    def __init__(s, a, kind, n): s.a, s.kind, s.n, s.z = a, kind, n, None
    def vapor(s, V):
        if s.kind == "heat":
            T = (2 * s.a - 1) / 3
            return -T * np.log(V), -T / V
        w = 2 * s.a - 1
        return w * V ** (-1 / 3), -w / 3 * V ** (-4 / 3)
    def __call__(s, x, parts=False):
        n = s.n
        if not (0 < x[0] and x[n - 1] < 1 and (np.diff(x[:n]) > 0).all()):    # a voxel's middle stays on its own side of the outer wall
            return 1e6, np.zeros(2 * n + 1)
        try:
            F = pile(x, n)
        except (AssertionError, KeyError, np.linalg.LinAlgError):
            return 1e6, np.zeros(2 * n + 1)
        G = part(F, n)
        ks = hd.grid((Q, Q, 1), F.L)
        ks[:, 2] = 0
        E, dC, dK, s.z = noise(G, ks, tol=1e-10, z0=s.z if s.z is not None and len(s.z) == G.nt else None)
        film = s.a * NW / A1
        g, dg = s.vapor(F.V[:n])
        e = E + film * (G.A.sum() + F.A[G.outer].sum()) + NW * g.sum()
        if parts:
            return dict(noise=E, inner=G.A.sum(), outer=F.A[G.outer].sum(), V=F.V[:n], vapor=NW * g.sum(), e=e, F=F, G=G)
        EA, El = np.zeros(F.m), np.zeros(F.m)
        EA[G.inner] = dC / G.l + film
        El[G.inner] = -dC * G.A / G.l ** 2
        EA[G.outer] = film
        Ele, Ear = np.zeros(F.nt), np.zeros(F.nt)
        Ele[G.ok] = dK / F.ar[G.ok]
        Ear[G.ok] = -dK * F.le[G.ok] / F.ar[G.ok] ** 2
        gX, gw, S = slopes(F, EA, El, np.r_[NW * dg, np.zeros(n)], Ele, Ear, box=True)
        gz = gX[:n, 2] - gX[n:, 2]
        return e, np.r_[gz * x[2 * n], gw[:n] + gw[n:], S[2, 2] / x[2 * n]]


def bulk():
    """noise of the endless foam with the same wave numbers along the layers"""
    n = 6
    F = pile(start(n), n)
    X = F.X[:n]
    L = F.L.copy()
    L[2, 2] /= 2
    B = hd.Foam(X, np.zeros(n), L, (2, 2, 1))
    assert abs(B.V - 1).max() < 1e-9
    return B.lightw(hd.grid((Q, Q, 6), L), tol=1e-10) / n


def start(n):
    H = n * a0 / np.sqrt(2)
    return np.r_[(np.arange(n) + .5) / n, np.zeros(n), H]


if __name__ == "__main__" and sys.argv[1] != "read":
    a, kind, n = float(sys.argv[2 - 1]), sys.argv[2], int(sys.argv[3])
    f = Cost(a, kind, n)
    x0 = start(n)
    if a == 1 and kind == "heat":                                             # slopes against differences
        x1 = x0 + np.random.default_rng(1).standard_normal(2 * n + 1) * .003
        g = f(x1)[1]
        num = []
        for i in range(2 * n + 1):
            u = np.zeros(2 * n + 1)
            u[i] = 1e-4
            num.append((f(x1 + u)[0] - f(x1 - u)[0]) / 2e-4)
        print("slopes checked: worst miss %.1e of %.1e" % (abs(g - num).max(), abs(g).max()), flush=True)
    e_bulk = bulk() + NW * (a + (0 if kind == "heat" else 2 * a - 1))
    first = f(x0, True)
    r = minimize(f, x0, jac=True, method="BFGS", options=dict(maxiter=400, gtol=1e-5))
    p = f(r.x, True)
    skin = lambda e: (e - n * e_bulk) / (2 * AREA)
    out = dict(a=a, kind=kind, n=n, flat_first=skin(first["e"]), settled=skin(p["e"]), left=float(abs(r.jac).max()), rooms=p["V"].tolist(), noise=(p["noise"] - n * bulk()) / (2 * AREA),
               film=((p["inner"] + p["outer"]) - n * A1) / (2 * AREA), outer=p["outer"] / (2 * AREA), gaps=np.diff(r.x[:n] * r.x[2 * n]).tolist(), thick=r.x[2 * n], message=str(r.message), x=r.x.tolist())
    out["vapor"] = (p["vapor"] - n * NW * (0 if kind == "heat" else 2 * a - 1)) / (2 * AREA)
    json.dump(out, open(os.path.join(OUT, "skin2_%g_%s_%d.json" % (a, kind, n)), "w"), indent=1)
    print("film %g N, %s, %d layers: flat outer wall put straight on %.3f beats/s^2; settled %.4f (noise %.3f, film %.4f s^2 a s^2 = %.3f, vapor %.3f); steepest slope left %.1e; rooms %s" % (
        a, kind, n, out["flat_first"], out["settled"], out["noise"], out["film"], out["film"] * a * NW / A1, out["vapor"], out["left"], np.round(p["V"], 4)))
elif __name__ == "__main__":
    import glob
    say = Say("se_skin2.txt")
    say("square to the cube's face diagonal, outer walls flat, all layers settled; beats for each s^2 of surface")
    for q in sorted(glob.glob(os.path.join(OUT, "skin2_*.json")), key=lambda q: (json.load(open(q))["kind"], json.load(open(q))["a"], json.load(open(q))["n"])):
        o = json.load(open(q))
        say("film %4g N, %-4s, %2d layers: %8.3f in all = noise %7.3f + film %7.3f (%.4f s^2 more film for each s^2) + vapor %7.3f; rooms from the outside in %s; steepest slope left %.0e" % (
            o["a"], o["kind"], o["n"], o["settled"], o["noise"], o["film"] * o["a"] * NW / A1, o["film"], o["vapor"], np.round(o["rooms"][:(o["n"] + 1) // 2], 3).tolist(), o["left"]))
    say.keep()
