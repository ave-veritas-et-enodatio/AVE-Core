"""Works the simple numbers of the spin thread's step 157y (section 9MK) again, by hand rules only.

One pair = what a seam gives when it makes one electron-positron pair. x = price of one end, in pairs (3).
A seam with one way to make a pair has two levels: E = x - sqrt(x^2 + 1).
Two like corners: the 4K ways don't disturb each other. Unlike corners: all 4K shut each other out.
"""
from math import sqrt

x = 3.0
J = {"1e-31 m": 619e3, "3.5e-29 m": 1769.0}


def like(K):
    return 4 * K * (x - sqrt(x * x + 1))


def unlike(K):
    return x - sqrt(x * x + 4 * K)


print("a seam between a finished and a plain corner")
for K in (1, 2, 3, 24):
    d = unlike(K) - like(K)
    print(f"  {K:2d} kinds: {d:6.3f} pairs, " + ", ".join(f"{d*v:12.0f} J at {k}" for k, v in J.items()),
          f"| four such seams {4*d:6.2f} pairs")

print("\none new corner in a wide foam, one kind (pairs from the note's table)")
gap, start_q, hump = 0.42, 0.58, None
for k, v in J.items():
    print(f"  {k}: gap 0.42 = {gap*v:9.0f} J, with the quarter 0.58 = {start_q*v:9.0f} J, part 0.111 = {0.1115*v:8.0f} J, "
          f"left over {(gap-0.1115)*v:9.0f} J")
# crossing of 'plus, no quarter' (0.44 at 20 deg, 0.52 at 40) with 'minus, a quarter' (0.48 at 40, 0.29 at 60)
# minus branch between 20 and 40 deg: slope from the at-most-three-pairs row (0.61 at 0, 0.36 at 40) scaled to the all-pairs level at 40
import itertools
def plus(a):  # quadratic through 0, 20, 40
    pts = [(0, .42), (20, .44), (40, .52)]
    s = 0
    for i, (xi, yi) in enumerate(pts):
        t = yi
        for j, (xj, _) in enumerate(pts):
            if i != j:
                t *= (a - xj) / (xi - xj)
        s += t
    return s
def minus(a):  # quadratic through 40, 60, 90
    pts = [(40, .48), (60, .29), (90, .08)]
    s = 0
    for i, (xi, yi) in enumerate(pts):
        t = yi
        for j, (xj, _) in enumerate(pts):
            if i != j:
                t *= (a - xj) / (xi - xj)
        s += t
    return s
best = min(((abs(plus(a/10) - minus(a/10)), a/10) for a in range(200, 600)))
a = best[1]
print(f"\nthe two branches meet near {a:.0f} degrees at {plus(a):.3f}, so the hump is {plus(a)-gap:.3f} pairs = "
      + ", ".join(f"{(plus(a)-gap)*v:8.0f} J at {k}" for k, v in J.items()))

print("\n24 kinds on one body")
for k, v in J.items():
    print(f"  {k}: first half unit 1 to 1.5 pairs = {v:9.0f} to {1.5*v:9.0f} J; flip rule's lead 0.77 to 2.2 pairs = {0.77*v:9.0f} to {2.2*v:9.0f} J")
    print(f"      a corner among four finished ones, 34.7 pairs = {34.7*v:12.0f} J")

print("\none kind, whole vacuum: part 69 kJ, lead 20 to 56 kJ, missing", 69 - 56, "to", 69 - 20, "kJ a corner at 1e-31 m,",
      round((69 - 56) * 1e3 / 350), "to", round((69 - 20) * 1e3 / 350), "J at 3.5e-29 m")

print("\nports that aren't straight, six corners (one voxel) of the wide foam")
for name, lo, hi in (("a sign for one of the two alone", 0.6, 0.9), ("a one-way phase", 2.2, None), ("a turn of the spin", 4.5, None)):
    print(f"  {name}: sharing wins by {lo}" + (f" to {hi}" if hi else " or more"), "pairs a voxel =",
          ", ".join(f"{lo*v:9.0f}" + (f" to {hi*v:9.0f}" if hi else " or more") + f" J at {k}" for k, v in J.items()))

G_over_c4 = 6.6743e-11 / 299792458.0 ** 4
print("\na line of wrong walls, 0.11 to 0.16 pairs a voxel distance:",
      ", ".join(f"{p*619e3/1e-31*G_over_c4:.1e}" for p in (0.11, 0.16)), "as G mu / c^2, for one kind at 1e-31 m")
