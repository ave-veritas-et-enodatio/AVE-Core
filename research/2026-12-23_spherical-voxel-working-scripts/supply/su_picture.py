"""Picture: the electron's lowest level when one kind of part changes alone, against all parts changing together. Usage: su_picture.py <folder> <out>"""
import glob, json, os, sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
F, out = sys.argv[1:3]; J = lambda n: json.load(open(os.path.join(F, n))); ink, soft, one, two = "#191919", "#666666", "#257de0", "#eb6834"
p = [(e["change, per cent"], e["signed levels, v/R"][0]) for n in glob.glob(os.path.join(F, "window_*.json")) for e in J(os.path.basename(n))["equal shares"]]; p += [(0., -json.load(open(sys.argv[3]))["equal shares"]["weight"] * -1), (J("shares_.5.json")["balance at a change of, per cent"], 0.)]; p = np.array(sorted(p)); q = p[abs(p[:, 0]) < 1.6]
E = J("lever_5.json")["standing cost in voxels and gaps, in v over a grain"]; K = 27 ** .5 - 6; G = J("lever_5.json")["gain by the hops"]; hi, lo = ((K + G) / E[0] - 1) * 100, ((K + G) / E[1] - 1) * 100
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11}); f, x = plt.subplots(figsize=(8.4, 5.2)); f.patch.set_facecolor("#ffffff"); x.set_xlim(-2.6, 2.6); x.set_ylim(-1.6, 1.6)
for a, b in ((-2.6, lo), (hi, 2.6)): x.axvspan(a, b, color="#efeeea", lw=0, zorder=0); x.text((a + b) / 2, 1.36, "No electron\nleft", ha="center", va="center", color=soft)
x.axhline(0, color="#8a8984", lw=1); g = np.linspace(q[0, 0], q[-1, 0], 200); x.plot(g, np.polyval(np.polyfit(q[:, 0], q[:, 1], 4), g), color=one, lw=2, zorder=3); x.plot(q[:, 0], q[:, 1], "o", ms=8, color=one, mec="white", mew=1.5, zorder=4)
w0 = float(p[p[:, 0] == 0][0, 1]); x.plot([-2.6, 2.6], [w0, w0], color=two, lw=2, zorder=2); x.text(-1.5, w0 + .06, "All parts together", color=ink, va="bottom", ha="left"); x.text(.92, .62, "The cost of an end alone", color=ink, va="bottom", ha="right")
for s in ("top", "right"): x.spines[s].set_visible(False)
for s in ("left", "bottom"): x.spines[s].set_color("#c9c8c2")
x.tick_params(colors=soft, length=3); x.grid(True, color="#ecebe6", lw=.8); x.set_axisbelow(True); x.set_xlabel("Change in the strength of the parts (%)", color=ink); x.set_ylabel("Electron's weight, above or below the balance (v/R)", color=ink)
f.suptitle("One supply keeps the electron's weight still;\nthe cost of an end drifting alone by 2% loses the electron", x=.075, y=.975, ha="left", color=ink, fontsize=13); f.text(.075, .012, "Four-port net, equal shares of voxel and gap, 5 grains to a voxel radius. Dots: worked. Line: a smooth curve through them.", color=soft, fontsize=8.5)
f.tight_layout(rect=(.005, .035, 1, .90)); f.savefig(out, dpi=170); print(p.tolist(), lo, hi)
