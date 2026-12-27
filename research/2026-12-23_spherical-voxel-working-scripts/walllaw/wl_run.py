"""Q2526: do soap-film laws with a rest at level nought run away? Kelvin's lattice drawn (f > 1) and pressed (f < 1) along the corner line of its cube, room kept;
and a hair of a new voxel at a corner of a box of 16. Light with whole lines."""
from wl_lib import *

LAWS = {'seams push (0, 2, -3, 0)': (0, 2, -3, 0), 'walls push (3, -4, 0, 0)': (3, -4, 0, 0), 'paid (0, 0, 1, 2)': (0, 0, 1, 2), 'paid (0, 1/2, 0, 3/2)': (0, .5, 0, 1.5), 'paid (1/3, 0, 0, 4/3)': (1 / 3, 0, 0, 4 / 3)}


HAIR = np.array([[.31, .83, -.47], [.83, -.62, .29], [-.47, .29, .31]])     # drawn far, more than four voxels meet at a point; a hair's shear makes the cut one of a kind


def shape(f, hair=1e-5, k=6):
    X, L = hd.abc(f); L = L @ (np.eye(3) + hair * HAIR); L = L / abs(np.linalg.det(L)) ** (1 / 3); F = hd.Foam(X, np.zeros(1), L, rng=(3, 3, 4))
    return F.A.sum(), F.le.sum(), F.lightw(hd.grid(k, L), tol=1e-8), F.m


if __name__ == '__main__':
    out = []
    fs = np.unique(np.r_[np.geomspace(.03, .9, 18), np.linspace(.9, 1.12, 12), 1., np.geomspace(1.12, 40, 26)])
    T = [(f, *shape(f)) for f in fs]; one = shape(1.)
    say(out, 'at rest: walls %.4f, seams %.4f, noise with whole lines %.4f (as springs %.4f)' % (*one[:3], N0))
    say(out, ' f      walls    seams    noise  | cost over the even foam, beats a voxel:', *['%-26s' % k for k in list(LAWS)[:2]])
    R = {k: [] for k in LAWS}
    for f, A, le, n, m in T:
        c = {k: N0 * (a * (A / A1 - 1) + l * (le / L1 - 1)) + n - one[2] for k, (B, a, l, b) in LAWS.items()}
        for k in LAWS: R[k].append(c[k])
        say(out, '%6.3f %8.3f %8.3f %8.3f  |' % (f, A, le, n), *['%-26.2f' % c[k] for k in list(LAWS)[:2]])
    for k, side in ((list(LAWS)[0], 1), (list(LAWS)[1], -1)):
        g = np.array(R[k]); s = fs > 1 if side > 0 else fs < 1; h, c = fs[s], g[s]
        if side < 0: h, c = h[::-1], c[::-1]
        below = np.nonzero(c < 0)[0]; first = below[0] if len(below) else None
        say(out, 'Q2526', k, 'drawn out' if side > 0 else 'pressed flat', ': cheaper than the even foam from f = %.2f on, over a rim of %.2f beats; at the end %.0f beats at f = %.2f' % (h[first], max(c[:first + 1].max(), 0), c[-1], h[-1]) if first is not None else ': never cheaper')
        o = fs < 1 if side > 0 else fs > 1
        say(out, '      the other way: lowest %.2f beats' % g[o].min())
    np.savetxt(os.path.join(OUT, 'wl_run_shapes.txt'), np.array([t[:4] for t in T]), header='f walls seams noise', fmt='%.6f')
    keep(out, 'wl_run.txt')
