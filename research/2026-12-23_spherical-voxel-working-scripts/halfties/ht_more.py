"""Three and four electrons (added 2026-12-26 after the independent check of section 9CV, which found it: H2 on its list). If ends exclude, a minus put in by hand for each trade makes them share, and with steps
of plus sign no move then counts against another: all spins alike have to lie lowest. Two electrons on ties pass that. Do three and four?
Three electrons need a line that comes in from outside: one lit wall that stands still, at the voxel farthest from the first.
Use: ht_more.py size make electrons draws     make A or B (ht_common.py), or X: ends without halves that exclude, the control     ht_more.py table"""
from ht_common import *
class Bare:
    """lines without halves; each electron carries its spin along. exclude: a minus for every electron that a step passes in the row of voxels"""
    def __init__(s, F, ne):
        s.st = {}; s.F = F
        for n in places(F.V, ne):
            on = [v for v in range(F.V) if n[v]]
            for l in F.patterns(n):
                for u in range(2**ne): s.st[l, tuple((v, u >> k & 1) for k, v in enumerate(on))] = len(s.st)
        s.D = len(s.st)
    def H(s, g, w, exclude=True):
        F = s.F; r, c, x = [], [], []
        for (l, on), o in s.st.items():
            for q, (i, j, k) in enumerate(F.se): r.append(s.st[l ^ 1 << F.wi[i, j] ^ 1 << F.wi[i, k] ^ 1 << F.wi[j, k], on]); c.append(o); x.append(-g[q])
            for k, (i, j) in enumerate(F.w):
                at = dict(on)
                if (i in at) == (j in at): continue
                a, b = (i, j) if i in at else (j, i); new = tuple(sorted([(b if v == a else v, u) for v, u in on])); r.append(s.st[l ^ 1 << k, new]); c.append(o); x.append(-w[k]*((-1)**sum(i < v < j for v in at) if exclude else 1))
        return sp.csr_matrix((x, (r, c)), shape=(s.D, s.D))
    def alike(s): return sp.diags([float(len({u for _, u in on}) == 1) for _, on in s.st])                 # states with every spin up or every spin down
def low(H):
    if H.shape[0] < 1500: return np.linalg.eigvalsh(H.toarray())[0]
    return sl.eigsh(H, k=1, which='SA', v0=np.random.default_rng(3).normal(size=H.shape[0]).astype(H.dtype), tol=1e-9, ncv=40, return_eigenvectors=False)[0]
if __name__ == '__main__' and sys.argv[1] != 'table':
    size, make, ne, draws = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); F = Foam(size, 'B' if make == 'X' else make); ext = {v: () for v in range(size)}
    if ne % 2: far = max(range(1, size), key=lambda v: np.linalg.norm(F.P[v]-F.P[0])); u = F.P[far]-F.P[0]; ext[far] = (max((p for p in range(Z) if p not in F.lp[far]), key=lambda q: U[q]@u),)
    F = Foam(size, 'B' if make == 'X' else make, ext); top = ne/2*(ne/2+1); rows = []
    if make == 'X': B = Bare(F, ne); al = B.alike(); D = B.D
    else: F.space(places(size, ne)).build(); S2 = sum(x.getH()@x for x in F.spins()).tocsr(); D = F.D
    for d in range(draws):
        rng = np.random.default_rng([154, size, ne, d]); g = rng.uniform(.5, 1.5, len(F.se)); w = rng.uniform(.5, 1.5, len(F.w))
        for st in (3., 10., 30.):
            row = dict(size=size, make=make, electrons=ne, draw=d, steps=st)
            for name, extra in (('as it is', False), ('extra minus', True)):
                H = B.H(g, st*w, exclude=not extra) if make == 'X' else F.H(g, st*w, extra=extra)
                if make == 'X': q = low(H+100*st*(sp.identity(D)-al))                                     # only states with all spins alike (steps never turn a spin)
                else: q = low(H+100*st*(top*sp.identity(D)-S2))
                row[name] = float(q-low(H))
            rows.append(row)
    for st in (3., 10., 30.):
        r = [x for x in rows if x['steps'] == st]; ex = [x['extra minus'] for x in r]; a = [x['as it is'] for x in r]
        print('%d voxels, make %s, %d electrons, %d states, steps %2.0f: all spins alike lie above the lowest by %.3f to %.3f as it is, by %.3f to %.3f with an extra minus; lowest then in %d of %d' % (size, make, ne, D, st, min(a), max(a), min(ex), max(ex), sum(x < 1e-6 for x in ex), len(r)), flush=True)
    save('more_%d%s_%d' % (size, make, ne), rows)
elif __name__ == '__main__':
    al = [x for f in sorted(os.listdir(OUT)) if f.startswith('more_') and f.endswith('.json') for x in json.load(open(os.path.join(OUT, f)))]
    for ne in (2, 3, 4):
        for make in 'XAB': r = [x['extra minus'] for x in al if x['electrons'] == ne and x['make'] == make]; print('%d electrons, %s: all spins alike lowest with an extra minus in %d of %d; else above by %.2f to %.2f ring moves' % (ne, {'X': 'ends that exclude'}.get(make, 'ties of make '+make), sum(x < 1e-6 for x in r), len(r), min(r), max(r)))
