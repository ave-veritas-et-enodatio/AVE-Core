"""Arithmetic on measured strengths: what three strands ask for (Q720), what the sea gives by itself (Q721), the room for a quark's end (Q722), how alike the strands have to be (Q723, Q724, Q726) and where the strengths would meet (Q725).
Inputs: Planck's constant, light's speed, and at 91.19 GeV light 1/127.951, the weak mixing 0.23122, the strong push 0.1180. Six kinds of quark count all the way, second order."""
import json, math
import numpy as np

HC = 1.973269804e-16                                                                              # GeV m
MZ, LIGHT, MIX, STRONG = 91.1876, 127.951, .23122, .1180; GRAIN = 5e-28; read = lambda n: json.load(open(n)); at = lambda d: math.log(HC / d / MZ); size = lambda t: HC / (MZ * math.exp(t))
three, weak, hyper = (lambda t: 1 / STRONG + 7 / (2 * math.pi) * t), (lambda t: LIGHT * MIX + 19 / 6 / (2 * math.pi) * t), (lambda t: .6 * LIGHT * (1 - MIX) - 4.1 / (2 * math.pi) * t); light = lambda t: 5 / 3 * hyper(t) + weak(t)      # one over each strength
t = at(GRAIN); r = {"at the voxel's scale, one over": {"strong push": three(t), "light": light(t), "weak push": weak(t)}, "energy of the scale, GeV": HC / GRAIN}

# ---- Q720 ----
ratio = three(t) / light(t); m = (ratio / 1.5 - 1) / (ratio / 1.5 + 2); meet = (light(0) - three(0) / 1.5) / ((light(0) - light(1)) + (three(1) - three(0)) / 1.5)
r["Q720"] = {"light over the strong push": ratio, "without mutual help": 1.5, "mutual coupling needed": m, "least that three strands allow": -.5, "without help the two would fit at a spacing of, m": size(meet), "own cost of a unit on one strand, over hbar c / 4 pi": None}
self_cost = 4 * math.pi / three(t) / 2 / (1 - m); r["Q720"]["own cost of a unit on one strand, over hbar c / 4 pi"] = self_cost; assert abs(3 * self_cost * (1 + 2 * m) - 4 * math.pi / light(t)) < 1e-12

# ---- Q721: the sea of section 9AG ----
AL = 137.035999; log = 2 / (3 * math.pi); sea = {}
for left, points in ((.2, 32), (.1, 44), (.05, 52), (.025, 60), (.0125, 64)):
    x = float(np.mean(read("../storebalance/light_%g_%d_electric.json" % (left, points))["electric"])) * AL; sea[left] = [x, x - log * math.log(2 / left)]      # one unit of charge, one kind; then with the part that belongs to waves longer than the voxel taken off (hbar c / d is 2 hops)
six = {k: 3 * v[1] for k, v in sea.items()}; whole = {k: 3 * v[0] for k, v in sea.items()}                                                                     # six kinds, half a share each
r["Q721"] = {"one kind with a unit of charge, all, and at the grain alone": sea, "six kinds, strong push, at the grain alone": six, "six kinds, strong push, all the way down to that leftover": whole, "asked for": three(t), "the proton would weigh too much by": math.exp(2 * math.pi / 7 * (three(t) - six[.0125])), "and with the larger figure at a leftover of 0.2": math.exp(2 * math.pi / 7 * (three(t) - whole[.2]))}

# ---- Q722 ----
factor = 4 / 3 / three(t) * AL; own = {"up": 4 / 9 * AL / light(t), "down": 1 / 9 * AL / light(t)}
r["Q722"] = {"push on a quark's end over light on the electron's": factor, "shift in voxels and gaps": [.033 * factor, .039 * factor], "with its own light as well": {k: [.033 * (factor + v), .039 * (factor + v)] for k, v in own.items()}}

# ---- Q723, Q724, Q726 ----
W = 1.7929 / 4; charge = W / (2 * 8 / (2 * math.sqrt(3)))                                          # a unit on one voxel of the four-port net: half its square times this over the contact's store, 4/sqrt(3) in eps0 d
g2 = 4 * math.pi / three(t); hopunit = 2.; quark, carrier = charge * g2 * 4 / 3 * hopunit, charge * g2 * 3 * hopunit; mk = read("marks_16.json"); lam, lam2, lamw = mk["unlike strands"]["with the product of the roots"][0], mk["unlike strands"]["pull in second order alone"][0], mk["own way"]["pull"][0]; G2 = float(np.mean(mk["hop between second neighbors, one strand"]))
delta = lambda kinds, l=lam: math.sqrt(2 * carrier / l / kinds); own_way = lambda kinds: math.sqrt(4 * carrier / 9 / lamw / kinds)
r["marks"] = {"cost factor on one voxel": charge, "a quark's load on one voxel, hops": quark, "a carrier's load on one voxel, hops": carrier, "Q723 delta": {n: delta(n) for n in (1, 2, 3, 6)}, "delta, second order alone": delta(6, lam2), "delta if the pull were twice as strong, and half": [delta(6, 2 * lam), delta(6, lam / 2)], "Q724 w": {n: own_way(n) for n in (1, 2, 3, 6)}, "w if the pull were twice as strong, and half": [own_way(12), own_way(3)], "w if the hop skipped the contacts' turns": {n: 3 * quark / 16 / (2 * abs(G2) * n) for n in (1, 6)}, "Q726 kappa": 3 * quark / 4, "the same at other spacings": {}}
for d in (5e-28, 1e-30, 1e-35): x = 4 * math.pi / three(at(d)); r["marks"]["the same at other spacings"][d] = {"one over the strong push": three(at(d)), "delta": delta(6) * math.sqrt(x / g2), "w": own_way(6) * math.sqrt(x / g2), "kappa": 3 * quark / 4 * x / g2}

# ---- Q725 ----
root = lambda f, a=0., b=60.: a if b - a < 1e-12 else (root(f, a, (a + b) / 2) if f(a) * f((a + b) / 2) <= 0 else root(f, (a + b) / 2, b))
families = root(lambda t: light(t) - 8 / 3 * three(t)); fourth = root(lambda t: light(t) - 2 * weak(t) - 2 / 3 * three(t))
r["Q725"] = {"all stiffness from whole families: spacing, m, and GeV": [size(families), MZ * math.exp(families)], "the lepton as a fourth strand, both hands alike: spacing, m, and GeV": [size(fourth), MZ * math.exp(fourth)], "one over the strengths at the first": [light(families), three(families)], "and at the second": [light(fourth), weak(fourth), three(fourth)]}
json.dump(r, open("strengths.json", "w"), indent=1); print(json.dumps(r, indent=1))
