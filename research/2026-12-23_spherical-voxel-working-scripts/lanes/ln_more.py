"""Added after the fixed lines were worked: why two of them fail. Usage: ln_more.py. Writes more.json."""
import itertools, json, math, os
import numpy as np
from ln_work import mouth, row, sorted_ring, HERE, Contact, U0, J0, jitter
out = {"a further line, lanes in a row, free swaps: minus, plus, all in step": {}, "static store against the formula": {}}
for L in (4, 8, 12):
    r = []
    for minus in (True, False): swap, add = mouth(row(L), minus); n = L // 2; a, b = np.linalg.eigh(swap[n])[1][:, 0], np.linalg.eigh(swap[n + 1])[1][:, 0]; x = np.einsum("iab,a,b->i", add[n], b, a); r.append(float(x @ x))
    out["a further line, lanes in a row, free swaps: minus, plus, all in step"][L] = r + [math.sqrt(L / 2 * (L / 2 + 1))]
for S in (3, 10, 20, 100):                                                                 # equal lanes: one large spin on each contact, ring of four
    m = np.arange(-S, S + 1.); a = ((S - m[:-1]) * (S + m[:-1] + 1) / (S * (S + 1))) ** 2
    def push(d): e, v = np.linalg.eigh(-.5 * (np.diag(a, 1) + np.diag(a, -1)) - d * np.diag(m)); return float(v[:, 0] ** 2 @ m)
    out["static store against the formula"]["%d equal lanes" % (2 * S)] = 1 / (4 * (push(1e-3) - push(-1e-3)) / 2e-3) * S * S
def store(s): d = .02; return 1 / (4 * (sorted_ring(s, 1., d)[1] - sorted_ring(s, 1., -d)[1]) / (2 * d))
out["store with crossing over, against that of equal lanes: exact, formula"] = {}
for L in (4, 5, 6):
    base = store(np.ones(L))
    for r in (.3, .5, .7): s = np.linalg.eigvalsh(r ** abs(np.subtract.outer(np.arange(L), np.arange(L)))); out["store with crossing over, against that of equal lanes: exact, formula"]["%d lanes, ease %g" % (L, r)] = [store(s) / base, L * L / (s.sum() * (1 / s).sum())]
J = J0 - math.sqrt(U0 * J0) * jitter() / 3; out["limit for a row, by number of lanes"] = {N: Contact(row(N)).limit(J, 4) for N in (20, 40, 80)}
json.dump(out, open(os.path.join(HERE, "more.json"), "w"), indent=1); print(json.dumps(out, indent=1))
