"""Added after the lines were worked: the ends of the range of the contact's own twist that holds diamond's closed state, with the least stiffness looked for between grid points.
Usage: linkage_edge.py <folder holding cp_bloch.py> <path of hands_tests.py> <path of link_tests.py> <out json>"""
import sys
SELF = __file__.replace("linkage_edge", "linkage_tests"); src = open(SELF).read()
exec(compile(src.split("# ---- Q7: which patterns")[0], "a", "exec"), globals())
exec(compile("def stiffness" + src.split("def stiffness")[1].split("q10 = {}")[0], "b", "exec"), globals())
net = nets["diamond"]; tc = 2 * np.pi / 3
def least(deg):
    D = stiffness(net, tc, np.radians(deg))[0]; K, e = lowest(D, net, 14); lo = e[:, 0]; best = lo.min(); f = lambda k: float(np.linalg.eigvalsh(D(k))[0])
    for i in np.argsort(lo)[:40:5]: best = min(best, minimize(f, K[i] + 0.02, method="Nelder-Mead", options=dict(maxfev=150)).fun)
    return best
def edge(lo, hi, up):
    for _ in range(11):
        m = (lo + hi) / 2; good = least(m) > -1e-7
        if good == up: hi = m
        else: lo = m
    return lo, hi
r = dict(lower=edge(42, 60, True), upper=edge(180, 205, False)); log(r); json.dump(r, open(OUT, "w"))
