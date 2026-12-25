"""Q1732, Q1733, Q1734 and Q1737: the slow drift that a turning Earth and a moving body ask of the voxels.

Part 1. Voxels that flow through a space behind them: whole steps, the spin they would hold, how far their drift reaches.
Part 2. Voxels that are all the space there is: a voxel's own momentum is what slides on its one side less what slides on the other. By letters, and
in numbers at 1,000 places and through shells. Writes out/flow.json."""
import json
import os

import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
G, c, hbar, eV, lP = 6.67430e-11, 299792458.0, 1.054571817e-34, 1.602176634e-19, 1.616255e-35
h = 2 * np.pi * hbar
R, J, MSUN = 6.3781e6, 5.86e33, 1.98847e30
SIZES = {"3.5e-29 m": 3.5e-29, "1.9e-32 m": 1.9e-32, "the Planck length": lP}
out = {}

# ------------------------------------------------------------------ part 1
drift = 2 * G * J / (c ** 2 * R ** 2)                                        # at the equator, on the ground
whirl = 2 * np.pi * R * drift
least = h / whirl
# spin of a layer that drifts as 2 G J sin/(c^2 r^2) round the axis, from R to 2R, for one kilogram a cubic meter
held = 8 * np.pi / 3 * 2 * G / c ** 2 * ((2 * R) ** 2 - R ** 2) / 2
rho_spin = 1 / held
a = dict(drift_at_equator=drift, whirl_round_equator=whirl, least_weight_eV=least * c ** 2 / eV, held_per_kg_m3=held, density_that_holds_the_earths_spin=rho_spin,
         farthest_apart_needed=(least / rho_spin) ** (1 / 3))
for name, s in SIZES.items():
    a["held against the Earth's spin at " + name] = least / s ** 3 * held
    a["steps too coarse at a share of dark energy, " + name] = h / (5.3e-10 * s ** 3 / c ** 2) / whirl
print(json.dumps(a, indent=1))
out["steps and spin"] = a

A = c ** 2 / (16 * np.pi * G)                                                # inertia against sliding in gravity's own law, kg/m
m_total, period = 1.65 * MSUN, 0.3547907398724 * 86400
apart = (G * m_total * period ** 2 / (4 * np.pi ** 2)) ** (1 / 3)
alpha1 = 3.7e-5 - 0.4e-5                                                     # what is left on the high side; low side -3.5e-5
alpha1 = max(alpha1, 3.5e-5)
reach = 2 * apart / np.sqrt(alpha1)
rho_reach = A / reach ** 2
b = dict(gravitys_own=A, apart=apart, alpha1=alpha1, least_reach=reach, most_density=rho_reach)
for name, s in SIZES.items():
    noise = 11.82 * hbar * c / s ** 4 / c ** 2
    b["share of light's noise at " + name] = rho_reach / noise
    b["most weight of a voxel in eV at " + name] = rho_reach * s ** 3 * c ** 2 / eV
    b["one whole step against the whirl then, " + name] = h / (rho_reach * s ** 3) / whirl
print(json.dumps(b, indent=1))
out["reach"] = b

# ------------------------------------------------------------------ part 2, units G = c = 1, body of weight 1 or spin 1
x = sp.Matrix(sp.symbols("x y z", real=True))
v = sp.Matrix(sp.symbols("vx vy vz", real=True))
r = sp.sqrt(x.dot(x))
u = 1 / r
moving = u * (sp.Rational(7, 2) * v + x * v.dot(x) / (2 * r ** 2))
udot = -sum(v[i] * sp.diff(u, x[i]) for i in range(3))
spin = sp.Matrix([0, 0, 1])
turning = 2 * spin.cross(x) / r ** 3
S = sp.symbols("R", positive=True)
inside = 2 / S ** 3 * (sp.Rational(5, 2) - sp.Rational(3, 2) * x.dot(x) / S ** 2) * spin.cross(x)    # an even ball that turns
ball = sp.Rational(15, 8) / sp.pi / S ** 5 * spin.cross(x)                                          # its momentum for each room, spin 1


def strain(w, rate):
    return sp.Matrix(3, 3, lambda i, j: (sp.diff(w[i], x[j]) + sp.diff(w[j], x[i])) / 2 + (rate if i == j else 0))


def slides(w, rate):
    """what sliding carries through each square meter: (1/8 pi)(E - trace)"""
    E = strain(w, rate)
    return (E - sp.eye(3) * E.trace()) / (8 * sp.pi), E


res = {}
for name, w, rate in (("beside a body that moves", moving, udot), ("round a body that turns", turning, 0), ("inside a ball that turns", inside, 0)):
    T, E = slides(w, rate)
    own = [sp.simplify(sum(sp.diff(T[i, j], x[j]) for j in range(3)) + (ball[i] if name.startswith("inside") else 0)) for i in range(3)]
    res[name] = dict(own_momentum=[str(o) for o in own], swelling=str(sp.simplify(E.trace())))
    print(name, res[name])
rng = np.random.default_rng(1)
vel = np.array([0.3, -0.5, 0.8]) / np.linalg.norm([0.3, -0.5, 0.8])
worst = {}
for name, w, rate in (("beside a body that moves", moving, udot), ("round a body that turns", turning, sp.Integer(0))):
    T, _ = slides(w, rate)
    parts = [[sp.diff(T[i, j], x[j]) for j in range(3)] for i in range(3)]
    f = sp.lambdify([*x, *v], sp.Matrix(parts), "numpy")
    g = sp.lambdify([*x, *v], T, "numpy")
    miss = 0
    for _ in range(1000):
        p = rng.standard_normal(3)
        p *= 10 ** rng.uniform(0, 3) / np.linalg.norm(p)
        q = np.array(f(*p, *vel), float)
        miss = max(miss, abs(q.sum(1)).max() / abs(q).max())
    # shells: sum over directions, Gauss in height and even steps round
    z, wz = np.polynomial.legendre.leggauss(24)
    ph = np.arange(48) * 2 * np.pi / 48
    shell = []
    for rad in (1.0, 7.0, 300.0):
        P, L = np.zeros(3), np.zeros(3)
        for zi, wi in zip(z, wz):
            for p in ph:
                n = np.array([np.sqrt(1 - zi * zi) * np.cos(p), np.sqrt(1 - zi * zi) * np.sin(p), zi])
                t = np.array(g(*(rad * n), *vel), float) @ n * rad ** 2 * wi * 2 * np.pi / 48
                P += t
                L += np.cross(rad * n, t)
        want = vel if name.startswith("beside") else np.array([0, 0, 1.0])
        got = P if name.startswith("beside") else L
        shell.append(float(abs(-got - want).max()))
    worst[name] = dict(own_momentum_over_its_parts=float(miss), shells_miss_the_bodys_own=shell)
    print(name, worst[name])
out["own momentum"] = dict(by_letters=res, in_numbers=worst)
# the shear rate at the equator, and what a whole step would do to an even drift of a ring round it
out["shear rate at the equator"] = 3 * G * J / (c ** 2 * R ** 3) * 2
print("rate of shear at the equator", out["shear rate at the equator"])
json.dump(out, open(os.path.join(HERE, "out", "flow.json"), "w"), indent=1)
