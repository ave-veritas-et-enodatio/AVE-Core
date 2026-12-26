"""Added after the independent check. Every state that hd_shrink.py left behind, with its energy worked again by the mended light part of hd_lib.py. The shapes are the old ones: they were found
with the faulty part and have not been looked for again, so the figures are upper limits for a voxel of that width. Three states are worked a second time with the waves from singular values."""
from hd_shrink import *
import glob
from multiprocessing import Pool
TIES = {'A3': ('A', .3), 'A5': ('A', .5), 'A812': ('A', .812), 'G3': ('G', .3), 'G5': ('G', .5), 'G70': ('G', .703)}
def by_singular_values(F, al=ALPHA, it=400):
    g = 4 * np.pi * al; C = F.A / F.l; B = F.curls(KS) / np.sqrt(C); best = 1e99
    for z in (np.zeros(F.nt), np.full(F.nt, 4.)):
        for n in range(it):
            Ke = F.K * np.exp(-np.minimum(z, 60) / 2); u, s, vh = np.linalg.svd(np.sqrt(Ke)[None, :, None] * B, full_matrices=False); w = s[:, :F.m - F.n]          # falling order: the last n shake nothing
            Y = abs(u[:, :, :F.m - F.n]) ** 2 * w[:, None, :] ** 2 / Ke[None, :, None]; th = g * (Y / (2 * w[:, None, :])).sum((0, 2)) / len(KS); E = .25 * w.sum() / len(KS) + (F.K / g * (1 - np.exp(-th / 2))).sum()
            if n and abs(E - E0) < 1e-7: break
            E0 = E; z = .5 * z + .5 * th
        best = min(best, E)
    return best
def one(f):
    tag = f.split('_')[1]; k, r = TIES[tag]; s = np.load(f); F = Foam(s['X'], s['w'], L0); el = F.lightbest(KS, tol=1e-6, it=400); d = np.subtract((el, F.plain(KS), F.sea(KS, k, r)), BASE[tag])
    return f[4:-4], F.V[0] ** (1 / 3), float(s['e']), 12 * d[0] + 4 * d[1] + 24 * d[2], 12 * d[0], 4 * d[1], 24 * d[2], np.sort(F.V)[1]
E0 = Foam(X0, np.zeros(N), L0); a = E0.lightbest(KS), E0.plain(KS); BASE = {t: a + (E0.sea(KS, *v),) for t, v in TIES.items()}
if __name__ == '__main__':
    fs = sorted(glob.glob('out/exact_*.npz') + glob.glob('out/low_*.npz') + glob.glob('out/back_*.npz') + glob.glob('out/path_*.npz'), key=lambda f: (f.split('_')[1], -np.load(f)['V'][0]))
    with Pool(4) as p: o = p.map(one, fs, chunksize=1)
    print('state            width     as saved       mended | light   plain  electron-like | smallest other room'); bad = 0
    for x in o: bad += abs(x[3] - x[2]) > 5; print('%-16s %.3f %12.1f %12.1f | %8.1f %6.1f %10.1f | %.2f' % x)
    print('%d states, %d of them off by more than 5 beats before the mend' % (len(o), bad))
    for f in ('low_A5_450', 'back_A5_60', 'exact_A3_140'):
        s = np.load('out/%s.npz' % f); F = Foam(s['X'], s['w'], L0); print('%s: one light-like wave by the mended part %.3f, from singular values %.3f' % (f, F.lightbest(KS, tol=1e-7, it=400), by_singular_values(F)))
