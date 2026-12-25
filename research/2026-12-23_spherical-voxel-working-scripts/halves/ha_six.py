"""Q810, second part: where the other waves at the electron's level sit on six ports with the hand kept, for the choice alike for plus and minus and for others."""
import json, itertools
import numpy as np
from ha_lib import *

n6 = ports(6)
op = opposite(n6)
Inv = np.zeros((12, 12), complex)
for j in range(6):
    Inv[2 * op[j]:2 * op[j] + 2, 2 * j:2 * j + 2] = s0
Ev, Od = (np.eye(12) + Inv) / 2, (np.eye(12) - Inv) / 2
C6, H6 = common(6), half(n6)
Pc, Ph = C6 @ C6.conj().T, H6 @ H6.conj().T
P3g, P3u = Ev - Pc, Od - Ph
def basis_hand(h):
    M = np.zeros((12, 6), complex)
    for j in range(6):
        M[2 * j:2 * j + 2, j] = np.linalg.eigh(nsig(n6[j]))[1][:, 1 if h > 0 else 0]
    return M
def blocks(d3, h):
    B = basis_hand(h)
    S = (Pc - Ph) + np.exp(1j * d3) * (P3g - P3u)
    return B.conj().T @ S @ Inv @ B                                # U(k) = A diag(exp(-i k n_j)) in the basis of one hand
def U(K, A):
    return A[None] * np.exp(-1j * (K @ n6.T))[:, None, :]
def lev(K, A):
    return np.sort(-np.angle(np.linalg.eigvals(U(K, A))), axis=1)

out = {}
A = blocks(np.pi, 1)
# lines along the edges of the zone
t = np.linspace(-np.pi, np.pi, 201)
edge = np.array([[np.pi, np.pi, x] for x in t])
le = lev(edge, A)
out['edge_two_levels_at_zero_everywhere'] = float(np.sort(abs(le), axis=1)[:, 1].max())
out['levels_at_corner'] = [float(x) for x in lev(np.array([[np.pi, np.pi, np.pi]]), A)[0]]
# is there anything else at that level? distance to the nearest edge line or to nought, for the low points of a fine grid
N = 40
g = np.linspace(-np.pi, np.pi, N, endpoint=False) + np.pi / N * 0.61
K = np.array(list(itertools.product(g, g, g)))
v = np.min(abs(lev(K, A)), axis=1)
def dist_known(K):
    d0 = np.linalg.norm(K, axis=1)
    m = np.pi - abs(K)
    e = np.min(np.stack([np.hypot(m[:, 0], m[:, 1]), np.hypot(m[:, 0], m[:, 2]), np.hypot(m[:, 1], m[:, 2])]), axis=0)
    return np.minimum(d0, e)
dk = dist_known(K)
rng = np.random.default_rng(0)
P = K[np.argsort(v + (dk < 0.5) * 9)[:400]]; val = np.min(abs(lev(P, A)), axis=1); step = 0.15
while step > 1e-7:
    for _ in range(3):
        Q = P + rng.normal(size=P.shape) * step
        Q = (Q + np.pi) % (2 * np.pi) - np.pi
        q = np.min(abs(lev(Q, A)), axis=1) + (dist_known(Q) < 0.45) * 9
        up = q < val
        P[up] = Q[up]; val[up] = q[up]
    step *= 0.8
out['nearest_elsewhere'] = float(val.min())
# handed count: flux of the states with levels in (0, pi) through the surface of a cube round nought
def flux_cube(L, A, m=24):
    tot = 0
    s = np.linspace(-L, L, m + 1)
    for ax in range(3):
        for sg in (1, -1):
            X, Y = np.meshgrid(s, s, indexing='ij')
            K = np.zeros((m + 1, m + 1, 3))
            K[..., ax] = sg * L
            K[..., (ax + 1) % 3] = X; K[..., (ax + 2) % 3] = Y
            w, vec = np.linalg.eig(U(K.reshape(-1, 3), A))
            fr = []
            for i in range(len(w)):
                sel = -np.angle(w[i]) > 0
                fr.append(np.linalg.qr(vec[i][:, sel])[0])
            if len({f.shape[1] for f in fr}) != 1:
                return None
            fr = np.array(fr).reshape(m + 1, m + 1, 6, -1)
            for i in range(m):
                for j in range(m):
                    a, b, c, d = fr[i, j], fr[i + 1, j], fr[i + 1, j + 1], fr[i, j + 1]
                    x = 1
                    for p, q in ((a, b), (b, c), (c, d), (d, a)):
                        x = x * np.linalg.det(p.conj().T @ q)
                    tot += sg * np.angle(x)
    return float(tot / (2 * np.pi))
out['handed_count_inside_cube'] = {f'{h}:{L}': flux_cube(L, blocks(np.pi, h)) for h in (1, -1) for L in (0.1, 1.0, 2.0, 2.6)}
# other choices: how much of the zone has a different number of levels above nought than next to the electron's point
oth = {}
for d3 in (0.3, 0.8, np.pi / 2, 2.2, 2.8):
    A = blocks(d3, 1)
    l = lev(K, A)
    # count of levels between nought and the middle of the gap is not defined on a circle; use: does a level cross nought? sign changes between neighbours
    near = np.min(abs(l), axis=1).reshape(N, N, N)
    # smallest |level| after refinement from the 300 lowest places that are far from nought
    dn = np.linalg.norm(K, axis=1)
    P = K[np.argsort(near.reshape(-1) + (dn < 0.8) * 9)[:300]]; val = np.min(abs(lev(P, A)), axis=1); step = 0.1
    while step > 1e-9:
        for _ in range(3):
            Q = (P + rng.normal(size=P.shape) * step + np.pi) % (2 * np.pi) - np.pi
            q = np.min(abs(lev(Q, A)), axis=1) + (np.linalg.norm(Q, axis=1) < 0.6) * 9
            up = q < val
            P[up] = Q[up]; val[up] = q[up]
        step *= 0.8
    far = P[val < 1e-6]
    oth[f'{d3:.3f}'] = dict(nearest_far_from_nought=float(val.min()), places_found_at_level=int(len(far)),
                            share_of_zone_within_0p05=float(np.mean((near.reshape(-1) < 0.05) & (dn > 0.8))))
out['other_choices'] = oth
json.dump(out, open('out/six.json', 'w'), indent=1, default=float)
print(json.dumps(out, indent=1, default=float))
