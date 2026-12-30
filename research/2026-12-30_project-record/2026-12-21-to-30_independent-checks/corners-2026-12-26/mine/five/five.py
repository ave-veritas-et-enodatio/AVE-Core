"""The author's five-cornered piece (co_few.py) in a second, separate code (run/many/piece.*): is the failure of the extra-minus test
one of the part, or one of the test? Same draws as co_few.alike. K = 1 per ring before the draw."""
import sys, time
sys.path.insert(0, "/home/user/audit28/run/many")
from piece import *
TABLES["PE1"] = dict(hand=1, corner=0, part=1, directed=1, nmax=1, cap=1)     # the part and an extra minus by hand, at most one end a corner
FLAT = [(-.9, 0, 0), (0, .9, 0), (.9, 0, 0), (.6, -1.1, 0), (-.6, -1.1, 0)]
net = Net("author five", FLAT, [(0, 1), (0, 2), (0, 4), (1, 2), (2, 3), (3, 4)], [(0, 1, 2), (0, 2, 3, 4)])
def draw(d, Q):
    rng = np.random.default_rng([155, 5, Q, d])
    return dict(K=rng.uniform(.5, 1.5, 2), r=.6 * rng.uniform(.5, 1.5, 6))
def low(P, S=None, seed=5):
    rng = np.random.default_rng(seed)
    if S is None:
        x = rng.normal(size=P.dim) + 1j * rng.normal(size=P.dim)
    else:
        x = P.start(S)
    return P.lanczos(x, steps=600, tol=1e-9)
if __name__ == "__main__":
    Q, A, n = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]); t0 = time.time()
    for tie in "CT":
        Ps = {t: Piece(net, t, Q, 0, tie=tie) for t in ("E1", "P1c", "S1c", "PE1")}
        S2, _ = Ps["S1c"].total_spin2(); S2e, _ = Ps["E1"].total_spin2()
        print("ties", tie, {t: P.dim for t, P in Ps.items()}, flush=True)
        for d in range(n):
            s = draw(d, Q); out = {}
            for t, P in Ps.items():
                out[t] = low(P.set(A=A, **s))
            line = "draw %d: exclusion by hand %.6f, part %.6f | sharing %.6f, part and extra minus %.6f" % (d, out["E1"], out["P1c"], out["S1c"], out["PE1"])
            if tie == "C":
                line += " | all alike, extra minus: %.6f, over the lowest by %.4f" % ((a := low(Ps["S1c"], Q / 2)), a - out["S1c"])
            for t, m in (("S1c", S2), ("E1", S2e)):
                P = Ps[t]; rng = np.random.default_rng(1); e, v = P.lanczos(rng.normal(size=P.dim) + 1j * rng.normal(size=P.dim), steps=600, tol=1e-9, vector=True); v /= np.linalg.norm(v)
                line += " | S^2 of the ends' halves over all alike, %s: %.4f" % (t, np.vdot(v, P.on_ends(m, v)).real / (Q / 2 * (Q / 2 + 1)))
            print(line, "(%.0f s)" % (time.time() - t0), flush=True)
