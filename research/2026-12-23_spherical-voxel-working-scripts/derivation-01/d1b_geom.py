import numpy as np, itertools
from math import sqrt
from d1 import bonds, net
s3 = sqrt(3)
# ths, the (10,3)-b net: zigzag chains in the xz-plane joined by vertical bonds to zigzag chains in the yz-plane
A = np.array([[s3, 0, 0], [0, s3, 0], [s3/2, s3/2, 3.0]])
B = np.array([[0, 0, 0], [s3/2, 0, -0.5], [0, 0, 1.0], [0, s3/2, 1.5]])
bl = bonds(A, B)
print("ths: contacts per sphere:", [sum(1 for b in bl if b[0] == s) for s in range(4)])
for s in range(4):
    ns = [b[2] for b in bl if b[0] == s]
    ang = [np.degrees(np.arccos(np.clip(ns[i] @ ns[j], -1, 1))) for i in range(3) for j in range(i+1, 3)]
    print("  site", s, "angles", np.round(ang, 3), "triple product", round(float(np.dot(ns[0], np.cross(ns[1], ns[2]))), 9))
# second-neighbour distance (no extra contacts)
dmin = 9
for s, rs in enumerate(B):
    for s2, r2 in enumerate(B):
        for c in itertools.product(range(-2, 3), repeat=3):
            dd = np.linalg.norm(r2 + np.array(c) @ A - rs)
            if dd > 1 + 1e-6: dmin = min(dmin, dd)
print("  next distance beyond contact:", dmin, " volume per sphere:", abs(np.linalg.det(A))/4)
# handedness check: is the net equal to its mirror image (x -> -x) up to a translation?
def canon(P, A):
    f = np.linalg.solve(A.T, P.T).T; f = f - np.floor(f + 1e-9); return sorted(tuple(np.round(x, 6) % 1) for x in f)
P = B.copy(); M = P * np.array([-1, 1, 1])
ok = False
for s in range(4):
    for t in range(4):
        sh = B[s] - M[t]
        if canon(M + sh, A) == canon(P, A): ok = True
print("  ths equals its own mirror image (up to a shift):", ok)
# srs and its mirror image: nearest distance between the two nets
A2, B2 = net('srs'); a = 2*sqrt(2)
Bm = -B2
dm = 9
for r1 in B2:
    for r2 in Bm:
        for c in itertools.product(range(-3, 4), repeat=3):
            dm = min(dm, np.linalg.norm(r2 + np.array(c) @ A2 - r1))
print("srs and its mirror image (inverted through the origin): nearest distance between the two nets:", dm, "(contact length = 1)")
# is srs equal to its own mirror image?
ok = False
for s in range(4):
    for t in range(4):
        sh = B2[s] - Bm[t]
        if canon(Bm + sh, A2) == canon(B2, A2): ok = True
print("  srs equals its own mirror image (up to a shift):", ok)
