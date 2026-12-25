"""Only the plain medium, with no boundary in it: the levels against the formula of section 9CD's test note. No test line rests on this."""
import numpy as np, time
from om_ends import *
r = np.random.default_rng(3); worst = 0
for _ in range(200):
    k = r.uniform(-np.pi, np.pi, 3); M, D, LW, K = 6., 3., 3., r.uniform(-3, 1); A = M + K + 2 / 3 * LW * sum(1 - np.cos(k)); c = np.cos(k).sum() / 3; s2 = (np.sin(k) ** 2).sum()
    h = A * TZ - M * HOLD + D * c * PAIR + D / 3 * sum(np.sin(q) * x for q, x in zip(k, RUN)); e = np.linalg.eigvalsh(h); w = np.sqrt(A * A + D * D * c * c)
    f = np.sort(np.repeat([np.sqrt((M - w) ** 2 + D * D / 9 * s2), np.sqrt((M + w) ** 2 + D * D / 9 * s2)], 2)); worst = max(worst, abs(e[4:] - f).max(), abs(e[:4] + f[::-1]).max())
print("formula against matrix", worst)
for R in (3, 5, 6):
    s = Ends(R); t = time.time(); f = np.ones(s.N); w = Worked(s, f); t1 = time.time() - t; r = w.electron(); print(R, "seconds", round(t1, 1), round(time.time() - t, 1), "fill", (w.lu.L.nnz + w.lu.U.nnz) / 1e6, {k: v for k, v in r.items()}, flush=True)
A = 6 + cost(-.5, 6, 3); w0 = np.hypot(A, 3); print("by hand: speed", 1, " one over inertia from the formula", (lambda h: (np.sqrt((6 - np.hypot(A + 2 * (1 - np.cos(h)), 1 + 2 + np.cos(h) - 1)) ** 2 + np.sin(h) ** 2) - .5) * 2 / h ** 2)(1e-3))
