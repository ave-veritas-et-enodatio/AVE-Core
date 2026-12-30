# Every size and joule of the datasheet, worked again for a voxel 1e-31 m wide instead of 3.5e-29 m.
# Grant, December 27, 06:50 Pacific: "Sure 1e-31 works, but do we need to worry about energy per voxel if it's never consumed?"
# Most figures just scale with a power of the width. The ones with a logarithm in them (light's strength, color's strength,
# an electron's own field, the stages, the limit of a patch) are worked with the same formulas as before.
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

hb = 1.054571817e-34; c = 299792458.0; hbc = hb * c; e = 1.602176634e-19; G = 6.6743e-11
me = 510998.95 * e; al = 1 / 137.035999; lC = hbc / me; lP = 1.616255e-35
OLD, NEW = 3.5e-29, 1e-31; F = OLD / NEW
level = 5.25e-10                                                     # what empty space holds, J/m3, measured

def show(name, old, power, unit="J", new=None):
    old = old if isinstance(old, tuple) else (old,)
    now = new if new is not None else tuple(o * F ** power for o in old)
    print(f"  {name}: {' to '.join(f'{o:.4g}' for o in old)} -> {' to '.join(f'{n:.4g}' for n in now)} {unit}")

print(f"1. The factor: {OLD:.1e} m over {NEW:.0e} m = {F:.0f}. At 3.65e-31 m, the widest that test 11 leaves, it was {OLD/3.65e-31:.0f}; a factor of 100 fits {OLD/100:.1e} m")
print(f"   {NEW:.0e} m is {NEW/lP:.0f} Planck lengths, and {3.65e-31/NEW:.2f} times finer than the widest that test 11 leaves ({2.17e-31/NEW:.2f} times on its strictest net)")

print("2. Go as one over the width")
for name, old in (("a beat", hbc / OLD), ("a pair on a seam", 1769.), ("light's own noise", 10523.), ("flicker of one kind", (14000., 18600.)),
                  ("one charge pushed onto one voxel", 17.6), ("up to the first pair", (48400., 85000.)), ("10 percent more room", (27., 550.)), ("10 percent more gap", 2.45),
                  ("a jolt at a swap", (5500., 9500.)), ("light's hump at a swap", 5500.), ("strain ahead, walls alone", (10.5, 11.1)), ("saved on a step", (13.8, 16.)), ("a step", (170., 452.)),
                  ("own field with our present tie", (31., 46.)), ("flicker's own field", (7.02, 8.)), ("winding a voxel", 670.), ("a corner takes the rule on", (370., 980.)), ("one wrong seam", 704.),
                  ("next best rule, five-sided walls", (362., 371.)), ("two alike at one corner, asked for", (16000., 38000.)), ("their own push", 170.), ("holding an electron at one corner", (4000., 7700.)),
                  ("the vacuum below signs at random", (900., 4100.)), ("next best rule, crooked foam", 330.), ("ports turning", (210., 1970.)), ("a new voxel's flicker, first corners", (15100., 34100.)),
                  ("flicker at a new corner of three seams", (2900., 3500.)), ("winding a corner up", (1700., 1800.)), ("half unit, a corner", 2350.), ("price of a footprint at most", 140.), ("dearest footprint in the run", 3.5), ("full turn at most", (620., 940.))):
    show(name, old, 1)
print(f"  a held count: {10.5*F/me:.2g} to {17.6*F/me:.2g} electron weights (it was {10.5/me:.2g} to {17.6/me:.2g})")

print("3. Go with other powers")
show("the pull's work on one new voxel", level * OLD ** 3, -3)
show("light's noise over what empty space holds", 10523 / OLD ** 3 / level, 4, "times")
show("an even corner throws back, each voxel (an electron's weight in beats)", OLD / lC, -1, "")
show("voxels in an electron's wave", lC / OLD, 1, "")
ly = 9.4607e15; show("voxels that light crosses in 13.8 billion years", 13.8e9 * ly / OLD, 1, "")
show("light's loss a voxel, if less than half is lost", math.log(2) * OLD / 13.8e9 / ly, -1, "")
g = 2.3e15 * e / me; B = 1.12e-8; p = 4 / 3 * 6.6524587e-29 * c * g * g * B * B / 2 / (4e-7 * math.pi); path = 2.3e15 * e / p * c
show("voxels that a Crab electron crosses", path / OLD, 1, "")
show("top of light's band on four ports, 2c over the width", 2 * hbc / OLD / e, 1, "eV")
way = lambda d, s, E=2.3e15: 2 * math.pi / (d * d * (E * e / hbc) ** 2 * s)
for name, d in (("uneven voxels that stand still, our present tie, least uneven", .0019), ("the same, halves kept apart, least uneven", 2.0e-6), ("all seams alike at crooked corners", .0279)):
    show(f"2.3 PeV flies, {name}", way(d, OLD), 1, "m")
show("one crossing of a Crab circle asks for uneven under, beats", math.sqrt(2 * math.pi / ((2.3e15 * e / hbc) ** 2 * OLD * 6.85e14)), .5, "")

print("4. With a logarithm in them")
# light's strength close in, from the known particles at one loop: matched to 127.95 at the Z, as in the charge-limit script
KIND = [(0.51099895, 1), (105.658, 1), (1776.9, 1), (1300., 4 / 3), (4200., 1 / 3), (173000., 4 / 3)]
def one_over(r, soft):
    L = lambda m: max(0.0, math.log(1.973269804e-13 / (m * r)) - 0.5772157 - 5 / 6)
    return 137.035999 - sum(2 / (3 * math.pi) * q * L(m) for m, q in KIND + [(soft, 2.0)]) + 7 / (2 * math.pi) * L(80377.)
rZ = 1.973269804e-13 / 91187.6 * math.exp(-0.5772157 - 5 / 6); SOFT = brentq(lambda m: one_over(rZ, m) - 127.95, 1, 3000)
def su5like(d):                                                      # the datasheet's own way: the two electroweak strengths run by themselves
    L = math.log(hbc / d / e / 91.1876e9); a2 = 127.951 * .23122; a1 = (1 - .23122) * 127.951 * 3 / 5
    return a2 + 19 / 12 / math.pi * L + 5 / 3 * (a1 - 41 / 20 / math.pi * L), 1 / .118 + 7 / 2 / math.pi * L
for d in (OLD, 3.65e-31, NEW):
    a, a3 = su5like(d); print(f"  at {d:.2e} m: 68.5 to 1 reads {a/2:.1f} (by the charge-limit script {one_over(d, SOFT)/2:.1f}), color's strength {1/a3:.4f}")
print(f"  one charge on one voxel, if its store went with light's strength close in: {17.6*F*one_over(OLD, SOFT)/one_over(NEW, SOFT):.0f} J instead of {17.6*F:.0f}")
own = lambda s: 1.5 * al / math.pi * (math.log(lC / s) + 1.4387)
print(f"  an electron's own field: {own(OLD)*100:.1f} -> {own(NEW)*100:.1f} percent of its weight, {own(OLD)*me:.2e} -> {own(NEW)*me:.2e} J; over {math.log(lC/OLD):.1f} -> {math.log(lC/NEW):.1f} factors of 2.718")

def closed(N, q, om):                                                # the push of the own field on the weight for a row of N stages, cubes, from the own-field script
    q = np.asarray(q); b = (1 - np.cos(q)).sum(0); s2 = (np.sin(q) ** 2).sum(0); D = om * om + s2; ch = (1 + b * b + D) / 2 / b; kp = np.arccosh(ch); z = np.exp(-kp)
    x = 2 * np.sinh(kp) * z ** (N + 1) / (1 - z ** (2 * N + 2) - (z - z ** (2 * N + 1)) / b); t = x / b; y = x if N == 1 else -D * x / b ** 2
    cc = np.cos(q / 2); d = -np.sin(q / 2); sj = -np.sin(q); qh = 2 * np.sin(q / 2); k = (qh ** 2).sum(0)
    dot = lambda u, v: (u * v).sum(0) - (u * qh).sum(0) * (v * qh).sum(0) / k
    r = x / k - (2 * dot(cc * sj, d) * t + dot(d, d) * y - ((cc * cc).sum(0) - (cc * cc * qh * qh).sum(0) / k) * x) / (om * om + k)
    return r + (1 / (om * om + k) if N == 1 else 0)
def push(N, n, mo=40):
    q = (np.arange(n) + .5) * math.pi / n; x = np.stack(np.meshgrid(q, q, q, indexing="ij")).reshape(3, -1); keep = (x[0] <= x[1]) & (x[1] <= x[2]); x = x[:, keep]
    wt = np.where((x[0] == x[1]) & (x[1] == x[2]), 1, np.where((x[0] == x[1]) | (x[1] == x[2]), 3, 6)) / n ** 3
    gl, gw = np.polynomial.legendre.leggauss(mo); u = (gl + 1) / 2; tot = 0
    for ui, wi in zip(u, gw / 2):
        om = 2 * ui / (1 - ui); tot += wi * 2 / (1 - ui) ** 2 * (wt * closed(N, x, om)).sum()
    return 4 * math.pi * al * tot / math.pi
def stages(s):
    mb = me / (hbc / s); out = []
    for N in range(30, 60):
        a, b = push(N, 24), push(N, 48); r = (b + (b - a) / 3) / mb; out.append((N, r))
        if r < .4: break
    return out
for s in (OLD, NEW):
    st = stages(s); first = next(N for N, r in st if r < 1); print(f"  stages at {s:.1e} m: " + ", ".join(f"{N}: {r:.2g} weights" for N, r in st if first - 2 <= N <= first + 1) + f" -> {first} or more")

def limit(R):                                                        # least charge of an even ball at which the electron's first level comes down to the filled ones, from the charge-limit script
    a = lambda r: 1 / one_over(r * lC, SOFT); R0 = R / lC; aR = a(R0)
    def miss(Z):
        rU = lambda r: Z * a(r) if r >= R0 else Z * aR * (r / R0) * (1.5 - 0.5 * (r / R0) ** 2)
        def f(x, y):
            r = math.exp(x); u = rU(r); s, k = math.sin(y[0]), math.cos(y[0]); return [-2 * s * k + (2 * r - u) * k * k - u * s * s]
        x0, x1, xm = math.log(R0) - 5, math.log(700 / (8 * Z * al) + 8 * R0), max(math.log(R0), math.log(0.05)) if R0 < 0.05 else math.log(R0)
        r0 = math.exp(x0); start = math.atan((2 * r0 - rU(r0)) / 3)
        i = solve_ivp(f, (x0, xm), [start], rtol=1e-8, atol=1e-10).y[0, -1]
        o = solve_ivp(f, (x1, xm), [math.atan(-math.sqrt(2 * math.exp(x1) / (Z * a(math.exp(x1)))))], rtol=1e-8, atol=1e-10).y[0, -1]
        return i - o
    Z = np.linspace(0.85 / a(R0), 1.45 / al, 40); m = np.array([miss(z) for z in Z]) / math.pi; sg = 1
    if m[-1] < m[0]: m = -m; sg = -1
    want = math.floor(m[0]) + 1; i = int(np.argmax(m >= want)); return brentq(lambda z: sg * miss(z) / math.pi - want, Z[i - 1], Z[i], xtol=1e-4)
print("  first pair on a small ball: " + ", ".join(f"{limit(R):.1f} charges at {R:.2e} m" for R in (OLD, 2 * OLD, 8.9e-31, NEW, 2 * NEW, 1e-18)))

print("5. A voxel at rest")
J = e * 1e9 / 1.973269804e-16 ** 3; deep = 125.25 ** 2 * 246.22 ** 2 / 8 * J
print(f"  light's noise {10523*F:.3g} J, the flicker of each kind takes {14000*F:.3g} to {18600*F:.3g} J off; with 24 kinds {(10523-24*18600)*F:.3g} to {(10523-24*14000)*F:.3g} J in all")
print(f"  the 174 GeV: its dip holds {deep:.3g} J/m3, so {deep*NEW**3:.2g} J a voxel, {deep/level:.1g} times what empty space weighs")
print(f"  two states that differ by one pair on one seam: {1769*F:.3g} J, for good or until it flips back")

print("6. Where gravity's zero is")
Hv2 = 8 * math.pi * G * level / 3 / c / c                             # how the level drives space apart, 1/s^2
print(f"  a zero {level:.2e} J/m3 below deep space drives things apart by {Hv2:.3g} 1/s2 times the distance")
for name, r in (("to the Moon", 3.84e8), ("across the Sun's planets, 30 times as far as Earth", 4.5e12), ("our galaxy, 50,000 light-years", 5e4 * ly), ("Andromeda, 2.5 million light-years", 2.5e6 * ly)):
    print(f"    {name}: the offset moves by {Hv2*r*r/2/c/c:.1g}")
print(f"  Earth's own offset at its ground is {G*5.9722e24/6.371e6/c/c:.2g}, the Sun's at Earth {G*1.98841e30/1.496e11/c/c:.2g}")
print(f"  the level over a voxel: {level*NEW**3:.3g} J")

print("7. Does 1e-31 m pass every limit? No")
print(f"  the hardest cosmic ray, light behind, iron at its kindest reading 2.6 Planck lengths: {NEW/lP/2.6:.0f} times too wide, so the slowing has to be nought to 1 part in {90*(NEW/lP/12.2)**2:.3g} to {730*(NEW/lP/12.2)**2:.3g}")
print(f"  a Crab electron at 2.3 PeV, any handoff: {3.65e-31/NEW:.2f} times finer than asked. Our own rules: the simplest hop 1.4 to 2.4e-32 m, so {NEW/2.4e-32:.1f} to {NEW/1.4e-32:.1f} times too wide; a matched handoff 3 to 10.5e-32 m, on Kelvin's foam 2.6 to 17e-32 m, so only its kindest settings pass")
Et = lambda smax: 2.3 * math.sqrt(smax / NEW)
print(f"  tops at 1e-31 m, PeV: any handoff {Et(3.65e-31):.1f}, the simplest hop {Et(1.4e-32):.2f} to {Et(2.4e-32):.2f}, matched {Et(3e-32):.2f} to {Et(17e-32):.1f}")
