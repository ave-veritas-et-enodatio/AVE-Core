"""Puts the stored numbers of all runs side by side, one block for each line of the test note, and says which lines hold."""
import glob
import re

import numpy as np

from co_common import FOAMS, KINDS, OUT, load

JOULE = 1.054571817e-34 * 299792458 / (.383 * 3.5e-29) * .75      # a pair on a seam of the widest voxel, Kelvin's foam


def verdict(line, ok, *words):
    print(f"{line} {'HOLDS' if ok else 'MISSES'}:", *words)
    return ok


def draws():
    """(piece, electrons, A, steps, hold) -> how far the lowest state with an extra minus lies below all spins alike, draw by draw."""
    out = {}
    for f in sorted(glob.glob(str(OUT / "alike_*.json"))):
        piece, e, A, step, hold, first = re.search(r"alike_(\w+?)_(\d)_([\d.]+)_([\d.]+)_([\d.]+)_(\d+)\.json", f).groups()
        got = out.setdefault((piece, int(e), float(A), float(step), float(hold)), {})
        for r in load(f.split("/")[-1])["rows"]:
            got[r["draw"]] = r["extra minus"]
    return {k: np.array([v[d] for d in sorted(v)]) for k, v in out.items()}


def rule():
    r = load("rule.json")
    a = r["angle_off_0"]
    verdict("Q1868", max(a.values()) < 1e-12 < min(r["angle_off_1"].values()), f"misses at the foam's angle {max(a.values()):.0e}, one degree off {r['angle_off_1']['half']:.3f}")
    bad = ("rings_that_disagree", "steps_that_disagree", "squares_not_one", "voxels_not_plus_one")
    rows = [(w, x) for w in FOAMS for x in r[w]["rows"]]
    verdict("Q1869", all(x[k] == 0 for _, x in rows for k in bad), {w: f"{x['corners']} corners, {x['walls']} walls, {x['left_over'] - 3} parts of two states over with the {x['rule']}" for w, x in rows if x["rule"] == "part"},
            "; with the reading rule over:", {x["left_over"] - 3 for _, x in rows if x["rule"] == "reading"})
    odd = {w: (r[w]["odd"], r[w]["rows"][0]["walls"]) for w in FOAMS}
    verdict("Q1870", all(r[w]["clash"][k] == odd[w][0] for w in FOAMS for k in ("part alone", "footprints alone")) and all(r[w]["clash"][k] == 0 for w in FOAMS for k in ("both", "neither"))
            and all(odd[w][0] > .4 * odd[w][1] for w in FOAMS[1:]), "walls with an odd number of corners, all of which close with both signs if either is alone:", odd)
    swaps = [r[f"swaps_{w}"] for w in FOAMS[1:]]
    verdict("Q1871", all(x["tried"] == x["good"] for x in swaps), f"{sum(x['good'] for x in swaps)} of {sum(x['tried'] for x in swaps)} swaps.",
            "No line: small closed foams, swaps and voxels that arrive at a corner:", {k: f"{v['tried'] - v['far']} of {v['tried']} with signs that hang on the seams right there" for k, v in r["local"].items()})


def few(D):
    miss = {c: load(f"levels_{c}.json")[0] for c in range(5)}
    zero = {k: v for k, v in D.items() if k[2] == 0}
    verdict("Q1872", all(miss[c]["miss"] < 1e-8 for c in (2, 3, 4)) and all((v < 1e-6).all() for v in zero.values()), "misses in the lowest 20 levels by charge:", {c: f"{m['miss']:.0e} of {m['states']} states" for c, m in miss.items()},
            "; extra minus, nothing turning:", {f"{k[0]}, {k[1]}" + (", held" if k[4] else ""): f"{(v < 1e-6).sum()} of {len(v)}" for k, v in sorted(zero.items())})
    fixed = {k: v for k, v in D.items() if k[0] in ("four", "six") and k[2:] == (.3, .6, 0.)}
    swap = {p: next(r for r in load(f"trade_{p}_0.json") if r["A"] == .3) for p in ("four", "five", "six")}
    verdict("Q1873", all((v < 1e-6).sum() >= 9 for v in fixed.values()) and all(-swap[p]["whole unit"] > .5 < swap[p]["no unit"] for p in ("four", "six")),
            "at A/K = 0.3, on the two pieces fixed:", {f"{k[0]}, {k[1]}": f"{(v < 1e-6).sum()} of {len(v)}" for k, v in sorted(fixed.items())}, "; a trade:", {p: (round(r["whole unit"], 3), round(r["no unit"], 3)) for p, r in swap.items()})
    print("   (four electrons fill the four-cornered piece, so there is nothing to ask there.)")
    print("   No line: everything else, extra minus, draws that pass (and how far the worst one misses)")
    for piece in ("four", "five", "six"):
        for hold in sorted({k[4] for k in D if k[0] == piece}):
            for e in (2, 3, 4):
                row = {(A, s): f"{(v < 1e-6).sum()}/{len(v)}" + (f" ({v.max():.2f})" if v.max() > 1e-6 else "") for (p, n, A, s, h), v in sorted(D.items()) if (p, n, h) == (piece, e, hold)}
                if row:
                    print(f"     {piece:4s} {e} electrons, hold {hold:g}:", "; ".join(f"A {A:g}{'' if s == .6 else f' steps {s:g}'}: {t}" for (A, s), t in row.items()))
    sizes = {(p, h): [(r["A"], round(r["whole unit"], 2), round(r["no unit"], 2)) for r in load(f"trade_{p}_{h}.json")] for p in ("four", "six") for h in (0, 10)}
    lost = {p: [A for A, w, n in sizes[p, 0] if w >= 0 or n <= 0] for p in ("four", "six")}
    half = {k: next(A for A, w, n in v if min(-w, n) < .5) for k, v in sizes.items()}
    verdict("Q1874", all(v and 1 <= v[0] <= 10 for v in lost.values()), "firmness at which the sign of a trade is lost:", {p: v or "never, up to 30; it only fades" for p, v in lost.items()},
            "; first firmness tried with under half of its size (piece, hold):", half)
    for k, v in sizes.items():
        print("     (A, whole unit, no unit)", k, v)


def vacuum():
    b = load("balance.json")
    best = ("signs", "seams")
    show = lambda r: {k: round(v, 2) for k, v in r["lead"].items()}
    verdict("Q1875", all(r["lead"][k] > 1 for r in b["kelvin"]["rows"] for k in best), "Kelvin's foam, the other vacuum lies higher by (pairs a corner)", {f"m {r['m']}": show(r) for r in b["kelvin"]["rows"]})
    verdict("Q1876", all(r["lead"][k] > 1 for w in FOAMS[1:] for r in b[w]["rows"] for k in best), {(w, f"m {r['m']}"): show(r) for w in FOAMS[1:] for r in b[w]["rows"]})
    print("   signs: ring signs at random. seams: from the empty side. signs_dark: as signs, and lit seams cost it nothing, more than it can win. seams_bare: seams, without what ends of one kind lose by getting in each other's way")
    lv = b["level_at"]
    verdict("Q1877", all(x["seams"] < 10 for x in lv.values()), "level at so many kinds, from the empty side:", {m: round(x["seams"], 1) for m, x in lv.items()}, "; by random signs never; if lit seams cost the other nothing:", {m: round(x["signs_dark"], 1) for m, x in lv.items()})
    sea = load("sea_kelvin.json")
    K = np.mean(sea["seam_turned"]) * KINDS / 6
    print(f"   one ring's sign is worth {K:.2f} pairs, a shut seam {np.mean(sea['seam_shut']) * KINDS:.1f} ({np.mean(sea['seam_shut']) * KINDS / K:.0f} of these); a corner's firmness A/K at m 0, 1, 2, 4, 8:", [round(float(r["full_a_half_more"] / .75 / K), 2) for r in b["kelvin"]["rows"]])
    print("   if what turns is a ring of so many seams (firmness A/K, how much higher the other vacuum lies), no line:",
          {(r["rim"], f"m {r['m']}"): (round(r["firmness"], 2), {k: round(r["lead"][k], 2) for k in ("signs", "signs_dark", "seams")}) for r in load("balance_rims.json")})
    c = load("cap.json")
    verdict("Q1878", .7 <= c["cap"] <= .95, f"steps under {c['cap']:.3f} of a pair")
    print("   every kind with its charge, no line:", [(f"charge along {x['along']:g}, wall steps {x['wall_step']:.2f}", {m: {k: round(v, 1) for k, v in y.items()} for m, y in x["lead"].items()}) for x in load("balance_whole.json")])


def third():
    """A closer look at the other vacuum, no line."""
    two = lambda d: {k: round(float(v), 2) for k, v in d.items()}
    for r in load("third_sums.json"):
        print(f"   m {r['m']}: halves that turn against each other win", two(r["wins"]), "(adding up rounds:", two(r["rounds"]), "); the other vacuum then lies higher by", two(r["lead"]), "instead of", two(r["lead_before"]),
              "; corners that never turn lie higher by", two(r["never_turn"]), "; so many strong seams at a corner, the others dark:", two(r["strong_seams"]))
    for w in ("kelvin", "1"):
        rows = [load(p.name) for p in sorted(OUT.glob(f"third_patterns_{w}_*.json"))]
        print(f"   level of one kind on {w}, 16 voxels: all rings even {rows[0]['even']:.4f}; whole patterns, these odd:", {k: "not allowed" if v is None else round(v, 4) for k, v in rows[0]["odd"].items()},
              "; downhill from signs at random (start, end, share of rings still odd):", [(round(r["first"], 4), round(r["last"], 4), round(r["odd"], 2)) for r in rows[1:]])
    print("   the sign of one seam turned over at once, what is left of the sea of one kind and of all:", {k: (round(v["one_kind"], 3), round(v["all_kinds"], 4)) for k, v in load("third_unlocked.json").items()})


def electron():
    f = load("foams.json")["rows"]
    even = max(x[k]["unevenness"] for x in f.values() for k in ("bare half", "charge and half"))
    verdict("Q1879", even < 1e-10 and all(x[k]["next"][0] > .05 for x in f.values() for k in ("bare half", "charge and half")), f"lowest state alike at every place to {even:.0e}; next level, in steps:",
            {w: (round(x["bare half"]["next"][0], 3), round(x["charge and half"]["next"][0], 3)) for w, x in f.items()}, "; walls of a voxel:", {w: x["walls of a voxel"] for w, x in f.items()})
    off = {w: max(abs(np.array(x["speed"]) - 1)) for w, x in f.items()}
    share = {w: min(y[1] for y in x["longest waves"]) for w, x in f.items()}
    verdict("Q1880", off["kelvin"] < .01 and max(off.values()) < .05 and min(share.values()) > .9, "speed off by", {w: round(float(v), 3) for w, v in off.items()}, "; momentum kept to", {w: round(v, 3) for w, v in share.items()})
    w = load("whole.json")
    print(f"   No line: charge and half with their pairs. Charge still in one voxel: {w['still']:.2f} of its own pairs at the least, at any price. Light if the charge steps by itself with {w['rows'][0]['wall_step']:.2f} pairs or more"
          f" ({w['rows'][0]['wall_step'] * JOULE:.0f} J at the widest voxel, a pair {JOULE:.0f} J), or goes along when the half steps, at {w['along_from']:.2f} or more (1: any of the three voxels round the seam alike); in between:",
          {x["along"]: f"{x['own_wall_step']:.2f} of its own pairs" for x in w["between"]})
    for x in w["rows"]:
        print(f"     charge along {x['along']:g}, pairs apart {x['apart']:g}, wall steps {x['wall_step']:.2f}: own pairs {x['pair']:.2f}, price {x['price']:.2f} ({x['price'] * JOULE:.0f} J), next level {x['next_level']:.2f}, fastest wave {x['fastest']:.4f} of light's,"
              f" no second light one: away from rest at {x['over_lights_line']:.2f} of light's line or more; a contact has to give {x['glue']:.2f}")
    for y in load("whole_1.json"):
        print(f"     foam 1 without order, charge along {y['along']:g}, wall steps {y['wall_step']:g} of its own pairs, one price for all of it: {y['price']:.2f} ({y['kelvin']:.2f} on Kelvin's foam); at rest {y['rest'][0]:.4f}, next {y['rest'][2]:.2f};"
              f" levels of its long waves over the lowest: {[np.round(r[1], 3).tolist() for r in y['rows']]}")


if __name__ == "__main__":
    rule(), few(draws()), vacuum(), third(), electron()
