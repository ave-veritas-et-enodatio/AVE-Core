"""Nets with no order and an electron on them, for the cl_ scripts.

A net is that of section 9EE (flowing_net/fn_common.py): corners thrown at random into a box that repeats, the space between them cut into
voxels with four faces. The same corners give a foam: the bubble round a corner is all that lies nearer to it than to any other.

make(n, seed, kind)   kind "ports": voxels with four faces; "foam": bubbles. Gives for each contact its two voxels a and b, its area, its
                      direction out of a, its gap; and each voxel's room.
bare(net, k=...)      rule 1: half the area times the spin matrix along the contact's direction, for one half (the other has minus)
tie(net, r, k=...)    rule 2's second tie: r s/2 times area over gap times (here less there)
low(P, W, want)       the lowest levels of the two halves tied together: H = [[P, W], [W, -P]] has the levels +- the singular values of P + iW

Lengths come out in the corners' spacing; s is the side of a cube with the mean voxel's room. Levels are in hbar c over a length."""
import os
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "flowing_net"))
import fn_common as fn                                                                                        # noqa: E402

SIG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def make(n, seed, kind="ports", net=None):
    net = net or fn.no_order(n, 1000 * n + seed)
    if kind == "foam":
        a, b = net["e_ends"].T
        d = net["e_vec"] / net["len"][:, None]
        area, gap = net["dual_area"], net["len"]
        room = np.zeros(net["n"])
        np.add.at(room, a, area * gap / 6)
        np.add.at(room, b, area * gap / 6)
        place = net["x"][:0]
    else:
        port = net["port"].tocsr()                       # faces x voxels, plus for the voxel it leads out of
        a, b = np.empty(net["nf"], int), np.empty(net["nf"], int)
        coo = port.tocoo()
        a[coo.row[coo.data > 0]] = coo.col[coo.data > 0]
        b[coo.row[coo.data < 0]] = coo.col[coo.data < 0]
        d = np.zeros((net["nf"], 3))
        for c, f in enumerate(net["ftrip"]):             # each face seen from its voxel a, direction out of a
            p = net["x"][:, list(f)]
            far = net["x"][:, ({0, 1, 2, 3} - set(f)).pop()]
            nrm = np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0])
            nrm *= np.sign(((p[:, 0] - far) * nrm).sum(1))[:, None]
            fc = net["f_of_t"][:, c]
            mine = a[fc] == np.arange(net["nt"])
            d[fc[mine]] = (nrm / np.linalg.norm(nrm, axis=1)[:, None])[mine]
        area, gap, room = net["area"], net["dual_len"], net["vol"]
        place = net["cen"]
    out = dict(kind=kind, n=n, seed=seed, N=len(room), a=a, b=b, dir=d, area=area, gap=gap, room=room, side=net["side"], place=place, raw=net)
    out["s"] = (net["side"] ** 3 / len(room)) ** (1 / 3)
    assert abs(room.sum() / net["side"] ** 3 - 1) < 1e-9
    return out


def turn(net, k):
    """the phase a wave of wave number k picks up from a to b (the way between two middles runs along the contact's direction)"""
    return 1.0 if k is None else np.exp(1j * net["gap"] * (net["dir"] @ np.asarray(k)))


def bare(net, like=False, k=None):
    """rule 1 for one half, 2N x 2N, on amplitudes times the root of the room; with k, on a wave exp(ikx) times what repeats with the box"""
    a, b, N = net["a"], net["b"], net["N"]
    area = np.full(len(a), net["area"].mean()) if like else net["area"]
    f = -0.5j * area / np.sqrt(net["room"][a] * net["room"][b]) * turn(net, k)
    M = np.einsum("c,ci,ist->cst", f, net["dir"], SIG)   # what a gets from b
    rows, cols, vals = [], [], []
    for s in range(2):
        for t in range(2):
            rows += [2 * a + s, 2 * b + t]
            cols += [2 * b + t, 2 * a + s]
            vals += [M[:, s, t], M[:, s, t].conj()]
    return sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(2 * N, 2 * N))


def slope(net, k=None):
    """area over gap times (here less there), N x N, on amplitudes times the root of the room: the push-pull waves' rate squared"""
    a, b, N = net["a"], net["b"], net["N"]
    g = net["area"] / net["gap"]
    ra, rb = 1 / np.sqrt(net["room"][a]), 1 / np.sqrt(net["room"][b])
    p = turn(net, k)
    return sp.csr_matrix((np.concatenate([g * ra * ra, g * rb * rb, -g * ra * rb * p, -g * ra * rb * np.conj(p)]),
                          (np.concatenate([a, b, a, b]), np.concatenate([a, b, b, a]))), shape=(N, N))


def tie(net, r, k=None):
    return 0.5 * r * net["s"] * slope(net, k)


def even(net):
    e = np.sqrt(net["room"])
    return e / np.linalg.norm(e)


def low(P, W, net, want, vectors=False, tiny=1e-6):
    """the lowest `want` levels above the four at nought (singular values of P + iW, each doubled by turning time round)"""
    N = net["N"]
    Q = (P + 1j * sp.kron(W + tiny * sp.identity(N), sp.identity(2))).tocsc()
    lu = spla.splu(Q, permc_spec="MMD_AT_PLUS_A", diag_pivot_thresh=0.01, options=dict(SymmetricMode=True))
    e = even(net)
    Z = np.zeros((2 * N, 2))
    Z[0::2, 0] = e
    Z[1::2, 1] = e

    def act(v):
        v = v - Z @ (Z.T @ v)
        v = lu.solve(lu.solve(v, trans="H"))
        return v - Z @ (Z.T @ v)
    op = spla.LinearOperator((2 * N, 2 * N), matvec=act, dtype=complex)
    v0 = np.random.default_rng(7).standard_normal(2 * N) + 0j
    w, v = spla.eigsh(op, k=want, which="LA", tol=1e-9, v0=v0, ncv=max(3 * want, 40))
    o = np.argsort(-w)
    lev = 1 / np.sqrt(w[o])
    return (lev, v[:, o], Q) if vectors else lev
