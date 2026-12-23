"""Frozen T5 read-out for ths and the pair, to more digits: relative splitting of the lowest travelling pairs by direct diagonalization."""
import numpy as np
from math import sqrt, pi
from d1 import *
from d1b import net2
np.set_printoptions(precision=10, suppress=True, linewidth=200)
def lows(name, z0, kh, q, beta=0.1, n=6):
    A_, B_ = net2(name); N = len(B_); R = rows(bonds(A_, B_), N); G = 2*pi*np.linalg.inv(A_).T; k0 = np.array(z0) @ G
    kh = np.array(kh, float); kh /= np.linalg.norm(kh)
    w2 = np.linalg.eigvalsh(Dk(R, N, k0 + q*kh, (1.0, 1.0, 0.0, 0.0, beta), ROT(N)))
    return np.sqrt(np.clip(w2[:n], 0, None))/q
for lab, kh in (('100', [1, 0, 0]), ('111', [1, 1, 1]), ('001', [0, 0, 1]), ('110', [1, 1, 0])):
    for q in (0.02, 0.01, 0.005):
        w = lows('ths', [0, 0, 0], kh, q, n=4)
        pairs = [(w[0], w[1]), (w[2], w[3])]
        print(f"ths dir {lab} kd={q}: lowest four w/q = {np.round(w, 8)}; splitting/(mean kd) of lower pair {(w[1]-w[0])/max(0.5*(w[0]+w[1]),1e-300)/q:.3e}, of upper pair {(w[3]-w[2])/(0.5*(w[2]+w[3]))/q:.3e}")
for lab, kh in (('100', [1, 0, 0]), ('111', [1, 1, 1])):
    for q in (0.02, 0.01, 0.005):
        w = lows('srs_pair', [.5, .5, .5], kh, q, n=6)
        print(f"pair dir {lab} kd={q}: lowest six w/q = {np.round(w, 8)}")
# the pair has no contact between the two nets: check the contact list
A_, B_ = net2('srs_pair'); bl = bonds(A_, B_)
print("pair: contacts joining net 1 (sites 0-3) to net 2 (sites 4-7):", sum(1 for b in bl if (b[0] < 4) != (b[1] < 4)), "of", len(bl))
