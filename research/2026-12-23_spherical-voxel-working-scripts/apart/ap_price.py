"""Q760 to Q762. The price of a whole charge without a twist; how much of a top quark's W's is coat; three lines tied into one.
Usage: ap_price.py     Inputs: Planck's constant, light's speed, measured weights (GeV); ../cable/strengths.json for the strengths at the scale where the right-hand coat sets in."""
import json, math

HBARC = .1973269804                                                                                        # GeV fm
ME, MPI, MW, MZ, MT, DMT = .51099895e-3, .13957039, 80.3625, 91.1879, 172.52, .33
r = {}

# ---- Q760 ----
k = math.sqrt(MPI ** 2 - ME ** 2) / HBARC; n = k ** 3 / (3 * math.pi ** 2)                                 # the last level of electrons this dense is as high as a pion's weight
r["Q760"] = {"a pion over an electron": MPI / ME, "a W over an electron": MW / ME, "left over for the twist when a pion takes the charge, MeV": 1e3 * (MPI - ME),
             "electrons per fm^3 and per m^3 where their last level reaches a pion's weight": [n, n * 1e45], "over the density of nucleons in a nucleus, 0.16 per fm^3": n / .16,
             "what a free proton asks for to take the charge, MeV": 1e3 * (.93956542 - .93827209 - ME),
             "energy of an antineutrino that lifts the twist off an electron at rest and leaves a W, PeV": MW ** 2 / (2 * ME) / 1e6}
r["Q760 holds"] = round(MPI / ME) == 273 and round(MW / ME, -3) == 157000 and abs(n * 1e45 / 1.2e43 - 1) < .01

# ---- Q761 ----
share = lambda t: t * t / (t * t + 2 * MW * MW)
r["Q761"] = {"coat's share of the W's, by the count": share(MT), "for the top's weight one error up and down": [share(MT + DMT), share(MT - DMT)], "with the strong push's corrections, published": .687, "measured": [.693, .014], "measured less count, errors": (.693 - share(MT)) / .014,
             "a W that comes from light matter, muon's weight for the top's": share(.1056584)}
r["Q761 holds"] = round(share(MT), 2) == .70 and abs(.693 - share(MT)) < 2 * .014

# ---- Q762 ----
q = json.load(open("../cable/strengths.json"))["Q725"]; (size, scale), (light, label, three) = q["the lepton as a fourth strand, both hands alike: spacing, m, and GeV"], q["and at the second"]
cloud = HBARC * 1e-15 / MW
r["Q762"] = {"scale, GeV": scale, "each hand's label": label, "the strands, two thirds of their own": 2 / 3 * three, "sum": 2 * label + 2 / 3 * three, "light there": light,
             "reach of the right half's cloud, m": HBARC * 1e-15 / scale, "left half's over right half's": scale / MW,
             "at the Z: light, its share line and its label": [127.951, 127.951 * (1 - .23122), 127.951 * .23122]}
r["Q762 holds"] = abs(r["Q762"]["sum"] - light) < 1e-6 and round(label, 1) == 43.2 and round(2 / 3 * three, 1) == 25.7 and abs(HBARC * 1e-15 / scale / 4e-30 - 1) < .05 and abs(scale / MW / 6e11 - 1) < .1
json.dump(r, open("price.json", "w"), indent=1); print(json.dumps(r, indent=1))
