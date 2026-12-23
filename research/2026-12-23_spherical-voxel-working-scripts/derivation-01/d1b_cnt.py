"""Read-out only: how many of the 203 frozen directions (plus [001]) give two and how many give four travelling branches on ths."""
import numpy as np
from math import pi
from d1 import *
from d1b import net2
A_, B_ = net2('ths'); N = len(B_); R = rows(bonds(A_, B_), N); G = 2*pi*np.linalg.inv(A_).T
par = (1.0, 1.0, 0.0, 0.0, 0.1); D = dirs() + [np.array([0, 0, 1.0])]
cnt = {}; vmin = 9; vmax = 0
for kh in D:
    e, U, nz, first, w0 = longwave(R, N, np.zeros(3), kh, par, ROT(N))
    t = [x for x in e if x > 1e-9]; cnt[len(t)] = cnt.get(len(t), 0) + 1
    vmin = min(vmin, min(t)); vmax = max(vmax, max(t))
print("directions:", len(D), "travelling-branch counts:", cnt, " smallest and largest travelling v2*beta:", round(vmin*0.1, 6), round(vmax*0.1, 6))
