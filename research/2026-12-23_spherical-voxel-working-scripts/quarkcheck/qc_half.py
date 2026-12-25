"""Tests of what an independent check found in section 9GG (half of an electron's charge on the point, half in the coat). Every part answers one fault.
Usage: qc_half.py     Writes out/half.json. The LEP2 table is read from ../apart/ap_count.py; the sums are done here once more."""
import json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "apart"))
from ap_count import MW, MZ, S2, TABLE, strong                                                             # noqa: E402

GZ, HBARC, r = 2.4955, .1973269804, {}


def halves(kind, right_share=None):
    """(share, label) of the left and the right half; the right half's share can be set by hand."""
    y, t, R = {"lepton": (-.5, -.5, -1.), "neutrino": (-.5, .5, 0.), "up": (1 / 6, .5, 2 / 3), "down": (1 / 6, -.5, -1 / 3)}[kind]
    return (y, t), (R if right_share is None else right_share, 0.)


def two_nets(a, b, s, width=0.):
    """Push between two halves at momentum squared s by the two nets and their tie: invert the 2 x 2 table (share net, label net). In units of light's strength."""
    g1, g2 = 1 / math.sqrt(1 - S2), 1 / math.sqrt(S2); mz2 = MZ ** 2 - 1j * MZ * width; c, sn = math.sqrt(1 - S2), math.sqrt(S2)
    M = mz2 * np.array([[sn * sn, -sn * c], [-sn * c, c * c]])                                              # the tie: leaves light alone, gives the Z its weight
    return complex(np.array([g1 * a[0], g2 * a[1]]) @ np.linalg.solve(s * np.eye(2) - M, np.array([g1 * b[0], g2 * b[1]]))) * s


def books(a, b, s, width=0.):
    """The same by light and the Z: the whole charge of each half on its point."""
    q = lambda h: h[0] + h[1]; g = lambda h: (h[1] - S2 * q(h)) / math.sqrt(S2 * (1 - S2))
    return q(a) * q(b) + g(a) * g(b) * s / complex(s - MZ ** 2, MZ * width)


# ---- the two ways of putting it are one and the same push, so no measurement of section 4 can favor one of them ----
worst = max(abs(two_nets(a, b, E * E, GZ) - books(a, b, E * E, GZ)) for E in TABLE for k in ("lepton", "up", "down", "neutrino") for a in halves("lepton") for b in halves(k))
r["two nets with a tie against light and the Z, largest difference at LEP2"] = worst


def rate(kind, E, way=books, **hand):
    (el, er), (fl, fr) = halves("lepton"), halves(kind, **hand)
    return {"on left": abs(way(el, fl, E * E, GZ)) ** 2 + abs(way(er, fl, E * E, GZ)) ** 2, "on right": abs(way(el, fr, E * E, GZ)) ** 2 + abs(way(er, fr, E * E, GZ)) ** 2}


def hadrons(E, up=None, down=None):
    n = lambda k, x: sum(rate(k, E, right_share=x).values()); return 3 * (2 * n("up", up) + 3 * n("down", down)) / n("lepton", None) * strong(E)


mean = lambda rows: (lambda v, w: (float((w * v).sum() / w.sum()), float(w.sum() ** -.5)))(np.array([x[0] for x in rows]), np.array([x[1] for x in rows]) ** -2.)
meas = []
for E, (h, mu, _, tau, _) in TABLE.items():
    lep, d = mean([(mu[0], math.hypot(*mu[1:3])), (tau[0], math.hypot(*tau[1:3]))]); q = h[0] / lep; meas.append((q, q * math.hypot(math.hypot(*h[1:3]) / h[0], d / lep), E))
m, e = mean([x[:2] for x in meas]); w = np.array([x[1] for x in meas]) ** -2.; over = lambda f: float((w * [f(x[2]) for x in meas]).sum() / w.sum())
right = over(lambda E: 3 * (2 * rate("up", E)["on right"] + 3 * rate("down", E)["on right"]) / (3 * (2 * sum(rate("up", E).values()) + 3 * sum(rate("down", E).values()))))
sixth = over(lambda E: hadrons(E, 1 / 6, 1 / 6))
r["hadrons to one muon pair"] = {"measured": [m, e], "count, right quarks with 2/3 and -1/3 on the point": over(hadrons), "part made with right quarks": right, "count if right quarks showed a sixth on the point too": sixth, "out by, errors": (m - sixth) / e}

# ---- the part on the point left free: share x on the left half's point and 1 - x in the cloud, all else as in the standard theory ----
leans = [(E, t[k][0], math.hypot(t[k][1], t[k][2])) for E, t in TABLE.items() for k in (2, 4)]


def lean(E, x):
    (L, R), s = halves("lepton"), E * E; whole = abs(books(R, R, s, GZ)); u = whole * abs(x + (1 - x) * MW ** 2 / (MW ** 2 - s)); like = abs(books(L, L, s, GZ)) ** 2 + whole ** 2
    return .75 * (like - 2 * u * u) / (like + 2 * u * u)


chi = lambda x: sum(((A - lean(E, x)) / d) ** 2 for E, A, d in leans); grid = np.linspace(.3, .7, 4001); c = np.array([chi(x) for x in grid]); best = grid[c.argmin()]; inside = grid[c < c.min() + 1]
r["part on the left half's point if it is left free, from the 14 leans"] = {"units": [float(best), float((inside[-1] - inside[0]) / 2)], "scatter there and at one half, 13 to spare": [float(c.min()), chi(.5)], "scatter for a whole unit on the point and no Z": sum((A / d) ** 2 for _, A, d in leans)}

# ---- the list with nothing left out: a twisted end and an end or hole of the coat, once round each other ----
wires = {"phase 1": 1 / 6, "phase 2": 1 / 6, "phase 3": 1 / 6, "neutral": -.5}; kinds = []
for coat in (-.5, .5):                                                                                     # an end or a hole of the coat
    for wire, y in wires.items():
        for sign in (1, -1):                                                                               # a twisted end or a twisted hole
            for turn, spins in ((0, ("1/2",)), (1, ("1/2", "3/2"))): kinds += [(turn, wire, coat, sign, round(coat + sign * y, 3), spin) for spin in spins]
r["pairs with one twist"] = {"at rest": sum(1 for k in kinds if k[0] == 0), "once round each other, left out of the list and not said so": len({k[1:4] for k in kinds if k[0] == 1}) , "their spins": sorted({k[5] for k in kinds if k[0] == 1}), "charges": sorted({k[4] for k in kinds if k[0] == 1})}

# ---- what really runs over the ties: how much, and over which length ----
C2 = (MW / MZ) ** 2; ks = np.geomspace(1e-3, 1e3, 400) * MZ; look = {}
for name, (y, t) in {"left half of an electron": (-.5, -.5), "right half": (-1., 0.)}.items():
    g1, g2 = 1 / math.sqrt(C2), 1 / math.sqrt(1 - C2); mz2 = MZ ** 2; sn, cs = math.sqrt(1 - C2), math.sqrt(C2); M = mz2 * np.array([[sn * sn, -sn * cs], [-sn * cs, cs * cs]]); into = []
    for k in ks: v = np.linalg.solve(k * k * np.eye(2) + M, np.array([g1 * y, g2 * t])); into.append(-(M @ v)[0] / g1)                       # what the first net takes in from the ties, in units
    whole = C2 * t - (1 - C2) * y; look[name] = {"units": whole, "found at the longest wave": into[0], "largest miss against one length, the Z's": float(max(abs(np.array(into) - whole * mz2 / (ks ** 2 + mz2))))}
look["the Z's length, m"], look["the W's, m"] = HBARC * 1e-15 / MZ, HBARC * 1e-15 / MW; r["over the ties"] = look

# ---- smaller ones ----
ME, MMU, MPI = .51099895e-3, .1056583755, .13957039; dense = lambda mu, mass: (max(mu * mu - mass * mass, 0) ** .5 / HBARC) ** 3 / (3 * math.pi ** 2) * 1e45
r["squeezed electrons, per cubic meter"] = {"at the pion's weight, electrons alone": dense(MPI, ME), "muons come in at": dense(MMU, ME), "at the pion's weight, electrons and muons": dense(MPI, ME) + dense(MPI, MMU)}
t = math.log(1.973269804e-16 / 5e-28 / 91.1876); label = 1 / (127.951 * .23122 + 19 / 6 / (2 * math.pi) * t); share = 1 / (127.951 * (1 - .23122) - 41 / 6 / (2 * math.pi) * t)
r["left half's push on itself over the right half's, 5e-28 m"] = {"with all three turns of the label": (share / 4 + 3 * label / 4) / share, "with the two nets of this step": (share / 4 + label / 4) / share}
gr = lambda gv, ga: (gv - ga) / 2
r["neutrino's part on the point, units"] = {f"{name}, mixing {x}": [.5 * gr(gv, ga) / x, .25 * math.hypot(dv, da) / x] for name, gv, dv, ga, da in (("mean of 2013", -.045, .016, -.507, .015), ("mean of 2024", -.040, .015, -.507, .014)) for x in (.2231, .2315, .2386)}
r["the right half's cloud in the four-strand picture, m, and 5e-28 m over it"] = [3.9e-30, 5e-28 / 3.9e-30]
json.dump(r, open(os.path.join(HERE, "out", "half.json"), "w"), indent=1); print(json.dumps(r, indent=1))
