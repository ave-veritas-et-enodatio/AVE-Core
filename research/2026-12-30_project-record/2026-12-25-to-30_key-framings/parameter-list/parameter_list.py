#!/usr/bin/env python3
"""The parameter list of the datasheet, put to the test by numbers.

Four questions:
 1. How many numbers does a real material need, and how many are left without loss,
    without heat, and with every direction alike?
 2. How many of the vacuum's numbers only set units (rank of the table of dimensions)?
 3. Is each entry in the right place? A base value may move no reading when it is changed
    alone. An entry to characterize has to move at least one.
 4. Do the written formulas give the values on the datasheet, from entries of the list alone?

    (Section 5 is the list itself, with the status of each entry. The totals on the
    datasheet are counted there.)

Plain numpy, no input files:  python3 -I parameter_list.py
"""
import numpy as np
from math import pi, sqrt, log

# ---------------------------------------------------------------- 1. a real material
print("1. A REAL MATERIAL")
strain, efield, hfield = 6, 3, 3
n = strain + efield + hfield
sym = lambda k: k * (k + 1) // 2
parts = dict(stiffness=sym(strain), permittivity=sym(efield), permeability=sym(hfield),
             strain_electric=strain * efield, strain_magnetic=strain * hfield,
             electric_magnetic=efield * hfield)
linear = sum(parts.values())
print("   ", parts, "sum", linear, "= a symmetric %d by %d table: %d" % (n, n, sym(n)))
heat = dict(heat_capacity=1, expansion=6, pyroelectric=3, pyromagnetic=3, conduction=6)
density = 1
print("    couplings:", parts["strain_electric"] + parts["strain_magnetic"] + parts["electric_magnetic"])
print("    loss: one for each:", linear, " heat:", sum(heat.values()), heat, " density:", density)
total = 2 * linear + sum(heat.values()) + density
print("    with loss, heat and density: %d;  no loss: %d;  no loss and no heat: %d"
      % (total, total - linear, linear + density))

# every direction alike: count the symmetric 12 x 12 tables that no rotation changes
def rot(axis, ang):
    a = np.array(axis, float); a /= np.linalg.norm(a)
    K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + np.sin(ang) * K + (1 - np.cos(ang)) * K @ K

pairs = [(0, 0), (1, 1), (2, 2), (1, 2), (0, 2), (0, 1)]
def basis():
    out = []
    for i, j in pairs:
        m = np.zeros((3, 3)); m[i, j] += 1; m[j, i] += 1
        out.append(m / np.linalg.norm(m))
    return out
B = basis()
def big(R, mirror=False):
    """how strain, E and H turn. A mirror flips E and leaves H (a point mirror)."""
    S = np.array([[np.sum(B[a] * (R @ B[b] @ R.T)) for b in range(6)] for a in range(6)])
    s = -1 if mirror else 1
    M = np.zeros((12, 12)); M[:6, :6] = S; M[6:9, 6:9] = s * R; M[9:, 9:] = R
    return M
idx = [(i, j) for i in range(12) for j in range(i, 12)]
def invariant(ops):
    rows = []
    for M in ops:
        A = np.zeros((len(idx), len(idx)))
        for c, (i, j) in enumerate(idx):
            T = np.zeros((12, 12)); T[i, j] = 1; T[j, i] = 1
            D = M @ T @ M.T - T
            A[:, c] = [D[p, q] for p, q in idx]
        rows.append(A)
    s = np.linalg.svd(np.vstack(rows), compute_uv=False)
    return int(np.sum(s < 1e-9))
r1, r2 = rot([1, 2, 3], 1.1), rot([-2, 1, .5], 2.3)
turn = [big(r1), big(r2)]
print("    every direction alike: %d;  and alike in a mirror: %d;  plus a density: %d"
      % (invariant(turn), invariant(turn + [big(np.eye(3), True)]),
         invariant(turn + [big(np.eye(3), True)]) + density))

# ---------------------------------------------------------------- 2. units
print("\n2. UNITS (powers of meter, second, kilogram, coulomb)")
dims = {
    "light's speed":        (1, -1, 0, 0),
    "Planck's constant":    (2, -1, 1, 0),
    "the electron's charge": (0, 0, 0, 1),
    "gravity's strength":   (3, -2, -1, 0),
    "377 ohm":              (2, -1, 1, -2),
    "the electron's weight": (0, 0, 1, 0),
    "the bias":             (2, -2, 1, 0),
    "dark energy's level":  (-1, -2, 1, 0),
    "a voxel's size":       (1, 0, 0, 0),
}
D = np.array(list(dims.values()), float)
rank = np.linalg.matrix_rank(D)
print("    entries %d, units they can set %d, pure numbers left %d" % (len(D), rank, len(D) - rank))
for name in ("the bias", "dark energy's level"):
    left = np.array([v for k, v in dims.items() if k != name], float)
    r = np.linalg.matrix_rank(left)
    print("    without %s: entries %d, units %d, pure numbers %d" % (name, len(left), r, len(left) - r))
base = ["light's speed", "Planck's constant", "the electron's charge", "gravity's strength"]
print("    the four base values fix all four units:", np.linalg.matrix_rank(np.array([dims[b] for b in base], float)) == 4)
three = np.array([dims[k] for k in ("light's speed", "377 ohm", "gravity's strength")], float)
print("    light's speed, 377 ohm and gravity's strength alone: rank %d of 3, so no pure number at all"
      % np.linalg.matrix_rank(three))

# ---------------------------------------------------------------- the list
c, h, e, G = 299792458.0, 6.62607015e-34, 1.602176634e-19, 6.67430e-11
hb = h / (2 * pi)
alpha = 1 / 137.035999177
me = 9.1093837139e-31                         # kg
GF = 1.1663787e-5                             # 1/GeV^2, from the muon's decay
bias = 1e9 * e * sqrt(1 / (sqrt(2) * GF)) / sqrt(2)   # J
dark = 5.25e-10                               # J/m^3
vox = 1e-31                                   # m, the size we quote

def planck(c, h, G):
    hb = h / (2 * pi)
    return sqrt(hb * c**5 / G), sqrt(hb * G / c**3), c**7 / (hb * G**2)      # J, m, J/m^3
EP, LP, UP = planck(c, h, G)
pure = dict(alpha=alpha, weight=me * c**2 / EP, bias=bias / EP, dark=dark / UP, size=vox / LP)
print("\n    per unit: 1/137 = 1/%.3f (68.5 to 1: %.4f), weight %.3e, bias %.3e, dark energy %.3e, voxel %.0f"
      % (1 / alpha, 1 / (2 * alpha), pure["weight"], pure["bias"], pure["dark"], pure["size"]))
print("    bias %.2f GeV, electron %.3f keV = %.2f in a million of it" % (bias / e / 1e9, me * c**2 / e / 1e3, 1e6 * me * c**2 / bias))

# ---------------------------------------------------------------- 3. is each entry in the right place?
print("\n3. CHANGE ONE ENTRY ALONE, AND LOOK AT READINGS THAT ARE PURE NUMBERS")
def readings(base, pure):
    c, h, e, G = base
    hb = h / (2 * pi)
    EP, LP, UP = planck(c, h, G)
    a = pure["alpha"]; E = pure["weight"] * EP; v = pure["bias"] * EP; u = pure["dark"] * UP; s = pure["size"] * LP
    m = E / c**2
    Z = 2 * a * h / e**2                       # ohm
    eps, mu = 1 / (Z * c), Z / c
    lam = hb / (m * c)
    out = {}
    rydberg = m * e**4 / (8 * eps**2 * h**2)
    out["hydrogen's 13.6 eV over the electron's weight"] = rydberg / E
    out["push of charge over pull of gravity, two electrons"] = e**2 / (4 * pi * eps) / (G * m**2)
    out["a muon's decay, in beats of an electron"] = (E * 206.768)**5 / (192 * pi**3 * hb) / (2 * v**2)**2 * hb / E
    out["how fast empty space grows, in beats of an electron"] = sqrt(8 * pi * G * u / 3) / c * hb / E
    # test 11: on voxels that stand still no handoff at all lets an electron past this energy
    out["an electron's top energy over its weight, voxels standing still"] = sqrt(19.2 * lam / s)
    out["flux quantum times charge over h"] = (h / (2 * e)) * e / h
    out["speed from permittivity and permeability, over light's"] = 1 / sqrt(eps * mu) / c
    return out
b0 = (c, h, e, G); r0 = readings(b0, pure)
for i, name in enumerate(["light's speed", "Planck's constant", "the electron's charge", "gravity's strength"]):
    b = list(b0); b[i] *= 2
    r = readings(b, pure)
    moved = [k for k in r if abs(r[k] / r0[k] - 1) > 1e-9]
    print("    %-26s doubled: readings that move: %s" % (name, moved if moved else "none"))
for name in pure:
    p = dict(pure); p[name] *= 1.01
    r = readings(b0, p)
    moved = [k for k in r if abs(r[k] / r0[k] - 1) > 1e-9]
    print("    %-26s up 1 percent: readings that move: %d of %d: %s" % (name, len(moved), len(r), "; ".join(moved)))

# ---------------------------------------------------------------- 4. the calculated entries
print("\n4. CALCULATED")
Z = 2 * alpha * h / e**2
print("    impedance            2 x 1/137 x h/e^2 = %.3f ohm" % Z)
print("    per meter            %.4f pF and %.4f uH" % (1e12 / (Z * c), 1e6 * Z / c))
lam = hb / (me * c)
print("    an electron's wave   hbar/(m c) = %.3e m" % lam)
Ec = me**2 * c**3 / (e * hb)
print("    pairs in a field     m^2 c^3/(hbar e) = %.3e V/m; as a magnet %.3e T" % (Ec, Ec / c))
ry = alpha**2 * me * c**2 / 2 / e
print("    hydrogen             (1/137)^2 m c^2/2 = %.3f eV" % ry)
# the electron's magnet: textbook series in alpha/pi
ap = alpha / pi
ae = ap / 2 - 0.328478965579 * ap**2 + 1.181241456 * ap**3 - 1.912245764 * ap**4
print("    the magnet           2 x (1 + %.9f) from light and electrons alone" % ae)
P = 2 / 3 * alpha * hb / c**2 * (1e20)**2
print("    shaken               2/3 x 1/137 x hbar a^2/c^2 = %.2e W at 1e20 m/s^2" % P)
# light slowed by a steady magnet: known physics, n - 1 = (a/4pi)(B/Bc)^2 (14/45 or 8/45) sin^2
Bc = Ec / c
for B in (3.8e8,):
    x = (B / Bc)**2 * alpha / (4 * pi)
    print("    light across %.1e T: slower by %.1e to %.1e (8/45 and 14/45)" % (B, 8 / 45 * x, 14 / 45 * x))
B = 0.09 * Bc
x = (B / Bc)**2 * alpha / (4 * pi)
print("    light across 9 percent of the pair level: slower by %.1e to %.1e" % (8 / 45 * x, 14 / 45 * x))
# new voxels
H0 = 67.4e3 / 3.0857e22
Hd = sqrt(8 * pi * G * dark / (3 * c**2))
yr = 3.156e7
print("    a new voxel for each every %.2f billion years at today's growth, %.2f from dark energy alone"
      % (1 / (3 * H0) / yr / 1e9, 1 / (3 * Hd) / yr / 1e9))
beat = hb * c / vox
print("    at a voxel           hbar c/size = %.4g J; light's top 2 x that = %.2e eV" % (beat, 2 * beat / e))
print("    one charge           6,200 J = %.2f x 1/137 x hbar c/size" % (6200 / (alpha * beat)))
print("    back at each voxel   size/wave = %.2e" % (vox / lam))
print("    10 percent more room 9,500 to 190,000 J = %.3f to %.2f x hbar c/size" % (9500 / beat, 190000 / beat))
print("    count at 2.3 PeV     rest over energy %.2e" % (me * c**2 / e / 2.3e15))
Etop = sqrt(19.2 * lam / vox) * me * c**2 / e
print("    top energy           sqrt(19.2 x wave/size) x weight = %.2e eV at the size we quote" % Etop)
print("    per unit bases       %.3e J = %.3e GeV, and %.3e m" % (EP, EP / e / 1e9, LP))

# ---------------------------------------------------------------- 5. the list
print("\n5. THE LIST, AND ITS TOTALS")
UNIT, CHAR, CALC, OWED = "sets a unit", "characterize", "calculated", "owed"
LIST = [  # name, status, how many numbers, group
    ("light's speed", UNIT, 1, ""),
    ("Planck's constant", UNIT, 1, ""),
    ("the electron's charge", UNIT, 1, ""),
    ("gravity's strength", UNIT, 1, ""),
    ("1/137", CHAR, 1, "space and one electron"),
    ("the electron's weight", CHAR, 1, "space and one electron"),
    ("the vacuum's bias", CHAR, 1, "space and one electron"),
    ("dark energy's level", CHAR, 1, "space and one electron"),
    ("a voxel's size (blank)", CHAR, 1, "space and one electron"),
    ("color's strength", CHAR, 1, "all other known particles"),
    ("the weak force's strength", CHAR, 1, "all other known particles"),
    ("the Higgs' own weight", CHAR, 1, "all other known particles"),
    ("weights of six quarks", CHAR, 6, "all other known particles"),
    ("weights of muon and tau", CHAR, 2, "all other known particles"),
    ("weights of three neutrinos", CHAR, 3, "all other known particles"),
    ("how the quarks mix", CHAR, 4, "all other known particles"),
    ("how the neutrinos mix", CHAR, 4, "all other known particles"),
    ("377 ohm", CALC, 1, ""),
    ("capacitance and inductance of space", CALC, 1, ""),
    ("an electron's wave", CALC, 1, ""),
    ("the field where pairs form", CALC, 1, ""),
    ("light slowed by a strong field", CALC, 1, ""),
    ("hydrogen's 13.6 eV and the electron's magnet", CALC, 1, ""),
    ("1/137 closer in", CALC, 1, ""),
    ("tension as space grows, and new voxels", CALC, 1, ""),
    ("joules at one voxel", CALC, 1, ""),
    ("the most charge on a voxel and on a patch", CALC, 1, ""),
    ("swelling when it's charged", CALC, 1, ""),
    ("an electron's own field", CALC, 1, ""),
    ("which net the voxels make", OWED, 1, "left open by our rules"),
    ("how stiff a voxel's walls are", OWED, 1, "left open by our rules"),
    ("how strongly an electron steps", OWED, 1, "left open by our rules"),
    ("what a footprint costs a corner", OWED, 1, "left open by our rules"),
    ("what a full turn costs a corner", OWED, 1, "left open by our rules"),
    ("what keeps an electron's halves apart", OWED, 1, "left open by our rules"),
    ("how cleanly a moving voxel hands light on", OWED, 1, "left open by our rules"),
    ("what the W and the Higgs add to the charge curve", OWED, 1, "a sum nobody has done"),
    ("an electron's pace on voxels that move", OWED, 1, "a sum nobody has done"),
]
for st in (UNIT, CHAR, CALC, OWED):
    groups = {}
    for name, status, k, g in LIST:
        if status == st:
            groups[g] = groups.get(g, 0) + k
    print("    %-13s %3d   %s" % (st, sum(groups.values()),
          "; ".join("%d %s" % (v, g) for g, v in groups.items() if g)))
known = sum(k for _, st, k, _ in LIST if st == CHAR) - 1
print("    known physics alone: %d (the list less a voxel's size); Baez counts 26" % known)
