"""The circuit of the ends' terminals: a ground, a tie, and what is left free (Q737), all circuits with one ground and one tie (Q738), and the W beside the Z when pairs of left ends fill the vacuum (Q739).
A terminal is a strand (1 to 4), a hand and a label. Its voltage is that of the strand and plus or minus half that of the hand's label; the four strands' voltages add to nought. Exact fractions, no strength of any push enters."""
import collections, itertools, json, math
from fractions import Fraction as F

TERMINALS = list(itertools.product(range(4), "LR", (1, -1))); SUM = [F(1)] * 4 + [F(0)] * 2                                   # the six numbers: four strands, left label, right label
def row(t): r = [F(0)] * 6; r[t[0]] += 1; r["LR".index(t[1]) + 4] += F(t[2], 2); return r
less = lambda a, b: [x - y for x, y in zip(a, b)]; dot = lambda a, b: sum(x * y for x, y in zip(a, b)); step = lambda a, b: [F(int(s == a) - int(s == b)) for s in range(6)]
MEASURED = collections.Counter({F(2, 3): 6, F(-1, 3): 6, F(0): 2, F(-1): 2}); name = lambda t: "strand %d, %s hand, label %s" % (t[0] + 1, {"L": "left", "R": "right"}[t[1]], "up" if t[2] > 0 else "down")


def free_of(bonds):
    """All voltages that the bonds leave free, as a list of independent ones (Gauss's elimination in exact fractions)."""
    rows, lead = [list(b) for b in bonds], []
    for col in range(6):
        k = next((i for i in range(len(lead), len(rows)) if rows[i][col] != 0), None)
        if k is None: continue
        n = len(lead); rows[n], rows[k] = rows[k], rows[n]; rows[n] = [x / rows[n][col] for x in rows[n]]; lead.append(col)
        for i in range(len(rows)):
            if i != n and rows[i][col] != 0: rows[i] = [x - rows[i][col] * y for x, y in zip(rows[i], rows[n])]
    out = []
    for c in (c for c in range(6) if c not in lead): v = [F(0)] * 6; v[c] = F(1); [v.__setitem__(l, -rows[i][c]) for i, l in enumerate(lead)]; out.append(v)
    return out


def left_free(bonds):
    """How many voltages the bonds leave free, which three strands are alike, and the voltages of the sixteen terminals in those that are common to the three."""
    A = [SUM] + bonds; free = len(free_of(A)); alike = [P for P in itertools.combinations(range(4), 3) if all(dot(b, step(P[0], q)) == 0 for b in A for q in P[1:])]
    if len(alike) != 1: return free, alike, None
    P = alike[0]; return free, alike, [[dot(row(t), c) for t in TERMINALS] for c in free_of(A + [step(P[0], P[1]), step(P[1], P[2])])]


def measured(v):
    """Are these the measured charges, up to one common factor?"""
    top = max(v, key=abs); return top != 0 and any(collections.Counter(x / (s * abs(top)) for x in v) == MEASURED for s in (1, -1))


if __name__ == "__main__":
    out = {}; G = (3, "R", 1); tie = less(row((3, "L", 1)), row((3, "R", 1)))
    # ---- Q737 ----
    free = lambda b: left_free(b)[0]; f, alike, c = left_free([row(G), tie]); v = [x / abs(max(c[0], key=abs)) for x in c[0]]; v = v if v[TERMINALS.index((3, "L", -1))] < 0 else [-x for x in v]
    unit = lambda z: [x / z[0] for x in z]; same_tie = all(unit(left_free([row(G), less(row((s, "L", m)), row((s, "R", m)))])[2][0]) == unit(v) for s in range(4) for m in (1, -1))
    more = {}
    for t in TERMINALS:
        if t == G: continue
        f2, a2, c2 = left_free([row(G), tie, row(t)]); more[name(t)] = "nothing changes" if f2 == 3 and c2 and measured(c2[0]) else "light is gone, the three phases stay alike" if len(a2) == 1 and not any(any(x != 0 for x in z) for z in c2) else "no three phases alike"
    out["Q737"] = {"free voltages without a bond": free([]), "with the ground": free([row(G)]), "with ground and tie": f, "between the phases": 2, "common": len(c), "terminals in the common voltage": {name(t): str(x) for t, x in zip(TERMINALS, v)}, "the same with the tie on any strand and label": bool(same_tie), "one more ground": more}
    # ---- Q738 ----
    tally = collections.Counter(); good = []; other = collections.Counter()
    for g, (a, b) in itertools.product(TERMINALS, itertools.combinations(TERMINALS, 2)):
        f, al, c = left_free([row(g), less(row(a), row(b))]); where = "one strand, both hands" if a[0] == b[0] and a[1] != b[1] else "one strand, one hand" if a[0] == b[0] else "two strands"
        if len(al) != 1 or f != 3 or len(c) != 1: tally["no three alike with one common voltage; tie on " + where] += 1; continue
        ok = measured(c[0]); tally[("measured charges" if ok else "three alike and one common voltage, other charges") + "; tie on " + where] += 1
        if ok: good.append((g, a, b))
        else: top = max(abs(x) for x in c[0]); other[str(sorted(collections.Counter(str(abs(x) / top) for x in c[0]).items()))] += 1
    out["Q738"] = {"circuits": 16 * 120, "as measured": len(good), "tie joins the two hands on one strand in all of them": all(a[0] == b[0] and a[1] != b[1] for _, a, b in good), "each ground occurs": sorted(collections.Counter(name(g) for g, _, _ in good).values()), "tally": dict(tally), "other charges (sizes)": dict(other)}
    # ---- Q739 ----
    beside = lambda T, m: (T * (T + 1) - m * m) / (2 * m * m); limit = {"%.1f GeV" % vt: 2 * vt ** 2 / (246.22 ** 2 + 2 * vt ** 2) for vt in (2.5, 4.6)}                       # W's weight squared over the Z's times cos^2, in units of what a tie gives
    out["Q739"] = {"tie: W's weight squared beside the Z's": beside(.5, .5), "like pairs of left ends": beside(1, 1), "weight itself": math.sqrt(beside(1, 1)), "at most this part of the W's weight squared, for the published limits on such pairs": limit}
    json.dump(out, open("circuit.json", "w"), indent=1); print(json.dumps(out, indent=1))
