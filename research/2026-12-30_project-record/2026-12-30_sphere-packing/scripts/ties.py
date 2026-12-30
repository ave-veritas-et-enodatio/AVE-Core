"""Ties against knobs. A lattice in n directions has n(n+1)/2 settings (its table of lengths and angles). Each pair of shortest steps +-v gives one tie, v.v = same.
The question 'densest' leaves no setting free when the ties are independent enough to fix all of them (Voronoi: 'perfect'), and it is a true top when the pull of the
room's size lies inside the ties ('eutactic'). Rank counted here; also how fast the share falls when a lattice is turned (a corner or a smooth top)."""
import numpy as np, itertools
from constants_min import shells
from scipy.optimize import linprog
def leech(): 
    from itertools import combinations, product
    poly = [1,1,0,0,0,1,1,1,0,1,0,1]; R = []
    for s in range(12):
        r = [0]*23
        for i, b in enumerate(poly): r[s+i] = b
        R.append(r+[sum(r) % 2])
    W = np.array([(np.array(b)@np.array(R)) % 2 for b in product((0, 1), repeat=12)]); oct_ = W[W.sum(1) == 8]; out = []
    for i, j in combinations(range(24), 2):
        for s in ((1, 1), (1, -1)): v = np.zeros(24); v[i], v[j] = 4*s[0], 4*s[1]; out.append(v)
    rng = np.random.default_rng(0)
    for o in oct_[:200]:
        idx = np.where(o)[0]; s = np.ones(8); f = rng.choice(8, 2, replace=False); s[f] = -1; v = np.zeros(24); v[idx] = 2*s; out.append(v)
    for w in W[rng.choice(4096, 200, replace=False)]:
        v = np.where(w == 1, -1., 1.); k = rng.integers(24); v[k] *= -3; out.append(v)
    return np.array(out)/np.sqrt(8)
def rank(V): return np.linalg.matrix_rank(np.array([np.outer(v, v)[np.triu_indices(V.shape[1])] for v in V]), tol=1e-8)
half = lambda V: np.array([v for v in V if v[np.flatnonzero(np.abs(v) > 1e-9)[0]] > 0])
print('arrangement                 settings  ties  independent ones   fixed by the ties?')
S = dict(shells()); 
for name in ('plane, squares', 'plane, hexagons', '3, cubes (6 ports)', '3, centered cubes (8)', '3, stacked oranges (12)', '4, cubes (8 ports)', '4, D4 (24)', '8, E8 (240)'):
    V = half(S[name]); n = V.shape[1]; k = rank(V); print(f'{name:28s}{n*(n+1)//2:6d}{len(V):8d}{k:10d}          ', 'yes' if k == n*(n+1)//2 else 'no, %d left free' % (n*(n+1)//2-k))
V = leech(); print(f"{'24, Leech (196560)':28s}{300:6d}{98280:8d}{rank(V):10d}           yes, already with {len(V)} of the ties")
# corner or smooth top: best possible change of log share per unit turn of the table, over all turns that keep the size out of it
def top(V):
    V = half(V); n = V.shape[1]; Q0 = np.eye(n); m0 = V[0]@V[0]; iu = np.triu_indices(n); N = len(iu[0])
    def sym(x): M = np.zeros((n, n)); M[iu] = x; return (M+M.T)/2
    # variables: turn x (N), t; maximize n/2 * t/m0 - 1/2 trace(X); ties: v'Xv >= t; |x| <= 1; trace(X) = 0
    A = np.zeros((len(V), N+1)); 
    for a, (i, j) in enumerate(zip(*iu)): A[:, a] = -V[:, i]*V[:, j]
    A[:, N] = 1; Aeq = np.zeros((1, N+1)); Aeq[0, [a for a, (i, j) in enumerate(zip(*iu)) if i == j]] = 1; best = []
    for a in range(N):                              # push one entry to +1 or -1 and see how little the share can fall
        for s in (1, -1):
            b = [(-1, 1)]*N+[(None, None)]; b[a] = (s, s); r = linprog(np.r_[np.zeros(N), -n/2/m0], A_ub=A, b_ub=np.zeros(len(V)), A_eq=Aeq, b_eq=[0], bounds=b, method='highs'); best.append(-r.fun)
    return max(best)
for name in ('plane, hexagons', '3, stacked oranges (12)', '3, centered cubes (8)', '3, cubes (6 ports)', '4, D4 (24)'):
    print(f'  {name:28s} the least the log of the share changes, for each unit of turn: {top(S[name]):+.4f}', '(a corner: any turn costs at once)' if top(S[name]) < -1e-6 else '(can be turned at no first-order cost, or gains)')
