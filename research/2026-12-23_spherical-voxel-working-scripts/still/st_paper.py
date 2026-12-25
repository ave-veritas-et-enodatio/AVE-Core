"""What measurement asks of the hard-to-shake boundary. Line Q549, and the by-head figures of the note.

Reads lag_together.json (st_lag.py), offsets_28_3_*_4.json (st_hold.py) and strain_28.json (st_strain.py) in the current folder and
writes paper.json there. Published: light of 3.735 PeV from Cygnus X-3, 9.67 kpc away.

Usage: st_paper.py"""
import glob, json, math

import numpy as np

HBAR, C, EV, KPC = 1.054571817e-34, 299792458., 1.602176634e-19, 3.0856776e19
ELECTRON, LIGHT, FAR = .51099895e6, 3.735e15, 9.67                        # eV, eV, kpc
SPACING = 5e-28; SURFACE = 7.683; NUMBERS = (10, 20, 30, 40)

R = SPACING / math.sqrt(3); hc = HBAR * C / EV
weight = ELECTRON * R / hc * 2 / 3                                        # the electron's, in its speed on the boundary (3/2 c) over R
allowed = 2 * (ELECTRON / LIGHT) ** 2
k = LIGHT / hc
out = {"spacing, m": SPACING, "R, m": R, "electron's weight, in hbar v over R": weight, "light may be faster than the electron by": allowed, "wave number of that light, times R": k * R}

# offsets at each number of ripples a voxel, on the finest covering
rows = sum([json.load(open(f))["rows"] for f in sorted(glob.glob("offsets_28_3_*_4.json"))], [])
numbers = json.load(open(sorted(glob.glob("offsets_28_3_*_4.json"))[0]))["numbers"]
pick = lambda kind, speed=0, lump=0: np.array([r["offset"] for r in rows if r["kind"] == kind and r["speed"] == speed and r["lump"] == lump][0])[[numbers.index(n) for n in NUMBERS]]
best = max((r["offset"][numbers.index(20)], r["lump"], r["link"]) for r in rows if r["kind"] == "links on both" and r["speed"] == 1)
C_ = {"held": pick("held"), "linked": pick("links on both", 1, best[1])}
out["best lump for links on both, with its link"] = best[1:]

# how far the electron falls behind, carried on to a covering of endlessly many points, and light's own small loss (last step, grid 20)
lag = json.load(open("lag_together.json")); light = np.array([.0116, .0125, .0132, .0141])
def far(small, large, x):
    a, b = (np.array(lag[n]["slowed, X/v"][x]) for n in (small, large)); p, q = (lag[n]["points"] for n in (small, large))
    return b + (b - a) * p / (q - p)
own = lambda name, x: np.array(lag[name]["level, X/v"][x]) - np.array(lag[name]["bend"])        # what the steps take off the weight
for name, pair, level in (("held", ("20_83_160_voxels", "28_83_160_voxels"), "own_28_83_160_voxels"), ("linked", ("14_83_120_linked", "20_83_160_linked"), "own_20_83_160_linked")):
    D = far(*pair, "0.666") - light; c = C_[name]; e = c - own(level, "0.666"); row = {}
    row["average bend times S"] = c.tolist(); row["electron's own level times S"] = e.tolist(); row["electron behind light, times S"] = D.tolist()
    for label, z in (("by the average bend", c), ("by the electron's own level", e)):
        S = z / weight; behind = D / S; over = behind / allowed
        row[label] = {"stillness": S.tolist(), "behind light by": behind.tolist(), "over what light allows": over.tolist(), "no setting needed below a spacing of, m": (SPACING / over).tolist(),
                      "boundary for each voxel, kg": (SURFACE * S * HBAR / (C * R)).tolist()}
    out[name] = row
out["left over by the one setting at that light's energy, for 20 ripples, held fast"] = (k * R) ** 2 / out["held"]["by the average bend"]["stillness"][1]

# sound slower than light: how often light of 3.735 PeV sheds it on its way
strain = json.load(open("strain_28.json"))
q = lambda name, i, j: np.array(strain[name]["Q"])[i, j]
edge = (q("cube edge, +0.02", 0, 0) - q("cube edge, -0.02", 0, 0)) / .04
turn = (q("body diagonal, +0.02", 0, 1) - q("body diagonal, -0.02", 0, 1)) / 2 / (.02 * 1.5 / 3)
out["change of the average of n n with strain, along the cube's edges and across them"] = [edge, turn]
dice = np.random.default_rng(549)


def coupling(cosine, n=20000):
    """The mean over ways of (change of light's rate over its rate, for one unit of strain)^2, summed over sound's and the outgoing light's
    polarizations, for sound at the given angle to the light. The medium's carrying of the electric field changes with the average of n n
    and with the surface for each piece of space."""
    frame = np.linalg.qr(dice.standard_normal((n, 3, 3)))[0]                 # light along the third, polarizations along the first two
    turned = dice.random(n) * 2 * math.pi; s = math.sqrt(1 - cosine ** 2)
    way = cosine * frame[:, :, 2] + s * (np.cos(turned)[:, None] * frame[:, :, 0] + np.sin(turned)[:, None] * frame[:, :, 1])
    total = 0.
    for w in np.eye(3):
        e = (way[:, :, None] * w + way[:, None, :] * w[:, None]) / 2; tr = np.trace(e, axis1=1, axis2=2); on = np.einsum("aii->ai", e)
        P = -1.5 * turn * e
        P[:, range(3), range(3)] = -1.5 * edge * (on - tr[:, None] / 3) - tr[:, None] / 3
        for i in (0, 1):
            for j in (0, 1):
                total += (np.einsum("ai,aij,aj->a", frame[:, :, i], P, frame[:, :, j]) ** 2).mean() / 4 / 2
    return total


def shed(rho, s, way):
    """Quanta of sound shed on the way by light, for sound at s of light's speed (Golden Rule, wave number of the sound up to 2 k / (1 + s))."""
    top = 2 * k / (1 + s); x = (np.arange(40) + .5) / 40 * top
    each = [y * y * (1 - s * y / k) * coupling(min(1., s + y * (1 - s * s) / 2 / k)) for y in x]
    return HBAR * k ** 2 / (4 * math.pi * rho * s) * sum(each) * top / 40 * way / C


way = FAR * KPC
for name, lump in (("held", 0.), ("linked", best[1])):
    S = out[name]["by the average bend"]["stillness"][1]; rho = (SURFACE + lump) * S * HBAR / (C * R) / (8 * R ** 3); n = shed(rho, .5, way)
    out["sound at half of light's speed, medium as in: " + name] = {"kg a voxel": (SURFACE + lump) * S * HBAR / (C * R), "times shed on the way": n, "allowed below a spacing of, m": SPACING * n ** -.2}
# heavy voxels without links: slow waves whose rate is about X R q^2 over the root of what is moved
S = out["held"]["by the average bend"]["stillness"][1] / 2; lump = 12.; rho = (SURFACE + lump) * S * HBAR / (C * R) / (8 * R ** 3)
slow = C * R * math.sqrt(2.56 / (2.56 + lump)); n = HBAR * C * k ** 4 / (2 * math.pi * rho * slow) * coupling(0.) * way / C
out["heavy voxels, no links"] = {"times shed on the way": n, "allowed below a spacing of, m": SPACING * n ** -.25}
json.dump(out, open("paper.json", "w"), indent=1); print(json.dumps(out, indent=1))
