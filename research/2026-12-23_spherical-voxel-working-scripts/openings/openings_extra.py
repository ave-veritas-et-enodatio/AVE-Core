"""Added after the lines were worked, and labelled so in the result note. Usage: openings_extra.py <openings_tests.py> <out json>
(1) One opening taken all the way round, followed on one branch. (2) Each pair again by Newton's method from the same start,
as a check that the search did not step over a shallow hollow. (3) Wider pairs on our net, on the larger block.
(4) The unit alone, let go from a disturbed start. Least values and eigenvalues of fixed functions; nothing is stepped in time."""
import sys, json, re
src = open(sys.argv[1], encoding="utf-8").read(); a = src.index("# ---- Y1 the three laws"); b = src.index("# ---- the nets of cells"); c = src.index("# ---- Y3"); d = src.index("# ---- laws and the least-energy"); e = src.index("# ---- Y4 Y5"); f_ = src.index("# ---- Y6"); g = src.index("Y6 = {}")
exec(src[:a] + src[b:src.index("BLOCKS = dict")] + src[d:e] + src[f_:g]); X = {}
def setup(nm, L):
    nt = net(nm, L); nt["sv"] = solver(nt); return nt
def solver(nt):
    D = nt["D"]; K = (D @ D.T).tocsc()[1:, 1:].tocsc(); lu = spl.splu(K)
    def f(r): x = np.zeros(nt["N"]); x[1:] = lu.solve(r[1:]); return x
    return f
def shells(nt):
    adj = [[] for _ in range(nt["N"])]
    for k in range(nt["E"]): adj[nt["I"][k]].append((nt["J"][k], k)); adj[nt["J"][k]].append((nt["I"][k], k))
    dist = {0: 0}; order = [0]; pos = {0: np.zeros(3)}
    for u in order:
        for v, k in adj[u]:
            if v not in dist: dist[v] = dist[u] + 1; pos[v] = pos[u] + (nt["vec"][k] if nt["I"][k] == u else -nt["vec"][k]); order.append(v)
    return adj, dist, order, pos, np.linalg.norm(nt["vec"][0])
def pairs(nt, rmax, smax):
    adj, dist, order, pos, unit = shells(nt); seen = set(); res = []
    for v in order[1:]:
        r = round(float(np.linalg.norm(pos[v]) / unit), 4)
        if dist[v] > smax or r > rmax or (dist[v], r) in seen: continue
        seen.add((dist[v], r)); q = np.zeros(nt["N"]); q[0] = TP; q[v] = -TP; f0 = nt["D"].T @ nt["sv"](q)
        ff, gr = fall(nt, f0); en = float(U(ff).sum()); fn, p, nr, it = newton(nt, q, f0); hn = nr < 1e-9
        lc = projector_least(nt, fn) if hn else None
        res.append(dict(steps=dist[v], separation=r, search_energy=en, newton_settled=bool(hn), newton_energy=float(U(fn).sum()), newton_least_curvature=lc, held=bool(en > 1e-6 or (hn and lc > 1e-6 and U(fn).sum() > 1e-6)),
                        past_the_level=int((np.degrees(np.abs(ff)) > 90 + 1e-6).sum()) if en > 1e-6 else 0))
    return sorted(res, key=lambda x: x["separation"])
for nm, L in (("srs", 5), ("diamond", 6), ("sc", 8)):
    nt = setup(nm, L); adj = shells(nt)[0]; e0 = adj[0][0][1]; f = np.zeros(nt["E"]); prof = []
    for deg in range(0, 361, 5):
        f, push, left = follow(nt, e0, np.radians(deg), f)
        if left > 1e-9: break
        prof.append((deg, float(U(f).sum()), push))
    X[nm] = dict(followed_to=prof[-1][0], energy_there=prof[-1][1], least_push_after_nought=min(p[2] for p in prof[1:]), push_ever_nought=bool(min(p[2] for p in prof[1:]) <= 0), energy_at=[(p[0], p[1], p[2]) for p in prof if p[0] % 60 == 0], pairs=pairs(nt, 3.3, 5))
    q = np.full(nt["N"], -TP / (nt["N"] - 1)); q[0] = TP; f0 = nt["D"].T @ nt["sv"](q); rg = np.random.default_rng(5); back = []
    P = lambda x: x - nt["D"].T @ nt["sv"](nt["D"] @ x)
    fs, _, _, _ = newton(nt, q, f0)
    for amp in (0.3, 1.0, 2.0):                        # root-sum-square size of the disturbance, radians
        k = P(rg.normal(size=nt["E"])); k[:] = k * amp / np.linalg.norm(k); fe, gr = fall(nt, fs + k); back.append((amp, float(np.linalg.norm(fe - fs))))
    X[nm]["unit_disturbed_comes_back"] = back
    log(nm, {k: v for k, v in X[nm].items() if k != "pairs"}); [log("   ", p) for p in X[nm]["pairs"]]
nt = setup("srs", 8); wide = pairs(nt, 6.5, 9); X["srs_wide"] = wide; hw = [p for p in wide if p["held"]]
log("ours, wider: tried", len(wide), "held", len(hw)); [log("   ", p) for p in wide if p["held"] or p["newton_settled"]][:1]; [log("   ", p) for p in hw[:6]]
nt = setup("diamond", 10); w2 = pairs(nt, 5.0, 8); X["diamond_wide"] = w2; log("diamond, wider:", [(p["steps"], p["separation"], p["held"]) for p in w2])
json.dump(X, open(sys.argv[2], "w"), indent=1, default=float)
