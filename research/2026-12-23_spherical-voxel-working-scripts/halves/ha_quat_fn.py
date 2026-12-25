"""Turning and strip functions of ha_quat.py, kept apart so that ha_more.py can use them."""
import numpy as np
from ha_lib import *

def spin_turn(axis, ang):
    return np.cos(ang / 2) * s0 - 1j * np.sin(ang / 2) * nsig(np.asarray(axis, float))
def turn(axis, ang):
    a = np.asarray(axis, float)
    K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + np.sin(ang) * K + (1 - np.cos(ang)) * K @ K

# ---------------- a strip from the voxel (radius 1) to its neighbour (radius 2), drawn through turned shells
def path(seq):
    """seq: list of (axis, angle); returns R(s), s in [0, 1], the turns made one after the other"""
    def Rs(s):
        M = np.eye(3)
        x = s * len(seq)
        for i, (a, g) in enumerate(seq):
            f = min(max(x - i, 0), 1)
            f = f * f * (3 - 2 * f)
            M = turn(a, g * f) @ M
        return M
    return Rs
def edges(n, seq, eps=0.02, m=1500):
    Rs = path(seq)
    e = np.cross(n, [0.3, -0.5, 0.81]); e /= np.linalg.norm(e)
    r_in = np.linspace(-6, 1, 60)[:-1]
    r_sh = np.linspace(1, 2, m)
    r_out = np.linspace(2, 6, 60)[1:]
    C, F = [], []
    for r in r_in:
        C.append(r * n); F.append(e)
    for r in r_sh:
        M = Rs(2 - r)                       # full turn at the voxel's side, none at the neighbour's
        C.append(M @ (r * n)); F.append(M @ e)
    for r in r_out:
        C.append(r * n); F.append(e)
    C, F = np.array(C), np.array(F)
    return C + eps * F, C - eps * F
def link(a, b, view):
    """half the signed number of crossings of two long lines seen along 'view'"""
    v = view / np.linalg.norm(view)
    x = np.cross(v, [0.1, 0.9, 0.2]); x /= np.linalg.norm(x); y = np.cross(v, x)
    pa, za = np.c_[a @ x, a @ y], a @ v
    pb, zb = np.c_[b @ x, b @ y], b @ v
    da, db = pa[1:] - pa[:-1], pb[1:] - pb[:-1]
    tot = 0
    for i in range(len(da)):
        w = pb[:-1] - pa[i]
        den = da[i, 0] * db[:, 1] - da[i, 1] * db[:, 0]
        with np.errstate(divide='ignore', invalid='ignore'):
            s = (w[:, 0] * db[:, 1] - w[:, 1] * db[:, 0]) / den
            t = (w[:, 0] * da[i, 1] - w[:, 1] * da[i, 0]) / den
        hit = (s >= 0) & (s < 1) & (t >= 0) & (t < 1)
        for j in np.where(hit)[0]:
            hz = (za[i] + s[j] * (za[i + 1] - za[i])) - (zb[j] + t[j] * (zb[j + 1] - zb[j]))
            tot += np.sign(den[j]) * np.sign(hz)
    return tot / 2
