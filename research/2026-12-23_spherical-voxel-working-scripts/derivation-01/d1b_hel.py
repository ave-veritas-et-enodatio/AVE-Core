import numpy as np
from math import sqrt, pi
from d1 import *
from d1b import net2
def helicity(name, kh, q=0.01, beta=0.1):
    A_, B_ = net2(name); N = len(B_); R = rows(bonds(A_, B_), N); G = 2*pi*np.linalg.inv(A_).T; H = np.array([.5,.5,.5]) @ G
    w2, V = np.linalg.eigh(Dk(R, N, H + q*np.array(kh), (1.0, 1.0, 0.0, 0.0, beta), ROT(N)))
    out = []
    for j in (1, 2):
        th = V[:, j].reshape(N, 3)
        # common axis vector: dominant right singular vector
        M = th.conj().T @ th; ev, evec = np.linalg.eigh(M); phi = evec[:, -1].conj()
        h = (1j * np.dot(kh, np.cross(phi, phi.conj()))).real / np.vdot(phi, phi).real
        out.append((round(float(np.sqrt(w2[j])/q), 6), round(float(h), 4)))
    return out
for lab, kh in (('100', np.array([1.0,0,0])), ('111', np.array([1,1,1])/sqrt(3))):
    print(lab, "srs        (speed, helicity) slow, fast:", helicity('srs', kh))
    print(lab, "srs_mirror (speed, helicity) slow, fast:", helicity('srs_mirror', kh))
# algebra check: cubic form M(q) = A q^2 1 + B q q^T + C diag(q_a^2); zero-cost motion required for every q on the planes perpendicular to <111>
A = 1.0
for C in (0.0, 0.3, -0.3):
    B = -A - C/2
    mins = []
    for q in (np.array([1.0,-1,0]), np.array([1.0,1,-2]), np.array([2.0,-1,-1]), np.array([1.0,-3,2])):
        M = A*(q@q)*np.eye(3) + B*np.outer(q,q) + C*np.diag(q*q); mins.append(round(float(np.linalg.eigvalsh(M).min()/(q@q)),6))
    print("C =", C, "B = -A - C/2 =", B, " lowest eigenvalue / q^2 for four q in the plane perpendicular to (111):", mins)
