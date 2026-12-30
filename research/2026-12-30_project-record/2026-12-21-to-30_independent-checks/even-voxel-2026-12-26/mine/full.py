"""Small repeats in full. Kelvin, 2 voxels (one cube): all 2^14 patterns, less the two turnings of voxels; also flux that needs the cube but not more. Alike and by area, several r."""
import sys, time
from sea import *
m = 3; net = kelvin(1); ph = mesh(m); hexa = np.abs(net.nv).max(1) < .9
A = np.where(hexa, 3 * np.sqrt(3) / 2, 1.); area = A / A.mean()
def batch(signs, r, E):
    out = np.zeros(len(signs))
    for p in ph:
        M = np.array([net.q(np.eye(14)[w], r, E, p) - net.q(np.zeros(14), r, E, p) for w in range(14)]); Q0 = net.q(np.zeros(14), r, E, p)
        out += np.linalg.svd(Q0 + np.tensordot(signs, M, 1), compute_uv=False).sum(1)
    return 2 * E - out / len(ph) / net.n
S = np.array(list(itertools.product((1., -1.), repeat=14))); keep = (S[:, 0] > 0); S = S[keep]
wrong = (S[:, net.seams].prod(2) < 0).mean(1)
for rule, t in (("alike", np.ones(14)), ("by area", area)):
    net.t = t
    for r in ((.3, .85, 1.2) if rule == "alike" else (.849,)):
        E = r * t.sum() * 2 / net.n; e = batch(S, r, E); e0 = e[0]; o = np.argsort(e); u = np.unique(np.round(np.c_[e - e0, wrong], 5), axis=0)
        print("%s r %.3f: all plus %.5f; lowest others over it (level a voxel, share of seams wrong): %s ; highest %.3f; least cost a wrong share: %.4f" % (rule, r, e0, [tuple(map(float, x)) for x in u[:7]], (e - e0).max(), np.min((e - e0)[wrong > 0] / wrong[wrong > 0])), flush=True)
