"""Q1647 to Q1650 and the arithmetic of Q1651 to Q1653: P, I and D as small linear models, networks without losses, a part that slides for nothing,
the loss by pairs, and the numbers for the 174 GeV.  Time in beats (one voxel to the next)."""
import json, math
import numpy as np
from scipy.optimize import brentq

HBARC = 1.973269804e-16                      # GeV m
ME, BIAS, MW = 0.51099895e-3, 174.104, 80.3692
C = 299792458.0
out = {}
db = lambda r: 20 * math.log10(r)

# 1. stiffness alone: how many dB
for s, lo, hi in ((3.5e-29, 3.0e-17, 9.1e-17), (1e-31, 0.9e-19, 2.6e-19)):
    beat = HBARC / s
    out[f"voxels {s:g} m apart: a beat in GeV and in s; electron in beats; imbalance asked for (step before); dB against a full-size push; 174 GeV in beats; dB from there"] = [
        beat, s / C, ME / beat, [lo, hi], [db(1 / hi), db(1 / lo)], BIAS / beat, [db(BIAS / beat / hi), db(BIAS / beat / lo)]]

# 2. a loop with one beat of dead time, no other lag. P: x(t) = d - G x(t-1). I: x' = -k x(t-1)
def p_loop(G, n=400):
    x = [0.0]
    for _ in range(n): x.append(1 - G * x[-1])
    return x
out["P with one beat of dead time: gain, error after 400 beats, least that is ever left when it settles"] = [[G, p_loop(G)[-1], 1 / (1 + G)] for G in (0.5, 0.9, 0.99, 1.01, 1.5)]


def rightmost(k):
    """largest real part of the roots of s = -k e^-s (dead time 1), by following the curve"""
    best = -1e9
    for y in np.linspace(0, 40, 4001):
        for start in (complex(-0.5, y), complex(0.3, y), complex(-2, y)) if y % 1 < 1e-9 else ():
            z = start
            for _ in range(60):
                f = z + k * np.exp(-z); z = z - f / (1 - k * np.exp(-z))
                if not np.isfinite(z.real) or abs(z) > 1e3: break
            if np.isfinite(z.real) and abs(z + k * np.exp(-z)) < 1e-9: best = max(best, z.real)
    return best
out["I with one beat of dead time: strength k, slowest fading (real part of the rightmost root), beats for 16 powers of ten"] = [
    [k, rightmost(k), 16 * math.log(10) / -rightmost(k) if rightmost(k) < 0 else None] for k in (0.1, 0.2, 1 / math.e, 0.6, 1.0, 1.5, 1.6)]

# 3. a swinging plant with stiffness K, inertia 1, loss g, and an integrator ki: s^3 + g s^2 + K s + ki = 0
rng = np.random.default_rng(1)
worst = 1e9
for _ in range(2000):
    K, ki = 10 ** rng.uniform(-3, 3), 10 ** rng.uniform(-6, 3)
    r = np.roots([1, 0, K, ki]).real.max(); worst = min(worst, r / min(ki / K, ki ** (1 / 3)))
out["integrator without loss, 2,000 draws: least growth over the smaller of ki/K and ki^(1/3)"] = worst
edge = []
for _ in range(300):
    K, ki = 10 ** rng.uniform(-1, 2), 10 ** rng.uniform(-3, 1)
    g = brentq(lambda g: np.roots([1, g, K, ki]).real.max(), 1e-9, 1e4); edge.append(g * K / ki)
out["loss at which it stops growing, over ki/K, 300 draws: least and largest"] = [min(edge), max(edge)]

# 4. networks without loss or supply: hidden parts of any number, energy least somewhere. Answer of the first coordinate to a constant push
least = 1e9; free = []
for _ in range(1000):
    n = rng.integers(1, 40); L = rng.normal(size=(n + 1, n + 1)) * 10 ** rng.uniform(-1, 1, size=(n + 1, 1)); K = L @ L.T + 1e-9 * np.eye(n + 1)
    e = np.linalg.eigvalsh(K); x = np.linalg.inv(K)[0, 0]
    least = min(least, x * e[-1]); free.append(x > 0)
out["1,000 networks without loss or supply: all shift the way they are pushed; least shift over that of the stiffest way in the network (1 is the bound)"] = [bool(all(free)), least]


def slider(sign, x0=0.3, loss=1.0, steps=40000, dt=0.01):
    """a part a that slides for nothing and adds to a constant offset: x = 0.3 + a. Reading's energy sign * x^2/2, walled in at |x| = 1"""
    a, v = 0.0, 1e-6
    for _ in range(steps):
        x = x0 + a; force = -sign * x - (50 * (abs(x) - 1) * np.sign(x) if abs(x) > 1 else 0)
        v += dt * (force - loss * v); a += dt * v
    return x0 + a
out["a part that slides for nothing, constant offset 0.3: where the sum ends if the reading's energy is least at balance, and if it is greatest"] = [slider(+1), slider(-1)]

# 5. loss by pairs: weight swinging as m0 cos(w t). Standard rate against a sum over free waves
def pairs(w):
    """power per volume over m0^2: w^3/(16 pi) for one electron wave without weight, light's speed 1"""
    return w ** 3 / (16 * math.pi)
def pairs_sum(w, soft=0.02):
    """golden rule: lower level -k to upper level +k, two spins, matrix element of beta is 1 (all of it turns the wave over)"""
    k = np.linspace(0, 3 * w, 200001); hit = np.exp(-((2 * k - w) / (soft * w)) ** 2) / (math.sqrt(math.pi) * soft * w)
    rate = 2 * math.pi * 0.25 * np.trapezoid(2 * 4 * math.pi * k ** 2 / (2 * math.pi) ** 3 * hit, k)
    return rate * w
out["pairs: sum over free waves over the standard formula, at 1 and 5 beats"] = [pairs_sum(1.0) / pairs(1.0), pairs_sum(5.0) / pairs(5.0)]
rows = []
for name, room in (("D", 1.5396), ("K1, K2, G", 0.7698)):
    for w in (1.0, 5.0):
        for K in (10.0, 200.0):
            for mu in (1.0, 3.0):
                fade = pairs(w) * mu ** 2 * room / (K / 2)       # energy lost per beat over energy stored (stored: K x0^2/2)
                rows.append([name, w, K, mu, w / fade / (2 * math.pi)])
out["swings until the energy has fallen by e: sponge's room, rate in beats, stiffness, mu, swings"] = rows
out["least and most of these"] = [min(r[-1] for r in rows), max(r[-1] for r in rows)]
out["twice an electron's rate, in GeV and in beats at 3.5e-29 m"] = [2 * ME, 2 * ME / (HBARC / 3.5e-29)]

# 6. the W reads the mean square. A bias of level B gives it MW * B / 174.1
for s in (3.5e-29, 1e-31):
    beat = HBARC / s
    out[f"rails of 1 and 12 beats that carry the weak label, voxels {s:g} m: W's weight in GeV, over the measured one"] = [[k * beat * MW / BIAS, k * beat / BIAS] for k in (1, 12)]
    out[f"to stop at 174 GeV by its own saturation the loop's gain must be one within (x^2), {s:g} m; and the reach that is missing beyond 1e8 GeV"] = [(BIAS / beat) ** 2, beat / 1e8]
# 7. shares of 174 GeV that the measured weights ask for
SHARE = {"top": 172.57, "bottom": 4.183, "tau": 1.77693, "charm": 1.273, "muon": 0.1056584, "strange": 0.0935, "down": 0.0047, "up": 0.00216, "electron": ME}
out["share of 174.1 GeV: weight over bias"] = {k: v / BIAS for k, v in SHARE.items()}
json.dump(out, open("out/loop.json", "w"), indent=1)
for k, v in out.items(): print(k, "\n    ", v)
