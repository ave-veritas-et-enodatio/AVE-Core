"""Fills the mark and section 15 of the result note on the two wound forms from the saved numbers in out/, and stops if a verdict does not follow
from them. Used by wo_mknote.py."""
import json, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SHARE = 2.9e-6


def sci(x, n=1):
    a, b = (("%." + str(n) + "e") % x).split("e")
    return "$%s\\times10^{%d}$" % (a, int(b))


def share(x):
    return "3 in a million" if x < 1e-5 else "%s per cent" % ("%.2g" % (100 * x))


def added(root, clock, first, commit, trial):
    rest, one, short, touch, row, words = [json.load(open(os.path.join(HERE, "out", "box_%s.json" % n))) for n in ("rest", "one", "short", "touch", "row", "words")]
    V, R = {}, {}
    miss = rest["Q908: largest miss in 1,000 sets"]
    assert max(miss.values()) < 1e-6
    V["Q908"] = "**Holds.** The largest misses are %s hop, %s and %s." % (sci(miss["levels"], 0), sci(miss["speed"], 0), sci(miss["place"], 0))
    a, b = [rest["Q909: share of draws under a limit"][k] for k in ("with a hand", "without")]
    assert all(400 < x["one in, under 1e-3 hop"] < 3000 and 7 < x["times fewer"] < 13 for x in (a, b))
    V["Q909"] = "**Holds.** One in {:,.0f} with a hand and one in {:,.0f} without, and {:.1f} and {:.1f} times fewer.".format(a["one in, under 1e-3 hop"], b["one in, under 1e-3 hop"], a["times fewer"], b["times fewer"])
    for x in one.values():
        if isinstance(x, dict):
            assert max(x["levels at rest"][:4]) < 1e-14 < .9 < x["levels at rest"][4] and x["zone"]["wave numbers"] == 511 and x["zone"]["lowest level"] > .3
            assert min(x["halves"]["left"]["voxel's share"]) > .999 and max(x["halves"]["right"]["voxel's share"]) < .001
            assert all(abs(p - q) < 1e-9 for p, q in zip(x["halves"]["left"]["speeds"], x["halves"]["right"]["speeds"]))
    lows = [x["zone"]["lowest level"] for x in one.values() if isinstance(x, dict)]
    V["Q910"] = "**Holds.** The lowest is %.2f hop with the part in motion and %.2f without it, and each half sits on its side to the last digit." % tuple(lows)
    hands = short["speed times spin along the way, for each of the two"]
    assert all(abs(x) < 1e-12 for v in short["levels at rest"].values() for x in v) and max(hands["neighbors in step"]) < -1 and min(hands["neighbors against each other"]) > 1
    line = short["on a line of other wave numbers"]
    assert line["points"] >= 20 and line["largest of their lowest levels"] < 1e-12
    V["Q911"] = "**Holds,** for stores of 2, 4 and 6. On the line I tried, %d wave numbers all have a level at nought." % line["points"]
    assert touch["voxel to gap, spin alone"] == {"plain a": 1.0} and list(touch["voxel to gap, spin turned"]) == ["a hand of the boundary's own"] and list(touch["sheet to sheet on one side, spin turned"]) == ["preference g"]
    q = row["Q912: what may be off"]
    want = dict(zip("123456", zip((3e-6, .0017, .014, .041, .078, .12), (.0017, .041, .12, .20, .28, .35))))
    worst = max(max(x / y, y / x) for n in want for x, y in zip((q[n]["wrong-hand share"], q[n]["miss of the balance"]), want[n]))
    assert worst < 1.5
    V["Q912"] = "**Holds,** to %.0f per cent." % (100 * (worst - 1))
    six = words["6"]
    assert 1e-6 < six["weight"] < 2.5e-6 and abs(six["the full net at rest"][0] / six["weight"] - 1) < 1e-6 and words["six waves a port, zone"]["lowest level"] > .5 and words["six waves a port, zone"]["wave numbers"] == 511
    V["Q913"] = "**Holds.** The weight is %s hop, and the lowest other level %.2f." % (sci(six["weight"]), words["six waves a port, zone"]["lowest level"])
    r = row["Q914: random settings"]
    lone = r["1, set as in Q910 and off by as much"]
    assert r["6"]["under 1e-4 hop"] >= .9 and lone["under 1e-4 hop"] < .005
    V["Q914"] = "**Holds:** %.1f per cent with six waves a port, and %.1f with one." % (100 * r["6"]["under 1e-4 hop"], 100 * lone["under 1e-4 hop"])
    left = words["six waves a port, halves"]["left"]
    assert min(left["voxel's share"]) > .9999
    bare = words["six waves a port, not wound: levels at rest"][0]
    R.update(HANDED="{:,.0f}".format(round(a["one in, under 1e-3 hop"], -1)), PLAIN="{:,.0f}".format(round(b["one in, under 1e-3 hop"], -1)), ONELOW="%.2f" % (int(100 * min(lows)) / 100),
             TABLE="\n".join("| %s | %s | %s | %s |" % (n, share(q[n]["wrong-hand share"]), "only the step across is left, no turn" if n == "1" else "%.2g°" % q[n]["missing from a quarter turn, degrees"], "%.2g" % q[n]["miss of the balance"]) for n in "123456"),
             SIX=sci(six["weight"]), SIXNEXT="%.2f" % six["the full net at rest"][4], SIXLOW="%.2f" % (int(100 * words["six waves a port, zone"]["lowest level"]) / 100),
             RANDOM="%.1f" % (100 * r["6"]["under 1e-4 hop"]), MIDDLE=sci(r["6"]["middle one"]), RANDOMONE="%.1f" % (100 * lone["under 1e-4 hop"]), BARE="%.2f" % bare, BARETIMES="{:,.0f}".format(round(bare / (.51100e-3 / 174.1), -3)))
    ratio, across, hop = .1 / .9, .51100e-3 / 174.1, 1.97327e-16 / 5.5e-31      # wrong hand over right hand; the electron over the coat; one hop in GeV
    loss = lambda x: -math.log(x)
    waves = lambda x, step=ratio: loss(x) / loss(step)
    assert [round(waves(across, 1 / x)) for x in (9, 24, 3)] == [6, 4, 12]
    R.update(TRIAL=trial, NEPERS="%.1f" % loss(across), DECIBELS="%.0f" % (20 * math.log10(1 / across)), FULLNEPERS="%.0f" % loss(.51100e-3 / hop), FULLWAVES="%.0f" % waves(.51100e-3 / hop),
             LONEWAVES="%.0f" % waves(.51100e-3 * 174.1 / hop ** 2))
    lines = []
    for text in open(os.path.join(root, first), encoding="utf-8").read().split("\n"):
        m = re.match(r'^- (Q\d+): "(.*)"\s*$', text)
        if m:
            lines.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
    assert len(lines) == 7 and all("**Holds" in x for x in lines)
    R.update(CLOCK=clock, FIRST=first, COMMIT=commit, FROZEN="\n".join(lines))
    text = open(os.path.join(HERE, "bx_added_template.txt"), encoding="utf-8").read()
    for k, x in R.items():
        assert "@%s@" % k in text, k
        text = text.replace("@%s@" % k, x)
    assert not re.search(r"@[A-Z0-9]+@", text) and "—" not in text and "→" not in text
    mark, body = text.split("\n=====\n")
    return mark, body.rstrip("\n")
