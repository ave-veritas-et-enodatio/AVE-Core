"""Asked without a line: does the voxels' own trembling have a share in gravity's strength? A guide only.

One voxel is moved a little, its neighbors are held. What that costs in light's noise, in walls and in rooms gives a spring for each of three ways to go, and the
lowest state of a voxel of inertia 0.91 beats/c^2 (what light lends it if its values stay on wall and seam, section 9WC) holds half the sum of the three rates.
Compared between evened foams in flat and in bent space (60 moves), and between Kelvin's foam and the foam of 120. On foams without order the noise jumps where
small walls open and close, a third of the voxels have a way to go without a spring, and the mean does not settle; so the middle voxel (the median) is read there.

gs_tremble.py SPACE N FOAMS EACH     writes out/tremble_SPACE_N.npz (rows: springs of the noise, of the walls, of the rooms as 3 x 3 tables)
gs_tremble.py read                   the table"""
import json
import sys
from multiprocessing import Pool

import gs_lib as gs
import numpy as np

bd, bb = gs.bd, gs.bb
H = 0.04


def parts(space, p):
    f = bd.FOAM[space](p)
    ring = np.asarray(abs(f.ring).T @ f.K).ravel()
    e = bd.noise(bd.rates(f)) + bb.alone(f.C, ring).sum()
    if space == "bent":
        V = gs.rooms_bent(p, f)
    else:
        a, b = f.ends.T
        V = (np.bincount(a, f.area * f.gap, f.n) + np.bincount(b, f.area * f.gap, f.n)) / 6
    return np.array([e, f.area.sum(), ((V - 1) ** 2).sum() / 2])


def moved(space, p, i, d, basis):
    q = p.copy()
    if space == "flat":
        q[i] = q[i] + d @ basis
    else:
        w = np.linalg.norm(d) * bd.side_of(len(p))
        q[i] = np.cos(w) * p[i] + np.sin(w) * (d @ basis) / np.linalg.norm(d)
    return q


def springs(space, p, i):
    basis = np.eye(3) if space == "flat" else np.linalg.svd(p[i][None])[2][1:]
    e0 = parts(space, p)
    K = np.zeros((3, 3, 3))
    I = np.eye(3)
    for a in range(3):
        K[:, a, a] = (parts(space, moved(space, p, i, H * I[a], basis)) + parts(space, moved(space, p, i, -H * I[a], basis)) - 2 * e0) / H ** 2
    for a, b in ((0, 1), (0, 2), (1, 2)):
        d = (I[a] + I[b]) / 2 ** .5
        two = (parts(space, moved(space, p, i, H * d, basis)) + parts(space, moved(space, p, i, -H * d, basis)) - 2 * e0) / H ** 2
        K[:, a, b] = K[:, b, a] = two - (K[:, a, a] + K[:, b, b]) / 2
    return K


def job(j):
    space, n, seed, each = j
    p = gs.even(space, bd.throw(space, n, 900 + seed, 0.8), 60)
    return [springs(space, p, i) for i in range(each)]


def exact(which):
    rng = np.random.default_rng(5)
    if which == "120":
        p = gs.exact(120) + 1e-7 * rng.standard_normal((120, 4))
        return springs("bent", p / np.linalg.norm(p, axis=1)[:, None], 0)
    X, L = gs.hd.bcc(4)
    return springs("flat", X + 1e-7 * rng.standard_normal(X.shape) + 0.1, 0)


LAWS = [("favorite size 2.67 N", 0.0, 8 / 3), ("favorite size 10 N", 0.0, 10.0)] + [(f"sealed film {f:g} N", f, (2 * f - 1) / 3) for f in (0.85, 2.0, 7.0)]


def hold(K, f, k, m=0.91):
    """half the sum of the three rates, for each voxel; springs under nought count as none"""
    T = K[:, 0] + gs.N * (f / gs.A1 * K[:, 1] + k * K[:, 2])
    w = np.linalg.eigvalsh(T)
    return 0.5 * np.sqrt(np.maximum(w, 0) / m).sum(1), (w < 0).mean()


if __name__ == "__main__":
    if sys.argv[1] != "read":
        space, n, foams, each = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        with Pool(4) as p:
            r = p.map(job, [(space, n, s, each) for s in range(foams)], chunksize=1)
        np.savez_compressed(f"{gs.OUT}/tremble_{space}_{n}.npz", K=np.array(r))
        print(space, n, np.array(r).shape)
        sys.exit()
    say = gs.Say("tremble.txt")
    A, B = exact("Kelvin")[None], exact("120")[None]
    say("springs of one voxel, mean of the three ways, beats for each s^2: noise, walls (for 1 beat a unit of wall), rooms (for 1 beat a unit)")
    for t, K in (("Kelvin", A), ("the 120", B)):
        say(f"  {t:12s}", " ".join(f"{np.trace(K[0, c]) / 3:9.3f}" for c in range(3)))
    data = {(s, n): np.load(f"{gs.OUT}/tremble_{s}_{n}.npz")["K"] for s, n in (("flat", 125), ("bent", 200), ("bent", 100))}
    for q, K in data.items():
        v = K.reshape(-1, 3, 3, 3)
        say(f"  {q[0]} {q[1]:4d}   ", " ".join(f"{np.trace(v[:, c], axis1=1, axis2=2).mean() / 3:9.3f}({np.trace(v[:, c], axis1=1, axis2=2).std(ddof=1) / 3 / len(v) ** .5:.3f})" for c in range(3)), f"  {len(v)} voxels")
    say("what a trembling voxel holds, beats, and its share for each x = 1; on evened foams the middle voxel")
    out = {}
    for nm, f, k in LAWS:
        a, b = hold(A, f, k)[0][0], hold(B, f, k)[0][0]
        x, y, e, neg, mean = [], [], [], [], []
        for (s, n), K in data.items():
            g, less = hold(K.reshape(-1, 3, 3, 3), f, k)
            g = g.reshape(K.shape[:2])                                         # foams x voxels
            rng = np.random.default_rng(1)
            x.append(0.0 if s == "flat" else bd.bend_of(n))
            y.append(np.median(g))
            e.append(np.std([np.median(g[rng.integers(0, len(g), len(g))]) for _ in range(400)]))
            mean.append(f"{g.mean():.1f}({g.mean(1).std(ddof=1) / len(g) ** .5:.1f})")
            neg.append(less)
        b1, db, chi = gs.fit(x, y, e, 1)
        out[nm] = dict(kelvin=a, the120=b, share_exact=(a - b) / bd.bend_of(120), flat=y[0], share=-float(b1[1]), error=float(db[1]))
        say(f"  {nm:22s} Kelvin {a:6.2f}, the 120 {b:6.2f}: share {(a - b) / bd.bend_of(120):+.2f} | evened foams, x = " + ", ".join(f"{q:.2f}: {u:.2f}({v:.2f})" for q, u, v in zip(x, y, e))
            + f": share {-b1[1]:+.2f} +- {db[1]:.2f} (chi^2 {chi:.1f} on 3 points); means {', '.join(mean)}; ways without a spring {100 * max(neg):.0f} per cent")
    say("  with an inertia of 3 or 12 in place of 0.91 all of these are 0.55 or 0.28 times as large")
    json.dump(out, open(f"{gs.OUT}/tremble.json", "w"), indent=1)
    say.keep()
