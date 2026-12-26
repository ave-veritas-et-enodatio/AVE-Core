"""Added after the independent check: does a shrinking voxel have a floor? The same shapes of hd_shrink.py under two rules for the filled electron-like waves, 12 light-like and 4 plain ones as before:
  'full'  every voxel, however small, carries a full place for each of the 24 kinds (the rule put in by hand in this step)
  'room'  a voxel carries them in proportion to its room: each filled level counts by where it sits, times the room of that voxel (at most 1)
The shapes were found with the first rule, so for the second they are upper limits. In beats for the whole box of 16, from the even foam."""
from hd_shrink import *
from multiprocessing import Pool
import glob
T3 = [('A', .3), ('A', .5), ('A', .812)]
def sea(F, k, r):
    full = part = 0; v = np.repeat(np.minimum(1, F.V), 2)
    for q in KS:
        u, s, vh = np.linalg.svd(F.mat(q, k, r)); full -= s.sum(); part -= (s * (.5 * (abs(u) ** 2 + abs(vh.conj().T) ** 2) * v[:, None]).sum(0)).sum()
    return full / len(KS), part / len(KS)
def both(F):
    h = 12 * F.lightbest(KS, tol=1e-6, it=400) + 4 * F.plain(KS); return np.array([[h + 24 * e for e in sea(F, k, r)] for k, r in T3])
E0 = both(Foam(X0, np.zeros(N), L0))
def one(a):
    F = Foam(*a[1:], L0); return a[0], F.V[0] ** (1 / 3), both(F) - E0
if __name__ == '__main__':
    l1 = np.sqrt(3) / 2 * 2 ** (1 / 3); jobs = []
    for t in (.3, .5, .6, .7, .75, .8, .85, .9, .93, .95, .965, .975): w = np.zeros(N); w[0] = -t * l1 ** 2; jobs.append(('neighbors still', X0, w))
    for f in sorted(glob.glob('out/exact_A*.npz') + glob.glob('out/low_A*.npz') + glob.glob('out/back_A*.npz') + glob.glob('out/path_A*.npz'), key=lambda f: (f.split('_')[1], -np.load(f)['V'][0])):
        z = np.load(f)
        if z['V'][0] > .0005: jobs.append((f[4:-4], z['X'], z['w']))
    with Pool(4) as p: o = p.map(one, jobs, chunksize=1)
    print('shape            width |  full places, tie by area .30 .50 .81 |  places go with room, .30 .50 .81')
    for n, w, e in o: print('%-16s %.3f |' % (n, w) + ' '.join('%9.1f' % x for x in e[:, 0]) + '  | ' + ' '.join('%9.1f' % x for x in e[:, 1]))
    s = np.array([e[:, 1] for n, w, e in o if n != 'neighbors still']); print('least with places by room, over %d shapes: ' % len(s) + ' '.join('%.1f' % x for x in s.min(0)))
