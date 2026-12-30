"""What falls with what: the dependency map of the project's rules.

Use (Python 3, no other packages):
  python3 -I what_falls.py                     the whole report
  python3 -I what_falls.py --fall .41253       what falls if these rules or numbers fall (several are fine)
  python3 -I what_falls.py --rests .31146      everything put in that a result rests on
  python3 -I what_falls.py --tracker x.json    check ids and status against a saved read of the tracker tab
  python3 -I what_falls.py --json map.json     write the tables as one file for the page "What rests on what"

Files beside it: leans_on.tsv (one line for each rule), would_bring.tsv (what might take a put-in rule off the
list), clashes.tsv (pairs that can't both hold as they stand).
In leans_on.tsv the column leans_on is a list with blanks: all of them are needed. A|B means one of the two is enough.
The column needs_voxels is the tracker's own. A rule that's put in and needs no voxels is software, known physics that
any vacuum has to run. One that needs them is hardware, a claim about our kind of vacuum.
"""
import argparse, csv, html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = {"in", "shelf", "unlisted", "case", "number", "measured", "dropped"}


def table(name):
    with open(os.path.join(HERE, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


MAP = {x["id"]: x for x in table("leans_on.tsv")}
NEEDS = {k: [t.split("|") for t in x["leans_on"].split()] for k, x in MAP.items()}
RESULTS = [k for k, x in MAP.items() if x["kind"] in ("out", "half")]
ROWS = [k for k, x in MAP.items() if x["kind"] == "row"]


def sort_of(k):
    """What a line of the ground is: software, hardware, or its kind."""
    x = MAP[k]
    return x["kind"] if x["kind"] != "in" else "hardware" if x["needs_voxels"] == "Yes" else "software"


def grounded(without=()):
    """Everything that can be built up from what is put in, step by step, without walking in a circle."""
    have = {k for k, x in MAP.items() if x["kind"] in BASE and k not in without}
    while True:
        more = {k for k, need in NEEDS.items()
                if k not in have and k not in without and MAP[k]["kind"] not in BASE
                and all(any(a in have for a in alt) for alt in need)}
        if not more:
            return have
        have |= more


def falls(gone):
    """Everything that loses a needed support once the ids in gone are taken away.

    Two results that are left with nothing but each other fall as well."""
    out, stood = set(gone), grounded()
    while True:
        more = {k for k, need in NEEDS.items() if any(all(a in out for a in alt) for alt in need)}
        more |= stood - grounded(out)
        if more <= out:
            return out - set(gone)
        out |= more


def rests(k):
    """All supports under k, with every alternative counted."""
    seen, todo = set(), [k]
    while todo:
        for alt in NEEDS[todo.pop()]:
            for a in alt:
                if a not in seen:
                    seen.add(a)
                    todo.append(a)
    return seen


def circles():
    """Groups of results that name each other as a reason."""
    reach = {k: rests(k) for k in RESULTS}
    groups = []
    for k in RESULTS:
        if k in reach[k]:
            g = {j for j in RESULTS if j in reach[k] and k in reach[j]}
            if g not in groups:
                groups.append(g)
    return groups


def name(k):
    return f"{k:12s} {MAP[k]['name']}"


def tracker_check(path):
    text = "".join(p.get("text", "") for p in json.load(open(path)) if isinstance(p, dict))
    label = {"Put in": "in", "Comes out": "out", "Form out, number in": "half", "Not in use yet": "shelf"}
    seen = {}
    for part in re.split(r"(?=<row id=')", text)[1:]:
        row = part.split("</row>")[0]
        picks = re.findall(r"<dropdown [^>]*>([^<]*)</dropdown>", row)
        got = [label[v] for v in picks if v in label]
        if got:
            voxels = next(v for v in picks if v in ("Yes", "No"))
            seen["." + re.search(r"<paragraph id='([^']+)'", row).group(1).rsplit(".", 1)[-1]] = (got[0], voxels)
    mine = {k: (x["kind"], x["needs_voxels"]) for k, x in MAP.items() if k.startswith(".")}
    print("tracker:", len(seen), "rules, map:", len(mine))
    print("only in the tracker:", sorted(set(seen) - set(mine)), "| only in the map:", sorted(set(mine) - set(seen)))
    print("status or voxels differ:", [(k, seen[k], mine[k]) for k in mine if k in seen and seen[k] != mine[k]])


def check_table():
    for k, need in NEEDS.items():
        for alt in need:
            for a in alt:
                assert a in MAP, f"{k} leans on {a}, and that isn't in the table"
        assert not (need and MAP[k]["kind"] in BASE), f"{k} is put in and still leans on something"


def write_json(path):
    data = {"items": list(MAP.values()), "would_bring": table("would_bring.tsv"), "clashes": table("clashes.tsv")}
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=0)


def report():
    puts = [k for k, x in MAP.items() if x["kind"] == "in"]
    hard, shelf = [k for k in puts if sort_of(k) == "hardware"], [k for k, x in MAP.items() if x["kind"] == "shelf"]
    print(f"{len(puts)} put in ({len(puts) - len(hard)} software, {len(hard)} hardware), {len(shelf)} not in use yet, "
          f"{len(RESULTS)} results, {len(ROWS)} rows of the scorecard")
    print(sum(any(MAP[j]["kind"] == "in" for j in rests(k)) for k in RESULTS), "results lean on at least one rule put in\n")

    for text, gone in ((f"WITHOUT THE {len(hard)} RULES OF OUR HARDWARE", hard), (f"WITHOUT THE {len(shelf)} RULES THAT AREN'T IN USE YET", shelf)):
        f = falls(gone)
        print(f"{text}: {len([k for k in RESULTS if k in f])} results fall, and {len([k for k in ROWS if k in f])} rows")
        print("  rows that stand:", "; ".join(MAP[k]["name"] for k in ROWS if k not in f))
    print()

    print("HOW MUCH EACH ONE CARRIES (results that fall with it, rows of the scorecard hit)")
    load = []
    for k in MAP:
        if MAP[k]["kind"] in ("in", "shelf", "unlisted", "number"):
            f = falls([k])
            load.append((len([j for j in f if j in RESULTS]), len([j for j in f if j in ROWS]), k))
    for n, m, k in sorted(load, reverse=True):
        print(f"  {n:3d} {m:3d}  [{sort_of(k)}] {name(k)}")

    print("\nWHAT EACH ROW OF THE SCORECARD RESTS ON")
    for k in ROWS:
        s = rests(k)
        count = {kind: sorted(j for j in s if sort_of(j) == kind) for kind in ("software", "hardware", "unlisted", "number")}
        print(f"  {name(k)}")
        print("      " + " | ".join(f"{kind} {len(v)}: {' '.join(v)}" for kind, v in count.items() if v))

    print("\nRESULTS THAT NAME EACH OTHER AS A REASON")
    for g in circles():
        print("  circle:", "; ".join(MAP[k]["name"] + " " + k for k in sorted(g)))
    stand = grounded()
    print("  can't be built up without walking in a circle:", sorted(k for k in RESULTS + ROWS if k not in stand))

    print("\nCAN A PUT-IN RULE COME OFF THE LIST WITH RESULTS WE HAVE?")
    for x in table("would_bring.tsv"):
        have, need = grounded([x["put_in"]]), x["brought_by"].split()
        lost = [k for k in need if k not in have]
        print(f"  {name(x['put_in'])}\n      by {' '.join(need)}:", "circle, " + " ".join(lost) + " needs it" if lost
              else "no circle, but look at what else it takes: "
              + " ".join(sorted({j for k in need for j in rests(k) | {k} if MAP[j]["kind"] in ("in", "shelf", "unlisted", "number")})))

    alone = [k for k in RESULTS if not NEEDS[k]]
    print(f"\nRESULTS THAT REST ON NOTHING OF OURS ({len(alone)}, textbook, math or measured)")
    print("  " + " ".join(alone))
    idle = [k for k in puts if not any(k in alt for need in NEEDS.values() for alt in need)]
    print(f"\nPUT IN, AND NO OTHER LINE LEANS ON IT ({len(idle)}, line 1 of the spec asks for the ledger itself)")
    for k in idle:
        print("  " + name(k))
    print("\nPAIRS THAT CAN'T BOTH HOLD AS THEY STAND")
    for x in table("clashes.tsv"):
        print(f"  {MAP[x['a']]['name']} | {MAP[x['b']]['name']}\n      {x['why']} ({x['said_by']}). {x['open']}")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--fall", nargs="+")
    p.add_argument("--rests", nargs="+")
    p.add_argument("--tracker")
    p.add_argument("--json")
    a = p.parse_args()
    check_table()
    if a.json:
        write_json(a.json)
    if a.tracker:
        tracker_check(a.tracker)
    if a.fall:
        f = falls(a.fall)
        print("If", " and ".join(MAP[k]["name"] for k in a.fall), "falls, then so do:")
        for k in MAP:
            if k in f:
                print("  " + name(k))
    if a.rests:
        for k in a.rests:
            print(name(k), "rests on:")
            for j in MAP:
                if j in rests(k) and MAP[j]["kind"] in BASE:
                    print("  [" + sort_of(j) + "] " + name(j))
    if not (a.fall or a.rests or a.tracker or a.json):
        report()
