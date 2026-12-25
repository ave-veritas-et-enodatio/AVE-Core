"""Light's rest noise on a foam in any repeated cell, and its slope with the bubbles' places.

Used by the other sl_ scripts. Units: the mean spacing d of the bubbles, and one beat, hbar c / d.

shape(pts, cell)     walls, seams and corners of the foam round the points, with their sizes
level(...)           light's rest noise: half a round of every wave, put right for whole lines
                     contact by contact; with slope=True also how it changes with every place
"""
import itertools
import json
from pathlib import Path

import autograd.numpy as anp
import numpy as np
from autograd import grad
from scipy.interpolate import CubicSpline
from scipy.linalg import eigh_tridiagonal
from scipy.spatial import Delaunay

HERE = Path(__file__).resolve().parent
G = 4 * np.pi / 137.036
FACES = [(1, 2, 3, 0), (0, 2, 3, 1), (0, 1, 3, 2), (0, 1, 2, 3)]        # three corners, the one opposite
EDGES = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]


def plain(x):
    return x.tolist() if isinstance(x, (np.ndarray, np.generic)) else float(x)


def save(name, data):
    (HERE / name).write_text(json.dumps(data, indent=1, default=plain) + "\n")


# ---------------------------------------------------------------- one contact with whole lines

def _own(r):
    """Lowest level of n^2 + r (1 - cos theta), less that of the plain spring, sqrt(r/2)."""
    N = int(7 * np.sqrt(0.5 * np.sqrt(r / 2))) + 12
    n = np.arange(-N, N + 1)
    return eigh_tridiagonal(n * n + r, np.full(2 * N, -r / 2), select="i", select_range=(0, 0))[0][0] - np.sqrt(r / 2)


_x = np.linspace(-32, 16, 1201)
_c = CubicSpline(_x, [_own(np.exp(x)) if x > -14 else np.exp(x) - np.exp(x / 2) / np.sqrt(2) for x in _x])


def put_right(ec, k):
    """Exact level less spring level of a contact, and its slopes with ec and with k."""
    r = k / ec
    low = r < 1e-6                                                      # hardly any grip: r - sqrt(r/2)
    x = np.log(np.where(low, 1.0, r))
    q = np.sqrt(r / 2)
    c = np.where(low, r - r * r / 2 - q, _c(x))
    dc = np.where(low, 1 - r - 0.25 / np.maximum(q, 1e-150), _c(x, 1) / np.where(low, 1.0, r))
    return ec * c, c - r * dc, dc


# ---------------------------------------------------------------- the foam

def shape(pts, cell, margin=3.0):
    n = len(pts)
    inv = np.linalg.inv(cell)
    high = 1 / np.linalg.norm(inv, axis=0)
    f = pts @ inv
    home = np.floor(f)
    f = f - home
    m = np.ceil(margin / high).astype(int)
    P, T, S = [], [], []
    for s in itertools.product(*[range(-k, k + 1) for k in m]):
        g = f + np.array(s)
        ok = np.all((g > -margin / high) & (g < 1 + margin / high), axis=1)
        P.append(g[ok])
        T.append(np.nonzero(ok)[0])
        S.append(np.tile(s, (ok.sum(), 1)))
    P, T, S = np.vstack(P), np.concatenate(T), np.vstack(S)
    q = Delaunay(P @ cell).simplices
    q = q[np.any(np.all(S[q] == 0, axis=2), axis=1)]                    # those that touch the home cell
    t, s = T[q], S[q]
    key = ((t * 40 + s[:, :, 0] + 20) * 40 + s[:, :, 1] + 20) * 40 + s[:, :, 2] + 20
    o = np.argsort(key, axis=1)
    t = np.take_along_axis(t, o, 1)
    s = np.take_along_axis(s, o[:, :, None], 1)
    s = s - s[:, :1]
    rows = np.unique(np.concatenate([t, s.reshape(len(t), -1)], 1), axis=0)
    t, s = rows[:, :4], rows[:, 4:].reshape(-1, 4, 3)
    s = s - 0
    hs = home.astype(int)

    def names(cols):
        a = np.concatenate([t[:, c] for c in cols]), np.concatenate([s[:, c] - s[:, c[:1]] for c in cols])
        u, back = np.unique(np.concatenate([a[0], a[1].reshape(len(a[0]), -1)], 1), axis=0, return_inverse=True)
        return u, back.reshape(len(cols), -1).T

    e_names, e_of = names([list(c) for c in EDGES])                     # contacts; (corners, 6)
    r_names, r_of = names([list(c[:3]) for c in FACES])                 # rings; (corners, 4)
    return dict(n=n, t=t, s=s, home=hs, e_names=e_names, r_names=r_names, e_of=e_of, r_of=r_of,
                ne=len(e_names), nr=len(r_names))


def _parts(np_, pts, cell, net):
    """Signed pieces: for each corner and face the length of seam h, for each edge in a face the
    distance e from its middle to the ring's center; the product gives the walls."""
    x = pts[net["t"]] + np.dot(net["s"] - net["home"][net["t"]], cell)
    a = x[:, 1:] - x[:, :1]
    b = np_.sum(a * a, axis=2)
    c1 = np_.cross(a[:, 1], a[:, 2])
    c2 = np_.cross(a[:, 2], a[:, 0])
    c3 = np_.cross(a[:, 0], a[:, 1])
    vol = np_.sum(a[:, 0] * c1, axis=1)
    cc = x[:, 0] + (b[:, 0:1] * c1 + b[:, 1:2] * c2 + b[:, 2:3] * c3) / (2 * vol[:, None])
    H, W, R = [], [], []
    for i, j, k, o in FACES:
        p, q, r = x[:, i], x[:, j], x[:, k]
        u, v = q - p, r - p
        nn = np_.cross(u, v)
        n2 = np_.sum(nn * nn, axis=1)
        size = np_.sqrt(n2)
        fc = p + (np_.sum(v * v, axis=1)[:, None] * np_.cross(nn, u) + np_.sum(u * u, axis=1)[:, None] * np_.cross(v, nn)) / (2 * n2[:, None])
        side = np_.sum(nn * (x[:, o] - p), axis=1)
        side = np.sign(side if np_ is np else np.asarray(getattr(side, "_value", side)))
        h = np_.sum((cc - fc) * nn, axis=1) / size * side
        H.append(h)
        R.append(0.5 * size)
        for (l, m, z) in ((p, q, r), (p, r, q), (q, r, p)):
            w = m - l
            ln = np_.sqrt(np_.sum(w * w, axis=1))
            mid = 0.5 * (l + m)
            up = z - l
            up = up - (np_.sum(up * w, axis=1) / ln**2)[:, None] * w
            up = up / np_.sqrt(np_.sum(up * up, axis=1))[:, None]
            W.append(0.5 * h * np_.sum((fc - mid) * up, axis=1))
    return H, W, R


_PAIR = [[EDGES.index(tuple(sorted(p))) for p in ((i, j), (i, k), (j, k))] for i, j, k, _ in FACES]


def sizes(pts, cell, net):
    H, W, R = _parts(np, pts, cell, net)
    seam, area, tri = np.zeros(net["nr"]), np.zeros(net["ne"]), np.zeros(net["nr"])
    z = 0
    for f in range(4):
        np.add.at(seam, net["r_of"][:, f], H[f])
        tri[net["r_of"][:, f]] = R[f]
        for e in _PAIR[f]:
            np.add.at(area, net["e_of"][:, e], W[z])
            z += 1
    e = net["e_names"]
    hm = net["home"]
    gapv = pts[e[:, 1]] - pts[e[:, 0]] + (e[:, 5:8] - hm[e[:, 1]] + hm[e[:, 0]]) @ cell
    return np.linalg.norm(gapv, axis=1), area, seam, tri


def grid(cell, mesh):
    """Wave vectors, evenly spread and off nought; of each pair q, -q only one."""
    rec = 2 * np.pi * np.linalg.inv(cell).T
    out = {}
    for i in itertools.product(*[range(m) for m in mesh]):
        f = np.array([(2 * a + 1 - m) / (2 * m) if m > 1 else 0.0 for a, m in zip(i, mesh)])
        key, neg = tuple(np.round(f, 9) + 0.0), tuple(np.round(-f, 9) + 0.0)
        if neg in out:
            out[neg][1] += 1
        else:
            out[key] = [f @ rec, 1]
    w = sum(v[1] for v in out.values())
    return [(v[0], v[1] / w) for v in out.values()]


def level(pts, cell, mesh=(1, 1, 1), slope=False, net=None, tiny=1e-13):
    """Light's rest noise in beats. mesh: how many waves in each direction of the cell."""
    if net is None:
        net = shape(pts, cell)
    gap, area, seam, tri = sizes(pts, cell, net)
    area, seam = np.maximum(area, tiny), np.maximum(seam, tiny)
    ec, k = 0.5 * G * gap / area, seam / tri / G
    r = net["r_names"]
    # the three contacts of each ring, with signs and with the box in which each begins
    three = {}
    e = net["e_names"]
    keyof = {tuple(x): i for i, x in enumerate(e)}
    s0, s1, s2 = r[:, 3:6], r[:, 6:9], r[:, 9:12]
    E3 = np.array([[keyof[(x[0], x[1], 0, 0, 0, *(b - a))], keyof[(x[1], x[2], 0, 0, 0, *(c - b))],
                    keyof[(x[0], x[2], 0, 0, 0, *(c - a))]] for x, a, b, c in zip(r[:, :3], s0, s1, s2)])
    B3 = np.stack([s0, s1, s0], 1)
    # the boxes are counted from the wrapped places, which leaves all levels as they are
    grip = np.zeros(net["ne"])
    for j in range(3):
        np.add.at(grip, E3[:, j], k)
    fix, fe, fk = put_right(ec, grip)
    E = fix.sum()
    if slope:
        we, wr = fe.copy(), fk[E3].sum(1)
    col = np.arange(net["nr"])
    for q, w in grid(cell, mesh):
        real = np.allclose(q, 0)
        D = np.zeros((net["ne"], net["nr"]), float if real else complex)
        for j, sg in enumerate((1, 1, -1)):
            ph = 1.0 if real else np.exp(1j * (B3[:, j] @ cell) @ q)
            np.add.at(D, (E3[:, j], col), sg * ph)
        F = np.sqrt(2 * ec)[:, None] * D
        X = F * np.sqrt(k)[None, :]
        M = X @ X.conj().T
        still = net["n"] + (2 if real else 0)                           # charge at each bubble; even turns
        if not slope:
            w2 = np.linalg.eigvalsh(M)[still:]
            E += 0.5 * w * np.sqrt(np.maximum(w2, 0)).sum()
            continue
        w2, u = np.linalg.eigh(M)
        om, u = np.sqrt(np.maximum(w2[still:], 0)), u[:, still:]
        E += 0.5 * w * om.sum()
        we += w * ((abs(u) ** 2) @ om) / (4 * ec)
        ph = F.conj().T @ u
        wr += w * 0.25 * ((abs(ph) ** 2) @ (1 / om))
    if not slope:
        return E
    # slopes with the sizes, then with the places
    A = -we * 0.5 * G * gap / area**2 * (area > 2 * tiny)
    Bg = we * 0.5 * G / area
    Cs = wr / tri / G * (seam > 2 * tiny)
    Dt = -wr * seam / tri**2 / G
    e_, hm = net["e_names"], net["home"]
    r_ = net["r_names"]

    def total(x):
        H, W, _ = _parts(anp, x, cell, net)
        s, z = 0.0, 0
        for f in range(4):
            s = s + anp.sum(H[f] * Cs[net["r_of"][:, f]])
            for ee in _PAIR[f]:
                s = s + anp.sum(W[z] * A[net["e_of"][:, ee]])
                z += 1
        v = x[e_[:, 1]] - x[e_[:, 0]] + np.dot(e_[:, 5:8] - hm[e_[:, 1]] + hm[e_[:, 0]], cell)
        s = s + anp.sum(anp.sqrt(anp.sum(v * v, axis=1)) * Bg)
        p = x[r_[:, 1]] - x[r_[:, 0]] + np.dot(r_[:, 6:9] - r_[:, 3:6] - hm[r_[:, 1]] + hm[r_[:, 0]], cell)
        q_ = x[r_[:, 2]] - x[r_[:, 0]] + np.dot(r_[:, 9:12] - r_[:, 3:6] - hm[r_[:, 2]] + hm[r_[:, 0]], cell)
        c = anp.cross(p, q_)
        return s + anp.sum(0.5 * anp.sqrt(anp.sum(c * c, axis=1)) * Dt)

    return E, grad(total)(pts)


# ---------------------------------------------------------------- foams in good order, cut and slid

def halves(m, n, layers, u=(0.0, 0.0), other=(0.0, 0.0)):
    """Two slabs of a body-centered foam, `layers` square sheets each, turned against each other so
    that m^2 + n^2 voxels of a sheet make the common repeat ((1, 0): not turned). u: how far the
    upper slab is slid over the lower one; other: the same at the second plane, which stays put."""
    a = 2 ** (1 / 3)
    N = m * m + n * n
    L = a * np.sqrt(N)
    cell = np.array([[L, 0, 0], [0, L, 0], [u[0] + other[0], u[1] + other[1], layers * a]], float)
    th = np.arctan2(n, m)
    pts = []
    g = np.stack(np.meshgrid(np.arange(-2 * (m + n) - 2, 2 * (m + n) + 3), np.arange(-2 * (m + n) - 2, 2 * (m + n) + 3),
                             indexing="ij"), -1).reshape(-1, 2)
    for z in range(2 * layers):
        up = z >= layers
        c, s = np.cos(th if up else -th), np.sin(th if up else -th)
        p = a * (g + (0.5 if z % 2 else 0.0)) @ np.array([[c, s], [-s, c]])
        # keep one repeat
        f = p / L
        ok = np.all((f > -1e-9) & (f < 1 - 1e-9), axis=1)
        p = p[ok] + (np.array(u) if up else 0.0)
        assert len(p) == N, (len(p), N)
        pts.append(np.column_stack([p, np.full(N, z * a / 2)]))
    return np.vstack(pts), cell, N
