"""Added after the ten lines: when the medium treats left and right alike, does a supply of pairs settle on one hand only? Then the other hand's label push alone is left, and that is the weak force as measured.
Pairs of either hand. To fourth order such a mirror-alike medium has ten numbers: five for pairs of one hand (as in fw_settle.py), three for a left pair beside a right one, two for two left pairs that turn into two right ones. Usage: fw_hands.py <seed> <media> <starts> [<more>]; with <more>, each medium is worked again from that many other starts and check_hands_<seed>.json says whether a lower state or another answer turned up"""
import json, sys, time
import numpy as np
from scipy.optimize import minimize
from fw_settle import BASIS, IU, ROOT, look, projectors

seed, media, starts, more = map(int, (sys.argv[1:] + ["0"])[:4]); other = np.random.default_rng(1000 + seed); rng = np.random.default_rng(seed); P = projectors(); began = time.time()
two = np.einsum("mabi,ncdj->mnabicdj", BASIS, BASIS).reshape(900, 4, 4, 3, 4, 4, 3); swap = sum(two.transpose(0, *p) for p in ((4, 2, 3, 1, 5, 6), (5, 2, 3, 4, 1, 6), (1, 4, 3, 2, 5, 6), (1, 5, 3, 4, 2, 6))) / 2 - two / 2; X = two.reshape(900, -1) @ swap.reshape(900, -1).T; I = np.eye(900)
CROSS = np.array([(X + I / 2) @ (X + 1.5 * I) / 6, (X - 1.5 * I) @ (X + 1.5 * I) / -2, (X - 1.5 * I) @ (X + I / 2) / 3]); assert np.abs(CROSS.sum(0) - I).max() < 1e-10


def lowest(O, Z, Q, starts=starts, rng=rng):
    def f(v):
        c = v[:60] + 1j * v[60:]; L, R = c[:30], c[30:]; s = (c.conj() @ c).real; pl, pr = L[IU[0]] * L[IU[1]] * ROOT, R[IU[0]] * R[IU[1]] * ROOT; hl, hr = O @ pl + Z @ pr, O @ pr + Z @ pl; x = np.outer(L, R).ravel(); hx = 2 * (Q @ x); e = (pl.conj() @ hl + pr.conj() @ hr + x.conj() @ hx).real; hx = hx.reshape(30, 30); g = []
        for h, y, add in ((hl, L, hx @ R.conj()), (hr, R, hx.T @ L.conj())): m = np.zeros((30, 30), complex); m[IU] = h * ROOT; g.append((m + m.T) @ y.conj() + add)
        g = 2 * np.concatenate(g) / s ** 2 - 4 * e * c / s ** 3; return e / s ** 2, np.concatenate([g.real, g.imag])
    best = min((minimize(f, rng.normal(size=120), jac=True, method="L-BFGS-B", options={"maxiter": 2000, "ftol": 1e-13, "gtol": 1e-8}) for _ in range(starts)), key=lambda r: r.fun); c = best.x[:60] + 1j * best.x[60:]; return best.fun, c / np.linalg.norm(c)


def told(e, c):
    share = [float(np.linalg.norm(x) ** 2) for x in (c[:30], c[30:])]; h = int(np.argmax(share)); r = look(c[30 * h:30 * h + 30] / share[h] ** .5); return {"on one hand": max(share), "one strand, one label there": r["one strand, one label"], "least energy": float(e)}


rows, again = [], []
for _ in range(media):
    lam, mu, zeta = rng.normal(size=5), rng.normal(size=3), rng.normal(size=2); terms = np.tensordot(lam, P, 1), zeta[0] * P[1] + zeta[1] * P[3], np.tensordot(mu, CROSS, 1); rows.append(told(*lowest(*terms)))
    if more: again.append(told(*lowest(*terms, starts=more, rng=other)))
if more:
    answer = lambda r: (r["on one hand"] > .999, r["on one hand"] > .999 and r["one strand, one label there"] > .999); out = {"media worked again": media, "starts then and now": [starts, more], "a lower state turned up in": sum(b["least energy"] < a["least energy"] - 1e-7 for a, b in zip(rows, again)), "another answer in": sum(answer(a) != answer(b) for a, b in zip(rows, again)), "seconds": round(time.time() - began, 1)}; print(out); json.dump(out, open("check_hands_%d.json" % seed, "w")); sys.exit()
one = [r["on one hand"] > .999 for r in rows]; both = [a and r["one strand, one label there"] > .999 for a, r in zip(one, rows)]; out = {"media": media, "on one hand only": sum(one), "and there on one strand with one label": sum(both), "seconds": round(time.time() - began, 1)}; print(out); out["rows"] = rows; json.dump(out, open("hands_%d.json" % seed, "w"))
