"""Added after the lines were worked: with the opening inductor, where exactly the first pattern forms, and whether the clean ripple then starts from nought or jumps.
Usage: jump_tests.py <folder holding cp_bloch.py> <hands_tests.py> <link_tests.py> <linkage_tests.py> <out json> where | jump:<power>:<direction> | settle:<power>:<direction>:<load> <folder of align_defs.py and neutral_tests.py> <folder of ripple_tests.py and size_tests.py>
jump: for each rest rate, the load at which a settled state with that ripple exists: the root of a fixed set of equations. If it falls as the ripple grows, the ripple cannot start small."""
import os, sys, json, itertools, numpy as np
from scipy.optimize import brentq
OUTJ, JOBJ = sys.argv[5], sys.argv[6]; HERE = os.path.dirname(os.path.abspath(__file__)); out = {}
if JOBJ == "where":
    sys.argv[6] = "6"; _q = open(os.path.join(HERE, "loaded_tests.py")).read(); exec(compile(_q[:_q.index('r["answers"] = {}')], "loaded_definitions", "exec"), globals())
    for way in ("strength", "energy"):
        for p in (.5, 1.):
            g_ = lambda L_: gain(push(p, L_ / f0, way=way)); top = brentq(lambda L_: g_(L_)["gain"] - 1, .2, .9, xtol=1e-4); cl = brentq(lambda L_: g_(L_)["clean_ripple_gain"] - 1, .2, .9, xtol=1e-4); d = g_(top); out[f"{way}, power {p}"] = dict(load_at_first_pattern=top, load_for_the_clean_ripple=cl, first_is_clean=d["first_is_clean"], period=d["period"], at_the_set_limit=aI * f0)
    L1 = aI * f0 * 16 * np.pi ** 2 * al; out["the other current limit the corpus prints"] = dict(load=L1, **{f"{way}, power {p}": dict(own_flow_answer=-push(p, L1 / f0, way="strength", own=True)[3] * abs(B0), **g(p, way)) for g in (lambda p, way: gain(push(p, L1 / f0, way=way)),) for way in ("strength", "energy") for p in (.5, 1.)})
else:
    MODE, PW, dr = JOBJ.split(":")[:3]; PW = float(PW); _z = open(os.path.join(sys.argv[8], "size_tests.py")).read(); __file__ = os.path.join(sys.argv[8], "size_tests.py"); sys.argv[6] = "x"; exec(compile(_z[:_z.index("ev, od = ")], "size_definitions", "exec"), globals())
    n_dir = dict(d=np.ones(4) / 2, a=np.array([1., 0, 0, 0]))[dr]; Xc = n_dir @ X; Xn = Xc / (Xc @ Xc); gx, gw = np.polynomial.legendre.leggauss(16); kf = np.linalg.solve(np.asarray(net2.G).T, K)
    def points(m, N): STR = 1 - max(.05, min(.6, 2.5 * m)); u = (np.arange(N) + .5) / N; g1 = u - STR / (2 * np.pi) * np.sin(2 * np.pi * u); w1 = 1 - STR * np.cos(2 * np.pi * u); P3 = np.array(list(itertools.product(range(N), repeat=3))); return (kf + g1[P3]) @ net2.G, w1[P3].prod(1) / N ** 3
    def state(t, ep, KS, WT):
        h = np.zeros((len(KS), n0, n0), complex); ph = np.exp(1j * KS @ disp.T) * amps
        for i in range(len(rows)): h[:, rows[i], cols[i]] += ph[:, i] * t[of[i]]
        h[:, range(n0), range(n0)] += ep; _, W_ = np.linalg.eigh(h); a = W_[:, :, :occ]; ro = np.einsum("krn,kcn->krc", a.conj(), a); n = np.einsum("k,kss->s", WT, ro).real; B = np.zeros(nb)
        for i in range(len(rows)): B[of[i]] += float((WT * (ph[:, i] * ro[:, rows[i], cols[i]]).real).sum())
        return n, B
    def fields(n, B, L_, nu, Bu):
        fu = 2 * nu - 2 * nu ** 2 + Bu ** 2 / 2; a = L_ / fu; n1, n2 = n[ends[:, 0]], n[ends[:, 1]]; f = lambda b: n1 + n2 - 2 * n1 * n2 + b * b / 2; t = ((1 - a * f(B)) / (1 - L_)) ** (-PW / 2); ep = np.zeros(n0)
        for x, w in zip(gx, gw): b = B * (x + 1) / 2; T1 = ((1 - a * f(b)) / (1 - L_)) ** (-PW / 2) * (PW / 2) / (1 - a * f(b)); np.add.at(ep, ends[:, 0], B * w / 2 * T1 * a * (1 - 2 * n2)); np.add.at(ep, ends[:, 1], B * w / 2 * T1 * a * (1 - 2 * n1))
        return t, ep - ep.mean()
    if MODE == "jump":
        for m, N in ((.03, 16), (.06, 16), (.1, 16), (.15, 14), (.2, 14), (.3, 12), (.4, 12)):
            KS, WT = points(m, N); nu, Bu = state(np.ones(nb), np.zeros(n0), KS, WT); nu, Bu = float(nu.mean()), float(Bu.mean()); t, ep = 1 + m * Xc, np.zeros(n0); lo = .5
            for it in range(60):
                n, B = state(t, ep, KS, WT); amp = lambda L_: float(fields(n, B, L_, nu, Bu)[0] @ Xn) - m; hi = 1e-6 + 1 / max((n[ends[:, 0]] + n[ends[:, 1]] - 2 * n[ends[:, 0]] * n[ends[:, 1]] + B * B / 2)) * (2 * nu - 2 * nu ** 2 + Bu ** 2 / 2); hi = min(hi - 2e-6, .999); L_ = brentq(amp, 1e-4, hi) if amp(hi) > 0 else np.nan
                if np.isnan(L_): break
                t2, e2 = fields(n, B, L_, nu, Bu); ch = max(abs(t2 - t).max(), abs(e2 - ep).max()); t, ep = .3 * t + .7 * t2, .3 * ep + .7 * e2
                if ch < 1e-9: break
            e = np.linalg.eigvalsh(Md(K) + pattern(K, np.concatenate([ep, t - 1]))); out[str(m)] = dict(load=float(L_), change=float(ch), rounds=it + 1, rest_rate=float(e[4] - e[3]) / 2, split=float(e[7] - e[4]), strongest=float(t.max()), weakest=float(t.min()), charge_spread=float(n.max() - n.min())); print(m, out[str(m)], flush=True)
    else:
        LL = float(JOBJ.split(":")[3]); KS, WT = points(.4, 12); nu, Bu = state(np.ones(nb), np.zeros(n0), KS, WT); nu, Bu = float(nu.mean()), float(Bu.mean())
        def energy(n, B): fu = 2 * nu - 2 * nu ** 2 + Bu ** 2 / 2; a = LL / fu; n1, n2 = n[ends[:, 0]], n[ends[:, 1]]; return sum(float((B * w / 2 * ((1 - a * (n1 + n2 - 2 * n1 * n2 + (B * (x + 1) / 2) ** 2 / 2)) / (1 - LL)) ** (-PW / 2)).sum()) for x, w in zip(gx, gw)) / n0, float((a * (n1 + n2 - 2 * n1 * n2 + B * B / 2)).max())
        E0 = energy(np.full(n0, nu), np.full(nb, Bu))[0]
        for m in (.05, .5):
            t, ep = 1 + m * Xc, np.zeros(n0); bad = None
            for it in range(400):
                n, B = state(t, ep, KS, WT); E_, top = energy(n, B)
                if not top < .9999: bad = top; break
                t2, e2 = fields(n, B, LL, nu, Bu); ch = max(abs(t2 - t).max(), abs(e2 - ep).max()); t, ep = .5 * t + .5 * t2, .5 * ep + .5 * e2
                if ch < 1e-8: break
            e = np.linalg.eigvalsh(Md(K) + pattern(K, np.concatenate([ep, t - 1]))); out[str(m)] = dict(start=m, load=LL, change=float(ch), rounds=it + 1, port_past_its_limit=bad, energy_below_even_per_voxel=float(E0 - E_), highest_load_on_a_port=top, half_gap=float(e[4] - e[3]) / 2, split=float(e[7] - e[4]), strongest=float(t.max()), weakest=float(t.min()), charge_spread=float(n.max() - n.min())); print(m, out[str(m)], flush=True)
json.dump(out, open(OUTJ, "w"), indent=1, default=float); print(json.dumps(out, default=float))
