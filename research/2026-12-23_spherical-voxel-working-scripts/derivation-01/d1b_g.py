"""Extra check, outside the frozen tests: direction dependence of the handedness of the srs gear model.
Symmetry allows two third-order terms for a cubic net with rotations only: A = g1 q^2 q + g2 (qx^3, qy^3, qz^3).
Then the signed g along a unit direction n is g(n) = g1 + g2 * sum(n_i^4)."""
import numpy as np
from math import sqrt, pi
from d1 import *
from d1b import net2
def signed_g(name, kh, q=0.005, beta=0.1):
    A_, B_ = net2(name); N = len(B_); R = rows(bonds(A_, B_), N); G = 2*pi*np.linalg.inv(A_).T; H = np.array([.5, .5, .5]) @ G
    kh = np.array(kh, float); kh /= np.linalg.norm(kh)
    w2, V = np.linalg.eigh(Dk(R, N, H + q*kh, (1.0, 1.0, 0.0, 0.0, beta), ROT(N)))
    res = []
    for j in (1, 2):
        th = V[:, j].reshape(N, 3); M = th.conj().T @ th; ev, evec = np.linalg.eigh(M); phi = evec[:, -1].conj()
        h = (1j*np.dot(kh, np.cross(phi, phi.conj()))).real/np.vdot(phi, phi).real
        res.append((sqrt(max(w2[j], 0)), h))
    (w_a, h_a), (w_b, h_b) = res
    wp = w_a if h_a > 0 else w_b; wm = w_b if h_a > 0 else w_a
    return (wp - wm)/(0.5*(wp + wm))/q, h_a, h_b
g1, g2 = 3/(4*sqrt(2)), -1/sqrt(2)   # fitted from [100] and [111] only; the other rows are predictions
rng = np.random.default_rng(7)
tests = [('100', [1, 0, 0]), ('111', [1, 1, 1]), ('110', [1, 1, 0]), ('123', [1, 2, 3]), ('012', [0, 1, 2])] + [('rand%d' % i, rng.normal(size=3)) for i in range(5)]
for name in ('srs', 'srs_mirror'):
    s = 1 if name == 'srs' else -1
    print(name)
    for lab, n in tests:
        n = np.array(n, float); n /= np.linalg.norm(n); S4 = float((n**4).sum())
        g, ha, hb = signed_g(name, n)
        print(f"  dir {lab:6s} sum n^4 = {S4:.4f}  signed g (w_plus - w_minus)/(w_mean q) = {g:+.5f}   two-term form {s*(g1 + g2*S4):+.5f}   helicities of the two branches {ha:+.3f} {hb:+.3f}")
# a direction on the cone sum n^4 = 3/4 where the two-term form gives zero
t = np.linspace(0, 1, 200001); n = np.stack([np.sqrt(1 - t**2), t, 0*t], 1); S4 = (n**4).sum(1); i = np.argmin(abs(S4 - 0.75)); n0 = n[i]
print("direction with sum n^4 = 3/4:", np.round(n0, 5), " signed g there:", round(signed_g('srs', n0)[0], 6))
print("average of sum n^4 over all directions = 3/5; direction-averaged g of srs =", round(g1 + g2*0.6, 5))
