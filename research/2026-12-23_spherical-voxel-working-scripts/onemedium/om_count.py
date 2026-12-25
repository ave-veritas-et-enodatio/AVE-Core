"""Which line can carry the minus. Rules: odd or even in a (electric units, in thirds) + b (quarks) + c (leptons). Then the trades that let electrons go into quarks."""
import itertools, json, os
KINDS = {  # electric units in thirds, quarks, leptons, half spin
    "photon": (0, 0, 0, 0), "electron": (-3, 0, 1, 1), "muon": (-3, 0, 1, 1), "neutrinos": (0, 0, 1, 1), "W": (3, 0, 0, 0), "Z": (0, 0, 0, 0), "Higgs": (0, 0, 0, 0), "charged pion": (3, 0, 0, 0), "neutral pion": (0, 0, 0, 0),
    "proton": (3, 3, 0, 1), "neutron": (0, 3, 0, 1), "deuterium nucleus": (3, 6, 0, 0), "helium-3 nucleus": (6, 9, 0, 1), "helium-4 nucleus": (6, 12, 0, 0), "up quark": (2, 1, 0, 1), "down quark": (-1, 1, 0, 1)}
rules = {}
for a, b, c in itertools.product((0, 1), repeat=3): rules["%d%d%d" % (a, b, c)] = [k for k, (q, n, l, h) in KINDS.items() if (a * q + b * n + c * l) % 2 != h]
trades = [(e, u, d) for e in range(-3, 4) for u in range(-6, 7) for d in range(-6, 7) if 0 < abs(e) + abs(u) + abs(d) <= 6 and -3 * e + 2 * u - d == 0 and (u + d) % 3 == 0]
one = [t for t in trades if t[0] == 1]; kept = [t for t in one if sum(t) % 2 == 0]
json.dump({"kinds": len(KINDS), "do not fit, by rule (electric, quarks, leptons)": rules, "trades with one electron, up to six waves (electrons, ups, downs)": one, "of these keep odd or even": kept, "change of the number of quarks in those": [t[1] + t[2] for t in kept], "all trades that change electrons by an odd number, keep odd or even, and leave the quarks' number": [t for t in trades if t[0] % 2 and sum(t) % 2 == 0 and t[1] + t[2] == 0]}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "count.json"), "w"), indent=1)
