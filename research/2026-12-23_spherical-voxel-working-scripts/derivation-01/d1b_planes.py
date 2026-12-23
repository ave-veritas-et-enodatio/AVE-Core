"""Extra check: on srs (rotation only, twist and roll free) the lowest frequency is exactly zero for wave vectors,
measured from the alternating point H, that lie in a plane perpendicular to a body diagonal, and not otherwise."""
import numpy as np
from math import pi
from d1 import *
from d1b import net2
A_, B_ = net2('srs'); N = len(B_); R = rows(bonds(A_, B_), N); G = 2*pi*np.linalg.inv(A_).T; H = np.array([.5, .5, .5]) @ G
par = (1.0, 1.0, 0.0, 0.0, 0.1)
for lab, kh in (('[1,-1,0]  in plane perp [111]', [1, -1, 0]), ('[1,1,-2]  in plane perp [111]', [1, 1, -2]), ('[2,-1,-1] in plane perp [111]', [2, -1, -1]),
                ('[1,1,0]   in plane perp [1,-1,1]', [1, 1, 0]), ('[1,0,0]   in no such plane', [1, 0, 0]), ('[1,1,1]   in no such plane', [1, 1, 1]), ('[1,2,3]   in plane perp [1,1,-1]', [1, 2, 3]), ('[1,2,4]   in no such plane', [1, 2, 4])):
    kh = np.array(kh, float); kh /= np.linalg.norm(kh)
    out = []
    for q in (0.1, 0.3, 0.6):
        w2 = np.linalg.eigvalsh(Dk(R, N, H + q*kh, par, ROT(N))); out.append(f"{w2[0]:.2e}")
    print(lab, " lowest w^2 at q = 0.1, 0.3, 0.6:", out)
# Algebra check. Cubic form M(q) = A q^2 1 + B q q^T + C diag(q_a^2), A = 1. Which (B, C) make det M(q) = 0 for EVERY q in the plane perpendicular to (1,1,1)?
def M(q, B, C):
    q = np.array(q, float); return (q @ q)*np.eye(3) + B*np.outer(q, q) + C*np.diag(q*q)
qs = [np.array(v, float) for v in ([1, -1, 0], [1, 1, -2], [2, -1, -1], [1, -3, 2], [3, -4, 1], [5, -2, -3])]
# q = (1,-1,0) has eigenvalues 2+2B+C (along q), 2+C (along (1,1,0)), 2 (along z): so either B = -1 - C/2, or C = -2.
print("branch 1, B = -1 - C/2: values of C (scanned -6..6) at which det M = 0 for all six q:")
Cs = np.linspace(-6, 6, 120001)
worst = np.zeros_like(Cs)
for q in qs:
    d = np.array([abs(np.linalg.det(M(q, -1 - C/2, C)))/(q @ q)**3 for C in Cs]); worst = np.maximum(worst, d)
print("   ", [round(float(c), 4) for c, w in zip(Cs, worst) if w < 1e-9])
print("branch 2, C = -2: values of B (scanned -6..6) at which det M = 0 for all six q:")
Bs = np.linspace(-6, 6, 120001); worst = np.zeros_like(Bs)
for q in qs:
    d = np.array([abs(np.linalg.det(M(q, B, -2.0)))/(q @ q)**3 for B in Bs]); worst = np.maximum(worst, d)
sol = [round(float(b), 4) for b, w in zip(Bs, worst) if w < 1e-4]
print("   near", sol[:1], "to", sol[-1:], "(exact value 2/3); lowest eigenvalue of M there along [100]:", round(float(np.linalg.eigvalsh(M([1, 0, 0], 2/3, -2.0)).min()), 6), "(negative: excluded, the energy cannot be negative)")
print("check at B = 2/3, C = -2: max |det|/q^6 over the six q:", max(abs(np.linalg.det(M(q, 2/3, -2.0)))/(q @ q)**3 for q in qs))
print("branch 1 solution C = 0, B = -1 is the curl-only form: M = q^2 1 - q q^T")
# Branch 1 again, without a scan range: det M is a cubic in C for each q; list its roots for five q and keep the common ones.
for q in qs[1:]:
    xs = np.array([-3.0, -1.0, 1.0, 2.0]); ys = [np.linalg.det(M(q, -1 - x/2, x))/(q @ q)**3 for x in xs]
    print("   q =", q.astype(int), " roots in C of det M (branch 1):", np.round(np.sort(np.roots(np.polyfit(xs, ys, 3)).real), 6))
print("common roots: C = 0 (B = -1, curl-only) and C = -6 (B = 2); at C = -6, B = 2 the lowest eigenvalue of M along [100] is",
      round(float(np.linalg.eigvalsh(M([1, 0, 0], 2.0, -6.0)).min()), 6), "(negative: excluded)")
