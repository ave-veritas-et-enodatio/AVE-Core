"""At what order do a net's directions show? One kind of link, all equal: pace^2 along u comes from sum over links of 1 - cos(k.v).
Order 2 must be alike for one pace. The first correction is sum (v.u)^4, the next sum (v.u)^6. Spread = (most - least)/mean over directions u."""
import numpy as np, itertools
from constants_min import shells
rng = np.random.default_rng(0)
def spread(V, p):
    n = V.shape[1]; U = np.concatenate([rng.normal(size=(20000, n)), V[:200], np.eye(n), np.ones((1, n))]); U /= np.linalg.norm(U, axis=1)[:, None]
    s = np.zeros(len(U))
    for a in range(0, len(V), 5000): s += (np.abs(U@V[a:a+5000].T)**p).sum(1)
    return (s.max()-s.min())/s.mean()
print('net (one kind of link)     links  order 2    order 4    order 6    order 8')
for name, V in shells(): print(f'{name:26s} {len(V):5d}  '+'  '.join(f'{spread(V, p):9.2e}' for p in (2, 4, 6, 8)))
# mixing two kinds of links on cubes: the strength ratio that hides directions one order further
a = np.array([v for v in itertools.product((-1, 0, 1), repeat=3) if sum(map(abs, v)) == 1], float); b = np.array([v for v in itertools.product((-1, 0, 1), repeat=3) if sum(map(abs, v)) == 2], float); c = np.array([v for v in itertools.product((-1, 0, 1), repeat=3) if sum(map(abs, v)) == 3], float)
def m4(V): return (V[:, 0]**4).sum()-3*(V[:, 0]**2*V[:, 1]**2).sum()      # nought when the fourth order is alike in all directions
print('cubes with a second kind of link: straight links over face diagonals must be', -m4(b)/m4(a), '; straight links over room diagonals must be', -m4(c)/m4(a))
def sp(w1, V1, w2, V2, p):
    U = rng.normal(size=(20000, 3)); U /= np.linalg.norm(U, axis=1)[:, None]; s = w1*(np.abs(U@V1.T)**p).sum(1)+w2*(np.abs(U@V2.T)**p).sum(1); return (s.max()-s.min())/s.mean()
print('  spread with that ratio, orders 2, 4, 6: face diagonals', ['%.1e' % sp(-m4(b)/m4(a), a, 1, b, p) for p in (2, 4, 6)], ' room diagonals', ['%.1e' % sp(-m4(c)/m4(a), a, 1, c, p) for p in (2, 4, 6)])
