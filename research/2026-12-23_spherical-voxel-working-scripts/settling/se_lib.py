"""The settling test (lines Q2630 to Q2654): constants, and what one voxel of an even foam holds under each wall law of section 9LB.

An even foam is Kelvin's, all voxels alike, so one number is left, the room v of a voxel (1 at rest). Energies are in N, light's noise in a voxel at rest.
Walls go as v^(2/3), spans as v^(1/3), light's noise as v^(-1/3). Nothing is stepped in time."""
import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "walllaw"))
import numpy as np                                                            # noqa: E402
from wl_lib import KEL, Tether, tether_numbers, hd                            # noqa: E402

OUT = os.path.join(HERE, "out")
G, C, HBAR = 6.67430e-11, 299792458.0, 1.054571817e-34
HC = HBAR * C
S = 1e-31                                                                     # m, a voxel's width as it is quoted now; nobody has measured it
BEAT, TICK = HC / S, S / C                                                    # J, s
NW = KEL["F"].lightw(hd.grid(10, KEL["F"].L), tol=1e-10) / 2                  # light's noise with whole lines, beats a voxel
N = NW * BEAT                                                                 # J
LEVEL = 5.25e-10                                                              # J/m^3, measured
H0 = 67.4e3 / 3.0856775814913673e22                                           # 1/s
EDGE = C / H0                                                                 # m, where space recedes at light's speed
CMB = 4.1713e-14                                                              # J/m^3, light of 2.7255 K
A1 = KEL["A"]


class Law:
    """what the law asks of a voxel of room v, without the noise; shut = the constant that a price per voxel adds in section 9LB (to bring the level to nought)"""
    def __init__(s, name, f, price, open_=True): s.name, s.f, s.price, s.open = name, f, price, open_
    def e(s, v, b=None):
        """law and noise, less the price b; b = None takes section 9LB's price"""
        return s.f(v) + v ** (-1 / 3) - (s.price if b is None else b)


def laws():
    r = []
    for k in (8 / 3, 3.0, 10.0, 300.0):                                       # a favorite size: nought at its best room v0 = 1 - 1/(3k)
        v0 = 1 - 1 / (3 * k)
        r.append(Law("favorite size %.3g N" % k, lambda v, k=k, v0=v0: k * (v - v0) ** 2 / 2, 1 + k * (1 - v0) ** 2 / 2))
    for a in (0.85, 1.0, 2.0, 5.0, 7.0):                                      # a film, vapor sealed in
        T = (2 * a - 1) / 3
        r.append(Law("sealed film %.3g N, vapor at one temperature" % a, lambda v, a=a, T=T: a * v ** (2 / 3) - T * np.log(v), a + 1, False))
        w = 2 * a - 1
        r.append(Law("sealed film %.3g N, a trapped wave" % a, lambda v, a=a, w=w: a * v ** (2 / 3) + w * v ** (-1 / 3), 3 * a))
    F = KEL["F"]
    m = [(F.A * F.l ** j).sum() / F.n for j in (0, 1, 2)]
    for k in (6.25, 10.0, 19.0):                                              # a springy wall, as section 9LB has it: what gives back is that neighbors stick, so much for each area; no price per voxel
        c0, c1, c2 = (x / NW for x in tether_numbers(k, NW))
        r.append(Law("springy wall k = %.3g" % k, lambda v, c=(c0, c1, c2): c[0] * m[0] * v ** (2 / 3) + c[1] * m[1] * v + c[2] * m[2] * v ** (4 / 3), 0.0))
        r[-1].low = c0 - c1 ** 2 / (4 * c2)                                   # what a wall costs for each area at its favorite length, N
        r[-1].bare = lambda v, c=(c0 - r[-1].low, c1, c2): c[0] * m[0] * v ** (2 / 3) + c[1] * m[1] * v + c[2] * m[2] * v ** (4 / 3) + v ** (-1 / 3)
    return r


def d(f, x, h=1e-4):
    """first slope to fourth order"""
    return (f(x - 2 * h) - 8 * f(x - h) + 8 * f(x + h) - f(x + 2 * h)) / (12 * h)


def dd(f, x, h=1e-3):
    return (-f(x - 2 * h) + 16 * f(x - h) - 30 * f(x) + 16 * f(x + h) - f(x + 2 * h)) / (12 * h * h)


class Say:
    def __init__(s, name): s.name, s.l = name, []
    def __call__(s, *t):
        line = " ".join(str(x) for x in t)
        s.l.append(line)
        print(line, flush=True)
    def keep(s):
        with open(os.path.join(OUT, s.name), "w") as f:
            f.write("\n".join(s.l) + "\n")
