"""An offset that all voxels share: what moves if everything on a voxel slows alike, and what if all slows but the wall law? Lines Q2547 to Q2549, on Kelvin's foam.

even   the even foam: how much its voxels change their width for each unit of offset if the law keeps its pace, and with it 1/137 far away
LAW    one voxel pushed to its first pair (out/loads_<law>.json): light's noise and the field slowed by STEP and sped up by STEP, the law left as it is, the box at the width
       the even foam then has. Foams first, then the loads on them, as in kn_loads.py
whole  everything slowed alike, to 0.81 and to 0.1 of its pace: the foam and the count
usage: kn_offset.py even | kn_offset.py whole LAW .. | kn_offset.py LAW ..     Writes out/offset_*.json and .txt"""
import json
import os
import sys
import time
from multiprocessing import Pool

import kn_loads as ld
from kn_walls import LAW, ONE, OUT, Pushed, hd, np, wo
from scipy.optimize import minimize_scalar

STEP, CLOCKS, RUN = .04, 14e-9, .584 / 137.036                                                                 # RUN: relative shift of 1/137 far away for a relative change of a voxel's width (known loads)
BOUND = 4e-8                                                                                                   # 14(11)e-9 with twice its error


def width(law, pace, F=wo.KEL["F"], phi=2 * wo.NW):
    """width of the even foam's voxels at rest when light's noise runs at this pace and the law at its own"""
    r = minimize_scalar(lambda x: wo.at_size(law, F, pace * phi, x) / wo.NW, bounds=(.8, 1.2), method="bounded", options=dict(xatol=1e-10)); return r.x


def even():
    out = []; res = {}
    for name, law in LAW.items():
        h = 2e-3; g = (width(law, 1 - h) - width(law, 1 + h)) / (2 * h); deep = width(law, np.sqrt(1 - 2 * .17)); res[name] = dict(gear=g, far=RUN * g, times=abs(RUN * g) / BOUND, deep=deep)
        out.append("%-10s a voxel's width moves by %+.5f of itself for each unit of offset, 1/137 far away by %+.2e, %6.0f times what clocks allow: the law has to slow along to 1 part in %6.0f; at an offset of 0.17 the width would be %.4f"
                   % (name, g, RUN * g, abs(RUN * g) / BOUND, abs(RUN * g) / BOUND, deep)); print(out[-1], flush=True)
    open(OUT + "/offset_even.txt", "w").write("\n".join(out) + "\n"); json.dump(res, open(OUT + "/offset_even.json", "w"), indent=1)


def start(name, Q):
    """the state of the pushed foam at Q, between two worked pushes"""
    P = np.load(OUT + "/walls_%s.npz" % name)["p"]; q = [r["Q"] for r in json.load(open(OUT + "/walls_%s.json" % name))]; up = q.index(max(q)) + 1; return np.array([np.interp(Q, q[:up], P[:up, a]) for a in range(P.shape[1])])


def _rest(job):
    name, Q, slow, whole = job; law = LAW[name]; x = 1. if whole else width(law, 1 - slow); P = Pushed(law, slow=0. if whole else slow); P.X, P.L, P.k = P.X * x, P.L * x, P.k / x; n = P.n; p = start(name, Q); p = np.r_[p[:3 * n] * x, p[3 * n:] * x * x]
    if whole:
        cost = P.cost
        def slowed(z): E, g = cost(z); return E * whole, g * whole
        P.cost = slowed; p = start(name, .9 * Q)                                                               # from another push, so that it has to find its rest
    p, nf, left = P.rest(Q, p); F = hd.Foam(P.X + p[:3 * n].reshape(n, 3), p[3 * n:], P.L); return F, F.V[0] / F.V.mean(), left, x


def run(names, whole=None):
    t0, out = time.time(), []; Qs = {n: json.load(open(OUT + "/loads_%s.json" % n))[0]["charges"] for n in names}
    jobs = [(n, Qs[n], 0., w) for n in names for w in (1., .8124, .1)] if whole else [(n, Q, s, 0) for n in names for Q, s in ((Qs[n], 0.), (Qs[n], STEP), (Qs[n], -STEP), (1.04 * Qs[n], 0.))]
    with Pool(4) as pool:
        foams = pool.map(_rest, jobs, chunksize=1); print("foams at rest, %.0f s" % (time.time() - t0), flush=True); m = len(jobs) // len(names)
        for a, n in enumerate(names):
            top, room, last = [], [], None
            for (F, r, left, x), (_, Q, _, _) in zip(foams[m * a:m * a + m], jobs[m * a:m * a + m]): V, back, t = ld.rest(F, Q, pool, "own", last); last = V; top.append(t); room.append(r)
            if whole: res = dict(charges=Qs[n], top=top, room=room); say = "%-10s all slowed alike to 1, 0.81 and 0.10 of its pace: room of the pushed voxel %.5f %.5f %.5f; first level of the loads at the same push, in beats of its own, %+.5f %+.5f %+.5f" % (n, *room, *top)
            else:
                slope = (top[3] - top[0]) / .04; g = -(top[1] - top[2]) / (2 * STEP) / slope; res = dict(charges=Qs[n], gear=g, times=abs(g) / BOUND, room=room, top=top, slope=slope, widths=[f[3] for f in foams[m * a:m * a + m]], left=[f[2] for f in foams[m * a:m * a + m]])
                say = "%-10s first pair at %.2f charges; with all slowed by %.2f but the law the pushed voxel has %+.4f of its room more, sped up as much %+.4f; the count moves by %+.4f of itself for each unit of offset, %.1e times what the plan allows; %.0f s" % (n, Qs[n], STEP, room[1] / room[0] - 1, room[2] / room[0] - 1, g, abs(g) / BOUND, time.time() - t0)
            out.append(say); print(say, flush=True); json.dump(res, open(OUT + "/offset_%s%s.json" % ("whole_" if whole else "", n), "w"), indent=1, default=float)


if __name__ == "__main__":
    if sys.argv[1] == "even": even()
    elif sys.argv[1] == "whole": run(sys.argv[2:], True)
    else: run(sys.argv[1:])
