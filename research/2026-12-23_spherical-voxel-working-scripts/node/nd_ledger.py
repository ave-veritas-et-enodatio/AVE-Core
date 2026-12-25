"""Energy in, stored and out for a node on every voxel, and what follows from the stretch by a line of arithmetic. All in hops and GeV per voxel.
Also (added after) how much of a weak joint between two waves is left for waves that reach it through a frozen node, with a check on small nodes.

Reads out/step_*.json and out/behind_inside_9.json. Writes out/ledger.json."""
import json, math, os, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "ohms"), os.path.join(HERE, "..", "barrier")]
from br_loads import inside                                  # noqa: E402
from nd_step import STEEP, STEP, TIED, VOLUME                # noqa: E402
from nd_voxel import anticommuting, levels, real_waves       # noqa: E402
from oh_load import parts                                    # noqa: E402

HBAR_C, WEAK = 1.973269804e-16, 2 * math.pi / 40             # GeV m; the weak force's strength at a voxel, half of 4 pi alpha, because turns count double
read = lambda name: json.load(open(os.path.join(HERE, "out", f"step_{name}.json")))



def passed(n, k):
    """A weak joint m between the waves of a node, along one of its directions, is a field 2 m on its pointer. A wave that hops on with strength a and
    off again behind the joint sees m times a^2 / V^2 times this number, to first order in m and at rest."""
    v, f = levels(n, k), (k + n - 1) / n
    return 2 * (2 * f / (v["first"] * v["one"]) + (f - .5) / v["one"] ** 2)


def passed_exactly(n, k, m=1e-4):
    D = 8 * k
    x, M = [w.toarray() for w in real_waves(D // 2)], anticommuting(n, D)
    Q = [1j / 4 * sum(A[a, b] * (x[a] @ x[b]) for a, b in zip(*np.nonzero(np.triu(A)))) for A in M]
    e, U = np.linalg.eigh(-sum(q @ q for q in Q) / 2 + 2 * m * Q[0])
    b = U.conj().T @ (x[0] @ U[:, 0])
    y = U[:, 1:] @ (b[1:] / (e[1:] - e[0]))
    row = M[0][:, 0]
    return abs(sum(r * np.vdot(w @ U[:, 0], y) for r, w in zip(row, x)) / (row @ row)) / m


if __name__ == "__main__":
    v, out = levels(10, 8), {}
    out["joint passed on by a frozen node, times (step / V)^2"] = passed(10, 8)
    out["the same on small nodes, by formula and by writing out all states"] = [[n, k, passed(n, k), float(passed_exactly(n, k))] for n, k in ((4, 1), (5, 1), (6, 1), (7, 1))]
    assert all(abs(a / b - 1) < 1e-4 for _, _, a, b in out["the same on small nodes, by formula and by writing out all states"])
    H = parts(8, gap=False, **{a: b for a, b in inside(STEP, STEEP, TIED, "plain").items() if a != "j"}).sum(0)
    steps = np.linalg.svd(H[-16:-8, -8:])[1][[0, -1]].tolist()             # the row's strong and its weak step from one place to the next, at rest
    out["steps of the row at rest, hops"] = steps
    hop = {d: HBAR_C / d / (4 * TIED / 3) for d in (3.5e-29, 1e-31)}       # an electron crosses a port length in this time at light's speed
    out["one hop, GeV"] = hop
    for where, name in (("whole last depth", "inner_whole_8_10"), ("own part", "inner_own_8_10")):
        r = read(name)["one family"]["full"]
        V, U = r["end"], v["tie"] * r["end"]
        # a node's states: tied, and on the average over all fillings of its places (each of the ten pairings squared has the mean 2)
        tied, loose = v["lowest"] * V, -V / 2 * 10 * 2
        g = 3 * v["share"] + v["tie"] * ((1 - v["share"]) / (v["one"] + v["other"] - v["first"]) - 1 / (2 * v["one"]))
        J = v["first"] * V / g                               # the pull at the end of the stretch
        nodes = 2 if where.startswith("whole") else 1
        out[where] = {"V at the end": V, "nodes a voxel": nodes, "level of one tied node, hops": tied, "untied, on the average": loose, "given off when one node ties its waves": loose - tied, "one wave added or taken away costs, hops": v["one"] * V, "first turn, hops": v["first"] * V,
                      "most that falling in step gives off, per node": J, "in GeV at 3.5e-29 m, per voxel": {"tied node": nodes * tied * hop[3.5e-29], "falling in step, at most": nodes * J * hop[3.5e-29]},
                      # a slow turn of all pointers by q per port length costs J q^2 / 6 a node: a stiffness, and the weight in step of the forces' waves
                      # that the pointer carries, color's or the weak force's
                      "weight of color's waves or of the W in step, hops": math.sqrt(WEAK * nodes * J / (3 * VOLUME / 2) * 4 * TIED / 3)}
        # just past the end neighbors agree over xi = 1 / sqrt(6 (E_1 / g J - 1)) port lengths, and E_1 / g J = (V / V_end)^2 (by head)
        above = lambda x: 100 * (math.sqrt(1 + 1 / (6 * x * x)) - 1)
        out[where]["strength above the end, in per cent, at which neighbors still agree over so many port lengths"] = {str(x): above(x) for x in (1, 2, 4)}
        p = json.load(open(os.path.join(HERE, "out", "behind_inside_9.json")))[where]["against V"]
        i = next(i for i, x in enumerate(p) if x["V"] > V)
        t = (V - p[i - 1]["V"]) / (p[i]["V"] - p[i - 1]["V"])
        twin = p[i - 1]["lightest twin, hops"] * (1 - t) + p[i]["lightest twin, hops"] * t
        out[where] |= {"twin's weight at the end of the stretch, hops": twin, "in GeV at 3.5e-29 m": twin * hop[3.5e-29], "twin's own length there, port lengths": 4 * TIED / 3 / twin, "strip in which neighbors agree over more than that, per cent": above(4 * TIED / 3 / twin)}
    out["share of the coat's joint that frozen last places pass on at the end of the stretch, by the strong and by the weak step"] = [passed(10, 8) * (a / out["whole last depth"]["V at the end"]) ** 2 for a in steps]
    out["pair of twins of half a hop each, GeV"] = {str(d): h for d, h in hop.items()}
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(HERE, "out", "ledger.json"), "w"), indent=1)
