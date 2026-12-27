"""Added after the fixed lines: is the swelling the same in a larger box, from a kicked start, and with the loads' own dearer store on the pushed voxel?

box LAW ..    128 voxels in place of 54, 60 charges
kick LAW ..   60 charges, started from places and sizes knocked about by 0.04 of a voxel's width, three times
own LAW ..    the loads of section 9DU give a single voxel a smaller store than the walls' capacitors do (energy 0.359 against 0.283 of 2 pi / 114.17 for one charge squared). The
              difference, 0.076, is put on the pushed voxel as a cost that falls as one over its width. 30, 60 and 75 charges, by small steps
where LAW ..  which voxel gives way: the three smallest rooms and their places from the pushed voxel, in a box of 54 up to 42 charges and in one of 128 up to 60. In a box the
              voxel farthest from the pushed one sits right between its eight pictures and is squeezed by all of them; no voxel of an endless foam is
pin LAW ..    that voxel held at its room, box of 54, up to 69 charges, and the first level of the loads on the last three foams
Writes out/walls2_<task>_<law>.json"""
import json
import sys
import time
from multiprocessing import Pool

from kn_let_go import Pinned, crawl
from kn_walls import LAW, OUT, Pushed, hd, np, wo

OWN = .076


def law(name): return LAW[name] if name in LAW else wo.Tether(float(name[6:]), wo.NW)


def _do(job):
    task, name, seed = job; t0 = time.time()
    if task == "box":
        P = Pushed(law(name), 4); p = np.zeros(4 * P.n)
        for Q in (30, 60): p, nf, left = P.rest(Q, p, tol=5e-4)
        F, a, (N, _, _), (U, _, _) = P.parts(p); return dict(task=task, law=name, room=F.V[0], least=F.V.min(), field=U, left=left, s=time.time() - t0)
    if task == "kick":
        P = Pushed(law(name)); rng = np.random.default_rng(seed); n = P.n; p = np.r_[rng.normal(size=3 * n) * .04, rng.normal(size=n) * .04]; p[3 * n:] -= p[3 * n:].mean(); p, nf, left = P.rest(60, p); F = P.F; U = P.parts(p)[3][0]
        return dict(task=task, law=name, room=F.V[0], least=F.V.min(), field=U, cost=P.cost(p)[0], left=left, s=time.time() - t0)
    if task in ("where", "pin"):
        P = Pushed(law(name), 3 + seed); n = P.n; p = np.zeros(4 * n); rows = []; away = lambda X: (X - X[0] + P.L[0, 0] / 2) % P.L[0, 0] - P.L[0, 0] / 2
        if task == "pin": P.law = Pinned(P.law, int(np.linalg.norm(away(P.X), axis=1).argmax()))
        for Q in (30, 50, 60, 66, 69) if task == "pin" else (20, 30, 36, 42) if not seed else (20, 40, 50, 60):
            p, nf, left = P.rest(Q, p, tol=4e-4); F = P.F; o = np.argsort(F.V)[:3]; rows.append(dict(Q=Q, room=F.V[0], least=F.V[o].tolist(), places=np.round(away(F.X)[o], 2).tolist(), left=left, p=p.tolist() if task == "pin" else None))
        return dict(task=task, law=name, voxels=n, rows=rows, s=time.time() - t0)
    P = Pushed(law(name), extra=OWN); p = np.zeros(4 * P.n); rows = []
    for Q in (10., 20., 30., 40., 50., 60., 70.):
        p, ok, turns = crawl(P, Q, p, reach=.03, tol=1e-3); rows.append((Q, ok, P.F.V[0], P.F.V.min()))
        if not ok: break
    return dict(task=task, law=name, rows=rows, s=time.time() - t0)


def levels(r, pool):
    """how far the first level of the loads lies above nought on the last three foams of `pin`"""
    import kn_loads as ld
    X0, L = hd.bcc(3); n = len(X0); last = None
    for x in r["rows"]:
        p = np.array(x.pop("p"))
        if x["Q"] >= 60: last, back, x["level"] = ld.rest(hd.Foam(X0 + p[:3 * n].reshape(n, 3), p[3 * n:], L), x["Q"], pool, "own", last)


if __name__ == "__main__":
    task, names = sys.argv[1], sys.argv[2:]; jobs = [(task, n, s) for n in names for s in (range(3) if task == "kick" else range(2) if task == "where" else (0,))]; got = {}
    with Pool(4) as pool:
        for r in pool.imap(_do, jobs, chunksize=1):
            if task == "pin": levels(r, pool)
            got.setdefault(r["law"], []).append(r); print(json.dumps(r, default=lambda v: round(float(v), 5)), flush=True)
    for n, r in got.items(): json.dump(r, open(OUT + "/walls2_%s_%s.json" % (task, n), "w"), indent=1, default=float)
