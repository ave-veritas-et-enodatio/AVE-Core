"""Puts the sea's sums together: takes the covering's roughness away (it falls as one over the number of points), then the cut-off, then the wave number. Prints and saves what the sea adds to the inverse charge strength at the electron's length and light's speed there over the electron's.
Usage: sp_sum.py <folder>"""
import sys, json, glob, math, numpy as np
F = sys.argv[1]; ld = lambda n: json.load(open("%s/%s.json" % (F, n))); SL = 2 / (3 * math.pi); PI = math.pi
def smooth(x, y, deg=1): return np.polyfit(x, y, deg)[-1]
def electric(net, n, m): r = ld("sea_%s_%d_%d_100" % (net, n, m)); return r["points"], r["qR"], float(np.mean([z["electric_with_tail"] for z in r["results"]])), float(np.ptp([z["electric_with_tail"] for z in r["results"]]))
CUT = (2., 2.5, 3., 3.5)
def magnetic(net, n, m): r = ld("mag_%s_%d_%d_0" % (net, n, m)); return r["points"], r["qR"], np.array([z["magnetic"] for z in r["results"] if z["cut"] in CUT]), max(abs(z["lengthwise"]) for z in r["results"])
def off(y, use): c = np.array(CUT)[use]; A = np.stack([c ** (-2. * i) for i in range(min(3, len(use)))], 1); return float(np.linalg.lstsq(A, np.asarray(y)[use], rcond=None)[0][0])
out = {}
for net, gE, gB in (("four", (12, 14, 20), (12, 14, 17)), ("three", (12, 14, 16), (12, 14, 16))):
    e = [electric(net, n, 4) for n in gE]; b = [magnetic(net, n, 4) for n in gB]; E4 = smooth([1 / x[0] for x in e], [x[2] for x in e]); B4c = np.array([smooth([1 / x[0] for x in b], [x[2][i] for x in b]) for i in range(4)]); B4 = off(B4c, [0, 1, 2, 3]); B4b = off(B4c, [1, 2, 3]); sE = E4 - e[0][2]; sB = B4 - off(b[0][2], [0, 1, 2, 3])
    rows = [(e[0][1], E4, B4)]
    for m in (6, 8):
        try: x, y = electric(net, 12, m), magnetic(net, 12, m); rows.append((x[1], x[2] + sE, off(y[2], [0, 1, 2, 3]) + sB))
        except FileNotFoundError: pass
    q = np.array([r[0] for r in rows]); aE = np.array([r[1] + SL * math.log(r[0]) for r in rows]); aB = np.array([r[2] + SL * math.log(r[0]) for r in rows]); fit = lambda a: float(np.polyfit(q ** 2, a, 1)[-1]); cE, cB = fit(aE), fit(aB)
    vox = dict(four=8 / (3 * math.sqrt(3)), three=2 * math.sqrt(2))[net]; R = .5 * vox ** (1 / 3) * 5e-28; L = math.log(3.8615926796e-13 / R); yE, yB = SL * L + cE, SL * L + cB
    out[net] = dict(rows=[dict(qR=r[0], electric=r[1], magnetic=r[2]) for r in rows], constants=[cE, cB], length_factors=L, inverse_strength_electric=yE, inverse_strength_magnetic=yB, light_over_electron=math.sqrt(yB / yE), cutoff_two_ways=[B4, B4b], lengthwise=max(x[3] for x in b), electric_spread=max(x[3] for x in e), growth=[[(rows[i + 1][k] - rows[i][k]) / math.log(rows[i][0] / rows[i + 1][0]) / SL for k in (1, 2)] for i in range(len(rows) - 1)], kinds_needed=137.036 / yE, at_the_voxel=math.sqrt(B4 / E4))
json.dump(out, open(F + "/sum.json", "w"), indent=1); print(json.dumps(out, indent=0))
