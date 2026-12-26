"""Added after the independent check: waves of its own that a voxel would have to bring, on every state that hd_shrink.py left behind, each shape read at all three ties by area and with the row
(hd_exact_own.py had read each shape only at the tie at which it was found). Light by the mended part of hd_lib.py. And two small voxels side by side, by formula."""
from hd_exact_own import *
from multiprocessing import Pool
T3 = [('A', .3), ('A', .5), ('A', .812)]
def base():
    F = Foam(X0, np.zeros(N), L0); return [F.lightbest(KS), F.plain(KS)] + [F.sea(KS, k, r) for k, r in T3] + [F.sea(KS, 'A', row=ROW, nq=4)], sum(own(F, i) for i in range(N))
def one(f):
    s = np.load(f)
    if s['V'][0] <= 0: return None
    try: F = Foam(s['X'], s['w'], L0); o = sum(own(F, i) for i in range(N))
    except Exception as e: return None
    d = np.subtract([F.lightbest(KS, tol=1e-6, it=400), F.plain(KS)] + [F.sea(KS, k, r) for k, r in T3] + [F.sea(KS, 'A', row=ROW, nq=4)], E0[0]); h = 12 * d[0] + 4 * d[1]; e = np.array([h + 24 * v for v in d[2:5]] + [h + 672 * d[5]])
    return f[4:-4], F.V[0] ** (1 / 3), o - E0[1], e, np.where(e < 0, -e / (o - E0[1]), 0.)
E0 = base()
if __name__ == '__main__':
    import glob
    fs = sorted(glob.glob('out/exact_A*.npz') + glob.glob('out/low_A*.npz') + glob.glob('out/back_A*.npz') + glob.glob('out/path_A*.npz'), key=lambda f: (f.split('_')[1], -np.load(f)['V'][0]))
    with Pool(4) as p: o = [x for x in p.map(one, fs, chunksize=1) if x]
    print('own waves needed so that the state is not under the even foam, at a tie of 0.30, 0.50, 0.81 by area, and for the row at 0.81'); print('state            width  own levels of all | 0.30  0.50  0.81 | row')
    for x in o:
        if x[4].max() > 0: print('%-16s %.3f %10.1f        | %5.1f %5.1f %5.1f | %6.1f' % (x[0], x[1], x[2], *x[4]))
    M = np.array([x[4] for x in o]); print('the most: ' + '; '.join('%s %.1f (%s)' % (n, M[:, c].max(), o[int(M[:, c].argmax())][0]) for c, n in enumerate(('0.30', '0.50', '0.81', 'row'))))
    print('\nTwo flat pyramids of height H, base to base, in the limit of H small: filled levels of one kind -(S/V) sqrt(tie^2 + 1/4) for each, S/V = 6/H, an own wave pi/H.')
    print('the same from the table of the two alone, S/V = 1: ' + ', '.join('%.3f' % (np.linalg.svd(np.block([[.5 * r * np.eye(2), -.25 * SIG[2] - .25 * r * np.eye(2)], [.25 * SIG[2] - .25 * r * np.eye(2), .5 * r * np.eye(2)]]), compute_uv=False).sum() / 2) for k, r in T3) + '; by formula ' + ', '.join('%.3f' % np.hypot(r, .5) for k, r in T3))
    print('own waves for a floor there, 24 kinds: one voxel alone ' + ', '.join('%.1f' % (24 * r * 6 / np.pi) for k, r in T3) + '; two together ' + ', '.join('%.1f' % (24 * np.hypot(r, .5) * 6 / np.pi) for k, r in T3) + '; the row, 672 at 0.81: %.0f and %.0f' % (672 * .812 * 6 / np.pi, 672 * np.hypot(.812, .5) * 6 / np.pi))
    print('certainly enough, for any shape and any number of small voxels (by hand, as in the check): 24 (6/pi) sqrt(1 + tie^2) = ' + ', '.join('%.0f' % np.ceil(24 * 6 / np.pi * np.hypot(1, r)) for k, r in T3) + '; for the row %.0f' % np.ceil(672 * 6 / np.pi * np.hypot(1, .812)))
