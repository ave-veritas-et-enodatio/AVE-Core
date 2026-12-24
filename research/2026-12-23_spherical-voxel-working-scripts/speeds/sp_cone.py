"""A check of the sums on a case with a known answer: one plain cone, for which both stores must grow by 2/(3 pi) for each factor e and lie together once the cut-off is one that both share. Usage: sp_cone.py"""
import json, math, numpy as np
from sp_sea import ref, U0, PI
B = 2 * PI * np.linalg.inv(PI * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0.]])).T * PI / 2; V = 16.; rows = []
for m in (6, 12, 24):
    f1, f2 = ref(m, B, (0, 1, 1), 72 // m, .7), ref(m, B, (0, 1, 1), 96 // m, .7); r = 96 / 72; x = f2 + (f2 - f1) / (r ** 3 - 1); Q = PI / m; rows.append((Q, 4 * PI * U0 * x[0] / V / Q ** 2, 4 * PI / U0 * x[1] / V / Q ** 2, 4 * PI / U0 * x[2] / V / Q ** 2))
g = [[(b[i] - a[i]) / math.log(a[0] / b[0]) * 1.5 * PI for i in (1, 2)] for a, b in zip(rows, rows[1:])]
json.dump(dict(rows=rows, growth=g), open("cone.json", "w"), indent=1); print(np.round(rows, 5).tolist(), np.round(g, 3).tolist())
