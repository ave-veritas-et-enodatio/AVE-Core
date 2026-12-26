"""Added after, closed formulas only: what an uneven frozen foam would give off, and what the fastest electrons can set going.

1. A swap whose far side has less noise goes through for good and gives the difference off as waves. By the usual rule for passing under a hump that
   takes some exp(2 S) beats (*standard*, to a factor of a few). So up to which exponent S have swaps gone through since the start of the expansion?
2. The glow that is there: the oldest light holds 4.17e-14 J in a cubic meter (2.725 K, *measured*), starlight a tenth of that. What share of all
   voxels may have gone through one such swap since that light set out?
3. An electron of 2.3 PeV (the fastest known, the Crab) carries E. A swap that passes there and back in N beats has a split of 2 pi/N beats. Below which N can no such electron set
   one going?
4. A frozen foam does not let voxels pass. The turning Earth drags space round, by 39 thousandths of an arc second a year at 642 km (*measured* to a
   fifth, Gravity Probe B, from memory), less farther out, so space is sheared. What does a frozen foam store of that in a day, and how long does the
   whole energy of the Earth's turning last, spread over a shell as thick as the Earth's radius?
Reads the swaps for the size of the difference, and gravity.json for the spring. Writes out/glow.json."""
import glob
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
HBAR, C, LP, EV = 1.054571817e-34, 299792458.0, 1.616255e-35, 1.602176634e-19
AGE = 13.8e9 * 365.25 * 86400
OLDEST = np.pi ** 2 / 15 * (1.380649e-23 * 2.725) ** 4 / (HBAR * C) ** 3


def main():
    gives = {}
    for f in glob.glob(os.path.join(HERE, "out", "swaps_*.json")):
        d = json.load(open(f))
        gives.setdefault(d["name"], []).extend(abs(s["mismatch"]) for s in d["swaps"] if "mismatch" in s)
    known = np.concatenate([v for k, v in gives.items() if not k.startswith("light")])
    gift = float(np.median(known))
    out = dict(sides_differ={k: sorted(v) for k, v in gives.items()}, median=gift, oldest_light=OLDEST, rows=[])
    print(f"sides differ by {gift:.1f} beats in the median of {len(known)} swaps with all known kinds; the oldest light holds {OLDEST:.3g} J/m3")
    for s in (3.5e-29, 1e-31, LP):
        beat = HBAR * C / s
        r = dict(spacing=s, beat=beat, voxels=s ** -3, gone_up_to=0.5 * float(np.log(AGE * C / s)), a_swap_gives=gift * beat, all_once=gift * beat / s ** 3)
        r["share_allowed"] = OLDEST / r["all_once"]
        r["beats_no_electron"] = 2 * np.pi * beat / (2.3e15 * EV)
        out["rows"].append(r)
        print("{spacing:.3g} m: beat {beat:.4g} J; swaps up to S = {gone_up_to:.0f} have gone through; one gives off {a_swap_gives:.3g} J, one in every voxel "
              "{all_once:.2g} J/m3; share allowed {share_allowed:.1g}; an electron of 2.3 PeV sets no swap going that takes under {beats_no_electron:.2g} beats".format(**r))
    f = os.path.join(HERE, "out", "gravity.json")
    if os.path.exists(f):
        G = float(np.mean([r["carried"] for k, r in json.load(open(f))["spring"]["area0.3"].items() if not k.startswith("uneven")]))
        s, R = 3.5e-29, 6.371e6
        shear = 3 * 39.2e-3 / 206264.8 / (365.25 * 86400)                    # the drag falls as one over the cube of the distance
        day = 0.5 * G * (shear * 86400) ** 2 * HBAR * C / s ** 4
        turning = 0.5 * 8.0e37 * 7.292e-5 ** 2
        shell = 4 * np.pi / 3 * ((2 * R) ** 3 - R ** 3)
        out["frozen"] = dict(spring=G, shear_a_day=shear * 86400, stored_a_day=day, earth_turning=turning, seconds_it_lasts=float(np.sqrt(turning / shell / day) * 86400))
        print("frozen: shear of {shear_a_day:.2g} a day stores {stored_a_day:.2g} J/m3 with a spring of {spring:.0f} beats; the Earth's turning holds {earth_turning:.2g} J and would be used up in {seconds_it_lasts:.1g} s".format(**out["frozen"]))
    json.dump(out, open(os.path.join(HERE, "out", "glow.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
