"""Does the scorecard still stand once the rules list is cleaned up?

Use (Python 3, no other packages): python3 -I check_cleanup.py

This is the record of the cleanup. The rules tracker took it over at 20:31 Pacific on December 27, 2026, and the map in
../dependency-map has followed the tracker since. So this script starts from the map of the old tracker, with its 45
rules put in (old-tracker/), makes the changes in sort.tsv, new_lines.tsv and assumptions.tsv, and asks:
  1. Do the numbers add up?
  2. Does every row of the scorecard stand without the lines that aren't in use yet?
  3. Does every row stand on lines alone? What has no line is taken away for that.
  4. Is each line that stays really needed? Taken off alone, a row or the ledger has to fall.
  5. Can a line that stays be had from the others? Only the ways that somebody has listed are tried.
  6. Which pairs that can't both hold stand between two lines that both stay? That's a report and no test.
  7. What do the lines that aren't in use yet carry?

What it can't see: whether a rule is true, and whether the lines that stay go together (that's why part 6 is there).
Two tests can't fail by themselves: the ledger leans on its own line only, and the row on families on its own two.
"""
import csv, importlib.util, os, sys
from collections import Counter

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("what_falls", os.path.join(HERE, "..", "dependency-map", "what_falls.py"))
wf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wf)
wf.HERE = os.path.join(HERE, "old-tracker")
wf.TODAY = {x["id"]: x for x in wf.table("leans_on.tsv")}


def table(name):
    with open(os.path.join(HERE, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


SORT, NEW, LOOSE = table("sort.tsv"), table("new_lines.tsv"), table("assumptions.tsv")
STAY, HALF, OUT, TWICE, WAIT, TEXT = "Put in", "Form out, number in", "Comes out", "Said twice", "Not in use yet", "To the text"
NUMBERS = {"n:alpha": "1/137", "n:dark": "Dark energy's level", "n:footprint": "What a footprint costs a corner"}
KNOWN = [n["id"] for n in NEW if n["for"] == "known"]
OURS = [n["id"] for n in NEW if n["for"] != "known"]
STAYS = [s["id"] for s in SORT if s["proposed"] == STAY]
# Lines that take in another one: said twice, or an assumption that goes into a line.
INTO = {s["id"]: s["into"] for s in SORT + LOOSE if s["into"]}
# Today's line on square walls says two things. How thick a wall is keeps the line. Square walls are noted under it,
# because a law that favors no direction gives an even pace, too.
SQUARE = {"id": "u:square", "kind": "unlisted", "name": "Every wall stands square on the way between its two voxels",
          "leans_on": "", "said_by": "", "note": "Noted under the line on how thick a wall is"}
SPLIT = {".10571|u:nodir": "u:square|u:nodir", ".10571|u:gapwhole": ".10571"}


def cleaned(known=True):
    """The map after the cleanup. With known=False the five lines of known physics stay without a line."""
    m = {k: dict(x) for k, x in wf.TODAY.items()}
    m["u:square"] = dict(SQUARE)
    for k, name in NUMBERS.items():
        m[k] = {"id": k, "kind": "number", "name": name, "leans_on": "", "said_by": "parameter list", "note": ""}
    for s in SORT:
        assert m[s["id"]]["kind"] == "in", s["id"]
        if s["proposed"] in (HALF, OUT):
            m[s["id"]].update(kind="half" if s["proposed"] == HALF else "out", leans_on=s["leans_on"])
        elif s["proposed"] in (WAIT, TEXT):
            m[s["id"]]["kind"] = "case"
        elif s["proposed"] == STAY:
            m[s["id"]]["name"] = s["short name"]
        else:
            assert s["proposed"] == TWICE, s
    for n in NEW:
        if known or n["id"] in OURS:
            m[n["id"]].update(kind="in", name=n["rule"])
    for k in INTO:
        del m[k]
    for x in m.values():
        assert not {t for t in x["leans_on"].split() if ".10571" in t} - set(SPLIT), x["id"]
        x["leans_on"] = " ".join(dict.fromkeys("|".join(dict.fromkeys(INTO.get(a, a) for a in SPLIT.get(t, t).split("|")))
                                               for t in x["leans_on"].split()))
    # Line 1 of the spec, the ledger. It isn't a row of the scorecard, but the vacuum has to do it.
    m["s01"] = {"id": "s01", "kind": "row", "name": "The ledger, line 1 of the spec", "leans_on": ".10255", "said_by": "spec", "note": ""}
    return m


def use(m):
    """Point the functions of what_falls.py at this map."""
    wf.MAP = m
    wf.NEEDS = {k: [t.split("|") for t in x["leans_on"].split()] for k, x in m.items()}
    wf.RESULTS = [k for k, x in m.items() if x["kind"] in ("out", "half")]
    wf.ROWS = [k for k, x in m.items() if x["kind"] == "row"]
    wf.check_table()


def on_lines_alone():
    """Rows that fall once everything without a line is taken away, with what each one misses."""
    loose = [k for k, x in wf.MAP.items() if x["kind"] == "unlisted"]
    lost = wf.falls(loose)
    return {r: [k for k in loose if k in wf.rests(r) and r in wf.falls([k])] for r in wf.ROWS if r in lost}


def ok(good, text):
    print(("  yes  " if good else "  NO   ") + text)
    return good


def names(ids):
    return "; ".join(wf.MAP[k]["name"] for k in ids) or "nothing"


if __name__ == "__main__":
    before = Counter(x["kind"] for x in wf.TODAY.values())
    old_in = {k for k, x in wf.TODAY.items() if x["kind"] == "in"}
    no_line = {k for k, x in wf.TODAY.items() if x["kind"] == "unlisted"}
    waiting = [s["id"] for s in SORT if s["proposed"] == WAIT]
    gone = waiting + [s["id"] for s in SORT if s["proposed"] == TEXT]
    good = [True]

    print("1. THE COUNT")
    n = Counter(s["proposed"] for s in SORT)
    print("  the 45:", ", ".join(f"{v} {k.lower()}" for k, v in n.items()))
    good.append(ok({s["id"] for s in SORT} == old_in and sum(n.values()) == 45, "each of the 45 is sorted once"))
    sorted_too = [x["id"] for x in NEW + LOOSE]
    good.append(ok(set(sorted_too) == no_line and len(sorted_too) == len(no_line), f"so is each of the {len(no_line)} things that are in use without a line"))
    put_in = STAYS + OURS + KNOWN
    half, out = before["half"] + n[HALF], before["out"] + n[OUT]
    lines = len(put_in) + half + out + n[WAIT]
    print(f"  put in {len(old_in)} -> {len(put_in)}: {n[STAY]} old ones, {len(OURS)} that were in use without a line, {len(KNOWN)} of known physics")
    print(f"  the old list with the same nine gaps filled: {len(old_in) + len(NEW)} -> {len(put_in)}")
    print(f"  form out and number in {before['half']} -> {half}, come out {before['out']} -> {out}, not in use yet {n[WAIT]}. In all 151 -> {lines} lines")
    group = Counter([s["for"] for s in SORT if s["proposed"] == STAY] + [x["for"] for x in NEW])
    software = group["any"] + group["known"]
    print(f"  any vacuum needs {software} of the {len(put_in)}, and only voxels need {len(put_in) - software}:", dict(group))

    use(cleaned(known=False))
    print(f"\n  Without the five lines of known physics it would be {len(put_in) - len(KNOWN)}. Rows that then rest on something without a line:")
    for r, k in on_lines_alone().items():
        print(f"    {r} {wf.MAP[r]['name']}: {names(k)}")
    use(cleaned())

    print("\n2. DOES EVERY ROW STAND WITHOUT THE LINES THAT AREN'T IN USE YET?")
    lost = wf.falls(gone)
    good.append(ok(not lost & set(wf.ROWS), f"all {len(wf.ROWS) - 1} rows and the ledger"))
    good.append(ok(not any(wf.rests(r) & set(gone) for r in wf.ROWS), "and none of them names such a line anywhere in its chain"))

    print("\n3. DOES EVERY ROW STAND ON LINES ALONE?")
    short = on_lines_alone()
    good.append(ok(not short, f"all {len(wf.ROWS) - 1} rows and the ledger" + "".join(f"; {r} misses {names(k)}" for r, k in short.items())))
    beside = {k for r in wf.ROWS for k in wf.rests(r) if wf.MAP[k]["kind"] == "unlisted"}
    print("  without a line, but only as one of two ways:", names(sorted(beside)))

    print("\n4. IS EACH LINE THAT STAYS NEEDED?")
    idle = []
    for k in put_in:
        rows = sorted(set(wf.ROWS) & wf.falls([k]))
        if not rows:
            idle.append(k)
        print(f"  {wf.MAP[k]['name'][:78]:78s} {' '.join(rows) or 'NO ROW FALLS'}")
    good.append(ok(not idle, f"each of the {len(put_in)} makes a row or the ledger fall" + (f", but not {names(idle)}" if idle else "")))

    print("\n5. CAN ONE OF THEM BE HAD FROM THE OTHERS? (only the ways that somebody has listed)")
    tried, found, maybe = 0, 0, []
    for x in wf.table("would_bring.tsv"):
        if x["put_in"] not in put_in:
            continue
        if x["note"].startswith(("Not worked", "Computed, not proven")):
            maybe.append(x)
            continue
        tried += 1
        by = [INTO.get(k, k) for k in x["brought_by"].split()]
        have = wf.grounded([x["put_in"]] + gone)
        miss = [k for k in by if k not in have]
        takes = sorted({j for k in by for j in wf.rests(k) | {k} if wf.MAP[j]["kind"] in ("unlisted", "number", "case") and j != "u:square"})
        part = x["note"].startswith("Only half")
        free = not miss and not takes and not part
        found += free
        print(f"  {wf.MAP[x['put_in']]['name'][:60]} | by {names(by)[:110]}: "
              + ("YES" if free else "only half of it" if part else "no, that needs this line or one that isn't in use" if miss
                 else "no, that takes " + names(takes)[:120]))
    good.append(ok(not found, f"none of these {tried} ways gives one back"))
    print(f"  {len(maybe)} more ways that nobody has worked or proven:")
    for x in maybe:
        print(f"    {wf.MAP[x['put_in']]['name'][:78]} | {x['note']}")

    print("\n6. PAIRS THAT CAN'T BOTH HOLD")
    pairs = wf.table("clashes.tsv")
    both = [x for x in pairs if {INTO.get(x["a"], x["a"]), INTO.get(x["b"], x["b"])} <= set(put_in)]
    off = [x for x in pairs if {x["a"], x["b"]} & set(waiting)]
    print(f"  of {len(pairs)} pairs {len(both)} stand between two lines that both stay:")
    for x in both:
        print(f"    {names([INTO.get(x['a'], x['a'])])[:90]} | {names([INTO.get(x['b'], x['b'])])[:90]}\n        {x['why']}. {x['open']}")
    print(f"  {len(off)} leave with a line that isn't in use yet, and {len(pairs) - len(both) - len(off)} have a result or an open question on one side")

    print("\n7. WHAT THE LINES THAT AREN'T IN USE YET CARRY")
    for k in waiting:
        print(f"  {wf.MAP[k]['name']}: {names(sorted(j for j in wf.falls([k]) if j in wf.RESULTS))}")
    fall = Counter(wf.MAP[k]["kind"] for k in lost if k in wf.RESULTS)
    print(f"  without any of them {fall['out']} of the {out} that come out fall, and {fall['half']} of the {half} half and half")

    print("\n" + ("ALL TESTS PASS" if all(good) else "SOMETHING FAILS"))
