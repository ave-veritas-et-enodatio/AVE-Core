"""Fills the result note of the step on which nets let the spheres' sizes vary.
Usage: sizes_mknote.py <prereg> <template> <out> <prereg commit> <repo root> <sizes_tests.json>"""
import sys, json, os, re
from math import sqrt
prereg, tpl, outp, pcommit, root, jf = sys.argv[1:7]
T = json.load(open(jf))
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert h, (f, exc); return h[0]
def sci(x, d=1):
    m, e = ("%.*e" % (d, x)).split("e"); return "$%s\\times10^{%d}$" % (m, int(e))
NETS = ['fcc', 'bcc', 'sc', 'diamond', 'srs']; NAMES = dict(fcc="fcc", bcc="bcc", sc="sc", diamond="diamond", srs="srs"); Z = dict(fcc=12, bcc=8, sc=6, diamond=4, srs=3); NB = dict(fcc=1, bcc=1, sc=1, diamond=2, srs=4)
for k in ("K1", "K2", "K3", "K4", "K5", "K6"): assert T[k]["holds"], k
K1, K2, K3, K4, K5, K6, R1 = (T[k] for k in ("K1", "K2", "K3", "K4", "K5", "K6", "R1"))
met = {n: sum(1 for r in K5["nets"][n]["rows"] if r["met"]) for n in NETS}
notmet = [r["misfit"] for n in NETS for r in K5["nets"][n]["rows"] if not r["met"]]
k4m = max(v["worst_contact_mismatch"] for v in K4["nets"].values()); k4dev = max(v["departure_at_3000"] for v in K4["nets"].values()); k4b = K4["nets"]["fcc"]["bound"]
k3m = max(K3["nets"][n]["worst_contact_mismatch"] for n in ("sc", "bcc", "diamond", "srs")); k3g = min(K3["nets"][n]["least_gap_between_others"] for n in ("sc", "bcc", "diamond", "srs"))
L = K6["lines"]
V = {"K1": "**Holds.** All ten whole numbers as written (3.1).",
     "K2": "**Holds.** fcc: none at %d points. sc: one at %d, none at %d. bcc: as written at all %d cases (3.1)." % (K2["a"]["points"], K2["b"]["one"], K2["b"]["none"], len(K2["c"])),
     "K3": "**Holds.** Four nets take two colours and fcc does not. Worst mismatch of a contact %.0e $d$; least gap between spheres that do not touch %.3f $d$ (3.4)." % (k3m, k3g),
     "K4": "**Holds** on all five. Worst mismatch %.0e; largest over smallest between %.2f and %.2f; departure at 3000 $d$ at most %.1e against the bound %.2e (3.2). An identity, as declared." % (k4m, min(v["largest_over_smallest"] for v in K4["nets"].values()), max(v["largest_over_smallest"] for v in K4["nets"].values()), k4dev, k4b),
     "K5": "**Holds.** Free changes of shape %s; met in %s of the 21 directions; least misfit where not met %.2f; the sizes of $f$ as written to 1e-8; the exact count at 200 $d$ agrees (3.2)." % (", ".join(str(K5["nets"][n]["free_shapes"]) for n in NETS), ", ".join(str(met[n]) for n in NETS), min(notmet)),
     "K6": "**Holds.** One over distance: fcc %.2f, bcc %.2f, the other three at most %.0e. Even gradient: at most %.0e on all five. Lines on sc: difference %.5f $d$ at $X = 400\\,d$ against %.5f $d$, changing by %.1e $d$ from $X = 100\\,d$ (3.3)." % (K6["nets"]["fcc"]["one_over_distance"], K6["nets"]["bcc"]["one_over_distance"], K6["largest_of_three"], max(K6["nets"][n]["even_gradient"] for n in NETS), L["400"]["difference"], K6["target"], abs(L["400"]["difference"] - L["100"]["difference"])),
     "R1": "Reported in 3.1 (a), 3.4 (b) and 4 (c, d).",
     "S1": "All four hold, so the headline is the first: **SIX CONTACTS OR FEWER LET THE SIZES FOLLOW ONE OVER DISTANCE WITH EVERY SPHERE TOUCHING; EIGHT AND TWELVE DO NOT; EVERY NET CARRIES AN EVEN GRADIENT; AND THE SAME NEIGHBOURS EVERYWHERE STILL BENDS LIGHT BY HALF.** The last clause is carried, not tested."}
fro = []
for l in open(os.path.join(root, prereg), encoding="utf-8"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fro.append('- Frozen (%s): "%s"\n  %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(fro) == 8
where = dict(fcc="nowhere on its grid of 511 points", bcc="one size pattern for wave vectors in a cube plane, off the face diagonals", sc="none when a component of the wave vector along a cube axis is zero (168 of 511 grid points)", diamond="nowhere but at no wave at all", srs="nowhere but at no wave at all")
def fr(x): return ("%g" % x)
count = ["| %s | %d | %s | %d of %d | %d | %s |" % (NAMES[n], Z[n], fr(4 - Z[n] / 2), K1["nets"][n]["size"], NB[n], K1["nets"][n]["fixed"], where[n]) for n in NETS]
inv = ["| %s | %d | %d | %.0e | %.2f | %.1f degrees |" % (NAMES[n], K4["nets"][n]["spheres"], K4["nets"][n]["contacts"], K4["nets"][n]["worst_contact_mismatch"], K4["nets"][n]["largest_over_smallest"], K4["nets"][n]["greatest_angle_change_deg"]) for n in NETS]
def frange(n):
    f = [r["least_f"] for r in K5["nets"][n]["rows"] if r["met"]]
    if not f: return "none can"
    if max(f) - min(f) < 1e-8: return "%.4f in every direction" % f[0]
    return "%.3f to %.3f over those tried" % (min(f), max(f))
def mis(n):
    m = [r["misfit"] for r in K5["nets"][n]["rows"] if not r["met"]]; return ("%.2f" % min(m)) if m else "met in all"
slow = ["| %s | %d | %d | %s | %s |" % (NAMES[n], K5["nets"][n]["free_shapes"], met[n], frange(n), mis(n)) for n in NETS]
k6 = ["| %s | %d | %d | %s | %.0e |" % (NAMES[n], K6["nets"][n]["spheres"], K6["nets"][n]["contacts"], ("%.3f" % K6["nets"][n]["one_over_distance"]) if K6["nets"][n]["one_over_distance"] > 1e-6 else ("%.0e" % K6["nets"][n]["one_over_distance"]), K6["nets"][n]["even_gradient"]) for n in NETS]
lines = ["| %s | %.4f | %.4f | %.5f |" % (X, L[X]["shortening_A"], L[X]["shortening_B"], L[X]["difference"]) for X in ("50", "100", "200", "400")]
col = ["| %s | %.4f | %.1f per cent of $d$ in diameter |" % (NAMES[n], R1["b"][n]["least_distance_like_colours"], 100 * R1["b"][n]["largest_x"]) for n in ("bcc", "sc", "diamond", "srs")]
c = R1["c"]; shear = 1.5 * c["U_sun_at_earth"]; ratio = (9.2e-19 + 10.7e-19) / shear
least_kept = min(K1["nets"][n]["rank_gap"]["least_kept"] for n in NETS)
R = "research/"
RV = R + "2026-12-23_settling-the-far-boundary-and-four-circuit-basics-a-review-of-todays-steps-what-stands-and-what-is-redone_note.md"
CR = R + "2026-12-23_a-voxel-with-a-core-the-exchange-carries-the-level-only-as-an-input-the-voxel-can-have-no-size-of-its-own-and-a-hand-in-the-contact-is-hidden-or-fades_result.md"
DL = R + "2026-12-23_a-law-for-the-contacts-delay-only-a-fixed-force-on-each-contact-with-a-fixed-action-gives-the-measured-slowing_result.md"
BS = R + "2026-12-23_which-packing-gives-bulk-twice-shear-not-by-packing-fraction-and-on-none-of-five-nets-while-direction-free_result.md"
SP = R + "2026-12-23_why-the-spacing-closes-near-a-mass-a-net-of-fixed-pulls-does-not-hold-its-shape-and-one-over-distance-is-gausss-law_result.md"
PN = R + "2026-12-21_spherical-voxel-derivation-program_note.md"
UN = R + "2026-12-23_bulk-twice-shear-in-uneven-packings-what-published-simulations-give_note.md"
groups = [
 [(RV, "slow by $U$: **half of M2, for every law of the contact and for any shifting of the"), (None, "meets all three facts with one scale. But the count itself is then curved: there are"), (None, "that is regular everywhere cannot do that. It needs places where the rings are not rings")],
 [(CR, "2. **The core must not give the voxel a size of its own.** This is the one new"), (None, "2. If gravity is the closing of the spacing, a voxel can have no size of its own. Is")],
 [(DL, "| 5 | Link carrying a fixed force, fixed action | an action; a force | 1 | -1 | 1 | 0 | 1 | 1 | **Passes** (by construction) |"), (None, "| Light slowed near the Sun (Bertotti, Iess and Tortora 2003, Cassini) |")],
 [(BS, "- Diamond, any grips: $K = 2/9$, $C_{44} = r/(1 + 2r)$, $C' = r/3$."), (None, "| srs | 0 | 0.1667 | 0.0000 | 0.0000 | 16 |")],
 [(SP, "length of every contact free, so they cannot be what sets the spacing in the first place.")],
 [(CR, "H1 an even exchange drives no turn (bookkeeping): at every sphere of fcc, bcc, sc, diamond and srs the unit vectors along its contacts sum to zero within 1e-12")],
 [(PN, "step himself and made it the top priority (typed, 15:22Z and 15:27Z): \"So we don't have a"), (None, "chosen lattice, we have a derived lattice from observed material properties.\" Test note")],
 [(UN, "   - Loosely braced (about 4.5 contacts to a sphere at low pressure; solid fractions near")],
]
src = []
for n, g in enumerate(groups, 1):
    src.append("Sources %d:" % n); src.append(""); last = None
    for f, exc in g:
        if f is None: f = last; src.append('- same file :%d: "%s"' % (find(f, exc), exc))
        else: src.append('- `%s`:%d: "%s"' % (f, find(f, exc), exc.strip() if exc.startswith("   ") else exc))
        last = f
    src.append("")
rep = {"PREREG": prereg, "PCOMMIT": pcommit, "FROZEN": "\n".join(fro), "COUNT_TABLE": "\n".join(count), "INV_TABLE": "\n".join(inv), "SLOW_TABLE": "\n".join(slow), "K6_TABLE": "\n".join(k6), "LINES_TABLE": "\n".join(lines), "COLOUR_TABLE": "\n".join(col),
       "LEASTKEPT": "%.2f" % least_kept, "BCC_PLANE": str(R1["a"]["points_in_a_cube_plane"]), "BCC_WITH": str(R1["a"]["with_size_pattern"]), "BCC_OFF": str(R1["a"]["points"] - R1["a"]["points_in_a_cube_plane"]),
       "DEV3000": sci(k4dev), "BOUND3000": sci(k4b, 2), "RHOA": "%.3f" % K6["rho_A"], "RHOB": "%.3f" % K6["rho_B"], "TARGET": "%.5f" % K6["target"], "K3_MIS": "%.0e" % k3m,
       "TIDE": sci(c["tide_per_m2"], 2), "LCM": "%.0f" % (100 * c["L_m_for_5e_28"]), "LPL": "%.1f" % (1000 * c["L_m_for_planck"]), "USUN": sci(c["U_sun_at_earth"], 2), "SHEAR": sci(shear), "RATIO": sci(ratio, 0).replace("$1\\times", "$").replace("$10", "$10") if False else sci(ratio), "SRS_FIXED": str(K1["nets"]["srs"]["fixed"]),
       "SOURCES": "\n".join(src).rstrip()}
assert R1["a"]["of_those_off_the_cube_planes"] == 0
S = open(tpl, encoding="utf-8").read()
for k, v in rep.items():
    assert "<<%s>>" % k in S, k; S = S.replace("<<%s>>" % k, v)
assert "<<" not in S, S[S.index("<<"):S.index("<<") + 40]
open(outp, "w", encoding="utf-8").write(S); print("written", len(S.split("\n")), "lines")
