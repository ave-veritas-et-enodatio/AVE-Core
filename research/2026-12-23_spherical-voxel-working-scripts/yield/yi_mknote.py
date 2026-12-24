"""Put the fixed lines of a test note into a result note's template, word for word.

Usage: python yi_mknote.py TEMPLATE PREREG OUT

In the template, @@Q600@@ stands for the line fixed under Q600 in the test note, and
@@CLOCK@@ for the time now, in UTC. Stops if any mark is left over. Figures in the
templates were copied by hand from level.json and heat.json, which yi_level.py and
yi_heat.py write.
"""
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

template, prereg, out = sys.argv[1:4]
fixed = dict(re.findall(r'^- (Q\d+): "(.*)"\s*$', Path(prereg).read_text(), re.M))
text = Path(template).read_text()
for q in sorted(set(re.findall(r"@@(Q\d+)@@", text))):
    text = text.replace(f"@@{q}@@", fixed[q])
text = text.replace("@@CLOCK@@", datetime.now(timezone.utc).strftime("%H:%MZ"))
left = re.findall(r"@@.*?@@", text)
if left:
    sys.exit(f"marks left over: {left}")
Path(out).write_text(text)
print(Path(out).name, len(text), "characters;", len(fixed), "fixed lines read")
