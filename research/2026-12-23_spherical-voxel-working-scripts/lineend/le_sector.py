"""One wave with both halves, each a pair under the weak label, round a bias that is twisted the same way in every direction.

Only the waves whose turning (own spin, way round, weak pair) adds up to nought are followed: they have no barrier at the middle.
Left half: a + i sigma.r b, right half: c + i sigma.r d. S and P are the bias's straight and twisted part over its level, f the weak
force's own field (nought: none, one: it undoes the twist far out), s and k the sine and cosine of the twist far out. Free rate and own length are one.

    w a = -(b' + 2 (1 - f s^2) b/r) - 2 f s k a/r + S c + P d
    w b =   a' + 2 f s^2 a/r       + 2 f s k b/r + S d - P c
    w c =   d' + 2 d/r + S a - P b
    w d = - c' + S b + P a

First way: solutions from the middle and from far out have to meet, done for many shapes or beats at once. Second way: levels of the same
equations on a grid (grid_levels).
"""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh


def rates(r, y, w, S, P, g1=0.0, g2=0.0):
    """dy/dr for y = (a, b, c, d); g1 = f s^2, g2 = f s k."""
    a, b, c, d = y[0], y[1], y[2], y[3]
    return np.stack((w * b - S * d + P * c - 2 * (g1 * a + g2 * b) / r,
                     -2 * (1 - g1) * b / r - w * a - 2 * g2 * a / r + S * c + P * d,
                     -w * d + S * b + P * a,
                     -2 * d / r + w * c - S * a + P * b))


def square_up(y):
    """Keep the two solutions apart and of size one. The plane they span and its sense of turn stay as they are."""
    one = y[..., 0] / np.sqrt((y[..., 0] ** 2).sum(axis=0))
    two = y[..., 1] - one * (one * y[..., 1]).sum(axis=0)
    return np.stack((one, two / np.sqrt((two ** 2).sum(axis=0))), axis=-1)


def march(r_from, r_to, y, w, shape, steps):
    """Fourth-order steps, even in ln r."""
    x = np.linspace(np.log(r_from), np.log(r_to), steps + 1)
    wide = lambda v: v[..., None] if np.ndim(v) else v          # one entry per shape, the same for both solutions
    h = wide(x[1] - x[0])

    def slope(xx, yy):
        r = np.exp(xx)
        return wide(r) * rates(wide(r), yy, w, *shape(r))
    for k in range(steps):
        k1 = slope(x[k], y)
        half = 0.5 * (x[k] + x[k + 1])
        k2 = slope(half, y + h / 2 * k1)
        k3 = slope(half, y + h / 2 * k2)
        k4 = slope(x[k + 1], y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if k % 20 == 19 or k == steps - 1:
            y = square_up(y)
    return y


def outer_straight(w, r, turn=0.0):
    """Two waves that die off far out where the bias is straight (or straight up to the weak force's own turn)."""
    q = np.sqrt(1 - w * w)
    k0, k1 = 1.0, 1 + 1 / (q * r)
    pairs = []
    for c0, d0 in ((1.0, 0.0), (0.0, 1.0)):
        a, b, c, d = (w * c0 + q * d0) * k0, (w * d0 - q * c0) * k1, c0 * k0 * np.ones_like(w), d0 * k1 * np.ones_like(w)
        cs, sn = np.cos(turn), np.sin(turn)
        pairs.append(np.stack((a * cs + b * sn, b * cs - a * sn, c, d)))
    return np.stack(pairs, axis=-1)                  # (4, ..., 2)


def outer_twisted(w):
    """The same where the bias is fully twisted (S = 0, P = 1)."""
    q = np.sqrt(1 - w * w)
    one, nil = np.ones_like(w), np.zeros_like(w)
    return np.stack((np.stack((-q, -w, one, nil)), np.stack((w, -q, nil, one))), axis=-1)


def inner(shape_like):
    base = np.zeros((4,) + shape_like + (2,))
    base[0, ..., 0] = 1
    base[2, ..., 1] = 1
    return base


def meet(w, shape, outer, r_in, r_mid, r_out, steps=1500):
    """Determinant of the four solutions at r_mid. It changes sign where a wave is trapped."""
    w = np.asarray(w, float)
    ww = w[..., None]
    lifted = lambda r: tuple(np.asarray(v)[..., None] if np.ndim(v) else v for v in shape(r))
    y1 = march(r_in, r_mid, inner(w.shape), ww, lifted, steps)
    y2 = march(r_out, r_mid, outer, ww, lifted, steps)
    return np.linalg.det(np.moveaxis(np.concatenate((y1, y2), axis=-1), 0, -2))


def bisect(fun, lo, hi, rounds=40):
    lo, hi = np.array(lo, float), np.array(hi, float)
    f_lo = np.sign(fun(lo))
    for _ in range(rounds):
        mid = 0.5 * (lo + hi)
        same = np.sign(fun(mid)) == f_lo
        lo, hi = np.where(same, mid, lo), np.where(same, hi, mid)
    return 0.5 * (lo + hi)


def grid_levels(shape, box, n, count=4, near=0.0):
    """Levels nearest to `near`: a and c on half points, b and d on whole points, so that no spurious levels appear."""
    h = box / n
    rh, ri = (np.arange(n) + 0.5) * h, np.arange(1, n) * h
    S_h, P_h, *g_h = shape(rh)
    S_i, P_i, *g_i = shape(ri)
    g1 = np.broadcast_to(g_i[0] if g_i else 0.0, ri.shape)
    g2h = np.broadcast_to(g_h[1] if g_h else 0.0, rh.shape)
    g2i = np.broadcast_to(g_i[1] if g_i else 0.0, ri.shape)
    S_h, P_i, S_i = (np.broadcast_to(np.asarray(v, float), t.shape) for v, t in ((S_h, rh), (P_i, ri), (S_i, ri)))
    A, C, B, D = 0, n, 2 * n, 3 * n - 1
    rows, cols, vals = [], [], []

    def put(i, j, v):
        rows.extend((i, j)); cols.extend((j, i)); vals.extend((v, v))
    j = np.arange(n - 1)
    # b:  a' + 2 g1 a / r  ->  in parts times r:  A' - (1 - 2 g1) A / r ;  d: -(C' - C / r)
    for side, sgn in ((0, -1), (1, 1)):
        put(B + j, A + j + side, sgn / h - (1 - 2 * g1) / (2 * ri) - 0 * P_i)
        put(B + j, C + j + side, -P_i / 2)
        put(D + j, C + j + side, -(sgn / h - 1 / (2 * ri)))
        put(D + j, A + j + side, P_i / 2)
    put(A + np.arange(n), C + np.arange(n), S_h)
    put(B + j, D + j, S_i)
    rows += [A + np.arange(n), B + j]; cols += [A + np.arange(n), B + j]; vals += [-2 * g2h / rh, 2 * g2i / ri]
    size = 4 * n - 2
    H = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(size, size)).tocsc()
    level, vec = eigsh(H, k=count, sigma=near + 1e-7, which="LM", v0=np.ones(size))
    where = np.concatenate((rh, rh, ri, ri))
    # Corrected 2026-12-25 after an independent check: levels that coincide are told apart by where they sit. Before, a wave at the box's edge
    # with the same level mixed in, and the share of the left half changed from run to run.
    order = np.argsort(level)
    level, vec = level[order], vec[:, order]
    for group in np.split(np.arange(count), np.flatnonzero(np.diff(level) > 1e-8) + 1):
        part = np.linalg.qr(vec[:, group])[0]
        vec[:, group] = part @ np.linalg.eigh(part.T @ (part * (where < box / 2)[:, None]))[1]
    middle = (vec ** 2 * (where < box / 2)[:, None]).sum(axis=0)
    left = (vec[:n] ** 2).sum(axis=0) + (vec[2 * n:3 * n - 1] ** 2).sum(axis=0)
    return level, middle, left
