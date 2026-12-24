"""A steady push on the voxels' surface: the arithmetic behind lines Q507 to Q509 and the figures reported beside them.

Usage: pr_paper.py <folder with weight_45.json and family_four_28.json>            writes paper.json there

Measured figures that are used, with where they were read, are in MEASURED. SI units unless a name says otherwise."""
import json, math, os, sys

import numpy as np

HBAR, C, ME, EV, G = 1.054571817e-34, 299792458.0, 9.1093837015e-31, 1.602176634e-19, 6.67430e-11
YEAR, MPC, PC = 3.15576e7, 3.0857e22, 3.0857e16
GEV4 = (1e9 * EV) ** 4 / (HBAR * C) ** 3                       # one GeV to the fourth as an energy for each unit of space

MEASURED = {
    "expansion today, km/s/Mpc, and share of matter (Planck 2018)": (67.4, 0.315),
    "share of light and other fast stuff today": 9.26e-5,
    "electron over proton weight, change a year, and error (arXiv 2010.06620)": (-8e-18, 36e-18),
    "the same between redshift 0.89 and now, two errors, robust (arXiv 1412.7757)": 4e-7,
    "electron's weight at the release of the oldest light over today's, and error (arXiv 1912.03986)": (1.0078, 0.0067),
    "electron's magnet: how far it may be off either way (arXiv 2209.13084 and the two charge strengths it names)": 1e-12,
    "contact scale from electrons on positrons, both unlike hands, minus sign, TeV (arXiv hep-ph/0104165)": 12.4,
    "most energetic light, eV, and its way, pc (branch)": (3.32e15, 8.0e3),
}


def expansion(z):
    (_, matter), fast = MEASURED["expansion today, km/s/Mpc, and share of matter (Planck 2018)"], MEASURED["share of light and other fast stuff today"]
    return math.sqrt(matter * (1 + z) ** 3 + (1 - matter - fast) + fast * (1 + z) ** 4)


def magnet(r):
    """How far the electron's magnet is shifted by its own pull on the surface, times W over the electron's weight to the
    fourth (natural units), when the surface answers at r times the electron's rest rate. One loop: r^2 / 8 pi^2 times the
    integral over z from 0 to 1 of (1 + z)(1 - z)^2 / ((1 - z)^2 + z r^2), taken evenly in the logarithm of z."""
    x, w = np.polynomial.legendre.leggauss(2000)
    top = math.log(1e8 * r * r)
    z = np.exp(-(x + 1) / 2 * top)
    f = (1 + z) * (1 - z) ** 2 / ((1 - z) ** 2 + z * r * r)
    return r * r / (8 * math.pi ** 2) * float((f * z * w).sum()) * top / 2


def main(folder):
    shape = json.load(open(os.path.join(folder, "weight_45.json")))
    bend, gain = abs(shape["average bend, times stiffness over P R^2"]), shape["share gained, times stiffness over P R^3"]
    length = HBAR / ME / C
    speed = 1.5 * C                                            # the surface speed whose two thirds is light's speed
    H = ME * C / HBAR / 1.5
    rest = ME * C ** 2
    hubble = MEASURED["expansion today, km/s/Mpc, and share of matter (Planck 2018)"][0] * 1e3 / MPC
    dark = (1 - 0.315) * 3 * hubble ** 2 * C ** 2 / (8 * math.pi * G)
    out = {"electron's own length": length, "bend": H, "radius of the bend": 1 / H, "expansion's push": dark, "by spacing": {}}

    # what is measured asks of W
    off = MEASURED["electron's magnet: how far it may be off either way (arXiv 2209.13084 and the two charge strengths it names)"]
    fourth = rest / length ** 3
    gev = rest / EV / 1e9
    ask = {"magnet, surface answering at 100 GeV": fourth * magnet(100 / gev) / off}
    formula = (2 * math.log(100 / gev) - 7 / 6) / (8 * math.pi ** 2)
    assert abs(formula / magnet(100 / gev) - 1) < 1e-3
    scale = MEASURED["contact scale from electrons on positrons, both unlike hands, minus sign, TeV (arXiv hep-ph/0104165)"] * 1e3
    ask["collisions"] = gev ** 2 * scale ** 2 / (8 * math.pi) * GEV4
    ask["electrons in ordinary matter, 1e30 for each cubic meter: their rest energy"] = 1e30 * rest
    out["W asked by"] = ask
    out["W of the Higgs field in standard theory"] = 125.25 ** 2 * 246.22 ** 2 * GEV4

    eV, way = MEASURED["most energetic light, eV, and its way, pc (branch)"]
    k = eV * EV / HBAR / C
    for d in (5e-28, 5.5e-31, 8e-32):
        R = d / math.sqrt(3)
        cell = 8 * R ** 3
        assert abs(cell / (1.5396 * d ** 3) - 1) < 1e-4
        offset = H * R * gain / bend
        natural = HBAR * speed / R
        push = H * natural / (bend * R ** 2)
        least = ask["magnet, surface answering at 100 GeV"]
        row = {"radius": R, "bend times radius": H * R, "offset": offset, "minus log of the offset": -math.log(offset),
               "W asked by the magnet, surface answering at the voxel's own rate": fourth * magnet(length / R) / off,
               "natural stiffness, J": natural, "natural tension, J/m^2": natural / R ** 2,
               "push at natural stiffness, Pa": push, "W at natural stiffness": push * offset,
               "work of that push over one voxel's space, MeV": push * cell / EV / 1e6,
               "push over natural": push * R ** 3 / natural,
               "least push, magnet": least / offset, "least push, collisions": ask["collisions"] / offset,
               "least stiffness over natural, magnet": least / (push * offset), "least stiffness over natural, collisions": ask["collisions"] / (push * offset),
               "W of the expansion's push": dark * offset, "expansion's push falls short, magnet": least / (dark * offset),
               "expansion's push falls short, collisions": ask["collisions"] / (dark * offset),
               "space for each electron that would use up the expansion's push, m^3": rest / (dark * offset),
               "voxels in the critical bubble": 4 * math.pi / 3 / H ** 3 / cell,
               "flaws: share needed": offset, "flaws: share allowed by light": 4 * math.pi / (k ** 4 * cell * way * PC),
               "time a start would last if the offset were starts on their way, s": offset / (3 * hubble),
               "minus log of new voxels for each voxel in one natural time": -math.log(3 * hubble * R / speed)}
        # an electron on flaws, each of which moves the level by one unit of surface speed over radius in one voxel's space, so
        # many that their average is the electron's weight. Elastic, first order: the chance in each direction is
        # (q / 2 pi)^2 (1.5 cell / R)^2 sin^2(angle / 2), since such a flaw turns one hand into the other
        q = 1e11 * EV / HBAR / C
        flaws, one = H * R / cell, 2 * math.pi * (q / 2 / math.pi) ** 2 * (1.5 * cell / R) ** 2
        row["way of an electron of 100 GeV between flaws, m"] = 1 / (flaws * one)
        row["the same as time at light's speed, hours"] = 1 / (flaws * one) / C / 3600
        out["by spacing"]["%.1e" % d] = row

    # not a rate
    slowing = (1.5 * 0.315 / expansion(0) ** 2) * hubble * YEAR
    clock = MEASURED["electron over proton weight, change a year, and error (arXiv 2010.06620)"]
    clock = abs(clock[0]) + 2 * clock[1]
    exponent = out["by spacing"]["5.0e-28"]["minus log of new voxels for each voxel in one natural time"]
    rate = {"clocks allow a year": clock, "weight as the rate, change a year": slowing, "over what clocks allow": slowing / clock,
            "expansion then over now, oldest light": expansion(1089) / expansion(0), "exponent": exponent}
    for name, power in (("a push that acts squared", 2), ("a push that acts cubed", 3)):
        near, far = math.log(expansion(0.88582)) / power / exponent, math.log(expansion(1089)) / power / exponent
        rate["cavitating, " + name] = {"change a year": slowing / power / exponent, "over what clocks allow": slowing / power / exponent / clock,
                                       "since redshift 0.89": near, "over what methanol allows": near / MEASURED["the same between redshift 0.89 and now, two errors, robust (arXiv 1412.7757)"],
                                       "since the oldest light": far}
    out["not a rate"] = rate

    # reported, not a line: tension a little past the limit and no push at all, so that the medium picks a side by itself.
    # Energy for each unit of space at offset x, in stiffness over radius cubed, is then Q x^4 less a small multiple of x^2.
    films = json.load(open(os.path.join(folder, "family_four_28.json")))["offset: share, surface, bend, last step of the search"]
    x, surface, slope = np.array([[v[0] - films["+0.00"][0], v[1], -v[2]] for v in films.values()]).T
    first, third = np.linalg.lstsq(np.c_[x, x ** 3], slope, rcond=None)[0]
    Q = first * (3 * third * films["+0.00"][1] - 2 * first ** 2)
    chosen = 8 * Q * (H / first) ** 4 * HBAR * speed           # its W at natural stiffness: the spacing drops out
    row = out["by spacing"]["5.0e-28"]
    out["no push, the medium picks a side by itself"] = {
        "limit of tension, stiffness over radius squared": 2 * first * films["+0.00"][1], "Q": Q, "W at natural stiffness": chosen,
        "falls short, magnet": ask["magnet, surface answering at 100 GeV"] / chosen, "falls short, collisions": ask["collisions"] / chosen,
        "how near the limit tension has to sit, as a part of it, at 5e-28 m": 2 * Q * row["offset"] ** 2 / first / (2 * first * films["+0.00"][1])}
    kpc = 3.0857e19
    out["new voxels in a cube of 1 kpc since the oldest light, unevenness"] = 1 / math.sqrt(kpc ** 3 / out["by spacing"]["5.0e-28"]["radius"] ** 3 / 8)
    json.dump(out, open(os.path.join(folder, "paper.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
