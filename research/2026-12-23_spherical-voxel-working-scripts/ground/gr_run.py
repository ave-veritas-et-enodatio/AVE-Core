"""Where the push between the strands takes hold, with and without a ground (Q740), and how strongly the medium's own pushes draw two ends together on one grain (Q741).
Inputs: Planck's constant and light's speed inside the units; the strengths where they meet (../cable/strengths.json, from light, the weak push and the strong push measured at the Z's weight); the strong push measured at the Z's weight, 0.1180.
Growth of a push with distance to second order (standard); n kinds of heavy-and-light ends that feel it with both hands."""
import json, math
from scipy.integrate import solve_ivp

HC = 1.973269804e-16; MZ, STRONG = 91.1876, .1180; MASS = {4: 1.27, 5: 4.18, 6: 172.5}                                                                    # GeV m; GeV; weights at which a kind of quark drops out, GeV
two_loop = lambda N, n: ((11 * N - 2 * n) / 3, 34 * N * N / 3 - 10 * N * n / 3 - (N * N - 1) / N * n)


def holds(N, n, one_over, r0, second=True, reach=1.):
    """The distance at which the strength reaches `reach`, from one over the strength at r0. x = ln(r/r0)."""
    b0, b1 = two_loop(N, n); f = lambda x, y: [-(b0 / (2 * math.pi) + second * b1 / (8 * math.pi ** 2) / y[0])]; end = lambda x, y: y[0] - 1 / reach; end.terminal = True
    s = solve_ivp(f, (0, 200), [one_over], events=end, rtol=1e-11, atol=1e-13); return r0 * math.exp(s.t_events[0][0])


def three_phases(reach=1., strong=STRONG, second=True):
    """The same for the measured strong push, from the Z's weight outward, with the heavier kinds dropping out on the way."""
    y, mu = 1 / strong, MZ
    for n, stop in ((5, MASS[5]), (4, MASS[4]), (3, None)):
        b0, b1 = two_loop(3, n); f = lambda x, y: [-(b0 / (2 * math.pi) + second * b1 / (8 * math.pi ** 2) / y[0])]; end = lambda x, y: y[0] - 1 / reach; end.terminal = True
        s = solve_ivp(f, (0, math.log(mu / stop) if stop else 50), [y], events=end, rtol=1e-11, atol=1e-13)
        if len(s.t_events[0]): return HC / (mu * math.exp(-s.t_events[0][0]))
        y, mu = s.y[0, -1], stop


if __name__ == "__main__":
    meet = json.load(open("../cable/strengths.json"))["Q725"]; size, scale = meet["the lepton as a fourth strand, both hands alike: spacing, m, and GeV"]; light, weak, strands = meet["and at the second"]; out = {}
    # ---- Q740 ----
    out["Q740"] = {"start: distance, m, and one over the strands' strength": [size, strands], "no ground, takes hold at, m": holds(4, 6, strands, size), "first order only": holds(4, 6, strands, size, False), "where the strength reaches 0.5, 2 and 3": [holds(4, 6, strands, size, True, x) for x in (.5, 2, 3)],
                   "with the ground, the three phases, m": three_phases(), "with the strong push at the ends of what is measured, 0.1171 and 0.1189": [three_phases(1., s) for s in (.1171, .1189)], "first order only, three phases": three_phases(1., STRONG, False), "where that strength reaches 0.5, 2 and 3": [three_phases(x) for x in (.5, 2, 3)]}
    # ---- Q741 ----
    near = .2527310098587; g = lambda o: 4 * math.pi / o; S = g(strands) * near; L = g(weak) * near                                                      # Watson's number over two: a charge's voltage on its own place of a cubic grid
    out["Q741"] = {"voltage on its own grain, for one unit": near, "in units of hbar c over a": {"two like ends on the neutral, the filling's own pairs": S * 3 / 8 + L / 4, "of it the strands' and the labels' part": [S * 3 / 8, L / 4], "two unlike ends, strands and labels odd": -S * 5 / 8 - L * 3 / 4, "like strands, labels odd": S * 3 / 8 - L * 3 / 4, "unlike strands, labels even": -S * 5 / 8 + L / 4, "an end with a mirrored end of the other hand": -S * 15 / 8},
                   "asked for by section 9CE, hbar v over a": {k: json.load(open("../minus/pull_24.json"))[k]["pairs at rest"]["least pull between like ends of opposite spin"] for k in ("cheap side", "dear side")}}
    q = out["Q741"]; need = min(q["asked for by section 9CE, hbar v over a"].values()); q["too weak by"] = {k: need / -v for k, v in q["in units of hbar c over a"].items() if not isinstance(v, list) and v < 0}; json.dump(out, open("run.json", "w"), indent=1); print(json.dumps(out, indent=1))
