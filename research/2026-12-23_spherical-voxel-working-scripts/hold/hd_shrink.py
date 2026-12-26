"""One voxel made smaller in a box of 16 cells of Kelvin's foam. 'still': its neighbors keep their middles and their w. 'free': at each size the least energy over all else.
The sum of 12 light-like waves (whole lines), 4 plain and n electron-like, in beats for the whole box, from the even foam. Usage: hd_shrink.py still | free KIND TIE [n] | back KIND TIE t,t | low KIND TIE file widths [widths] | exact KIND TIE file widths
Remark of 2026-12-26: the searches in out/shrink_free.txt and out/shrink_exact.txt were made while the light part of hd_lib.py dropped loops that shake very hard. That part is mended now and the searches
were not made again. The energies of all 97 saved states with the mended part are in out/states_mended.txt; the box is small as well (hd_long.py)."""
from hd_lib import *
import sys, time
from scipy.optimize import minimize
from scipy.linalg import null_space
X0, L0 = bcc(2); KS = grid(2, L0); N = 16
X0 = X0 + 4e-3 * np.random.default_rng(7).normal(size=X0.shape)         # a trace of disorder, so that no four voxels sit on one circle
def total(X, w, kind, r, n=24, row=None, grad=False, z0=None, best=False, nl=12):
    F = Foam(X, w, L0)
    if best or z0 is None or len(z0) != F.nt:
        el = F.lightbest(KS, tol=1e-6, it=60, grad=grad)
    else: el = F.lightw(KS, tol=1e-7, it=60, grad=grad, z0=z0)
    pl = F.plain(KS, grad=grad); se = F.sea(KS, kind, r, row=row, grad=grad, nq=4)
    if not grad: return nl * el + 4 * pl + n * se, F, (el, pl, se)
    g = [nl * a + 4 * b + n * c for a, b, c in zip(el[1], pl[1], se[1])]
    return nl * el[0] + 4 * pl[0] + n * se[0], g[0], g[1], F, (el[0], pl[0], se[0])
def still():
    ks = KS; F0 = Foam(X0, np.zeros(N), L0); e0 = [F0.lightbest(ks), F0.plain(ks)] + [F0.sea(ks, k, r) for k, r in (('A', .812), ('A', .5), ('A', .3), ('G', .703), ('G', .5), ('G', .3))]
    print('neighbors still; box of 16; room of the small one, its width, one light-like, one plain; then 12 + 4 + 24 for each tie'); print('  room   width   light  plain |    A.81     A.5     A.3    G.70     G.5     G.3')
    l1 = np.sqrt(3) / 2 * 2 ** (1 / 3)
    for t in [0, .1, .2, .3, .4, .45, .5, .55, .6, .65, .7, .75, .8, .85, .9, .93, .95, .965, .975]:
        w = np.zeros(N); w[0] = -t * l1 ** 2; X = X0
        F = Foam(X, w, L0); v = F.V[0]
        if v <= 0: break
        e = [F.lightbest(ks), F.plain(ks)] + [F.sea(ks, k, r) for k, r in (('A', .812), ('A', .5), ('A', .3), ('G', .703), ('G', .5), ('G', .3))]; d = np.subtract(e, e0)
        print('%6.4f  %.3f %7.2f %6.2f |' % (v, v ** (1 / 3), d[0], d[1]) + ' '.join('%7.1f' % (12 * d[0] + 4 * d[1] + 24 * x) for x in d[2:]), flush=True)
def free(kind, r, n=24):
    row = ROW if n > 100 else None; t0 = time.time()
    e0, F, p0 = total(X0, np.zeros(N), kind, r, n, row, best=True); print('%s %.3f, %d electron-like: even foam %.2f beats for 16' % (kind, r, n, e0), flush=True)
    X, w = X0.copy(), np.zeros(N); st = {}; out = []
    print('  room   width   energy  | light  plain   sea |walls of the small one, steps, seconds, its neighbors: smallest room', flush=True)
    for v in (.85, .7, .55, .43, .33, .25, .18, .13, .09, .06, .04, .025, .015, .008, .004):
        kap = 200 / v ** 2
        w = w.copy(); 
        # start: shrink by w alone
        for _ in range(40):
            F = Foam(X, w, L0); 
            if abs(F.V[0] / v - 1) < .02: break
            a, b = F.dV(); w[0] += np.clip((v - F.V[0]) / b[0, 0], -.15, .15)
        st['z'] = None; st['bad'] = 0
        def f(q):
            Xq = q[:3 * N].reshape(N, 3); wq = q[3 * N:]
            try: e, gx, gw, F, p = total(Xq, wq, kind, r, n, row, grad=True, z0=st['z'])
            except (AssertionError, KeyError, np.linalg.LinAlgError, ValueError): st['bad'] += 1; return 1e4, np.zeros_like(q)
            if (F.V <= 0).any(): return 1e4, np.zeros_like(q)
            a, b = F.dV_one(0); d = F.V[0] - v
            return e - e0 + .5 * kap * d * d, np.r_[(gx + kap * d * a).ravel(), gw + kap * d * b]
        o = minimize(f, np.r_[X.ravel(), w], jac=True, method='L-BFGS-B', options=dict(maxiter=int(st.get('mi', 30)), maxcor=20, ftol=1e-7))
        X, w = o.x[:3 * N].reshape(N, 3), o.x[3 * N:]; e, F, p = total(X, w, kind, r, n, row, best=True); d = np.subtract(p, p0); i = (F.i == 0) | (F.j == 0)
        out.append((F.V[0], e - e0)); np.savez('out/path_%s%s_%d_%02d.npz' % (kind, str(r)[2:], n, len(out)), X=X, w=w, e=e - e0, V=F.V)
        print('%6.4f  %.3f %8.1f  | %6.2f %5.2f %6.2f | %d %d %.0f %.2f %s' % (F.V[0], F.V[0] ** (1 / 3), e - e0, *d, i.sum(), o.nit, time.time() - t0, np.sort(F.V)[1], 'bad %d' % st['bad'] if st['bad'] else ''), flush=True)
        if e - e0 < -600: break
def back(kind, r, ts, n=24):
    """start from the shape a shrunk voxel has while its neighbors stand still (it has lost its six square walls), then let all else give way at that size"""
    e0, F, p0 = total(X0, np.zeros(N), kind, r, n, best=True); l1 = np.sqrt(3) / 2 * 2 ** (1 / 3)
    for t in ts:
        w = np.zeros(N); w[0] = -t * l1 ** 2; F = Foam(X0, w, L0); v = F.V[0]; kap = 200 / v ** 2; t0 = time.time()
        def f(q):
            try: e, gx, gw, F, p = total(q[:3 * N].reshape(N, 3), q[3 * N:], kind, r, n, grad=True)
            except (AssertionError, KeyError, np.linalg.LinAlgError, ValueError): return 1e4, np.zeros_like(q)
            if (F.V <= 0).any(): return 1e4, np.zeros_like(q)
            a, b = F.dV_one(0); d = F.V[0] - v; return e - e0 + .5 * kap * d * d, np.r_[(gx + kap * d * a).ravel(), gw + kap * d * b]
        s0 = total(X0, w, kind, r, n, best=True)[0] - e0
        o = minimize(f, np.r_[X0.ravel(), w], jac=True, method='L-BFGS-B', options=dict(maxiter=25, maxcor=20, ftol=1e-7)); X, w = o.x[:3 * N].reshape(N, 3), o.x[3 * N:]
        e, F, p = total(X, w, kind, r, n, best=True); d = np.subtract(p, p0); i = (F.i == 0) | (F.j == 0); np.savez('out/back_%s%s_%02d.npz' % (kind, str(r)[2:], round(100 * t)), X=X, w=w, e=e - e0, V=F.V)
        print('%s.%s from still: %.4f  %.3f  still %8.1f  given way %8.1f | %6.2f %5.2f %6.2f | walls %d, %d steps, %.0f s, smallest neighbor %.2f' % (kind, str(r)[2:], F.V[0], F.V[0] ** (1 / 3), s0, e - e0, *d, i.sum(), o.nit, time.time() - t0, np.sort(F.V)[1]), flush=True)
def low(kind, r, start, targets, n=24, steps=20):
    """from a foam whose small voxel has already lost walls (a file of 'back'), to other sizes; the loops' shaking is carried over from step to step"""
    e0, F, p0 = total(X0, np.zeros(N), kind, r, n, best=True); q0 = np.load(start); mem = {}
    def run(F, grad, it=40):
        z = np.array([mem.get(b, .1) for b in F.bk]); E, th, k = F.lightw(KS, tol=1e-6, it=it, full=True, z0=z); mem.update(zip(F.bk, np.minimum(th, 60.)))
        return F.lightw(KS, tol=1e-6, it=4, grad=True, z0=np.minimum(th, 60.)) if grad else E
    for road in targets:
        X, w = q0['X'].copy(), q0['w'].copy()
        for wd in road:
            v = wd ** 3; kap = 200 / v ** 2; t0 = time.time(); mem.clear()
            for _ in range(60):
                F = Foam(X, w, L0); rat = F.V[0] / v
                if abs(rat - 1) < .02: break
                a, b = F.dV_one(0); w[0] += np.clip((v - F.V[0]) / b[0], -.05, .05)
            F = Foam(X, w, L0); E, th, k = F.lightw(KS, tol=1e-6, it=80, full=True); mem.update(zip(F.bk, np.minimum(th, 60.)))
            def f(q):
                try:
                    F = Foam(q[:3 * N].reshape(N, 3), q[3 * N:], L0)
                    if (F.V <= 0).any(): return 1e4, np.zeros_like(q)
                    el, pl, se = run(F, True), F.plain(KS, grad=True), F.sea(KS, kind, r, grad=True)
                except (AssertionError, KeyError, np.linalg.LinAlgError, ValueError): return 1e4, np.zeros_like(q)
                gx, gw = (12 * a + 4 * b + n * c for a, b, c in zip(el[1], pl[1], se[1])); a, b = F.dV_one(0); d = F.V[0] - v
                return 12 * el[0] + 4 * pl[0] + n * se[0] - e0 + .5 * kap * d * d, np.r_[(gx + kap * d * a).ravel(), gw + kap * d * b]
            o = minimize(f, np.r_[X.ravel(), w], jac=True, method='L-BFGS-B', options=dict(maxiter=steps, maxcor=20, ftol=1e-7)); X, w = o.x[:3 * N].reshape(N, 3), o.x[3 * N:]
            F = Foam(X, w, L0); el = min(F.lightbest(KS, tol=1e-6, it=60), run(F, False, 100)); p = (el, F.plain(KS), F.sea(KS, kind, r)); d = np.subtract(p, p0); e = 12 * d[0] + 4 * d[1] + n * d[2]; i = (F.i == 0) | (F.j == 0)
            np.savez('out/low_%s%s_%03d.npz' % (kind, str(r)[2:], round(1000 * wd)), X=X, w=w, e=e, V=F.V)
            print('%s.%s lower valley: %.4f  %.3f  %8.1f | %6.2f %5.2f %6.2f | walls %d, %d steps, %.0f s, smallest neighbor %.2f, walls in the box %d' % (kind, str(r)[2:], F.V[0], F.V[0] ** (1 / 3), e, *d, i.sum(), o.nit, time.time() - t0, np.sort(F.V)[1], F.m), flush=True)
def exact(kind, r, start, road, n=24, steps=15):
    """the same with the small voxel's room kept to the digit at every step (its w is solved for), so that no road is jumped over"""
    print('%s.%s from %s' % (kind, str(r)[2:], start), flush=True); e0, F, p0 = total(X0, np.zeros(N), kind, r, n, best=True); q0 = np.load(start); mem = {}; X, w = q0['X'].copy(), q0['w'].copy()
    def at(X, w, v):
        w = w.copy()
        for _ in range(60):
            F = Foam(X, w, L0); d = np.log(v / F.V[0]) if F.V[0] > 0 else 1.
            if abs(d) < 1e-9: return F, w
            b = F.dV_one(0)[1][0] if F.V[0] > 0 else 1.; w[0] += np.clip(d * F.V[0] / b if F.V[0] > 0 else .02, -.03, .03)
        raise ValueError('room not met')
    for wd in road:
        v = wd ** 3; t0 = time.time(); mem.clear()
        try: F, w = at(X, w, v)
        except Exception as e: print('%s.%s %.3f: no start (%s)' % (kind, str(r)[2:], wd, e), flush=True); break
        E, th, k = F.lightw(KS, tol=1e-6, it=80, full=True); mem.update(zip(F.bk, np.minimum(th, 60.))); last = [w]
        def f(q):
            try:
                F, wq = at(q[:3 * N].reshape(N, 3), np.r_[last[0][0] + q[3 * N:].mean() - last[0][1:].mean(), q[3 * N:]], v)
                if (F.V <= 0).any(): return 1e4, np.zeros_like(q)
                z = np.array([mem.get(b, .1) for b in F.bk]); E, th, k = F.lightw(KS, tol=1e-6, it=40, full=True, z0=z); mem.update(zip(F.bk, np.minimum(th, 60.)))
                el, pl, se = F.lightw(KS, tol=1e-6, it=4, grad=True, z0=np.minimum(th, 60.)), F.plain(KS, grad=True), F.sea(KS, kind, r, grad=True)
            except (AssertionError, KeyError, np.linalg.LinAlgError, ValueError): return 1e4, np.zeros_like(q)
            gx, gw = (12 * a + 4 * b + n * c for a, b, c in zip(el[1], pl[1], se[1])); a, b = F.dV_one(0); m = gw[0] / b[0]
            return 12 * el[0] + 4 * pl[0] + n * se[0] - e0, np.r_[(gx - m * a).ravel(), gw[1:] - m * b[1:]]
        try: o = minimize(f, np.r_[X.ravel(), w[1:]], jac=True, method='L-BFGS-B', options=dict(maxiter=steps, maxfun=40, maxcor=20, ftol=1e-7)); F, w = at(o.x[:3 * N].reshape(N, 3), np.r_[w[0], o.x[3 * N:]], v); X = F.X
        except Exception as e: print('%s.%s %.3f: lost (%s)' % (kind, str(r)[2:], wd, e), flush=True); break
        el = F.lightbest(KS, tol=1e-6, it=60); d = np.subtract((el, F.plain(KS), F.sea(KS, kind, r)), p0); e = 12 * d[0] + 4 * d[1] + n * d[2]; i = (F.i == 0) | (F.j == 0)
        np.savez('out/exact_%s%s_%03d.npz' % (kind, str(r)[2:], round(1000 * wd)), X=X, w=w, e=e, V=F.V)
        S = np.linalg.eigvalsh(((F.A[i] / F.A[i].sum())[:, None] * F.u[i]).T @ F.u[i]); g = F.A[i].max() / wd ** 2          # how its walls face: 1/3 each for a round voxel, 0 0 1 for a wafer
        print('%s.%s room kept: %.5f  %.3f  %8.1f | %6.2f %5.2f %6.2f | walls %d, the largest %.1f of its width squared, facing %.2f %.2f %.2f; %d steps, %.0f s, smallest neighbor %.2f' % (kind, str(r)[2:], F.V[0], wd, e, *d, (F.A[i] > 1e-4 * wd ** 2).sum(), g, *S, o.nit, time.time() - t0, np.sort(F.V)[1]), flush=True)
if __name__ == '__main__':
    if sys.argv[1] == 'still': still()
    elif sys.argv[1] == 'exact': exact(sys.argv[2], float(sys.argv[3]), sys.argv[4], [float(x) for x in sys.argv[5].split(',')])
    elif sys.argv[1] == 'low': low(sys.argv[2], float(sys.argv[3]), sys.argv[4], [[float(x) for x in y.split(',')] for y in sys.argv[5:]])
    elif sys.argv[1] == 'back': back(sys.argv[2], float(sys.argv[3]), [float(x) for x in sys.argv[4].split(',')])
    else: free(sys.argv[2], float(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 24)
