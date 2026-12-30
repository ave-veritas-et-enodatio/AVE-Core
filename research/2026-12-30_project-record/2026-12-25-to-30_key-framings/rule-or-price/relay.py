"""Test 3b: the joules, the algebra and the turns, worked again. Needs numpy.  python3 -I relay.py     (runs at once)"""
import itertools

import numpy as np

PAIR, HBARC, ALPHA, WIDE = 1769.0, 3.16152677e-26, 1 / 137.036, 3.5e-29
SIG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
SEAMS = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)


def told(text, here, there):
    print(f"   {text}: {here}   (thread: {there})")


print("1. What sharing a corner would have to cost, in joules at the widest voxel")
told("9 to 21 pairs (8.9 and 21.4)", f"{8.9 * PAIR:,.0f} to {21.4 * PAIR:,.0f} J", "16,000 to 38,000")
told("by the formula 8x + 3C, x = 3 and 6, and x = 3 with C = 6", "24, 48, 42 pairs", "24, 48, 42")
told("if every pair pays alike, 57 and 96 pairs", f"{57 * PAIR:,.0f} and {96 * PAIR:,.0f} J", "100,000 and 170,000")
levels = {"one and two seams": ((-1.2690, -1.2612), (-1.3618, -1.2528)), "one to three seams": ((-1.2963, -1.2812), (-1.3673, -1.2732))}
for name, (flip, share) in levels.items():               # from price_or_rule.py, C = 0, O = 12 and 24, on the net with four ports, any number of open pairs
    v, d = np.array([1 / (1 + 12 / 12), 1 / (1 + 24 / 12)]), np.array(flip) - np.array(share)
    zero = v[1] - d[1] * (v[0] - v[1]) / (d[0] - d[1])
    O = 12 * (1 / zero - 1)
    told(f"from my own levels, {name}: both vacuums lie level at", f"{O:.1f} pairs, {O * PAIR:,.0f} J", "15.5 to 21.4 pairs on this net, good to a factor of two on Kelvin's foam")

print("2. What there is to pay it with")
push = ALPHA * HBARC
for name, seam in (("a seam of Kelvin's foam, 0.41 of a voxel", WIDE / np.sqrt(6)), ("a seam as the thread takes it", push / 170 * 10)):
    told(f"two like charges a tenth of a seam apart, {name}", f"{push / (0.1 * seam):.0f} J", 170)
    told("they would have to sit within one part of a seam in", f"{seam / (push / (8.9 * PAIR)):.0f} to {seam / (push / (21.4 * PAIR)):.0f}", "900 to 2,200")
told("a voxel apart", f"{push / WIDE:.1f} J", 7)
told("short by", f"{8.9 * PAIR / 170:.0f} to {21.4 * PAIR / 170:.0f} times", "90 to 220")

print("3. The algebra: a puts in an electron with its half unit up, b with it down")
rng = np.random.default_rng(1)
a, b = (rng.normal(size=(6, 6)) + 1j * rng.normal(size=(6, 6)) for _ in range(2))
def both(x, y): return x @ y + y @ x
print("   for any a and b: the rule along the second axis is 2(aa - bb), along the third 2(aa + bb):",
      np.allclose(both(a + b, a - b), 2 * (a @ a - b @ b)), np.allclose(both(a + 1j * b, a - 1j * b), 2 * (a @ a + b @ b)))
up, down = np.kron([[0, 0], [1, 0]], np.eye(2)), np.kron([[1, 0], [0, -1]], [[0, 0], [1, 0]])          # a corner with an up and a down switch that flip each other
for _ in range(2000):
    c = rng.normal(size=2) + 1j * rng.normal(size=2)
    d = c[0] * up + c[1] * down
    assert np.allclose(d @ d, 0)
print("   a corner with two switches that flip each other: putting the same one in twice gives nothing, for 2,000 ways to call up")
share_up, share_down = (np.kron(m, np.eye(3)) if k == 0 else np.kron(np.eye(3), m) for k, m in enumerate([np.diag([1, 2 ** .5], -1)] * 2))
print("   a corner where they share: twice the same one gives", f"{np.linalg.norm(share_up @ share_up):.2f}, and the rule between up and down fails by {np.linalg.norm(both(share_up, share_down)):.2f}")

print("4. Four ports: each crossing turns the half unit a third of a turn about its seam")
V = [np.cos(np.pi / 3) * np.eye(2) - 1j * np.sin(np.pi / 3) * np.tensordot(v, SIG, 1) for v in SEAMS]
orders = 0
for i, j, k in itertools.permutations(range(4), 3):
    A, B = V[i].conj().T @ V[j], V[i].conj().T @ V[k]
    orders += np.allclose(A.conj().T @ B @ A @ B.conj().T, -np.eye(2))
told("two that trade places by way of the corner count minus", f"{orders} of 24 orders of three ports", "24 of 24")
told("states inside, at the least, for 4 and 14 ports", f"{2 ** (3 // 2)} and {2 ** (13 // 2)}", "2 and 64")
smallest = min(np.linalg.norm(x * y * np.conj(x) * np.conj(y) + 1) for x, y in ((np.exp(1j * s), np.exp(1j * t)) for s in np.linspace(0, 6, 40) for t in np.linspace(0, 6, 40)))
print(f"   with one state inside the ports can only bring a phase, and the trade always gives plus: off by {smallest:.1f} from minus at the best")
