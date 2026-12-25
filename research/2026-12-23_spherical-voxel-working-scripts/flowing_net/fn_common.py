"""Nets of four-port voxels with and without order, and the waves on them.

Used by the other fn_ scripts. Two kinds of net:

no_order(n, seed)   n corners thrown at random into a periodic cube of side n^(1/3), no two
                    nearer than 0.8; the space between them cut into blocks with four faces
                    (Delaunay). A block is a voxel, a face a contact, an edge a ring.
diamond(m)          the ordered four-port net, 8 m^3 voxels, with swaps (class Net4).

Lengths are in corner spacings (no_order) or in the cubic cell's side (diamond).
"""
import itertools
import json
from pathlib import Path

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.spatial import Delaunay

HERE = Path(__file__).resolve().parent

# measured, as used in section 9Z of the living document
HBAR = 1.054571817e-34          # J s
C = 299792458.0                 # m/s
G = 6.67430e-11                 # m^3/(kg s^2)
EV = 1.602176634e-19            # J
PC = 3.0856775814913673e16      # m
YEAR = 3.15576e7                # s
SKY_EV = 3.32e15                # light of 3.735 +- 0.411 PeV, less one error
SKY_M = 8.0e3 * PC              # from 8.95 +- 0.96 kpc, less one error
SKY_K = SKY_EV * EV / (HBAR * C)
PLANCK = np.sqrt(HBAR * G / C**3)


def save(name, data):
    (HERE / name).write_text(json.dumps(data, indent=1, default=float) + "\n")


# ---------------------------------------------------------------- nets with no order

def throw(n, seed, gap=0.8):
    """n points in a periodic cube of side n^(1/3), no two nearer than gap."""
    rng = np.random.default_rng(seed)
    side = n ** (1 / 3)
    pts = np.empty((n, 3))
    have = 0
    while have < n:
        x = rng.random(3) * side
        if have:
            d = pts[:have] - x
            d -= side * np.round(d / side)
            if (d * d).sum(1).min() < gap * gap:
                continue
        pts[have] = x
        have += 1
    return pts, side


def no_order(n, seed, gap=0.8):
    pts, side = throw(n, seed, gap)
    return blocks(pts, side)


def blocks(pts, side):
    """Cut a periodic cube into voxels with four faces; return who meets whom, and the sizes."""
    n = len(pts)
    margin = 3.0
    img, tag, shf = [], [], []
    for s in itertools.product((-1, 0, 1), repeat=3):
        p = pts + side * np.array(s)
        keep = np.all((p > -margin) & (p < side + margin), axis=1)
        img.append(p[keep])
        tag.append(np.nonzero(keep)[0])
        shf.append(np.tile(s, (keep.sum(), 1)))
    img, tag, shf = np.vstack(img), np.concatenate(tag), np.vstack(shf)
    simp = Delaunay(img).simplices
    order = np.argsort(tag[simp], axis=1)
    simp = np.take_along_axis(simp, order, axis=1)
    simp = simp[np.all(shf[simp[:, 0]] == 0, axis=1)]      # each voxel once
    t = tag[simp]                                          # corners, in rising order
    s = shf[simp]                                          # their images
    x = pts[t] + side * s                                  # their places

    def key(cols):
        """A number for the corners in cols and for how their images lie to the first."""
        k = t[:, cols[0]].astype(np.int64)
        for c in cols[1:]:
            k = k * n + t[:, c]
        for c in cols[1:]:
            for a in range(3):
                k = k * 5 + (s[:, c, a] - s[:, cols[0], a] + 2)
        return k

    epairs = list(itertools.combinations(range(4), 2))
    ftrip = list(itertools.combinations(range(4), 3))
    ek = np.stack([key(p) for p in epairs], 1)
    fk = np.stack([key(f) for f in ftrip], 1)
    eu, e_of_t = np.unique(ek, return_inverse=True)
    fu, ffirst, f_of_t = np.unique(fk, return_index=True, return_inverse=True)
    e_of_t = e_of_t.reshape(ek.shape)
    f_of_t = f_of_t.reshape(fk.shape)
    nt, ne, nf = len(t), len(eu), len(fu)
    assert nf == 2 * nt and n - ne + nf - nt == 0, "the cut does not close up"

    # a ring's voxels: how each contact lies to each of its three edges
    ft, fc = ffirst // 4, ffirst % 4
    rows, cols, vals = [], [], []
    for c, (i, j, k) in enumerate(ftrip):
        sel = np.nonzero(fc == c)[0]
        tt = ft[sel]
        for (a, b), sign in (((j, k), 1), ((i, k), -1), ((i, j), 1)):
            rows.append(e_of_t[tt, epairs.index((a, b))])
            cols.append(sel)
            vals.append(np.full(len(sel), sign))
    ring = sp.csr_matrix((np.concatenate(vals).astype(float),
                          (np.concatenate(rows), np.concatenate(cols))), shape=(ne, nf))
    # a voxel's four faces: (bcd) - (acd) + (abd) - (abc)
    fsign = {(1, 2, 3): 1, (0, 2, 3): -1, (0, 1, 3): 1, (0, 1, 2): -1}
    rows = f_of_t.ravel()
    cols = np.repeat(np.arange(nt), 4)
    vals = np.tile([fsign[f] for f in ftrip], nt)
    port = sp.csr_matrix((vals.astype(float), (rows, cols)), shape=(nf, nt))
    port = port @ sp.diags(np.sign(np.linalg.det(x[:, 1:] - x[:, :1])))   # out of the voxel is plus
    assert abs(ring @ port).sum() == 0 and abs(port.sum(1)).max() == 0

    # which corners an edge joins, and the way from one to the other
    efirst = np.unique(ek, return_index=True)[1]
    et, ec = efirst // 6, efirst % 6
    ia = np.array([epairs[c][0] for c in ec])
    ib = np.array([epairs[c][1] for c in ec])
    e_ends = np.stack([t[et, ia], t[et, ib]], 1)
    e_vec = x[et, ib] - x[et, ia]
    end = sp.csr_matrix((np.concatenate([-np.ones(ne), np.ones(ne)]),
                         (np.tile(np.arange(ne), 2), np.concatenate([e_ends[:, 0], e_ends[:, 1]]))),
                        shape=(ne, n))
    net = dict(n=n, side=side, t=t, x=x, e_of_t=e_of_t, f_of_t=f_of_t, nt=nt, ne=ne, nf=nf,
               ring=ring, port=port, e_ends=e_ends, e_vec=e_vec, end=end,
               epairs=epairs, ftrip=ftrip)
    sizes(net)
    return net


def sizes(net):
    """Lengths, areas, volumes, and the lengths and areas of the dual cells."""
    x, epairs, ftrip = net["x"], net["epairs"], net["ftrip"]
    nt = net["nt"]
    a = x[:, 1:] - x[:, :1]
    vol6 = np.linalg.det(a)
    net["vol"] = np.abs(vol6) / 6
    rhs = 0.5 * (a * a).sum(2)
    cen = np.linalg.solve(a, rhs[..., None])[..., 0] + x[:, 0]      # middle of the ball round a voxel
    net["cen"] = cen
    net["len"] = np.linalg.norm(net["e_vec"], axis=1)
    area = np.zeros(net["nf"])
    dual_len = np.zeros(net["nf"])
    dual_area = np.zeros(net["ne"])
    for c, f in enumerate(ftrip):
        far = ({0, 1, 2, 3} - set(f)).pop()
        p = x[:, list(f)]
        u, v = p[:, 1] - p[:, 0], p[:, 2] - p[:, 0]
        nrm = np.cross(u, v)
        two = np.linalg.norm(nrm, axis=1)
        nrm /= two[:, None]
        area[net["f_of_t"][:, c]] = two / 2
        side = np.sign(((x[:, far] - p[:, 0]) * nrm).sum(1))
        h = ((cen - p[:, 0]) * nrm).sum(1) * side                    # height of cen over the face
        np.add.at(dual_len, net["f_of_t"][:, c], h)
        foot = cen - (((cen - p[:, 0]) * nrm).sum(1))[:, None] * nrm  # middle of the face's circle
        for i, j in itertools.combinations(range(3), 2):
            k = 3 - i - j
            pi, pj, pk = p[:, i], p[:, j], p[:, k]
            mid = (pi + pj) / 2
            e = pj - pi
            e = e / np.linalg.norm(e, axis=1)[:, None]
            inw = pk - pi
            inw = inw - (inw * e).sum(1)[:, None] * e
            inw /= np.linalg.norm(inw, axis=1)[:, None]
            d = ((foot - mid) * inw).sum(1)
            col = epairs.index((f[i], f[j]))
            np.add.at(dual_area, net["e_of_t"][:, col], 0.5 * d * h)
    net["area"], net["dual_len"], net["dual_area"] = area, dual_len, dual_area
    v = net["side"] ** 3
    assert abs(net["vol"].sum() / v - 1) < 1e-9
    assert abs((area * dual_len).sum() / (3 * v) - 1) < 1e-9
    assert abs((net["len"] * dual_area).sum() / (3 * v) - 1) < 1e-9
    assert nt == len(cen)


# ---------------------------------------------------------------- waves

def stores(net, true):
    """Stores of contacts and of rings: true to their place, or all alike."""
    if true:
        return net["area"] / net["dual_len"], net["dual_area"] / net["len"]
    return np.ones(net["nf"]), np.ones(net["ne"])


def light(net, true):
    """Returns K, M and the even stores of the box for the electric and the magnetic part, as
    3 x 3 matrices."""
    cap, coil = stores(net, true)
    K = net["ring"].T @ sp.diags(1 / coil) @ net["ring"]
    v = net["side"] ** 3
    drive = np.zeros((net["nf"], 3))
    x, cen = net["x"], net["cen"]
    sgn = net["port"].tocsc()
    for c, f in enumerate(net["ftrip"]):
        p = x[:, list(f)]
        nrm = np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0])
        nrm /= np.linalg.norm(nrm, axis=1)[:, None]
        foot = ((p[:, 0] - cen) * nrm).sum(1)[:, None] * nrm          # from cen to the face
        fc = net["f_of_t"][:, c]
        s = np.asarray(sgn[fc, np.arange(net["nt"])]).ravel()
        np.add.at(drive, fc, s[:, None] * foot)
    eps = even_part(net["port"].T.tocsr(), cap, drive) / v
    mu = even_part(net["end"].T.tocsr(), coil, net["e_vec"]) / v
    return K, sp.diags(cap), eps, mu


def light_lowest(net, true, guess, want=36):
    """The lowest waves of light, worked with one number on each ring instead of each contact
    (same rates, half the unknowns). The vectors returned are on the contacts."""
    cap, coil = stores(net, true)
    R = net["ring"]
    vals, vecs = lowest(R @ sp.diags(1 / cap) @ R.T, sp.diags(coil), guess, want)
    return vals, (sp.diags(1 / cap) @ (R.T @ vecs)) / np.sqrt(vals)


def lowest(K, M, guess, want=36, extra=8):
    """The `want` lowest rates squared above nought of K a = w^2 M a (sparse), near `guess`,
    the expected value of the first group. Returns values and vectors, in rising order."""
    sigma = 1.5 * guess
    vals, vecs = spla.eigsh(K.tocsc(), k=want + extra, M=M.tocsc(), sigma=sigma, which="LM",
                            tol=1e-10, v0=np.random.default_rng(1).standard_normal(K.shape[0]))
    idx = np.argsort(vals)
    vals, vecs = vals[idx], vecs[:, idx]
    keep = vals > 0.05 * guess
    return vals[keep][:want], vecs[:, keep][:, :want]


def even_part(inc, store, drive):
    """Least energy of a steady even field on a net: sum of store * (drive + inc^T p)^2 over the
    links, p free at the nodes. inc is nodes x links, drive links x 3. Returns the 3 x 3 matrix."""
    S = sp.diags(store)
    L = (inc @ S @ inc.T).tolil()
    L[0, :] = 0
    L[:, 0] = 0
    L[0, 0] = 1
    rhs = -(inc @ (S @ drive))
    rhs[0] = 0
    p = spla.spsolve(L.tocsc(), rhs)
    f = drive + inc.T @ p
    return f.T @ (S @ f)
