"""Numbers by hand for a second line that is only odd or even: how firmly it is held, what it would leave in the sky and in the lab, and what matter waves say of lines of odd rings (Q1813 to Q1815).

Usage: nl_numbers.py <folder for the output>"""
import math, os, sys
from scipy.optimize import minimize_scalar

HERE = os.path.dirname(os.path.abspath(__file__))
S = os.environ.get("AVE_SCRIPTS", os.path.join(HERE, ".."))
sys.path[:0] = [os.path.join(S, x) for x in ("fieldlines", "halfunit", "onekind", "notch")]
from fl_run import strengths  # noqa: E402
from ok_voxel import save  # noqa: E402

HBAR, C, EV = 1.054571817e-34, 299792458.0, 1.602176634e-19
HBARC = HBAR * C / EV / 1e9                                                                         # GeV m
PLANCK_LENGTH, PLANCK_MASS = 1.616255e-35, 1.220890e19                                              # m, GeV
MZ, MT = 91.1876, 172.6                                                                             # GeV
CEILING = 3.5e-29                                                                                   # m, the largest distance between voxels with four ports (section 9Z)
FINER = 1e-31                                                                                       # m, added after: what an electron that hops from voxel to voxel asks for (section 9UB, question 211)
hop = lambda d: HBARC / (2 * d)                                                                     # GeV
YEAR = 3.156e7


def run_up(E):
    """The three pushes at the energy E with the known particles only, by the leading formula (the strong one also with the next term), and the top quark's tie. Returns 1/strength of the strong, the weak push, and the tie in GeV."""
    a3, a2, a1 = 1 / 0.1180, 1 / 0.033801, 1 / 0.016946                                             # at the Z's weight; a1 with the factor 5/3
    b3 = lambda mu: 11 - 2 / 3 * (6 if mu > MT else 5)
    steps, y, two = 20000, None, 0.1180
    t, dt = math.log(MZ), (math.log(E) - math.log(MZ)) / steps
    for _ in range(steps):
        mu = math.exp(t)
        a3 += b3(mu) / (2 * math.pi) * dt
        n = 6 if mu > MT else 5
        two -= (b3(mu) / (2 * math.pi) * two ** 2 + (102 - 38 / 3 * n) / (8 * math.pi ** 2) * two ** 3) * dt
        a2 += 19 / 6 / (2 * math.pi) * dt
        a1 -= 41 / 10 / (2 * math.pi) * dt
        if mu > MT:
            y = 0.93 if y is None else y
            g3, g2, g1 = (4 * math.pi / x for x in (a3, a2, a1))
            y += y / (16 * math.pi ** 2) * (4.5 * y * y - 8 * g3 - 2.25 * g2 - 0.85 * g1) * dt
        t += dt
    return a3, a2, 1 / two, y * 174.1


def firm(d):
    E = hop(d)
    a3, a2, a3_next, tie = run_up(E)
    U, K = strengths()
    strand = 2 * K * a3 / 137.035999                                                                # a matrix for each contact: twice 1/g^2 for each strand, where light has 1/e^2
    label = 2 * K * a2 / 137.035999                                                                 # the right-hand label, taken to be as strong as the left-hand one
    ring = 3 * (1 - math.cos(math.pi / 3)) + 2                                                      # a sixth of a turn on three strands, half a turn on the fourth
    shared = minimize_scalar(lambda a: strand * (3 * (1 - math.cos(a)) + 1 - math.cos(3 * a)) + 2 * label * (1 - math.cos(math.pi - 3 * a)), bounds=(0, math.pi / 2), method="bounded")
    line = U / 2 * (137.035999 / a3) * 15 / 8                                                       # one line on one of four strands
    line_label = U / 2 * (137.035999 / a2) * 3 / 4
    return {"voxels apart, m": d, "one hop, GeV": E, "1/strength of the strong push": a3, "the same with the next term": a3_next, "1/strength of the weak push": a2, "a strand's hold on a ring, hops": strand,
            "a wrong ring costs, strands alone, hops": ring * strand, "a wrong ring costs, if the right-hand label may take a share, hops": float(shared.fun), "one line on a contact costs, hops": line, "and with its label's half unit": line + line_label,
            "wrong ring over line: how far on the loose side of the tipping point": ring * strand / line, "the same at the worst of these choices": float(shared.fun) / (line + line_label), "the smallest closed loop, six wrong rings round one contact, hops": 6 * float(shared.fun), "in GeV": 6 * float(shared.fun) * E, "the top quark's tie there, GeV": tie}


def sky(d, f):
    """A string's weight for its length: at most all of the half turn in one row of rings; as a wide string 2 pi v^2 with the pairs' strength v of one hop; at least one hop for each contact length."""
    unit = 0.5 * (PLANCK_LENGTH / d) ** 2                                                           # G mu / c^4 for one hop on the length d
    row = f["a wrong ring costs, strands alone, hops"] / math.sqrt(2 / 3)                           # a row of rings goes forward by 0.816 d for each ring
    wide = 2 * math.pi * (hop(d) / PLANCK_MASS) ** 2
    out = {"voxels apart, m": d, "G mu / c^4 for one hop on a contact's length": unit, "for all in one row of rings": unit * row, "as a wide string with pairs at one hop": wide}
    for limit, name in ((1e-10, "pulsars now"), (1e-17, "LISA's reach")):
        v = PLANCK_MASS * math.sqrt(limit / (2 * math.pi))
        out["%s, G mu / c^4 = %g: pairs at, GeV" % (name, limit)] = v
    out["voxels apart at which a row of rings meets the limit of the pulsars, m"] = PLANCK_LENGTH * math.sqrt(0.5 * row / 1e-10)
    return out


def neutrino(f):
    tie, E = f["the top quark's tie there, GeV"], f["one hop, GeV"]
    out = {"the tie, GeV": tie}
    for P in (1, 4):
        out["weight with pairs at %d hop, eV" % P] = tie ** 2 / (P * E) * 1e9
    for m in (0.45, 0.05):
        M = tie ** 2 / (m * 1e-9)
        out["for %g eV: pairs at, GeV" % m] = M
        out["for %g eV: voxels apart, with pairs at 4 hops, m" % m] = 4 * HBARC / (2 * M)
        out["for %g eV with pairs at 4 hops at the ceiling: a tie of, GeV" % m] = math.sqrt(m * 1e-9 * 4 * E)
    return out


def seen():
    """Lines of odd rings that stay with a net at rest in the light of the early universe, against a lab that runs through it at 370 km/s. A line that passes between the two paths turns one of the two waves over, for the particles that
    are under way just then, and for no others. So what falls is the contrast, by twice the share of particles that are hit: lines for an area x distance of the paths x speed x time under way."""
    V = 3.7e5
    out = {}
    def limit(name, apart, time, lost):
        n = lost / 2 / (apart * V * time)
        out[name] = {"mean distance of the paths, m": apart, "time under way, s": time, "contrast that may be missing": lost, "lines for a square meter at most": n, "lines apart at least, m": n ** -0.5}
    wave, blade = 2.71e-10, 1e-2                                                                    # the neutron interferometer Talos: wavelength, distance of the blades
    speed, angle = 2 * math.pi * HBAR / (1.67492750e-27 * wave), math.asin(wave / (2 * 1.9201e-10))
    limit("neutrons, a crystal with blades 1 cm apart and 92 per cent contrast", blade * math.tan(angle), 2 * blade / math.cos(angle) / speed, 0.08)
    limit("neutrons, ten times as large (guessed)", 10 * blade * math.tan(angle), 20 * blade / math.cos(angle) / speed, 0.2)
    limit("strontium-87 held in light for 8 s, one site of 0.27 micrometer", 0.266e-6, 8.0, 0.5)
    # friction: a line that turns a wave over by half has the cross-section 2/k for a push along; the force on its length is 2 hbar n V for any gas of n odd particles in a cubic meter
    n = 1.1e4 / (55.845 * 1.66054e-27)                                                              # atoms of iron in the Earth's core, one free electron for each
    force = 2 * HBAR * n * V
    heat, volume = 47e12, 4 / 3 * math.pi * 3.48e6 ** 3
    lines = heat / (force * V * volume)
    out["the Earth's core as a brake"] = {"free electrons in a cubic meter": n, "force on a meter of line, N": force, "heat for each meter of line, W": force * V, "volume, m^3": volume, "the Earth's whole heat, W": heat,
                                         "lines for a square meter at most": lines, "lines apart at least, m": lines ** -0.5}
    out["a neutron interferometer if a line stayed in it for good (my mistake in the test note)"] = {"lines for a square meter at most": 1 / (0.03 * V * 86400)}
    return out


def main(folder):
    ceiling, fine = firm(CEILING), firm(FINER)
    save(folder, "finer", {"held": fine, "sky": sky(FINER, fine), "neutrino": neutrino(fine), "neutrino, for 0.05 eV: pairs at, hops": neutrino(fine)["for 0.05 eV: pairs at, GeV"] / fine["one hop, GeV"],
                           "the pulsars' limit on pairs, hops": sky(FINER, fine)["pulsars now, G mu / c^4 = 1e-10: pairs at, GeV"] / fine["one hop, GeV"]})
    save(folder, "numbers", {"held": [ceiling, firm(1.5e-31), firm(PLANCK_LENGTH)], "sky": [sky(CEILING, ceiling), sky(5e-31, firm(5e-31))], "neutrino": neutrino(ceiling), "odd rings": seen()})


if __name__ == "__main__":
    main(sys.argv[1])
