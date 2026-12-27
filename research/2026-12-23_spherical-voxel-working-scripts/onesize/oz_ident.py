"""Tried before the test note was fixed: can values be handed on at all so that an even electric and an even magnetic field both stay even?
When voxel i moves by v, the lines that end at it sweep over flux, and the seams of its walls sweep over displacement. A rule that does both exists only if
    sum_e (D.A_e) ((L_e x v).B) / 2  over the lines that end at i   =   sum_f ((w_f x l_f).D) (F_f.B)   over all seams, w_f the mean speed of a seam's ends,
for all D and B. It holds to the numbers' own error, so one rule serves both fields. usage: oz_ident.py"""
import oz_lib as oz                                                                                           # first: it holds numpy to one core each
import numpy as np

if __name__ == "__main__":
    x, side = oz.foams("liquid", 48, 1, 3)[0]
    net = oz.Net(x, side)
    rng, worst = np.random.default_rng(1), 0.0
    for i in range(12):
        v = rng.standard_normal(3)
        on = (net.a == i) * 1.0 + (net.b == i)
        lines = 0.5 * np.einsum("ei,ej->ij", on[:, None] * net.Avec, np.cross(net.Lvec, v))
        speed = np.zeros((net.nf, 3))
        t = net.t == i
        for m in range(4):
            np.add.at(speed, net.c["f_of_t"][t[:, m]], np.repeat(0.5 * (net.dcen[t[:, m], m] @ v)[:, None], 4, 1))
        seams = np.einsum("fi,fj->ij", np.cross(speed, net.seams()), net.F)
        worst = max(worst, abs(lines - seams).max(), 0)
        size = abs(lines).max()
    print(f"{net.n} voxels, {2 * net.ne / net.n:.1f} walls each: what lines sweep and what seams sweep differ by {worst:.1e} at the most, the last one's size is {size:.2f}")
