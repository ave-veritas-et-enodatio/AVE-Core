"""What falling things say about 1/137 at a neutron star's offset (Q2569 to Q2572).
If 1/137 = a0 (1 + k U^n), with U = GM/(R c^2), a thing whose rest energy has the electric share Q = dln m / dln(1/137) falls slower by Q n k U^(n-1) at the place U.
So two metals that fall alike bound k, and a falling neutron star bounds the slope at its OWN depth, since its own offset and the far one's add up inside it.

ns_fall.py     writes out/fall.json"""
import json
import math
import os

C = 299792458.0
ELECTRON_IN_U = 5.4858e-4
# measured. One spread each, 2 spreads are used as the limit
METALS = dict(value=-1.5e-15, spread=math.hypot(2.3e-15, 1.5e-15))                  # titanium alloy against platinum alloy, arXiv 2209.15487
CLOCKS = dict(value=14e-9, spread=11e-9)                                            # change of 1/137 for a unit of offset, arXiv 2010.06620
TRIPLE = dict(planet=1.5e-6, noise=2.3e-6)                                          # neutron star against white dwarf, 95 in 100, arXiv 2411.10066
ALLOYS = {"platinum": [(0.90, 78, 195.084), (0.10, 45, 102.906)], "titanium": [(0.90, 22, 47.867), (0.06, 13, 26.982), (0.04, 23, 50.942)]}
ESCAPE = 5.5e5                                                                      # m/s, out of our galaxy from here: its offset is v^2/2c^2
HERE = dict(sun=1.32712e20 / 1.495979e11 / C**2, earth=3.986e14 / 6.371e6 / C**2, galaxy=ESCAPE**2 / 2 / C**2)
GROUND = 0.17


def electric_share(z, a):
    """Damour and Donoghue's fit to nuclear weights"""
    return -1.4e-4 + 7.7e-4 * z * (z - 1) / a ** (4 / 3)


def droplet_share(z, a):
    """a second way: a charged drop, 0.711 MeV Z(Z-1)/A^(1/3), and the nucleons' own electric parts, +0.63 and -0.13 MeV"""
    return (0.711 * z * (z - 1) / a ** (1 / 3) + 0.63 * z - 0.13 * (a - z)) / (931.494 * a)


def mean(alloy, f):
    return sum(w * f(z, a) for w, z, a in ALLOYS[alloy])


def main():
    out = dict(here=HERE)
    # the metals
    for name, f in (("fit", electric_share), ("droplet", droplet_share), ("electrons' rest energy", lambda z, a: z * ELECTRON_IN_U / a)):
        pt, ti = mean("platinum", f), mean("titanium", f)
        limit = (abs(METALS["value"]) + 2 * METALS["spread"]) / abs(pt - ti)
        out[name] = dict(platinum=pt, titanium=ti, difference=pt - ti, slope_limit=limit, slope=METALS["value"] / (pt - ti), spread=METALS["spread"] / abs(pt - ti))
        print("%-24s Pt %.3e  Ti %.3e  apart %.3e   slope under %.2e a unit of offset" % (name, pt, ti, pt - ti, limit))
    k = out["fit"]["slope_limit"]
    clocks = abs(CLOCKS["value"]) + 2 * CLOCKS["spread"]
    out["clocks_limit"], out["metals_over_clocks"] = clocks, clocks / k
    print("clocks near the Sun leave %.1e, the metals are %.0f times stricter" % (clocks, clocks / k))
    # carried to the ground of a neutron star
    u_near, u_all = HERE["sun"] + HERE["earth"], sum(HERE.values())
    print("offset here: Sun and Earth %.2e, with the galaxy %.2e" % (u_near, u_all))
    out["carried"] = {}
    for n in range(1, 6):
        got = {tag: k / (n * u ** (n - 1)) * GROUND**n for tag, u in (("with_galaxy", u_all), ("without", u_near))}
        out["carried"][n] = got
        print("law U^%d: 1/137 at %.2f the same to %.1e with the galaxy's offset, %.1e without" % (n, GROUND, got["with_galaxy"], got["without"]))
    # the falling neutron star: by first order only the electric energy itself counts (Feynman and Hellmann), so the share is that of its nucleons
    out["star"] = {}
    for x in (0.03, 0.05, 0.10):
        q = (0.63 * x - 0.13 * (1 - x)) / 939.0
        out["star"][x] = dict(share=q, slope=TRIPLE["noise"] / abs(q), slope_planet=TRIPLE["planet"] / abs(q))
        print("neutron star with %2.0f protons in 100: electric share %+.2e, slope inside under %.3f (%.3f with the planet fit)" % (100 * x, q, TRIPLE["noise"] / abs(q), TRIPLE["planet"] / abs(q)))
    mid = out["star"][0.05]["slope"]
    lo, hi = mid / 3, mid * 3
    out["star_slope"] = [lo, mid, hi]
    out["star_ground"] = {n: [s * GROUND / n for s in (lo, mid, hi)] for n in (1, 2, 3, 4, 8)}
    print("slope under %.3f, with a factor of 3 for what is not known %.3f to %.3f" % (mid, lo, hi))
    for n, g in out["star_ground"].items():
        print("  law U^%d: at the ground the same to %.1e (%.1e to %.1e)" % (n, g[1], g[0], g[2]))
    # gravity's own strength: the share of a star's weight that is its own gravity, some 0.11 for each solar weight
    share = 0.11 * 1.44
    out["gravity_slope"] = dict(share=share, noise=TRIPLE["noise"] / share, planet=TRIPLE["planet"] / share)
    print("gravity's strength: share %.2f, slope under %.1e (%.1e)" % (share, out["gravity_slope"]["noise"], out["gravity_slope"]["planet"]))
    # Dicke's round: what would be left over if things fell alike all the same and 1/137 hung on the offset as clocks still allow
    dq = out["fit"]["difference"]
    out["round"] = dict(neutron_star_J_per_kg=dq * clocks * GROUND * C**2, earth_J_per_kg_m=dq * clocks * 9.81, with_metals_limit_J=dq * k * GROUND * C**2)
    print("a round for one kilogram, down and up again, with the clocks' slope: %.2e J at a neutron star, %.1e J a meter on Earth; with the metals' slope %.0f J at a neutron star" % (
        out["round"]["neutron_star_J_per_kg"], out["round"]["earth_J_per_kg_m"], out["round"]["with_metals_limit_J"]))
    json.dump(out, open("out/fall.json", "w"), indent=1)


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()
