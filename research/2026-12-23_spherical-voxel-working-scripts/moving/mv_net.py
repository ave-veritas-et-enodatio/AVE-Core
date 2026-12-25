"""Foams whose bubbles are moved by hand, for the mv_ scripts. Every net here stands still; a motion is a row of still nets.

It uses the nets of section 9EE (flowing_net/fn_common.py) and the electron of section 9UB (clear/cl_net.py).

settle(pts, side)     the net of a given set of middles: the raw net of fn_common.py
walls(raw)            each wall of the foam: its two bubbles, its area as a vector out of the first one, its middle (centroid), its gap
names(raw, pts)       the contacts, each named by its two bubbles and by where the second one's image lies
noise(raw)            light's levels on the foam: contacts store by area over gap, lines by length over area
half(net), two(net)   levels of one half on the bare hop; of the two halves on the hop and the second tie
sea(net)              what the filled levels of the electron add up to, with either rule
bend(raw, F)          the same net with all middles moved by one even stretch F of determinant one, neighbors kept

Lengths are in the middles' mean spacing s = 1, levels in hbar c/s."""
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "4")
import numpy as np                                                                                            # noqa: E402
import scipy.linalg as sla                                                                                    # noqa: E402
import scipy.sparse as sp                                                                                     # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ("flowing_net", "clear"):
    sys.path.insert(0, os.path.join(HERE, "..", d))
import cl_net as cl                                                                                           # noqa: E402
import fn_common as fn                                                                                        # noqa: E402

OUT = os.path.join(HERE, "out")


def throw(n, seed):
    return fn.throw(n, 7000000 + 1000 * n + seed)


def settle(pts, side):
    return fn.blocks(pts % side, side)


def on(raw, kind, seed=0):
    return cl.make(raw["n"], seed, kind, net=raw)


def bend(raw, F):
    out = dict(raw)
    out["x"] = raw["x"] @ F.T
    out["e_vec"] = raw["e_vec"] @ F.T
    fn.sizes(out)
    return out


def names(raw, pts):
    """names of the contacts, stable when the middles are moved a little: the image is counted from the unwrapped middles pts"""
    a, b = raw["e_ends"].T
    img = np.rint((raw["e_vec"] - (pts[b] - pts[a])) / raw["side"]).astype(int)
    out = {}
    for k in range(len(a)):
        i, j, m = int(a[k]), int(b[k]), tuple(int(v) for v in img[k])
        if i > j or (i == j and m < (0, 0, 0)):
            i, j, m = j, i, tuple(-v for v in m)
        out[(i, j, m)] = k
    return out


def walls(raw):
    """vector area (out of the first bubble) and centroid of each wall, the centroid seen from the first bubble's middle"""
    x, cen = raw["x"], raw["cen"]
    ne = raw["ne"]
    A = np.zeros((ne, 3))
    M = np.zeros((ne, 3))                                                    # area times (piece's middle - first bubble's middle)
    sides = np.zeros(ne, int)
    first = raw["t"]
    ends = raw["e_ends"]
    for col, (i, j) in enumerate(raw["epairs"]):
        k, m = sorted({0, 1, 2, 3} - {i, j})
        e = raw["e_of_t"][:, col]
        pi, pj = x[:, i], x[:, j]
        swap = first[:, i] != ends[e, 0]
        # a contact between two images of one bubble has equal ends; its order is that of e_vec
        same = first[:, i] == first[:, j]
        swap = np.where(same, ((pj - pi) * raw["e_vec"][e]).sum(1) < 0, swap)
        o = np.where(swap[:, None], pj, pi)
        n = np.where(swap[:, None], pi - pj, pj - pi)
        n = n / np.linalg.norm(n, axis=1)[:, None]
        mid = (pi + pj) / 2
        for q in (k, m):
            pq = x[:, q]
            u, v = pj - pi, pq - pi
            nf = np.cross(u, v)
            nf /= np.linalg.norm(nf, axis=1)[:, None]
            foot = cen - ((cen - pi) * nf).sum(1)[:, None] * nf
            other = x[:, ({k, m} - {q}).pop()]
            # the piece mid, foot, cen; its sign is plus if foot lies toward q and cen lies toward the fourth corner
            inw = pq - mid - (((pq - mid) * n).sum(1))[:, None] * n
            s1 = np.sign(((foot - mid) * inw).sum(1))
            s2 = np.sign(((cen - foot) * nf).sum(1)) * np.sign(((other - pi) * nf).sum(1))
            area = 0.5 * np.linalg.norm(np.cross(foot - mid, cen - mid), axis=1) * s1 * s2
            np.add.at(A, e, area[:, None] * n)
            np.add.at(M, e, area[:, None] * ((mid + foot + cen) / 3 - o))
        np.add.at(sides, e, 1)
    size = np.linalg.norm(A, axis=1)
    return A, M / np.maximum(size, 1e-300)[:, None], sides


def light_parts(raw):
    """store of each contact (area over gap), spring of each line (length over area), and who borders whom"""
    return raw["dual_area"] / raw["len"], raw["dual_len"] / raw["area"], raw["ring"]


def noise(raw, vectors=False):
    """light's levels on the foam, contacts true to their place; the waves of no rate left out"""
    C, K, R = light_parts(raw)
    s = 1 / np.sqrt(C)
    D = (R @ sp.diags(np.ones(R.shape[1])) @ R.T) if R.shape[0] == len(K) else None
    if D is None:                                                            # ring is contacts x lines
        X = (sp.diags(s) @ R @ sp.diags(np.sqrt(K))).toarray()
    else:
        X = (sp.diags(np.sqrt(K)) @ R @ sp.diags(s)).toarray()
    if vectors:
        u, w, vh = sla.svd(X, full_matrices=False)
        return w, u, vh
    w = sla.svdvals(X)
    return w[w > 1e-7]


def half(net):
    return sla.eigvalsh(cl.bare(net).toarray(), driver="evd")


def two(net, r=1.0, s=None):
    """the electron without weight on the hop and the second tie: levels are plus and minus these. The tie's length s is the side of the mean
    room; across a swap that makes or ends a voxel it has to be kept fixed by hand"""
    r = r if s is None else r * s / net["s"]
    return sla.svdvals(cl.bare(net).toarray() + 1j * np.kron(cl.tie(net, r).toarray(), np.eye(2)))


def sea(net, r=0.0):
    return -(np.abs(half(net)).sum() if r == 0 else two(net, r).sum())
