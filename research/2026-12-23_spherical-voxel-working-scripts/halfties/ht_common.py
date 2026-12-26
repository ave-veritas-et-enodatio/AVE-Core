"""Small pieces of Kelvin's foam whose lines bring half units of turning. Every wall that a line crosses has two halves, one on each side, made as a tie across the wall. Every voxel lets its halves cancel in
pairs and keeps to its lowest level (all states of that level are kept). Halves are ordinary: two of them change places with a plus, and so do charges.

Test note: research/2026-12-26_does-the-tie-between-two-half-units-make-the-minus-...-definitions-and-tests_prereg.md, lines Q1854 to Q1862.
Kelvin's voxels sit at the points of a body-centred cubic lattice (cube edge 2): 6 square walls along the edges, 8 hexagon walls along the body diagonals. Unit of strength: one ring move of a bare line."""
import itertools, json, os, sys, warnings
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
warnings.filterwarnings('ignore', category=np.exceptions.ComplexWarning if hasattr(np, 'exceptions') else np.ComplexWarning)
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'out')
SX = np.array([[0, 1], [1, 0]], complex); SY = np.array([[0, -1j], [1j, 0]]); SZ = np.diag([1., -1]).astype(complex); SIG = np.array([SX, SY, SZ]); EPS = 1j*SY
def dot(v): return np.tensordot(v, SIG, 1)
U = np.array([v for v in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]+[np.array(v)/np.sqrt(3) for v in itertools.product((1, -1), repeat=3)], float); Z = len(U)
PIECES = {4: [(0, 0, 0), (2, 0, 0), (1, 1, 1), (1, 1, -1)],                                                         # round a corner
          5: [(0, 0, 0), (2, 0, 0), (1, 1, 1), (1, 1, -1), (1, -1, 1)],                                             # two corners
          6: [(0, 0, 0), (2, 0, 0), (1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1)],                                # round a square wall
          8: [(0, 0, 0), (1, 1, 1), (2, 0, 0), (0, 2, 0), (0, 0, 2), (1, 1, -1), (1, -1, 1), (-1, 1, 1)],           # round a hexagon wall
          9: [(0, 0, 0)]+list(itertools.product((1, -1), repeat=3))}                                                # one voxel and its eight hexagon neighbors
MAKES = {'A': 'a voxel that only resists turning (plain ties, all alike)', 'B': 'plain ties, near first', 'C': 'turned ties, all alike'}
def port(v):
    v = np.asarray(v, float); k = int(np.argmin(np.linalg.norm(U-v/np.linalg.norm(v), axis=1))); assert np.allclose(U[k], v/np.linalg.norm(v)); return k
def tie(make, a, b):
    """the common state of a half at port a (first index) and one at port b"""
    if make in 'AB': return EPS/np.sqrt(2)
    d = U[b]-U[a]; return dot(d/np.linalg.norm(d))@EPS/np.sqrt(2)
def weight(make, a, b): return 1/np.sum((U[a]-U[b])**2) if make == 'B' else 1.
def wall(make, u): return (dot(u)@EPS if make == 'C' else EPS)/np.sqrt(2)
def tie_energy(make, A):
    """minus the sum of all ties between the halves at ports A, as a sparse matrix; the half at the first port is the first digit of a state"""
    n = len(A); s = np.arange(2**n); r, c, x = [], [], []
    for i in range(n):
        for j in range(i+1, n):
            K = tie(make, A[i], A[j]).ravel(); a, b = n-1-i, n-1-j; old = 2*(s >> a & 1)+(s >> b & 1); rest = s & ~(1 << a) & ~(1 << b)
            for p in range(4):
                m = K[p]*K.conj()[old]; k = abs(m) > 1e-14; r.append(rest[k] | (p >> 1) << a | (p & 1) << b); c.append(s[k]); x.append(-weight(make, A[i], A[j])*m[k])
    return sp.csr_matrix((np.concatenate(x), (np.concatenate(r), np.concatenate(c))), shape=(2**n, 2**n)) if n > 1 else sp.csr_matrix((2**n, 2**n), dtype=complex)
class Ties:
    def __init__(s, make): s.make, s.c, s.t, s.o, s.sp = make, {}, {}, {}, {}
    def st(s, A):
        """all states of the lowest level with halves at ports A (sorted), as columns"""
        k = len(A) if s.make == 'A' else A                                                                          # plain ties, all alike, do not ask where a half sits
        if k not in s.c:
            if len(A) == 0: s.c[k] = np.ones((1, 1), complex)
            else:
                e, v = np.linalg.eigh(tie_energy(s.make, A).toarray()); v = v[:, :int((e < e[0]+1e-7).sum())]
                if s.make in 'AB':                                                                                      # plain ties keep the whole spin: states that point up or down
                    m = np.array([len(A)/2-bin(i).count('1') for i in range(2**len(A))]); v = v@np.linalg.eigh(v.conj().T@(m[:, None]*v))[1]
                s.c[k] = v
        return s.c[k]
    def dim(s, A): return s.st(A).shape[1]
    def two(s, A, a, b):
        """walls at a and b change over: indices (new state, half at a, half at b, old state); a half that goes away belongs to the old state"""
        k = (A, a, b)
        if k not in s.t:
            B = tuple(sorted(set(A) ^ {a, b})); TA = s.st(A).reshape([2]*len(A)+[-1]); TB = s.st(B).conj().reshape([2]*len(B)+[-1]); com = [p for p in A if p in B]
            M = np.tensordot(TB, TA, axes=([B.index(p) for p in com], [A.index(p) for p in com])); lab = [p for p in B if p not in A]+['new']+[p for p in A if p not in B]+['old']
            s.t[k] = M.transpose([lab.index(q) for q in ('new', a, b, 'old')])
        return s.t[k]
    def one(s, A, a):
        """a half comes in at port a: indices (new state, half at a, old state)"""
        k = (A, a)
        if k not in s.o:
            B = tuple(sorted(A+(a,))); n = len(A); TA = s.st(A).reshape([2]*n+[-1]); TB = s.st(B).conj().reshape([2]*(n+1)+[-1])
            s.o[k] = np.tensordot(TB, TA, axes=([B.index(p) for p in A], list(range(n)))).transpose(1, 0, 2)
        return s.o[k]
    def spin(s, A):
        """the voxel's whole spin, three matrices between its kept states"""
        if A not in s.sp:
            V = s.st(A); n = len(A); s.sp[A] = [V.conj().T@sum(np.moveaxis(np.tensordot(S/2, V.reshape([2]*n+[-1]), axes=(1, j)), 0, j) for j in range(n)).reshape(2**n, -1) if n else np.zeros((1, 1), complex) for S in SIG]
        return s.sp[A]
class Foam:
    def __init__(s, size, make, ext=None):
        s.P = [np.array(p) for p in PIECES[size]]; s.V = len(s.P); s.T = Ties(make); s.make = make
        near = lambda i, j: sorted(abs(s.P[i]-s.P[j])) in ([1, 1, 1], [0, 0, 2])
        s.w = [(i, j) for i in range(s.V) for j in range(i+1, s.V) if near(i, j)]; s.wi = {w: k for k, w in enumerate(s.w)}
        s.se = [t for t in itertools.combinations(range(s.V), 3) if all(p in s.wi for p in itertools.combinations(t, 2))]
        s.pt = {(i, j): port(s.P[j]-s.P[i]) for a, b in s.w for i, j in ((a, b), (b, a))}; s.ext = ext or {v: () for v in range(s.V)}
        s.at = [[k for k, w in enumerate(s.w) if v in w] for v in range(s.V)]; s.lp = [[s.pt[v, s.w[k][0]+s.w[k][1]-v] for k in s.at[v]] for v in range(s.V)]
        s.W = [wall(make, U[s.pt[w]]) for w in s.w]
    def lit(s, l, v): return tuple(sorted(s.ext[v]+tuple(p for k, p in zip(s.at[v], s.lp[v]) if l >> k & 1)))
    def patterns(s, n):
        """all sets of lit walls that fit electrons at the voxels with n[v] = 1 (lines that come from outside are counted)"""
        rows = [[sum(1 << k for k in s.at[v]), (n[v]+len(s.ext[v])) % 2] for v in range(s.V)]; piv = []
        for c in range(len(s.w)):
            p = len(piv); r = next((i for i in range(p, len(rows)) if rows[i][0] >> c & 1), None)
            if r is None: continue
            rows[p], rows[r] = rows[r], rows[p]
            for i in range(len(rows)):
                if i != p and rows[i][0] >> c & 1: rows[i] = [rows[i][0] ^ rows[p][0], rows[i][1] ^ rows[p][1]]
            piv.append(c)
        if any(a == 0 and b for a, b in rows): return []
        free = [c for c in range(len(s.w)) if c not in piv]; out = []
        for f in range(1 << len(free)):
            l = sum(1 << c for i, c in enumerate(free) if f >> i & 1)
            out.append(l | sum(1 << c for (a, b), c in zip(rows, piv) if (bin(a & l).count('1')+b) % 2))
        return out
    def space(s, places):
        s.S = {}; s.D = 0
        for n in places:
            for l in s.patterns(n):
                A = tuple(s.lit(l, v) for v in range(s.V)); ds = tuple(s.T.dim(a) for a in A); s.S[l, n] = (s.D, ds, A); s.D += int(np.prod(ds))
        return s
    def _spread(s, M, vs, do):
        """M acts on the voxels vs (axes: new ones, old ones); the others stay as they are"""
        rest = [v for v in range(s.V) if v not in vs and do[v] > 1]
        for v in rest: M = np.tensordot(M, np.eye(do[v]), axes=0)
        lab = [('n', v) for v in vs]+[('o', v) for v in vs]+[x for v in rest for x in (('n', v), ('o', v))]; al = sorted(list(vs)+rest)
        M = M.transpose([lab.index(('n', v)) for v in al]+[lab.index(('o', v)) for v in al]); return M.reshape(int(np.prod(M.shape[:len(al)])), -1)
    def _row(s, l, i, j):
        """what halves that exclude would bring when wall i, j changes over: a minus for each half between its two, all halves of the piece in one row"""
        x, y = (i, s.pt[i, j]), (j, s.pt[j, i]); return (-1)**sum(x < (v, p) < y for v in range(s.V) for p in s.lit(l, v))
    def build(s, steps=True):
        """all ring moves and steps, one way only (the way back is the conjugate); kept as rows, columns, values, and which seam or wall each belongs to"""
        r, c, x, src, ex, ro = [], [], [], [], [], []; memo = {}; mem2 = {}
        def add(M, on, o, q, e, w):
            a, b = np.nonzero(abs(M) > 1e-13); r.append(on+a); c.append(o+b); x.append(M[a, b]); k = len(a); src.append(np.full(k, q)); ex.append(np.full(k, e)); ro.append(np.full(k, w))
        for (l, n), (o, ds, A) in s.S.items():
            for q, (i, j, k) in enumerate(s.se):
                ws = (s.wi[i, j], s.wi[i, k], s.wi[j, k]); m = l ^ (1 << ws[0]) ^ (1 << ws[1]) ^ (1 << ws[2])
                if m < l: continue
                on = s.S[m, n][0]; key = (q, A[i], A[j], A[k])
                if key not in memo:
                    W = [s.W[w] if m >> w & 1 else s.W[w].conj() for w in ws]
                    memo[key] = np.einsum('BabA,CcdD,EefF,ac,be,df->BCEADF', s.T.two(A[i], s.pt[i, j], s.pt[i, k]), s.T.two(A[j], s.pt[j, i], s.pt[j, k]), s.T.two(A[k], s.pt[k, i], s.pt[k, j]), *W, optimize=True)
                k2 = (key, tuple(1 if v in (i, j, k) else ds[v] for v in range(s.V)))
                if k2 not in mem2: mem2[k2] = s._spread(memo[key], (i, j, k), ds)
                sg = s._row(l, i, j)*s._row(l ^ (1 << ws[0]), i, k)*s._row(l ^ (1 << ws[0]) ^ (1 << ws[1]), j, k); add(mem2[k2], on, o, q, 1, sg)
            if not steps: continue
            for k, (i, j) in enumerate(s.w):
                if l >> k & 1 or n[i] == n[j]: continue
                nn = list(n); nn[i], nn[j] = nn[j], nn[i]; nn = tuple(nn); m = l | 1 << k
                if (m, nn) not in s.S: continue
                T = np.einsum('BsA,CtD,st->BCAD', s.T.one(A[i], s.pt[i, j]), s.T.one(A[j], s.pt[j, i]), s.W[k], optimize=True)
                add(s._spread(T, (i, j), ds), s.S[m, nn][0], o, len(s.se)+k, (-1)**sum(n[i+1:j]), s._row(l, i, j))
        f = lambda y, t: np.concatenate(y).astype(t) if y else np.zeros(0, t)
        s.r, s.c, s.x, s.src, s.ex, s.ro = f(r, int), f(c, int), f(x, complex), f(src, int), f(ex, int), f(ro, int); return s
    def H(s, rings=1., steps=0., extra=False, exclude=False, absolute=False):
        """minus the ring moves and the steps, with one strength for all or one for each seam and wall"""
        g = np.concatenate([np.broadcast_to(rings, len(s.se)), np.broadcast_to(steps, len(s.w))]); x = s.x*g[s.src]*(s.ex if extra else 1)*(s.ro if exclude else 1)
        A = sp.csr_matrix((abs(x) if absolute else x, (s.r, s.c)), shape=(s.D, s.D)); return -(A+A.getH())
    def spins(s):
        """the whole spin of the piece, three sparse matrices"""
        out = []
        for a in range(3):
            bl = []
            for (l, n), (o, ds, A) in s.S.items():
                M = sp.csr_matrix((int(np.prod(ds)),)*2, dtype=complex)
                for v in range(s.V):
                    if len(A[v]): M = M+sp.kron(sp.kron(sp.identity(int(np.prod(ds[:v]))), s.T.spin(A[v])[a]), sp.identity(int(np.prod(ds[v+1:]))))
                bl.append(M)
            out.append(sp.block_diag(bl, format='csr'))
        return out
def places(V, N): return [tuple(1 if v in c else 0 for v in range(V)) for c in itertools.combinations(range(V), N)]
def lowest(H, k=6, vec=False):
    if H.shape[0] < 1500:
        e, v = np.linalg.eigh(H.toarray()); return (e[:k], v[:, :k]) if vec else e[:k]
    e, v = sl.eigsh(H, k=k, which='SA', v0=np.random.default_rng(0).normal(size=H.shape[0]).astype(complex), tol=1e-9, ncv=max(40, 3*k)); o = np.argsort(e); return (e[o], v[:, o]) if vec else e[o]
def first_two(H):
    """lowest level with its state, and the next one. The second search has the first state taken out, so that a twin at the same level can not hide"""
    if H.shape[0] < 500:
        e, v = np.linalg.eigh(H.toarray()); return e[0], v[:, 0], e[1]
    n = H.shape[0]; go = lambda op, seed: sl.eigsh(op, k=1, which='SA', v0=np.random.default_rng(seed).normal(size=n).astype(complex), tol=1e-8, ncv=30)
    e, v = go(H, 0); v = v[:, 0]; up = 4*abs(e[0]); f = go(sl.LinearOperator((n, n), matvec=lambda x: H@x.ravel()+up*v*np.vdot(v, x.ravel()), dtype=complex), 1)[0]; return e[0], v, f[0]
def save(name, d): json.dump(d, open(os.path.join(OUT, name+'.json'), 'w'), indent=1, default=lambda x: x.tolist() if hasattr(x, 'tolist') else float(x))
