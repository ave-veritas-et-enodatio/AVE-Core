"""The picture of the result note: what gives a voxel's own beats away, and every picture tried against the three debts."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle
HERE = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({"font.family": "Inter", "text.color": "#191919", "font.size": 10})
GOOD, WARN, BAD, OPEN, INK, SOFT = "#0aac23", "#fbb315", "#dc3c3d", "#d9d9d6", "#191919", "#666666"
fig = plt.figure(figsize=(13.6, 7.0), dpi=200, facecolor="white")
fig.text(.02, .955, "A voxel that lasts can tell its own next beat from a neighbor", fontsize=16.5, fontweight="bold")
fig.text(.02, .918, "Three open debts would clear if it could not. No picture tried so far clears all three.", fontsize=11, color=SOFT)

a = fig.add_axes([.015, .09, .30, .77]); a.set_xlim(-1.75, 1.75); a.set_ylim(-2.62, 2.0); a.set_aspect("equal"); a.axis("off")
me = {t: (0, t) for t in (-1, 0, 1)}; A = {-.62: (-1.12, -.62), .38: (-1.12, .38)}; B = {-.34: (1.12, -.34), .66: (1.12, .66)}
early, late = [A[-.62], B[-.34]], [A[.38], B[.66]]; BLUE, TEAL, OWN = "#2a78d6", "#1baf7a", "#eb6834"
line = lambda p, q, c, w, z=1, ls="-": a.plot([p[0], q[0]], [p[1], q[1]], color=c, lw=w, zorder=z, ls=ls, solid_capstyle="round")
for p in early: line(me[0], p, "#b9b9b4", 1.6); line(me[-1], p, BLUE, 2)
for p in late: line(me[0], p, "#b9b9b4", 1.6); line(me[1], p, TEAL, 2)
line(me[-1], me[0], OWN, 4.5, 2); line(me[0], me[1], OWN, 4.5, 2)
def dot(p, text, face, ink="white", r=.235): a.add_patch(Circle(p, r, facecolor=face, edgecolor="white", lw=2, zorder=3)); a.text(*p, text, ha="center", va="center", fontsize=8.6, color=ink, zorder=4, linespacing=1.05)
dot(me[0], "me,\nnow", INK); dot(me[1], "me,\nnext", OWN); dot(me[-1], "me,\nlast", OWN)
for p in early: dot(p, "before\nme", BLUE)
for p in late: dot(p, "after\nme", TEAL)
a.annotate("", (-1.68, 1.35), (-1.68, -1.3), arrowprops=dict(arrowstyle="-|>", color=SOFT, lw=1.2)); a.text(-1.62, 1.38, "time", color=SOFT, fontsize=9, va="bottom", ha="center")
a.text(0, 1.72, "What gives it away", ha="center", fontsize=12, fontweight="bold")
a.text(0, -1.52, "At rest each neighbor's beat comes before mine or after\nit, and touches my last beat or my next one, never both.\nSo from contacts alone a voxel finds its own two beats\n95 times in 100. Shaken by a tenth of a spacing it does\n57 times. Chance is 6.", ha="center", va="top", fontsize=9.6, linespacing=1.35)

b = fig.add_axes([.335, .05, .655, .83]); b.set_xlim(0, 100); b.set_ylim(0, 100); b.axis("off")
cols = ["One\ntop speed", "Gravity's waves\nat light's pace", "Small weights by\nthird harmonic", "Books\nclose", "Makes a space\nby itself"]
rows = [("Voxels that last and flow", "our working picture", [("by hand", WARN), ("by hand", WARN), ("fails", BAD), ("yes", GOOD), ("put in", WARN)]),
        ("Good order, 24 neighbors", "own beat = a wall, exactly", [("slow waves", GOOD), ("fails, if felt", BAD), ("no, own wires", BAD), ("light only", BAD), ("put in", WARN)]),
        ("Four ports, own beat as fifth wire", "the cousin of diamond", [("yes", GOOD), ("fails", BAD), ("fails", BAD), ("no", BAD), ("put in", WARN)]),
        ("A foam that only reflects", "voxels hold nothing", [("by hand", WARN), ("by hand", WARN), ("not worked", OPEN), ("yes", GOOD), ("put in", WARN)]),
        ("Flashes with a room of their own", "strewn alike in space and time", [("on the mean", GOOD), ("on the mean", GOOD), ("on the mean?", OPEN), ("no, if felt", BAD), ("put in", WARN)]),
        ("A netlist that rewires, no marks", "published sums", [("if space forms", OPEN), ("if space forms", OPEN), ("on the mean?", OPEN), ("open", OPEN), ("no", BAD)]),
        ("A netlist that rewires, time marked", "published sums", [("by hand", WARN), ("by hand", WARN), ("not worked", OPEN), ("yes", GOOD), ("yes", GOOD)])]
x0, w, g, h, top = 33.5, 12.6, .75, 9.6, 87
mark = {GOOD: "✓", WARN: "•", BAD: "✕", OPEN: "?"}
for j, c in enumerate(cols): b.text(x0 + j*(w+g) + w/2, top + 1.6, c, ha="center", va="bottom", fontsize=9.2, fontweight="bold" if j < 3 else "medium", color=INK if j < 3 else SOFT, linespacing=1.15)
b.plot([x0, x0 + 3*w + 2*g], [top + 9.3]*2, color=INK, lw=1.4); b.text(x0 + (3*w + 2*g)/2, top + 10, "the three debts", ha="center", va="bottom", fontsize=9.6)
for i, (name, sub, cells) in enumerate(rows):
    y = top - (i+1)*(h+1.4) + 1.4; b.text(0, y + h*.62, name, va="center", fontsize=10.4, fontweight="bold"); b.text(0, y + h*.22, sub, va="center", fontsize=9, color=SOFT)
    for j, (t, c) in enumerate(cells):
        b.add_patch(FancyBboxPatch((x0 + j*(w+g) + .3, y + .3), w - .6, h - .6, boxstyle="round,pad=0.3,rounding_size=1.1", facecolor=c, edgecolor="none"))
        ink = "white" if c in (GOOD, BAD) else "#0b0b0b"; b.text(x0 + j*(w+g) + w/2, y + h*.67, mark[c], ha="center", va="center", fontsize=11, color=ink, fontfamily="DejaVu Sans", fontweight="bold"); b.text(x0 + j*(w+g) + w/2, y + h*.28, t, ha="center", va="center", fontsize=9, color=ink)
b.text(0, -2.6, "By hand: it fits only because a number is set. What makes a space, a mark on the wires that run in time, is what spoils one top speed.\nOwn wires: with one place for each half in a voxel the pattern gives a resting electron no weight.\nPaper only. Checked by another Claude thread on 26 December and corrected. No person has checked it.", fontsize=9.6, color=SOFT, va="bottom", linespacing=1.35)
fig.savefig(os.path.join(HERE, "own_beat.png"), facecolor="white")
