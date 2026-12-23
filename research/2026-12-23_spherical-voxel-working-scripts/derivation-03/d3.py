"""Derivation 3, step (c): states of self-stress of the rolling conditions on the eight-sphere cubic cell of srs,
their identification with uniform states of the strain field S = curl(phi), and the uniform S produced by one re-seated contact.
Linear algebra on matrices of at most 36 by 24. Units d = 1, k_t = 1. Imports the nets of derivation 1 (d1.py)."""
import numpy as np
from math import sqrt
from d1 import net, bonds
np.set_printoptions(precision=6, suppress=True, linewidth=220)
def skew(v): return np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0.0]])
A8, B8 = net('srs8'); bl = bonds(A8, B8); N = len(B8)
con = [(a, b, v) for (a, b, v) in bl if a < b]; assert len(con) == 12
eps = {0: 1}; stack = [0]
while stack:
    s_ = stack.pop()
    for (a, b, v) in bl:
        if a == s_ and b not in eps: eps[b] = -eps[s_]; stack.append(b)
eps = np.array([eps[i] for i in range(N)], float)
Vcell = abs(np.linalg.det(A8)); kappaV = (1/(32*sqrt(2)))*Vcell     # kappa = k_t d /(32 sqrt 2) from derivation 1 (c^2 = k_t d^4/16 I, one sphere per 2 sqrt2 d^3)

def Cmat(k):
    """slip at each contact (3 components, tangential by construction) from the turns of the 8 spheres, wave vector k; phase referred to the contact midpoint"""
    C = np.zeros((36, 24), complex)
    for c, (i, j, n) in enumerate(con):
        X = -0.5*skew(n)                                     # (1/2) theta x n = -(1/2) n x theta
        C[3*c:3*c + 3, 3*i:3*i + 3] += X*np.exp(-0.5j*(k @ n)); C[3*c:3*c + 3, 3*j:3*j + 3] += X*np.exp(0.5j*(k @ n))
    return C
C0 = Cmat(np.zeros(3)).real
U_, sv, Vt = np.linalg.svd(C0); rank = int((sv > 1e-10).sum())
zero_modes = Vt[rank:].T                                    # turns that slip nothing
# tangential subspace (24-dimensional) and the states of self-stress inside it: tangential slip patterns orthogonal to the range of C0
Tproj = np.zeros((36, 36))
for c, (i, j, n) in enumerate(con): Tproj[3*c:3*c + 3, 3*c:3*c + 3] = np.eye(3) - np.outer(n, n)
rangeC = U_[:, :rank]
Mss = Tproj - rangeC @ rangeC.T                              # projector onto tangential slips outside the range: the self-stress space
w, Vss = np.linalg.eigh(Mss); SS = Vss[:, w > 0.5]
alt = np.concatenate([eps[i]*np.eye(3) for i in range(N)], axis=0)/sqrt(N)     # the three uniform alternating turns
print("spheres 8, contacts 12, tangential slip components 24, turn components 24")
print("rank of the rolling conditions at zero wave vector:", rank, "; turns that slip nothing:", 24 - rank, "; states of self-stress:", SS.shape[1])
print("the uniform alternating turns are among the zero-slip turns: residual", f"{np.abs(C0 @ alt).max():.1e}")

def longwave_slip(khat, pol, q=1e-3):
    """slip pattern of a long wave of the alternating turn, polarization pol (perpendicular to khat), other turns relaxed statically"""
    k = q*np.array(khat, float)/np.linalg.norm(khat); pol = np.array(pol, float); pol /= np.linalg.norm(pol)
    C = Cmat(k); th0 = alt @ (pol*sqrt(N))                   # theta_i = eps_i * pol
    Qc = np.linalg.svd(np.eye(24) - alt @ alt.T)[0][:, :21]  # all turns other than the three uniform alternating ones
    y = np.linalg.lstsq(C @ Qc, -(C @ th0), rcond=None)[0]
    s = C @ (th0 + Qc @ y); S = 1j*np.cross(k, pol)          # continuum strain field of the same wave, same phase reference
    return s, S, q
# the map tau from a uniform S to the slip pattern, from waves with S along x, y, z
tau = np.zeros((36, 3))
for a, (kh, pol) in enumerate((([0, 1, 0], [0, 0, 1]), ([0, 0, 1], [1, 0, 0]), ([1, 0, 0], [0, 1, 0]))):
    s, S, q = longwave_slip(kh, pol); tau[:, a] = (s/(1j*q)).real
    print(f"wave along {kh}, turn along {pol}: S/(iq) = {np.round((S/(1j*q)).real, 6)}; part of the slip pattern outside the self-stress space: {np.linalg.norm(s - SS @ (SS.T @ s))/np.linalg.norm(s):.1e}; imaginary/real mismatch {np.linalg.norm((s/(1j*q)).imag)/np.linalg.norm(s/q):.1e}")
print("tau^T tau (should be (kappa V / k_t) * identity = %.6f * identity if the energy is (1/2) kappa |S|^2 per volume):" % kappaV); print(tau.T @ tau)
print("do the three tau columns span the self-stress space? residual:", f"{np.linalg.norm(tau - SS @ (SS.T @ tau)):.1e}", "; dimension of self-stress space", SS.shape[1])
# check on the other frozen directions: slip of a long wave equals tau applied to its S
for kh, pol in (([1, 1, 0], [0, 0, 1]), ([1, 1, 0], [1, -1, 0]), ([1, 1, 1], [1, -1, 0]), ([1, 1, 1], [1, 1, -2]), ([1, 0, 0], [0, 0, 1])):
    s, S, q = longwave_slip(kh, pol); pred = tau @ (S/(1j*q)).real
    print(f"   wave along {kh}, turn along {pol}: |slip/(iq) - tau S| / |tau S| = {np.linalg.norm((s/(1j*q)) - pred)/np.linalg.norm(pred):.1e}")
# form of tau at each contact
print("form of tau at each contact: compare with g * (1 - n n^T) and with g * [n]x")
for c, (i, j, n) in enumerate(con[:4]):
    t = tau[3*c:3*c + 3, :]; P = np.eye(3) - np.outer(n, n)
    gP = np.trace(t.T @ P)/np.trace(P.T @ P); gX = np.trace(t.T @ skew(n))/np.trace(skew(n).T @ skew(n))
    print(f"   contact {c} (spheres {i},{j}, colours {int(eps[i])},{int(eps[j])}), n = {np.round(n, 4)}: best g for projector form {gP:+.6f} (misfit {np.linalg.norm(t - gP*P):.1e}); best g for cross form {gX:+.6f} (misfit {np.linalg.norm(t - gX*skew(n)):.1e})")
# one re-seated contact per cell: uniform S it leaves, S = - (tau^T tau)^-1 tau^T p ; moment = S * Vcell
print("uniform strain field left by re-seating one contact per cell by a unit tangential slip p (S times cell volume, in units d * |p|):")
G = np.linalg.inv(tau.T @ tau)
moms = []; chk = []; par = []
for c, (i, j, n) in enumerate(con):
    e1 = np.cross(n, [0.3, 0.5, 0.81]); e1 /= np.linalg.norm(e1); e2 = np.cross(n, e1)
    for e in (e1, e2):
        p = np.zeros(36); p[3*c:3*c + 3] = e
        S = -G @ (tau.T @ p); moms.append(np.linalg.norm(S)*Vcell); par.append(np.linalg.norm(S + 0.5*e))
        # direct check by least squares over all turns: what the turns cannot relax is the part of p in the self-stress space
        th = np.linalg.lstsq(C0, p, rcond=None)[0]; res = C0 @ th - p
        chk.append((np.linalg.norm(res - tau @ S), abs(res @ res - np.linalg.norm(SS.T @ p)**2), res @ res))
chk = np.array(chk)
# tau comes from a wave at q = 1e-3, so it is good to about 1e-7; the comparison with the exact self-stress projector is good to rounding
assert chk[:, 0].max() < 1e-6 and chk[:, 1].max() < 1e-12
print("   magnitude for the 24 unit re-seats: min %.6f, max %.6f   (8 sqrt 2 = %.6f)" % (min(moms), max(moms), 8*sqrt(2)))
print("   S = -(1/2) p / d^3-per-cell normalisation, i.e. S left behind is minus one half of the re-seat direction: largest |S + p/2| = %.1e" % max(par))
print("   direct least-squares check: largest |residual - tau S| = %.1e; largest ||residual|^2 - |self-stress part of p|^2| = %.1e; energy left per re-seat (1/2) k_t |residual|^2 = %.6f to %.6f k_t |p|^2" % (chk[:, 0].max(), chk[:, 1].max(), 0.5*chk[:, 2].min(), 0.5*chk[:, 2].max()))
# (d) a whole turn of one sphere: the eigen-slip it is equivalent to at its three contacts, and its part in the self-stress space
for m in ([1, 0, 0], [1, 1, 1], [0.2, -0.7, 0.4]):
    m = np.array(m, float); m /= np.linalg.norm(m); th = np.zeros(24); th[0:3] = 2*np.pi*m
    p = C0 @ th
    print(f"whole turn of sphere 0 about {np.round(m, 3)}: equivalent re-seat of its three contacts has size {np.linalg.norm(p):.4f}; its part in the self-stress space: {np.linalg.norm(SS.T @ p):.1e}")
