"""Q1615, Q1618, Q1622: rates of the waves on the two faces of a closed round layer, along the radius.
Lengths in the wave's own length in the layer, rates in units of the bias. A round of a face of radius a is 1/a."""
import numpy as np
from scipy.optimize import brentq

from sh_lib import ALPHA, BIAS, ELECTRON, kept_levels, radial_levels, save

out = {}

# Q1615: radius 6, thickness 6, no line and one line inside. Each sort of wave comes in two kinds (either sign of mu).
a, w = 6.0, 6.0
rows = {}
for lines in (0, 1, 2):
    found = []
    for n in range(0 if lines else 1, 5):
        mu = np.sqrt(n * (n + lines))
        for kind in ((mu, -mu) if n else (0.0,)):
            e, V = radial_levels(a, w, kind, (-0.45, 0.45))
            for k in range(len(e)):
                found.append((abs(e[k]), n, float(e[k])))
    found.sort()
    rows["%d lines" % lines] = [{"rate": round(f[0], 5), "sort n": f[1], "in rounds of the inner face, of the outer face": [round(f[0] * a, 4), round(f[0] * (a + w), 4)]} for f in found[:6]]
out["round layer, radius 6 and thickness 6"] = rows

# Q1618: the leak against thickness and radius, one line. First with an end that keeps the hands apart, then with one that turns them.
miss, table = 0.0, []
for radius in (3.0, 6.0, 20.0, 100.0):
    for thick in (4.0, 6.0, 8.0, 10.0, 12.0, 14.0):
        h = 0.01 if radius < 50 else 0.02
        rate = float(kept_levels(radius, thick, h)[0])
        e, _ = radial_levels(radius, thick, 0.0, (-0.2, 0.2), h=h)
        off = rate / np.exp(-thick) - 1
        miss = max(miss, abs(off))
        table.append([radius, thick, rate, float(off)] + [float(x) for x in e])
out["leak: inner radius, thickness, rate, off from exp(-thickness); the two rates if the end turns the hands"] = table
out["leak: largest miss of exp(-thickness)"] = miss
turned = [row for row in table if row[1] == 14.0]
out["if the end turns the hands, rate of the inner wave over exp(-2 radius), at thickness 14, by radius"] = [[row[0], max(abs(row[4]), abs(row[5])) / np.exp(-2 * row[0])] for row in turned[:2]]
goal = ELECTRON / BIAS
own = brentq(lambda t: np.log(np.exp(-t * np.sqrt(1 - goal ** 2)) / goal), 5, 20)
out["electron over the bias's level; thickness for it in own lengths; dB; change of the rate for one per cent of thickness"] = [goal, own, 20 * own / np.log(10), float(np.exp(-0.01 * own) - 1)]

# Q1622: a line of light's own kind, felt as a push -Z alpha / r and not as a turn. Light's speed on both faces.
def nearest(Z):
    levels = []
    for mu in (1.0, -1.0):
        e, _ = radial_levels(a, w, mu, (-0.45, 0.45), push=Z * ALPHA, h=0.01)
        levels += list(e)
    return np.array(sorted(levels))


plain, one = nearest(0), nearest(1)
out["light's own line: rates with none and with one"] = [plain.round(6).tolist(), one.round(6).tolist()]
out["shift of each by one line, in rounds of the inner face for the inner, of the outer for the outer, times 137.036"] = [round(float((p - o) * (a if abs(p) > 0.12 else a + w) / ALPHA), 4) for p, o in zip(plain, one)]
near = lambda Z: float(np.abs(nearest(Z)).min())
grid = np.arange(100, 171, 1.0)
values = [near(Z) for Z in grid]
out["light's own lines needed for the first wave at nought, and the rate then"] = [float(grid[int(np.argmin(values))]), min(values)]
save("leak", out)
