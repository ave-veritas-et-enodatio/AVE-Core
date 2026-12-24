"""Added after the lines were worked (descriptions, not tests): the levels compared again with every way of laying the same half turns through the doubled cell;
the stiffness checked by differences of the energy; the full range of the contact's own twist; and a static search for states of lower energy.
Usage: linkage_extra.py <folder holding cp_bloch.py> <path of hands_tests.py> <path of link_tests.py> <out json> <part: levels | hold | search>"""
import sys
PART = sys.argv[5]; SELF = __file__.replace("linkage_extra", "linkage_tests")
src = open(SELF).read(); sys.argv = sys.argv[:5]
exec(compile(src.split("# ---- Q7: which patterns")[0], "a", "exec"), globals())
exec(compile("def stiffness" + src.split("def stiffness")[1].split("q10 = {}")[0], "b", "exec"), globals())
ex = {}
if PART == "levels":
    rng = np.random.default_rng(20261224)
    for nm_, t, k in (("simple cubic", np.pi, 3), ("diamond", 2 * np.pi / 3, 4)):
        net2, offs, sign, nr, L2 = lay_sign(nets[nm_], (1,) * k); M1 = plain_fn(net2, sign); M2 = turn_fn(net2, t); Q = rng.uniform(-np.pi, np.pi, (50, 3)); tab = {}
        for f in itertools.product((0, 0.5), repeat=3):
            s = np.array(f) @ net2.G; tab[str(f)] = max(float(np.abs(np.sort(np.repeat(np.linalg.eigvalsh(M1(q + s)), 2)) - np.linalg.eigvalsh(M2(q))).max()) for q in Q)
        b = min(tab, key=tab.get); ex[nm_] = dict(best_laying=b, largest_difference=tab[b], others=sorted(v for k_, v in tab.items() if k_ != b)[:2]); log(nm_, ex[nm_])
if PART == "hold":
    for nm_, tc in (("simple cubic", np.pi), ("diamond", 2 * np.pi / 3)):
        net = nets[nm_]; rg = []
        for deg in range(0, 361, 3):
            e = lowest(stiffness(net, tc, np.radians(deg))[0], net, 8)[1]
            if e.min() > -1e-9: rg.append(deg)
        ex[nm_] = dict(stiff_at_every_third_degree_from=min(rg), to=max(rg), all_between=bool(len(rg) == (max(rg) - min(rg)) // 3 + 1)); log(nm_, ex[nm_])
        # the least of the stiffness on a finer grid near the edge, and where it sits
    def edge(lo, hi, N, up):
        for _ in range(18):
            m = (lo + hi) / 2; good = lowest(stiffness(nets["diamond"], 2 * np.pi / 3, np.radians(m))[0], nets["diamond"], N)[1].min() > -1e-9
            if good == up: hi = m
            else: lo = m
        return (lo + hi) / 2
    ex["diamond edges, grids of 8 and 12"] = [edge(30, 60, 8, True), edge(30, 60, 12, True), edge(180, 220, 8, False), edge(180, 220, 12, False)]; log(ex["diamond edges, grids of 8 and 12"])
    # check of the second derivative against the energy itself, one cell repeated (wave vector nought), random small turns
    net = nets["diamond"]; rng = np.random.default_rng(5); t0 = np.radians(95); tc = 2 * np.pi / 3; D = stiffness(net, tc, t0)[0](np.zeros(3)).real
    def E(w):
        tot = 0
        for (i, j, T) in net.edges:
            v = net.B[j] + np.array(T) @ net.A - net.B[i]; e = [spin(x / max(np.linalg.norm(x), 1e-300), np.linalg.norm(x)) for x in w]; c = 0.5 * np.trace(spin(v, t0).conj().T @ e[j] @ spin(v, tc) @ e[i].conj().T).real; tot += 2 * (1 - c * c)
        return tot
    w = rng.normal(size=(2, 3)); w /= np.linalg.norm(w); h = 1e-3; ex["second derivative by differences and by formula"] = [float((E(h * w) + E(-h * w) - 2 * E(0 * w)) / h ** 2), float(w.ravel() @ D @ w.ravel())]; log(ex["second derivative by differences and by formula"])
if PART == "search":
    net = nets["diamond"]; tc = 2 * np.pi / 3
    def block(N):
        id_ = lambda s, R: s + 2 * ((R[0] % N) * N * N + (R[1] % N) * N + (R[2] % N)); I, J, V = [], [], []
        for R in itertools.product(range(N), repeat=3):
            for (i, j, T) in net.edges: I.append(id_(i, R)); J.append(id_(j, tuple(a + b for a, b in zip(R, T)))); V.append(net.B[j] + np.array(T) @ net.A - net.B[i])
        return np.array(I), np.array(J), np.array(V), 2 * N ** 3
    def qm(a, b):
        return np.stack([a[:, 0] * b[:, 0] - (a[:, 1:] * b[:, 1:]).sum(1), *(a[:, 0:1] * b[:, 1:] + b[:, 0:1] * a[:, 1:] + np.cross(a[:, 1:], b[:, 1:])).T], 1)
    for N in (2, 4):
        I, J, V, n = block(N); cj = np.array([1, -1, -1, -1.0])
        for deg in (50, 60, 80, 100, 140, 160):
            q0 = np.concatenate([np.full((len(V), 1), np.cos(np.radians(deg) / 2)), np.sin(np.radians(deg) / 2) * V], 1); q0c = q0 * cj
            def f(x):
                q = x.reshape(n, 4); nn = np.linalg.norm(q, axis=1, keepdims=True); u = q / nn; a = u[I]; b = u[J]
                c = (qm(q0, a) * b).sum(1); E = 2 * (1 - c * c); g = np.zeros((n, 4)); np.add.at(g, J, (-4 * c)[:, None] * qm(q0, a)); np.add.at(g, I, (-4 * c)[:, None] * qm(q0c, b))
                g = (g - (g * u).sum(1, keepdims=True) * u) / nn; return E.sum() / n, g.ravel() / n
            rng = np.random.default_rng(deg); best = min(minimize(f, rng.normal(size=4 * n), jac=True, method="L-BFGS-B", options=dict(maxiter=3000, ftol=1e-14, gtol=1e-9)).fun for _ in range(20 if N == 2 else 12))
            ex["block %d, own twist %d" % (N, deg)] = dict(least_found_per_sphere=float(best), closed_state=float(2 * (1 - np.cos(tc - np.radians(deg)))), not_turned=float(2 * (1 - np.cos(np.radians(deg))))); log(N, deg, ex["block %d, own twist %d" % (N, deg)])
json.dump(ex, open(OUT, "w"), indent=1)
