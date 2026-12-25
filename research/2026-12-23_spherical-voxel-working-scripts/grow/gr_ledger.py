"""Energy in, stored and out for one new voxel, for a cubic meter, and for the makes that were tried. Added after the lines, on Grant's rule of
2026-12-25, 17:23Z: every result states its energy in, stored and out, and says what pays for any gap. Arithmetic on the numbers of the other scripts.

gr_ledger.py   writes out/ledger.txt"""
import math, os

from gr_const import *                                   # noqa: F401,F403

HERE = os.path.dirname(os.path.abspath(__file__))
out = []
eV = QE
v = room(D4)
share = 6.8e-9                                           # of the level, the most that light may take up (section 9EB)


def read(name, start):
    for line in open(os.path.join(HERE, "out", name), encoding="utf-8"):
        if line.startswith(start):
            return float(line[58:].split()[0])
    raise KeyError(start)


say(out, "work of the pull for one new voxel's room", LEVEL * v / eV, "eV", "in")
say(out, "the level's share that the new voxel keeps", LEVEL * v / eV, "eV", "stored")
say(out, "most that may go into light", share * LEVEL * v / eV, "eV", "out")
say(out, "for one cubic meter: in, and stored", 3 * H0 * LEVEL, "W", f"out into light at most {3 * H0 * LEVEL * share:.3g} W")
noise = read("pops.txt", "light's own noise on one voxel")
say(out, "the new voxel's own share of light's noise", noise * beat(D4) / eV, "eV", f"{noise * beat(D4) / (LEVEL * v):.2g} times the work of the pull")
once = read("newcomer.txt", "four-port net, endless")
say(out, "shaken loose if it comes in at once", once * beat(D4) / eV, "eV", f"{once * beat(D4) / (LEVEL * v):.2g} times the work of the pull")
rho = 3 * H0 / (D4 * C)
say(out, "kept pattern: edge in one cubic meter", rho, "m", f"at most {LEVEL / rho:.3g} J on each meter if all of the level were in edges")
over = read("pops.txt", "9EF's least hardness over the ceiling")
near = read("pops.txt", "the same if only the edge's near field")
say(out, "what the edges take at 1.4e45 Pa, over the pull's work", over, "", f"half of it without the edges' own speed; {near:.3g} if only their near field is that hard")
say(out, "the pull that an outer edge would have to hold", LEVEL, "N/m2", f"{LEVEL * 1e6 * 1e6:.3g} N on a square of a thousand kilometers")
# added after: what is shaken loose comes as waves of about hbar/T. The sky's own glow there is known: 1.45e-5 photons above 100 MeV for each square
# centimeter, second and unit of solid angle, falling as the power -2.10 (Sreekumar and others 1998), and level with it down to 9 MeV. Voxels at one
# density at all times, 3H of them new each second, waves thinned and reddened since: today's glow holds 3/4 of what one room of voxels gave out.
# All of it is taken to lie within one factor of e of energy
T, d_c = 3e-23, D4 / C
for _ in range(60):
    MeV = HBAR / T / eV / 1e6
    glow = 4 * math.pi / C * (1.1 * 1.45e-5 * 1e4 * 100 * (MeV / 100) ** -0.10) * 1e6 * eV     # J/m^3
    T = d_c * (2.726e-5 * beat(D4) * 0.75 / (glow * v)) ** (1 / 7)
say(out, "the sky's glow where such waves would be, over the level", glow / LEVEL, "", f"near {MeV:.3g} MeV; the bound above is {share:.2g}")
say(out, "least time to come in by that glow", T, "s")
for u0 in (0.0, 0.5, 0.9):
    for wh in (0.0, 1 / 3):
        heat = (1 - u0) / (1 + wh)
        say(out, f"clamp at 1, voxel's own cost {u0}, heat's pressure {wh:.2f}", heat, "", f"heat at rest in the sum; energy {u0 + heat:.3f}, pull {1 - wh * heat:.3f}")
keep(out, os.path.join(HERE, "out", "ledger.txt"))
