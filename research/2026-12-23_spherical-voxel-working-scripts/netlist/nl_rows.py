"""Q981: which rows of beats, and which strewn flashes, can be part of a vacuum that loses nothing?  The mirror test on the pair chance."""
import numpy as np
from scipy.stats import gamma

def density(shape, t, terms=400):
    """chance of a beat a time t after a beat, mean spacing 1, spacings by a gamma law of that shape"""
    n = np.arange(1, terms+1)[:, None]; return gamma.pdf(t[None], a=shape*n, scale=1/shape).sum(0)

if __name__ == '__main__':
    t = np.arange(.05, 3.0001, .15); print("rows of beats, mean spacing 1. Mirrored table of (chance of a beat at t, given one at -t') less pure chance; smallest and largest value")
    for name, k in (("bunched, 1/2", .5), ("pure chance, 1", 1.), ("evened, 2", 2.), ("evened, 4", 4.), ("evened, 10", 10.)):
        M = density(k, np.add.outer(t, t).ravel()).reshape(len(t), len(t)) - 1; e = np.linalg.eigvalsh(M); d = density(k, 2*t) - 1
        print(f"   {name:16s} {e[0]:+.4f} {e[-1]:+.4f}   {'closes' if e[0] > -1e-6 else 'does not close'};  chance of a second beat near by, against pure chance: {1 + d[0]:.3f} at 0.1")
    # by hand for shape 2: 1 - exp(-4 t); for shape 1/2 a mixture of falling exponentials with positive weights
    x = np.array([.1, .5, 1.3]); print(f"   by hand, shape 2: 1 - exp(-4t); off by {np.abs(density(2., x) - 1 + np.exp(-4*x)).max():.0e}")
    from scipy.integrate import quad
    print("   by hand, shape 1/2: 1 + the sum over rates u > 1/2 of sqrt(2u-1)/(2u)/pi exp(-u t); off by", f"{max(abs(density(.5, np.array([v]), 4000)[0] - 1 - quad(lambda u: np.sqrt(2*u-1)/(2*u)/np.pi*np.exp(-u*v), .5, np.inf, limit=400)[0]) for v in (.3, 1., 2.)):.0e}")
    n = np.arange(8); print("   the perfect step: the same answer at every beat, a table of ones:", f"smallest value {np.linalg.eigvalsh(np.ones((8, 8)))[0]:+.0e}, closes")
    print("\nflashes strewn in four directions: two spots mirrored on each other, a distance r apart, give (pair chance at r) - 1, which has to be nought or more for every r")
    rng = np.random.default_rng(8); from itertools import product
    N = 3000; side = N**.25
    for gap in (0., .5, .7):
        P = np.empty((0, 4)); tries = 0
        while len(P) < N:
            p = rng.random(4)*side; tries += 1
            if len(P) == 0 or gap == 0 or np.min((((P - p + side/2) % side - side/2)**2).sum(1)) > gap**2: P = np.vstack([P, p])
        d = (P[:, None] - P[None] + side/2) % side - side/2; r = np.sqrt((d**2).sum(-1))[np.triu_indices(N, 1)]; edges = np.array([0, .5, .7, .9, 1.1, 1.5, 2.]); h = np.histogram(r, edges)[0]; vol = np.pi**2/2*np.diff(edges**4); g = h/(N/2*vol); print(f"   none nearer than {gap}: pair chance {' '.join(f'{x:.2f}' for x in g)} between r = {' '.join(str(e) for e in edges)}: {'does not close' if (g < 1 - 4/np.sqrt(np.maximum(h, 1))*g).any() or (h == 0).any() else 'closes, and has no grain'}")
