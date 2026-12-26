"""Do two electrons share or exclude, read from the number of states that lie lowest when steps are strong.
Use: ht_count.py size make first last [other lines through every voxel]     Q1863, Q1864, Q1866 (draws first to last-1, steps ten times the ring moves)
     ht_count.py walk size                                                   Q1867, make B: does one electron's every step pull the same way?"""
from ht_common import *
import time
t0 = time.time()
def leads_out(F, ext):
    """one more line, from the voxel farthest from voxel 0 through the free port that points away most: an electron alone needs somewhere for its line to go"""
    far = max(range(1, F.V), key=lambda v: np.linalg.norm(F.P[v]-F.P[0])); u = F.P[far]-F.P[0]; p = max((p for p in range(Z) if p not in F.lp[far] and p not in ext[far]), key=lambda q: U[q]@u)
    return {v: tuple(sorted(ext[v]+((p,) if v == far else ()))) for v in range(F.V)}
def low(H, k): return lowest(H, k, True) if H.shape[0] < 1500 else (lambda r: (r[0], r[1]))(lowest_firm(H, k))
def lowest_firm(H, k):
    """the k lowest states one after the other, each with all before it taken out, so that copies of one level can not hide
    (put right 2026-12-26, 13:10Z, after the independent check: a single search with a wide space, as this stood, can miss a copy)"""
    n = H.shape[0]; V = np.zeros((n, 0), complex); up = None
    for i in range(k):
        op = H if i == 0 else sl.LinearOperator((n, n), matvec=lambda x: H@x.ravel()+up*(V@(V.conj().T@x.ravel())), dtype=complex)
        e, v = sl.eigsh(op, k=1, which='SA', v0=np.random.default_rng(i).normal(size=n).astype(complex), tol=1e-9, ncv=32); up = up or 4*abs(e[0]); V = np.linalg.qr(np.column_stack([V, v]))[0]
    e, u = np.linalg.eigh(V.conj().T@(H@V)); return e, V@u
if sys.argv[1] == 'walk':
    size = int(sys.argv[2]); F = Foam(size, 'B'); F.ext = leads_out(F, {v: () for v in range(F.V)}); F.space(places(size, 1)).build(); rows = {}
    for t in (1., 10.):
        for sg in (1, -1): e = lowest(F.H(1., sg*t), 1)[0]; a = lowest(F.H(1., sg*t, absolute=True), 1)[0]; rows['%g' % (sg*t)] = (e, a, e/a)
    print('make B, %d voxels, one electron on the move, %d states: lowest level as a share of what all signs alike would give, by strength of steps: %s | %.0f s' % (size, F.D, {k: round(float(r[2]), 4) for k, r in rows.items()}, time.time()-t0)); save('walk_%d' % size, rows); sys.exit()
size, make, d0, d1 = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); other = int(sys.argv[5]) if len(sys.argv) > 5 else 0; rows = []; T = Ties(make); F = None
for d in range(d0, d1):
    rng = np.random.default_rng([1863, size, ord(make), other, d]); G = Foam(size, make)
    if other or F is None:
        ext = {v: tuple(sorted(int(p) for p in rng.choice([p for p in range(Z) if p not in G.lp[v]], other, replace=False))) if other else () for v in range(G.V)}
        F = Foam(size, make, ext); F.T = T; F.space(places(size, 2)).build(); S = F.spins() if make in 'AB' else None; O = Foam(size, make, leads_out(F, ext)); O.T = T; O.space(places(size, 1)).build()
    g = rng.uniform(.5, 1.5, len(F.se)); w = 10*rng.uniform(.5, 1.5, len(F.w))
    for sg in ((1, -1) if not other else (1,)):
        e = low(O.H(g, sg*w), 6)[0]; gap = next(x-e[0] for x in e if x-e[0] > 1e-6); r = dict(draw=d, sign=sg, copies=int((e-e[0] < 1e-6).sum()), gap=gap)      # in a crowd make A has the electron's level four times over, not twice
        for name, ex in (('as_is', False), ('extra', True)):
            e, v = low(F.H(g, sg*w, extra=ex), 5); r[name] = [float(x-e[0]) for x in e]; r[name+'_count'] = int((e-e[0] < .8*gap).sum())
            if S: r[name+'_spin'] = float(sum(np.linalg.norm(M@v[:, 0])**2 for M in S))
        rows.append(r)
want = {'A': (1, 3), 'B': (1, 3), 'C': (3, 1)}[make]; ok = [r['as_is_count'] == want[0] and r['extra_count'] == want[1] for r in rows]; f = lambda k: sorted({r[k] for r in rows})
print('%d voxels, make %s%s, draws %d to %d, two electrons %d states: count as it is %s, with an extra minus %s; %d of %d with %d and %d' % (size, make, ', %d other lines at each' % other if other else '', d0, d1-1, F.D, f('as_is_count'), f('extra_count'), sum(ok), len(ok), *want), end='')
if S: print('; S(S+1) of the lowest as it is %s, with the extra minus %s' % (sorted({round(r['as_is_spin'], 3) for r in rows}), sorted({round(r['extra_spin'], 3) for r in rows})), end='')
print(' | %.0f s' % (time.time()-t0), flush=True); save('count_%d%s_%d_%d' % (size, make, other, d0), rows)
