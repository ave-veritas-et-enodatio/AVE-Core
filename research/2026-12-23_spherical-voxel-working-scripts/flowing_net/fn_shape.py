"""Q652 to Q655: nets with no order that pay for missing angle only (gravity for blocks).

Units: light's speed 1, and gravity's strength such that c^4/(16 pi G) = 1. The state of a net
is the change x of its edge lengths. Energy x.K.x/2 with K twice the change of the angles round
each edge with each length; inertia x'.M.x'/2 for a quarter of the stretch rate squared per
volume. The second rule is C x = 0 with C = X^T K, X the edges' change when corners swell.
Rates squared are given in units of k^2, k = 2 pi over the box's side.
Writes shape.json. About half a minute on four cores.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import scipy.linalg as la
import scipy.sparse as sp
import scipy.sparse.linalg as spla

import fn_common as fn

PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]


def angles(l):
    """The six angles between the faces of voxels with edge lengths l (n x 6), for complex l."""
    s = l * l
    p = np.zeros((len(l), 4, 3), complex)
    p[:, 1, 0] = l[:, 0]
    x2 = (s[:, 0] + s[:, 1] - s[:, 3]) / (2 * l[:, 0])
    y2 = np.sqrt(s[:, 1] - x2 * x2)
    x3 = (s[:, 0] + s[:, 2] - s[:, 4]) / (2 * l[:, 0])
    y3 = (s[:, 1] + s[:, 2] - s[:, 5] - 2 * x2 * x3) / (2 * y2)
    p[:, 2, 0], p[:, 2, 1] = x2, y2
    p[:, 3, 0], p[:, 3, 1], p[:, 3, 2] = x3, y3, np.sqrt(s[:, 2] - x3 * x3 - y3 * y3)
    out = np.zeros((len(l), 6), complex)
    for c, (i, j) in enumerate(PAIRS):
        k, m = [q for q in range(4) if q not in (i, j)]
        e = p[:, j] - p[:, i]
        a, b = np.cross(e, p[:, k] - p[:, i]), np.cross(e, p[:, m] - p[:, i])
        out[:, c] = np.arccos((a * b).sum(1) / np.sqrt((a * a).sum(1) * (b * b).sum(1)))
    return out


def edges(net):
    vec = np.stack([net["x"][:, j] - net["x"][:, i] for i, j in PAIRS], 1)
    return vec, np.linalg.norm(vec, axis=2)


def gather(net, blk):
    """Sum 6 x 6 blocks of the voxels into a matrix over the edges."""
    r = np.repeat(net["e_of_t"], 6, axis=1).ravel()
    q = np.tile(net["e_of_t"], (1, 6)).ravel()
    return sp.csr_matrix((blk.ravel(), (r, q)), shape=(net["ne"], net["ne"]))


def stretch(net):
    """For each voxel the 6 x 6 matrix from its edges' changes to its stretch xx yy zz xy xz yz."""
    vec, l = edges(net)
    A = np.concatenate([vec ** 2, 2 * vec[..., [0]] * vec[..., [1]], 2 * vec[..., [0]] * vec[..., [2]],
                        2 * vec[..., [1]] * vec[..., [2]]], axis=2)
    return np.linalg.solve(A, np.einsum("ti,ij->tij", 2 * l, np.eye(6)))


def inertia(net, against=0.0):
    """Half the space of each voxel times (stretch rate squared less `against` times its swelling
    rate squared). 0 is ordinary inertia; 1 is the standard theory's own."""
    tr = np.array([1, 1, 1, 0, 0, 0.0])
    W = np.diag([1, 1, 1, 2, 2, 2.0]) - against * np.outer(tr, tr)
    B = stretch(net)
    return gather(net, 0.5 * net["vol"][:, None, None] * np.einsum("tai,ab,tbj->tij", B, W, B))


def matrices(net):
    """K, M, X and C for a net with no order; the blocks of the angle matrix as well."""
    ne, nt, n = net["ne"], net["nt"], net["n"]
    assert net["epairs"] == PAIRS
    l = edges(net)[1]
    blk = np.zeros((nt, 6, 6))
    h = 1e-20
    for c in range(6):
        z = l.astype(complex)
        z[:, c] += 1j * h
        blk[:, :, c] = angles(z).imag / h
    turn = np.zeros(ne)
    np.add.at(turn, net["e_of_t"], angles(l.astype(complex)).real)
    assert abs(turn / (2 * np.pi) - 1).max() < 1e-6, "angles do not close"
    blk = 0.5 * (blk + blk.transpose(0, 2, 1))
    K = 2 * gather(net, blk)
    X = sp.csr_matrix((np.tile(net["len"] / 2, 2), (np.tile(np.arange(ne), 2), net["e_ends"].T.ravel())),
                      shape=(ne, n))
    return K, inertia(net), X, (X.T @ K).tocsr(), blk, l


def flows_of(net):
    """Edge changes from moving each corner along x, y, z and from the six even stretches."""
    u = net["e_vec"] / net["len"][:, None]
    end = net["end"].toarray()
    moves = np.concatenate([u[:, [a]] * end for a in range(3)], 1)
    even = np.stack([net["e_vec"][:, a] * net["e_vec"][:, b] / net["len"]
                     for a in range(3) for b in range(a, 3)], 1)
    return np.concatenate([moves, even], 1)


def counted(job):
    """Small nets in full: how many changes of shape cost nothing, lower the energy or raise it."""
    n, seed = job
    net = fn.no_order(n, 7000 * n + seed)
    K, M, X, C, blk, l = matrices(net)
    k2 = (2 * np.pi / net["side"]) ** 2
    w = la.eigh(K.toarray(), M.toarray(), eigvals_only=True)
    tol = 1e-6 * k2
    flows = flows_of(net)
    # rest state with mass at the corners: K x + C^T s = 0, C x = source
    rng = np.random.default_rng(seed)
    src = rng.standard_normal(n)
    src -= src.mean()
    big = np.block([[K.toarray(), C.T.toarray()], [C.toarray(), np.zeros((n, n))]])
    rhs = np.concatenate([np.zeros(net["ne"]), src])
    sol = np.linalg.lstsq(big, rhs, rcond=1e-11)[0]
    left = sol[:net["ne"]] + X @ sol[net["ne"]:]              # what is not a swelling by minus s
    c = np.linalg.lstsq(flows, left, rcond=1e-10)[0]
    return dict(corners=n, voxels=net["nt"], edges=net["ne"], free=int((abs(w) < tol).sum()),
                lower=int((w < -tol).sum()), raises=int((w > tol).sum()),
                flow_rank=int(np.linalg.matrix_rank(flows, tol=1e-8)),
                flow_cost=float(abs(K @ flows).max() / abs(K).max()),
                gap=[float(w[w < -tol].max() / k2), float(w[w > tol].min() / k2)],
                rest_checks=float(abs(big @ sol - rhs).max()),
                stretch_minus_slowing=float(abs(left - flows @ c).max() / abs(X @ sol[net["ne"]:]).max()))


def flatness(net):
    """1 for a regular voxel, 0 for one with its four corners in a plane."""
    l = edges(net)[1]
    return 6 * np.sqrt(2) * net["vol"] / (l ** 2).mean(1) ** 1.5


def smooth(net):
    """Twelve smooth gravity waves, two for each axis, sampled on the edges."""
    mid = np.zeros((net["ne"], 3))
    for c, (i, j) in enumerate(PAIRS):
        mid[net["e_of_t"][:, c]] = (net["x"][:, i] + net["x"][:, j]) / 2
    ev, out = net["e_vec"], []
    for d in range(3):
        a, b = [q for q in range(3) if q != d]
        for ph in (np.cos, np.sin):
            for h in ((ev[:, a] ** 2 - ev[:, b] ** 2) / np.sqrt(2), np.sqrt(2) * ev[:, a] * ev[:, b]):
                out.append(h / (2 * net["len"]) * ph(2 * np.pi / net["side"] * mid[:, d]))
    return np.array(out).T


def all_waves(net):
    """Every wave of a net under the second rule: rates squared, where the slow ones sit."""
    K, M, X, C, blk, l = matrices(net)
    n, ne = net["n"], net["ne"]
    k2 = (2 * np.pi / net["side"]) ** 2
    Z = la.qr(C[1:].T.toarray())[0][:, n - 1:]                # the ways that keep the rule
    w, y = la.eigh(Z.T @ (K @ Z), Z.T @ (M @ Z))
    w = w / k2
    tol = 1e-6
    pos = np.nonzero(w > tol)[0]
    v = Z @ y[:, pos]
    P = smooth(net)
    wt = (v.T @ (M @ P)) ** 2 / (P * (M @ P)).sum(0)
    rate2 = w[pos]
    near = (rate2 > 0.8) & (rate2 < 1.2)
    free = 1 - wt.sum(0).mean()
    B, q = stretch(net), flatness(net)
    height = 3 * net["vol"] / np.max([np.linalg.norm(np.cross(net["x"][:, b] - net["x"][:, a],
                                                              net["x"][:, c] - net["x"][:, a]), axis=1) / 2
                                      for a, b, c in ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3))], 0)
    seat = []
    for m in range(min(80, len(pos))):
        st = np.einsum("tij,tj->ti", B, v[:, m][net["e_of_t"]])
        e = net["vol"] * (st ** 2 * np.array([1, 1, 1, 2, 2, 2])).sum(1)
        e /= e.sum()
        t = int(e.argmax())
        seat.append([float(np.sqrt(rate2[m] * k2)), float(1 / (e ** 2).sum()), float(e[t]), float(q[t]),
                     float(height[t] / l[t].mean() ** 2)])
    return dict(corners=n, voxels=net["nt"], free=int((abs(w) <= tol).sum()), grow=int((w < -tol).sum()),
                k=float(np.sqrt(k2)), flattest=float(q.min()), rate2=rate2[:400].tolist(),
                under=int((rate2 < 1.5).sum()), lowest=float(rate2[0]),
                smooth_near=float(wt[near].sum(0).mean()), smooth_below=float(wt[rate2 <= 0.8].sum(0).mean()),
                smooth_free=float(free), seat=seat)


def raw(job):
    n, seed = job
    return all_waves(fn.no_order(n, 9000 * n + seed))


def long_ones(job):
    """Larger nets: the longest growing shapes and Newton's law."""
    n, seed = job
    net = fn.no_order(n, 9000 * n + seed)
    K, M, X, C, blk, l = matrices(net)
    k2 = (2 * np.pi / net["side"]) ** 2
    v0 = np.random.default_rng(1).standard_normal(net["ne"])
    g = np.sort(spla.eigsh(K.tocsc(), k=14, M=M.tocsc(), sigma=-0.95 * k2, which="LM",
                           return_eigenvectors=False, v0=v0, tol=1e-9))[::-1]
    g = g[g < -0.3 * k2]
    # swelling: X^T K X against four times the plain spreading operator, cells as weights
    cell = np.zeros(n)
    np.add.at(cell, net["e_ends"], (net["len"] * net["dual_area"] / 6)[:, None])
    L = -(X.T @ K @ X) / 4
    nw = np.sort(spla.eigsh(L.tocsc(), k=22, M=sp.diags(cell).tocsc(), sigma=1.5 * k2, which="LM",
                            return_eigenvectors=False))
    nw = nw[nw > 0.05 * k2]
    # a swelling that grows evenly across the box costs nothing, place by place
    mids = np.stack([(net["x"][:, i] + net["x"][:, j]) / 2 for i, j in PAIRS], 1)
    r = np.zeros(net["ne"])
    np.add.at(r, net["e_of_t"], np.einsum("tij,tj->ti", blk, l * (mids @ np.array([0.3, -0.7, 0.5]))))
    return dict(corners=n, voxels=net["nt"], grow=(np.sqrt(-g[:6] / k2)).tolist(), next=float(np.sqrt(-g[6] / k2)),
                newton=(nw[:18] / k2).tolist(), even_swell=float(abs(r).max() / abs(blk).max()))


def run(a):
    return a[0], dict(counted=counted, raw=raw, long=long_ones)[a[0]](a[1])


if __name__ == "__main__":
    plan = [("raw", (512, s)) for s in range(2)] + [("long", (1000, s)) for s in range(4)]
    plan += [("raw", (343, s)) for s in range(2)] + [("raw", (n, s)) for n in (216, 125) for s in range(4)]
    plan += [("long", (n, s)) for n in (512, 343, 216, 125) for s in range(4)]
    plan += [("counted", (n, s)) for n, s in ((64, 0), (64, 1), (64, 2), (100, 0), (125, 0), (125, 1))]
    with ProcessPoolExecutor(4) as pool:
        done = list(pool.map(run, plan))
    cnt, wav, lng = ([r for k, r in done if k == name] for name in ("counted", "raw", "long"))
    fn.save("shape.json", dict(counted=cnt, waves=wav, long=lng))
    for c in cnt:
        print(c)
    for n in (125, 216, 343, 512):
        r = [q for q in wav if q["corners"] == n]
        print("  %4d corners, %d nets, voxels %s: free %s grow %s | waves under 1.5 (a smooth stuff has 12): %s, lowest %s | "
              "a smooth wave: %.2f near its rate, %.2f below, %.2f at rest | flattest %s"
              % (n, len(r), [q["voxels"] for q in r], [q["free"] - 3 * n - 3 for q in r], [q["grow"] for q in r],
                 [q["under"] for q in r], ["%.3f" % q["lowest"] for q in r], np.mean([q["smooth_near"] for q in r]),
                 np.mean([q["smooth_below"] for q in r]), np.mean([q["smooth_free"] for q in r]),
                 ["%.3f" % q["flattest"] for q in r]))
    seat = np.array([s for q in wav for s in q["seat"][:20]])
    print("  slowest 20 of each net: spread on %.1f voxels (middle value), rate over height/edge^2 %.1f (%.1f to %.1f in the middle 80 per cent)"
          % (np.median(seat[:, 1]), np.median(seat[:, 0] / seat[:, 4]), *np.quantile(seat[:, 0] / seat[:, 4], [.1, .9])))
    for n in (125, 216, 343, 512, 1000):
        r = [q for q in lng if q["corners"] == n]
        g, nw = np.array([q["grow"] for q in r]), np.array([q["newton"] for q in r])
        print("  %4d corners, %d nets: grow at %.4f to %.4f, next at %.3f | Newton %.4f (%.4f to %.4f), next twelve %.4f | even swelling %.1e"
              % (n, len(r), g.min(), g.max(), np.mean([q["next"] for q in r]), nw[:, :6].mean(), nw[:, :6].min(),
                 nw[:, :6].max(), nw[:, 6:18].mean(), max(q["even_swell"] for q in r)))
