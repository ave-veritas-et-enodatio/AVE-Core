"""Other ways to pull on the halves in a voxel, looked at after the lines had run: does any of them keep the minus in a crowd? The trade of ht_crowd.py for ports drawn at random.
Use: ht_pulls.py kind draws. For ties that turn a spin the trade is read round the whole loop of the two ways, which for plain ties is the same as for like spins."""
import ht_common as h
from ht_common import *
KINDS = {'near8': 'plain, 1/distance^8', 'near16': 'plain, 1/distance^16', 'far4': 'plain, far first, distance^4', 'far16': 'plain, far first, distance^16', 'thread': 'plain, only between neighbors on an open thread through all ports',
         'loop': 'plain, only between neighbors on a closed thread', 'ring': 'plain, ports on a ring, 1/distance^2', 'turned': 'turned about the line that joins the two, all alike', 'turned2': 'the same, 1/distance^2',
         'bisector': 'turned about the middle direction, all alike', 'normal': 'turned about the direction square to both, all alike'}
kind, n = sys.argv[1], int(sys.argv[2]); one = lambda v: v/np.linalg.norm(v); side = np.array([.3, .5, .8]); order = np.random.default_rng(11).permutation(Z); power = {'near8': -4, 'near16': -8, 'far4': 2, 'far16': 8, 'turned2': -1}.get(kind, 0)
if kind in ('turned', 'turned2', 'bisector', 'normal'):
    def tie(make, a, b):
        d = {'t': U[b]-U[a], 'b': U[a]+U[b], 'n': np.cross(U[a], U[b])}[kind[0]]; return dot(one(d) if np.linalg.norm(d) > 1e-9 else one(np.cross(U[a], side)))@EPS/np.sqrt(2)
    h.tie = tie; h.wall = lambda make, u: dot(u)@EPS/np.sqrt(2)
h.weight = lambda make, a, b: np.sum((U[a]-U[b])**2)**power
if kind in ('thread', 'loop', 'ring'):
    def energy(make, A):                                                                                 # ports numbered along the thread; the pull depends on which lit port comes next
        N = len(A); R = sorted(range(N), key=lambda k: order[A[k]]); s = np.arange(2**N); H = np.zeros((2**N, 2**N), complex)
        for i, j in itertools.combinations(range(N), 2):
            w = 1/np.sin(np.pi*(order[A[R[i]]]-order[A[R[j]]])/Z)**2 if kind == 'ring' else float(j == i+1 or (kind == 'loop' and N > 2 and i == 0 and j == N-1))
            if w: a, b = N-1-R[i], N-1-R[j]; d = (s >> a & 1) != (s >> b & 1); H[s[d], s[d]] -= w/2; H[s[d] ^ (1 << a | 1 << b), s[d]] += w/2
        return sp.csr_matrix(H)
    h.tie_energy = energy
T = Ties('C' if kind in ('turned', 'turned2', 'bisector', 'normal') else 'B'); rng = np.random.default_rng([155, len(kind), ord(kind[0])]); rows = {}
def leave(A, p): return np.einsum('nao,ua->nuo', T.one(A, p), h.wall(T.make, U[p]))
def trade(other, a, b, c):
    S = lambda *x: tuple(sorted(other+x)); come = lambda A, p: leave(tuple(q for q in A if q != p), p).conj().transpose(2, 1, 0)
    def way(x, y): return np.einsum('mvk,ktn,nuo->muvot', leave(S(x), y), come(S(b, x), b), leave(S(b), x))
    w1 = way(a, c); w2 = way(c, a).transpose(0, 2, 1, 3, 4); k = w1.shape[3]; w1, w2 = (w.reshape(-1, 2*k) for w in (w1, w2)); return 2*np.trace(w2.conj().T@w1).real, (np.linalg.norm(w1)**2+np.linalg.norm(w2)**2)/2
for m in (0, 1, 2, 3):
    x = np.array([trade(tuple(p[3:]), *p[:3]) for p in ([int(q) for q in rng.choice(Z, 3+2*m, replace=False)] for _ in range(n if m else 20))]); rows[m] = dict(trade=x[:, 0].sum()/x[:, 1].sum(), error=float(np.std(x[:, 0]/x[:, 1].mean())/np.sqrt(len(x))), size=16*x[:, 1].mean())
print('%s: %s' % (KINDS[kind], ', '.join('%d other lines %+.2f (+-%.2f, size %.2f)' % (m, r['trade'], r['error'], r['size']) for m, r in rows.items())), flush=True); save('pulls_%s' % kind, rows)
