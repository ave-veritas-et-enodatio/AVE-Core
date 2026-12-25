"""Q811 and Q812: how many electrons on four ports; the speeds of the halves and of a light-like wave."""
import json, itertools
import numpy as np
from ha_lib import *

out = {}
n4 = ports(4)
# ------------------------------------------------- Q811
# both kinds of voxel answer alike: U^2 on one kind is W = D* S D S, levels come in pairs (x, x + pi); the nearest to 0 (or pi) is |angle(W)|/2
def near(K, S):
    ph = np.repeat(np.exp(-1j * (K @ n4.T)), 2, axis=1)            # (m, 8)
    W = (ph.conj()[:, :, None] * S[None]) @ (ph[:, :, None] * S[None])
    return np.min(abs(np.angle(np.linalg.eigvals(W))), axis=1) / 2
T = np.array([n4[0] - n4[i] for i in (1, 2, 3)])
Bm = 2 * np.pi * np.linalg.inv(T).T                                # rows: steps after which wave numbers repeat
SH = np.array(list(itertools.product((-2, -1, 0, 1, 2), repeat=3))) @ Bm
def shortest(K):
    return np.min(np.linalg.norm(K[:, None, :] + SH[None], axis=2), axis=1)
N = 30
g = (np.arange(N) + 0.31) / N
grid = np.array(list(itertools.product(g, g, g))) @ Bm
grid = grid[shortest(grid) > 0.3]
rng = np.random.default_rng(811)
rows = []
for m in range(1, 10):
    d3 = 0.1 * m
    S = S_two_part(n4, 1, -1, np.exp(1j * np.pi * d3))
    v = near(grid, S)
    P = grid[np.argsort(v)[:200]]; val = np.sort(v)[:200]
    step = 2 * np.pi / N
    while step > 1e-9:                                            # shrinking random search from the 200 lowest places
        for _ in range(4):
            Q = P + rng.normal(size=P.shape) * step
            s = shortest(Q)
            q = np.where(s > 0.3, near(Q, S), 9.0)
            up = q < val
            P[up] = Q[up]; val[up] = q[up]
        step *= 0.8
    i = int(np.argmin(val))
    # lowest place well away from the edge of the cone
    far = shortest(P) > 0.6
    rows.append(dict(delta3_over_pi=round(d3, 1), nearest=float(val[i]), at_kd=float(shortest(P[i:i + 1])[0]),
                     cone_at_0p3=0.1, nearest_beyond_0p6=(float(val[far].min()) if far.any() else None),
                     lowest_on_grid_beyond_0p6=float(v[shortest(grid) > 0.6].min())))
out['Q811'] = rows

# ------------------------------------------------- Q812
def light_like(z):
    """two crosswise parts at each port: 'same crosswise field at every port' answers +1, 'n x a vector' answers -1, the rest +i"""
    n = ports(z)
    P = np.array([np.eye(3) - np.outer(v, v) for v in n])
    cr = np.array([[[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]] for v in n])
    E = np.linalg.qr(np.vstack(list(P)).astype(complex))[0]
    H = np.linalg.qr(np.vstack(list(cr)).astype(complex))[0]
    PT = np.zeros((3 * z, 3 * z), complex)
    for j in range(z):
        PT[3 * j:3 * j + 3, 3 * j:3 * j + 3] = P[j]
    PE, PH = E @ E.conj().T, H @ H.conj().T
    S = PE - PH + 1j * (PT - PE - PH)
    w, u = np.linalg.eigh(PT)
    return n, S, u[:, w > 0.5]
sp_ = {}
dirs = rand_dirs(100, 812)
kd = 1e-3
for z in (4, 6, 8, 12):
    n = ports(z)
    S = S_two_part(n, 1, -1, 1j)
    vs = []
    for kh in dirs:
        l = levels(U_four(kd * kh, n, S) if z == 4 else U_opp(kd * kh, n, S))
        nr = np.sort(l[np.argsort(abs(l))[:4]])
        vs.append((nr[2:].mean() - nr[:2].mean()) / 2 / kd)
    sp_[f'halves_{z}'] = [float(min(vs)), float(max(vs))]
for z in (6, 8, 12):
    n, S, Q = light_like(z)
    op = opposite(n)
    vs = []; still = []
    for kh in dirs:
        M = np.zeros((3 * z, 3 * z), complex)
        for j in range(z):
            M[3 * op[j]:3 * op[j] + 3, 3 * j:3 * j + 3] = np.exp(-1j * kd * (n[j] @ kh)) * np.eye(3)
        U = Q.conj().T @ M @ S @ Q
        l = levels(U)
        nr = np.sort(l[np.argsort(abs(l))[:6]])
        vs += [nr[-1] / kd, nr[-2] / kd, -nr[0] / kd, -nr[1] / kd]
        still.append(float(max(abs(nr[2:4])) / kd))
    sp_[f'light_like_{z}'] = [float(min(vs)), float(max(vs))]
    sp_[f'light_like_{z}_two_that_stand_still'] = max(still)
    sp_[f'light_like_{z}_unitary_error'] = float(np.linalg.norm(U @ U.conj().T - np.eye(U.shape[0])))
# light held back by a store worth half a contact's delay at every voxel
sp_['light_with_half_a_delay_waiting'] = 0.5 / 1.5
# the rule s/(s+1): mean over all directions n of n |n,s><n,s| over the mean of |n,s><n,s|, on a fine set of directions
def spin_ops(s):
    m = np.arange(s, -s - 1, -1)
    Sz = np.diag(m).astype(complex)
    Sp = np.zeros((len(m), len(m)), complex)
    for i in range(len(m) - 1):
        Sp[i, i + 1] = np.sqrt(s * (s + 1) - m[i + 1] * (m[i + 1] + 1))
    return (Sp + Sp.conj().T) / 2, (Sp - Sp.conj().T) / 2j, Sz
rule = {}
x, wx = np.polynomial.legendre.leggauss(12)
for s in (0.5, 1, 1.5, 2):
    Sx, Sy, Sz = spin_ops(s)
    A = np.zeros_like(Sz); Bz = np.zeros_like(Sz)
    for c, w in zip(x, wx):
        for p in 2 * np.pi * np.arange(24) / 24:
            nn = np.array([np.sqrt(1 - c * c) * np.cos(p), np.sqrt(1 - c * c) * np.sin(p), c])
            e, v = np.linalg.eigh(nn[0] * Sx + nn[1] * Sy + nn[2] * Sz)
            pr = np.outer(v[:, -1], v[:, -1].conj())
            A += w * pr; Bz += w * c * pr
    rule[str(s)] = [float(np.real(np.linalg.eigvals(np.linalg.solve(A, Bz))).max()), s / (s + 1)]
out['Q812'] = sp_; out['rule'] = rule
json.dump(out, open('out/speeds.json', 'w'), indent=1, default=float)
print(json.dumps(out, indent=1))
