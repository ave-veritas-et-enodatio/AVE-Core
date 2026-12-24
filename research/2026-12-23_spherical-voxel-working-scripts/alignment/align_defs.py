"""Shared definitions for the step on alignment: diamond with the twisted background, a frame for every voxel, and turns read the short way round.
Used by align_follow.py and align_knots.py. Lengths in sphere diameters d, contact grip K = 1. Nothing is stepped in time or relaxed."""
import sys, json, itertools, time
import numpy as np
CP, HT, LT, KT, OUT = sys.argv[1:6]; OUTFILE = OUT
_v = list(sys.argv); sys.argv = [sys.argv[0], CP, HT, "unused"]
exec(compile(open(LT).read().split("# ================================================================== simple cubic and diamond")[0], "link_definitions", "exec"), globals())
sys.argv = _v; _s = open(KT).read(); SG = np.array([SX, SY, SZ]); res = {}
def spin(n, t): return np.cos(t / 2) * I2 - 1j * np.sin(t / 2) * sum(n[i] * SG[i] for i in range(3))
exec(compile(_s[_s.index("def stiffness("):_s.index("q10 = {}")], "linkage_stiffness", "exec"), globals())
dia = nets["diamond"]; T120 = 2 * np.pi / 3; D2, offs = doubled(dia); VOL = 8 / (3 * np.sqrt(3)); A_ = 2 / (3 * VOL)       # stiffness of the smooth formula, energy per volume (A/2)|grad a|^2
def rot(U): return np.array([[0.5 * np.trace(SG[a] @ U @ SG[b] @ U.conj().T).real for b in range(3)] for a in range(3)])
G = {0: np.eye(3)}; todo = [0]
while todo:
    s = todo.pop()
    for (b, T, v) in D2.nb[s]:
        if b not in G: G[b] = rot(spin(v, T120)) @ G[s]; todo.append(b)
FR = np.array([G[i] for i in range(16)])                                                    # frame of voxel (kind s, place R) is FR[2 * offs.index(R mod 2) + s]
fr = lambda s, R: FR[2 * offs.index(tuple(int(x) % 2 for x in R)) + s]
def q_rot(q):
    """turn matrices of an array of unit quaternions (w, x, y, z)"""
    w, x, y, z = np.moveaxis(q, -1, 0)
    return np.stack([np.stack([1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], -1), np.stack([2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], -1), np.stack([2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)], -1)], -2)
def lifts(R):
    """for an array of turn matrices: the two-part turn the short way round, and the angle"""
    a = np.stack([R[:, 2, 1] - R[:, 1, 2], R[:, 0, 2] - R[:, 2, 0], R[:, 1, 0] - R[:, 0, 1]], -1); s = np.linalg.norm(a, axis=1) / 2; c = (np.trace(R, axis1=1, axis2=2) - 1) / 2; t = np.arctan2(s, c); n = a / (2 * s[:, None])
    return np.cos(t / 2)[:, None, None] * I2 - 1j * np.sin(t / 2)[:, None, None] * np.einsum("ia,abc->ibc", n, SG), t
def ball(rad, cen=np.zeros(3)):
    """spheres of diamond within a radius of a centre, and the contacts between them"""
    m = int(rad / 0.9) + 3; R = np.array(list(itertools.product(range(-m, m + 1), repeat=3))); out_ = []
    pos = [dia.B[s] + R @ dia.A for s in (0, 1)]; ks = [np.linalg.norm(p - cen, axis=1) <= rad for p in pos]; idx = [np.full(len(R), -1) for _ in (0, 1)]; idx[0][ks[0]] = np.arange(ks[0].sum()); idx[1][ks[1]] = ks[0].sum() + np.arange(ks[1].sum())
    X = np.vstack([pos[0][ks[0]], pos[1][ks[1]]]); kind = np.r_[np.zeros(ks[0].sum(), int), np.ones(ks[1].sum(), int)]; RR = np.vstack([R[ks[0]], R[ks[1]]]); n = 2 * m + 1; con = []
    for (b, T, v) in dia.nb[0]:
        r2 = R + np.array(T); ok = (np.abs(r2) <= m).all(1); j = np.full(len(R), -1); q = r2[ok] + m; j[ok] = idx[1][q[:, 0] * n * n + q[:, 1] * n + q[:, 2]]; g = (idx[0] >= 0) & (j >= 0); con.append(np.stack([idx[0][g], j[g]], 1))
    return X, kind, RR, np.vstack(con)
def frames(kind, RR): return FR[2 * (4 * (RR[:, 0] % 2) + 2 * (RR[:, 1] % 2) + RR[:, 2] % 2) + kind]
def knot(X, L, p=1, q=1):
    """the (p, q) knot: space rolled up on the three-sphere of size L, whose two phases wind p and q times; calm far away. Unit quaternions"""
    r2 = (X ** 2).sum(-1); den = r2 + L * L; z1 = (2 * L * (X[..., 0] + 1j * X[..., 1])) / den; z2 = (2 * L * X[..., 2] + 1j * (r2 - L * L)) / den; u, w = z1 ** p, (z2 * -1j) ** q; n = np.sqrt(abs(u) ** 2 + abs(w) ** 2)
    return np.stack([w.real, w.imag, u.real, u.imag], -1) / n[..., None]
