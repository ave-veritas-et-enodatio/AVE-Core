"""Do the walls hold until the first pair? One voxel of Kelvin's foam is pushed with charge, under each wall law that survived section 9LB. Lines Q2544 and Q2545.

A box of 54 voxels, 3.5e-29 m wide each. The charge's field sits in the walls as capacitors, area over spacing (foam circuit), with one over light's strength ONE at that
scale; the counter charge is spread evenly over the box. Its cost, the law's and light's noise together slide downhill in places and sizes, for one push after another, up
to 120 charges and back. usage: kn_walls.py LAW [LAW ..]   (one process for each)
Writes out/walls_<law>.txt and out/walls_<law>.npz (places and sizes at each push)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "walllaw"))
import json                                                                                                    # noqa: E402
import time                                                                                                    # noqa: E402
from multiprocessing import Pool                                                                               # noqa: E402

import wl_other as wo                                                                                          # noqa: E402
from scipy.optimize import minimize                                                                            # noqa: E402
from wl_lib import BEAT, hd, moved, noise_quick, np, slopes                                                    # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
ONE = 114.17                                                                                                   # one over light's strength at 3.5e-29 m (kn_known.py)
LAW = {"room2.67": wo.RoomW(8 / 3), "room3": wo.RoomW(3.), "room10": wo.RoomW(10.), "room30": wo.RoomW(30.), "room300": wo.RoomW(300.), "film0.85": wo.Bubble(.85), "film1": wo.Bubble(1.), "film2": wo.Bubble(2.),
       "film5": wo.Bubble(5.), "film7": wo.Bubble(7.), "wave1": wo.Bubble(1., 1 / 3), "spring6.25": wo.Tether(6.25, wo.NW), "spring10": wo.Tether(10., wo.NW), "spring19": wo.Tether(19., wo.NW)}


def field(F, Q):
    """energy of Q charges on voxel 0, and its slopes by each wall's capacitor"""
    n, C = F.n, np.maximum(F.A / F.l, 1e-12); L = np.zeros((n, n)); i, j = F.i, F.j; np.add.at(L, (i, j), -C); np.add.at(L, (j, i), -C); np.add.at(L, (i, i), C); np.add.at(L, (j, j), C)
    b = np.full(n, -1 / n); b[0] += 1; p = np.linalg.solve(L + 1 / n, b); g = 4 * np.pi / ONE * Q * Q; return .5 * g * p[0], -.5 * g * (p[i] - p[j]) ** 2, p


class Pushed:
    def __init__(s, law, m=3, extra=0., slow=0.):
        """extra: a further cost on the pushed voxel itself, by its width. slow: share by which light's noise and the field are slowed while the law is not"""
        s.law, s.extra, s.pace = law, extra, 1 - slow; s.X, s.L = hd.bcc(m); s.n = len(s.X); s.k = np.array([.25, .25, .25]) @ (2 * np.pi * np.linalg.inv(s.L)); s.Q = 0.

    def parts(s, p):
        n = s.n; F = hd.Foam(s.X + p[:3 * n].reshape(n, 3), p[3 * n:], s.L); return F, s.law.cost(F), noise_quick(F, s.k), field(F, s.Q)

    def cost(s, p):
        n = s.n
        try: F, a, (N, NC, NK), (U, UC, _) = s.parts(p)
        except (AssertionError, KeyError, ValueError, np.linalg.LinAlgError): return 1e4, np.zeros_like(p)
        if F.V.min() < 1e-4: return 1e4, np.zeros_like(p)
        q = s.law.parts(F); EC = s.pace * (NC + UC); EV = q.get("EV", 0) + np.zeros(n); E = a + s.pace * (N + U)
        if s.extra: x = s.pace * s.extra * 2 * np.pi / ONE * s.Q ** 2 * F.V[0] ** (-1 / 3); E += x; EV[0] -= x / 3 / F.V[0]
        gX, gw = slopes(F, EA=EC / F.l + q.get("EA", 0), El=-EC * F.A / F.l ** 2 + q.get("El", 0), Ele=s.pace * NK / F.ar, Ear=-s.pace * NK * F.le / F.ar ** 2, EV=EV); s.F = F; return E, np.r_[(gX - gX.mean(0)).ravel(), gw - gw.mean()]

    def rest(s, Q, p, tol=2e-4):
        s.Q = Q
        for _ in range(6):
            r = minimize(s.cost, p, jac=True, method="L-BFGS-B", options=dict(maxiter=400, maxfun=400, maxcor=20, ftol=1e-13, gtol=tol)); p = r.x
            if abs(r.jac).max() < 3 * tol: break
        s.cost(p); return p, r.nfev, abs(r.jac).max()


def walk(name, pushes=(0, 15, 30, 45, 60, 75, 90, 120, 60, 0), m=3, **how):
    out, t0, law = [], time.time(), LAW[name]; P = Pushed(law, m, **how); p = np.zeros(4 * P.n); keep, start = [], None
    for Q in pushes:
        p, nf, left = P.rest(Q, p); F, a, (N, _, _), (U, _, v) = P.parts(p)
        if start is None: start = a, N
        near = np.argsort(np.linalg.norm((F.X - F.X[0] + F.L[0, 0] / 2) % F.L[0, 0] - F.L[0, 0] / 2, axis=1))
        rows = dict(Q=Q, room=F.V[0], neighbors=[F.V[near[1:9]].mean(), F.V[near[9:15]].mean()], least=F.V.min(), most=np.delete(F.V, 0).max(), walls=int(((F.i == 0) & (F.A > 1e-3)).sum() + ((F.j == 0) & (F.A > 1e-3)).sum()), field=U, law=a - start[0], noise=N - start[1], volt=4 * np.pi / ONE * Q * v[0], steps=nf, left=left)
        keep.append((rows, p.copy())); out.append("%-10s push %3d: room of the pushed voxel %.3f, next 8 %.3f, next 6 %.3f, least %.3f; %2d walls; beats: field %.2f, law %+.2f, light's noise %+.2f; %d steps, slope left %.0e; %.0f s"
                                                % (name, Q, F.V[0], *rows["neighbors"], rows["least"], rows["walls"], U, rows["law"], rows["noise"], nf, left, time.time() - t0)); print(out[-1], flush=True)
    return name, out, keep


def _go(name): return walk(name)


if __name__ == "__main__":
    with Pool(4) as pool:
        for name, out, keep in pool.imap(_go, sys.argv[1:]):
            with open(os.path.join(OUT, "walls_%s.txt" % name), "w") as f: f.write("\n".join(out) + "\n")
            json.dump([r for r, _ in keep], open(os.path.join(OUT, "walls_%s.json" % name), "w"), indent=1, default=float); np.savez_compressed(os.path.join(OUT, "walls_%s.npz" % name), p=np.array([p for _, p in keep]))
