"""Gravity's strength from a foam's walls and from light's noise on it: what the gs_ scripts share (lines Q2655 to Q2673).

A closed, evenly bent space is the surface of a ball of radius 1 in four dimensions, cut into n rooms; bending over one voxel is x = R s^2 = 6 (2 pi^2/n)^(2/3).
If a voxel holds kappa beats less for each x = 1, gravity's law gives s = sqrt(16 pi kappa) Planck lengths. Lengths in s, energies in beats hbar c/s.

even(space, p, k)     the corners p moved k times, each to the middle of its room (in the bent space that middle is exact: the sum of a room's walls, each as a
                      vector as long as its area, points away from it)
weigh(space, p)       one foam's numbers a voxel, in the order of NAMES
exact(n)              the corners of the closed foams whose voxels are all alike: 5, 8, 10, 48 and 120
fit(x, y, e)          y = y0 + k x + q x^2, with weights
planck(kappa)         the size in Planck lengths

Nets that stand still; nothing is stepped in time."""
import itertools
import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
HERE = os.path.dirname(os.path.abspath(__file__))
for _d in ("bending", "walllaw"):
    sys.path.insert(0, os.path.join(HERE, "..", _d))
import bd_lib as bd                                                           # noqa: E402
import bd_bend as bb                                                          # noqa: E402
import numpy as np                                                            # noqa: E402
import wl_lib as wl                                                           # noqa: E402

OUT = os.path.join(HERE, "out")
hd = wl.hd
G, C, HBAR = 6.67430e-11, 299792458.0, 1.054571817e-34
LP = (HBAR * G / C ** 3) ** 0.5                                               # m, Planck's length
A1 = wl.KEL["A"]                                                              # walls a voxel on Kelvin's foam, s^2
N = wl.KEL["F"].lightw(hd.grid(10, wl.KEL["F"].L), tol=1e-10) / 2             # light's noise there with whole lines, beats a voxel
FINER = 4 * np.pi / 50                                                        # color's and the weak force's charge squared over hbar c, about, at such sizes
NAMES = ("corners", "walls", "walls x span", "walls x span^2", "noise, springs", "noise, whole lines", "noise, whole lines, charge 1/50",
         "plain wave", "plain wave, mean of 1/rate", "spread of rooms", "slide of a film")


def planck(kappa):
    return np.sqrt(16 * np.pi * np.maximum(kappa, 0))


def even(space, p, k):
    n = len(p)
    for _ in range(k):
        if space == "bent":
            f = bd.Bent(p)
            a, b = f.ends.T
            u = p[a] - p[b]
            u *= (f.area / np.linalg.norm(u, axis=1))[:, None]
            q = np.zeros_like(p)
            np.add.at(q, a, u)
            np.add.at(q, b, -u)
            p = q / np.linalg.norm(q, axis=1)[:, None]
        else:
            L = n ** (1 / 3)
            raw = bd.mv.settle(p, L)
            A, m, _ = bd.mv.walls(raw)                                        # m: a wall's middle, seen from its first voxel
            a, b = raw["e_ends"].T
            v = np.linalg.norm(A, axis=1) * raw["len"] / 6                    # the pyramid between a voxel and the wall
            q, V = np.zeros((n, 3)), np.zeros(n)
            np.add.at(q, a, 0.75 * v[:, None] * m)
            np.add.at(q, b, 0.75 * v[:, None] * (m - raw["e_vec"]))
            np.add.at(V, a, v)
            np.add.at(V, b, v)
            assert abs(V.sum() - n) < 1e-6 * n
            p = (p + q / V[:, None]) % L
    return p


# five points for a cubic polynomial over a block of four corners (weights add up to one)
_Q = np.array([[.25] * 4] + [[.5 if i == j else 1 / 6 for j in range(4)] for i in range(4)])
_WQ = np.array([-.8] + [.45] * 4)


def rooms_bent(p, f):
    """each voxel's room: blocks from its corner over every piece of every wall. A block with the unit vectors v0..v3 for corners, points x = sum l_a v_a,
    holds |det v| times the mean of 1/|x|^4 over the simplex, over 6"""
    n = len(p)
    hull = bd.ConvexHull(p)
    t, cen = np.sort(hull.simplices, 1), hull.equations[:, :4]
    V = np.zeros(n)
    tri = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
    key = np.concatenate([t[:, q[0]].astype(np.int64) * n * n + t[:, q[1]] * n + t[:, q[2]] for q in tri])
    own = np.tile(np.arange(len(t)), 4)
    o = np.argsort(key, kind="stable")
    k = key[o][0::2]
    c1, c2 = cen[own[o][0::2]], cen[own[o][1::2]]
    face = np.stack([k // (n * n), k // n % n, k % n], 1)
    code = f.ends[:, 0].astype(np.int64) * n + f.ends[:, 1]
    M = np.zeros((f.ne, 4))
    es = [np.searchsorted(code, face[:, i] * n + face[:, j]) for i, j in ((0, 1), (1, 2), (0, 2))]
    for e in es:
        np.add.at(M, e, c1 + c2)
    M /= np.linalg.norm(M, axis=1)[:, None]
    for e in es:
        for side in (0, 1):
            i = f.ends[e, side]
            v = np.stack([p[i], M[e], c1, c2], 1)
            r2 = ((np.einsum("qa,fax->fqx", _Q, v)) ** 2).sum(2)
            np.add.at(V, i, abs(np.linalg.det(v)) / 6 * (_WQ / r2 ** 2).sum(1))
    return V / (2 * np.pi ** 2) * n


def plain(f, V):
    """rates of a wave with one number for each voxel: the store is its room, the tie area over gap"""
    n = f.n
    a, b = f.ends.T
    W = np.zeros((n, n))
    q = f.C / np.sqrt(V[a] * V[b])
    np.add.at(W, (a, b), -q)
    np.add.at(W, (b, a), -q)
    np.add.at(W, (a, a), f.C / V[a])
    np.add.at(W, (b, b), f.C / V[b])
    w2 = np.linalg.eigvalsh(W)
    assert abs(w2[0]) < 1e-8 * w2[-1] < w2[1] * 1e6
    return np.sqrt(w2[1:])


def around(raw):
    """for each wall the integral over it of the square of the way from the point halfway between its two voxels (flat space)"""
    A, m, _ = bd.mv.walls(raw)
    x, cen, e_of = raw["x"], raw["cen"], raw["e_of_t"]
    ends, vec = raw["e_ends"], raw["e_vec"]
    I = np.zeros(raw["ne"])
    for col, (i, j) in enumerate(raw["epairs"]):                              # pieces: halfway point, middle of a seam's triangle, corner; each counted with its sign
        k, l = sorted({0, 1, 2, 3} - {i, j})
        e = e_of[:, col]
        pi, pj = x[:, i], x[:, j]
        nrm = (pj - pi) / np.linalg.norm(pj - pi, axis=1)[:, None]
        half = (pi + pj) / 2
        for q, other in ((k, l), (l, k)):
            u, w = pj - pi, x[:, q] - pi
            nf = np.cross(u, w)
            nf /= np.linalg.norm(nf, axis=1)[:, None]
            foot = cen - ((cen - pi) * nf).sum(1)[:, None] * nf
            inw = x[:, q] - half - (((x[:, q] - half) * nrm).sum(1))[:, None] * nrm
            s = np.sign(((foot - half) * inw).sum(1)) * np.sign(((cen - foot) * nf).sum(1)) * np.sign(((x[:, other] - pi) * nf).sum(1))
            b, c = foot - half, cen - half
            area = 0.5 * np.linalg.norm(np.cross(b, c), axis=1) * s
            np.add.at(I, e, area / 6 * ((b * b).sum(1) + (c * c).sum(1) + (b * c).sum(1)))
    return I


def weigh(space, p, light=True):
    f = bd.FOAM[space](p)
    n = f.n
    r = [f.nt / n, f.area.sum() / n, (f.area * f.gap).sum() / n, (f.area * f.gap ** 2).sum() / n]
    if light:
        w = bd.rates(f)
        ring = np.asarray(abs(f.ring).T @ f.K).ravel()
        e = bd.noise(w)
        r += [e / n, (e + bb.alone(f.C, ring).sum()) / n]
        keep, bd.E2 = bd.E2, FINER
        r += [(e + bb.alone(f.C, ring).sum()) / n]
        bd.E2 = keep
    else:
        r += [np.nan] * 3
    if space == "bent":
        V = rooms_bent(p, f)
    else:
        a, b = f.ends.T
        V = (np.bincount(a, f.area * f.gap, n) + np.bincount(b, f.area * f.gap, n)) / 6
    w = plain(f, V)
    r += [0.5 * w.sum() / n, (1 / w).sum() / n, V.std()]
    # a film whose walls are carried along: 0.2 (pull for each area) x this, in units in which gravity's two terms are alike
    r += [around(f.raw).sum() / n if space == "flat" else np.nan]
    return r


def exact(n):
    """corners of the closed foams whose voxels are all alike"""
    g = (1 + 5 ** .5) / 2
    signs = lambda k: np.array(list(itertools.product((1, -1), repeat=k)), float)
    axes = np.vstack([np.eye(4), -np.eye(4)])
    if n == 8:
        return axes
    if n in (5, 10):
        q = np.vstack([np.eye(4), np.full(4, (1 - 5 ** .5) / 4)])             # five corners, each as far from all others
        q = q - q.mean(0)
        q /= np.linalg.norm(q, axis=1)[:, None]
        return q if n == 5 else np.vstack([q, -q])
    t24 = np.vstack([axes, signs(4) / 2])
    if n == 24:
        return t24
    if n == 48:
        two = [s[0] * np.eye(4)[i] + s[1] * np.eye(4)[j] for i, j in itertools.combinations(range(4), 2) for s in signs(2)]
        return np.vstack([t24, np.array(two) / 2 ** .5])
    if n == 120:
        out = [t24]
        even_ = [q for q in itertools.permutations(range(4)) if np.linalg.det(np.eye(4)[list(q)]) > 0]
        for s in signs(3):
            v = np.array([s[0] * g, s[1], s[2] / g, 0]) / 2
            out.append(np.array([v[list(q)] for q in even_]))
        return np.vstack(out)
    raise ValueError(n)


def fit(x, y, e, power=2):
    return bb.slope(x, y, e, power)


class Say:
    def __init__(s, name): s.name, s.l = name, []
    def __call__(s, *t):
        line = " ".join(str(q) for q in t)
        s.l.append(line)
        print(line, flush=True)
    def keep(s):
        with open(os.path.join(OUT, s.name), "w") as h:
            h.write("\n".join(s.l) + "\n")
