"""Measured numbers put in, and the few formulas that more than one of the gr_ scripts needs.

Planck's constant, light's speed, gravity's strength and the electron's weight are CODATA values. The make-up of the universe is Planck 2018.
The spacing of the voxels is the four-port ceiling of section 9Z, an estimate. ROOM is the room of one voxel on the four-port (diamond) net."""
import math

HBAR, C, G, QE = 1.054571817e-34, 2.99792458e8, 6.67430e-11, 1.602176634e-19
H = 2 * math.pi * HBAR
ME, EPS0 = 9.1093837e-31, 8.8541878e-12
MPC, GYR = 3.0856775814913673e22, 3.15576e16

HUBBLE = 67.4                                            # km/s/Mpc
OM, OR = 0.315, 9.2e-5                                   # matter, light with neutrinos
OL = 1 - OM - OR
H0 = HUBBLE * 1e3 / MPC                                  # 1/s
LEVEL = 3 * H0 ** 2 * C ** 2 * 0.685 / (8 * math.pi * G)  # J/m^3

D4 = 3.5e-29                                             # m, four ports, section 9Z
PLANCK = math.sqrt(HBAR * G / C ** 3)                    # m
SHAPE = 8 / (3 * math.sqrt(3))                           # room of a voxel over d^3


def room(d):
    return SHAPE * d ** 3


def beat(d):
    """hbar c / d in J"""
    return HBAR * C / d


def growth(z, om=OM, om_r=OR):
    """H(z)/H(0) with a level that does not change"""
    return math.sqrt(om * (1 + z) ** 3 + om_r * (1 + z) ** 4 + 1 - om - om_r)


def say(out, name, value, unit="", note=""):
    line = f"{name:<58s} {value:>14.6g} {unit:<10s} {note}".rstrip()
    out.append(line)
    print(line)


def keep(out, path):
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
