"""Q2646 to Q2648: a wall pulls a little harder. How do its area and its span change, what do the others do, and what is left of the foam's own epsilon and mu.
Second slopes of light's noise and of the laws by the places and size numbers of all voxels, from section 9LB's tables (walllaw/out/hess_16.npz, hess_54.npz), solved for the extra pull.
The noise is taken as springs there, 11.82 beats a voxel, and the laws are set to rest against that. usage: se_ports.py 16 | 54"""
from se_lib import *
import itertools

from scipy.optimize import brentq, minimize
from wl_grip import Springs
from wl_lib import N0, moved, slopes

LAWS = {"film 1 N, vapor at one temperature": ("film", 1.0, "heat"), "film 1 N, a trapped wave": ("film", 1.0, "wave"), "film 2 N, vapor at one temperature": ("film", 2.0, "heat"), "film 5 N, vapor at one temperature": ("film", 5.0, "heat"),
        "favorite size 3 N": ("room", 3.0), "favorite size 10 N": ("room", 10.0), "springy wall k = 10": ("spring", 10.0)}


def parts(law):
    if law[0] == "film":
        a = law[1]
        return {"light": 1.0, "skin": a * N0 / A1, "room": N0 * ((2 * a - 1) / 3 if law[2] == "heat" else 4 * (2 * a - 1) / 9)}
    if law[0] == "room":
        return {"light": 1.0, "room": N0 * law[1]}
    c = tether_numbers(law[1])
    return {"light": 1.0, "skin": c[0], "p-1": c[1], "p-2": c[2]}


def whole(B, p):
    """the whole table of second slopes, from one voxel's, for all voxels are alike by shifts"""
    T = B.total(p, "H")
    n, inv = B.n, np.linalg.inv(B.L)
    at = {}
    for i, x in enumerate(B.X - B.X[0]):
        at[tuple(np.round((x @ inv) % 1.0, 6) % 1.0)] = i
    H = np.zeros((4 * n, 4 * n))
    for i in range(n):
        for j in range(n):
            k = at[tuple(np.round(((B.X[i] - B.X[j]) @ inv) % 1.0, 6) % 1.0)]
            H[4 * i:4 * i + 4, 4 * j:4 * j + 4] = T[k]
    return .5 * (H + H.T)


def fields(F):
    """the foam's own epsilon, 1/mu and the sum of an electron's steps, from every wall and seam (as in walllaw/wl_ohms.py)"""
    d = F.P[F.c] - F.P[F.a]
    V = abs(np.linalg.det(F.L))
    eps = np.einsum("w,wa,wb->ab", F.A / F.l, d, d) / V
    a = F.cr / 2
    nu = np.einsum("t,ta,tb->ab", F.K, a, a) / V
    step = np.einsum("w,wa,wb->ab", F.A, F.u, d) / V
    return eps, nu, step


def answer(F, H, g):
    """places and sizes that settle under one more pull g (slopes by places and sizes); an even shift of all places, or of all sizes, does nothing"""
    n = F.n
    Z = np.zeros((4 * n, 4))
    for a in range(4):
        Z[a::4, a] = 1 / np.sqrt(n)
    M = H + Z @ Z.T * abs(H).max()
    g = g - Z @ (Z.T @ g)
    y = -np.linalg.solve(M, g)
    return y.reshape(n, 4)


if __name__ == "__main__" and sys.argv[1] in ("16", "54"):
    say = Say("se_ports_%s.txt" % sys.argv[1])
    B = Springs(sys.argv[1])
    F = hd.Foam(B.X, np.zeros(B.n), B.L)
    one = .01 * N0 / A1                                                       # one per cent of a film that holds 1 N a voxel
    hexa, squa = int(np.argmax(F.A)), int(np.argmin(F.A))
    top = np.isin(F.i, np.nonzero(B.X[:, 2] < B.L[2, 2] / 2 - 1e-6)[0]).astype(float)       # walls that belong to the voxels of one half
    say("box of %d voxels; one per cent more tension is %.4f beats/s^2; six-sided walls %.4f s^2 and %.4f s apart, four-sided %.4f and %.4f" % (B.n, one, F.A[hexa], F.l[hexa], F.A[squa], F.l[squa]))
    worst = 0
    for name, law in LAWS.items():
        H = whole(B, parts(law))
        ev = np.linalg.eigvalsh(H)
        say("\n%s: the four lowest of the second slopes %s, then %.3f" % (name, np.round(ev[:4], 6).tolist(), ev[4]))
        for tag, EA, Eu in (("one six-sided wall", np.eye(F.m)[hexa], None), ("one four-sided wall", np.eye(F.m)[squa], None), ("all walls of one half", top, None), ("all walls", np.ones(F.m), None),
                            ("all walls, by (their way along z)^2", F.u[:, 2] ** 2, 2 * (F.A * F.u[:, 2])[:, None] * np.array([0., 0., 1.]))):
            gX, gw = F.pull(EA=EA, Eu=Eu) if Eu is not None else slopes(F, EA=EA)
            y = answer(F, H, one * np.c_[gX, gw].ravel())
            up, dn = moved(F, y[:, :3], y[:, 3]), moved(F, -y[:, :3], -y[:, 3])
            dA, dl = (up.A - dn.A) / 2 / F.A, (up.l - dn.l) / 2 / F.l
            dC = (up.A / up.l - dn.A / dn.l) / 2 / (F.A / F.l)
            e1, n1, s1 = fields(up)
            miss = max(abs(e1 - np.eye(3)).max(), abs(n1 - np.eye(3)).max(), abs(s1 - np.eye(3)).max())
            own = {"one six-sided wall": hexa, "one four-sided wall": squa}.get(tag)
            size = abs(dC[own]) if own is not None else abs(dC).max()
            if size > 1e-9:
                worst = max(worst, miss / size)
            if own is not None:
                near = np.array([w for w in range(F.m) if w != own])
                big = near[np.argsort(-abs(dC[near]))[:3]]
                say("  %-36s area %+.3f%%, span %+.3f%%, capacity %+.3f%%; the largest of the others %s%%; epsilon, 1/mu and the step sum miss one by %.0e" % (
                    tag, 100 * dA[own], 100 * dl[own], 100 * dC[own], np.round(100 * dC[big], 3).tolist(), miss))
                part = (F.A * F.l) * (dA + dl)                                # what each wall adds to the sum of area times span, wall by wall
                say("  %-36s of what its area times span loses (%.2e) the others give back %.6f" % ("", part[own], -part[near].sum() / part[own]))
            else:
                say("  %-36s capacities change by %+.3f%% to %+.3f%%; epsilon, 1/mu and the step sum miss one by %.0e" % (tag, 100 * dC.min(), 100 * dC.max(), miss))
    say("\nQ2646 largest miss over the change in capacity: %.1e" % worst)
    say("\nQ2648 all walls one per cent harder and the size free: an even foam of a given number")
    ks = hd.grid(3, F.L)
    w0 = np.sort(F.light(ks, full=True)[1].ravel())[-F.m:]
    for name, law in LAWS.items():
        if law[0] == "film":
            f = lambda v, a=law[1], h=law[2] == "heat": a * v ** (2 / 3) + (-(2 * a - 1) / 3 * np.log(v) if h else (2 * a - 1) * v ** (-1 / 3)) + v ** (-1 / 3)
        elif law[0] == "room":
            f = lambda v, k=law[1]: (v - 1) / 3 + k * (v - 1) ** 2 / 2 + v ** (-1 / 3)
        else:
            m = [(KEL["F"].A * KEL["F"].l ** j).sum() / 2 for j in (0, 1, 2)]
            c = np.array(tether_numbers(law[1])) / N0
            f = lambda v, c=c, m=m: c[0] * m[0] * v ** (2 / 3) + c[1] * m[1] * v + c[2] * m[2] * v ** (4 / 3) + v ** (-1 / 3)
        g = lambda v: f(v) + .01 * v ** (2 / 3)
        v = brentq(lambda x: d(g, x), .8, 1.05, xtol=1e-14)
        W = hd.Foam(F.X * v ** (1 / 3), F.w, F.L * v ** (1 / 3))                # the same foam at the new size, all of it worked anew
        w1 = np.sort(W.light(hd.grid(3, W.L), full=True)[1].ravel())[-F.m:]
        cap = np.sort(W.A / W.l) / np.sort(F.A / F.l) - 1
        coil = np.sort(1 / W.K) / np.sort(1 / F.K) - 1
        e1, n1, s1 = fields(W)
        say("  %-36s width %+.3f%%; capacities %+.3f%% to %+.3f%%, coils %+.3f%% to %+.3f%%; ohms of wall and seam off by %.0e, of the foam by %.0e; highest rates times width off by %.0e" % (
            name, 100 * (v ** (1 / 3) - 1), 100 * cap.min(), 100 * cap.max(), 100 * coil.min(), 100 * coil.max(), abs((1 + coil) / (1 + cap[0]) - 1).max(), abs(np.trace(e1) / np.trace(n1) - 1), abs(w1 * v ** (1 / 3) / w0 - 1).max()))
    say("\ntension by direction, box free to change its shape: every wall pulls harder by one per cent times (its way along z)^2, film of 1 N with vapor at one temperature")
    T1 = N0 / 3
    def cost(y, more):
        X, L = hd.bcc(1, np.exp(y[0]))
        f3 = np.exp(y[1])
        Z = hd.Foam(X * f3, np.zeros(2), L * f3)
        return (Z.light(hd.grid(6, Z.L)) + N0 / A1 * (Z.A * (1 + more * Z.u[:, 2] ** 2)).sum() - T1 * np.log(Z.V).sum()) / 2, Z
    base = minimize(lambda y: cost(y, 0.)[0], [0., 0.], method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-13)).x
    y = minimize(lambda y: cost(y, .01)[0], base, method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-13)).x
    Z0, Z = cost(base, 0.)[1], cost(y, .01)[1]
    miss = max(abs(q - np.eye(3)).max() for q in fields(Z))
    name = lambda F: {min((i, j, tuple(t)), (j, i, tuple(-t))): c for i, j, t, c in zip(F.i.tolist(), F.j.tolist(), F.t, F.A / F.l)}
    c0, c1 = name(Z0), name(Z)
    ch = np.array([c1[k] / c0[k] - 1 for k in c0])
    say("  the foam gets %+.3f%% in length along z and %+.3f%% across; capacities change by %+.3f%% to %+.3f%%; epsilon, 1/mu and the step sum miss one by %.0e" % (
        100 * (Z.L[2, 2] / Z0.L[2, 2] - 1), 100 * (Z.L[0, 0] / Z0.L[0, 0] - 1), 100 * ch.min(), 100 * ch.max(), miss))
    say.keep()
