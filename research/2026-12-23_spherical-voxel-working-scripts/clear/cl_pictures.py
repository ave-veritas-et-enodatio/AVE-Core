"""Two pictures.

a_new_voxel_swells_in.png    the electron's lowest levels while one new voxel swells in, on the plain hop and with the second tie
what_the_fastest_electrons_leave.png   the largest voxel that electrons of 2.3 PeV leave, by what sets it, beside the four-port ceiling

cl_pictures.py path   works the levels along the way first (a minute) and keeps them in out/path.json"""
import json
import os
import sys
from multiprocessing import Pool

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[v] = "1"
import matplotlib                                                                                             # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt                                                                               # noqa: E402
import numpy as np                                                                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
sys.path.insert(0, HERE)
INK, SOFT, GRID, BACK = "#191919", "#666666", "#e4e4e4", "#ffffff"
BLUE, ORANGE, AQUA, GRAY = "#257de0", "#f47230", "#00b894", "#b9b9b9"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 13, "text.color": INK, "axes.edgecolor": GRID, "axes.labelcolor": SOFT,
                     "xtick.color": SOFT, "ytick.color": SOFT, "figure.facecolor": BACK, "axes.facecolor": BACK})
SHOW = 1                                                                 # which of cl_new's ways: 27 corners, seed 2


def step(a):
    import cl_net as cl
    import cl_new as cn
    f, n, seed = a
    base = cl.fn.no_order(n, 1000 * n + seed)
    side = base["side"]
    pts0, _ = cl.fn.throw(n, 1000 * n + seed)
    x, c = base["x"], base["cen"]
    q = x[:, 1:] - x[:, :1]
    bary = np.linalg.solve(np.transpose(q, (0, 2, 1)), (c - x[:, 0])[..., None])[..., 0]
    v = int(np.argmax(np.minimum(bary.min(1), 1 - bary.sum(1))))
    rho2 = ((c[v] - x[v, 0]) ** 2).sum()
    s0 = side / base["nt"] ** (1 / 3)
    p, _, _ = cn.nets(np.vstack([pts0, c[v] % side]), np.append(np.zeros(n), -rho2 * (1 - f)), side)
    one = cn.levels(p, 0, s0) * s0
    two = cn.levels(p, 1.0, s0) * s0
    return dict(f=f, voxels=p["N"], one=np.sort(one[one > 1e-9])[:12].tolist(), two=two[2:26].tolist())


def path():
    jobs = [(f, 27, 2) for f in np.round(np.linspace(-0.05, 1, 421), 5)]
    with Pool(4) as p:
        got = p.map(step, jobs, chunksize=4)
    json.dump(got, open(os.path.join(OUT, "path.json"), "w"))


def bare_axes(ax, grid="y"):
    ax.grid(axis=grid, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(length=0)
    ax.tick_params(axis="x", pad=8)


def newcomer():
    d = json.load(open(os.path.join(OUT, "path.json")))
    way = json.load(open(os.path.join(OUT, "new.json")))["ways"][SHOW]
    f = np.array([q["f"] for q in d])
    marks = [c["at"] for c in way["changes"]]
    cutf = np.array([-1] + marks + [2])
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 6.6), dpi=150)
    fig.subplots_adjust(left=0.07, right=0.965, top=0.755, bottom=0.12, wspace=0.17)
    for ax, key, col, lo, hi, name in ((axes[0], "one", ORANGE, 0, 0.30, "The plain hop: every change is a jolt"),
                                       (axes[1], "two", BLUE, 0.94, 1.24, "Halves also tied at each contact: no jolt")):
        for m in marks:
            ax.axvline(m, color=GRID, lw=1.2, zorder=0)
        y = np.array([q[key] for q in d])
        for a, b in zip(cutf[:-1], cutf[1:]):
            k = (f > a) & (f <= b)
            if k.any():
                ax.plot(f[k], y[k], color=col, lw=1.7, solid_capstyle="round")
        ax.set_xlim(-0.05, 1)
        ax.set_ylim(lo, hi)
        ax.set_xticks([0, 0.5, 1])
        for lab, ha in zip(ax.set_xticklabels(["the new one\ncomes in", "half way", "like all\nthe others"]), ("center", "center", "right")):
            lab.set_ha(ha)
        bare_axes(ax)
        ax.set_title(name, loc="left", fontsize=13.5, weight="bold", color=INK, pad=10)
    axes[0].set_ylabel("the electron's lowest levels, in beats")
    fig.text(0.03, 0.94, "One new voxel swells in beside an electron", fontsize=18, weight="bold")
    fig.text(0.03, 0.852, f"Four-port voxels, as they fell. Gray lines: the {len(marks)} moments when voxels change neighbors on the way. The two panels show the same\n"
             "stretch of 0.3 beats at different heights (a beat: one hop's worth of energy). Each blue line is two levels that lie together.", fontsize=12, color=SOFT, linespacing=1.45)
    fig.savefig(os.path.join(HERE, "a_new_voxel_swells_in.png"))
    plt.close(fig)


def sizes():
    L = json.load(open(os.path.join(OUT, "limits.json")))
    C = json.load(open(os.path.join(OUT, "count.json")))
    import cl_limits
    rows = []
    for name, key in (("four-port voxels, as they fell", "ports"), ("bubbles, as they fell", "foam"), ("four-port voxels, in good order", "four")):
        o = L["nets"][key]
        r, y = np.array(o["r"]), np.maximum(o["up"], o["down"])
        k = (r >= 0.5) & (r <= 1.001)
        rows.append((name, float(y[k].min()), float(y[k].max()), BLUE))
    fog = [("four-port voxels, as they fell", cl_limits.fog6(C["w0_ports"][0])), ("bubbles, as they fell", cl_limits.fog6(C["w0_foam"][0]))]
    fig, ax = plt.subplots(figsize=(12.5, 6.4), dpi=150)
    fig.subplots_adjust(left=0.30, right=0.97, top=0.785, bottom=0.12)
    ax.set_xscale("log")
    ax.set_xlim(1e-35, 3e-28)
    ax.set_ylim(-0.7, 6.6)
    ax.axvline(L["ceiling"], color=INK, lw=1.4)
    ax.axvline(L["planck"], color=INK, lw=1.4)
    ax.text(L["ceiling"] * 1.25, 6.25, "most that\nfour ports\nallow", fontsize=11.5, va="top")
    ax.text(L["planck"] * 1.25, 6.25, "Planck\nlength", fontsize=11.5, va="top")
    ax.text(1.3e-33, 5.62, "so as not to be thrown off its way", fontsize=12.5, weight="bold", color=INK, ha="left", va="center")
    for y, (name, v) in zip((4.8, 4.0), fog):
        ax.barh(y, v - 1e-35, left=1e-35, height=0.30, color=AQUA)
        ax.text(v / 1.35, y, f"up to {v*1e29:.1f}$\\times10^{{-29}}$ m", va="center", ha="right", fontsize=11.5, color=INK)
    ax.text(1.3e-33, 2.92, "so as to keep pace with light", fontsize=12.5, weight="bold", color=INK, ha="left", va="center")
    for y, (name, lo, hi, col) in zip((2.1, 1.3, 0.5), rows):
        ax.barh(y, hi - 1e-35, left=1e-35, height=0.30, color=BLUE)
        ax.text(hi * 1.35, y, f"up to {hi*1e32:.1f}$\\times10^{{-32}}$ m", va="center", ha="left", fontsize=11.5, color=INK)
    ax.set_yticks([4.8, 4.0, 2.1, 1.3, 0.5])
    ax.set_yticklabels([q[0] for q in fog] + [q[0] for q in rows], fontsize=12.5, color=INK)
    ax.set_xticks([1e-35, 1e-34, 1e-33, 1e-32, 1e-31, 1e-30, 1e-29, 1e-28])
    bare_axes(ax, "x")
    ax.set_xlabel("side of a cube with a voxel's room, meters")
    fig.text(0.03, 0.935, "The fastest electrons ask for fine voxels, with a pattern or without one", fontsize=18, weight="bold")
    fig.text(0.03, 0.845, "Sizes at which electrons of 2.3 PeV can still go round in the Crab nebula, with the electron's two halves tied at each contact.\nTop: strength 1. Bottom: the strength that allows most.",
             fontsize=12, color=SOFT, linespacing=1.45)
    fig.savefig(os.path.join(HERE, "what_the_fastest_electrons_leave.png"))
    plt.close(fig)


if __name__ == "__main__":
    if "path" in sys.argv[1:]:
        path()
    newcomer()
    sizes()
