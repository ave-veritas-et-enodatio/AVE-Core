"""What ties inside the voxels cost. Use: ht_price.py crowd make draws | ht_price.py firm make | ht_price.py even make draws
crowd (Q1860, second part): four voxels round a corner, six more lines through every voxel: how much of the bare lines' ring energy is left?
firm (Q1861): the ring current makes ties across walls. How firm must ties inside voxels be to pay for the ring energy they cost?
even (Q1862): six voxels, a cost at random for every voxel and every set of lit walls: at which spread is half of the remaining ring energy gone?"""
from ht_common import *
import scipy.linalg as la
from math import comb
import time
what, make = sys.argv[1], sys.argv[2]; t0 = time.time(); HOP = 1.054571817e-34*299792458/(2*3.5e-29); RING = (92000., 99000.); LOWER = (40000., 63000.)
class Rings:
    """all ring moves of a piece without electrons, applied one after the other to a state and never written out: for voxels with many states"""
    def __init__(s, F):
        s.F, s.blocks, s.at, s.D = F, [], {}, 0
        for l in F.patterns((0,)*F.V):
            A = [F.lit(l, v) for v in range(F.V)]; d = tuple(F.T.dim(a) for a in A); s.at[l] = (s.D, d, A); s.D += int(np.prod(d))
        for l, (o, d, A) in s.at.items():
            for i, j, k in F.se:
                ws = (F.wi[i, j], F.wi[i, k], F.wi[j, k]); m = l ^ (1 << ws[0]) ^ (1 << ws[1]) ^ (1 << ws[2])
                if m < l: continue
                ac, be, df = [F.W[w] if m >> w & 1 else F.W[w].conj() for w in ws]; two = F.T.two
                X = np.einsum('BabA,ac,be->BceA', two(A[i], F.pt[i, j], F.pt[i, k]), ac, be); Y = two(A[j], F.pt[j, i], F.pt[j, k]); K = np.einsum('EefF,df->EedF', two(A[k], F.pt[k, i], F.pt[k, j]), df)
                s.blocks.append((o, d, s.at[m][0], s.at[m][1], (i, j, k), X, Y, K))
    def __call__(s, x):
        x = x.ravel(); y = np.zeros(s.D, complex)
        for o, d, on, dn, (i, j, k), X, Y, K in s.blocks:
            r = [v for v in range(s.F.V) if v not in (i, j, k)]; new = [dn[i], dn[j], dn[k]]+[d[v] for v in r]; back = np.argsort([i, j, k]+r)
            v = x[o:o+int(np.prod(d))].reshape(d).transpose([i, j, k]+r)
            t = np.tensordot(X, v, (3, 0)); t = np.tensordot(Y, t, ((1, 3), (1, 3))); t = np.tensordot(K, t, ((1, 2, 3), (3, 1, 4)))         # B c e D F r; C d B e F r; E C B r
            y[on:on+int(np.prod(dn))] -= t.transpose([2, 1, 0]+list(range(3, t.ndim))).reshape(new).transpose(back).ravel()
            v = x[on:on+int(np.prod(dn))].reshape(dn).transpose([i, j, k]+r)
            t = np.tensordot(X.conj(), v, (0, 0)); t = np.tensordot(Y.conj(), t, ((0, 1), (3, 0))); t = np.tensordot(K.conj(), t, ((0, 1, 2), (4, 2, 0)))   # c e A C E r; d D e A E r; F D A r
            y[o:o+int(np.prod(d))] -= t.transpose([2, 1, 0]+list(range(3, t.ndim))).reshape([d[i], d[j], d[k]]+[d[v] for v in r]).transpose(back).ravel()
        return y
def low(op):
    if op.D < 200: return np.linalg.eigvalsh(np.array([op(e) for e in np.eye(op.D)]).T)[0]
    return sl.eigsh(sl.LinearOperator((op.D,)*2, matvec=op, dtype=complex), k=1, which='SA', v0=np.random.default_rng(0).normal(size=op.D).astype(complex), tol=1e-5, ncv=16)[0][0]
if what == 'crowd':
    F = Foam(4, make).space([(0,)*4]).build(steps=False); alone = sl.eigsh(F.H(), k=1, which='SA')[0][0] if F.D > 20 else np.linalg.eigvalsh(F.H().toarray())[0]; same = low(Rings(Foam(4, make)))
    assert abs(alone-same) < 1e-9, (alone, same)                                # the two ways of writing the ring moves agree
    rng = np.random.default_rng([1860, ord(make)]); left = []; states = []; T = F.T
    for _ in range(int(sys.argv[3])):
        F = Foam(4, make, {v: tuple(sorted(int(p) for p in rng.choice([p for p in range(Z) if p not in F.lp[v]], 6, replace=False))) for v in range(4)}); F.T = T; op = Rings(F); left.append(-low(op)/4); states.append(op.D)
    print('make %s, six more lines through each of four voxels, %d draws, up to %d states: ring energy left %.4f (%.4f to %.4f); without them %.4f | %.0f s' % (make, len(left), max(states), np.mean(left), min(left), max(left), -alone/4, time.time()-t0)); save('crowd_'+make, dict(left=left, alone=-alone/4, states=states))
if what == 'firm':
    # in a vacuum full of rings a voxel without an electron has any even set of walls lit, all alike likely; its halves are tied to those beyond the walls and stand in no fixed way to each other
    rng = np.random.default_rng([1861, ord(make)]); pairs = [weight(make, a, b) for a, b in itertools.combinations(range(Z), 2)]; w = np.mean(pairs); gain = {}
    for n, k in ((2, 91), (4, 60), (6, 40), (8, 20), (10, 6), (12, 2)):
        sets = list(itertools.combinations(range(Z), n)); g = []
        for q in rng.permutation(len(sets))[:k]:
            H = tie_energy(make, sets[q]); e = np.linalg.eigvalsh(H.toarray())[0] if n < 9 else sl.eigsh(H, k=1, which='SA', tol=1e-7)[0][0]; g.append((H.diagonal().real.mean()-e)/w)
        gain[n] = float(np.mean(g))
    N = {n: comb(Z, n) for n in gain}; g = sum(N[n]*gain[n] for n in gain)/(sum(N.values())+1); left = np.mean(json.load(open(os.path.join(OUT, 'crowd_%s.json' % make)))['left'])      # + 1: the voxel with no wall lit
    f = lambda R: [(1-left)*r/g for r in R]; a, b = f(RING), f(LOWER)
    print('make %s: a voxel wins %.2f mean ties by tying its halves inside (by number of halves: %s); %.3f of the ring energy is left. Level at a mean tie of %.0f to %.0f J, %.0f to %.0f times 903 J' % (make, g, {n: round(x, 2) for n, x in gain.items()}, left, *a, a[0]/2/HOP, a[1]/2/HOP), end='')
    print('; with the lower ring energy of the independent check, 40,000 to 63,000 J, %.0f to %.0f times | %.0f s' % (b[0]/2/HOP, b[1]/2/HOP, time.time()-t0)); save('firm_'+make, dict(gain=g, by_halves=gain, left=left, joules=a, times=[x/2/HOP for x in a], joules_lower=b, times_lower=[x/2/HOP for x in b]))
if what == 'even':
    F = Foam(6, make).space([(0,)*6]).build(steps=False); H = F.H().toarray(); e0 = np.linalg.eigvalsh(H)[0]; S = [.02, .05, .1, .2, .3, .5, 1., 2.]; n = int(sys.argv[3]); left = np.zeros((n, len(S)))
    for d in range(n):
        rng = np.random.default_rng([1862, ord(make), d]); cost = {}; c = np.zeros(F.D)
        for (l, _), (o, ds, A) in F.S.items(): c[o:o+int(np.prod(ds))] = sum(cost.setdefault((v, A[v]), rng.normal()) for v in range(6))
        for k, s in enumerate(S): v = la.eigh(H+np.diag(s*c), subset_by_index=[0, 0])[1][:, 0]; left[d, k] = (v.conj()@H@v).real/e0
    m = left.mean(0); k = int(np.argmax(m < .5)); half = float(np.exp(np.interp(.5, [m[k], m[k-1]], np.log([S[k], S[k-1]])))) if m[-1] < .5 else float('nan')
    print('make %s, six voxels, %d draws: share of the ring energy that stays, by spread of a voxel\'s cost: %s; half of it at a spread of %.3f of a bare ring move, %.0f J | %.0f s' % (make, n, {s: round(float(x), 3) for s, x in zip(S, m)}, half, half*17.7*HOP, time.time()-t0)); save('even_'+make, dict(spread=S, stays=m, least=left.min(0), most=left.max(0), half=half))
