"""The first steps downhill with a row of 672 electron-like waves on every voxel: one voxel shrinks, its neighbors still; and the slopes for place, size and shape."""
from hd_shrink import *
l1 = np.sqrt(3) / 2 * 2 ** (1 / 3); F0 = Foam(X0, np.zeros(N), L0); en = lambda F: [F.lightbest(KS), F.plain(KS), F.sea(KS, 'A', row=ROW, nq=4), F.sea(KS, 'G', row=ROW, nq=4)]; z = en(F0)
print('width, energy with the row by area and by gap, beats, neighbors still')
for t in (0, .02, .04, .06, .08, .1, .13, .16, .2, .25):
    w = np.zeros(N); w[0] = -t * l1 ** 2; F = Foam(X0, w, L0); d = np.subtract(en(F), z); print('%.4f %8.1f %8.1f' % (F.V[0] ** (1 / 3), 12 * d[0] + 4 * d[1] + 672 * d[2], 12 * d[0] + 4 * d[1] + 672 * d[3]))
r = np.load('out/springs_16.npy', allow_pickle=True).item(); ks = sorted({k.split(", (")[1] for k in r}); g = lambda k, b: np.mean([np.trace(np.atleast_2d(v[b, b]).real) / np.atleast_2d(v[b, b]).shape[0] for q, v in r.items() if q.startswith("('%s'," % k)])
print(); print('mean second slope of one voxel (place with rooms kept, each way; size with middles kept), one kind of wave:')
for k in ('light', 'plain', 'A.81', 'A.5', 'A.3', 'G.70', 'G.5', 'G.3', 'row A.81', 'row G.70'): print('%-9s %8.2f %8.2f' % (k, g(k, slice(0, 3)), g(k, slice(3, 4))))
