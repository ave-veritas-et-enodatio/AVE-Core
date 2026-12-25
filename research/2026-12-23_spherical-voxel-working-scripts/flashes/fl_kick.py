"""ADDED AFTER, from the stored results of fl_two.py and fl_four.py. A wave is kicked at one moment on a foam
of flashes. How much energy do the books show a little later, against the wave's own; and how long after
the cut must one look first, so that no chance is under nought?
"""
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
print("One direction of room, three foams: energy by the books over the wave's own")
print("   beat times after the kick:", (np.arange(12) + 0.5) * 0.25)
for nk in ("4", "8", "26"):
    rows = []
    for s in (1, 2, 3):
        o = json.loads((HERE / f"fl_two_plain_{s}.json").read_text())
        k = 2 * np.pi / 64 * int(nk) * o["d"]
        r = np.mean(o["C"][nk], 0)
        t = np.arange(len(r)) * 0.25
        rows.append(-np.diff(np.log(np.abs(r)) - k * t)[:12] / 0.25 / k)
    print(f"   a wave of {k:.2f} for each spacing:", np.round(np.mean(rows, 0), 3))
print("Three directions of room, three foams each")
for gap, name in (("0.0", "strewn anyhow"), ("0.8", "evened out")):
    c = np.mean([np.array(json.loads((HERE / f"fl_four_8_{gap}_{s}.json").read_text())["chance"])[:5] for s in (1, 2, 3)], (0, 1))
    k, C = c[0], c[2:]
    print(f"   {name}, a wave of {k:.2f} for each spacing: at 0.25, 0.75, 1.25, 1.75 beat times {np.round(-np.diff(np.log(C)) / 0.5 / k, 2)}")
    for i in range(3):
        e = np.linalg.eigvalsh([[C[i], C[i + 1]], [C[i + 1], C[i + 2]]])
        print(f"      first look {0.25 * i} beat times after the cut, a second half a beat time later: least chance over greatest {e[0] / e[1]:+.3f}")
