# Count the rules in the doc's "Rules tracker" tab.
# Input: the saved result of reading that tab whole (tool read, payload {"kind": "view"}), a JSON list of texts.
# Use: python3 -I count_rules.py <saved result>
import json, re, sys
from collections import Counter

LISTS = {"a4a45943-eb38": "acts at", "0ba32b5b-e3e8": "comes from",
         "e376c65f-4789": "needs voxels", "165ea9ff-1504": "how we know"}

text = "".join(part.get("text", "") for part in json.load(open(sys.argv[1])) if isinstance(part, dict))
counts = {name: Counter() for name in LISTS.values()}
measured = Counter()
rules = 0
for part in re.split(r"(?=<row id=')", text)[1:]:
    row = part.split("</row>")[0]
    cells = re.findall(r"<dropdown id='[^']+' enum='([^']+)' index='\d+'>([^<]*)</dropdown>", row)
    values = {LISTS[enum]: label for enum, label in cells if enum in LISTS}
    if not values:
        continue
    assert len(values) == 4, row[:200]
    rules += 1
    for name, label in values.items():
        counts[name][label] += 1
    if values["how we know"] == "Measured":
        measured["needs voxels: " + values["needs voxels"]] += 1

print("rules:", rules)
for name, counter in counts.items():
    print(name + ":", dict(counter))
print("measured:", dict(measured))
