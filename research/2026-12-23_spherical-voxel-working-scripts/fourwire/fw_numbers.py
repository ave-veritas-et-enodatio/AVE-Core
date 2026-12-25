"""Arithmetic on stored outputs and published figures: weights and the neutrino (Q734), how far marks may go before they stay (Q735, Q736).
Inputs: Planck's constant and light's speed inside the units; the strengths of the last step (cable/strengths.json); weights at 10^5, 10^8 and 10^12 GeV from arXiv 2009.04851, in MeV."""
import json, math

read = lambda n: json.load(open(n)); HC = 1.973269804e-16; r = {}                                  # GeV m
W = {"top": (123770, 102490, 85070), "bottom": (1908, 1502, 1194), "charm": (435, 350, 283), "strange": (37.47, 30.34, 24.76), "down": (1.88, 1.52, 1.24), "up": (.86, .69, .56), "tau": (1784.12, 1778.52, 1731.94), "muon": (105.015, 104.681, 101.936), "electron": (.49850, .49691, .48388)}
size, scale = read("../cable/strengths.json")["Q725"]["the lepton as a fourth strand, both hands alike: spacing, m, and GeV"]; light, weak, strands = read("../cable/strengths.json")["Q725"]["and at the second"]
at = lambda n, e: W[n][2] * (W[n][2] / W[n][1]) ** (math.log10(e / 1e12) / 4)                       # carried on beyond 10^12 GeV at the pace of the last four decades

# ---- Q734 ----
pairs = {"down over electron": ("down", "electron"), "strange over muon": ("strange", "muon"), "bottom over tau": ("bottom", "tau")}; r["Q734"] = {"10^12 GeV as a spacing, m": HC / 1e12, "quark over lepton": {k: W[a][2] / W[b][2] for k, (a, b) in pairs.items()}}
r["Q734"]["measured to"] = {k: x / W[a][2] for (k, (a, b)), x in zip(pairs.items(), (.09, 2.17, 15.))}; lean = lambda n: (at(n, scale) / 1e3) ** 2 / scale * 1e9
r["Q734"]["scale where the strengths meet, GeV and m"] = [scale, size]; r["Q734"]["a neutrino linked as this quark, leaning on the pairs there, eV"] = {n: lean(n) for n in ("top", "charm", "up")}; r["Q734"]["measured, at least, eV"] = {"heaviest": math.sqrt(2.5e-3), "next": math.sqrt(7.5e-5)}; r["Q734"]["pairs would have to hold the second family less, by a factor"] = math.sqrt(7.5e-5) / lean("charm") * lean("top") / math.sqrt(2.5e-3)

# ---- Q735, Q736 ----
charge = 1.7929 / 4 / (2 * 8 / (2 * math.sqrt(3))); load = charge * 4 * math.pi / strands * 4 * 2; m, lock = read("marks_16.json"), read("lock.json"); odd, own = m["one strand built odd, the same on all contacts"]["pull"], m["each port's own strand"]["pull"]; jump4, jumpown, jump3 = lock["4 strands, odd, from the known levels"]["ratio of the marks"], lock["4 strands, own"]["powers up to 7"]["ratio of the marks"], lock["3 strands, own"]["powers up to 7"]["ratio of the marks"]
eta = lambda k, x=1.: math.sqrt(15 * load / (24 * odd * x * k)); w = lambda k, x=1.: math.sqrt(15 * load / (32 * own * x * k)); old = read("../cable/strengths.json")["marks"]["Q724 w"]["6"]
r["marks"] = {"one over the strength of the strands": strands, "a carrier's load on one voxel, hops": load, "pull, one strand built odd": odd, "pull, each port's own strand": own, "Q735, the odd strand's hop differs by": {k: 4 * eta(k) for k in (1, 3, 6)}, "the same with the jump": 4 * eta(6) * jump4, "if the pull were twice as strong, and half": [4 * eta(6, 2), 4 * eta(6, .5)], "Q736, w": {k: w(k) for k in (1, 3, 6)}, "w with the jump": w(6) * jumpown, "w if the pull were twice as strong, and half": [w(6, 2), w(6, .5)], "the last step's own way, 0.23, with the jump": old * jump3}
r["marks"]["own port against the others at that w"] = {"way of Q723": (1 + 3 * w(6)) / (1 - w(6)), "with the jump": (1 + 3 * w(6) * jumpown) / (1 - w(6) * jumpown)}
r["light's stiffness where the strengths meet"] = {"light": light, "from the strands": 2 / 3 * strands, "from the labels of each hand": weak}
json.dump(r, open("numbers.json", "w"), indent=1); print(json.dumps(r, indent=1))
