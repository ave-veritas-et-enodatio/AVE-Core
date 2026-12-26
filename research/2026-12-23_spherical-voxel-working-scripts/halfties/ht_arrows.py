"""Lines with a direction: does that get round the proof for three lit walls? Nearly. A voxel has walls where a line comes in and walls where one goes out, at most `most` of each. An electron sits where one more comes in,
a positron where one more goes out. The halves are ordinary and cancel in pairs; the pull is twice as strong between two halves of like walls (`like`) or of unlike ones (`unlike`), and else the same for all.
Every move of an electron through a port is one number between two such sets. Asked is whether signs of the sets can be chosen so that all the moves have the signs that ends have which exclude, or which share.
Quick look, no line fixed. Use: ht_arrows.py ports most like|unlike"""
from ht_common import *
from collections import deque
n, most, rule = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; EP = EPS.real/np.sqrt(2)
def level(I, O):
    """the lowest level with halves at the walls I (in) and O (out): one state if their number is even, two (up, down) if it is odd"""
    N = len(I)+len(O); H = np.zeros((2**N, 2**N)); bits = np.array(list(itertools.product((0, 1), repeat=N)))
    for a, b in itertools.combinations(range(N), 2):
        for i, s in enumerate(bits):
            if s[a] != s[b]: t = s.copy(); t[a], t[b] = s[b], s[a]; j = int(''.join(map(str, t)), 2); w = 2. if ((a < len(I)) == (b < len(I))) == (rule == 'like') else 1.; H[i, i] -= w/2; H[j, i] += w/2
    e, v = np.linalg.eigh(H); v = v[:, e < e[0]+1e-9]; assert v.shape[1] == 1+N % 2, 'more than one level state'
    if N % 2:
        m = (N/2-bits.sum(1)); v = v@np.linalg.eigh(v.T@(m[:, None]*v))[1][:, ::-1]; d = np.zeros(2**N)
        for i, s in enumerate(bits):
            for a in range(N):
                if s[a] == 0: d[i+2**(N-1-a)] += v[i, 0]
        v[:, 1] = d/np.linalg.norm(d)
    return v.reshape((2,)*N+(-1,))
S = {(I, O): level(I, O) for k in range(most+1) for l in range(most+1) if abs(k-l) < 3 for I in itertools.combinations(range(n), k) for O in itertools.combinations([p for p in range(n) if p not in I], l)}
SPIN = {2: [[[0], [1]], [[-1], [0]]], 1: [[[1, 0]], [[0, 1]]], 0: [[[0], [1]], [[-1], [0]]], -1: [[[1, 0]], [[0, 1]]]}      # how the spin that leaves and the one that stays go together, by the charge before
def leave(A, p):
    """an electron leaves through wall p: a line that came in there goes dark, or a dark wall lights with a line going out"""
    I, O = A; T = S[A]; N = len(I)+len(O)
    if p in I:
        B = (tuple(q for q in I if q != p), O)
        if B not in S: return None
        return B, np.einsum('usa,sb->uba', np.moveaxis(T, I.index(p), 0).reshape(2, 2**(N-1), -1), S[B].reshape(2**(N-1), -1))
    B = (I, tuple(sorted(O+(p,))))
    if p in O or B not in S: return None
    return B, np.einsum('hsb,sa,hu->uba', np.moveaxis(S[B], (B[0]+B[1]).index(p), 0).reshape(2, 2**N, -1), T.reshape(2**N, -1), EP)
edges, off = {}, 0
for A in S:
    q = len(A[0])-len(A[1])
    for p in range(n):
        r = leave(A, p) if q > -2 else None
        if r: F = np.array(SPIN[q], float); x = (r[1]*F).sum()/(F*F).sum(); off = max(off, abs(r[1]-x*F).max()); edges[A, r[0], p] = x
out = dict(sets=len(S), moves=len(edges), off=off, nought=sum(abs(x) < 1e-9 for x in edges.values()))
print('%d ports, at most %d in and %d out, pull stronger between %s walls: %d sets, %d moves (%d of them nought), all of one spin pattern to %.0e' % (n, most, most, rule, len(S), len(edges), out['nought'], off))
for keep, name in (((0, 1), 'electrons, never two on the voxel'), ((0, 1, 2), 'electrons, up to two'), ((-1, 0, 1), 'electrons and positrons, one at a time')):
    for ex in (True, False):
        G = {}; g = {}; wrong = tot = 0
        for (A, B, p), x in edges.items():
            if len(A[0])-len(A[1]) in keep and len(B[0])-len(B[1]) in keep and abs(x) > 1e-9:
                s = np.sign(x)*((-1)**sum(k < p for k in A[0]+A[1]) if ex else 1); G.setdefault(A, []).append((B, s)); G.setdefault(B, []).append((A, s))   # ends that exclude: a minus for each lit wall before this one
        for a0 in G:
            if a0 in g: continue
            g[a0] = 1; Q = deque([a0])
            while Q:
                a = Q.popleft()
                for b, s in G[a]:
                    tot += 1
                    if b not in g: g[b] = g[a]*s; Q.append(b)
                    else: wrong += g[b] != g[a]*s
        print('  %s: %d of %d moves clash with ends that %s' % (name, wrong//2, tot//2, 'exclude' if ex else 'share')); out['%s, %s' % (name, 'exclude' if ex else 'share')] = (wrong//2, tot//2)
save('arrows_%d_%d_%s' % (n, most, rule), out)
