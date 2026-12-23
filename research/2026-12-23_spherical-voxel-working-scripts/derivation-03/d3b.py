"""Derivation 3, extra read-outs (not listed in the frozen method; the model is the frozen one, M1 with its fourth-order term).
(1) Count of conditions and freedoms; rank of the rolling conditions at wave vectors other than zero.
(2) The lengthwise turn makes a lengthwise strain at second order in the wave vector: S_L = a(khat) k^2 phi_L; a(khat) by direction.
(3) Energy left in the springs after one contact, or a row of contacts, is re-seated in a block of L x L x L cubic cells with
    periodic walls, by a sum over the allowed wave vectors. Linear algebra on matrices of 36 by 24. Units d = 1, k_t = 1."""
import numpy as np
from math import sqrt, pi
from d1 import net, bonds
np.set_printoptions(precision=6, suppress=True, linewidth=220)
def skew(v): return np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0.0]])
A8, B8 = net('srs8'); bl = bonds(A8, B8); N = len(B8); acell = A8[0, 0]
con = [(a, b, v) for (a, b, v) in bl if a < b]; assert len(con) == 12
eps = {0: 1}; stack = [0]
while stack:
    s_ = stack.pop()
    for (a, b, v) in bl:
        if a == s_ and b not in eps: eps[b] = -eps[s_]; stack.append(b)
eps = np.array([eps[i] for i in range(N)], float)
def Cmat(k):
    C = np.zeros((36, 24), complex)
    for c, (i, j, n) in enumerate(con):
        X = -0.5*skew(n)
        C[3*c:3*c + 3, 3*i:3*i + 3] += X*np.exp(-0.5j*(k @ n)); C[3*c:3*c + 3, 3*j:3*j + 3] += X*np.exp(0.5j*(k @ n))
    return C
alt = np.concatenate([eps[i]*np.eye(3) for i in range(N)], axis=0)       # theta_i = eps_i * phi
tau = np.zeros((36, 3))                                                   # slip pattern of a uniform S: (1/4)(1 - n n^T) S at each contact (d3.py)
for c, (i, j, n) in enumerate(con): tau[3*c:3*c + 3, :] = 0.25*(np.eye(3) - np.outer(n, n))
assert np.allclose(tau.T @ tau, 0.5*np.eye(3))

print("(1) count per sphere: 3 contacts x 2 slide conditions / 2 spheres = 3 conditions, against 3 turning freedoms (balanced)")
rng = np.random.default_rng(3)
for lab, k in (("k = 0", np.zeros(3)), ("generic, |k| = 0.01", 0.01*np.array([0.31, 0.52, 0.80])/np.linalg.norm([0.31, 0.52, 0.80])),
               ("generic, |k| = 0.7", 0.7*np.array([0.31, 0.52, 0.80])/np.linalg.norm([0.31, 0.52, 0.80])),
               ("along [100], |k| = 0.3", np.array([0.3, 0, 0])), ("along [111], |k| = 0.3", 0.3*np.ones(3)/sqrt(3)),
               ("along [110], |k| = 0.3 (in a plane perpendicular to a body diagonal)", 0.3*np.array([1, 1, 0])/sqrt(2)),
               ("along [1,1,-2], |k| = 0.3 (same)", 0.3*np.array([1, 1, -2])/sqrt(6)),
               ("in such a plane, |k| = 1.9", 1.9*np.array([2, -3, 1])/sqrt(14))):
    sv = np.linalg.svd(Cmat(k), compute_uv=False)
    r = int((sv > 1e-9).sum()); print(f"   {lab}: rank {r} of 24; states of self-stress {24 - r}; smallest three singular values {np.round(sv[-3:], 6)}")
cnt = 0
for t in range(200):
    k = rng.normal(size=3); k *= rng.uniform(0.05, 3.0)/np.linalg.norm(k)
    cnt += int((np.linalg.svd(Cmat(k), compute_uv=False) > 1e-9).sum() == 24)
print(f"   200 random wave vectors: rank 24 (no state of self-stress) in {cnt}")

print("(2) lengthwise turn phi = khat at wave vector q*khat, every other turn relaxed: the slip left over, as a strain")
def a_of(khat, q):
    khat = np.array(khat, float); khat /= np.linalg.norm(khat); C = Cmat(q*khat)
    th0 = alt @ khat
    Qc = np.linalg.svd(np.eye(24) - np.outer(th0, th0)/(th0 @ th0))[0][:, :23]          # all other turns, including the two sideways ones
    y = np.linalg.lstsq(C @ Qc, -(C @ th0), rcond=None)[0]; s = C @ (th0 + Qc @ y)
    S = 2*(tau.T @ s)                                                                 # (tau^T tau)^-1 = 2
    out = np.linalg.norm(s - tau @ S)/max(np.linalg.norm(s), 1e-300)
    return S, khat, np.linalg.norm(s), out
def closed(kh): return (2*np.sum(np.array(kh)**4) - 1)/(2*sqrt(2))                      # closed form found by inspection: a = (d / 2 sqrt 2)(2 sum n_i^4 - 1)
worst = 0.0
for khat in ([1, 0, 0], [1, 1, 1], [1, 1, 0], [1, 1, -2], [2, 1, 0], [3, 1, 1], [1, 2, 3], [0.31, 0.52, 0.80], [-0.7, 0.2, 0.4], [0.1, 0.9, -0.3]):
    vals = []
    for q in (0.02, 0.01):
        S, kh, ns, out = a_of(khat, q); SL = S @ kh; vals.append((SL.real/q**2, SL.imag/q**2, np.linalg.norm(S - SL*kh)/q**2, ns**2/(8*q**4)))
    worst = max(worst, abs(vals[1][0] - closed(kh)))
    print(f"   khat {khat}: a = S_L/q^2 = {vals[0][0]:+.6f} (q=0.02), {vals[1][0]:+.6f} (q=0.01), imaginary part {vals[1][1]:.1e}; closed form {closed(kh):+.6f}; sideways part/q^2 = {vals[1][2]:.1e}; eta = |slip|^2/(8 q^4) = {vals[1][3]:.6f}; a^2/16 = {vals[1][0]**2/16:.6f}")
print(f"   a against the closed form (2 sum n_i^4 - 1)/(2 sqrt 2): largest difference at q = 0.01 over the ten directions {worst:.1e};  1/(2 sqrt 2) = {1/(2*sqrt(2)):.6f}, 1/(6 sqrt 2) = {1/(6*sqrt(2)):.6f}")
print("   average of a^2 around the great circle perpendicular to a direction R (it sets the 1/R energy of two hedgehogs of the turn field along R), units d^2:")
for Rh in ([1, 0, 0], [1, 1, 0], [1, 1, 1], [1, 1, -1], [2, 1, 0]):
    Rh_ = np.array(Rh, float)/np.linalg.norm(Rh); e1 = np.cross(Rh_, [0.3, 0.5, 0.81]); e1 /= np.linalg.norm(e1); e2 = np.cross(Rh_, e1)
    ts = np.linspace(0, 2*pi, 96, endpoint=False)
    lat = np.mean([abs(a_of(np.cos(t)*e1 + np.sin(t)*e2, 0.01)[0] @ (np.cos(t)*e1 + np.sin(t)*e2))**2/0.01**4 for t in ts])
    cf = np.mean([closed(np.cos(t)*e1 + np.sin(t)*e2)**2 for t in ts])
    print(f"      R along {Rh}: lattice {lat:.6f}; closed form {cf:.6f}   (3/64 = {3/64:.6f}, 27/1024 = {27/1024:.6f})")
print("(3) energy left after re-seating, block of L^3 cubic cells, periodic walls: E = (1/2) k_t (1/L^3) sum_k |part of p(k) outside the range of C(k)|^2")
c0 = [c for c, (i, j, n) in enumerate(con) if abs(n[0]) < 1e-9][0]; n0 = con[c0][2]
print(f"   contact used: number {c0}, spheres {con[c0][0]},{con[c0][1]}, n = {np.round(n0, 4)}; re-seat direction x (tangential); rows run along x, one re-seated contact per cubic cell, cell edge {acell:.6f}")
phat = np.zeros(36); phat[3*c0] = 1.0
def block(L, rows_n):
    """returns for each n in rows_n: (total energy, part from k = 0, part from other wave vectors that have a state of self-stress, their number)"""
    E = {n: [0.0, 0.0, 0.0, 0] for n in rows_n}
    for n1 in range(L):
        for n2 in range(L):
            for n3 in range(L):
                k = 2*pi/(L*acell)*np.array([n1, n2, n3], float)
                U, sv, Vt = np.linalg.svd(Cmat(k)); r = int((sv > 1e-9).sum())
                if r == 24: continue
                res = phat - U[:, :r] @ (U[:, :r].conj().T @ phat); w = (res.conj() @ res).real
                for n in rows_n:
                    f = abs(sum(np.exp(-1j*k[0]*acell*j) for j in range(n)))**2
                    e = 0.5*w*f/L**3; E[n][0] += e
                    if n1 == n2 == n3 == 0: E[n][1] += e
                    else: E[n][2] += e; E[n][3] += 1
    return E
kappaPhi2 = (1/(32*sqrt(2)))*16.0          # kappa * Phi^2 for Phi = 4 p (moment 8 sqrt2 d p per re-seat, one per cell edge 2 sqrt2 d)
print("   for comparison, were the field not cancelled: kappa Phi^2 = %.6f k_t p^2 d, and two ends n cells apart would hold -kappa Phi^2/(4 pi n a) = -%.6f/n" % (kappaPhi2, kappaPhi2/(4*pi*acell)))
rows_n = (1, 2, 4, 8)
print("   L    wave vectors with a state of self-stress (other than k=0)    energy for a row of n = 1, 2, 4, 8 re-seated contacts (k_t p^2)       E*L for n = 1, 2, 4, 8")
for L in (2, 4, 8, 12, 16, 24):
    E = block(L, rows_n)
    print(f"   {L:2d}   {E[1][3]:6d} of {L**3:6d}   " + "  ".join(f"{E[n][0]:.6f}" for n in rows_n) + "    " + "  ".join(f"{E[n][0]*L:.4f}" for n in rows_n) + f"    (k=0 part for n=1: {E[1][1]:.2e})")
