"""The second half of Q1836, Q1837, and by hand what the pair of wires costs.

The limits are those of section 9CO (trembling/tr_limits.py): what share of the split of a half unit may stand still in a foam.
There the split pushed on the spin as a pattern that stands still. Here two unlike wires do the same (Q1836), and for a thing on
its way some k d of the split is left even if the wires are alike (Q1837). Closed formulas.
Usage: tw_limits.py, after tw_tie.py and tw_kind.py. Writes out/limits.json."""
import json
import os
import sys
from pathlib import Path

import numpy as np

import tw_common as tw
from tw_tie import both_wires

sys.path.insert(0, str(tw.SCRIPTS / "trembling"))
import tr_limits as tr         # noqa: E402

OUT = Path(os.environ.get("TW_OUT", tw.HERE / "out"))
KEV = 1e9 * tr.E / (tr.HBAR * tr.C)                             # wave number of one GeV, 1/m
THINGS = {"LZ's xenon, a quark of 1 GeV": 1., "the hardest ray as iron": tr.RAY / 56 / 6 / tr.E / 1e9, "the Crab's electrons": tr.CRAB / tr.E / 1e9}
DIPOLE = 4.1e-30                                                # e cm, the electron's, at most (2023)



def dipole_rule():
    """On a regular corner: wire 2 stronger by a share u leans the pair by u 3^(1/2) / (2 g) of what one wire's half unit leans.
    Returns by how much that rule is off for u = 0.01 and ties of a half, one and two hops."""
    foam = tw.foam("Kelvin", 3)
    turn, _ = tw.te.shares(foam)
    H, _, v = tw.te.corner_levels(foam, turn, foam.crossing(False))
    H, v, twice = H[:1], v[:1], np.concatenate([foam.around[0], foam.around[0]])

    def lean(x, u):
        e = np.linalg.eigvalsh(np.einsum("va,vx,vb->xab", u.conj(), x, u))
        return (e[:, 1] - e[:, 0]) / 2
    one, off = lean(foam.around[0], v[0, :, :2]), 0.
    for g in (.5, 1., 2.):
        V = g * (v[:, :, :1] * v[:, None, :, 1] - v[:, :, 1:2] * v[:, None, :, 0])
        two = lean(twice, np.linalg.eigh(both_wires(H, 1.01 * H.conj(), V))[1][0, :, :2])
        off = max(off, float(np.abs(two / (.01 * 3 ** .5 / 2 / g * one) - 1).max()))
    return off


if __name__ == "__main__":
    before = json.loads(tr.BEFORE.read_text())
    parts, tie = before["left over long ways"], json.loads((OUT / "tie.json").read_text())
    way, turn = 3e4 * tr.LIGHT_YEAR / tr.C, tr.CRAB / (tr.E * tr.FIELD * tr.C) / tr.C

    def share(who, part, d):
        """At most this share of the split may stand still (9CO)."""
        S = tr.strength(part, d)
        if who.startswith("LZ"):
            return (tr.LZ["events"] / tr.lz_events(S)) ** .5
        return (3 * tr.knocks_fast(S, tr.RAY / 56 / 6) * way) ** -.5 if "ray" in who else (tr.knocks_fast(S, tr.CRAB) * turn) ** -.5

    # Q1836: the wires may differ by this much, in a foam that stands still
    unlike = {}
    for name, d in tr.SIZES.items():
        rows = unlike[name] = {}
        for sort in ("no tie", "odd tie of one hop", "odd tie of one hop, by chance"):
            all_ = []
            for k, part in parts.items():
                t = tie[k.split(",")[0]]
                t = t["odd, by chance" if "chance" in sort else "odd"]["tie of %d hops" % (sort != "no tie")]
                apart = t["wire 2 one part in 100 stronger: apart"]["root of the mean square"]
                all_.append(.01 * share("LZ", part, d) * part["split, root of the mean square, hops"] / apart)
            rows[sort] = [min(all_), max(all_)]
    # Q1837: k d of the split is left for a thing on its way
    moving = {}
    for who, gev in THINGS.items():
        k = gev * KEV
        row = moving[who] = {"GeV": gev, "k d": {n: k * d for n, d in tr.SIZES.items()}, "share that may stand still": {}, "lets a foam stand still": {}}
        for n, d in tr.SIZES.items():
            s = [share(who, p, d) for p in parts.values()]
            row["share that may stand still"][n] = [min(s), max(s)]
            row["lets a foam stand still"][n] = bool(k * d < min(s))
        P = tr.PLANCK                                           # the share goes as one over the root of d
        for p in parts.values():
            assert abs(share(who, p, 4 * P) / share(who, p, P) - .5) < 1e-9
        s = row["share that may stand still"]["the Planck length"]
        row["asks for voxels under, m"] = [float((x * P ** .5 / k) ** (2 / 3)) for x in s]

    # by hand: what the wires cost, and how alike they have to be if the foam is a quiet liquid
    hold = before["with the strands' hold, hops"]
    price = {n: {"a partner's end": h, "a foursome, two of them": [2 * x for x in h], "a pair of double ends in one wire, at least": before["a pair of double ends at least, hops"][n],
                 "a foursome if both wires share one hold, at most": [4 * x for x in h], "GeV": [2 * x * before["one hop, GeV"][n] for x in h]} for n, h in hold.items()}
    # a regular corner: the lowest level is -3^(1/2) hops; wire 2 stronger by a share u leans the pair by u 3^(1/2) / (2 g) of one wire's dipole
    liquid = {n: [DIPOLE / x * 2 / 3 ** .5 for x in dip[::-1]] for n, dip in before["dipole of a pair for light's charge, e cm"].items()}
    # by hand: foursomes fill the vacuum by themselves once a step along a seam is worth their cost over twice the hold of a filling
    kinds = [json.loads((OUT / ("kind_%s.json" % f)).read_text()) for f in tw.FOAMS]
    holds = [k[c]["the split is small"]["odd"] for k in kinds for c in tw.KINDS]
    step = {n: [min(r["a foursome, two of them"]) / 2 / max(holds), max(r["a foursome, two of them"]) / 2 / min(holds)] for n, r in price.items()}
    data = {"Q1836, wires alike to": unlike, "Q1837": moving, "price, hops": price, "a foursome's step would have to be worth, hops": step, "rule for the dipole of unlike wires is off by": dipole_rule(), "in a quiet liquid the wires may differ by this share for each hop of the tie, at most (electron's dipole)": liquid}
    tw.save("limits.json", data)
    two = lambda v: " to ".join("%.2g" % x for x in v)
    for n, r in unlike.items():
        print("Q1836", n, {k: two(v) for k, v in r.items()})
    for w, r in moving.items():
        print("Q1837", w, "%.3g GeV" % r["GeV"], "| k d", {n: "%.2g" % x for n, x in r["k d"].items()}, "| may", {n: two(x) for n, x in r["share that may stand still"].items()}, "| lets", r["lets a foam stand still"], "| under", two(r["asks for voxels under, m"]))
    for n, r in price.items():
        print("price", n, {k: two(v) if isinstance(v, list) else round(v, 1) for k, v in r.items()})
    print("step", {n: two(v) for n, v in step.items()}, "rule off by %.1e" % data["rule for the dipole of unlike wires is off by"])
    print("liquid", {n: two(v) for n, v in liquid.items()})
