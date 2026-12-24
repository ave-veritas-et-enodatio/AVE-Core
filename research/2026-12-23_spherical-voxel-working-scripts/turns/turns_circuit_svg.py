"""Draws the corrected equivalent circuit of one voxel with four open ports: as a Y for charge, as a tetrahedron seen from its ports,
and as six strips of skin with four windows for trapped turns. Values are read from turns.json.
Usage: turns_circuit_svg.py <turns.json> <out svg>"""
import json, sys, math
R = json.load(open(sys.argv[1]))["circuit"]
def sci(v, n=2):
    m, e = (("%." + str(n) + "e") % v).split("e"); s = str(int(e)).translate(str.maketrans("-0123456789", "\u2212⁰¹²³⁴⁵⁶⁷⁸⁹")).replace("\u2212", "⁻"); return "%s × 10%s" % (m, s)
INK, DIM, SKIN, CAP, SAT, WIN = "#1d2733", "#5a6675", "#1f6fb2", "#1d2733", "#b4501e", "#e9f1f8"
o = []; add = o.append
def text(x, y, s, size=15, fill=INK, anchor="middle", weight="400", style=""): add('<text x="%.1f" y="%.1f" font-size="%s" fill="%s" text-anchor="%s" font-weight="%s" %s>%s</text>' % (x, y, size, fill, anchor, weight, style, s))
def seg(x1, y1, x2, y2, c=INK, w=2): add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"/>' % (x1, y1, x2, y2, c, w))
def group(x1, y1, x2, y2): L = math.hypot(x2 - x1, y2 - y1); add('<g transform="translate(%.1f %.1f) rotate(%.2f)">' % (x1, y1, math.degrees(math.atan2(y2 - y1, x2 - x1)))); return L
def arm(x1, y1, x2, y2):
    """a contact: a capacitor side by side with a contact that levels off"""
    L = group(x1, y1, x2, y2); m = L / 2; h = 15; e = 24
    for a in ((0, 0, m - e, 0), (m + e, 0, L, 0), (m - e, -h, m - e, h), (m + e, -h, m + e, h), (m - e, -h, m - 4, -h), (m + 4, -h, m + e, -h), (m - e, h, m + e, h)): seg(*a)
    seg(m - 4, -h - 9, m - 4, -h + 9, CAP, 2.6); seg(m + 4, -h - 9, m + 4, -h + 9, CAP, 2.6); seg(m - 7, h - 7, m + 7, h + 7, SAT, 3); seg(m - 7, h + 7, m + 7, h - 7, SAT, 3); add("</g>")
def coil(x1, y1, x2, y2, c=SKIN):
    L = group(x1, y1, x2, y2); n = 4; r = 8; a = L / 2 - n * r; seg(0, 0, a, 0, c, 2.4); seg(L - a, 0, L, 0, c, 2.4)
    add('<path d="M %.1f 0 %s" fill="none" stroke="%s" stroke-width="2.4"/></g>' % (a, " ".join("a %d %d 0 0 1 %d 0" % (r, r, 2 * r) for _ in range(n)), c))
def capa(x1, y1, x2, y2): L = group(x1, y1, x2, y2); m = L / 2; seg(0, 0, m - 4, 0); seg(m + 4, 0, L, 0); seg(m - 4, -10, m - 4, 10, CAP, 2.6); seg(m + 4, -10, m + 4, 10, CAP, 2.6); add("</g>")
def dot(x, y, r=6, c=INK): add('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (x, y, r, c))
def tet(cx, cy, r): return [(cx, cy)] + [(cx + r * math.sin(a), cy - r * math.cos(a)) for a in (0, 2 * math.pi / 3, 4 * math.pi / 3)]
W, H = 1260, 640
add('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Helvetica, Arial, sans-serif" role="img" aria-label="Equivalent circuit of one voxel with four open ports, drawn three ways">' % (W, H, W, H))
add('<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H))
text(30, 40, "One voxel with four open ports, drawn three ways", 23, INK, "start", "600")
for x in (430, 840): seg(x, 75, x, 600, "#d5dbe2", 1)
cx, cy = 215, 285; text(30, 88, "1. For charge: a Y with four arms", 17, INK, "start", "600")
for k, (dx, dy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
    x, y = cx + 118 * dx, cy + 118 * dy; arm(cx, cy, x, y); dot(x, y, 5, DIM); text(x, y + (-14 if dy < 0 else 24), "neighbor %d" % (k + 1), 14, DIM)
dot(cx, cy, 11); text(cx + 24, cy + 5, "the voxel", 14, INK, "start")
for i, s in enumerate(("Each arm is one port. It is a capacitor beside", "a contact that levels off (cross).", "Capacitor: %s F." % sci(R["contact_capacitor_F"]), "The neutral is the charge on the voxel. It is", "whole, and holding it has a cost (a dial).")): text(30, 490 + 22 * i, s, 14.5, INK, "start")
T = tet(635, 300, 150); text(450, 88, "2. The same voxel seen from its ports", 17, INK, "start", "600")
for a, b in ((0, 1), (0, 2), (0, 3), (1, 2), (2, 3), (3, 1)): capa(*T[a], *T[b])
for k, (x, y) in enumerate(T): dot(x, y, 7, DIM)
text(T[1][0] + 16, T[1][1] + 2, "neighbor 1", 14, DIM, "start"); text(T[2][0], T[2][1] + 26, "neighbor 2", 14, DIM); text(T[3][0], T[3][1] + 26, "neighbor 3", 14, DIM); text(T[0][0], T[0][1] + 34, "neighbor 4", 14, DIM)
for i, s in enumerate(("The tetrahedron. For small signals it is", "the same circuit as the Y, exactly, when", "the voxel holds no charge.", "Each of six links: %s F," % sci(R["mesh_link_F"]), "a quarter of one arm.")): text(450, 490 + 22 * i, s, 14.5, INK, "start")
T = tet(1050, 300, 150); text(860, 88, "3. For trapped turns: skin and windows", 17, INK, "start", "600")
add('<polygon points="%s" fill="%s"/>' % (" ".join("%.1f,%.1f" % p for p in T[1:]), WIN))
for a, b in ((0, 1), (0, 2), (0, 3), (1, 2), (2, 3), (3, 1)): coil(*T[a], *T[b])
for x, y in T: dot(x, y, 7, SKIN)
for (a, b), s in zip(((1, 2), (2, 3), (3, 1)), ("n₁", "n₂", "n₃")): text((T[0][0] + T[a][0] + T[b][0]) / 3 + (6 if s == "n₁" else -6 if s == "n₃" else 0), (T[0][1] + T[a][1] + T[b][1]) / 3 + 10, s, 20, INK, "middle", "600")
text(1168, 215, "n₄", 20, INK, "middle", "600"); text(1168, 233, "(outside)", 12.5, DIM)
for i, s in enumerate(("Each window is a port. Each link is a strip", "of lossless skin between two ports.", "Whole turns: n₁ + n₂ + n₃ + n₄ = 0.", "Strip: about %s H for a port" % sci(R["neck_inductor_H"]["0.25"], 1), "a quarter of a voxel in radius (a dial).")): text(860, 490 + 22 * i, s, 14.5, INK, "start")
text(30, 625, "Values at the coarsest grain still allowed, 5 × 10⁻²⁸ m; all of them shrink in step with the grain. Drawing 3 is an estimate, and it adds a lossless skin; the model so far treats a voxel as one point.", 13, DIM, "start"); add("</svg>")
open(sys.argv[2], "w", encoding="utf-8").write("\n".join(o) + "\n")
