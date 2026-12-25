"""Q759. What can be made out of one end or hole of the coat and a second end or hole, at most one of the two with a twist, nothing left over of the label.
Counting. A plain end has no spin, and two alike look the same when swapped. A twisted end has half a unit of spin. A hole is an end taken out: share and label turned over.
Two labels leave nothing over in one way only, up-down less down-up, which turns its sign when they are swapped. At rest: even under a swap. Once round each other: odd, one unit of spin.
Usage: ap_list.py"""
import json
from fractions import Fraction as F

WIRES = {"phase 1": F(1, 6), "phase 2": F(1, 6), "phase 3": F(1, 6), "neutral": F(-1, 2)}
found = []
for c in ("end", "hole"):
    mine = WIRES["neutral"] * (1 if c == "end" else -1)                                                    # the coat's own end or hole
    for twist in (True, False):
        for wire, y in WIRES.items():
            if not twist and wire != "neutral": continue                                                   # plain ends on a phase are not the coat's kind: section 9GF, heavy
            for k in ("end", "hole"):
                if not twist and (c, k) == ("hole", "end"): continue                                       # the same pair as (end, hole)
                charge = mine + y * (1 if k == "end" else -1)
                for motion, spin, even in (("at rest", 0, True), ("once round", 1, False)):
                    if twist and motion != "at rest": continue
                    if not twist and c == k and even: continue                                             # two alike: label odd, so the motion has to be odd too
                    found.append({"coat's": c, "second": ("twisted " if twist else "plain ") + k + " on " + wire, "motion": motion, "charge": str(charge), "spin": "1/2" if twist else str(spin), "states": 2 if twist else 2 * spin + 1})
names = {}                                                                                                 # what is known to exist: charge, spin, how many of a kind
KNOWN = {"electron": ("-1", "1/2", 1), "neutrino": ("0", "1/2", 1), "up quark": ("2/3", "1/2", 3), "down quark": ("-1/3", "1/2", 3), "W-": ("-1", "1", 1), "W+": ("1", "1", 1), "Z": ("0", "1", 1), "Higgs particle": ("0", "0", 1)}
ends = [x for x in found if x["second"].startswith("twisted end")]; holes = [x for x in found if x["second"].startswith("twisted hole")]; plain = [x for x in found if x["second"].startswith("plain")]
left = [(x["charge"], x["spin"]) for x in ends + plain]
for n, (q, s, many) in KNOWN.items():
    got = left.count((q, s)); names[n] = {"charge": q, "spin": s, "known": many, "in the list": got}; left = [x for x in left if x != (q, s)]
r = {"pairs with a twisted end": ends, "their opposites, with a twisted hole": [[x["second"], x["charge"]] for x in holes], "pairs without a twist": plain, "known things": names, "in the list and not known": left,
     "states without a twist": sum(x["states"] for x in plain), "opposites are opposite": sorted(-F(x["charge"]) for x in holes) == sorted(F(x["charge"]) for x in ends)}
r["Q759 holds"] = not left and all(x["known"] == x["in the list"] for x in names.values()) and r["opposites are opposite"]
json.dump(r, open("list.json", "w"), indent=1); print(json.dumps(r, indent=1))
