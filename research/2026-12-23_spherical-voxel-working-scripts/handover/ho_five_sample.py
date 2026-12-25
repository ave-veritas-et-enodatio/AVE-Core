"""Q2002, Q2003 on real swaps: way 2 of ho_five.py at light's strength on every 45th change of
Q2000, only at the shut end and near the hump. Usage: ho_five_sample.py part of"""
import json
import sys

import numpy as np

import ho_common as h
import ho_five as f

part, of = int(sys.argv[1]), int(sys.argv[2])
ev = json.loads((h.HERE / "ho_changes.json").read_text())["events"]
rows = []
for i in list(range(7, len(ev), 45))[part::of]:
    e = ev[i]
    shut = f.way2(str(i), h.G, -1e-6)
    path = []
    for x in (0.05, 0.6, 0.8, 0.92, 1.1, 1.4, 2.0):
        r = f.way2(str(i), h.G, x * e["s"])
        path.append((x * e["s"], r["e0"] - shut["e0"], r["gap"], np.abs(r["old"] - shut["old"]).max()))
    p = np.array(path)
    top = p[:, 1].max()
    move = max([m for s, _, _, m in path if s <= 0.1] + [0])
    rows.append(dict(i=i, one=e["hump"], five=top, gap0=shut["gap"], gap=p[:, 2].min(),
                     loose=shut["old"].min(), move=move, path=path))
    print(f"change {i:3d}: hump {e['hump']:6.2f} by the formula, {top:6.2f} on the five ({top / e['hump'] - 1:+.3f}); "
          f"at s*: {p[3, 1] / e['hump'] - 1:+.3f}; gap {shut['gap']:.3f} shut, least {p[:, 2].min():.3f}; "
          f"loosest old ring's cosine {shut['old'].min():.3f}, largest move of one up to 0.1: {move:.4f}", flush=True)
h.save(f"ho_five_sample_{part}.json", rows)
