"""A second way for the numbers of the settling test. Geometry by scipy's Voronoi cells and half spaces (walllaw/wl_check.py, which takes nothing from hd_lib), closed formulas against slopes,
the ports by letting the foam settle anew with the pull put on, the way of reading an echo from split levels against a plain ladder that can be worked by hand.
usage: se_check.py books | skin | ports | ohms | echo"""
from se_lib import *
import itertools
import json

from scipy.integrate import quad
from scipy.optimize import minimize
import wl_check as wc

what = sys.argv[1]
say = Say("se_check_%s.txt" % what)

if what == "books":
    lP, tP, EP = np.sqrt(HBAR * G / C ** 3), np.sqrt(HBAR * G / C ** 5), np.sqrt(HBAR * C ** 5 / G)
    rho = NW / (S / lP) ** 4                                                  # light's noise in Planck's units
    H = np.sqrt(8 * np.pi / 3 * rho) / tP
    say("noise read whole, in Planck's units: %.4e; doubling %.4e s" % (rho, np.log(2) / H))
    say("measured level %.4e, digits %.3f" % (LEVEL * lP ** 3 / EP, np.log10(rho / (LEVEL * lP ** 3 / EP))))
    m2 = (KEL["F"].A * KEL["F"].l ** 2).sum() / 2 / A1
    for law in laws():
        n = law.name
        if n.startswith("fav"):
            k = float(n.split()[2]) if "2.67" not in n else 8 / 3
            K = k + 4 / 9
        elif n.startswith("sealed"):
            a = float(n.split()[2])
            K = 2 * a / 3 if "trapped" in n else 4 * a / 9 + 1 / 9
        else:
            k = float(n.split("=")[1])
            # sigma = c0 + c1 l + c2 l^2 on spans that all grow alike: second slope at rest with first slope and level nought
            c0, c1, c2 = (x / NW for x in tether_numbers(k, NW))
            M = [(KEL["F"].A * KEL["F"].l ** j).sum() / 2 for j in (0, 1, 2)]
            K = -2 / 9 * c0 * M[0] + 0 * c1 * M[1] + 4 / 9 * c2 * M[2] + 4 / 9
        say("  %-46s K by formula %.6f, by slopes %.6f" % (n, K, dd(lambda x: law.e(x, 0.0), 1.0)))
    say("how long a stretched foam takes from today's growth to a tenth more room: the whole law, by one integral, against the spring's formula")
    for law in laws():
        if law.name in ("sealed film 1 N, vapor at one temperature", "sealed film 5 N, a trapped wave", "favorite size 3 N"):
            e0 = float(law.e(1.0, 0.0))
            K = dd(lambda x: law.e(x, 0.0), 1.0)
            g = np.sqrt(12 * np.pi * G * K * N / S ** 3 / C ** 2)
            f = lambda u: np.exp(u) / np.sqrt((3 * H0) ** 2 + 24 * np.pi * G / C ** 2 * N / S ** 3 * (max(law.e(np.exp(np.exp(u)), 0.0) - e0, 0) if np.exp(u) > 1e-4 else K * np.exp(2 * u) / 2) / np.exp(np.exp(u)))
            t = quad(f, np.log(1e-60), np.log(np.log(1.1)), limit=2000, epsrel=1e-9)[0]
            say("  %-46s %.3e s; spring's formula %.3e s" % (law.name, t, np.arcsinh(np.log(1.1) * g / (3 * H0)) / g))
    # a hair of outside push from an outer skin
    for a, t, K in ((2, 2.47, 1.0), (7, 19.44, 3.22)):
        say("outer skin of a film of %g N on a ball of 14.5 billion light-years: a voxel's width changes by %.1e" % (a, 2 * t / (K * NW) * S / EDGE / 3))

if what == "skin":
    a0 = 2 ** (1 / 3)
    X = np.array([[a0 / 2 * (k % 2)] * 2 + [k * a0 / 2] for k in range(8)])
    L = np.diag([a0, a0, 4 * a0])
    Nn = wc.net(X, L, 2)
    gone = np.array([k[2][2] != 0 for k in Nn["keys"]])
    q = 8

    def level(N, cut, kz):
        C_, E, G_ = N["A"] / N["l"], 0, 2 * np.pi * np.linalg.inv(N["L"]).T
        at = np.full(len(C_), -1)
        at[~cut] = np.arange((~cut).sum())
        S_ = [s for s in N["seams"] if not any(cut[w] for w, _, _ in s[0])]
        K = np.array([s[1] / s[2] for s in S_])
        w = np.array([[at[r[0]] for r in s[0]] for s in S_])
        sg = np.array([[r[1] for r in s[0]] for s in S_])
        t = np.array([[r[2] for r in s[0]] for s in S_])
        c = 1 / np.sqrt(C_[~cut])
        ks = [np.array([(x + .5) / q, (y + .5) / q, z]) @ G_ for x in range(q) for y in range(q) for z in kz]
        for k in ks:
            B = np.zeros((len(K), len(c)), complex)
            np.add.at(B, (np.arange(len(K))[:, None], w), sg * np.exp(1j * (t @ N["L"]) @ k))
            M = B * c
            E += .5 * np.sqrt(np.maximum(np.linalg.eigvalsh(M.conj().T @ (K[:, None] * M)), 0)).sum()
        return E / len(ks)
    whole = level(Nn, np.zeros(len(gone), bool), (np.arange(6) + .5) / 6)
    slab = level(Nn, gone, (0.,))
    mine = (slab - whole) / (2 * a0 ** 2)
    film = Nn["A"][gone].sum() / (2 * a0 ** 2)
    # the first program with springs, for the same slab
    from se_skin import cutfoam, pile
    Y, M, area, _ = pile("edge", 8)
    F = hd.Foam(Y, np.zeros(8), M, (2, 2, 1))
    g = cutfoam(F, F.t[:, 2] == 0)
    first = (g.light(hd.grid((q, q, 1), M)) - F.light(hd.grid((q, q, 6), M))) / (2 * area)
    say("cut square to the cube's edge, springs in place of whole lines: second program %.5f beats/s^2, first program %.5f; film %.6f s^2 for each s^2" % (mine, first, film))
    # settled piles: rooms and walls by cutting space with planes
    from scipy.spatial import ConvexHull, HalfspaceIntersection
    for name in ("2_heat_9", "7_heat_9", "2_heat_6", "7_heat_6"):
        o = json.load(open(os.path.join(OUT, "skin2_%s.json" % name)))
        n, x = o["n"], np.array(o["x"])
        z, w, H = x[:n] * x[2 * n], x[n:2 * n], x[2 * n]
        flat = np.array([[a0 / 2, a0 / np.sqrt(2), 0], [a0 / 2, -a0 / np.sqrt(2), 0]])
        P = np.array([[a0 / 2 * (i % 2), 0, z[i]] for i in range(n)])
        sh = np.array([i * flat[0] + j * flat[1] for i in range(-3, 4) for j in range(-3, 4)])
        rooms, inner, outer = [], 0, 0
        for i in range(n):
            rows, tag = [[0, 0, -1, 0], [0, 0, 1, -H]], [-1, -1]
            for j in range(n):
                for s in sh:
                    y = P[j] + s
                    if j == i and abs(s).max() < 1e-9 or np.linalg.norm(y - P[i]) > 4.5:
                        continue
                    rows.append(np.r_[2 * (y - P[i]), P[i] @ P[i] - w[i] - y @ y + w[j]])
                    tag.append(j)
            hs = np.array(rows, float)
            hs /= np.linalg.norm(hs[:, :3], axis=1)[:, None]
            guess = np.r_[P[i][:2], min(max(P[i][2], .2), H - .2)]
            V = HalfspaceIntersection(hs, guess)
            hull = ConvexHull(V.intersections)
            rooms.append(hull.volume)
            for f, eq in zip(hull.simplices, hull.equations):
                p = V.intersections[f]
                ar = .5 * np.linalg.norm(np.cross(p[1] - p[0], p[2] - p[0]))
                flat_wall = abs(abs(eq[2]) - 1) < 1e-7 and (abs(p[:, 2]).max() < 1e-6 or abs(p[:, 2] - H).max() < 1e-6)
                outer += ar * flat_wall
                inner += ar * (not flat_wall) / 2
        area = a0 ** 2 / np.sqrt(2)
        say("settled pile %s: film by planes %.5f s^2 more for each s^2, first program %.5f; rooms differ by %.1e at most" % (name, (inner + outer - n * A1) / (2 * area), o["film"], abs(np.array(rooms) - o["rooms"]).max()))

if what == "ports":
    from wl_lib import N0, moved, slopes
    X, L = hd.bcc(2)
    F0 = hd.Foam(X, np.zeros(16), L)
    ks = hd.grid(3, L)
    hexa = int(np.argmax(F0.A))
    one = .01 * N0 / A1
    for name, a, k in (("film 1 N, vapor at one temperature", 1.0, None), ("favorite size 3 N", None, 3.0)):
        def cost(y, more, st=None):
            y = y.reshape(16, 4)
            F = moved(F0, y[:, :3], y[:, 3])
            e, (gX, gw) = F.light(ks, grad=True)
            EA = np.zeros(F.m)
            if a:
                T = (2 * a - 1) / 3 * N0
                e += a * N0 / A1 * F.A.sum() - T * np.log(F.V).sum()
                EA += a * N0 / A1
                EV = -T / F.V
            else:
                e += N0 * ((F.V - 1) / 3 + k * (F.V - 1) ** 2 / 2).sum()
                EV = N0 * (1 / 3 + k * (F.V - 1))
            e += more * F.A[hexa]
            EA[hexa] += more
            hX, hw = slopes(F, EA=EA, EV=EV)
            return e, np.c_[gX + hX, gw + hw].ravel()
        got = []
        for s in (1, -1):
            r = minimize(cost, np.zeros(64), args=(s * one,), jac=True, method="BFGS", options=dict(gtol=1e-9, maxiter=500))
            y = r.x.reshape(16, 4)
            F = moved(F0, y[:, :3], y[:, 3])
            N_ = wc.net(F.X, F.L, 2) if abs(np.ptp(F.w)) < 1e-12 else None
            d_ = F.P[F.c] - F.P[F.a]
            eps = np.einsum("w,wa,wb->ab", F.A / F.l, d_, d_) / 16
            got.append((F.A[hexa] / F0.A[hexa] - 1, F.l[hexa] / F0.l[hexa] - 1, (F.A / F.l)[hexa] / (F0.A / F0.l)[hexa] - 1, abs(eps - np.eye(3)).max(), abs(r.jac).max()))
        g = np.array(got)
        say("%-36s settled anew with %+.0f and %+.0f per cent on one six-sided wall: area %+.4f and %+.4f%%, span %+.4f and %+.4f%%, capacity %+.4f and %+.4f%%; epsilon misses one by %.0e; steepest slope left %.0e" % (
            name, 1, -1, *(100 * g[:, 0]), *(100 * g[:, 1]), *(100 * g[:, 2]), g[:, 3].max(), g[:, 4].max()))

if what == "ohms":
    r = np.random.default_rng(3)
    worst = [0, 0]
    for f in range(12):
        n = 20
        L = np.eye(3) * n ** (1 / 3)
        X = r.random((n, 3)) @ L
        for step in range(2):                                                 # a foam, and the same foam after some of its voxels were pulled aside
            Nn = wc.net(X, L, 2)
            d_ = np.array([X[j] + np.array(t) @ L - X[i] for i, j, t in Nn["keys"]])
            eps = np.einsum("w,wa,wb->ab", Nn["A"] / Nn["l"], d_, d_) / n
            a = []
            for ring, le, ar in Nn["seams"]:
                s = [g * d_[w] for w, g, t in ring]
                a.append(.5 * np.cross(s[0], s[1]))
            a = np.array(a)
            nu = np.einsum("t,ta,tb->ab", Nn["le"] / Nn["ar"], a, a) / n
            worst = [max(worst[0], abs(eps - np.eye(3)).max()), max(worst[1], abs(nu - np.eye(3)).max())]
            X = X + .08 * r.standard_normal(X.shape) * (r.random(n) < .3)[:, None]
    say("second program, 12 foams without order before and after a third of their voxels are pulled aside by a twelfth of a width: epsilon misses one by %.0e, 1/mu by %.0e" % tuple(worst))
    # flat films: the pulls themselves, seam by seam, from the corners' places
    for seed in (100, 103, 107):
        X, L = hd.dart(24, .7, seed)
        F = hd.Foam(X, .1 * np.random.default_rng(seed).standard_normal(24), L)
        mid = np.zeros((F.m, 3))
        cnt = np.bincount(F.pw, minlength=F.m)
        np.add.at(mid, F.pw, F.y[F.pv])
        mid /= cnt[:, None]                                                   # a point inside each wall, as seen from its first voxel
        res = []
        for t in range(F.nt):
            p, q = F.y[F.tv[t]]
            e = (q - p) / max(np.linalg.norm(q - p), 1e-300)
            pull = np.zeros(3)
            tot = 0
            for c in range(3):
                w = F.tc[t, c]
                # the wall's own middle, shifted to where this seam sees it: base point of the wall's first voxel in this ring
                P = F.P[F.tp[t]]
                i, j = (c, (c + 1) % 3) if F.tg[t, c] > 0 else ((c + 1) % 3, c)
                m = mid[w] - F.P[F.a[w]] + P[i]
                into = m - p - ((m - p) @ e) * e
                pull += F.l[w] * into / np.linalg.norm(into)
                tot += F.l[w]
            if np.linalg.norm(q - p) > 1e-3:
                res.append(np.linalg.norm(pull) / tot)
        say("  foam %d: every wall pulls as strongly as its two voxels are apart; what is left over at a seam is at most %.1e of the pulls (%d seams)" % (seed, max(res), len(res)))
    # tilted walls: pace from light's own levels against the still fields
    import contextlib, io
    with contextlib.redirect_stdout(io.StringIO()):
        import se_ohms
    keep_ = os.path.join(OUT, "se_ohms.txt")
    F = se_ohms.K16
    rr = np.random.default_rng(8)
    X = F.X + .05 * rr.standard_normal(F.X.shape)
    eps, mu, tilt = se_ohms.own(F, X)
    import copy
    H = copy.copy(F)
    P = (X[None] + (F.P.reshape(-1, F.n, 3) - F.X[None])).reshape(-1, 3)
    H.l = np.linalg.norm(P[F.c] - P[F.a], axis=1)
    H.K = F.le / (.5 * np.linalg.norm(np.cross(P[F.tp[:, 1]] - P[F.tp[:, 0]], P[F.tp[:, 2]] - P[F.tp[:, 0]]), axis=1))
    for u in np.eye(3):
        k = .01
        w = np.sort(H.light((k * u)[None], full=True)[1][0])[F.n:F.n + 2] / k
        kx = np.cross(np.eye(3), u)
        A_ = np.linalg.inv(eps) @ (kx.T @ np.linalg.inv(mu) @ kx)
        v = np.sort(np.sqrt(np.maximum(np.linalg.eigvals(A_).real, 0)))[1:]
        say("  walls tilted by %.1f degrees, wave along %s: pace from the levels %s, from epsilon and mu %s" % (tilt, u.astype(int).tolist(), np.round(w, 6).tolist(), np.round(v, 6).tolist()))

if what == "echo":
    # a plain ladder: coil s_i between knots, capacitor (s_i + s_i+1)/2 at each knot. Ring of 2n cells, one half wider; and the same step met by a wave on an endless ladder
    def ring(n, step):
        s = np.r_[np.full(n, 1 + step / 2), np.full(n, 1 - step / 2)]
        c = (s + np.roll(s, 1)) / 2                                           # knot i sits between cell i-1 and cell i
        M = np.zeros((2 * n, 2 * n), complex)
        for i in range(2 * n):
            j = (i + 1) % (2 * n)
            ph = -1.0 if j == 0 else 1.0                                      # half a wave to the ring
            M[i, i] += 1 / s[i]
            M[j, j] += 1 / s[i]
            M[i, j] -= ph / s[i]
            M[j, i] -= ph / s[i]
        q = 1 / np.sqrt(c)
        return np.sqrt(np.linalg.eigvalsh(q[:, None] * M * q))

    def met(w, step):
        """a wave of rate w on the first half of the ladder meets the second half"""
        s1, s2 = 1 + step / 2, 1 - step / 2
        k = [np.exp(2j * np.arcsin(w * s / 2)) for s in (s1, s2)]             # turn of phase from knot to knot
        # knot 0 is the border: V_-1 = 1/k1 + r k1, V_0 = 1 + r = t, V_1 = t k2;  (V0 - V-1)/s1 + (V0 - V1)/s2 = w^2 (s1 + s2)/2 V0
        A = np.array([[1, -1], [(1 - k[0]) / s1, (1 - k[1]) / s2 - w * w * (s1 + s2) / 2]], complex)
        b = np.array([-1, -(1 - 1 / k[0]) / s1], complex)
        return abs(np.linalg.solve(A, b)[0])
    for n in (6, 10, 20):
        for step in (.01, .02):
            e = ring(n, step)
            for j in range(3):
                pair = e[2 * j:2 * j + 2]
                r = np.ptp(pair) / pair.mean() * np.pi / 4 * (2 * j + 1)
                say("plain ladder, %d + %d cells, step %g: rate %.4f, echo from the split %.4e, met head on %.4e; over step and rate squared %.4f" % (n, n, step, pair.mean(), r, met(pair.mean(), step), r / step / pair.mean() ** 2))
say.keep()
