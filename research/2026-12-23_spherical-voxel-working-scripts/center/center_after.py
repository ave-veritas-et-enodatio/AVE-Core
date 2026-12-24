"""Added after line Q63 was worked: how many further ports of the four neighbors can shut before the caught level is lost.
Usage: center_after.py <the same five arguments as center_tests.py> <rest rate> <folder of center_tests.py>"""
import os, sys
rate = sys.argv[6]; sys.argv[6] = "group:" + rate; _c = open(os.path.join(sys.argv[7], "center_tests.py")).read(); exec(compile(_c[:_c.index('if KIND == "group":')], "center_definitions", "exec"), globals())
_g = _c[_c.index('if KIND == "group":'):_c.index("    g, rows = greens(n), []")]; exec(compile(_g, "center_group_definitions", "exec"), globals())
g = greens(n); out_ = {}
for a in (0, 2):
    con = CL[a][1]; WG = np.zeros((16, len(xs)))
    for extra in range(0, 13):
        kinds = {}
        sets = list(itertools.combinations(range(4, 16), extra)); sets = sets if len(sets) <= 220 else [sets[i] for i in np.random.default_rng(5).choice(len(sets), 220, replace=False)]
        have = 0; pl = []
        for ch in sets:
            sh = [0, 1, 2, 3] + list(ch); W = np.zeros((17, 17))
            for c in sh: i, j, s = con[c]; W[i, j] = W[j, i] = -s
            u = sorted({x for c in sh for x in con[c][:2]}); f = [np.linalg.slogdet(np.eye(len(u)) - W[np.ix_(u, u)] @ g[a][e][np.ix_(u, u)]) for e in range(len(Es))]; v = np.array([s * np.exp(l) for s, l in f]); at = [float(xs[i] - v[i] * (xs[i + 1] - xs[i]) / (v[i + 1] - v[i])) for i in range(len(xs) - 1) if v[i] * v[i + 1] < 0]
            have += bool(at); pl += at
        out_["%d:%d" % (a, extra)] = dict(tried=len(sets), with_a_level=have, places=[round(min(pl), 3), round(max(pl), 3)] if pl else None)
res.update(rest_rate=m, by_center_and_further_ports_shut=out_); log(json.dumps(res)); json.dump(res, open(OUTFILE, "w"), indent=1, default=float)
