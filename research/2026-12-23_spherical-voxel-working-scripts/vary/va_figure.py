"""Picture: how much light's speed may differ from patch to patch, against the width of the patches. From limits.json."""
import sys, json, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
D = json.load(open(sys.argv[1])); a, b = np.array(D["a"]), np.array(D["best"]); ink, soft, blue = "#1f1f1e", "#6b6a66", "#257de0"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11}); f, x = plt.subplots(figsize=(9.2, 5.4)); f.patch.set_facecolor("#ffffff")
x.loglog(a, b, color=blue, lw=2); x.fill_between(a, b, 1, color=blue, alpha=.10, lw=0); x.set_xlim(2e-28, 1e8); x.set_ylim(1e-27, 1); x.set_yticks([1e-25, 1e-20, 1e-15, 1e-10, 1e-5, 1]); x.set_xticks([1e-25, 1e-20, 1e-15, 1e-10, 1e-5, 1, 1e5]); x.minorticks_off()
for s in ("top", "right"): x.spines[s].set_visible(False)
for s in ("left", "bottom"): x.spines[s].set_color("#c9c8c2")
x.tick_params(colors=soft, length=3); x.grid(True, color="#ecebe6", lw=.8); x.set_axisbelow(True); x.set_xlabel("Width of the patches (m)", color=ink); x.set_ylabel("Difference in light's speed, as a share", color=ink)
x.text(1e-9, 1e-7, "Ruled out: distant sources\nwould look blurred or dim", color=ink, ha="center", va="center", fontsize=12); x.text(1e-5, 1e-23, "Still allowed", color=ink, ha="center", va="center", fontsize=12)
x.plot([5e-28], [D["one_voxel"]], "o", color=blue, ms=8, mec="white", mew=1.5, clip_on=False); x.annotate("One voxel at 5×10⁻²⁸ m:\nunder 1 part in 10¹²", (5e-28, D["one_voxel"]), (3e-26, 3e-10), color=ink, fontsize=10, arrowprops=dict(arrowstyle="-", color=soft, lw=.8))
for v, n in ((1.7e-15, "proton"), (1e-10, "atom"), (1, "a meter"), (1.27e7, "Earth")): x.axvline(v, ymax=.03, color=soft, lw=1.2); x.text(v if n != "Earth" else 6e7, 5e-27, n, color=soft, fontsize=9, ha="center" if n != "Earth" else "right", va="bottom")
x.set_title("The boundary is nearly the same everywhere, or distant light would show it", loc="left", color=ink, fontsize=13, pad=12); f.text(.01, .012, "From six published sources, 1.3 mm radio to 1.12 PeV gamma rays. Random patches only; a slow change over larger distances is not covered.", color=soft, fontsize=8.5); f.tight_layout(rect=(0, .035, 1, 1)); f.savefig(sys.argv[2], dpi=170)
