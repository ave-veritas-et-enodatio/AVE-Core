"""A true upper limit for the vacuum full of rings at the cap, on Kelvin's foam. (Q2137, first half)

Usage: ts_limit.py
fp_limit.py once more, with the steps at the cap and the price of ts_balance.py: a trial state in which the ends of all kinds are in their
lowest state for walls open by u, and the walls in a product of stars. Its energy is worked out in full, so the lowest level lies under it.
The dark sum beside it is an estimate and no floor.
"""
import json

from ts_common import KINDS, OUT, Sea, dark, foam, save
from ts_balance import Foam
from fp_limit import limit

if __name__ == "__main__":
    out = []
    for which in ("alike", "area"):
        cap = json.loads((OUT / "cap.json").read_text())[which]["cap"]
        for r in (cap, 1.):
            E, _, _ = Foam(which, r).light(KINDS, 1.)
            sea = Sea(foam("kelvin", 4), which == "area", r)
            x = limit(sea, E, KINDS, sea.hop)
            x.update(walls=which, ratio=r, voxels=sea.n, dark=dark(sea, E, KINDS, sea.hop)["best"])
            out.append(x)
            print("walls %-5s steps %.3f of a pair, price %.3f: upper limit %.3f (ends %.3f, halves %.3f, ends that share %.3f), dark %.3f, the limit lies %.3f %s" % (
                which, r, E, x["upper_limit"], x["ends"], x["halves_cost"], x["ends_of_one_kind_that_share"], x["dark"], abs(x["upper_limit"] - x["dark"]), "under it" if x["upper_limit"] < x["dark"] else "OVER it"),
                {k: round(v, 4) for k, v in x["openness"].items()}, flush=True)
    save("limit.json", out)
