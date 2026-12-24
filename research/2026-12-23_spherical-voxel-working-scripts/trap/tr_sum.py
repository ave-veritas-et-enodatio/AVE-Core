"""Puts the stored box figures together: best totals for an even push and for a tension, the resting shapes, and how the trap answers a push."""
import json, sys, numpy as np
from scipy.optimize import minimize_scalar
from tr_wall import solve, geo
w0 = {d["eta"]: d for d in json.load(open(sys.argv[2]))}; w1 = {d["eta"]: d for d in json.load(open(sys.argv[3]))}; R = w0[1.0]
tot = lambda k, V, A, kind, r=R: ((k * V ** (1 / 3)) / (r["k"] * r["V"] ** (1 / 3))) ** 0.75 if kind == "push" else ((k * A ** 0.5) / (r["k"] * r["A"] ** 0.5)) ** (2 / 3)
out = {"round": {}}
for kind, cost, p in (("push", 4 / 3 * np.pi, 3), ("tension", 4 * np.pi, 2)):     # total = k/r + b r^p, scanned over r for any b
    m = minimize_scalar(lambda x: R["k"] / np.exp(x) + cost * np.exp(p * x), bounds=(-5, 5), method="bounded", options=dict(xatol=1e-10)); r = np.exp(m.x); g = np.exp(np.linspace(-4, 4, 4001)); t = R["k"] / g + cost * g ** p
    out["round"][kind] = dict(Er=float(m.fun * r), turns=int(np.sum(np.diff(np.sign(np.diff(t))) != 0)))
out["standing"] = {k: {str(e): float(tot(d["k"], d["V"], d["A"], k)) for e, d in sorted(w0.items())} for k in ("push", "tension")}
out["whirling"] = {k: {str(e): float(tot(d["k"], d["V"], d["A"], k)) for e, d in sorted(w1.items())} for k in ("push", "tension")}
out["rest"] = {}
def inertia(k, Pz, Px, V, A, eta, kind):
    # energies in units where the wave's is 1; stresses of push: minus the volume cost; of tension: minus the wall cost times the tangent share
    if kind == "push": wall = 1 / 3; return (1 + wall, (1 + Pz) / (1 + wall), (1 + Px) / (1 + wall))
    wall = 1 / 2; return (1 + wall, (1 + Pz) / (1 + wall), (1 + Px) / (1 + wall))
for kind in ("push", "tension"):
    f = lambda e: tot(solve(e, 1, 12, "even"), *geo(e), kind); m = minimize_scalar(f, bounds=(1.05, 2), method="bounded", options=dict(xatol=1e-7)); e = m.x
    k, Pz, Px = solve(e, 1, 16, "even", True); V, A = geo(e); I = inertia(k, Pz, Px, V, A, e, kind); s = (4 * np.pi / 3 * e) ** (1 / 3)
    B3 = k / V ** (4 / 3) / 3 if kind == "push" else None; out["rest"][kind] = dict(eta=e, total=m.fun, Pz=Pz, Px=Px, along=I[1], across=I[2], mean=(I[1] + 2 * I[2]) / 3, E_times_halfwidth=k * I[0])
for name, d in (("round standing", w0[1.0]), ("flat standing", w0[0.5]), ("round whirling", w1[1.0])):
    out["rest"][name] = {q: dict(zip(("along", "across", "mean"), (lambda I: (I[1], I[2], (I[1] + 2 * I[2]) / 3))(inertia(d["k"], d["Pz"], d["Px"], d["V"], d["A"], d["eta"], q)))) for q in ("push", "tension")}
print(json.dumps(out, indent=1)); json.dump(out, open(sys.argv[1], "w"))
