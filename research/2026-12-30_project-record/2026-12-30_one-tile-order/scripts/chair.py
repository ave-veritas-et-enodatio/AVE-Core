"""The three-dimensional single shape (Chair44, arXiv 2609.19214): seven cubes, a 2x2x2 block without one corner.
Its eight-children rule (Table 1 there): child = turn (p, s) and shift u, in the coordinates of the doubled chair.
A turn acts by G(x)_i = s_i * x_(p_i). Checked here: the rule fills the doubled chair without gap or overlap, all turns
are proper (no mirror), the 24 turns come up equally often, how fast an average evens out, how many kinds of contact.
"""
import numpy as np, itertools, json, sys
KIDS = [((0,1,2),(1,1,1),(0,0,0)), ((1,0,2),(1,1,-1),(0,0,4)), ((0,2,1),(1,-1,1),(0,4,0)), ((2,0,1),(1,-1,-1),(0,4,4)),
        ((2,1,0),(-1,1,1),(4,0,0)), ((1,2,0),(-1,1,-1),(4,0,4)), ((0,1,2),(-1,-1,1),(4,4,0)), ((0,1,2),(1,1,1),(1,1,1))]
def mat(p, s):
    M = np.zeros((3, 3), int)
    for i in range(3): M[i, p[i]] = s[i]
    return M
H = [(mat(p, s), np.array(u)) for p, s, u in KIDS]
CELLS = np.array([c for c in itertools.product((0, 1), repeat=3) if c != (1, 1, 1)])          # lower corners of the seven cubes

def turns():
    R = []
    for p in itertools.permutations(range(3)):
        for s in itertools.product((1, -1), repeat=3):
            M = mat(p, s)
            if round(np.linalg.det(M)) == 1: R.append(M)
    return R
ROT = turns(); RID = {tuple(M.ravel()): i for i, M in enumerate(ROT)}

def grow(m, G=np.eye(3, dtype=int), t=np.zeros(3, int)):
    """tiles (turn, shift) of the chair grown m times"""
    T = [(np.array(G), np.array(t))]
    for _ in range(m): T = [(G @ h, 2 * t + G @ u) for G, t in T for h, u in H]
    return T
def cells(G, t):
    """lower corners of the seven cubes of a tile"""
    c = 2 * CELLS + 1                                                  # twice the middles, to stay whole
    return ((c @ G.T) + 2 * t - 1) // 2

def check(m):
    T = grow(m); seen = {}
    for q, (G, t) in enumerate(T):
        for c in map(tuple, cells(G, t)):
            assert c not in seen, 'overlap'; seen[c] = q
    n = 2**m; want = {c for c in itertools.product(range(2 * n), repeat=3) if not all(x >= n for x in c)}
    return len(T), set(seen) == want

def contacts(m):
    """kinds of contact: for two tiles sharing at least one unit square, the place and turn of one as seen from the other"""
    T = grow(m); own = {}
    for q, (G, t) in enumerate(T):
        for c in map(tuple, cells(G, t)): own[c] = q
    kinds = {}
    for c, q in own.items():
        for d in range(3):
            c2 = list(c); c2[d] += 1; r = own.get(tuple(c2))
            if r is None or r == q: continue
            a, b = T[q], T[r]
            def rel(a, b): return tuple((a[0].T @ b[0]).ravel()) + tuple(a[0].T @ (b[1] - a[1]))
            k = min(rel(a, b), rel(b, a)); kinds[k] = kinds.get(k, 0) + 1
    ordered = set()
    for k in kinds: ordered.add(k)
    return kinds

def share_matrix():
    """how often each turn (row) shows up among the children of each turn (column)"""
    M = np.zeros((24, 24), int)
    for j, G in enumerate(ROT):
        for h, u in H: M[RID[tuple((G @ h).ravel())], j] += 1
    return M

def harmonics(l):
    """how direction patterns with l ups and downs turn: real matrices for every turn, on homogeneous harmonic polynomials"""
    ms = [m for m in itertools.product(range(l + 1), repeat=3) if sum(m) == l]; idx = {m: i for i, m in enumerate(ms)}
    low = [m for m in itertools.product(range(max(l - 1, 0)), repeat=3) if sum(m) == l - 2] if l >= 2 else []
    lap = np.zeros((len(low), len(ms)))
    for c, m in enumerate(ms):
        for d in range(3):
            if m[d] >= 2: q = list(m); q[d] -= 2; lap[low.index(tuple(q)), c] += m[d] * (m[d] - 1)
    if len(low):
        u, s, vt = np.linalg.svd(lap); N = vt[np.sum(s > 1e-9):].T
    else: N = np.eye(len(ms))
    def rep(G):                                                        # p(x) -> p(G^T x) for signed permutations
        A = np.zeros((len(ms), len(ms)))
        for c, m in enumerate(ms):
            e = [0, 0, 0]; sg = 1                                       # (G^T x)_j = sum_i G_ij x_i
            for j in range(3):
                i = int(np.nonzero(G[:, j])[0][0]); e[i] += m[j]; sg *= int(G[i, j])**m[j]
            A[idx[tuple(e)], c] = sg
        return np.linalg.lstsq(N, A @ N, rcond=None)[0]
    return rep

if __name__ == '__main__':
    out = {}
    for h, u in H: assert round(np.linalg.det(h)) == 1
    print('all eight turns proper (no mirror needed): yes')
    for m in (1, 2, 3, 4): n, ok = check(m); print(f'grown {m} times: {n} tiles, fills the {2**m}-fold chair exactly: {ok}'); out[f'fill{m}'] = ok
    M = share_matrix(); w = np.linalg.eigvals(M); w = w[np.argsort(-abs(w))]
    print('children of each kind, column sums', set(M.sum(0)), 'row sums', set(M.sum(1)))
    print('growth numbers of the 24 turns:', np.round(w, 4).tolist())
    P = np.linalg.matrix_power(M, 12).astype(float); P /= P.sum(0); print('share of each turn after 12 steps: from', P.min(), 'to', P.max(), ' (1/24 =', 1 / 24, ')')
    v = {}
    for G, t in grow(5): k = tuple(G @ np.ones(3, int)); v[k] = v.get(k, 0) + 1
    print('missing corner points, after 5 steps:', v)
    print('patterns with l ups and downs: largest growth number for each step (whole volume grows 8 for each step)')
    for l in range(0, 7):
        rep = harmonics(l); A = sum(rep(h) for h, u in H); e = np.abs(np.linalg.eigvals(A)).max(); out[f'l{l}'] = float(e)
        p = np.inf if e < 1e-9 else np.log2(8 / e); print(f'  l={l}: {e:.4f}  -> the average over a region of width R dies as (part/R)^{p:.3f}')
    for m in (2, 3, 4, 5):
        k = contacts(m); print(f'grown {m} times: {len(k)} kinds of contact between two tiles'); out[f'contacts{m}'] = len(k)
    json.dump(out, open('/tmp/work/out/chair.json', 'w'), indent=1)
