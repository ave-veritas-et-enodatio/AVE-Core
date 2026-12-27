"""Added after the fixed lines: where does a wall law let go? The push goes up in small steps, and the foam may move only by small steps too, so that it can not jump over a rim.
At each rest the lowest stiffness of the box is worked from the slopes (all 216 ways to move); where it reaches nought the rest is gone.
usage: kn_let_go.py LAW FROM TO STEP [back|plain|release|big|pin]     LAW may be springK for any K. back: down again by the same steps. plain: without the stiffness. big: that, in a box of 128 voxels.
pin: with the voxel farthest from the pushed one held at its room. In a box it sits right between the eight pictures of the pushed voxel and is squeezed by all of them, which no
voxel of an endless foam is.
release: from the state at 60 charges (out/walls_<law>.npz) the push is let go at once.     Writes out/letgo_<law>.txt and .json"""
import json
import sys
import time

from kn_walls import LAW, OUT, Pushed, np, wo
from scipy.optimize import minimize


def crawl(P, Q, p, reach=.02, tol=3e-4, turns=400):
    """slide downhill, no number by more than reach at once"""
    P.Q = Q
    for turn in range(turns):
        r = minimize(P.cost, p, jac=True, method="L-BFGS-B", bounds=np.c_[p - reach, p + reach], options=dict(maxiter=60, maxcor=20, ftol=1e-14, gtol=tol)); far = abs(r.x - p).max(); p = r.x; E, g = P.cost(p)
        if abs(g).max() < 3 * tol: return p, True, turn
        if P.F.V.min() < .25 or P.F.V.max() > 12: return p, False, turn
    return p, abs(g).max() < 3e-3, turn


class Pinned:
    """a wall law, and one voxel held at its room by a stiff spring of its own"""
    def __init__(s, law, far, K=3000.): s.law, s.far, s.K = law, far, K
    def cost(s, F): return s.law.cost(F) + .5 * s.K * (F.V[s.far] - 1) ** 2
    def parts(s, F): q = dict(s.law.parts(F)); EV = q.get("EV", 0) + np.zeros(F.n); EV[s.far] += s.K * (F.V[s.far] - 1); q["EV"] = EV; return q


def softest(P, p, h=1e-4):
    n = len(p); H = np.zeros((n, n))
    for a in range(n): d = np.zeros(n); d[a] = h; H[a] = (P.cost(p + d)[1] - P.cost(p - d)[1]) / (2 * h)
    H = (H + H.T) / 2; e, U = np.linalg.eigh(H); m = P.n; free = [a for a in range(n) if abs(np.r_[U[:3 * m, a].reshape(m, 3).sum(0), U[3 * m:, a].sum()]).max() < 1e-2 * m ** .5]; e, U = e[free], U[:, free]; a = np.argmin(e); u = U[:, a]
    return e[a], (u[:3] ** 2).sum() + u[3 * m] ** 2


if __name__ == "__main__":
    name, a, b, step = sys.argv[1], *map(float, sys.argv[2:5]); how = sys.argv[5] if len(sys.argv) > 5 else ""; t0, out, res = time.time(), [], []
    P = Pushed(LAW[name] if name in LAW else wo.Tether(float(name[6:]), wo.NW), 4 if how == "big" else 3); p = np.zeros(4 * P.n); path = [q for q in (10., 20., 30., 40., 50.) if q < a] + list(np.arange(a, b + 1e-9, step)); path += path[-2::-1] + [0.] if how == "back" else []
    if how == "pin": d = (P.X - P.X[0] + P.L[0, 0] / 2) % P.L[0, 0] - P.L[0, 0] / 2; P.law = Pinned(P.law, int(np.linalg.norm(d, axis=1).argmax()))
    if how == "release": p = np.load(OUT + "/walls_%s.npz" % name)["p"][[r["Q"] for r in json.load(open(OUT + "/walls_%s.json" % name))].index(60)]; path = [0.]
    for Q in path:
        if how == "big" and Q <= 30: p, ok = P.rest(Q, p, tol=5e-4)[0], True                                    # far from the edge a plain search will do
        else: p, ok, turns = crawl(P, Q, p, *((.03, 1e-3) if how == "big" else ()))
        F, law, (N, _, _), (U, _, v) = P.parts(p); soft = softest(P, p) if ok and Q >= a and how not in ("plain", "release", "big") else (np.nan, np.nan)
        out.append("%-10s push %6.2f: %s; room of the pushed voxel %.4f, least %.4f, most of the others %.4f; %d walls; field %.2f beats; lowest stiffness %.3f beats, %.2f of it on the pushed voxel; %.0f s" % (name, Q, "at rest" if ok else "NO REST", F.V[0], F.V.min(), np.delete(F.V, 0).max(), ((F.i == 0) & (F.A > 1e-3)).sum() + ((F.j == 0) & (F.A > 1e-3)).sum(), U, *soft, time.time() - t0))
        print(out[-1], flush=True); res.append(dict(Q=Q, ok=ok, room=F.V[0], least=F.V.min(), soft=soft[0]))
        if not ok: break
    name += "_" + how if how in ("release", "big", "pin") else ""; open(OUT + "/letgo_%s.txt" % name, "w").write("\n".join(out) + "\n"); json.dump(res, open(OUT + "/letgo_%s.json" % name, "w"), indent=1, default=float)
