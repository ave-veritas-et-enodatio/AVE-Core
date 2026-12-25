"""Looked at after Q2013 had failed, with no line on it: does a foam in good order (body-centered)
stay put if light's rest noise is its only spring and light its only inertia?

K, the springs: how the pull on every bubble changes when one is moved (from the mean squares of
lines and phases, which are the slopes of the level). M, light's own inertia, bubble by bubble.
Then the spread of a bubble's place at rest, over the way to its nearest neighbor.

Usage: ho_crystal.py cells          (2 cells^3 bubbles)
"""
import sys
import time

import numpy as np

import ho_common as h

m = int(sys.argv[1])
t0 = time.time()
a = 2 ** (1 / 3)                                                    # one bubble for each unit of room
g = np.stack(np.meshgrid(*[np.arange(m)] * 3, indexing="ij"), -1).reshape(-1, 3)
pts = a * np.vstack([g, g + 0.5]) + 0.137
side = a * m
N = len(pts)
near = np.sqrt(3) / 2 * a
D = 1e-4


def costs(p, like=None):
    net = h.foam(p, side)
    ec, k = h.contact_ring(net)
    if like is not None:                                            # the same order as in the first foam
        ec = ec[[net["contacts"].index(c) for c in like[0]]] if net["contacts"] != like[0] else ec
        k = k[[net["rings"].index(c) for c in like[1]]] if net["rings"] != like[1] else k
    return net, ec, k


def slopes(p, who, like):
    """dEc/dx and dK/dx for every one of the coordinates `who`."""
    A, B = [], []
    for i, c in who:
        q = p.copy()
        q[i, c] += D
        _, e2, k2 = costs(q, like)
        q[i, c] -= 2 * D
        _, e1, k1 = costs(q, like)
        A.append((e2 - e1) / (2 * D))
        B.append((k2 - k1) / (2 * D))
    return np.array(A), np.array(B)


net, ec, k = costs(pts)
like = (net["contacts"], net["rings"])
C = net["ring"].toarray()
everyone = [(i, c) for i in range(N) for c in range(3)]


def pulls(p):
    n1, e1, k1 = costs(p, like)
    order_c = [n1["contacts"].index(c) for c in like[0]] if n1["contacts"] != like[0] else slice(None)
    w, u, _, _ = h.modes(n1)
    w, u = w[3:], u[:, 3:]
    A2 = 2 * h.contact_ring(n1)[0]
    lines = ((u**2) @ w) / 2 / A2                                   # mean square of the lines
    F = n1["ring"].T @ (np.sqrt(A2)[:, None] * u)
    phase = ((F**2) @ (1 / w)) / 2                                  # mean square of the rings' phases
    if n1["rings"] != like[1]:
        phase = phase[[n1["rings"].index(r) for r in like[1]]]
    lines = lines[order_c]
    dE, dK = slopes(p, everyone, like)
    return dE @ lines + 0.5 * dK @ phase


# springs: one bubble moved along x, y, z
h0 = 0.004
rows = []
for c in range(3):
    q = pts.copy()
    q[0, c] += h0
    up = pulls(q)
    q[0, c] -= 2 * h0
    rows.append((up - pulls(q)) / (2 * h0))
print(f"springs done, {time.time() - t0:.0f} s", flush=True)
row = np.array(rows)                                                # 3 x 3N


def spread(first):
    """The whole 3N x 3N table from the rows of one bubble, by the lattice's own shifts and its
    middle points."""
    T = np.zeros((3 * N, 3 * N))
    for i in range(N):
        d = pts[i] - pts[0]
        for j in range(N):
            t = pts[j] - d
            r = t - pts
            r -= side * np.round(r / side)
            hit = np.nonzero((r**2).sum(1) < 1e-9)[0]
            if len(hit) == 0:                                       # from the other kind of place: mirror
                t = 2 * pts[0] - (pts[j] - d)
                r = t - pts
                r -= side * np.round(r / side)
                hit = np.nonzero((r**2).sum(1) < 1e-9)[0]
            T[3 * i:3 * i + 3, 3 * j:3 * j + 3] = first[:, 3 * hit[0]:3 * hit[0] + 3]
    return 0.5 * (T + T.T)


K = spread(row)
w, u, _, _ = h.modes(net)
w, u = w[3:], u[:, 3:]
dE, dK = slopes(pts, everyone, like)
ww = np.sqrt(np.outer(w, w))
F = C.T @ (np.sqrt(2 * ec)[:, None] * u)
den = (w[:, None] + w[None, :]) ** 1.5
X = np.empty((3 * N, len(w) ** 2), np.float32)
for i in range(3 * N):
    A = u.T @ ((dE[i] / ec)[:, None] * u) * ww
    on = abs(dK[i]) > 1e-10
    B = F[on].T @ (dK[i][on][:, None] * F[on]) / ww
    X[i] = ((B - A) / den).ravel()
M = 0.25 * (X @ X.T).astype(float)
print(f"inertia done, {time.time() - t0:.0f} s; one bubble alone: spring {np.trace(K[:3, :3]) / 3:.2f} hbar c / d^3, "
      f"light's own inertia {np.trace(M[:3, :3]) / 3:.3f} hbar / (c d)", flush=True)
print(f"all moved together: spring {abs(K @ np.tile(np.eye(3), (N, 1))).max():.1e}, inertia "
      f"{abs(M @ np.tile(np.eye(3), (N, 1))).max():.1e} (both should be nought)")
P = np.eye(3 * N) - np.kron(np.ones((N, N)) / N, np.eye(3))         # without the common drift
km, V = np.linalg.eigh(P @ M @ P)
good = km > 1e-6 * km[-1]
R = V[:, good] / np.sqrt(km[good])
o2, Q = np.linalg.eigh(R.T @ K @ R)
print(f"slowest and fastest sway of the bubbles: {np.sign(o2[0]) * np.sqrt(abs(o2[0])):.3f}, {np.sqrt(o2[-1]):.2f} beats; "
      f"light's own: {w[0]:.2f} to {w[-1]:.2f}")
if o2[0] > 0:
    Z = R @ Q
    u2 = ((Z**2) @ (1 / (2 * np.sqrt(o2)))).reshape(N, 3).sum(1).mean()
    print(f"{N} bubbles: a bubble strays by {np.sqrt(u2):.3f} of the spacing, {np.sqrt(u2) / near:.3f} of the way to its nearest "
          f"neighbor (solid helium melts at about 0.29)")
one = np.trace(M[:3, :3]) / 3
kk = np.trace(K[:3, :3]) / 3
print(f"   one bubble by itself in the cage of the others: {np.sqrt(3 / (2 * np.sqrt(kk * one))) / near:.3f}; {time.time() - t0:.0f} s")
h.save(f"ho_crystal_{m}.json", dict(N=N, spring=kk, inertia=one, sways=np.sqrt(np.abs(o2)) * np.sign(o2),
                                    stray=float(np.sqrt(u2) / near) if o2[0] > 0 else None))

# second ways for one bubble: the spring from the level itself, light's inertia by the sum of ho_inertia.py
if m == 2:
    def level(p):
        return 0.5 * h.modes(h.foam(p, side))[0].sum()

    def whole(p, v):
        n0 = h.foam(p, side)
        w, u, ec, k = h.modes(n0)
        w, u = w[3:], u[:, 3:]
        (e2, k2), (e1, k1) = (h.contact_ring(h.foam(p + x * v, side)) for x in (D, -D))
        A = (u.T @ (((e2 - e1) / (2 * D) / ec)[:, None] * u)) * np.sqrt(np.outer(w, w))
        F = n0["ring"].T @ (np.sqrt(2 * ec)[:, None] * u)
        B = (F.T @ (((k2 - k1) / (2 * D))[:, None] * F)) / np.sqrt(np.outer(w, w))
        return 0.25 * ((B - A) ** 2 / (w[:, None] + w[None, :]) ** 3).sum()

    v = np.zeros_like(pts)
    v[0] = np.array([0.6, 0.0, 0.8])
    e0, x = level(pts), 0.01
    print(f"second ways: spring {(level(pts + x * v) - 2 * e0 + level(pts - x * v)) / x**2:.2f}, inertia {whole(pts, v):.3f}; "
          f"light's rest noise {e0 / N:.2f} beats a bubble")
