"""Place alone: two neighbors' middles are drawn together (or a single middle is moved off) while every voxel keeps its room to the last digit; the other middles stand still.
Sum of 12 light-like (whole lines), 4 plain and 24 electron-like, box of 16, beats, from the even foam."""
from hd_shrink import *
KIN = [('A', .812), ('A', .5), ('A', .3), ('G', .703), ('G', .5), ('G', .3)]
def en(F): return [F.lightbest(KS, tol=1e-6, it=80), F.plain(KS)] + [F.sea(KS, k, r) for k, r in KIN] + [F.sea(KS, 'A', row=ROW, nq=4), F.sea(KS, 'G', row=ROW, nq=4)]
def table(e, e0): d = np.subtract(e, e0); return d, [12 * d[0] + 4 * d[1] + 24 * x for x in d[2:8]] + [12 * d[0] + 4 * d[1] + 672 * x for x in d[8:]]
if __name__ == '__main__':
    F0 = rooms(X0, np.zeros(N), L0, np.ones(N)); e0 = en(F0); hd = ' '.join('%8s' % ('%s.%s' % (k, str(r)[2:])) for k, r in KIN) + '    row A    row G'
    d = X0 - X0[0]; d -= (np.round(d @ np.linalg.inv(L0))) @ L0; l = np.linalg.norm(d, axis=1); j = int(np.argsort(l)[1]); u = d[j] / l[j]
    print('two neighbors drawn together, rooms kept; distance, wall between them, light-like, plain | sums'); print('  dist   wall   light  plain | ' + hd)
    w = np.zeros(N)
    for x in (1.09, .9, .7, .5, .35, .25, .17, .12, .08, .05, .03, .02):
        X = X0.copy(); m = X0[0] + d[j] / 2; X[0] = m - u * x / 2; X[j] = m + u * x / 2 + (X0[j] - X0[0] - d[j])
        try: F = rooms(X, w, L0, np.ones(N)); w = F.w
        except Exception as e: print('%6.3f  no cells of equal room found (%s)' % (x, type(e).__name__)); continue
        q = ((F.i == 0) & (F.j == j)) | ((F.i == j) & (F.j == 0)); i = np.where(q)[0][np.argmin(F.l[q])]; D, t = table(en(F), e0)
        print('%6.3f  %5.3f %7.2f %6.2f | ' % (F.l[i], F.A[i], D[0], D[1]) + ' '.join('%8.1f' % v for v in t), flush=True)
