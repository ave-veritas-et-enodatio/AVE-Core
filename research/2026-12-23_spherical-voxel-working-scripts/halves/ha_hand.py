"""Q809 to Q812: which voxel can keep the hand; six ports with the hand kept; one electron on four ports; the speeds."""
import json, itertools
import numpy as np
from scipy.optimize import minimize
from ha_lib import *

out = {}

# ------------------------------------------------- turning groups as pairs (3x3 turn, 2x2 spin turn)
def spin_turn(axis, ang):
    axis = np.asarray(axis, float) / np.linalg.norm(axis)
    return np.cos(ang / 2) * s0 - 1j * np.sin(ang / 2) * nsig(axis)

def rot_of(u):
    return np.array([[0.5 * np.real(np.trace(SIG[a] @ u @ SIG[b] @ u.conj().T)) for b in range(3)] for a in range(3)])

def close_group(gens):
    els = [s0]
    new = [s0]
    while new:
        nxt = []
        for g in gens:
            for h in new:
                x = g @ h
                if not any(np.allclose(x, y) for y in els + nxt):
                    nxt.append(x)
        els += nxt
        new = nxt
    return els

G = {3: close_group([spin_turn([0, 0, 1], 2 * np.pi / 3), spin_turn([1, 0, 0], np.pi)]),
     4: close_group([spin_turn([1, 1, 1], 2 * np.pi / 3), spin_turn([1, 0, 0], np.pi)])}
cube = close_group([spin_turn([1, 1, 1], 2 * np.pi / 3), spin_turn([1, 0, 0], np.pi / 2)])
for z in (6, 8, 12):
    G[z] = cube

def rep(u, n):
    """action of a turn on port-and-spin space"""
    R = rot_of(u)
    z = len(n)
    M = np.zeros((2 * z, 2 * z), complex)
    for j in range(z):
        i = int(np.argmin(np.linalg.norm(n - R @ n[j], axis=1)))
        M[2 * i:2 * i + 2, 2 * j:2 * j + 2] = u
    return M

rows = []
rng = np.random.default_rng(809)
for z in (3, 4, 6, 8, 12):
    n = ports(z)
    Pi = np.zeros((2 * z, 2 * z), complex)
    for j in range(z):
        Pi[2 * j:2 * j + 2, 2 * j:2 * j + 2] = nsig(n[j])
    Pp, Pm = (np.eye(2 * z) + Pi) / 2, (np.eye(2 * z) - Pi) / 2
    reps = [rep(u, n) for u in G[z]]
    # the most general map from "spin toward the voxel" to "spin away" that respects every turn: group average of a random one
    X = rng.normal(size=(2 * z, 2 * z)) + 1j * rng.normal(size=(2 * z, 2 * z))
    A = sum(r @ (Pp @ X @ Pm) @ r.conj().T for r in reps) / len(reps)
    B = sum(r @ (Pm @ X @ Pp) @ r.conj().T for r in reps) / len(reps)
    ra, rb = np.linalg.matrix_rank(A, tol=1e-9), np.linalg.matrix_rank(B, tol=1e-9)
    kept_most = (ra + rb) / (2 * z)
    rows.append(dict(ports=z, group=len(G[z]), all_turns_respected=bool(all(np.allclose(r @ Pi, Pi @ r) for r in reps)),
                     kept_at_most=float(kept_most), turned_at_least=float(1 - kept_most), straight_opposites=opposite(n) is not None))
out['Q809'] = rows
# the matched four-port voxel, and the six-port one, port by port
def turned(S, n, j, h):
    z = len(n)
    v = np.linalg.eigh(-nsig(n[j]))[1][:, 1 if h > 0 else 0]      # incoming runs along -n_j, spin along (h>0) or against its travel
    x = np.zeros(2 * z, complex); x[2 * j:2 * j + 2] = v
    y = (S @ x).reshape(z, 2)
    good = sum(np.linalg.norm((s0 + h * nsig(n[i])) / 2 @ y[i]) ** 2 for i in range(z))
    return float(1 - good)
n4 = ports(4); n6 = ports(6)
ex4 = {str(d3): [turned(S_two_part(n4, 1, -1, np.exp(1j * np.pi * d3)), n4, j, h) for j in range(4) for h in (1, -1)] for d3 in (0.25, 0.5, 0.75)}
out['Q809_matched_four'] = {k: [min(v), max(v)] for k, v in ex4.items()}
op = opposite(n6)
Inv = np.zeros((12, 12), complex)
for j in range(6):
    Inv[2 * op[j]:2 * op[j] + 2, 2 * j:2 * j + 2] = s0
Ev, Od = (np.eye(12) + Inv) / 2, (np.eye(12) - Inv) / 2
C6, H6 = common(6), half(n6)
Pc, Ph = C6 @ C6.conj().T, H6 @ H6.conj().T
P3g, P3u = Ev - Pc, Od - Ph
def S6(d3):
    return (Pc - Ph) + np.exp(1j * d3) * (P3g - P3u)
out['Q809_six_kept'] = max(turned(S6(x), n6, j, h) for x in (0.3, 1.7, np.pi) for j in range(6) for h in (1, -1))
# a plain bounce with the spin kept
out['Q809_bounce'] = [turned(-np.eye(8), n4, j, h) for j in range(4) for h in (1, -1)]

# ------------------------------------------------- Q810: six ports, hand kept
def basis_hand(n, h):
    """2z x z: at port j the outgoing state with spin along (h>0) or against its travel +n_j"""
    z = len(n)
    M = np.zeros((2 * z, z), complex)
    for j in range(z):
        M[2 * j:2 * j + 2, j] = np.linalg.eigh(nsig(n[j]))[1][:, 1 if h > 0 else 0]
    return M
def U6h(k, d3, h):
    """six-port net in one hand: outgoing states as the basis. U = S X D"""
    B = basis_hand(n6, h)
    D = np.kron(np.diag(np.exp(-1j * (n6 @ k))), s0)
    full = S6(d3) @ Inv @ D                                        # outgoing -> travels -> arrives at the opposite port -> answered
    M = B.conj().T @ full @ B
    return M
u_err = max(np.linalg.norm(U6h(k, 1.1, h) @ U6h(k, 1.1, h).conj().T - np.eye(6)) for k in rand_dirs(5, 3) * 2 for h in (1, -1))
out['Q810_unitary'] = float(u_err)
rest = {}
for d3 in (0.2, 0.7, 1.5, 2.3, np.pi):
    rest[f'{d3:.3f}'] = [int(np.sum(abs(levels(U6h(np.zeros(3), d3, h))) < 1e-9)) for h in (1, -1)]
out['Q810_at_rest'] = rest

def phases(k, d3, h):
    return np.angle(np.linalg.eigvals(U6h(k, d3, h)))
def gap0(k, d3, h):
    return float(np.min(abs(phases(np.asarray(k), d3, h))))
def scan(d3, h, N=24, keep=400, seed=0):
    g = np.linspace(-np.pi, np.pi, N, endpoint=False) + np.pi / N * 0.37
    P = np.array(list(itertools.product(g, g, g)))
    v = np.array([gap0(p, d3, h) for p in P])
    st = P[np.argsort(v)[:keep]]
    sp_pts = np.array(list(itertools.product((0, np.pi), repeat=3))) + 1e-3
    found = []
    for p in np.vstack([st, sp_pts]):
        r = minimize(gap0, p, args=(d3, h), method='Nelder-Mead', options=dict(xatol=1e-11, fatol=1e-12, maxiter=2000))
        if r.fun < 1e-7:
            q = (r.x + np.pi) % (2 * np.pi) - np.pi
            q = np.where(abs(q + np.pi) < 1e-5, np.pi, q)
            if not any(np.linalg.norm((q - f + np.pi) % (2 * np.pi) - np.pi) < 1e-3 for f in found):
                found.append(q)
    return found
def flux(k0, d3, h, nb_from=None, r=0.05, m=24):
    """Berry flux through a small sphere of the group of states with levels in (0, pi), in units of 2 pi: the handed count"""
    th = np.linspace(0, np.pi, m + 1); ph = np.linspace(0, 2 * np.pi, 2 * m + 1)
    def frame(t, p):
        k = k0 + r * np.array([np.sin(t) * np.cos(p), np.sin(t) * np.sin(p), np.cos(t)])
        w, v = np.linalg.eig(U6h(k, d3, h))
        om = -np.angle(w)
        q = np.linalg.qr(v[:, om > 0])[0]
        return q
    fr = [[frame(t, p) for p in ph[:-1]] for t in th]
    cnt = {f.shape[1] for row in fr for f in row}
    if len(cnt) != 1:
        return None
    tot = 0
    for i in range(m):
        for j in range(2 * m):
            a, b, c, d = fr[i][j], fr[i + 1][j], fr[i + 1][(j + 1) % (2 * m)], fr[i][(j + 1) % (2 * m)]
            x = np.linalg.det(a.conj().T @ b) * np.linalg.det(b.conj().T @ c) * np.linalg.det(c.conj().T @ d) * np.linalg.det(d.conj().T @ a)
            tot += np.angle(x)
    return float(tot / (2 * np.pi))
pts = {}
for h in (1, -1):
    f = scan(np.pi, h)
    pts[str(h)] = [dict(k_over_pi=[round(float(x) / np.pi, 4) for x in p], levels_at_zero=int(np.sum(abs(phases(p, np.pi, h)) < 1e-6)),
                        count_with_hand=flux(p, np.pi, h)) for p in f]
out['Q810_like_plus_and_minus'] = {h: dict(points=v[:40], number=len(v), sum=(None if any(x['count_with_hand'] is None for x in v) else float(sum(x['count_with_hand'] for x in v)))) for h, v in pts.items()}
json.dump(out, open('out/hand_a.json', 'w'), indent=1, default=float)
print(json.dumps(out, indent=1, default=float)[:6000])
