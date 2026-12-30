"""Least level away from the light wave (|k s| > .35), over 1500 waves and then downhill. Is anything else (nearly) light?"""
from neighbors import *
from scipy.optimize import minimize
r = .7512; rng = np.random.default_rng(4); G = [2 * np.pi * np.array(g, float) for g in itertools.product((-1, 0, 1), repeat=3)]
def far(k): return min(np.linalg.norm(k - x) for x in G) * s
for name, p in (("p2 = p4 = 1/3", dict(p2=1 / 3, p4=1 / 3)), ("p1 = 2/3, p4 = 1/3", dict(p1=2 / 3, p4=1 / 3))):
    for u in (0., .0446, .078, .2):
        P = 3 * r + 3 * u; f = lambda k: np.sqrt(max(np.linalg.eigvalsh((lambda M: M.conj().T @ M)(q(k, P, r, u, **p)))[0], 0)) + 50 * max(0, .35 - far(k))
        ks = rng.uniform(-np.pi, np.pi, (150, 3)); e = np.array([f(k) for k in ks]); o = np.argsort(e)[:2]
        best = min((minimize(f, ks[i], method="Nelder-Mead", options=dict(maxiter=60)) for i in o), key=lambda x: x.fun)
        print("%-20s u %.4f: least level away from the light wave %.4f p at k/2pi %s (light's line there %.3f p)" % (name, u, best.fun, np.round(best.x / 2 / np.pi, 3), light * far(best.x) / s), flush=True)
