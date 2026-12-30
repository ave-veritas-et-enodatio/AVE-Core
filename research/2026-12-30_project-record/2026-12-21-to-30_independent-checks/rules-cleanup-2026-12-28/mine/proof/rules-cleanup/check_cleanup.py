"""Does the scorecard still stand once the rules list is cleaned up?

Use (Python 3, no other packages):
  python3 -I check_cleanup.py            test the proposal in sort.tsv and new_lines.tsv
  python3 -I check_cleanup.py --write x  also write the cleaned map as a table, x/leans_on.tsv

It takes the map of today's tracker (../dependency-map), makes the changes that sort.tsv proposes, gives the
new lines their place, and asks:
  1. Do the numbers add up?
  2. Does every row of the scorecard stand without the lines that aren't in use yet?
  3. Does a row still rest on something that has no line?
  4. Is each line that stays really needed? Taken off alone, a row or the ledger has to fall.
  5. Can a line that stays be had from the others, by a result we have?
  6. What do the lines that aren't in use yet carry?
"""
import argparse, csv, importlib.util, os, sys
from collections import Counter

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("what_falls", os.path.join(HERE, "..", "dependency-map", "what_falls.py"))
wf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wf)


def table(name):
    with open(os.path.join(HERE, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


SORT, NEW = table("sort.tsv"), table("new_lines.tsv")
STAY, HALF, OUT, TWICE, WAIT, TEXT = "Put in", "Form out, number in", "Comes out", "Said twice", "Not in use yet", "To the text"
NUMBERS = {"n:alpha": "1/137", "n:dark": "Dark energy's level", "n:footprint": "What a footprint costs a corner"}


def cleaned():
    m = {k: dict(x) for k, x in wf.MAP.items()}
    for k, name in NUMBERS.items():
        m[k] = {"id": k, "kind": "number", "name": name, "leans_on": "", "said_by": "parameter list", "note": ""}
    into = {}
    for s in SORT:
        assert m[s["id"]]["kind"] == "in", s["id"]
        if s["proposed"] in (HALF, OUT):
            m[s["id"]].update(kind="half" if s["proposed"] == HALF else "out", leans_on=s["leans_on"])
        elif s["proposed"] == TWICE:
            into[s["id"]] = s["into"]
        elif s["proposed"] in (WAIT, TEXT):
            m[s["id"]]["kind"] = "case"
        else:
            assert s["proposed"] == STAY, s
    for n in NEW:
        m.setdefault(n["id"], {"id": n["id"], "leans_on": "", "said_by": "", "note": ""})
        m[n["id"]].update(kind="in", name=n["rule"])
    for k in into:
        del m[k]
    for x in m.values():
        x["leans_on"] = " ".join(dict.fromkeys(
            "|".join(into.get(a, a) for a in t.split("|")) for t in x["leans_on"].split()))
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


def ok(good, text):
    print(("  yes  " if good else "  NO   ") + text)
    return good


def names(ids):
    return "; ".join(wf.MAP[k]["name"] for k in ids) or "nothing"


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--write")
    a = p.parse_args()
    before = Counter(x["kind"] for x in wf.MAP.values())
    old_in = {k for k, x in wf.MAP.items() if x["kind"] == "in"}
    known = {n["id"] for n in NEW if n["for"] == "known"}
    ours = [n["id"] for n in NEW if n["id"] not in known]
    waiting = [s["id"] for s in SORT if s["proposed"] == WAIT]
    gone = waiting + [s["id"] for s in SORT if s["proposed"] == TEXT]
    good = [True]
    use(cleaned())

    print("1. THE COUNT")
    n = Counter(s["proposed"] for s in SORT)
    print("  the 45:", ", ".join(f"{v} {k.lower()}" for k, v in n.items()))
    good.append(ok({s["id"] for s in SORT} == old_in and sum(n.values()) == 45, "each of the 45 is sorted once"))
    putin = n[STAY] + len(ours)
    half, out = before["half"] + n[HALF], before["out"] + n[OUT]
    lines = putin + half + out + n[WAIT]
    print(f"  put in {before['in']} -> {putin} ({n[STAY]} old and {len(ours)} new), form out and number in {before['half']} -> {half},"
          f" come out {before['out']} -> {out}, not in use yet {n[WAIT]}. In all 151 -> {lines} lines")
    group = Counter([s["for"] for s in SORT if s["proposed"] == STAY] + [x["for"] for x in NEW if x["id"] in ours])
    print("  what the", putin, "are for:", dict(group), "| any circuit:", group["any"], "| only for voxels:", putin - group["any"])
    print(f"  with {len(known)} lines for known physics that no line says: {putin + len(known)} put in, {lines + len(known)} lines")

    print("\n2. DOES EVERY ROW STAND WITHOUT THE LINES THAT AREN'T IN USE YET?")
    lost = wf.falls(gone)
    good.append(ok(not lost & set(wf.ROWS), f"all {len(wf.ROWS) - 1} rows and the ledger"))
    good.append(ok(not any(wf.rests(r) & set(gone) for r in wf.ROWS), "and none of them names such a line anywhere in its chain"))

    print("\n3. DOES A ROW STILL REST ON SOMETHING THAT HAS NO LINE?")
    for r in wf.ROWS:
        loose = [k for k in wf.rests(r) if wf.MAP[k]["kind"] == "unlisted"]
        if loose:
            good.append(ok(set(loose) == {"u:one"}, f"{r}: {names(loose)}. That comes with an electron's charge and its turning are one thing"))
    print("  apart from that nothing")

    print("\n4. IS EACH LINE THAT STAYS NEEDED?")
    idle = []
    for k in [s["id"] for s in SORT if s["proposed"] == STAY] + ours:
        rows = sorted(set(wf.ROWS) & wf.falls([k]))
        if not rows:
            idle.append(k)
        print(f"  {wf.MAP[k]['name'][:78]:78s} {' '.join(rows) or 'NO ROW FALLS'}")
    good.append(ok(not idle, "each of them makes a row or the ledger fall" + (f", but not {names(idle)}" if idle else "")))

    print("\n5. CAN ONE OF THEM BE HAD FROM THE OTHERS?")
    stay = {s["id"] for s in SORT if s["proposed"] == STAY} | set(ours)
    for x in wf.table("would_bring.tsv"):
        if x["put_in"] not in stay:
            continue
        by = x["brought_by"].split()
        have = wf.grounded([x["put_in"]] + gone)
        miss = [k for k in by if k not in have]
        takes = sorted({j for k in by for j in wf.rests(k) | {k} if wf.MAP[j]["kind"] in ("unlisted", "number", "case")})
        part = x["note"].startswith("Only half")
        free = not miss and not takes and not part
        good.append(not free)
        print(f"  {wf.MAP[x['put_in']]['name'][:60]} | by {names(by)[:110]}: "
              + ("YES" if free else "only half of it" if part else "no, that needs this line or one that isn't in use" if miss
                 else "no, that takes " + names(takes)[:120]))

    print("\n6. WHAT THE LINES THAT AREN'T IN USE YET CARRY")
    for k in waiting:
        f = sorted(j for j in wf.falls([k]) if j in wf.RESULTS)
        print(f"  {wf.MAP[k]['name']}: {names(f)}")
    print("  without any of them", len([k for k in lost if k in wf.RESULTS]), "of", len(wf.RESULTS), "results fall")

    print("\n" + ("ALL TESTS PASS" if all(good) else "SOMETHING FAILS"))
    if a.write:
        with open(os.path.join(a.write, "leans_on.tsv"), "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, ["id", "kind", "name", "leans_on", "said_by", "note"], delimiter="\t", lineterminator="\n", extrasaction="ignore")
            w.writeheader()
            w.writerows(wf.MAP.values())
