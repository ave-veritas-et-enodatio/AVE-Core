"""A round pattern of one steady rate that slows itself: f'' + 2 f'/r + (store) f = 0, store = 1 + f^2 or 1 + 3 f^2/(3 + f^2).
r in units of one over the outside wave number. Solved outward from the middle; the tail is the outside level times r over the middle's."""
import json, sys, numpy as np
from scipy.integrate import solve_ivp
def run(rule, s):
    st = (lambda f: 1 + f * f) if rule == "square" else (lambda f: 1 + 3 * f * f / (3 + f * f)); f0 = np.sqrt(s)
    r0 = 1e-4 / max(1, f0); rhs = lambda r, y: [y[1], -2 * y[1] / r - st(y[0]) * y[0], 0.5 * (st(y[0]) * y[0] ** 2 + y[1] ** 2) * r * r]
    R = 500.0; S = solve_ivp(rhs, (r0, R), [f0 * (1 - st(f0) * r0 ** 2 / 6), -f0 * st(f0) * r0 / 3, 0], method="DOP853", rtol=1e-10, atol=1e-12, dense_output=True)
    r = np.linspace(R - 200, R, 20001); f, g = S.sol(r)[:2]; u = r * f; v = f + r * g; A = np.sqrt(np.mean(u * u + v * v))
    rr = np.linspace(r0, 200, 100001); ff = S.sol(rr)[0]; E = np.sqrt(ff ** 2 + S.sol(rr)[1] ** 2); k = np.nonzero(E ** 2 > min(1.0, s / 4))[0][-1]
    return dict(rule=rule, s=s, tail=A / f0, edge=float(rr[k]), Q=float(S.sol(rr[k])[2] * 4 / A ** 2))
out = [run(rule, s) for rule in ("square", "level") for s in (0.001, 0.1, 0.3, 1, 3, 5, 7, 10, 20, 30, 50, 70, 85, 100)]
for o in out: print(o["rule"], o["s"], "tail %.4f  S^-1/4 %.4f  edge %.2f  Q %.2f" % (o["tail"], o["s"] ** -0.25, o["edge"], o["Q"]))
json.dump(out, open(sys.argv[1], "w"))
