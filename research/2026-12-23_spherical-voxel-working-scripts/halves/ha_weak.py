"""Q814: a steady even field that pushes the two hands opposite ways, laid on by hand; what it costs the filled sea.
Static sum over levels. A net whose voxels answer alike at every frequency has, for each phase f of U(k), the levels (f + 2 pi m)/tau.
The filled sea holds minus one half of the sum of |level|; summed with the standard zeta rule this is
    (pi hbar / tau) * B2(|f| / 2 pi),   B2(x) = x^2 - x + 1/6."""
import json, itertools, sys
import numpy as np
from ha_lib import *

B2 = lambda x: x * x - x + 1 / 6
out = {}
n4, n6 = ports(4), ports(6)

T = np.array([n4[0] - n4[i] for i in (1, 2, 3)])
Bm = 2 * np.pi * np.linalg.inv(T).T
def grid4(N, off=(0.5, 0.5, 0.5)):
    g = [(np.arange(N) + o) / N for o in off]
    return np.array(list(itertools.product(*g))) @ Bm

def expo(j, A, sg, n, mode):
    """2x2 matrix on contact j for a wave that runs along sg*n_j: right hand gets exp(-i A.n d sg), left hand the opposite (mode 'axial'),
    or only the left hand is pushed (mode 'left')"""
    m = sg * n[j]
    P = (s0 + nsig(m)) / 2; Q = s0 - P
    ph = np.exp(-1j * (A @ m))
    if mode == 'axial':
        return ph * P + ph.conj() * Q
    return P + ph * Q

def E4(A, S, K, mode='axial'):
    """energy of the sea per voxel, hbar/tau"""
    m = len(K)
    tot = 0.0
    Dp = np.zeros((8, 8), complex); Dm = np.zeros((8, 8), complex)
    for j in range(4):
        Dp[2 * j:2 * j + 2, 2 * j:2 * j + 2] = expo(j, A, +1, n4, mode)
        Dm[2 * j:2 * j + 2, 2 * j:2 * j + 2] = expo(j, A, -1, n4, mode)
    X, Y = Dp @ S, Dm @ S
    for c in np.array_split(np.arange(m), max(1, m // 20000)):
        ph = np.repeat(np.exp(-1j * (K[c] @ n4.T)), 2, axis=1)
        W = (ph.conj()[:, :, None] * Y[None]) @ (ph[:, :, None] * X[None])
        th = abs(np.angle(np.linalg.eigvals(W)))
        tot += np.sum(0.5 * B2(th / (2 * np.pi)))                   # the two phases th/2 and th/2 + pi together
    return np.pi * tot / m / 2                                      # two voxels to a cell

rows = []
Ns = (16, 24, 32)
for d3 in (0.25, 0.375, 0.5, 0.625, 0.75):
    S = S_two_part(n4, 1, -1, np.exp(1j * np.pi * d3))
    r = dict(delta3_over_pi=d3)
    for N in Ns:
        K = grid4(N)
        e0 = E4(np.zeros(3), S, K)
        for name, dr in (('x', np.array([1.0, 0, 0])), ('111', np.ones(3) / np.sqrt(3))):
            for a in (0.1, 0.2):
                r[f'C_{name}_{a}_{N}'] = float((E4(a * dr, S, K) - e0) / a ** 2)
        if N == Ns[-1]:
            for a in (0.1, 0.2):
                r[f'left_only_{a}_{N}'] = float((E4(a * np.array([1.0, 0, 0]), S, K, 'left') - e0) / a ** 2)
            # check: the same push on both hands is only a shift of the wave number and must cost nothing (up to the grid)
            r['both_hands_check'] = float((E4(np.zeros(3), S, K + 0.2 * np.array([1.0, 0, 0])) - e0) / 0.04)
    rows.append(r)
    print(r, flush=True)
out['four_ports'] = rows

# ---------------------------------------------------------------- six ports with the hand kept
op = opposite(n6)
Inv = np.zeros((12, 12), complex)
for j in range(6):
    Inv[2 * op[j]:2 * op[j] + 2, 2 * j:2 * j + 2] = s0
Ev, Od = (np.eye(12) + Inv) / 2, (np.eye(12) - Inv) / 2
C6, H6 = common(6), half(n6)
Pc, Ph = C6 @ C6.conj().T, H6 @ H6.conj().T
def E6(A, d3, K, flip=0.0):
    S = (np.exp(-1j * flip) * Pc - np.exp(1j * flip) * Ph) + np.exp(1j * d3) * ((Ev - Pc) - (Od - Ph))
    D = np.zeros((12, 12), complex)
    for j in range(6):
        D[2 * j:2 * j + 2, 2 * j:2 * j + 2] = expo(j, A, +1, n6, 'axial')
    M = Inv @ D
    ph = np.repeat(np.exp(-1j * (K @ n6.T)), 2, axis=1)
    # what leaves by port j picks up its phase, arrives at the opposite port, is answered: U = X D S
    U = np.einsum('ab,mb,bc->mac', Inv, ph, D @ S)
    f = abs(np.angle(np.linalg.eigvals(U)))
    return np.pi * np.sum(B2(f / (2 * np.pi))) / len(K)
N = 16
g = 2 * np.pi * (np.arange(N) + 0.5) / N
K6 = np.array(list(itertools.product(g, g, g)))
six = []
for d3 in (0.8, np.pi / 2, np.pi):
    e0 = E6(np.zeros(3), d3, K6)
    a = 2 * np.pi / N                                               # a whole number of grid steps, so the sum is exact
    six.append(dict(delta3=float(d3), cost=[float((E6(a * v, d3, K6) - e0) / a ** 2) for v in (np.array([1.0, 0, 0]), np.array([1.0, 1.0, 0]))],
                    with_flip_0p3=float((E6(a * np.array([1.0, 0, 0]), d3, K6, 0.3) - E6(np.zeros(3), d3, K6, 0.3)) / a ** 2)))
out['six_ports_hand_kept'] = six
print(six)
# ---------------------------------------------------------------- reach
V = 8 / (3 * np.sqrt(3))                                            # room per voxel on the four-port net, d^3
CL = [r['left_only_0.1_32'] for r in rows]
def reach(C, gw=0.326):
    """1/reach^2 = 2 gw^2 C (hbar/tau) d^2 / V with hbar/tau = 3 hbar c/d (contact three times as fast as the electron); in contact lengths"""
    return 1 / np.sqrt(2 * gw ** 2 * C * 3 / V)
out['reach_in_contacts'] = [float(reach(c)) for c in CL]
out['measured_reach_in_contacts_at_5e-28'] = 2.46e-18 / 5e-28
out['cost_that_would_fit'] = float(3 / V * 0 + (1 / (2 * 0.326 ** 2 * 3 / V)) * (5e-28 / 2.46e-18) ** 2)
json.dump(out, open('out/weak.json', 'w'), indent=1, default=float)
print(json.dumps({k: v for k, v in out.items() if k != 'four_ports'}, indent=1))
