"""Added after the independent check: how many electron-like waves the 12 light-like and 4 plain ones bear in a LARGE foam (Kelvin's), where waves are long. Second slopes only, nets that stand still.
Along a wave the middles have one stretch and the walls another, for the free number w of each voxel lets walls slide against middles, and an even slide costs nothing.
Usage: hd_long.py endless | column N [N ..] | swell
  endless  the limit of very long waves: one voxel, its middles stretched by a n (a: three numbers, n: the way of the wave) and its walls by a n + s n n; second slopes from energies
  column   waves that fit a column of N voxels along the cube's corner line; second slopes from the slopes by formula, as in hd_springs.py
  swell    all lengths alike, and what a push from outside does"""
from hd_lib import *
import sys
from scipy.linalg import eigh
KIN = [('A', .3), ('A', .5), ('A', .812), ('G', .3), ('G', .5), ('G', .703)]; nm = ['%s.%s' % (k, str(r)[2:]) for k, r in KIN]; ROWS = [('A', .812), ('G', .703)]
A0 = 2 ** (1 / 3); PRIM = A0 / 2 * np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1.]])

class Stretched(Foam):
    """one voxel of Kelvin's foam; middles x + a (n.x), walls x + a (n.x) + s n (n.x)"""
    def __init__(s, n, a, st, rng=2):
        n = np.array(n, float); n /= np.linalg.norm(n); a = np.array(a, float); s.full = None
        Foam.__init__(s, np.zeros((1, 3)), np.zeros(1), PRIM + np.outer(PRIM @ n, a), rng)
        X = s.P @ np.linalg.inv(s.L) @ PRIM; s.full = -st * (1 + a @ n) * (X @ n) ** 2; q, W = s.P[s.T], s.full[s.T]
        b = .5 * ((q[:, 1:] ** 2).sum(2) - (q[:, :1] ** 2).sum(2) - W[:, 1:] + W[:, :1]); s.y = np.linalg.solve(s.D, b[..., None])[..., 0]; s.measure(); s.want = abs(np.linalg.det(PRIM + np.outer(PRIM @ n, a + st * n)))
    def measure(s):
        if s.full is None: return Foam.measure(s)
        d = s.P[s.c] - s.P[s.a]; s.l = np.linalg.norm(d, axis=1); s.u = d / s.l[:, None]; y = s.y
        s.A = .5 * np.bincount(s.pw, (np.cross(y[s.pv] - y[s.pv[0]], y[s.pn] - y[s.pv[0]]) * s.u[s.pw]).sum(1), s.m); s.hi = s.hj = (s.l ** 2 + s.full[s.a] - s.full[s.c]) / (2 * s.l)
        s.V = np.array([2 * (s.A * s.hi).sum() / 3]); s.le = np.linalg.norm(y[s.tv[:, 0]] - y[s.tv[:, 1]], axis=1)
        s.cr = np.cross(s.P[s.tp[:, 1]] - s.P[s.tp[:, 0]], s.P[s.tp[:, 2]] - s.P[s.tp[:, 0]]); s.ar = .5 * np.linalg.norm(s.cr, axis=1); s.K = s.le / s.ar
def borne(D, H, keep):
    """the most electron-like waves with second slopes H that the hold D bears, and the way in which it gives"""
    x, v = eigh(H[np.ix_(keep, keep)], D[np.ix_(keep, keep)]); return (-1 / x[0] if x[0] < 0 else np.inf), v[:, 0]
def endless(n, m=8, d=.01, lines=False):
    def en(p):
        F = Stretched(n, p[:3], p[3]); assert abs(F.V[0] - F.want) < 1e-9, (F.V, F.want); ks = grid(m, F.L)
        return np.array([F.lightbest(ks, tol=1e-10) if lines else F.light(ks), F.plain(ks)] + [F.sea(ks, *k) for k in KIN] + [F.sea(ks, *k, row=ROW, nq=4) for k in ROWS])
    e = np.eye(4) * d; z = en(np.zeros(4)); H = np.zeros((len(z), 4, 4)); one = [(en(x), en(-x)) for x in e]
    for i in range(4):
        H[:, i, i] = (one[i][0] + one[i][1] - 2 * z) / d ** 2
        for j in range(i): H[:, i, j] = H[:, j, i] = (en(e[i] + e[j]) + en(-e[i] - e[j]) - en(e[i] - e[j]) - en(e[j] - e[i])) / (4 * d ** 2)
    return z, H
if __name__ == '__main__':
    part = sys.argv[1]
    if part == 'endless':
        print('electron-like waves borne in the limit of very long waves; both free, and with every wall halfway between two middles (w alike)')
        print('%-34s' % 'way of the wave, light as' + ' '.join('%7s' % x for x in nm) + '  |  halfway ' + ' '.join('%7s' % x for x in nm) + '  | rows: hold over 672')
        for lines in (False, True):
            for w, n in (("cube's edge", (1, 0, 0)), ('diagonal of a face', (1, 1, 0)), ("cube's corner", (1, 1, 1))):
                z, H = endless(n, lines=lines); D = 12 * H[0] + 4 * H[1]; a = [borne(D, h, range(4)) for h in H[2:]]; b = [borne(D, h, range(3))[0] for h in H[2:]]
                print('%-34s' % (w + (', whole lines' if lines else ', springs')) + ' '.join('%7.1f' % x[0] for x in a[:6]) + '  |          ' + ' '.join('%7.1f' % x for x in b[:6]) + '  | %.0f %.0f times' % (672 / a[6][0], 672 / a[7][0]), flush=True)
                if n == (1, 1, 1):
                    q = np.array(n) / 3 ** .5
                    for c in (0, 2, 5): v = a[c][1]; l = v[:3] @ q; print('      it gives at %s: middles stretch by %.2f of what the walls do, sideways part %.0e' % (nm[c], l / (l + v[3]), np.linalg.norm(v[:3] - l * q) / abs(l + v[3])))
    if part == 'column':
        for N in map(int, sys.argv[2:]):
            _, L1 = abc(1.); X = np.arange(N)[:, None] * L1[2]; L = np.array([L1[0], L1[1], N * L1[2]]); rng = (4, 4, max(1, int(np.ceil(4 / N)))); ks = grid((6, 6, max(1, round(9 / N))), L); d = .004
            f = {'light': lambda F: F.light(ks, grad=True)[1], 'plain': lambda F: F.plain(ks, grad=True)[1], **{x: (lambda F, k=k: F.sea(ks, *k, grad=True)[1]) for x, k in zip(nm, KIN)}}; H = {k: np.zeros((4, N, 4)) for k in f}
            for b in range(4):
                g = []
                for sg in (1, -1):
                    Y, w = X.copy(), np.zeros(N)
                    if b < 3: Y[0, b] += sg * d
                    else: w[0] += sg * d
                    F = Foam(Y, w, L, rng); g.append({k: c(F) for k, c in f.items()})
                for k in f: H[k][b] = np.c_[g[0][k][0] - g[1][k][0], g[0][k][1] - g[1][k][1]] / (2 * d)
            out = []
            for h in range(1, N // 2 + 1):
                ph = np.exp(2j * np.pi * h * np.arange(N) / N); M = {k: np.einsum('bjc,j->bc', v, ph).conj() for k, v in H.items()}; M = {k: (v + v.conj().T) / 2 for k, v in M.items()}; D = 12 * M['light'] + 4 * M['plain']
                out.append([borne(D, M[x], range(4))[0] for x in nm])
            out = np.array(out); print('column of %2d along the corner, longest wave %.1f voxel widths: ' % (N, N * L1[2, 2]) + ' '.join('%7.1f' % v for v in out[0]) + '   the softest of all %d: ' % len(out) + ' '.join('%6.1f' % v for v in out.min(0)), flush=True)
    if part == 'swell':
        print('all lengths by the same factor: second slope for ln(length) a voxel, over 12 and 4 and 24; the same if each energy goes as one over the length, that is its level itself; the push outward')
        def en(x): F = Foam(np.zeros((1, 3)), np.zeros(1), PRIM * np.exp(x), 2); ks = grid(8, F.L); return np.array([F.light(ks), F.plain(ks)] + [F.sea(ks, *k) for k in KIN])
        d = 1e-2; a, z, b = en(d), en(0.), en(-d); s1, s2 = (a - b) / (2 * d), (a + b - 2 * z) / d ** 2; hold = lambda v: 12 * v[0] + 4 * v[1]
        for i, x in enumerate(nm):
            v2 = lambda v, n=24: hold(v) + n * v[2 + i]; vol2 = (s2 - 3 * s1) / 9                            # against room, in units of one room: E'' of V from slopes in ln(length)
            e2 = lambda n: hold(vol2) + n * vol2[2 + i]; push = -(hold(s1) + 24 * s1[2 + i]) / 3
            print('%-5s level of the 24 and the hold %+7.1f   second slope against room %+7.1f, 4/9 of the level %+7.1f; even swelling bears %5.1f; outward push %+6.1f, second slope with that push held %+6.1f' % (x, v2(z), e2(24), 4 / 9 * v2(z), -hold(vol2) / vol2[2 + i], push, e2(24)))
