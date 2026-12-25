"""Q658 to Q662: the same sheets taken to rest by bending alone, with nothing cut or joined.

24 sheets of about 36 voxels and 8 of about 79. Each corner of the mesh moves across the sheet so that the bend squared falls,
until its root mean square is under 0.0095 over the voxel radius. On each: light's store and fog, the pull and its balance, the
electron's lowest levels and top speeds. (Newton's rule, meant for the last stretch in the test note, throws a sheet with no
order off when a loose place gives too far; the same least squares steps are used to the end.) The meshes at rest are kept in a
scratch folder (UP_SCRATCH) for the second ways.
Usage: up_rest.py small|middle FIRST LAST. Writes rest_KIND_FIRST_LAST.json. About two minutes for each small sheet on one core.
up_rest.py again small|middle SEED...: a second go for sheets whose steps had stopped short of the goal. Writes again_KIND_FIRST_LAST.json.
up_rest.py finer SEED...: small sheets once more on a finer mesh and to half the bend. Writes finer_FIRST_LAST.json.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import json
import pathlib
import sys
import time

import numpy as np

import up_common as up
from up_light import fallen

SCRATCH = pathlib.Path(os.environ.get("UP_SCRATCH", "/tmp/up_scratch"))
GRID = {"small": 30, "middle": 39}           # a voxel radius is 4.5 steps of the mesh; `up_second.py mesh` and `finer` test it


def long_waves(s, t, A):
    """The pull's unevenness at the box's three longest waves: share that points along the wave, in squares, and size."""
    e, u, ar = up.faces(s, t, A)
    mid = s[t[:, 0]] + (up.wrap(s[t[:, 1]] - s[t[:, 0]]) + up.wrap(s[t[:, 2]] - s[t[:, 0]])) / 3
    V = abs(np.linalg.det(A))
    along = whole = 0.0
    for d in range(3):
        ph = np.exp(2j * np.pi * mid[:, d]) * ar
        T = (np.eye(3) * ph.sum() - np.einsum("t,ti,tj->ij", ph, u, u)) / V
        a = (abs(T) ** 2).sum()
        P = np.delete(np.delete(T, d, 0), d, 1)
        whole += a
        along += a - (abs(P) ** 2).sum()
    return float(along / whole), float(whole)


def measure(s, t, A, N, R):
    fc = up.faces(s, t, A)
    M3, raw, M12, raw12 = up.stores(s, t, A, fc)
    g, r = up.cloudiness(M12, N)
    al, wh = long_waves(s, t, A)
    even = np.trace(raw) / 3
    return dict(area=float(fc[2].sum()), store=M3, pull=raw, g=float(g), rates=r, along=al, uneven=wh / even ** 2 * N,
                entry=float(abs(M3 - raw).max() / even), store_over_pull=float(np.trace(M3) / np.trace(raw)))


def one(kind, seed, grid=None, goal=.0095):
    t0 = time.time()
    f, s, t = fallen(kind, seed, grid or GRID[kind])
    A = f.A
    chi, pieces = up.handles(s, t)
    N = -chi / 2
    R = .5 * N ** (-1 / 3)
    out = dict(kind=kind, seed=seed, corners=len(s), voxels=N, pieces=int(pieces))
    if grid:
        out["grid"] = grid
    if pieces > 1:
        return out
    out["fell"] = measure(s, t, A, N, R)
    s, t, story = up.settle(s, t, A, R, rounds=80, goal=.035, hold=.3)
    out["story"] = story
    return finish(out, s, t, A, N, R, (chi, 1), goal, t0)


def again(old, goal=.0095):
    """A second go for a sheet whose steps had stopped short of the goal: the triangles are tidied once more and it goes on from there."""
    t0 = time.time()
    z = np.load(SCRATCH / ("%s_%d.npz" % (old["kind"], old["seed"])))
    A, N = np.eye(3), old["voxels"]
    R = .5 * N ** (-1 / 3)
    out = {k: old[k] for k in ("kind", "seed", "corners", "voxels", "pieces", "fell", "story")}
    out["first_go"] = dict(bend=old["bend"], g=old["rest"]["g"])
    s, t, more = up.settle(z["s"], z["t"], A, R, rounds=80, goal=.033, hold=3.)
    out["second_story"] = more
    return finish(out, s, t, A, N, R, (round(-2 * N), 1), goal, t0)


def finish(out, s, t, A, N, R, shape, goal, t0):
    """The last stretch, and what is measured on the sheet at rest."""
    s, t, last = up.settle(s, t, A, R, rounds=80, goal=goal, hold=.1, keep_shape=False)
    out["last_stretch"] = last
    out["seconds_settling"] = time.time() - t0
    bend, M = up.bends(s, t, A)
    out["bend"] = float(np.sqrt((M * bend ** 2).sum() / M.sum()) * R)
    out["bend_mean"] = float((M * bend).sum() / M.sum() * R)
    out["same_handles"] = bool(up.handles(s, t) == shape)
    out["through_itself"] = up.runs_through_itself(s, t)
    out["rest"] = measure(s, t, A, N, R)
    X, n, w, b = up.on_mesh(s, t, A)
    lev, waves = up.electron(X, n, w, b, A, R, cap=4.0, many=24)
    first = 2 / 3 * 2 * np.pi * R
    out["levels"], out["first"], out["waves"] = lev, float(first), waves
    # the electron's top speed along each side of the box, from a small extra wave number
    k = .02 / R
    top = [up.electron(X, n, w, b, A, R, cap=4.0, k=k * np.eye(3)[d], many=2)[0].mean() / (k * R) for d in range(3)]
    out["top"] = top
    out["top_from_pull"] = (np.diag(out["rest"]["pull"]) / out["rest"]["area"]).tolist()
    out["seconds"] = time.time() - t0
    SCRATCH.mkdir(exist_ok=True)
    np.savez_compressed(SCRATCH / ("%s_%d%s.npz" % (out["kind"], out["seed"], "b" if "first_go" in out else "_fine" if "grid" in out else "")), s=s, t=t, voxels=N)
    return out


def main():
    if sys.argv[1] == "again":
        kind, seeds = sys.argv[2], [int(x) for x in sys.argv[3:]]
        olds = {r["seed"]: r for p in up.HERE.glob("rest_%s_*.json" % kind) for r in json.loads(p.read_text())}
        jobs, name = [(again, olds[i]) for i in seeds], "again_%s_%d_%d.json" % (kind, seeds[0], seeds[-1])
    elif sys.argv[1] == "finer":
        kind, seeds = "small", [int(x) for x in sys.argv[2:]]
        jobs, name = [(lambda i: one(kind, i, 42, .005), i) for i in seeds], "finer_%d_%d.json" % (seeds[0], seeds[-1])
    else:
        kind, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
        jobs, name = [(lambda i: one(kind, i), i) for i in range(a, b + 1)], "rest_%s_%d_%d.json" % (kind, a, b)
    rows = []
    for work, what in jobs:
        r = work(what)
        rows.append(r)
        seed = r["seed"]
        if "rest" in r:
            print(kind, seed, "voxels %.0f" % r["voxels"], "bend %.3f -> %.4f" % (r["story"][0], r["bend"]), "g %.3f -> %.3f" % (r["fell"]["g"], r["rest"]["g"]),
                  "store/pull %.3f -> %.4f" % (r["fell"]["store_over_pull"], r["rest"]["store_over_pull"]), "along %.2f -> %.3f" % (r["fell"]["along"], r["rest"]["along"]),
                  "levels", np.round(r["levels"][:2], 4), np.round(r["levels"][[2, 13, 14]] / r["first"], 3), "through itself", r["through_itself"], "%.0fs" % r["seconds"], flush=True)
        else:
            print(kind, seed, "pieces", r["pieces"], flush=True)
        up.save(name, rows)


if __name__ == "__main__":
    main()
