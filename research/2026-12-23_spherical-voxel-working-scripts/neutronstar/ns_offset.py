"""What an offset of 0.17 does to voxels, to the wall law and to energy (Q2578, Q2584 to Q2588).
ns_offset.py     writes out/offset.json (reads out/fall.json)"""
import json
import math
import os

C, SUN_KM = 299792458.0, 1.476625
MU0 = 4e-7 * math.pi
YEAR = 3.15576e7


def outside(U):
    """the static outside of a star, written as pace and as how much closer voxels lie, the same in every direction (isotropic map)"""
    r = 1 / U                                                                       # ground's radius in units of GM/c^2
    rho = (r - 1 + math.sqrt(r * r - 2 * r)) / 2                                     # the same place on the map in which light runs alike every way
    closer = (1 + 1 / (2 * rho)) ** 2
    pace = math.sqrt(1 - 2 * U)
    return pace, closer, pace / closer


def main():
    out = {}
    print("offset | beat of a voxel | voxels lie closer by | more in a cubic meter | light's pace, all from far away")
    for U in (1e-6, 0.10, 0.17, 0.25, 0.5 - 1e-9):
        p, c, v = outside(U)
        out["outside_%g" % round(U, 3)] = (p, c, c**3, v)
        print("  %.3g: %.4f  %.4f  %.4f  %.4f   (to first order 1-U, 1+U, 1+3U, 1-2U: %.3f %.3f %.3f %.3f)" % (U, p, c, c**3, v, 1 - U, 1 + U, 1 + 3 * U, 1 - 2 * U))
    print("  on the spot: L and C both slower by the beat, so 377 ohms, 1/137 and every count stay; that is what is put in")

    fall = json.load(open("out/fall.json"))
    k = fall["fit"]["slope_limit"]
    print("\na wall law with a pace of its own (test 8, section 9LC): what it does to 1/137 seen from far away, for a unit of offset")
    out["walls"] = {}
    for name, own, count in (("stiffest that passed", 1.6e-6, -0.0013), ("softest film", 9.7e-4, -0.050)):
        out["walls"][name] = dict(along=k / own, on_star=own * 0.17, count=count * 0.17)
        print("  %-21s %.1e: falling metals ask it to slow along to 1 part in %.1e; left alone it would change 1/137 on a neutron star by %.1e and the count of charges by %.2f per cent" % (
            name, own, own / k, own * 0.17, 100 * count * 0.17))
    print("  the most a falling neutron star leaves (slope %.3f) is %.0f to %.0f times that" % (fall["star_slope"][1], fall["star_slope"][1] / 9.7e-4, fall["star_slope"][1] / 1.6e-6))

    print("\nradii read from light's bending against the merger's tides, 11.9 +- 1.4 km (9 in 10):")
    out["radii"] = {}
    stars = {"J0030+0451 (arXiv 2602.23743)": (1.43, 12.68, 1.31, 1.04), "J0437-4715 (arXiv 2610.41846)": (1.377, 11.35, 0.40, 0.39), "J0740+6620 (arXiv 2406.14466)": (2.073, 12.49, 1.28, 0.88)}
    for n, (m, r, up, down) in stars.items():
        U = m * SUN_KM / r
        side = down if r > 11.9 else up
        err = math.hypot(side / r, 1.4 / 1.645 / 11.9)
        out["radii"][n] = dict(offset=U, ratio=r / 11.9, spread=err)
        print("  %-32s offset %.3f, radius over the tides' %.3f +- %.3f" % (n, U, r / 11.9, err))
    w = {n: 1 / v["spread"] ** 2 for n, v in out["radii"].items()}
    print("  so bending and tides agree to %.0f per cent, give or take %.0f" % (100 * max(abs(v["ratio"] - 1) for v in out["radii"].values()), 100 * min(v["spread"] for v in out["radii"].values())))

    print("\nenergy")
    p = outside(0.17)[0]
    give = (1 - p) * C**2
    out["kilogram"] = dict(gives=give, share=1 - p, first_order=0.17 * C**2)
    print("  one kilogram let down to 0.17 gives off %.4f of its rest energy, %.3e J (first order %.2e); what is left weighs that much less" % (1 - p, give, 0.17 * C**2))
    f = json.load(open("out/flash.json"))["ratio"]
    print("  the flashes: fall over fuel asks an offset of %.3f to %.3f" % (min(v["offset"] for v in f.values() if isinstance(v, dict)), max(v["offset"] for v in f.values() if isinstance(v, dict))))
    out["magnet"] = {}
    for name, pole, R in (("4.4e14 G at the pole, 12 km", 4.4e10, 1.2e4), ("1.4e14 G", 1.4e10, 1.2e4), ("2e15 G", 2e11, 1.2e4)):
        outside_J = math.pi * pole**2 * R**3 / (3 * MU0)                             # dipole field outside the star
        inside_J = 2 * math.pi * pole**2 * R**3 / (3 * MU0)                          # an even field inside, of the pole's strength
        out["magnet"][name] = (outside_J, inside_J)
        print("  magnet %-28s holds %.1e J outside the star, %.1e J with an even field inside" % (name, outside_J, outside_J + inside_J))
    d = 4.5 * 3.0857e19
    seen = 9.14e-12 * 1e-3                                                           # W/m^2 between 2 and 6 keV, unabsorbed (arXiv 2601.15452)
    L = 4 * math.pi * d * d * seen
    hold = sum(out["magnet"]["4.4e14 G at the pole, 12 km"])
    out["xrays"] = dict(watts=L, years=hold / L / YEAR)
    print("  the disputed magnetar gives off %.1e W between 2 and 6 keV at 4.5 kpc; its magnet lasts %.1e years at that; braking gives it an age of some 700 years" % (L, hold / L / YEAR))
    for L2 in (1e27, 1e29):
        print("    at %.0e W a magnet of 1e38 to 1e40 J lasts %.0e to %.0e years" % (L2, 1e38 / L2 / YEAR, 1e40 / L2 / YEAR))
    json.dump(out, open("out/offset.json", "w"), indent=1, default=float)


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()
