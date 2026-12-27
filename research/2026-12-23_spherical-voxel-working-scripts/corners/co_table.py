"""Puts the stored numbers of all runs side by side, one block for each line of the test notes, and says which lines hold.
Without a word: section 9CW as first written. co_table.py more: the smallest whole foam, and questions 156 to 159 and 157b to 157f with the flip rule
(section 9CX). co_table.py click: questions 157g and 157h, how exact a corner's click has to be and what two ends do at one corner (section 9CY).
co_table.py twist: question 157i, first part, what a corner may cost that is wound up by a full turn (section 9CZ).
co_table.py ground: question 157j, can a new corner come in without leaving a trace, and does it need a ground.
co_table.py wind: question 157k, does the vacuum's flicker wind a corner up by itself.
co_table.py five: question 157m, does the flip rule still win where walls have five sides (section 9MC).
co_table.py pair: question 157p, what two alike ends at one corner would have to cost before the vacuum picks exclusion (section 9ME).
co_table.py uneven: question 157q, does the flip rule still win at uneven corners, whose seams pull by their triangles (section 9MF).
A line that is judged on less than its test note asks for says UNDECIDED and what is missing."""
import collections
import glob
import itertools
import re
import sys

import numpy as np

from co_common import FOAMS, KINDS, OUT, load
from co_settle import connected, shape

JOULE = 1.054571817e-34 * 299792458 / (.383 * 3.5e-29) * .75      # a pair on a seam of the widest voxel, Kelvin's foam


def verdict(line, ok, *words):
    """ok: True, False, or None where a run is missing."""
    print(f"{line} {'HOLDS' if ok else 'UNDECIDED' if ok is None else 'MISSES'}:", *words)
    return ok


def gather(pattern):
    """All stored runs of this name."""
    return [(f.name, load(f.name)) for f in sorted(OUT.glob(pattern))]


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


def smallest():
    """Q1881 to Q1886, the smallest whole foam: five voxels, five corners, four seams at each."""
    free = [r for e in (2, 4) for r in load(f"smallest_free_{e}.json")["rows"]]
    verdict("Q1881", len(free) == 8 and all(abs(r["found"] - r["want"]) < 1e-6 for r in free), f"two and four electrons, nothing turning, {len(free)} levels, off by {max(abs(r['found'] - r['want']) for r in free):.0e} at the most")
    D = {}
    for f in OUT.glob("smallest_alike_*.json"):
        r = load(f.name)
        D.setdefault((r["electrons"], r["A"]), {}).update({x["draw"]: x["above"] for x in r["rows"]})
    good = {k: (sum(v < 1e-6 for v in d.values()), len(d), max(d.values())) for k, d in sorted(D.items())}
    tell = lambda k: f"{good[k][0]} of {good[k][1]}"
    verdict("Q1882", good[2, .3][0] >= 9, "two electrons at A/K 0.3:", tell((2, .3)))
    verdict("Q1883", good[4, .3][0] >= 9, "it decides, four electrons at A/K 0.3:", tell((4, .3)))
    verdict("Q1884", good[4, .45][0] >= 4 and good[4, 1.5][0] <= 1, "four electrons:", {f"A/K {A:g}": tell((n, A)) + (f", worst by {good[n, A][2]:.2f}" if good[n, A][2] > 1e-6 else "") for n, A in good if n == 4})
    rows = sorted((r for f in OUT.glob("smallest_trade*.json") for r in load(f.name)), key=lambda r: r["A"])
    half = next(r["A"] for r in rows if min(-r["whole unit"], r["no unit"]) < .5)
    verdict("Q1885", all(r["whole unit"] < 0 < r["no unit"] for r in rows) and .3 < half <= 2, f"first firmness tried with under half of its size: {half:g}; (A, whole unit, no unit)", [(r["A"], round(r["whole unit"], 2), round(r["no unit"], 2)) for r in rows])
    hold = {r["A"]: r["untied"] for r in load("smallest_hold.json")}
    verdict("Q1886", abs(hold[0.] - 3) < 1e-6 and 1.5 <= hold[.3] <= 3, "a lit seam whose halves are not tied costs", {f"A/K {A:g}": round(v, 3) for A, v in hold.items()})


def adding(mirror):
    """The endless net from its connected pieces: each brings its level less what its own smaller pieces bring. Squares all + or all -."""
    rows = [r for f in OUT.glob(f"settle_adding_5_{mirror}_?_?.json") for r in load(f.name)]
    out = {}
    for side in ("share", "exclude"):
        for square in "+-":
            brings, total = {}, collections.Counter()
            for r in sorted(rows, key=lambda r: r["seams"]):
                piece = tuple(tuple(map(tuple, b)) for b in r["piece"])
                own = r["energy"].get(square, r["energy"].get(""))[side]
                for k in range(1, len(piece)):
                    for part in itertools.combinations(piece, k):
                        if connected(part):
                            own -= brings[shape(part)]
                brings[shape(piece)] = own
                total[r["seams"]] += r["many"] * own
            out[side, square] = np.cumsum([total[k] for k in sorted(total)])
    return out


def settle():
    """Q1887 to Q1892, question 156: does the vacuum take up the rule by itself?"""
    def rows(kind, *keys):
        for f in sorted(OUT.glob(f"settle_{kind}_*.json")):
            d = load(f.name)
            if all(abs(np.mean(d["step"]) - k) < 1e-9 for k in keys):
                yield d, [(r["share"], r["walls"], d["mirror"]) for r in d["rows"]]
    box = [d for d, _ in rows("box", .75)]
    free = box[0]["exclude"]
    seen = {(r["walls"], r["way"], d["mirror"]): r["share"] for d in [*box, *(d for d, _ in rows("ways", .75))] for r in d["rows"]}
    low, best = min((v, k) for k, v in seen.items()), np.mean(free["each"])
    verdict("Q1887", low[0] > best + .05, f"it decides: excluding {best:.4f} (mean over the ways to close), the lowest sharing state {low[0]:.4f} at {low[1]}, {len(seen)} states; higher by {low[0] - best:.3f}")
    like = {m: min(np.mean([v for (w, _, n), v in seen.items() if (w, n) == (walls, m)]) for walls in {w for w, _, n in seen if n == m}) for m in (1, -1)}
    print("   Like with like: lowest against lowest", f"{min(free['each']):.4f}, {low[0]:.4f};", "mean over ways to close against the best such mean", f"{best:.4f},", {m: round(float(v), 4) for m, v in like.items()})
    add = {m: adding(m) for m in (1, -1)}
    ends = [min(add[m]["share", q][-1] for q in "+-") for m in (1, -1)]
    verdict("Q1888", all(-1.27 <= x <= -1.10 for x in ends), "it decides: endless net, pieces up to five seams, ends that share", {f"positrons {m:+d}, squares {q}": np.round(add[m]["share", q], 4).tolist() for m in (1, -1) for q in "+-"})
    print("   This sum is spoiled: ends that share this way single out a direction (signs), and the pieces were counted as if they did not.")
    x = add[1]["exclude", "+"]
    verdict("Q1889", abs(x[-1] + 1.3303) <= .05, "the same for ends that exclude, exact -1.3303:", np.round(x, 4).tolist())
    lead = {}
    for t in (.5, .85):
        for d, r in rows("ways", t):
            lead.setdefault((t, round(float(np.mean(d["exclude"]["each"])), 4)), []).extend(r)
    verdict("Q1890", len(lead) == 2 and all(min(r)[0] > k[1] for k, r in lead.items()), "other steps, each at its light price:", {f"step {k[0]:g}: excluding {k[1]}": min(r) for k, r in lead.items()})
    w = [r for f in sorted(OUT.glob("settle_whole_-1_*.json")) for r in load(f.name) if r["price"] == 3]
    verdict("Q1891", min(r["share"] for r in w) > w[0]["exclude"], f"smallest whole foam, positrons with the other sign: excluding {w[0]['exclude']:.4f}, sharing {min(r['share'] for r in w):.4f}")
    draws = {}
    for name, d in gather("settle_uneven_*.json"):
        got = draws.setdefault(int(name.split("_")[2]), dict(exclude=float(np.mean(d["exclude"]["each"])), share={}))
        for r in d["rows"]:
            got["share"][d["mirror"], r["walls"], r["way"]] = r["share"]
    full = len(draws) == 5 and all(len(x["share"]) == 32 for x in draws.values())
    good = all(min(x["share"].values()) > x["exclude"] for x in draws.values())
    verdict("Q1892", good and (full or None), "uneven seams, excluding and the lowest that shares:", {k: (round(x["exclude"], 4), round(min(x["share"].values()), 4), f"{len(x['share'])} of 32 states") for k, x in draws.items()})


def curves():
    """(step, price, what two do at one corner, footprint signs) -> level over the angle, one kind, smallest whole foam."""
    out = {}
    for _, c in gather("angle_curve_whole_*.json"):
        if c.get("mirror", 1) == 1:
            out.setdefault((c["step"], c["price"], c["own"], tuple(c["signs"])), {}).update((float(k), v) for k, v in c["rows"])
    return out


show = lambda E, n=4: {f"{k:g}": round(v, n) for k, v in sorted(E.items())}


def angle():
    """Q1893 to Q1898, question 157: at which angle of a crossing does the vacuum lie lowest?"""
    r = load("angle_slope_5.json")
    slope = [(4 * x["slope"] - x["wide"]) / 3 for x in r]                   # one degree and two degrees on either side, the third power taken out
    verdict("Q1893", len(r) == 10 and max(map(abs, slope)) < 1e-5 and all(x["bend"] > 0 and abs(x["level"] - x["exclude"]) < 1e-6 for x in r),
            f"a third of a turn, uneven seams: slope at the most {max(map(abs, slope)):.0e} ({max(abs(x['slope']) for x in r):.0e} with the third power in), bend {min(x['bend'] for x in r):.2f} to {max(x['bend'] for x in r):.2f},",
            f"level off by {max(abs(x['level'] - x['exclude']) for x in r):.0e}")
    C, seven = curves(), {0., 30., 60., 90., 120., 150., 180.}
    minus, plus = ({k[3]: E for k, E in C.items() if k[:3] == (.75, 3., own)} for own in (-1, 1))
    full = len(minus) == 4 and all(seven <= set(E) for E in minus.values())
    lowest = [min(E, key=E.get) == 120 for E in minus.values()]
    lead = [(E[0] - E[120], min(E[90], E[150]) - E[120]) for E in minus.values() if {0., 90., 120., 150.} <= set(E)]
    verdict("Q1894", all(lowest) and all(a >= .2 and b >= .02 for a, b in lead) and (full or None), f"it decides, smallest whole foam: lowest at a third of a turn in {sum(lowest)} of {len(minus)} classes of footprint signs;",
            "nought lies higher by", [round(a, 3) for a, _ in lead], ", the better of 90 and 150 by", [round(b, 3) for _, b in lead])
    for E in minus.values():
        print("   minus at one corner:", show(E))
    for E in plus.values():
        print("   plus at one corner:", show(E))
    full = len(plus) == 4 and all(seven <= set(E) for E in plus.values())
    low, best = min((v, k) for E in plus.values() for k, v in E.items()), min(v for E in minus.values() for v in E.values())
    verdict("Q1895", low[1] == 0 and low[0] > best + .1 and (full or None), f"it decides: with a plus the best is {low[0]:.4f} at {low[1]:g} degrees, {low[0] - best:.3f} above the best with a minus")
    more = {k[:2]: E for k, E in C.items() if k[:2] != (.75, 3.) and set(k[3]) == {1}}
    full = len(more) == 3 and all(seven - {30.} <= set(E) for E in more.values())
    for k, E in more.items():
        print(f"   first class, step {k[0]:g}, price {k[1]:g}:", show(E))
    for k, E in C.items():
        if k[:2] != (.75, 3.) and set(k[3]) != {1}:
            print(f"   No line: another class, step {k[0]:g}, price {k[1]:g}:", show(E))
    verdict("Q1896", all(min(E, key=E.get) == 120 for E in more.values()) and (full or None), "other steps and prices, first class")
    clean = collections.defaultdict(dict)                   # the lowest over the classes of footprint signs, for each part r that goes the wrong way round
    for file, d in gather("angle_clean_*.json"):
        for x in d:
            key = (x["home"], x["wrong"])
            clean[tuple(file[:-5].split("_")[2:4])][key] = min(x["level"], clean[tuple(file[:-5].split("_")[2:4])].get(key, 0.))
    for (net, price), E in clean.items():
        lead = [(r, E[1, r] - E[2, r]) for r in sorted({r for _, r in E})]
        level = [a + (b - a) * u / (u - v) for (a, u), (b, v) in zip(lead, lead[1:]) if u > 0 >= v]
        print(f"   No line: a click that can go the wrong way round, {net}, price {price}: home after one full turn lies higher by", {r: round(x, 4) for r, x in lead}, "; level at", [round(r, 3) for r in level])
    r = load("angle_kinds_24.json")
    verdict("Q1897", r[-1]["firm"] >= 10, "Kelvin's foam, 24 kinds, pairs a radian squared a corner:", {f"box of {x['L']}": f"{x['firm']:.1f} = {x['kinds']} x {x['loss']:.3f} - {x['win']:.2f}" for x in r}, f"; level at {r[-1]['win'] / r[-1]['loss']:.1f} kinds")
    one, two = ([x for _, d in gather(f"angle_wall_{k}_3_1.5.json") for x in d] for k in (1, 2))
    verdict("Q1898", len(two) == 4 and all(b["bend"] > 2 * a["bend"] for a, b in zip(one, two)) if two else None, "one wall, bend with one kind and with two:", [(a["price"], round(a["bend"], 3), round(b["bend"], 3)) for a, b in zip(one, two)])


def crossing(rows):
    """The highest price at which one electron more costs nothing, and the deepest it gets."""
    r = sorted((x["price"], x["electron"]) for x in rows)
    light = [a + (b - a) * u / (u - v) for (a, u), (b, v) in zip(r, r[1:]) if u * v < 0]
    return max(light) if light else None, min(e for _, e in r)


def room():
    """Q1899 and Q1984 to Q1994, questions 158 and 159: one end only at a corner, or a price for the second."""
    d = load("angle_apart_kelvin.json")
    off = max(abs(E - w) for _, E, w in d["rows"])
    verdict("Q1899", len(d["rows"]) == 16 and off < 1e-6, f"room for one, Kelvin's voxel, all {len(d['rows'])} sets of wall signs at a third of a turn: off by {off:.0e} from ends that exclude, worked without parts")

    def best(net, step, price, second="one"):
        rows = [r for name, d in gather(f"room_best_{net}_{step}_{price}_{second}*.json") for r in d]
        third = min(r["energy"] for r in rows if r["turned"])
        return third, {m: min(r["energy"] for r in rows if not r["turned"] and r["mirror"] == m) for m in (1, -1)}, rows
    third, nought, rows = best("kelvin", ".75", "3")
    verdict("Q1984", min(nought.values()) - third >= .02, f"it decides: Kelvin's voxel, {sum(r['turned'] for r in rows)} sets of signs: a third of a turn {third:.4f}, nought", {f"positrons {m:+d}": round(v, 4) for m, v in nought.items()})
    other = {k: best("kelvin", *k)[:2] for k in ((".5", "2"), (".85", "3.4"), (".75", "2"), (".75", "4.5"))}
    verdict("Q1985", all(min(n.values()) > a for a, n in other.values()), {f"step {k[0]}, price {k[1]}": (round(a, 4), round(min(n.values()), 4)) for k, (a, n) in other.items()})
    drawn = {name.split("_")[2][:-5]: {float(k): v for k, v in d["rows"]} for name, d in gather("angle_drawn_*.json")}
    verdict("Q1986", len(drawn) == 5 and all(min(E, key=E.get) == 120 for E in drawn.values()), "uneven seams:", {k: show(E) for k, E in drawn.items()})
    lot = [{float(k): v for k, v in d["rows"]} for _, d in gather("angle_room_ports_.75_3_*.json")]
    verdict("Q1987", all(min(E, key=E.get) == 120 for E in lot) and (len(lot) == 2 or None), "net of four ports, signs by lot:", [show(E) for E in lot])
    light = {net: [r for _, d in gather(f"room_light_{net}_.75_one_*.json") for r in d] for net in ("kelvin", "ports", "ports4", "ports6", "ports10")}
    least = {net: min(r["electron"] for r in light[net] if -2 <= r["price"] <= 6) for net in ("kelvin", "ports")}
    verdict("Q1988", min(least.values()) >= .5, "it decides: one electron more with room for one, the least it costs at any price from -2 to 6:", {k: round(v, 3) for k, v in least.items()}, "; light at price", {k: round(crossing(light[k])[0], 3) for k in least})
    cost = {c: [r for _, d in gather(f"room_light_kelvin_.75_{c}_*.json") for r in d] for c in (1, 2, 4, 8)}
    found = {c: crossing(r) for c, r in cost.items() if r}
    verdict("Q1989", found[1][0] is not None and found[8][0] is None if 1 in found and 8 in found else None, "a cost for the second end, light price and deepest:", {c: (a and round(a, 3), round(b, 3)) for c, (a, b) in found.items()},
            {c: [(r["price"], round(r["electron"], 3)) for r in x] for c, x in cost.items() if x})
    some = [(name, {t: min(r["energy"] for r in d if r["turned"] == t) for t in (True, False)}) for name, d in gather("room_some_kelvin_*.json")]
    verdict("Q1990", any(x[True] < x[False] for _, x in some) if some else None, "it decides: at the light price, a third of a turn and nought:", {name[17:-5]: (round(x[True], 4), round(x[False], 4)) for name, x in some})
    ports = {x: best("ports", ".75", x) for x in ("3", ".553")}
    verdict("Q1991", all(min(n.values()) - a >= .02 for a, n, _ in ports.values()), "it decides: net of four ports, eight corners:", {f"price {x}": (f"{sum(r['turned'] for r in rows)} sets", round(a, 5), {m: round(v, 5) for m, v in n.items()}) for x, (a, n, rows) in ports.items()})
    runs = {name.split("_")[2]: d for name, d in gather("room_runs_*.json")}
    heavy = {}
    for net, d in runs.items():
        rest = np.mean([r["electron"] for r in d if r["wave"] == 0])
        heavy[net] = {w: [round(float(r["electron"] - rest) / w, 3) for r in d if r["wave"] == w] for w in sorted({r["wave"] for r in d if r["wave"]})}
    flat = [x for h in heavy.values() for y in h.values() for x in y]
    verdict("Q1992", all(max(sum(h.values(), [])) < 1.1 * min(sum(h.values(), [])) for h in heavy.values()) and 2 / 3 <= min(flat) and max(flat) <= 4 / 3, "it decides: the electron's level over its wave number, three ways round, free 4/3:", heavy)
    size = {net: crossing(light[net]) for net in ("ports4", "ports6", "ports", "ports10")}
    verdict("Q1993", all(a is not None for a, _ in size.values()) and size["ports10"][1] > size["ports6"][1], "light price and deepest over the size of the box:", {k: (round(a, 3), round(b, 3)) for k, (a, b) in size.items()})
    pattern = {}
    for r in ports[".553"][2]:
        if r["turned"]:
            pattern.setdefault(r["walls"], []).append(r["energy"])
    mean, low = np.mean([v for p in pattern.values() for v in p]), min(np.mean(p) for p in pattern.values())
    verdict("Q1994", 24 * (mean - low) >= .3, f"24 kinds, {len(pattern)} patterns of rings: the best lies {24 * (mean - low):.2f} pairs a corner under the mean of all")


def windings():
    """Q1995 to Q1999, question 157b: four windings at right angles, and very many kinds."""
    r = load("windings_check.json")
    off = max(abs(x["half"] - y) for x in r for y in x["windings"])
    verdict("Q1995", len(r) == 10 and off < 1e-6, f"four windings against the half unit, one wall, uneven seams: off by {off:.0e}")
    many = lambda box: {x["angle"]: x["level"] for _, d in gather(f"windings_many_{box}_.75_3_*.json") for x in d}
    big = {box: many(box) for box in ("foam2", "ports2")}
    verdict("Q1996", all(min(E, key=E.get) == 120 and E[0] - E[120] >= .8 for E in big.values()), "it decides, very many kinds:", {box: show(E) for box, E in big.items()})
    print("   smaller boxes:", {box: show(E) for box, E in ((b, many(b)) for b in ("foam1", "ports1")) if E})
    best = {"four": {}, "whole": {}}
    for _, c in gather("angle_curve_*.json"):
        if (c["step"], c["price"], c["own"], c.get("mirror", 1)) == (.75, 3., -1, 1):
            for k, v in c["rows"]:
                best[c["piece"]][k] = min(v, best[c["piece"]].get(k, 9.))
    pieces = {}
    for piece, one in best.items():
        E = {}
        for _, d in gather(f"windings_many_{piece}_.75_3_*.json"):
            for x in d:
                E[x["angle"]] = min(x["level"], E.get(x["angle"], 9.))
        pieces[piece] = {k: (round(one[k], 4), round(E[k], 4)) for k in sorted(set(one) & set(E))}
    verdict("Q1997", all(b >= a - 1e-4 and (k != 120 or abs(a - b) < 1e-4) for E in pieces.values() for k, (a, b) in E.items()) and (all(len(E) >= 7 for E in pieces.values()) or None), "one kind and very many:", pieces)
    turned = {}
    for _, d in gather("windings_mirrored_*.json"):
        for x in d:
            turned.setdefault((x["piece"], x["signs"]), {})[tuple(x["back"])] = {float(k): v for k, v in x["level"].items()}
    ok = all(min(v for E in x.values() for v in E.values()) >= min(E[120.] for E in x.values()) - 1e-5 for x in turned.values())
    verdict("Q1998", ok and (bool(turned) or None), "one kind, mirrored corners: with three seams at a corner they can't differ, so the line is empty as written. Four seams, the smallest whole foam:",
            {str(b): show(E) for (p, _), x in turned.items() if p == "whole" for b, E in x.items()})
    one, two = ([x for _, d in gather(f"angle_wall_{k}_3_1.5.json") for x in d] for k in (1, 2))
    lots = {(x["signs"], price, x["angle"]): x["level"] for price in ("3", "1.5") for _, d in gather(f"windings_many_wall_.75_{price}_*.json") for x in d}
    rows = [(price, k, one[i]["level"][k], two[i]["level"][k] / 2, lots.get((str(i % 2), "3" if price == 3 else "1.5", float(k)))) for i, price in enumerate(x["price"] for x in one) for k in one[i]["level"]] if two else []
    verdict("Q1999", all(a <= b + 1e-4 and (c is None or b <= c + 1e-4) for _, _, a, b, c in rows) if rows else None, "one wall, for each kind (price, angle, one kind, two, very many):", [(p_, k, round(a, 4), round(b, 4), c and round(c, 4)) for p_, k, a, b, c in rows])


def flip():
    """Grant's flip rule and the 90 degrees, no line fixed; then Q2400 to Q2404, question 157c."""
    for name, d in gather("flip_rule_*.json"):
        off = {rule: max(max(abs(np.array(x["levels"]) - x["exclude"])) for x in d if x["rule"] == rule and len(x["levels"])) for rule in ("all", "seams", "none")}
        print(f"The flip rule on {name[10:-5]}, 0, 2 and 4 electrons more, six levels each: apart from ends that exclude by", {k: f"{v:.0e}" if v < 1e-5 else f"{v:.2f}" for k, v in off.items()}, "(which switches count)")
    g = load("flip_gearing.json")
    third = next(x for x in g[:-1] if x["angle"] == 120)
    print(f"The gearing: a third of a turn for each crossing, in by one seam and out by another: {min(third['turned']):.3f} to {max(third['turned']):.3f} degrees, axes at right angles to {np.abs(np.triu(np.array(third['axes']) @ np.array(third['axes']).T, 1)).max():.0e};",
          f"two such in the other order {g[-1]['other_order']:.3f} degrees apart; the axis {g[-1]['wall_and_axis']:.1f} degrees off the wall's own")
    for x in load("flip_loops.json"):
        print(f"The loops, {x['net']}, {x['walls']} rings: all have definite signs at once at", [k for k, v in x["misfit"].items() if v < 1e-9], "degrees")
    print("A corner that is its own mirror image, half a unit with one round and one pointing state, off by:", {k: f"{v:.0e}" for k, v in load("flip_nohand.json")[0].items()})
    print("Whole walls instead of seams:", {f"{x['foam']}, {x['voxels']} voxels": f"{x['odd']} of {x['walls']} walls odd, " + ("possible" if x["clash"] == 0 else "not possible") for x in load("flip_walls.json")})

    def by(piece, step, price, own):
        out = {}
        for _, d in gather(f"flip_kinds_{piece}_*.json"):
            for x in d:
                if (x["step"], x["price"], x["own"]) == (step, price, own):
                    out[x["one_turn"]] = (x["levels"][0], len(x["levels"]))
        return dict(sorted(out.items()))
    up = lambda E, way: all(way * (E[b][0] - E[a][0]) > 0 for a, b in zip(list(E), list(E)[1:]))
    whole = by("whole", .75, 3., -1)
    flat = {s: E[0.] for (t, x, own, s), E in curves().items() if (t, x, own) == (.75, 3., -1) and 0. in E}
    if flat:
        whole[5] = (min(flat.values()), len(flat))
    base = whole.get(0, (-1.3407,))[0]
    verdict("Q2400", all(E[0] - base >= .05 for k, E in whole.items() if k) and (set(range(6)) <= set(whole) or None), "it decides, smallest whole foam, so many corners that come home after one full turn: lowest level, sets of signs:", {k: (round(E, 4), n) for k, (E, n) in whole.items()})
    verdict("Q2401", up(whole, 1) and (set(range(6)) <= set(whole) or None), "each further one raises it")
    E = by("four", .75, 3., 1)
    verdict("Q2402", up(E, -1) if len(E) == 5 else None, "four corners, a plus for two different ends at one corner:", {k: round(v[0], 4) for k, v in E.items()})
    rows = {(t, x): by("four", t, x, -1) for t, x in ((.75, 3.), (.5, 2.), (.85, 3.4), (.75, 6.), (.75, 1.5))}
    verdict("Q2403", all(up(E, 1) for E in rows.values()) and (all(len(E) == 5 for E in rows.values()) or None), "four corners, minus, (step, price):", {k: [round(v[0], 4) for v in E.values()] for k, E in rows.items()})
    draws = {name[11:-5]: {tuple(x["home"]): x["level"] for x in d} for name, d in gather("flip_drawn_*.json")}
    least = {k: min(E[tuple(sorted(h + (c,)))] - E[h] for h in E for c in range(4) if c not in h) for k, E in draws.items()}
    verdict("Q2404", all(v > 0 for v in least.values()) and (len(draws) == 3 or None), "uneven seams, all sixteen patterns: the least that one more corner of that kind raises the level:", {k: round(v, 4) for k, v in least.items()})


def gate():
    """Q2405 to Q2410, questions 157d and 157e: the flip rule as a plain gate, whose bit at each corner counts a plus or a minus for good."""
    def by(piece, plain=False, mirror=1, step=.75, price=3.):
        out = {}
        for _, d in gather(f"flip_gate_{piece}_*.json"):
            for x in d:
                if (x["step"], x["price"], x.get("plain", False), x.get("mirror", 1)) == (step, price, plain, mirror):
                    out[x["plus"]] = x["level"]
                    if not plain and mirror > 0:
                        out.setdefault(0, x["exclude"])                                 # the same thing: all minus are ends that exclude (checked where both are there)
        return dict(sorted(out.items()))
    show = lambda E: {k: round(v, 4) for k, v in E.items()}
    up = lambda E: all(E[b] > E[a] for a, b in zip(list(E), list(E)[1:]))
    whole = by("whole")
    full = set(range(6)) <= set(whole) or None
    verdict("Q2405", all(v - whole[0] >= .02 for k, v in whole.items() if k) and full if whole else None, "it decides, smallest whole foam, the bit counts a plus at so many corners:", show(whole))
    verdict("Q2406", up(whole) and full if whole else None, "each further one raises it")
    draws = {}
    for name, d in gather("flip_gate_drawn_*.json"):
        for x in d:
            if x.get("mirror", 1) > 0:
                draws.setdefault((x.get("plain", False), int(re.search(r"drawn_(\d+)", name).group(1))), {})[tuple(x["home"])] = x["level"]
    ends = {k: (min(E, key=E.get), round(E[()], 4), round(E[0, 1, 2, 3], 4)) for k, E in draws.items()}
    halves, plain = ({d: E for (p, d), E in ends.items() if p == q} for q in (False, True))
    least = {d: min(E[tuple(sorted(h + (c,)))] - E[h] for h in E for c in range(4) if c not in h) for (p, d), E in draws.items() if not p}
    verdict("Q2407", all(v > 0 for v in least.values()) and (len(least) == 3 or None), "uneven seams, all sixteen patterns: the least that one more plus raises the level:", {k: round(v, 4) for k, v in least.items()},
            "; draw, lowest pattern, all minus, all plus:", halves)
    print("   other pieces:", {piece: show(by(piece)) for piece in ("four", "ports4")}, "; positrons with the other sign, four corners:", show(by("four", mirror=-1)))
    bare = by("whole", plain=True)
    verdict("Q2408", bare[0] - bare[5] >= .02 if {0, 5} <= set(bare) else None, "it decides, a crossing counts nothing beside the gate, smallest whole foam:", show(bare))
    verdict("Q2409", all(E[1] < E[2] for E in halves.values()) and all(E[1] > E[2] for E in plain.values()) and (len(halves) == len(plain) == 3 or None), "uneven seams, crossings count nothing, draw, lowest pattern, all minus, all plus:", plain)
    a, b = by("ports4"), by("ports4", plain=True)
    verdict("Q2410", all(abs(a[k] - b[k]) < 1e-4 for k in (0, 4)) if {0, 4} <= set(a) & set(b) else None, "even rings only, quarter cycles and none:", show(a), show(b))
    print("   crossings count nothing, four corners:", show(by("four", plain=True)), "; positrons with the other sign:", show(by("four", plain=True, mirror=-1)))


def summed(rows, key):
    """An endless net from its connected pieces up to one seam, two seams and so on. key: which stored level of a piece; its pairs are (this way, exclusion)."""
    brings, total = {}, collections.defaultdict(lambda: np.zeros(2))
    for r in sorted(rows, key=lambda r: len(r["piece"])):
        piece = tuple(tuple(map(tuple, b)) for b in r["piece"])
        own = np.array(r["energy"].get(key, r["energy"].get(key.strip("+-"))))
        for k in range(1, len(piece)):
            for part in itertools.combinations(piece, k):
                if connected(part):
                    own = own - brings[shape(part)]
        brings[shape(piece)] = own
        total[len(piece)] += r["many"] * own
    return np.cumsum([total[k] for k in sorted(total)], 0)


def signs():
    """Q2411 to Q2418, question 157f: the ways to count that single out no direction. File names have p for + and m for a doubled -."""
    def stored(pattern, other=False):
        return [r for name, d in gather(pattern) if name.endswith("_other.json") == other for r in d]
    exact = {(x["net"], x["price"]): x["level"][-1] for x in stored("signs_exact_*.json")}
    lead = {}
    for other, (net, shapes, most), way in itertools.product((False, True), (("kelvin", 81, 5), ("ports", 36, 5), ("kelvin", 24, 4), ("ports", 0, 4)), ("p-p", "mmp", "pmm")):
        rows = stored(f"signs_pieces_{net}_{way}_{most}_*.json", other)
        if not rows or len(rows) < shapes:
            continue
        for x in (3., 6.):
            got = {square: summed(rows, f"{x:g}{square}") for square in ("+-" if net == "kelvin" else "+")}
            square = min(got, key=lambda q: got[q][-1, 0])
            E = got[square][:, 0]
            lead[net, x, way, other, most] = (E[-1] - exact[net, x], abs(E[-1] - E[-2]))
            print(f"   {net}, price {x:g}: ({rows[0]['way']})" + (", positrons with the other sign" if other else "") + f", squares {square}, up to 1, 2, ... seams {np.round(E, 4).tolist()}; exclusion {exact[net, x]:.4f}, by the same pieces {[round(float(v[-1, 1]), 4) for v in got.values()]}; higher by {lead[net, x, way, other, most][0]:.4f}, the last pieces bring {lead[net, x, way, other, most][1]:.4f}")

    def get(net, x, least, last=False, other=False):
        a = lead.get((net, x, "p-p", other, 5))
        return a and a[0] >= least and (not last or a[1] < a[0])
    verdict("Q2411", get("kelvin", 3., .10), "it decides: the endless Kelvin foam, a light electron")
    verdict("Q2412", get("kelvin", 6., .02, True), "the same, twice the price")
    base = min(x["exclude"] for _, d in gather("flip_gate_whole_.75_3_*.json") for x in d)

    def whole(line, least, other, words):
        low = {way: [x["level"] for x in stored(f"signs_ends_whole_{way}_*.json", other)] for way in ("mmp", "pmm", "p-p")}
        ok = all(min(v) - base >= least for v in low.values() if v) and (all(len(v) == 64 for v in low.values()) or None)
        verdict(line, ok, f"smallest whole foam, exclusion {base:.4f}, lowest of so many sets of ring signs{words}:", {w.replace("p", "+").replace("m", "-"): (round(min(v), 4), len(v)) for w, v in low.items() if v})
    whole("Q2413", .05, False, "")
    box = [x["level"] for x in stored("signs_ends_kelvin_p-p_*.json")]
    verdict("Q2414", min(box) >= -1.3113 + .05 and (len(box) == 32 or None) if box else None, "Kelvin's voxel closed on itself, exclusion -1.3113 on the mean:", f"{min(box):.4f} to {max(box):.4f} of {len(box)}" if box else "")
    pair = [get("ports", 3., .10), get("ports", 6., .02)]
    verdict("Q2415", None if None in pair else all(pair), "the endless net of four ports")
    mix = {name[12:-5]: {tuple(x["home"]): x["level"] for x in d} for name, d in gather("signs_mixed_*.json")}
    verdict("Q2416", all(min(E, key=E.get) == () for E in mix.values()) and (len(mix) == 4 or None), "four corners, (---) and (+-+) mixed: all (---), the lowest with one, two, three (+-+) and all:",
            {k: [round(min(v for h, v in E.items() if len(h) == n), 4) for n in range(5)] for k, E in mix.items()})
    pair = [get("kelvin", 3., .05, other=True), get("kelvin", 6., .01, other=True)]
    verdict("Q2417", None if None in pair else all(pair), "it decides: the endless Kelvin foam, positrons with the other sign")
    whole("Q2418", .03, True, ", positrons with the other sign")
    for name, d in gather("signs_eight_*.json"):
        print(f"   all eight ways, {name[12:-5]}:", {x["way"]: round(x["level"], 4) for x in d})
    for name, d in gather("signs_turned_*.json"):
        print(f"   turned against up and down, {name[13:-5]}: moves by", {x["way"]: f"{np.ptp(x['levels']):.0e}" for x in d})
    off = collections.defaultdict(list)
    for x in stored("signs_costly_*.json") + stored("signs_costly_*.json", True):
        t = x["step"]
        if "way" in x:
            a, b, c = ("+-".index(k) for k in x["way"])
            each = 8 if (a == 1) == (x["mirror"] == 1) else 4
            off["ways"] += [abs(x[k] - (7 + 6 * (a != b) + 12 * (a != c) - each * t * t)) for k in ("corner", "kelvin")]
            sides = 2 + 4 * t * t if x["mirror"] == 1 else 2 - 4 * t * t
            off["flat four-sided rings"].append(abs(x["square"]["flat"] + (sides if a == 1 else -sides)))
            off["three-sided rings"] += [abs(E + 3 * t * s * (a == 1 and x["mirror"] == 1)) for E, s in zip(x["three"], (1, -1))]
        else:
            off["angles"].append(abs(x["corner"] - (7 - (6 + 2 * x["mirror"]) * t * t) - (18 + 4 * x["mirror"] * t * t) * ((1 + 2 * np.cos(np.radians(x["angle"]))) / 3) ** 2))
    print("   a costly electron, off the formulas by hand:", {k: f"{max(v):.0e} in {len(v)}" for k, v in off.items()})
    for x in stored("signs_star_*.json") + stored("signs_star_*.json", True):
        print(f"   one corner with its four seams in full, ({x['way']})" + (", positrons with the other sign" if x["mirror"] < 0 else "") + f", prices {', '.join(x['prices'])}: {np.round(x['full'], 3).tolist()}, by single seams and pairs of them {x['sum']:.3f}")
    print("   No line: do electrons and positrons step alike by choice? Exclusion, alike and with the other sign:",
          {f"{x['net']}, price {x['price']:g}": (round(exact[x["net"], x["price"]], 4), round(x["level"][-1], 4)) for x in stored("signs_exact_*.json", True)},
          "; the other sign on one, two, three of a corner's four seams:", {f"price {x['price']:g}": np.round(x["some"], 4).tolist() for x in stored("signs_exact_*.json", True) if "some" in x})


def click():
    """Questions 157g and 157h, Q2419 to Q2439. runs: (piece, electrons more, price, class, rule at one corner) -> its rows, one for each angle.
    A run may be stored in parts, and a part begins at an angle that another one has already. Then the row that says how much is kept from the angle before is taken."""
    runs = {}
    for name, d in gather("loose_kept_*.json"):
        word = [w for w in d.get("word", []) if w in ("plus", "room")]
        here = runs.setdefault((d["piece"], d["more"], d["price"], int(name.split("_")[5]), word[0] if word else "minus"), {})
        here.update({r["angle"]: r for r in d["rows"] if r["kept"] is not None or r["angle"] not in here})

    def judge(line, keys, angles, good, words):
        """good(row) for every run named and every angle asked for; a run or an angle that is missing leaves the line open unless it has missed already."""
        rows = [(k, x, runs.get(k, {}).get(x)) for k in keys for x in angles]
        bad = [(k[3], k[2], x) for k, x, r in rows if r and not good(r)]
        lacking = [(k[3], k[2], x) for k, x, r in rows if not r]
        verdict(line, False if bad else None if lacking else True, words, *(["; not so for (class, price, angle)", bad] if bad else []), *(["; still to run", lacking] if lacking else []))

    def minus(r, least=0.):
        side = [q[4] for q in r["trades"]]
        return max(side) < 0 and np.mean(side) <= -least

    def same(least, gap):
        return lambda r: (r["kept"] is None or r["kept"] >= least) and r["next"] >= gap
    light, dear = [("whole", 2, 3., c, "minus") for c in (0, 3)], [("whole", 2, 6., c, "minus") for c in (1, 2)]
    around, empty = (60., 75., 90., 105., 120., 135., 150., 165.), lambda keys: [(k[0], 0, *k[2:]) for k in keys]
    judge("Q2419", light, (75., 90., 105., 135., 150.), lambda r: minus(r, .3), "it decides: smallest whole foam, light electron, two that trade count a minus, at least 0.3 on the mean")
    judge("Q2420", light, around, same(.7, .1), "it decides: the lowest states with two more stay the same ones")
    judge("Q2421", empty(light), around, same(.7, .05), "the same for the vacuum")
    judge("Q2422", light, (15.,), lambda r: np.mean([q[4] for q in r["trades"]]) > 0, "at 15 degrees a plus on the mean")
    judge("Q2423", dear, (90., 105., 135., 150.), minus, "price 6, a minus for every wall and way round")
    many = {name[11]: d for name, d in gather("loose_many_[123]_*.json")}
    verdict("Q2424", all(min(d, key=lambda r: r["level"])["angle"] == 120 for d in many.values()) and (len(many) == 3 or None), "very many kinds, foams without order, lowest at:", {k: min(d, key=lambda r: r["level"])["angle"] for k, d in many.items()})
    verdict("Q2425", all(r["windings"] >= r["least"] - 1e-9 for d in many.values() for r in d) and (len(many) == 3 or None), "the windings' lowest level never under the one by hand; at (angle: level, by hand):",
            {r["angle"]: (round(r["windings"], 3), round(r["least"], 3)) for r in many.get("1", [])})
    judge("Q2426", dear + empty(dear), around, lambda r: same(.7, .3 if "trades" in r else .03)(r), "it decides for the clean case: price 6, the lowest state stays the same one, with two more and for the vacuum")
    row = {x: np.mean([q[4] for q in r["trades"]]) for x, r in sorted(runs.get(("four", 2, 3., 0, "minus"), {}).items())}
    signs_ = [np.sign(v) for x, v in row.items() if x <= 120]
    verdict("Q2427", sum(a != b for a, b in zip(signs_, signs_[1:])) == 1 and row[75.] < 0 if row else None, "four corners, from minus to plus once under 120 degrees, and under 75")
    two = {(d[0]["net"], d[0]["cost"]): {r["box"]: r for r in d} for _, d in gather("corner_alike_*.json")}

    def power(rows, key):
        a, b = sorted(rows)[-2:]
        return float(np.log(rows[a][key] / rows[b][key]) / np.log(b / a))
    free = [two.get((net, 0.)) for net in ("ports", "kelvin")]
    verdict("Q2428", None if None in free else all(4 <= power(d, "won") <= 6 and all(r["won"] < 1e-3 for r in d.values() if r["corners"] >= 500) for d in free), "two alike, both at one corner for nothing, win back:",
            {f"{r['net']}, {r['corners']} corners": f"{r['won']:.1e}" for d in free if d for r in d.values()}, "; powers of the box", [round(power(d, "won"), 2) for d in free if d])
    apart = [{r["box"]: r for r in d} for _, d in gather("corner_unlike_ports*.json")]
    verdict("Q2429", all(d[4]["moved"] < .2 and .7 <= power(d, "moved") <= 1.3 for d in apart) if apart else None, "two unlike, a plus at one corner, the lowest level moves by:",
            {r["corners"]: round(r["moved"], 4) for d in apart for r in d.values()}, "of the first step; powers", [round(power(d, "moved"), 2) for d in apart])
    room, plus = [("whole", 2, p, c, "room") for p in (3., 6.) for c in (1, 2)], [("whole", 2, 6., c, "plus") for c in (1, 2)]
    near = (90., 105., 120., 135., 150.)
    judge("Q2430", room, near, lambda r: minus(r, .3) and same(.7, .1)(r), "it decides: a corner has room for one end only, two that trade count a minus, and the lowest state stays the same one")
    judge("Q2431", plus, near, lambda r: minus(r, .3) and same(.7, .1)(r), "it decides: a plus for two unlike at one corner, the same")
    judge("Q2432", empty(room), near, same(.7, -1.), "room for one, the vacuum's lowest state stays the same one")
    off = {(d["piece"], d["price"], tuple(d["word"])): d["rows"] for _, d in gather("loose_crooked_*.json")}
    corners4 = off.get(("four", 3., ()), [])

    def crooked(line, hands, words):
        small = [r for k, d in off.items() if k[0] == "whole" and ("hands" in k[2]) == hands for r in d]
        verdict(line, None if len(small) < 40 else sum(r["trade"][1] < 0 for r in small) >= 36 and all(r["trade"][2] < 0 for r in small), f"{words}: a minus for every wall in {sum(r['trade'][1] < 0 for r in small)} of {len(small)};",
                "mean", [round(f(r["trade"][2] for r in small), 2) for f in (min, max)] if small else "", "; weakest of all walls", round(max(r["trade"][1] for r in small), 2) if small else "")
    crooked("Q2433", False, "crooked corners, room for one")
    verdict("Q2434", None if len(corners4) < 20 else all(r["trade"][2] < 0 for r in corners4), f"crooked corners, four of them, the rule of section 9CX at one corner: a minus on the mean in {sum(r['trade'][2] < 0 for r in corners4)} of {len(corners4)};",
            "mean", [round(f(r["trade"][2] for r in corners4), 2) for f in (min, max)] if corners4 else "")
    hands = collections.defaultdict(list)
    for name, d in gather("loose_hands_*.json"):
        for r in d:
            hands[r["price"], r["more"]].append(r["level"])
    verdict("Q2435", all(np.ptp(v) < 1e-3 and len(v) == 16 for v in hands.values()) if len(hands) == 4 else None, "each corner its own hand, exactly a third of a turn: levels over all 16 patterns",
            {f"price {k[0]:g}, {k[1]} more": [round(min(v), 4), round(max(v), 4)] for k, v in hands.items()})
    crooked("Q2436", True, "crooked corners and hands by lot, room for one")
    for _, d in gather("loose_alike_prism_room.json"):
        for price, halves in d.items():
            first = min(halves, key=lambda h: halves[h][0][0][0])
            print(f"   eight corners, room for one, price {price}, worked without parts: vacuum lowest in the half {first}, {halves[first][0][0]}, the other half {[h[0][0] for k, h in halves.items() if k != first][0]}; two more there {halves[first][1][:2]}")
    for _, d in gather("loose_four_*.json"):
        for r in d:
            print("   four electrons more, room for one, price {price:g}, product of the ring signs {half:+d}: half a unit at each corner {parts:.4f}, by decree {decree:.4f}".format(**r))
    judge("Q2437", [("prism", 2, 6., 0, "room")], near, lambda r: minus(r, .3) and same(.7, .1)(r), "a larger whole foam, eight corners, room for one: two that trade count a minus, and the lowest state stays the same one")
    kinds = {(int(name.split("_")[1]), r["xi"]): r for name, d in gather("kinds_*.json") for r in d}
    left = lambda xi: next((kinds[k]["left"] for k in sorted(kinds, reverse=True) if abs(k[1] - xi) < 1e-3), None)
    verdict("Q2438", None if left(16) is None else abs((1 - left(16)) * 16 ** 2 / 6 - 1) <= .1, "very many kinds, nothing said about two unlike at one corner: dear ends lose what the hand says; lost at xi 16:", None if left(16) is None else round(1 - left(16), 4), "by hand", round(6 / 16 ** 2, 4))
    verdict("Q2439", None if left(.6124) is None else left(.6124) <= .35, "it decides: 24 kinds at price 3, the win left:", None if left(.6124) is None else round(left(.6124), 3))
    print("   win left, by price over the root of the number of kinds:", {f"{xi:g}": round(left(xi), 3) for xi in sorted({k[1] for k in kinds}, reverse=True)})
    for _, d in gather("corner_worst_*.json"):
        for r in d:
            print("   one crooked corner at the worst, clicks from {low:g} to {high:g} degrees, axes up to {tilt:g} off: least left of the four acts {weakest:.3f}, a trade through it {trade:.2f}".format(**r))
    for _, d in gather("gear_level_*.json"):
        for r in d:
            print("   four amounts geared at each corner, price {price:g}, {more} more: {level:.4f}, ends that exclude {exclude:.4f}".format(**r))
    print("   two that trade beside one alone, mean over all walls and ways round (one alone); by hand, a trade through one corner:")
    for x in sorted({x for r in runs.values() for x in r}):
        g = (1 + 2 * np.cos(np.radians(x))) / 3
        print(f"   {x:3g}: by hand {1 - 2 * (1 - g) ** 2 * (1 + 2 * g):5.2f};", {" ".join(map(str, k)): f"{np.mean([q[4] for q in r[x]['trades']]):.2f} ({np.mean([q[3] for q in r[x]['trades']]):.2f})" for k, r in runs.items() if x in r and "trades" in r[x]})
    for k, r in runs.items():
        print("   ", *k, {f"{x:g}": (round(q["level"], 4), None if q["kept"] is None else round(q["kept"], 2), round(q["next"], 3)) for x, q in sorted(r.items())}, "(level, kept, next)")


def twist():
    """What may a corner cost that is wound up by a full turn? (question 157i, Q2440 to Q2446, and what was added after)"""
    rows = {(r["what"], r["law"], r["net"], r["kinds"], r["cost"]): r for pattern in ("cost", "trade", "kinds") for _, d in gather(f"twist_{pattern}_*.json") for r in d}
    laws = "cos", "square"
    share = lambda law, net, T, what="cost", many=1: min(rows[what, law, net, many, T]["two"])
    side = lambda law, T: np.array([t[3:] for t in rows["trade", law, "four", 1, T]["trades"]]).T
    both = lambda f: {law: f(law) for law in laws}
    x = both(lambda law: {T: round(share(law, "four", T), 3) for T in (.25, .5)})
    verdict("Q2440", min(v for r in x.values() for v in r.values()) >= .9, "it decides: four corners, home only after two full turns, by what one full turn costs (pairs):", x)
    x = both(lambda law: {T: round(share(law, "four", T), 3) for T in (1., 8.)})
    verdict("Q2441", all(r[1.] >= .75 > r[8.] for r in x.values()), x)
    costs = .25, .5, 1., 2., 4., 8.
    verdict("Q2442", all((side(law, T)[1] < 0).all() for law in laws for T in costs), "it decides: two that trade, the ways round that count a minus, of 24; the largest; one alone:",
            both(lambda law: {T: (int((side(law, T)[1] < 0).sum()), round(float(side(law, T)[1].max()), 4), round(float(side(law, T)[0].min()), 4)) for T in costs}))
    x = both(lambda law: {T: (round(float(side(law, T)[1].mean()), 3), round(min(rows["trade", law, "four", 1, T]["rings"]), 3)) for T in (.25, .5)})
    verdict("Q2443", all(-r[.25][0] >= .9 and r[.25][1] >= .85 and -r[.5][0] >= .8 and r[.5][1] >= .6 for r in x.values()), "two that trade, the mean, and the ring:", x)
    x = both(lambda law: [round(share(law, "ports4", T), 4) for T in (.25, 1., 4.)])
    verdict("Q2444", all(r[0] >= .9 and r[0] > r[1] > r[2] > .5 for r in x.values()), "net of four ports, a full turn at 0.25, 1 and 4:", x)
    wrong = {name: dict(rings=d["rings"], corners={(k, sorts): E for k, sorts, E in d["corners"]}) for f, d in gather("twist_wrong_*.json") for name in [f.split("_")[-1].removesuffix(".json")]}
    n = {"wall": 3, "four": 4, "ports4": 4}
    most = lambda net: (max(E for (k, _), E in wrong[net]["corners"].items() if k == n[net]) - wrong[net]["corners"][0, (1 << n[net]) - 1]) / n[net]
    good = [(1 - share(law, net, T), T / 2 / most(net), law, net, T) for w, law, net, many, T in rows if w == "cost" and law in laws and T / 2 / most(net) < 1]
    verdict("Q2445", all(p < q for p, q, *_ in good), "it can hardly fail: of the first sort, and the most by hand:", [(law, net, T, round(p, 3), round(q, 2)) for p, q, law, net, T in sorted(good, key=lambda r: r[2:])])
    x = both(lambda law: {f"{T:g} for each kind": [round(1 - share(law, "wall", T * many, "kinds", many), 3) for many in (1, 2)] for T in (.25, .5)})
    verdict("Q2446", all(b <= 1.1 * a for r in x.values() for a, b in [r["0.5 for each kind"]]), "one wall, of the first sort, one kind and two:", x)
    print("   by the cost of a full turn: level a corner; home only after two; ring definite (last the ring of four); what sits in wound-up corners, a corner")
    for (w, law, net, many, T), r in sorted(rows.items()):
        print(f"      {w} {net} {law} {many} {T:g}: {r['level']:.5f}; {min(r['two']):.4f}; {min(r['rings']):.4f}" + (f"; {r['corners']:.4f}" if "corners" in r else ""))
    for net, d in wrong.items():
        first = d["corners"][0, (1 << n[net]) - 1]
        print(f"   {net}, no cost: corners of the first sort lift the level by", {f"{k} ({sorts:0{n[net]}b})": round(E - first, 3) for (k, sorts), E in d["corners"].items()},
              "; the cheapest wrong ring by", round(d["rings"][1][1] - d["rings"][0][1], 3))
    print("   any number of kinds, a strict limit: at least so many corners home only after two full turns, mean ring at least")
    blind = {(d["law"], d["net"], d["cost"], key, push): levels for _, d in gather("twist_blind_*.json") for key in ("first", "rings") for push, levels, _ in d[key]}
    for f, d in gather("twist_bound_*.json"):
        if d["net"] != "wall":
            print(f"      {d['net']} {d['law']} {d['cost']:g} for each kind: {1 - min(q[2] for q in d['first']):.3f}", f"{max(q[2] for q in d['rings']):.3f}" if d["rings"] else "")
            for key in ("first", "rings"):
                for push, levels, _ in d[key]:
                    again = blind.get((d["law"], d["net"], d["cost"], key, push))           # the same search from noise alone: a lower level anywhere, and does it touch the limit?
                    if again:
                        lower = [f"others at pattern {k}: {b:.4f}, not {a:.4f}" for k, (a, b) in enumerate(zip(levels, again)) if b < a - 1e-6]
                        print(f"         {key} pushed by {push:g}, again from noise alone: the lowest level is the same to {abs(min(again) - min(levels)):.0e}", *(["; lower elsewhere:"] + lower if lower else []))


def ground():
    """Can a new corner come in without leaving a trace, and does it need a ground? (question 157j, Q2447 to Q2453, and what was added after)"""
    rows = {(r["what"], r["law"], r["net"], r["cost"]): r for what in ("cost", "trade") for _, d in gather(f"ground_{what}_*.json") for r in d}
    laws, costs = ("cos", "square"), (.25, .5, 1., 2., 4., 8.)
    both = lambda f: {law: f(law) for law in laws}
    over = lambda *key: rows[key]["level"]["one over"] - rows[key]["level"]["all"]
    mean = lambda law, T, key="all", what="trade": float(np.mean([t[4] for t in rows[what, law, "four", T]["trades"][key]]))
    x = {f.split("_")[2]: {law: d[law][0] for law in laws} for f, d in gather("ground_lot_*.json")}
    verdict("Q2447", len(x) == 2 and max(v for r in x.values() for v in r.values()) < 1e-12, "it can hardly fail: what the strings move between even and odd, at the most:", x)
    x = both(lambda law: {net: round(min(rows["cost", law, net, .25]["two"]["all"]), 4) for net in ("four", "ports4")})
    verdict("Q2448", min(v for r in x.values() for v in r.values()) >= .9, "it decides: no ground, a quarter of a pair a string, all can be right: of the second sort", x)
    x = both(lambda law: {T: (round(mean(law, T), 3), round(over("cost", law, "four", T), 4)) for T in costs})
    verdict("Q2449", all(b >= .05 for r in x.values() for a, b in r.values() if -a >= .5), "it decides: no ground, four corners, by the cost of a string: two that trade, and what one left over costs the empty vacuum:", x)
    x = both(lambda law: {net: round(over("cost", law, net, .25), 4) for net in ("four", "ports4")})
    verdict("Q2450", all(r["four"] >= .15 and r["ports4"] >= .5 for r in x.values()), "a quarter of a pair a string, one left over costs", x)
    x = both(lambda law: round(mean(law, .25, "one over"), 3))
    verdict("Q2451", all(-.8 <= v <= -.2 for v in x.values()), "one left over, two that trade, the mean:", x)
    way = {(d["held"], d["law"], d["cost"]): d["rows"] for d in ways()}
    x = {f"{law} {T:g}": [round(r["next"] - r["level"], 3) for r in way["voxels", law, T]] for law in laws for T in (.25, .5) if ("voxels", law, T) in way}
    verdict("Q2452", len(x) == 4 and all(len(r) == 9 and min(r) >= .05 for r in x.values()), "it decides: with a ground, how far the next level is, in nine steps:", x)
    x = both(lambda law: [round(r["levels"]["one over"] - r["levels"]["all"], 6) for r in way["corners", law, .25]])
    verdict("Q2453", all(abs(r[0]) <= 1e-6 and abs(r[-1] - over("cost", law, "four", .25)) < 1e-5 for law, r in x.items()), "it can hardly fail: no ground, one left over lies higher, in nine steps:", x)
    print("   no ground, by the cost of a string: of the second sort, one left over costs, the same two for one left over; two that trade and one alone")
    for (what, law, net, T), r in sorted(rows.items()):
        some = "".join(f"; {np.mean([t[4] for t in r['trades'][key]]):.3f}, {np.mean([t[3] for t in r['trades'][key]]):.3f}" for key in ("all", "one over") if r["trades"])
        print(f"      {what} {net} {law} {T:g}: {min(r['two']['all']):.4f}; {over(what, law, net, T):.4f}; {min(r['two']['one over']):.4f}{some}")
    for f, d in gather("ground_weak_*.json"):
        print("   a weak tie to the voxels besides,", f.removesuffix(".json")[12:], ": share, how far the next level is, with one left over", [(r["share"], round(r["next"] - r["level"], 6), round(r["over"], 4)) for r in d])


def ways():
    """The runs in which the last corner comes in little by little."""
    for f, d in gather("ground_grow_*.json"):
        held, law, _, T = f.removesuffix(".json").split("_")[2:]
        yield dict(held=held, law=law, cost=float(T), rows=d)


def wind():
    """Does the vacuum's flicker wind a corner up by itself? (question 157k, Q2454 to Q2463, and what was added after)"""
    from collections import Counter

    import networkx as nx

    from co_wind import NETS, a_net, places

    many, one = {}, {}
    for f, r in gather("wind_*.json"):
        w = f.removesuffix(".json").split("_")[1:]
        if w[0] in ("curve", "lean"):
            continue
        if w[0] == "many":
            go = next((k for k in range(20, min(200, len(r["seen"]))) if abs(r["seen"][k] - r["seen"][k - 1]) <= 1e-6), min(200, len(r["seen"]) - 1))     # here the first turn is let go
            r["none"], r["up"] = r["seen"][go], max(0., float(np.diff(r["seen"][go:]).max()))
            many.setdefault((" ".join(w[4:]), float(w[2])), {})[w[1], int(w[3])] = r
        else:
            one.setdefault((int(w[3]), " ".join(w[5:])), {})[w[1], int(w[4])] = r

    def runs(words, wanted, price=3.):
        x = many.get((words, price), {})
        return x, len(x) >= wanted

    def judge(line, x, enough, ok, *words):
        verdict(line, all(ok(r) for r in x.values()) if enough else None, *words)

    off = lambda r: r["level"] - r["exact"]
    span = lambda x, f: f"{min(map(f, x.values())):.4f} to {max(map(f, x.values())):.4f}" if x else "no run"
    for line, words, text in (("Q2454", "each", "electrons and positrons with turns of their own"), ("Q2463", "", "one turn for each port")):
        x, enough = runs(words, 15)
        judge(line, x, enough, lambda r: off(r) <= .002 and r["square"] >= .95, f"it decides: {len(x)} runs, {text}: over the exact rule's level {span(x, off)}, corners at right angles {span(x, lambda r: r['square'])}, "
              f"seams at which the four crossings don't agree on a sign {span(x, lambda r: r['sign_apart'])}")
    x = one.get((-1, ""), {})
    judge("Q2455", x, len(x) >= 8, lambda r: min(abs(r["level"] - e) for e in r["exact"]) <= .002 and max(r["overlap"]) < .05,
          "it decides: one kind alone, how far from the nearest level of the exact rule, and the largest overlap:", {f"{n} {d}": (round(min(abs(r["level"] - e) for e in r["exact"]), 5), round(max(r["overlap"]), 4)) for (n, d), r in x.items()})
    x, enough = runs("each", 15)
    z, more = runs("each opposite", 6)
    judge("Q2456", {**x, **{("o", *k): r for k, r in z.items()}}, enough and more, lambda r: r["apart"] < .01 and (r["none"] - r["exact"] >= .3 or r in x.values()),
          f"electron's and positron's turn, one less their overlap, at the most {max([r['apart'] for r in [*x.values(), *z.values()]], default=0):.1e}; held near opposite thirds the level lies over the exact rule's by {span(z, lambda r: r['none'] - r['exact'])}, "
          f"at the end by {span(z, off)}")
    x, enough = runs("seams", 10)
    left = {k: np.array(r["hand"]) > .99 for k, r in x.items()}
    whole = {k: np.abs(r["hand"]) > .99 for k, r in x.items()}
    share = {k: float(left[k][whole[k]].mean()) for k in x}
    judge("Q2457", x, enough, lambda r: r["square"] >= .95 and .3 <= np.mean(np.array(r["hand"])[np.abs(r["hand"]) > .99] > 0) <= .7,
          f"turns about the seams only: corners at right angles {span(x, lambda r: r['square'])}, farthest from a third of a turn {span(x, lambda r: r['off_a_third'])} degrees, over the exact rule's level {span(x, off)}; left ones", {f"{n} {d}": round(v, 2) for (n, d), v in share.items()})

    def six(r):
        net, W = NETS[r["net"]](), np.array(r["W"])
        at, _ = places(net)
        return [float(np.mean(abs(w @ w.T)[np.triu_indices(len(w), 1)])) for w in (np.array([W[e, k] for e in range(len(W)) for k in (0, 1) if at[e, k, 0] == c]) for c in range(net.n))]
    x = one.get((1, ""), {})
    judge("Q2458", x, len(x) >= 4, lambda r: min(six(r)) > .8, "a plus for two unlike ends, one kind alone: the mean of the six overlaps at each corner", {f"{n} {d}": np.round(six(r), 3).tolist() for (n, d), r in x.items()},
          "; level from and to", {f"{n} {d}": (round(r["start"], 4), round(r["level"], 4)) for (n, d), r in x.items()})
    big = lambda r, new: max(r["overlap"][c] for c in range(r["corners"]) if (c in r["new"]) == new)
    x, enough = runs("new", 9)
    z, more = runs("new stiff0.2", 9)
    judge("Q2459", {**{("s", *k): r for k, r in x.items()}, **z}, enough and more, lambda r: off(r) <= .002 and big(r, True) < .05 if not r["cost"] else abs(big(r, True) - big(r, False)) <= .05,
          f"it decides: new corners in a wound-up vacuum: soft, over the exact rule's level {span(x, off)}, largest overlap at a new corner {span(x, lambda r: big(r, True))}; stiff by 0.2, the largest overlap at a new corner and at an old one",
          {f"{n} {d}": (round(big(r, True), 3), round(big(r, False), 3)) for (n, d), r in z.items()})
    low = {n: min(r["level"] for (m, _), r in z.items() if m == n) for n in {k[0] for k in z}}
    over = lambda x: {f"{n} {d}": round(r["level"] - low[n], 4) for (n, d), r in x.items() if n in low}
    x, enough = runs("stiff0.2", 6)
    verdict("Q2460", min(over(x).values()) >= .3 if enough and more else None, "stiff by 0.2, nearly no turn anywhere: stays over the wound-up vacuum by", over(x), "; mean of the largest overlaps", {f"{n} {d}": round(float(np.mean(r["overlap"])), 2) for (n, d), r in x.items()})
    x, enough = runs("seed stiff0.2", 6)
    verdict("Q2461", max(over(x).values()) <= .02 if enough and more else None, "the same with a seed: over the wound-up vacuum by", over(x), "; share of corners with every overlap under a half", {f"{n} {d}": round(float(np.mean(np.array(r["overlap"]) < .5)), 2) for (n, d), r in x.items()})
    x = one.get((-1, "stiff0.1"), {})
    judge("Q2462", x, len(x) >= 4, lambda r: max(r["overlap"]) < .3, "one kind alone, stiff by 0.1: the largest overlap at each corner", {f"{n} {d}": np.round(r["overlap"], 3).tolist() for (n, d), r in x.items()})
    x, _ = runs("", 15)
    print(f"   one turn for each port, soft: from {span(x, lambda r: r['none'])} with nearly no turn down by {span(x, lambda r: r['none'] - r['level'])} pairs, {min((r['none'] - r['level'] for r in x.values()), default=0) * JOULE:.0f} to "
          f"{max((r['none'] - r['level'] for r in x.values()), default=0) * JOULE:.0f} J a corner and kind; once turns are let go never up by more than {max((r['up'] for r in x.values()), default=0):.0e}")
    print("   all runs with very many kinds: price, net, draw: with nearly no turn, at the end (of it stiffness), exact rule; corners at right angles; mean overlap; corners with two ports that overlap by more than a half; rounds")
    for (words, price), x in sorted(many.items()):
        for (n, d), r in x.items():
            bad = [c for c, v in enumerate(r["overlap"]) if v > .5]
            some = f"; largest overlap at a new corner {big(r, True):.3f}, at an old one {big(r, False):.3f}; {len(set(bad) & set(r['new']))} of {len(r['new'])} new ones over a half" if r["new"] else ""
            print(f"      {words or 'soft'}, {price:g}, {n} {d}: {r['none']:.4f}, {r['level']:.4f} ({r['cost']:.4f}), {r['exact']:.4f}; {r['square']:.3f}; {np.mean(r['overlap']):.3f}; {len(bad)} of {r['corners']}; {r['rounds']}{some}")
    for (words, price), x in sorted(many.items()):
        for (n, d), r in x.items():
            if r.get("face_old"):
                dead, faced = sum(b < .1 for _, b in r["face_new"]), [a for a, _ in r["face_old"]]
                print(f"   {words}, {price:g}, {n} {d}: {len(faced)} ports of new corners face an old one, turned by {min(faced):.0f} to {max(faced):.0f} degrees, {sum(b < .1 for _, b in r['face_old'])} on a dead seam; {len(r['face_new'])} face a new one, {dead} on a dead seam")
            if words == "stiff0.2" and "turn" in r:
                y = abs(np.mean(r["y"], 1))
                G = nx.MultiGraph([tuple(map(int, s)) for s, v in zip(a_net(n)[0].seams, y) if v > .1])
                parts, turn = Counter(map(len, nx.connected_components(G))), np.array(r["turn"])[y > .1]
                print(f"   {words}, {price:g}, {n} {d}: corners that hang together over seams that are alive, how many: how often {dict(sorted(parts.items()))}, of {r['corners']}; ports on such seams that have turned by more than a degree: "
                      f"{(turn > 1).sum()} of {turn.size}, by {turn[turn > 1].min():.0f} to {turn.max():.0f} degrees")
    print("   one kind alone: sign for two unlike ends, stiffness, net, draw: at first, at the end, the lowest levels of the exact rule; next level; what is left of the search; rounds; up")
    for (own, words), x in sorted(one.items()):
        for (n, d), r in x.items():
            print(f"      {own:+d} {words or 'soft'} {n} {d}: {r['start']:.4f}, {r['level']:.5f}, {r['exact'][:4]}; {r['next']:.3f}; {r['left']:.0e}; {r['rounds']}; {r['up']:.0e}")
    for _, d in gather("wind_lean.json"):
        print("   one kind alone, ports4: two seams that join the same two corners lean by so many degrees, at the far end the same way (1) or the other (-1): level", {k: round(v, 5) for k, v in d.items()})
    x = {float(k): round(min(v), 4) for _, d in gather("wind_curve_foam2_3.0_*.json") + gather("wind_curve_foam2_3_*.json") for k, v in d.items()}
    print("   very many kinds, foam2, every port held at the same twist about its seam, degrees: level", dict(sorted(x.items())))


def five():
    """Q2464 to Q2470, question 157m."""
    gold = (1 + 5 ** .5) / 2
    sign = lambda f: "".join({"p": "+", "m": "-"}[c] for c in f)
    words = lambda way, other, plain: f"({way})" + (", positrons with the other sign" if other else "") + (", no quarter" if plain else "")
    # one wall that costs much
    rows = [r for _, d in gather("five_hand_*.json") for r in d]
    t = lambda r: 5 / 4 * (3 * gold * r["step"] + (gold ** 3 * r["step"] ** 3) * (-1 if r["plain"] else 1))
    says = lambda r: abs(t(r)) if r["mirror"] == 1 and (r["way"][0] == "-" or r["plain"]) else 0.
    off = {q: max(abs(max(map(abs, r["got"])) - says(r)) for r in rows if r["plain"] == q) for q in (False, True)}
    verdict("Q2464", False if rows else None, "a costly electron, one five-sided wall. With the quarter the formula stands, off by at most", f"{off[False]:.1e}.",
            "Without it I had said that all four ways win the same. They don't: the two ways with a plus between corners win 5/4 |3 gold t - gold^3 t^3|, off by", f"{off[True]:.1e};",
            {f"step {r['step']:g}": (round(max(r["got"]), 4), "for", round(5 / 4 * (3 * gold * r["step"] + gold ** 3 * r["step"] ** 3), 4)) for r in rows if r["plain"] and r["mirror"] == 1 and r["way"] == "+-+"})
    # one wall in full
    wall = collections.defaultdict(dict)
    for _, d in gather("five_wall_*.json"):
        for r in d:
            wall[r["sides"], r["price"], r["way"], r["mirror"], r["plain"]][r["sign"]] = r["brings"]
    best = {k: min(v.values()) for k, v in wall.items()}
    a, b = best.get((5, 3., "---", 1, False)), {k: v for k, v in best.items() if k[:2] == (5, 3.) and k[2][0] == "+" and not k[4]}
    verdict("Q2465", None if a is None or len(b) < 4 else .03 <= -a <= .10 and all(abs(v) < .01 for v in b.values()), f"one five-sided wall at price 3 brings the flip rule {a:.4f} pairs, {-a * JOULE:.0f} J, the ways with a plus", {f"{k[2]} {k[3]:+d}": round(v, 5) for k, v in b.items()})
    walls, ends = best, {}
    print("   what one flat, even wall brings by its number of sides, pairs, each at its best ring sign:")
    for x in (3., 6.):
        for way, m, q in (("---", 1, False), ("+-+", 1, False), ("+-+", -1, False), ("+-+", 1, True), ("+-+", -1, True), ("--+", 1, False), ("+--", 1, False), ("+--", -1, False)):
            print(f"      price {x:g}, {words(way, m < 0, q)}:", {n: round(best[n, x, way, m, q], 5) for n in (3, 4, 5, 6) if (n, x, way, m, q) in best})
    print("   the ring of six on the net of four ports, bent like a chair, two of them for each corner, price and positrons:", {f"{k[1]:g} {k[3]:+d}": round(v, 5) for k, v in best.items() if k[0] == "chair"})
    # the endless foam with five-sided walls only
    exact = {(r["price"], r["mirror"]): r for _, d in gather("five_exact_*.json") for r in d}
    lies = {}                                           # the closed wall as it lies on the closed space; the runs over pieces have it drawn flat, which does not go with their open pieces
    for _, d in gather("five_carried_*.json"):
        for r in d:
            k = r["way"], r["mirror"], r["plain"], f"{r['price']:g}"
            lies[k] = min(lies.get(k, np.inf), r["level"])
    level = {}
    for _, d in gather("five_pieces_*.json"):
        for r in d:
            level.setdefault((r["way"], r["mirror"], r["plain"]), {})[tuple(r["name"])] = r
    for (way, m, q), pieces in level.items():           # on open pieces the quarter does the same as turning the sign of a positron's step: tried on all with up to four seams
        twin = level.get((way, -m, False), {})
        if q and len(twin) == 36:
            most = max(abs(r["energy"][x][0] - twin[name]["energy"][x][0]) for name, r in pieces.items() if r["seams"] < r["corners"] for x in ("3", "6"))
            assert most < 1e-9
            pieces.update({name: r for name, r in twin.items() if name not in pieces})
    lead = {}
    for (way, m, q), pieces in sorted(level.items()):
        for x in ("3", "6"):
            brings, total = {}, collections.defaultdict(lambda: np.zeros(3))
            for name, r in sorted(pieces.items(), key=lambda p: p[1]["seams"]):
                own = np.array(r["energy"][x], float)
                if r["seams"] == r["corners"]:
                    own = np.array([lies.get(k, np.nan) for k in ((way, m, q, x), ("---", 1, False, x), ("---", -1, False, x))])
                for part, many in r["smaller"]:
                    own = own - many * brings.get(tuple(part), np.full(3, np.nan))
                brings[name] = own
                total[r["seams"] + (.5 if r["seams"] == r["corners"] else 0)] += r["many"] * own
            keys = sorted(total)
            run = np.cumsum([total[k] for k in keys], 0)
            if len(pieces) not in (13, 36):
                print(f"   {words(way, m < 0, q)}: only {len(pieces)} pieces are there")
                continue
            low = exact.get((float(x), 1), {}).get("five", np.nan)
            lead[way, m, q, float(x), int(keys[-1])] = run[-1, 0] - low
            tree = np.cumsum([total[k] for k in keys if k == int(k)], 0)
            a, b = tree[-2] - tree[-3], tree[-1] - tree[-2]                                  # open pieces run to their end like a series whose steps shrink by the same share
            end = tree[-1] - b * b / (b - a) + total[5.5]
            ends["five", way, m, q, float(x)] = end[0] - low
            print(f"      its end by the last three steps: {end[0]:.4f}, higher by {end[0] - low:.4f}, {(end[0] - low) * JOULE:.0f} J; the same for the flip rule {end[1]:.4f} for {low:.4f}; the closed walls bring {total[5.5][0]:.4f} and {total[5.5][1]:.4f}")
            print(f"   five-sided walls only, price {x}, {words(way, m < 0, q)}: up to 1, 2, ... seams, then with the closed wall {np.round(run[:, 0], 4).tolist()}; the flip rule exact {low:.4f}, from the same pieces {run[-1, 1]:.4f}; higher by {run[-1, 0] - low:.4f}, {(run[-1, 0] - low) * JOULE:.0f} J")
    best = lambda q, x: min((v, k) for k, v in lead.items() if k[2] == q and k[3] == x) if any(k[2] == q and k[3] == x for k in lead) else None
    full = [k for k in level if not k[2]]
    ok = None if len(full) < 6 or any(len(level.get(("+-+", m, False), {})) < 36 for m in (1, -1)) or None in (best(False, 3.), best(False, 6.)) else best(False, 3.)[0] >= .15 and best(False, 6.)[0] > 0
    verdict("Q2466", ok, "it decides: endless foam with five-sided walls only, the next one lies higher by", {x: (round(best(False, x)[0], 4), words(best(False, x)[1][0], best(False, x)[1][1] < 0, False)) for x in (3., 6.) if best(False, x)})
    verdict("Q2467", None if ok is None else best(False, 3.)[0] >= .210, "against 0.210 on Kelvin's foam")
    # one voxel closed on itself
    box = {(r["way"], r["mirror"]): d for _, d in gather("five_closed_*.json") for r in d[:1]}
    known = {(d[0]["way"], -1 if name.endswith("_other.json") else 1): [r["level"] for r in d] for name, d in gather("signs_ends_whole_*.json")}
    own = min((r["level"] for r in box.get(("---", 1), [])), default=None)
    twin = [min(abs(r["level"] - x) for x in known[k]) for k, d in box.items() if k in known for r in d]
    others = {words(w, m < 0, False): (round(min(v), 4), len(v)) for (w, m), v in sorted(known.items())}
    verdict("Q2468", None if own is None or not twin or len(others) < 6 else min(v[0] for v in others.values()) - own >= .05, "but it tests nothing new. This voxel closed on itself is the same small net as the smallest whole foam: flip rule", own and round(own, 4),
            "; eight levels of (+-+) worked again lie within", f"{max(twin, default=np.nan):.0e}", "of the stored ones of Q2413, which are", others)
    ok = None if len([k for k in level if k[2]]) < 4 or any(len(level.get(("+-+", m, True), {})) < 36 for m in (1, -1)) or None in (best(True, 3.), best(True, 6.)) else best(True, 3.)[0] > 0 and best(True, 6.)[0] > 0
    verdict("Q2469", ok, "it decides: no quarter, the same foam, higher by", {x: (round(best(True, x)[0], 4), words(best(True, x)[1][0], best(True, x)[1][1] < 0, True)) for x in (3., 6.) if best(True, x)})
    real, wins = {}, {}
    for _, d in gather("five_real_*.json"):
        for r in d:
            real.setdefault((r["way"], r["mirror"]), {})[tuple(r["name"])] = r
    for (way, m), pieces in sorted(real.items()):
        for x in ("3", "6") if len(pieces) == 131 else ():
            brings, total = {}, collections.defaultdict(lambda: np.zeros(3))
            for name, r in sorted(pieces.items(), key=lambda p: p[1]["seams"]):
                own = np.array(r["energy"][x], float)
                for part, many in r["smaller"]:
                    own = own - many * brings[tuple(part)]
                brings[name] = own
                total[r["seams"]] += r["many"] * own
            run, low = np.cumsum([total[k] for k in sorted(total)], 0), exact[float(x), 1]["weaire_phelan"][-1]
            a, b = total[3], total[4]
            end = run[-2] - b * b / (b - a) + total[5]
            wins[float(x), m], ends["real", way, m, False, float(x)] = run[-1, 0] - low, end[0] - low
            print(f"   Weaire and Phelan's foam, price {x}, {words(way, m < 0, False)}: up to 1, 2, 3, 4 seams, then with the closed five-sided walls {np.round(run[:, 0], 4).tolist()}; the flip rule exact {low:.4f}, from the same pieces {run[-1, 1]:.4f}; higher by {run[-1, 0] - low:.4f}, {(run[-1, 0] - low) * JOULE:.0f} J; its end by the last three steps {end[0]:.4f}, higher by {(end[0] - low) * JOULE:.0f} J")
    verdict("Q2470", None if len(wins) < 4 else min(wins[3., m] for m in (1, -1)) >= .15 and abs(exact[3., 1]["weaire_phelan"][-1] - exact[3., 1]["five"]) <= .02, "Weaire and Phelan's foam, price 3: higher by", {f"positrons {m:+d}": round(v, 4) for (x, m), v in wins.items() if x == 3.})
    wp = exact.get((3., 1))
    if wp:
        print("   the flip rule, exact: five-sided walls only, spins not carried straight, Weaire and Phelan's foam on three grids:", {k: (round(r["five"], 5), round(r["five_left"], 5), np.round(r["weaire_phelan"], 5).tolist()) for k, r in sorted(exact.items())})
    return dict(walls=walls, lead=lead, real=wins, ends=ends)            # for co_five_picture.py


def pair():
    """Section 9ME, question 157p: what would two alike ends at one corner have to cost before the vacuum picks exclusion?"""
    import co_pair
    from co_settle import pieces
    from co_signs import pieces_of_ports
    co_pair.PIECES = dict(kelvin=pieces(4), ports=pieces_of_ports(4))
    inf, need, run_on, by_box = np.inf, {}, {}, {}
    asked = [(3., 0., (12., 24.)), (3., 6., (24., 48.)), (6., 0., (36., 72.))]
    out = lambda values, digits=1: ", ".join(f"{v:.{digits}f}" for v in values)

    def end(sums):
        """Where a sum over pieces runs whose steps swing to and fro and shrink, from its last three."""
        x, y, z = sums[-3:]
        return z - (z - y) ** 2 / (z - 2 * y + x)

    def crossing_at(flip, share, x, c, costs):
        """Where two sets of levels, (price, closed, open) -> level, lie alike: sharing's win beyond all flip's is taken to run as one over a straight line, as by hand."""
        def win(o):
            return (share[x, c, inf] - share[x, c, o]) - (flip[x, c, inf] - flip[x, c, o])
        lead, a, b = share[x, c, inf] - flip[x, c, inf], win(costs[0]), win(costs[1])
        return costs[0] + (1 / lead - 1 / a) * (costs[1] - costs[0]) / (1 / b - 1 / a)

    # the box with every twist: (way, mirror, ring signs) -> (price, closed, open) -> level at one corner
    box = {}
    for net, grid, most in (("ports4", 4, 8), ("ports4", 4, 1), ("kelvin", 2, 1)):
        here = box[net, most] = collections.defaultdict(dict)
        for name, rows in gather(f"pairtwist_*{net}_*.json"):
            apart = re.fullmatch(rf"pairtwist_apart_{net}_(mm|pp|pm)_(-?1)_(\d+)_{grid}\.json", name)
            run = re.match(rf"pairtwist_{net}_({most}|0)_(mm|pp|pm)_(-?1)_(\d+)_{grid}_", name)
            if apart:
                here[apart[1], int(apart[2]), int(apart[3])][3., 0., inf] = sum(E * w for E, _, w in rows)
            elif run:
                here[run[2], int(run[3]), int(run[4])].update({(r["price"], r["closed"], inf if run[1] == "0" else r["open"]): r["level"] for r in rows})
    print("What an open pair has to cost, in pairs, before all flip lies as low as sharing. By hand 8 x + 3 C. The lower of the two sharing vacua counts, positrons alike or with the other sign, so the higher cost.")
    for x, c, costs in asked:
        for net, small in (("kelvin", "kelvin"), ("ports", "ports4")):
            got = {m: co_pair.rim(net, x, c, 1, m, costs, 4) for m in (1, -1)}
            if None not in got.values():
                need[x, c, net], run_on[x, c, net] = (max(g["level_at"][k] for g in got.values()) for k in (0, 2))
                print(f"   {net}, price {x:g}, closed {c:g}, by hand {8 * x + 3 * c:g}. Pieces of up to four seams, at most one open pair, positrons alike and with the other sign: as the lines were fixed",
                      out(g["level_at"][0] for g in got.values()), "; with each one's own lead", out(g["level_at"][1] for g in got.values()), "; run on to the end", out(g["level_at"][2] for g in got.values()))
                for m, g in got.items():
                    print(f"      positrons {m:+d}: sharing's win with 1, 2, 3, 4 seams at {costs[0]:g}: {out(g['wins'][0], 4)}; at {costs[1]:g}: {out(g['wins'][1], 4)}; the lead it has to make up {g['lead']:.4f}")
            for most in (8, 1):
                levels = box.get((small, most), {})
                for way in [k for k in levels if k[0] == "pp"]:
                    flip, share = levels.get(("mm", 1, 0), {}), levels[way]
                    if all((x, c, o) in y for y in (flip, share) for o in (inf,) + costs):
                        o = by_box[x, c, net, most, way] = crossing_at(flip, share, x, c, costs)
                        print(f"      box with every twist, at most {most} open; barred, {costs[0]:g}, {costs[1]:g}: all flip", out((flip[x, c, o] for o in (inf,) + costs), 4), f"; sharing {way[1]:+d}, ring signs {way[2]}",
                              out((share[x, c, o] for o in (inf,) + costs), 4), f"; level at {o:.1f}")
    print("Closed and open pairs at the electric push, 0.1: sums with 1, 2, 3, 4 seams, and where they run")
    sums = {}
    for net, x, most, (way, m) in itertools.product(("kelvin", "ports"), (3., 6.), (1, 2, 8), (("--", 1), ("++", 1), ("++", -1), ("+-", 1), ("+-", -1))):
        s = co_pair.endless(net, most, way, m, (x, .1, .1), 4)
        if len(s) > 2:
            sums[net, x, most, way, m] = s
            print(f"   {net}, price {x:g}, at most {most} open, {way} {m:+d}: {out(s, 4)}; runs to {end(s):.4f}")
    for (net, most), levels in box.items():
        for way, v in sorted(levels.items()):
            for x in (3., 6.):
                if (x, .1, .1) in v:
                    print(f"   box {net} with every twist, at most {most} open, price {x:g}, {way}: {v[x, .1, .1]:.4f}")
    print("A price that does not ask how the half units stand, closed and open alike, price 3: all flip less sharing, sums with 1, 2, 3, 4 seams; for Kelvin's foam the last one by the shorter way")
    blind = {}
    for net, m in itertools.product(("kelvin", "ports"), (1, -1)):
        for o in (24., 48., 96.):
            a, b = ((co_pair.short(1, way, mirror, (3., o, o)) if net == "kelvin" else co_pair.endless(net, 1, way, mirror, (3., o, o), 4)) for way, mirror in (("--", 1), ("++", m)))
            if len(a) == len(b) == 4:
                blind[net, m, o] = a[-1] - b[-1]
                print(f"   {net}, {o:g} pairs, positrons {m:+d}: {out(np.array(a) - np.array(b), 4)}")
        a, b = blind.get((net, m, 48.)), blind.get((net, m, 96.))
        if a and b:                                     # taken to run straight in one over the price
            print(f"      {net}, positrons {m:+d}:", f"level at {1 / (1 / 48 - a * (1 / 48 - 1 / 96) / (a - b)):.0f} pairs, {JOULE / (1 / 48 - a * (1 / 48 - 1 / 96) / (a - b)):.0f} J" if a > 0 > b else "no such price up to 96 pairs" if b > 0 else "level below 48 pairs")
    for way, m in (("--", 1), ("++", 1), ("++", -1)):
        off = [co_pair.short(1, way, m, case)[-1] - co_pair.endless("kelvin", 1, way, m, case, 4)[-1] for case in ((3., 0., inf), (3., 0., 12.), (3., 0., 24.), (3., 6., 24.), (6., 0., 36.)) if len(co_pair.endless("kelvin", 1, way, m, case, 4)) == 4]
        print(f"      the shorter way against all of Kelvin's pieces, {way} {m:+d}: off by {out(off, 5)}")
    for name, rows in gather("pairbox_*.json"):
        net, most, way, m, rings = re.match(r"pairbox_(\w+?)_(\d)_(mm|pp|pm)_(-?1)_0_(\d+)_", name).groups()
        print(f"   small net {net} closed on itself, at most {most} open, {way} {m}, ring signs {rings}:", ", ".join(f"C {r['closed']:g} O {r['open']:g}" + (f" strength {r['weight']:g}" if r["weight"] != 1 else "") + f": {r['level']:.4f}" for r in rows))
    for name, rows in gather("pair_hand_*.json"):
        for r in rows:
            print(f"   one corner, {r['arms']} seams, price {r['price']:g}, C {r['closed']:g}, O {r['open']:g}, above all flip for each two seams, times price cubed: " + ", ".join(f"{k} {v:+.4f} (hand {r['hand'][k]:+.4f})" for k, v in r["got"].items()))

    joule = lambda o: f"{o:.1f} pairs, {o * JOULE:.0f} J"
    low = {net: need.get((3., 0., net)) for net in ("kelvin", "ports")}
    ok = None if None in low.values() else min(low.values()) >= 12
    verdict("Q2471", ok, "it decides: price 3, no cost for a closed pair, an open one has to cost", {k: v and joule(v) for k, v in low.items()}, "; run on to the end", {n: joule(v) for (x, c, n), v in run_on.items() if (x, c) == (3., 0.)},
            "; the box with every twist", {f"{n}, at most {most} open, {way}": joule(v) for (x, c, n, most, way), v in by_box.items() if (x, c) == (3., 0.)})
    dear = {net: need.get((6., 0., net)) for net in ("kelvin", "ports")}
    verdict("Q2472", None if None in (*low.values(), *dear.values()) else all(18 <= v <= 60 for v in low.values()) and all(36 <= v <= 72 for v in dear.values()), "price 3:", {k: v and round(float(v), 1) for k, v in low.items()}, "price 6:", {k: v and round(float(v), 1) for k, v in dear.items()})
    push = {(net, x): min(sums[net, x, 8, "++", m][-1] for m in (1, -1)) - sums[net, x, 8, "--", 1][-1] for net in ("kelvin", "ports") for x in (3., 6.) if all((net, x, 8, w, m) in sums for w, m in (("--", 1), ("++", 1), ("++", -1)))}
    verdict("Q2473", None if len(push) < 4 else max(push.values()) < 0 and max(v for (n, x), v in push.items() if x == 3.) <= -.1, "it decides: at the electric push sharing lies lower than all flip by", {k: round(-v, 4) for k, v in push.items()})
    seed = {}
    for net, x, most in itertools.product(("kelvin", "ports"), (3., 6.), (1, 2, 8)):
        got = [sums.get((net, x, most, "+-", m)) for m in (1, -1)]
        flip = sums.get((net, x, most, "--", 1))
        rest = [s for s in got if s and flip and len(s) == len(flip)]
        if rest:
            seed[net, x, most, len(flip)] = min(s[-1] for s in rest) - flip[-1], min(end(s) for s in rest) - end(flip)
    print("   With the minus for two unlike put in by hand, how far all flip lies below no turn (net, price, open pairs at most, seams): last sum, run on:", {k: tuple(np.round(v, 4)) for k, v in seed.items()})
    both = {(net, x): [v[0] for (n, y, most, size), v in seed.items() if (n, y) == (net, x) and (most, size) in ((1, 4), (8, 3))] for net in ("kelvin", "ports") for x in (3., 6.)}
    verdict("Q2474", None if min(map(len, both.values())) < 2 or any(min(v) < 0 < max(v) for v in both.values()) else all(min(v) > 0 for v in both.values()),
            "it decides: with this minus and the electric push all flip lies lower by (four seams with one open pair at a time, then three seams with any number; undecided where the two don't agree)", {k: np.round(v, 4).tolist() for k, v in both.items()})
    rim6 = {net: need.get((3., 6., net)) for net in ("kelvin", "ports")}
    verdict("Q2475", None if None in rim6.values() else all(24 <= v <= 80 for v in rim6.values()), "price 3, a closed pair at 6:", {k: v and round(float(v), 1) for k, v in rim6.items()})
    e = {(name.split("_")[4], name.split("_")[5]): dict(zip([c[2] for c in d["cases"]], d["more"])) | {"vacuum": dict(zip([c[2] for c in d["cases"]], d["vacuum"]))} for name, d in gather("pair_electron_ports4_*.json")}
    cost = {k: {o: v[o] - v["vacuum"][o] for o in v if o != "vacuum"} for k, v in e.items()}
    own = cost.get(("mm", "1"), {})
    verdict("Q2476", None if not own else 0 <= own[inf] - own[26.] <= .1, "one electron more costs, by what an open pair costs:", {k: {f"{o:g}": round(v, 4) for o, v in c.items()} for k, c in cost.items()}, "all flip saves", own and f"{own[inf] - own[26.]:.4f} pairs, {(own[inf] - own[26.]) * JOULE:.0f} J")
    print(f"   One pair is {JOULE:.0f} J; two like charges a tenth of a seam apart push with 1/137/0.75 x 10 = {10 / 137.036 / .75:.4f} pairs, {10 / 137.036 / .75 * JOULE:.0f} J")


def uneven():
    """Section 9MF, question 157q: the flip rule at uneven corners, whose seams pull by their triangles. Q2477 to Q2486."""
    from co_uneven import RIVALS, free, signs, skewed, tidy
    words = lambda way, m: f"({way}), positrons {'alike' if m > 0 else 'other'}"
    rows = [r for _, d in gather("uneven_hand.json") for r in d]
    verdict("Q2477", None if len(rows) < 12 else max(abs(a - b) for r in rows for a, b in r["off"].values()) < 1e-9, "the table by hand, twelve sets of pulls, steps and directions drawn by lot, seven ways each: off by at most",
            f"{max((abs(a - b) for r in rows for a, b in r['off'].values()), default=np.nan):.0e}")
    big = {(r["kind"], r["tie"]): r for _, d in gather("uneven_corners_*.json") for r in d}
    ok = lambda k, r: (r["A"] == 0 and r["B"] == 0) if k[1] == "area" else (.15 <= r["A"] <= .6 and .01 <= r["B"] <= .2)
    verdict("Q2478", all(ok(k, r) for k, r in big.items()) if len(big) == 4 else None, "corners that break (A) and (B), in 100:", {f"{k[0]}, tie by {k[1]}": (round(100 * r["A"], 2), round(100 * r["B"], 2)) for k, r in big.items()})
    for k, r in big.items():
        print(f"   {k[0]}, tie by {k[1]}, {r['corners']} corners: pulls {np.round(r['pulls'], 2).tolist()}, steps {np.round(r['steps'], 2).tolist()}, prices {np.round(r['prices'], 2).tolist()} (5, 50, 95 of 100 lie below); a corner's shortest seam {r['short']:.3f}, "
              f"where (A) fails {r['short_A'] or np.nan:.3f}, where (B) fails {r['short_B'] or np.nan:.3f}, mean of all seams {r['mean']:.3f} of a voxel's side")
    # the flip rule by itself
    sign = {(d["kind"], d["seed"], d["tie"]): d for _, d in gather("uneven_signs_*.json")}
    full = len(sign) == 8
    verdict("Q2479", min(min(d["ring"]) for d in sign.values()) > 0 if full else None, "one seam's ring sign over raises the level by at least so many pairs in all:", {" ".join(map(str, k)): round(min(d["ring"]) * d["corners"], 4) for k, d in sign.items()})
    low = {k: [e for e, x in enumerate(d["other"]) if x < -1e-9] for k, d in sign.items()}
    share = {k: len(low[k]) / len(d["other"]) for k, d in sign.items()}
    short = {tie: [np.array(d["length"])[low[k]] < np.mean(d["length"]) for k, d in sign.items() if k[2] == tie] for tie in ("area", "length")}
    verdict("Q2480", all(share[k] == 0 if k[2] == "area" else .05 <= share[k] <= .4 for k in sign) and np.concatenate(short["length"]).mean() >= .9 if full else None, "a positron's sign over at one seam lowers the level at so many seams:",
            {" ".join(map(str, k)): f"{len(low[k])} of {len(d['other'])}, by up to {max(0., -min(d['other'])) * d['corners']:.3f} pairs" for k, d in sign.items()}, "shorter than the mean:", {tie: f"{int(sum(x.sum() for x in v))} of {sum(map(len, v))}" for tie, v in short.items() if v})
    for k, d in sign.items():
        print(f"   {k}: flip rule {d['level']:.5f}; positrons other at all seams {d['all_other'] - d['level']:+.4f} a corner; only where it gains, {len(d['turned'])} seams, {d['best'] - d['level']:+.5f} a corner, {(d['level'] - d['best']) * JOULE:.1f} J, and one more end then costs {d['least_best']:.4f} pairs (before {d['least']:.0e})")
    # against the rivals, by pieces: uneven_sums.json has the many parts put together (co_uneven.py pack)
    lead, more = {}, {}
    for d in [d for _, rows in gather("uneven_sums.json") for d in rows]:
        run = np.cumsum(d["by"], 0)
        x = run[:, 1:] - run[:, :1]
        text = {words(*r): (np.round(x[:, q], 4).tolist(), round(float(x[-2:, q].mean()), 4)) for q, r in enumerate(d["rivals"])}
        if d["what"] == "rivals":
            lead[d["times"], d["kind"], d["seed"], d["tie"]] = x
            print(f"   price {d['times']:g} times light's, {d['kind']} {d['seed']}, tie by {d['tie']}, {d['corners']} corners, {d['pieces']} pieces: flip rule exact {d['exact']:.4f}, by pieces {np.round(run[:, 0], 4).tolist()}; higher by, with up to 1, 2, 3 seams, and half-way:", text)
        else:
            more[d["draw"], d["tie"], tuple(d["rivals"][0])] = x[:, 0]
            print(f"   endless net of skewed voxel {d['draw']}, tie by {d['tie']}, up to four seams (after the lines): flip rule {np.round(run[:, 0], 4).tolist()}, higher by, and the mean of the last two:", text)
    light, dear = ({k[1:]: float(x[1:].mean(0).min()) for k, x in lead.items() if k[0] == t} for t in (1., 2.))
    verdict("Q2481", min(light.values()) >= .05 if len(light) == 8 else None, "it decides: light electron, half-way sums, the closest of the four rivals lies higher by", {" ".join(map(str, k)): f"{v:.4f}, {v * JOULE:.0f} J" for k, v in light.items()})
    last = {k[1:]: float(x[2].min()) for k, x in lead.items() if k[0] == 2.}
    verdict("Q2482", min(last.values()) >= .01 if len(last) == 8 else None, "dear electron, up to three seams, the closest rival lies higher by", {" ".join(map(str, k)): f"{v:.4f}" for k, v in last.items()})
    # the same corner by corner, by the shortest seam that a corner has (after the lines)
    edge, light_ones = [0, .02, .05, .1, .2, .3, 9], [d for _, rows in gather("uneven_sums.json") for d in rows if d["what"] == "rivals" and d["times"] == 1]
    for tie in ("area", "length"):
        rows = [d for d in light_ones if d["tie"] == tie]
        if rows:
            short = np.concatenate([d["short"] for d in rows])
            half = np.concatenate([(lambda x: (x[1:, 1:] - x[1:, :1]).mean(0))(np.cumsum(d["share"], 0)) for d in rows], 1)
            print(f"   tie by {tie}, price in the middle {[round(d['prices'][1], 1) for d in rows]}, least at any corner {half.min():.3f}; corners by their shortest seam, and half-way sums above the flip rule:")
            for a, b in zip(edge, edge[1:]):
                own = (short >= a) & (short < b)
                print(f"      {a:g} to {b:g}: {own.sum()} corners,", {words(*r): round(float(half[q, own].mean()), 3) for q, r in enumerate(RIVALS)})
    # a seam that is all but gone (after the lines)
    gone = {r["step"]: r["endless"] for _, rows in gather("uneven_gone_*.json") for r in rows}
    if gone:
        print("   one strong seam in the net of four ports without end, by its step: the flip rule, exact, with positrons the other way at that seam alone, lies higher by, a corner of the two:", {k: round(v / 2, 4) for k, v in sorted(gone.items())})
    for d in sorted((d for _, d in gather("uneven_swap_*.json")), key=lambda d: (d["step"], RIVALS.index((d["way"], d["mirror"])))):
        F, E, there = (np.array(d[k]) for k in ("flip", "rival", "flip_over_there"))
        print(f"   a step of {d['step']:g} on one seam, {words(d['way'], d['mirror'])}: with it and up to 0, 1, 2, 3 other seams above the flip rule {np.round(E - F, 3).tolist()}, half-way {(E - F)[2:].mean():.3f}; positrons the other way there "
              f"change the flip rule by {(there - F)[2:].mean():+.3f}")
    # one skewed voxel in full, every rival at all 128 sets of ring signs, as the flip rule
    best, mean, off = collections.defaultdict(dict), collections.defaultdict(dict), []
    for _, d in gather("uneven_box_*.json"):
        k, r = (d["draw"], d["tie"]), (d["way"], d["mirror"])
        net = skewed(k[0] if isinstance(k[0], int) else 0, k[1])[0]
        flip, over = ({tidy(net, s): free(net, np.array(s, float), *(np.array(d[x]) for x in ("step", "pair", "price")), np.r_[m, np.ones(len(d["step"]) - 1)])[0] for s in net.choices()} for m in (1., -1.))
        full = {signs(s): x["level"] for x in d["rows"] for s in x["sets"]}
        every = {signs(s): x for s, x in d.get("quick", {}).items()} or full                    # the quick look at all 128, or the full levels where they are there for all
        off += [every[s] - x for s, x in full.items() if "quick" in d]
        middle = lambda level, unit: min(np.mean([level[tidy(net, s)] for s in v]) for v in net.sorted(unit).values())     # walls as this side likes them best, mean over the eight ways to close the voxel on itself
        if len(every) == 128:
            best[k][r], mean[k][r] = min(full.values()) - min(flip.values()), float(middle(every, 1j if r[0][0] == "+" else 1) - middle(flip, 1))
        if len(best[k]) == 1:
            print(f"   {f'skewed voxel {k[0]}' if k[0] in (1, 2, 3) else f'even voxel, {k[0]}'}, tie by {k[1]}: flip rule at its best {min(flip.values()):.5f}, mean over the eight ways to close {middle(flip, 1):.5f}"
                  + (f"; with positrons the other way at the strong seam alone {d['there'] - min(flip.values()):+.4f}, {middle(over, 1) - middle(flip, 1):+.4f}" if "there" in d else ""))
    for k in best:
        print(f"   {k}: best against best", {words(*r): round(x, 4) for r, x in best[k].items()}, "mean against mean", {words(*r): round(x, 4) for r, x in mean[k].items()})
    print(f"   a quick look lies above the full level by {np.min(off or [np.nan]):.4f} to {np.max(off or [np.nan]):.4f}")
    ask = [(d, t) for d in (1, 2, 3) for t in ("area", "length")]
    verdict("Q2483", min(min(best[k].values()) for k in ask) > 0 if all(len(best[k]) >= 4 for k in ask) else None, "it decides: the lowest rival at any of all 128 sets of ring signs lies higher by", {f"{k[0]} {k[1]}": round(min(best[k].values()), 4) for k in ask if best[k]})
    for _, d in gather("uneven_rooms_*.json"):
        print(f"   {d['corners']} corners by the triangle: the triangles' areas cancel to {d['areas']:.0e}, the pulls miss by {d['miss']:.3f} of their sum in the middle, {d['miss_A']:.2f} where (A) breaks; own room over the smallest neighbor's "
              f"{d['room']:.1f}, {d['room_A']:.1f} where (A) breaks; angles between two seams of a corner, 1, 5, 50, 95, 99 of 100 lie below {np.round(d['angle']).tolist()}")
    for _, d in gather("uneven_creep_*.json"):
        print(f"   {d['kind']} {d['seed']}, tie by {d['tie']}, wave numbers {d['k']}: electron and positron cost {np.round(d['alike'], 4).tolist()} with positrons alike, {np.round(d['over'], 4).tolist()} with them over at {d['turned']} seams")
    # ports that can give way
    port = {(d["kind"], d["seed"], d["tie"], d["draw"]): d for _, d in gather("uneven_ports_*.json")}
    off = lambda d: (np.array(d["overlap"]) < .05).mean()
    verdict("Q2484", all(off(d) == 1 and d["level"] - d["exact"] < 1e-4 for d in port.values()) if len(port) >= 8 else None, "it decides: ports from nearly no turn, corners at right angles, and the level above the exact rule:",
            {" ".join(map(str, k)): f"{100 * off(d):.0f} in 100, {d['level'] - d['exact']:.1e}" for k, d in port.items()})
    third = {k: (min(d["third"]) - d["exact"]) * JOULE for k, d in port.items()}
    verdict("Q2485", all(5 <= v <= 120 for v in third.values()) if len(port) >= 8 else None, "held at a third about their own crooked seams, J a corner and kind higher:", {" ".join(map(str, k)): round(v, 1) for k, v in third.items()})
    gives = {k: d["start"] - d["level"] for k, d in port.items()}
    verdict("Q2486", all(.6 <= v <= 1.4 for v in gives.values()) if len(port) >= 8 else None, "energy: in 0. From nearly no turn to right angles the ports give off so many pairs a corner and kind:", {" ".join(map(str, k)): f"{v:.3f}, {v * JOULE:.0f} J" for k, v in gives.items()})
    return dict(big=big, sign=sign, lead=lead, more=more, best=best, mean=mean, port=port)


if __name__ == "__main__":
    if sys.argv[1:] == ["more"]:
        smallest(), settle(), angle(), room(), windings(), flip(), gate(), signs()
    elif sys.argv[1:] == ["click"]:
        click()
    elif sys.argv[1:] == ["twist"]:
        twist()
    elif sys.argv[1:] == ["ground"]:
        ground()
    elif sys.argv[1:] == ["wind"]:
        wind()
    elif sys.argv[1:] == ["five"]:
        five()
    elif sys.argv[1:] == ["pair"]:
        pair()
    elif sys.argv[1:] == ["uneven"]:
        uneven()
    else:
        rule(), few(draws()), vacuum(), third(), electron()
