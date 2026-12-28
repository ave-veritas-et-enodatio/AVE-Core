"""The independent check's point S2 once more, on other nets than se_lean.py: Kelvin's foam with bowed seams, Weaire and Phelan's (A15), and foams without order.

Film alone, a vapor in each voxel that can not leave, no pressure from outside. Free: every corner, a middle point on every wall (and on every seam, where it says so), and the box. A voxel's
place is the middle of its room. A foam without order is not at rest as thrown; it slides downhill with its neighbors kept, and a hair of a price on short seams keeps them from closing.
Then every wall pulls by 1 + eps cos^2 of the lean between its own way and one axis, the foam slides down again, and light's pace is read before and after from the circuit itself.

se_lean2.py kelvin | a15 | loose SEED ...   (each writes out/se_lean2_*.txt)"""
import os
import sys
from multiprocessing import Pool

import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ("hold", "walllaw", "gravitysize", "bending"):
    sys.path.insert(0, f"{HERE}/../{d}")
import hd_lib as hd                                                             # noqa: E402

A1 = 2.6573680
SHORT = 2e-4                                                                    # price on a seam of length l: -SHORT ln l


class Free:
    """a foam whose corners are free, with the neighbors of a foam of hd_lib"""

    def __init__(s, F, fine=False):
        n, L = F.n, F.L
        s.n, s.L = n, L
        inv = np.linalg.inv(L)
        shift = np.round((F.P - F.X[np.arange(len(F.P)) % n]) @ inv).astype(int)
        names, cls, off = {}, [], []
        for t in F.T.tolist():                                                  # corners that are the same but for a step of the box
            q = [(p % n, tuple(shift[p])) for p in t]
            best = min((tuple(sorted((i, tuple(np.subtract(u, u0))) for i, u in q)), u0) for _, u0 in q)
            cls.append(names.setdefault(best[0], len(names)))
            off.append(best[1])
        cls, off = np.array(cls), np.array(off)
        Y = np.zeros((len(names), 3))
        for k, (c, o) in enumerate(zip(cls, off)):
            Y[c] = F.y[k] - o @ L
        points = [Y]
        count = len(Y)
        # seams: two corners each, one of each kind
        s.seam = np.array([[cls[a], cls[b]] for a, b in F.tv])
        s.seam_off = np.array([[off[a], off[b]] for a, b in F.tv], float)
        mids = {}
        if fine:
            for e, (a, b) in enumerate(F.tv):
                o = off[a]
                key = (cls[a], cls[b], tuple(off[b] - o))
                mids[key] = (count + e, np.zeros(3, int))
                mids[(cls[b], cls[a], tuple(o - off[b]))] = (count + e, o - off[b])
            points.append(np.array([(F.y[a] + F.y[b]) / 2 - off[a] @ L for a, b in F.tv]))
            count += len(F.tv)
        tri, trio, wall = [], [], []
        mid0 = []
        for w in range(F.m):
            ring = F.pv[F.pw == w]
            pts = []
            for a, b in zip(ring, np.roll(ring, -1)):
                pts.append((cls[a], off[a]))
                if fine:
                    k, o = mids[(cls[a], cls[b], tuple(off[b] - off[a]))]
                    pts.append((k, o + off[a]))
            mid0.append(F.y[ring].mean(0))
            y = np.array([F.y[a] for a in ring])
            turn = np.cross(y - y.mean(0), np.roll(y, -1, 0) - y.mean(0)).sum(0) @ F.u[w]
            for (a, oa), (b, ob) in zip(pts, pts[1:] + pts[:1]):
                if turn < 0:
                    (a, oa), (b, ob) = (b, ob), (a, oa)
                tri.append((count + w, a, b)), trio.append((np.zeros(3), oa, ob)), wall.append(w)
        points.append(np.array(mid0))
        s.R = np.concatenate(points)
        s.tri, s.trio, s.wall = np.array(tri), np.array(trio, float), np.array(wall)
        s.i, s.j, s.m = F.i, F.j, F.m
        s.ai, s.aj = shift[F.a].astype(float), shift[F.c].astype(float)         # the wall's two voxels, as steps of the box
        s.X = F.X.copy()
        s.loop, s.sgn, s.tt = F.tc, F.tg, F.tt
        s.tp, s.tps = F.tp % n, shift[F.tp].astype(float)
        s.z0 = np.r_[s.R.ravel(), np.zeros(6)]

    def box(s, e):
        return np.eye(3) + np.array([[e[0], e[3], e[4]], [e[3], e[1], e[5]], [e[4], e[5], e[2]]])

    def level(s, z, eps=0.0, axis=2, short=SHORT):
        """film f = 1 and vapor, for the whole box, with its slopes"""
        R, M = z[:-6].reshape(-1, 3), s.box(z[-6:])
        ref = R[s.tri] + s.trio @ s.L                                           # triangle, point, xyz
        r = ref @ M
        a = np.cross(r[:, 1] - r[:, 0], r[:, 2] - r[:, 0]) / 2
        h = np.linalg.norm(a, axis=1)
        E = (h + eps * a[:, axis] ** 2 / h).sum() / A1
        ga = a / h[:, None] * (1 - eps * a[:, axis] ** 2 / h ** 2)[:, None]
        ga[:, axis] += 2 * eps * a[:, axis] / h
        ga /= A1
        # rooms: a third of area times height over the voxel's own first place
        Xi, Xj = (s.X[s.i] + s.ai @ s.L)[s.wall], (s.X[s.j] + s.aj @ s.L)[s.wall]
        hi, hj = r[:, 0] - Xi @ M, r[:, 0] - Xj @ M
        V = (np.bincount(s.i[s.wall], (a * hi).sum(1), s.n) - np.bincount(s.j[s.wall], (a * hj).sum(1), s.n)) / 3
        if V.min() < 1e-3:
            return 1e6, np.zeros_like(z)
        E -= 2 / 3 * np.log(V).sum()
        p = -2 / 3 / V                                                          # slope with the room
        pi, pj = p[s.i][s.wall][:, None], p[s.j][s.wall][:, None]
        ga = ga + (pi * hi - pj * hj) / 3
        gr = np.zeros_like(r)
        gr[:, 1] = np.cross(r[:, 2] - r[:, 0], ga) / 2
        gr[:, 2] = np.cross(ga, r[:, 1] - r[:, 0]) / 2
        gr[:, 0] = -gr[:, 1] - gr[:, 2] + (pi - pj) * a / 3
        gM = np.einsum("tpa,tpb->ab", ref, gr)
        gM -= np.einsum("ta,tb->ab", Xi, pi * a / 3) - np.einsum("ta,tb->ab", Xj, pj * a / 3)
        g = np.zeros_like(R)
        np.add.at(g, s.tri, gr @ M.T)
        if short:
            q = R[s.seam] + s.seam_off @ s.L
            d = (q[:, 1] - q[:, 0]) @ M
            l2 = (d ** 2).sum(1)
            E -= short * np.log(l2).sum() / 2
            gd = -short * d / l2[:, None]
            np.add.at(g, s.seam[:, 1], gd @ M.T), np.add.at(g, s.seam[:, 0], -gd @ M.T)
            gM += (q[:, 1] - q[:, 0]).T @ gd
        return E, np.r_[g.ravel(), gM[0, 0], gM[1, 1], gM[2, 2], gM[0, 1] + gM[1, 0], gM[0, 2] + gM[2, 0], gM[1, 2] + gM[2, 1]]

    def rest(s, z=None, eps=0.0, axis=2, turns=8):
        z = s.z0.copy() if z is None else z.copy()
        fun = lambda y: s.level(y, eps, axis)
        for _ in range(turns):
            r = minimize(fun, z, jac=True, method="L-BFGS-B", options=dict(maxiter=4000, maxfun=6000, maxcor=40, ftol=1e-16, gtol=1e-10))
            z = r.x
            if abs(r.jac).max() < 1e-8:
                break
        return z, abs(r.jac).max()

    def circuit(s, z):
        """places, walls' and seams' shares and the ways, in the box as it now is"""
        R, M = z[:-6].reshape(-1, 3), s.box(z[-6:])
        r = (R[s.tri] + s.trio @ s.L) @ M
        a = np.cross(r[:, 1] - r[:, 0], r[:, 2] - r[:, 0]) / 2
        old = s.X @ M
        up = np.zeros((s.n, 3))
        V = np.zeros(s.n)
        for who, step, sign in ((s.i, s.ai, 1), (s.j, s.aj, -1)):               # the middle of a room, from the pyramids over its walls
            q = r - ((s.X[who] + step @ s.L)[s.wall] @ M)[:, None]
            v = sign * (a * q[:, 0]).sum(1) / 3
            np.add.at(up, who[s.wall], v[:, None] * q.sum(1) / 4)
            np.add.at(V, who[s.wall], v)
        X = old + up / V[:, None]
        A = np.stack([np.bincount(s.wall, a[:, c], s.m) for c in range(3)], 1)
        L = s.L @ M
        d = X[s.j] + s.aj @ L - X[s.i] - s.ai @ L
        C = (A * d).sum(1) / (d * d).sum(1)
        t = X[s.tp] + s.tps @ L
        T = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]) / 2
        q = (R[s.seam] + s.seam_off @ s.L) @ M
        l = q[:, 1] - q[:, 0]
        K = abs((l * T).sum(1)) / (T * T).sum(1)
        lean = np.degrees(np.arccos(np.clip((A * d).sum(1) / np.linalg.norm(A, axis=1) / np.linalg.norm(d, axis=1), -1, 1)))
        return dict(C=C, K=K, L=L, d=d, V=V, lean=lean, A=A, short=np.linalg.norm(l, axis=1).min(), room=abs(np.linalg.det(L)), sumA=A.T @ d / abs(np.linalg.det(L)))

    def pace(s, q, way, k=0.02):
        """light's two paces for a long wave along a way"""
        w = np.zeros(3)
        w[way] = k / np.cbrt(q["room"] / s.n)
        D = np.zeros((len(s.loop), s.m), complex)
        ph = np.exp(1j * (s.tt @ q["L"]) @ w)
        for c in range(3):
            np.add.at(D, (np.arange(len(D)), s.loop[:, c]), s.sgn[:, c] * ph[:, c])
        D = D / np.sqrt(q["C"])
        e = np.linalg.eigvalsh(D.conj().T @ (q["K"][:, None] * D))
        e = np.sqrt(np.maximum(e, 0)) / np.linalg.norm(w)
        return e[s.n:s.n + 2] if e[s.n - 1] < 1e-3 else e[s.n - 1:s.n + 1]


def answer(F, fine=False, eps=0.01, axes=(0, 1, 2)):
    """how light's pace along and across the axis moves when walls pull harder along it"""
    S = Free(F, fine)
    z, g = S.rest()
    q = S.circuit(z)
    base = np.array([S.pace(q, w) for w in range(3)])
    out = dict(base=base, lean=float(q["lean"].mean()), most=float(q["lean"].max()), short=float(q["short"]), slope=g, rooms=(float(q["V"].min()), float(q["V"].max())), check=float(abs(q["sumA"] - np.eye(3)).max()),
               walls=float(np.linalg.norm(q["A"], axis=1).sum() / S.n), moved=[])
    for ax in axes:
        z2, g2 = S.rest(z, eps, ax)
        q2 = S.circuit(z2)
        v = np.array([S.pace(q2, w) for w in range(3)]) - base
        out["moved"].append((v[ax], np.concatenate([v[w] for w in range(3) if w != ax]), g2, float(q2["short"])))
    return out


def loose(seed, n=23):                                                          # not 16: that many fall into Kelvin's foam by themselves when evened
    import gs_lib as gs
    p = gs.even("flat", gs.bd.throw("flat", n, 300 + seed, 0.8), 60)
    return answer(hd.Foam(p, np.zeros(n), np.eye(3) * n ** (1 / 3), rng=1))


def tell(tag, r, say):
    say(f"{tag}: walls {r['walls']:.4f} a voxel, rooms {r['rooms'][0]:.3f} to {r['rooms'][1]:.3f}, walls lean by {r['lean']:.2f} degrees on the mean and {r['most']:.2f} at most with all pulls alike, shortest seam {r['short']:.3f}, "
        f"sum of area by way less the room {r['check']:.0e}, slope left {r['slope']:.0e}")
    say("   light's pace less c, per cent, all pulls alike: " + "; ".join(f"along {'xyz'[w]} {100 * (v[0] - 1):+.3f} {100 * (v[1] - 1):+.3f}" for w, v in enumerate(r["base"])))
    for ax, (along, across, g, short) in enumerate(r["moved"]):
        say(f"   1 per cent harder along {'xyz'[ax]}: along it {100 * along[0]:+.3f} {100 * along[1]:+.3f}; across it " + " ".join(f"{100 * v:+.3f}" for v in across) + f"  (slope left {g:.0e})")


if __name__ == "__main__":
    what = sys.argv[1]
    lines = []

    def say(t):
        lines.append(t)
        print(t, flush=True)
    if what == "kelvin":
        X, L = hd.bcc(2)
        F = hd.Foam(X, np.zeros(len(X)), L)
        tell(f"Kelvin's foam, {F.n} voxels, straight seams", answer(F, axes=(0,)), say)
        tell(f"Kelvin's foam, {F.n} voxels, seams may bow", answer(F, True, axes=(0,)), say)
    elif what == "a15":
        X = np.array([(0, 0, 0), (.5, .5, .5), (.25, 0, .5), (.75, 0, .5), (.5, .25, 0), (.5, .75, 0), (0, .5, .25), (0, .5, .75)]) * 2.0
        F = hd.Foam(X, np.zeros(8), np.eye(3) * 2.0)
        tell("Weaire and Phelan's foam, 8 voxels, straight seams", answer(F, axes=(0,)), say)
        tell("Weaire and Phelan's foam, 8 voxels, seams may bow", answer(F, True, axes=(0,)), say)
    else:
        seeds = [int(q) for q in sys.argv[2:]]
        with Pool(4) as p:
            got = p.map(loose, seeds, chunksize=1)
        for s, r in zip(seeds, got):
            tell(f"23 voxels without order, seed {s}", r, say)
        al = np.array([np.mean(m[0]) for r in got for m in r["moved"]]) * 100
        ac = np.array([np.mean(m[1]) for r in got for m in r["moved"]]) * 100
        sp = np.array([abs(m[1][1] - m[1][0]) for r in got for m in r["moved"]]) * 100
        say(f"mean over {len(got)} foams and three axes: along {al.mean():+.3f} +- {al.std(ddof=1) / len(al) ** .5:.3f}, across {ac.mean():+.3f} +- {ac.std(ddof=1) / len(ac) ** .5:.3f} per cent; single ones along {al.min():+.3f} to {al.max():+.3f}; the two paces across part by {sp.mean():.3f}")
    open(f"{HERE}/out/se_lean2_{what}.txt", "w").write("\n".join(lines) + "\n")
