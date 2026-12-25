"""After the lines: why Q654 fails on nets with flat voxels, and nets with no order and none flat.

Not among the fixed lines. Q654 failed on nets cut the usual way, where about one voxel in a
hundred is nearly flat and rings slowly by itself. Here
  a. the corners of nets with no order are moved, and the space cut again after each move, until
     no voxel is flat; then gravity's waves and light's are worked on the same net;
  b. the nets with flat voxels are worked again with the standard theory's own inertia, in which
     a voxel's swelling counts against.
Units and names as in fn_shape.py. Writes round.json. About a minute on four cores.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import itertools
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import scipy.linalg as la
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.spatial import Delaunay

import fn_common as fn
import fn_shape as sh

IMAGES = np.array(list(itertools.product((-1, 0, 1), repeat=3)))


def cut(pts, side, margin=2.3):
    """Corners and places of the voxels only, each once (quicker than fn.blocks)."""
    img = (pts[None] + side * IMAGES[:, None]).reshape(-1, 3)
    tag = np.tile(np.arange(len(pts)), 27)
    keep = np.all((img > -margin) & (img < side + margin), axis=1)
    img, tag = img[keep], tag[keep]
    simp = Delaunay(img).simplices
    lab = tag[simp]
    low = np.take_along_axis(simp, lab.argmin(1)[:, None], 1)[:, 0]
    once = np.all((img[low] >= 0) & (img[low] < side), axis=1)
    return lab[once], img[simp[once]]


def pull(t, x, n):
    """How flat each voxel is, and which way each corner has to go to round its voxels off:
    down the slope of the sum of 1/flatness^3."""
    v = np.linalg.det(x[:, 1:] - x[:, :1]) / 6
    d = x[:, :, None] - x[:, None]
    size = np.sqrt((d ** 2).sum((1, 2, 3)) / 12)
    v = np.abs(v)
    q = 6 * np.sqrt(2) * v / size ** 3
    g = np.zeros((n, 3))
    for i in range(4):
        a, b, c = [j for j in range(4) if j != i]
        nrm = np.cross(x[:, b] - x[:, a], x[:, c] - x[:, a]) / 6
        dv = nrm * np.sign(((x[:, i] - x[:, a]) * nrm).sum(1))[:, None]
        dl = (size / 2)[:, None] * (4 * x[:, i] - x.sum(1))
        slope = (dl / v[:, None] - (size ** 3 / v ** 2)[:, None] * dv) / (6 * np.sqrt(2))
        np.add.at(g, t[:, i], (3 * q ** -2)[:, None] * slope)
    return q, g


def rounded(n, seed, floor=0.4, steps=150):
    """A net with no order whose flattest voxel is above `floor`, or the best of `steps` moves."""
    pts, side = fn.throw(n, seed)
    best, kept = 0, pts
    for it in range(steps):
        q, g = pull(*cut(pts, side), n)
        if q.min() > best:
            best, kept = q.min(), pts.copy()
        if best > floor and it > 60:
            break
        r = np.linalg.norm(g, axis=1)
        step = 0.05 * max(1 - it / 120, 0) + 0.004
        pts = np.mod(pts - g * (step / np.maximum(r, 2 * np.median(r)))[:, None], side)
    return fn.blocks(kept, side)


def window(net, want=40, at=1.4):
    """Waves under the second rule nearest to `at` times k^2, for nets too large to do in full."""
    K, M, X, C, blk, l = sh.matrices(net)
    n, ne, k2 = net["n"], net["ne"], (2 * np.pi / net["side"]) ** 2
    C1, nought = C[1:], np.zeros(n - 1)
    lu = spla.splu(sp.bmat([[K - at * k2 * M, C1.T], [C1, None]]).tocsc())
    op = spla.LinearOperator(K.shape, matvec=lambda b: lu.solve(np.concatenate([b.ravel(), nought]))[:ne])
    w = np.sort(spla.eigsh(K.tocsc(), k=want, M=M.tocsc(), sigma=at * k2, OPinv=op, which="LM", tol=1e-9,
                           v0=np.random.default_rng(1).standard_normal(ne), return_eigenvectors=False)) / k2
    return dict(rate2=w.tolist(), seen_from=float(at - abs(w - at).max()), flattest=float(sh.flatness(net).min()))


def below(net, at):
    """How many waves have a rate squared under `at` times k^2, by the signs of a factoring
    (Sylvester's law): a second way, which misses none."""
    K, M, X, C, blk, l = sh.matrices(net)
    n, k2 = net["n"], (2 * np.pi / net["side"]) ** 2
    A = sp.bmat([[K - at * k2 * M, C[1:].T], [C[1:], -1e-7 * sp.identity(n - 1)]]).tocsc()
    lu = spla.splu(A, permc_spec="MMD_AT_PLUS_A", diag_pivot_thresh=0.0, options=dict(SymmetricMode=True))
    assert (lu.perm_r == lu.perm_c).all()
    return int((lu.U.diagonal() < 0).sum()) - (n - 1) - (3 * n + 3)


def rounds(job):
    n, seed = job
    net = rounded(n, 11000 * n + seed)
    out = window(net) if n > 512 else sh.all_waves(net)
    out["counted_under"] = {str(a): below(net, a) for a in (0.7, 1.2)}
    k2 = (2 * np.pi / net["side"]) ** 2
    _, _, eps, mu = fn.light(net, True)
    w = fn.light_lowest(net, True, k2)[0] / k2
    ring = np.bincount(net["e_of_t"].ravel())
    out.update(corners=n, voxels=net["nt"], light=w.tolist(), light_even=float(max(abs(eps - np.eye(3)).max(),
               abs(mu - np.eye(3)).max())), rings=np.bincount(ring, minlength=12)[:12].tolist(),
               meet=[int(q) for q in np.quantile(np.bincount(net["e_ends"].ravel()), [0, .5, 1])])
    # like contacts on the same net: how foggy
    _, _, eps, mu = fn.light(net, False)
    c2 = 9 / np.trace(eps) / np.trace(mu)
    w = fn.light_lowest(net, False, k2 * c2)[0][:12]
    out["fog_like"] = float(net["nt"] * ((w / w.mean() - 1) ** 2).mean() / 4)
    return out


def standard(job):
    """Nets with (or without) flat voxels and the standard theory's own inertia, moves of the
    corners free of inertia too (its shift)."""
    n, seed, none_flat = job
    net = rounded(n, 11000 * n + seed) if none_flat else fn.no_order(n, 9000 * n + seed)
    K, M, X, C, blk, l = sh.matrices(net)
    M1 = sh.inertia(net, 1.0)
    k2 = (2 * np.pi / net["side"]) ** 2
    Z = la.qr(C[1:].T.toarray())[0][:, n - 1:]
    w, y = la.eigh(Z.T @ (K @ Z))
    keep = w > 1e-8 * w.max()
    F, Q, stiff = Z @ y[:, ~keep], Z @ y[:, keep], w[keep]
    G, R = F.T @ (M1 @ F), F.T @ (M1 @ Q)
    Me = Q.T @ (M1 @ Q) - R.T @ np.linalg.pinv(G, rcond=1e-9) @ R
    s = 1 / np.sqrt(stiff)
    lam = la.eigvalsh((Me * s).T * s)                         # one over rate squared
    good = np.sort(1 / lam[lam > 1e-12]) / k2
    bad = np.sort(-1 / lam[lam < -1e-12])
    return dict(corners=n, voxels=net["nt"], flattest=float(sh.flatness(net).min()), none_flat=none_flat,
                rate2=good[:40].tolist(), wrong=len(bad), wrong_slowest=float(np.sqrt(bad[0])) if len(bad) else None,
                wrong_middle=float(np.sqrt(np.median(bad))) if len(bad) else None)


def run(a):
    return a[0], (rounds if a[0] == "round" else standard)(a[1])


if __name__ == "__main__":
    plan = [("round", (n, s)) for n, s in ((1000, 0), (1000, 1), (512, 0), (512, 1), (729, 0), (343, 0), (343, 1), (216, 0), (216, 1))]
    plan += [("standard", (n, s, f)) for n, s, f in ((343, 0, False), (343, 0, True), (216, 0, False), (216, 1, False), (216, 0, True),
                                                      (125, 0, False), (125, 1, False), (125, 0, True))]
    with ProcessPoolExecutor(4) as pool:
        done = list(pool.map(run, plan))
    rnd = sorted([r for k, r in done if k == "round"], key=lambda r: r["corners"])
    std = sorted([r for k, r in done if k == "standard"], key=lambda r: (r["none_flat"], r["corners"]))
    fn.save("round.json", dict(rounds=rnd, standard=std))
    for r in rnd:
        w = np.array(r["rate2"])
        near = w[(w > 0.6) & (w < 1.15)]
        a = np.array(r["light"])
        print("%4d corners %5d voxels, flattest %.3f, rings 3..9 %s, a corner meets %s | gravity: %d waves near k^2 at %.4f to %.4f, then %s"
              % (r["corners"], r["voxels"], r["flattest"], r["rings"][3:10], r["meet"], len(near), near.min(), near.max(),
                 np.round(w[w >= 1.15][:26], 3).tolist()))
        if "seat" in r:
            print("     lowest wave of all %.3f; grow %d; a smooth wave: %.3f near its rate, %.3f below, %.3f at rest" %
                  (r["lowest"], r["grow"], r["smooth_near"], r["smooth_below"], r["smooth_free"]))
        print("     counted: %d waves under 0.7 k^2, %d under 1.2" % tuple(r["counted_under"].values()))
        print("     light: %.4f to %.4f, then %.4f to %.4f; steady field even to %.0e; like contacts g %.2f"
              % (a[0], a[11], a[12], a[35], r["light_even"], r["fog_like"]))
    for r in std:
        w = np.array(r["rate2"])
        print("standard inertia, %4d corners, flattest %.3f: %.4f to %.4f, then %.4f to %.4f, next %.3f; %d wrong-signed, slowest %s middle %s"
              % (r["corners"], r["flattest"], w[0], w[11], w[12], w[35], w[36], r["wrong"], r["wrong_slowest"], r["wrong_middle"]))
