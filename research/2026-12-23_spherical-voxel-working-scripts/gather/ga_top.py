"""Added after: what the heaviest quark does to the choice of one hand, one strand and one label. Usage: ga_top.py
If both supplies are coats of plain ends, a top quark turns its hand by giving a plain end to one coat and taking one from the other. In between it is a go-between: a twisted thing with an end on its own strand and an
opposite end on the neutral, without a label. The pull y of that is at least the top quark's own pull on the tie, 0.457 at the ground's scale (higgs.json). The strands do not tell the phases from the neutral up there,
so the go-between belongs to a table of 4 x 4 less its trace, and every such pair that gets a weight trembles as well. Units as in ga_hand.py."""
import json, math
import numpy as np
from scipy.optimize import brentq

from ga_hand import G2, G4, KIND, grow, phi, stay_out, weights

STRENGTHS = np.array([G4] * 15 + [G2] * 6)
TOP = json.load(open("higgs.json"))["at the ground's scale"]["top quark's pull"]


def pairs(f, y):
    """Weights of the twisted ends that a filling f (four strands x two labels, one hand) joins to the go-betweens."""
    f = f.reshape(4, 2)
    less = np.eye(16) - np.outer(np.eye(4).ravel(), np.eye(4).ravel()) / 4                                 # no trace
    M = np.zeros((8, 16), complex)
    for a in range(4):
        for l in range(2):
            for b in range(4):
                M[2 * a + l, 4 * a + b] = f[b, l].conj()
    return y * np.linalg.svd(M @ less, compute_uv=False)


def cost(f, y):
    """Trembling a grain of all carriers and of the twisted ends, for a filling of right-hand kinds f (8 numbers)."""
    whole = np.zeros(16, complex)
    whole.reshape(4, 2, 2)[:, 1, :] = f.reshape(4, 2)
    e = np.maximum(np.linalg.eigvalsh(weights(whole, STRENGTHS)), 0)
    return 1.5 * sum(grow(x) for x in e), -2 * sum(grow(m * m) for m in pairs(f, y))


if __name__ == "__main__":
    one, two = np.zeros(8, complex), np.zeros(8, complex)
    one[6] = 1                                                                                             # the neutral, label up
    two[6] = two[5] = math.sqrt(.5)                                                                        # half on the neutral with label up, half on a phase with label down
    stiff = json.load(open("../minus/instep.json"))
    coat = {side: {"v": math.sqrt(stiff[side]["stiffness along the three axes"][0] / 2), "push of plain ends on each other, energy a grain": 9 * stiff[side]["by hand"]["ends to a grain"] ** 2} for side in ("cheap side", "dear side")}
    out = {"top quark's pull at the ground's scale": TOP, "over the strands' strength": TOP / G4, "strength of the coat in the medium of section 9CE": coat, "weights joined, one strand": sorted(pairs(one, 1.).round(6).tolist())[::-1], "two strands": sorted(pairs(two, 1.).round(6).tolist())[::-1]}
    rows = {}
    for v in (.3, coat["cheap side"]["v"], 1., 3.):
        MX2 = G4 ** 2 * v * v / 2
        carriers = stay_out(v, KIND(3, 0, 0), STRENGTHS)
        ends = lambda y: -y * y * (3 * phi((y * v) ** 2) + .75 * phi(.75 * (y * v) ** 2))
        c1, e1 = cost(v * one, TOP); c2, e2 = cost(v * two, TOP)
        rows["%.3f" % v] = {
            "weight squared of a left-hand plain end over M_X^2: carriers, twisted ends, sum": [carriers / MX2, ends(TOP) / MX2, (carriers + ends(TOP)) / MX2],
            "pull at which the two are equal": brentq(lambda y: carriers + ends(y), .05, 2.),
            "two strands less one, energy a grain: carriers, twisted ends, sum": [c2 - c1, e2 - e1, c2 - c1 + e2 - e1],
            "sum over v^4": (c2 - c1 + e2 - e1) / v ** 4}
    out["coats"] = rows
    v = coat["cheap side"]["v"]; r = rows["%.3f" % v]; own = coat["cheap side"]["push of plain ends on each other, energy a grain"]
    out["in that medium: how much better like ends have to get on than unlike ones, over their push on each other"] = {"to stay on one strand": -2 * r["two strands less one, energy a grain: carriers, twisted ends, sum"][2] / own, "to stay on one hand": -r["weight squared of a left-hand plain end over M_X^2: carriers, twisted ends, sum"][2] * G4 ** 2 * v ** 4 / 2 / own}
    json.dump(out, open("top.json", "w"), indent=1)
    print(json.dumps(out, indent=1))
