"""For the turned arrow: at how many waves is the electron light at once, and is it equally fast every way? Kelvin's foam, best patterns of the vacuum."""
import itertools
import numpy as np
from scipy.optimize import minimize
from turned_arrow import *

def low(E, q, k):
    e, _ = levels(E, q, np.atleast_2d(k), False)
    return np.sort(np.abs(e), 1)

m = 6
g = (np.arange(m) + .5) * 2 * np.pi / m
K = np.array(list(itertools.product(g, repeat=3)))
def vac(E, q, real, K=K):
    e, tr = levels(E, q, K, real)
    return (-np.abs(e).sum(1) / 2 + tr).mean() / 2
pats = [(np.r_[1, a], b, c) for a in sg8 for b in sg3 for c in sg3]
E = 11.65685425
e = np.array([vac(E, q, False) for q in pats])
print("price %.3f: vacuum of all %d patterns from %.4f to %.4f; same arrow with exclusion from the lines %.4f" % (E, len(pats), e.min(), e.max(), vac(E, (np.ones(8), np.ones(3), np.ones(3)), True)))
best = np.nonzero(e < e.min() + 1e-6)[0]
print("patterns that share the lowest", len(best))
rng = np.random.default_rng(4)
for i in best[:3]:
    q = pats[i]
    k0 = rng.uniform(0, 2 * np.pi, (6000, 3))
    # the cell has A at 0 and B at (1/2,1/2,1/2): waves repeat after 2 pi in each direction up to a sign on B
    v = low(E, q, k0)[:, 0]
    found = []
    for j in np.argsort(v)[:150]:
        r = minimize(lambda k: low(E, q, k)[0, 0], k0[j], method="Nelder-Mead", options=dict(xatol=1e-8, fatol=1e-11, maxiter=2000))
        if r.fun < 1e-4:
            k = np.mod(r.x + 1e-6, 2 * np.pi) - 1e-6
            if not any(np.abs(np.exp(1j * (k - f)) - 1).max() < 1e-2 for f in found):
                found.append(k)
    print([np.array(z).astype(int).tolist() for z in q], "waves at which it is light:", len(found))
    for f in found:
        lv = low(E, q, f)[0]
        sp = [low(E, q, f + 1e-3 * d)[0, 0] / 1e-3 for d in np.r_[np.eye(3), np.array([[1, 1, 0], [1, 0, 1], [0, 1, 1], [1, -1, 0]]) / np.sqrt(2)]]
        print("    at", np.round(f / np.pi, 3), "pi: levels", np.round(lv[:6], 4), "speed along x y z and between", np.round(sp, 3))
sp = [np.sort(np.abs(levels(14., (np.ones(8), np.ones(3), np.ones(3)), 1e-3 * d[None], True)[0][0]))[0] / 1e-3 for d in np.r_[np.eye(3), np.array([[1, 1, 0], [1, 1, 1]]) / np.array([[np.sqrt(2)], [np.sqrt(3)]])]]
print("same arrow with exclusion from the lines, price 14: speeds", np.round(sp, 3))
