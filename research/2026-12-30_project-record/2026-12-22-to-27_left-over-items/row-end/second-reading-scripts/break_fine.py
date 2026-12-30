"""The break-up price without exclusion, more carefully: every pattern on many waves, then the best 60 refined; and what the step table alone gives there."""
import itertools
import numpy as np
from scipy.optimize import minimize
import kelvin_vacuum as V
from break_top import top
rng = np.random.default_rng(12)
pats = [(np.r_[1, a], b, c) for a in V.sg8 for b in V.sg3 for c in V.sg3]
k0 = np.r_[rng.uniform(0, 4 * np.pi, (900, 3)), np.array(list(itertools.product(np.arange(8) * np.pi / 2, repeat=3)))]
t = np.array([top(q, k0).max() for q in pats])
o = np.argsort(-t)
print("coarse, highest", np.round(t[o[:5]], 4), "lowest", np.round(t[o[-3:]], 4), flush=True)
def fine(q):
    k = np.r_[k0, rng.uniform(0, 4 * np.pi, (1500, 3))]
    v = top(q, k)
    rs = [minimize(lambda x: -top(q, x)[0], k[j], method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-10, maxiter=3000)) for j in np.argsort(-v)[:3]]
    r = min(rs, key=lambda r: r.fun)
    return -r.fun, r.x
res = []
for i in o[:60]:
    v, k = fine(pats[i])
    st, pa = V.blocks(*pats[i], k[None], False)
    res.append((v, np.linalg.eigvalsh(st[0])[-1], np.abs(pa[0]).max(), i, k))
res.sort(key=lambda r: -r[0])
for r in res[:6] + res[-3:]:
    print("break-up %.4f | steps alone there %.4f | largest pair amplitude there %.3f | pattern %s | wave/pi %s" % (r[0], r[1], r[2], [np.array(z).astype(int).tolist() for z in pats[r[3]]], np.round(np.mod(r[4] / np.pi, 2), 3)), flush=True)
