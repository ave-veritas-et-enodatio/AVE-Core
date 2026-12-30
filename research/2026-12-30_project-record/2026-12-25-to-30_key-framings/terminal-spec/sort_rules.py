# Check the sort of the rules that are put in by hand against the doc's "Rules tracker" tab.
# Input: the saved result of reading that tab whole (tool read, payload {"kind": "view"}), a JSON list of texts,
# and rules_sort.tsv, which gives each put-in rule one group.
# Use: python3 -I sort_rules.py <saved result> <rules_sort.tsv>
import json, re, sys, html
from collections import Counter, OrderedDict

LISTS = {"a4a45943-eb38": "acts at", "0ba32b5b-e3e8": "comes from",
         "e376c65f-4789": "needs voxels", "165ea9ff-1504": "how we know"}
GROUPS = OrderedDict([
    ("needed", "any vacuum needs them, from our own list"),
    ("known", "any vacuum needs them, from known physics"),
    ("line", "only to build light's line from voxels"),
    ("electron", "only to put an electron on voxels"),
    ("thirds", "only for thirds of a charge"),
    ("hold", "only to hold voxels and let them move")])

text = "".join(p.get("text", "") for p in json.load(open(sys.argv[1])) if isinstance(p, dict))
rules = {}
for part in re.split(r"(?=<row id=')", text)[1:]:
    row = part.split("</row>")[0]
    cells = re.findall(r"<dropdown id='[^']+' enum='([^']+)' index='\d+'>([^<]*)</dropdown>", row)
    values = {LISTS[e]: label for e, label in cells if e in LISTS}
    if len(values) != 4:
        continue
    pid = re.search(r"<paragraph id='([^']+)'", row).group(1)
    pid = "." + pid.rsplit(".", 1)[-1]
    first = row.split("</paragraph>")[0]
    values["text"] = html.unescape("".join(re.findall(r"<text id='[^']+'>(.*?)</text>", first)))
    values["text"] = re.sub(r"<[^>]+>", "", values["text"])
    rules[pid] = values

put_in = {k for k, v in rules.items() if v["comes from"] == "Put in"}
print("rules:", len(rules), dict(Counter(v["comes from"] for v in rules.values())))
print("put in, needs voxels:", dict(Counter(rules[k]["needs voxels"] for k in put_in)))

sort = OrderedDict()
for line in open(sys.argv[2], encoding="utf-8").read().splitlines()[1:]:
    pid, group, name = line.split("\t")
    assert pid not in sort, "twice: " + pid
    assert group in GROUPS, group
    sort[pid] = (group, name)
missing, extra = put_in - set(sort), set(sort) - put_in
print("put in but not sorted:", sorted(missing), "| sorted but not put in:", sorted(extra))
assert not missing and not extra

for g, label in GROUPS.items():
    ids = [k for k, v in sort.items() if v[0] == g]
    yes = sum(rules[k]["needs voxels"] == "Yes" for k in ids)
    print(f"\n{len(ids):3d}  {label} (tracker: {yes} need voxels)")
    for k in ids:
        print("     ", k, sort[k][1], "|", rules[k]["text"][:90])
n = Counter(v[0] for v in sort.values())
soft = n["needed"] + n["known"]
print("\nany vacuum needs", soft, "| only voxels need", sum(n.values()) - soft, "| total", sum(n.values()))
for g in GROUPS:
    want = "No" if g in ("needed", "known") else "Yes"
    odd = [k for k, v in sort.items() if v[0] == g and rules[k]["needs voxels"] != want]
    print(f"{g}: needs voxels should be {want}:", "ok" if not odd else odd)
